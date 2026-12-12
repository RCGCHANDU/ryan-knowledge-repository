(function () {
  "use strict";

  var GIST_CFG_KEY = "rkr_gist_cfg_v1";
  var GIST_FILENAME = "ryan-knowledge-progress.json";
  var GITHUB_GISTS_API = "https://api.github.com/gists";

  function toBase64Utf8(str) {
    if (typeof TextEncoder !== "undefined") {
      var bytes = new TextEncoder().encode(str);
      var bin = "";
      for (var i = 0; i < bytes.length; i++) {
        bin += String.fromCharCode(bytes[i]);
      }
      return btoa(bin);
    }
    return btoa(unescape(encodeURIComponent(str)));
  }

  function fromBase64Utf8(b64) {
    var bin = atob(b64);
    if (typeof TextDecoder !== "undefined") {
      var bytes = new Uint8Array(bin.length);
      for (var i = 0; i < bin.length; i++) {
        bytes[i] = bin.charCodeAt(i);
      }
      return new TextDecoder().decode(bytes);
    }
    return decodeURIComponent(escape(bin));
  }

  function extractSyncPayload(state) {
    return {
      v: 1,
      updatedAt: Date.now(),
      completed: state.completed || {},
      bookmarks: state.bookmarks || {},
      notes: state.notes || {},
      flashcards: state.flashcards || {},
      lastVisited: state.lastVisited || null,
    };
  }

  function mergeStates(localState, remoteState) {
    var local = localState || {};
    var remote = remoteState || {};
    var merged = {
      completed: Object.assign({}, remote.completed || {}, local.completed || {}),
      bookmarks: {},
      notes: {},
      flashcards: {},
      lastVisited: local.lastVisited || remote.lastVisited || null,
      theme: local.theme || "light",
      fontSize: local.fontSize || "md",
      focusMode: !!local.focusMode,
    };

    // Bookmarks: union keeping latest timestamp
    var bmKeys = Object.keys(Object.assign({}, remote.bookmarks || {}, local.bookmarks || {}));
    bmKeys.forEach(function (k) {
      var lv = (local.bookmarks && local.bookmarks[k]) || 0;
      var rv = (remote.bookmarks && remote.bookmarks[k]) || 0;
      merged.bookmarks[k] = Math.max(Number(lv) || 0, Number(rv) || 0);
    });

    // Notes: union preserving distinct notes from both devices
    var noteKeys = Object.keys(Object.assign({}, remote.notes || {}, local.notes || {}));
    noteKeys.forEach(function (k) {
      var ln = String((local.notes && local.notes[k]) || "").trim();
      var rn = String((remote.notes && remote.notes[k]) || "").trim();
      if (ln && rn) {
        if (ln === rn || ln.indexOf(rn) !== -1) {
          merged.notes[k] = ln;
        } else if (rn.indexOf(ln) !== -1) {
          merged.notes[k] = rn;
        } else {
          merged.notes[k] = ln + "\n\n---\n\n" + rn;
        }
      } else if (ln || rn) {
        merged.notes[k] = ln || rn;
      }
    });

    // Flashcards: keep newer updatedAt (or higher box on equal timestamps)
    var fcKeys = Object.keys(Object.assign({}, remote.flashcards || {}, local.flashcards || {}));
    fcKeys.forEach(function (k) {
      var lf = local.flashcards && local.flashcards[k];
      var rf = remote.flashcards && remote.flashcards[k];
      if (lf && rf) {
        var lt = Number(lf.updatedAt) || 0;
        var rt = Number(rf.updatedAt) || 0;
        if (lt > rt) merged.flashcards[k] = lf;
        else if (rt > lt) merged.flashcards[k] = rf;
        else merged.flashcards[k] = (Number(lf.box) || 0) >= (Number(rf.box) || 0) ? lf : rf;
      } else {
        merged.flashcards[k] = lf || rf;
      }
    });

    return merged;
  }

  function encodeSyncCode(state) {
    var payload = extractSyncPayload(state);
    return "RKR1:" + toBase64Utf8(JSON.stringify(payload));
  }

  function decodeSyncCode(rawCode) {
    var trimmed = String(rawCode || "").trim();
    if (!trimmed) {
      throw new Error("Please paste a sync code first.");
    }
    if (trimmed.indexOf("RKR1:") === 0) {
      trimmed = trimmed.slice(5);
    }
    var jsonStr = fromBase64Utf8(trimmed);
    var parsed = JSON.parse(jsonStr);
    if (!parsed || typeof parsed !== "object" || typeof parsed.completed !== "object") {
      throw new Error("Invalid sync code structure.");
    }
    return parsed;
  }

  // ---------------- Optional Private GitHub Gist Sync ----------------
  function loadGistConfig() {
    try {
      var raw = window.localStorage.getItem(GIST_CFG_KEY);
      if (raw) {
        var parsed = JSON.parse(raw);
        if (parsed && typeof parsed === "object") {
          return {
            token: parsed.token || "",
            gistId: parsed.gistId || "",
            lastSyncAt: parsed.lastSyncAt || null,
          };
        }
      }
    } catch (err) {
      // ignore
    }
    return { token: "", gistId: "", lastSyncAt: null };
  }

  function saveGistConfig(cfg) {
    try {
      window.localStorage.setItem(GIST_CFG_KEY, JSON.stringify(cfg));
    } catch (err) {
      // ignore
    }
  }

  function clearGistConfig() {
    try {
      window.localStorage.removeItem(GIST_CFG_KEY);
    } catch (err) {
      // ignore
    }
  }

  function ghHeaders(token) {
    return {
      Accept: "application/vnd.github+json",
      Authorization: "Bearer " + token,
      "Content-Type": "application/json",
    };
  }

  function findExistingGist(token) {
    return fetch(GITHUB_GISTS_API + "?per_page=100", {
      method: "GET",
      headers: ghHeaders(token),
    }).then(function (resp) {
      if (!resp.ok) {
        throw new Error("GitHub API returned " + resp.status + " (check token permissions — needs 'gist' scope).");
      }
      return resp.json().then(function (list) {
        if (!Array.isArray(list)) return null;
        for (var i = 0; i < list.length; i++) {
          if (list[i].files && list[i].files[GIST_FILENAME]) {
            return list[i].id;
          }
        }
        return null;
      });
    });
  }

  function fetchGistState(token, gistId) {
    return fetch(GITHUB_GISTS_API + "/" + encodeURIComponent(gistId), {
      method: "GET",
      headers: ghHeaders(token),
    }).then(function (resp) {
      if (!resp.ok) {
        throw new Error("Could not read Gist " + gistId + " (HTTP " + resp.status + ").");
      }
      return resp.json().then(function (gist) {
        var fileObj = gist.files && gist.files[GIST_FILENAME];
        if (!fileObj || !fileObj.content) {
          return null;
        }
        return JSON.parse(fileObj.content);
      });
    });
  }

  function writeGistState(token, gistId, payload) {
    var body = {
      description: "Ryan's Knowledge Repository — Cross-Device Progress Sync",
      files: {},
    };
    body.files[GIST_FILENAME] = {
      content: JSON.stringify(payload, null, 2),
    };

    var url = gistId ? GITHUB_GISTS_API + "/" + encodeURIComponent(gistId) : GITHUB_GISTS_API;
    var method = gistId ? "PATCH" : "POST";
    if (!gistId) body.public = false;

    return fetch(url, {
      method: method,
      headers: ghHeaders(token),
      body: JSON.stringify(body),
    }).then(function (resp) {
      if (!resp.ok) {
        throw new Error("Failed to save Gist (HTTP " + resp.status + ").");
      }
      return resp.json().then(function (gist) {
        return gist.id;
      });
    });
  }

  function syncWithGist(localState, tokenInput, gistIdInput) {
    var cfg = loadGistConfig();
    var token = String(tokenInput || cfg.token || "").trim();
    var gistId = String(gistIdInput || cfg.gistId || "").trim();
    if (!token) {
      return Promise.reject(new Error("Please enter a GitHub Personal Access Token (gist scope)."));
    }

    var resolveIdPromise = gistId ? Promise.resolve(gistId) : findExistingGist(token);

    return resolveIdPromise.then(function (resolvedId) {
      if (resolvedId) {
        return fetchGistState(token, resolvedId).then(function (remoteState) {
          var merged = remoteState ? mergeStates(localState, remoteState) : Object.assign({}, localState);
          return writeGistState(token, resolvedId, extractSyncPayload(merged)).then(function (finalId) {
            var now = Date.now();
            saveGistConfig({ token: token, gistId: finalId, lastSyncAt: now });
            return { mergedState: merged, gistId: finalId, lastSyncAt: now, created: false };
          });
        });
      }
      var payload = extractSyncPayload(localState);
      return writeGistState(token, "", payload).then(function (newId) {
        var now = Date.now();
        saveGistConfig({ token: token, gistId: newId, lastSyncAt: now });
        return { mergedState: Object.assign({}, localState), gistId: newId, lastSyncAt: now, created: true };
      });
    });
  }

  window.__RKR_SYNC__ = {
    mergeStates: mergeStates,
    encodeSyncCode: encodeSyncCode,
    decodeSyncCode: decodeSyncCode,
    loadGistConfig: loadGistConfig,
    saveGistConfig: saveGistConfig,
    clearGistConfig: clearGistConfig,
    syncWithGist: syncWithGist,
  };
})();
