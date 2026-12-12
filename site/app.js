(function () {
  "use strict";

  var CATALOG = window.__RKR_CATALOG__ || { site: {}, stats: {}, pillars: [], courses: [], learningPaths: [] };
  var GLOSSARY = window.__RKR_GLOSSARY__ || [];
  var GRAPH = window.__RKR_GRAPH__ || { bridges: [] };
  var SEARCH = window.__RKR_SEARCH__ || { chapters: [], labs: [] };
  var FLASHCARDS = window.__RKR_FLASHCARDS__ || [];

  var STORAGE_KEY = "rkr_state_v1";

  var PILLAR_MAP = {};
  CATALOG.pillars.forEach(function (p) { PILLAR_MAP[p.id] = p; });

  var COURSE_MAP = {};
  CATALOG.courses.forEach(function (c) { COURSE_MAP[c.slug] = c; });

  function defaultState() {
    return {
      completed: {},
      bookmarks: {},
      notes: {},
      flashcards: {},
      lastVisited: null,
      theme: "light",
      fontSize: "md",
      focusMode: false,
    };
  }

  function loadState() {
    var base = defaultState();
    try {
      var raw = window.localStorage.getItem(STORAGE_KEY);
      if (raw) {
        var parsed = JSON.parse(raw);
        if (parsed && typeof parsed === "object") {
          Object.keys(base).forEach(function (k) {
            if (parsed[k] !== undefined && parsed[k] !== null) base[k] = parsed[k];
          });
        }
      }
    } catch (err) {
      // storage blocked or malformed
    }
    return base;
  }

  var state = loadState();

  function saveState() {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch (err) {
      // ignore storage quota errors
    }
  }

  function esc(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function pillarAccent(pillarId) {
    var p = PILLAR_MAP[pillarId];
    if (!p) return "var(--accent)";
    return state.theme === "dark" ? (p.accentDark || p.accent) : p.accent;
  }

  function showToast(msg) {
    var el = document.getElementById("toast");
    if (!el) return;
    el.textContent = msg;
    el.classList.remove("hidden");
    clearTimeout(showToast._timer);
    showToast._timer = setTimeout(function () {
      el.classList.add("hidden");
    }, 2600);
  }

  // ---------------- Comfort Settings (Theme, Font, Focus) ----------------
  function applyComfortUI() {
    var root = document.documentElement;
    root.setAttribute("data-theme", state.theme || "light");
    root.setAttribute("data-font", state.fontSize || "md");
    root.setAttribute("data-focus", state.focusMode ? "true" : "false");

    document.querySelectorAll("[data-set-theme]").forEach(function (btn) {
      btn.classList.toggle("active", btn.getAttribute("data-set-theme") === state.theme);
    });
    document.querySelectorAll("[data-set-font]").forEach(function (btn) {
      btn.classList.toggle("active", btn.getAttribute("data-set-font") === state.fontSize);
    });
    var focusBtn = document.getElementById("btn-focus-toggle");
    if (focusBtn) {
      focusBtn.classList.toggle("active", !!state.focusMode);
      focusBtn.setAttribute("aria-pressed", state.focusMode ? "true" : "false");
    }

    // Sync theme to embedded lab iframe if open
    var labFrame = document.getElementById("rkr-lab-iframe");
    if (labFrame && labFrame.contentWindow) {
      try {
        labFrame.contentWindow.postMessage({ type: "rkr-theme", theme: state.theme }, "*");
      } catch (err) {
        // ignore
      }
    }
  }

  // ---------------- Lazy Course Loader (Zero-CORS file://) ----------------
  var courseCache = {};
  var pendingResolvers = {};

  window.__RKR_REGISTER_COURSE__ = function (slug, data) {
    courseCache[slug] = data;
    if (pendingResolvers[slug]) {
      var list = pendingResolvers[slug];
      delete pendingResolvers[slug];
      list.forEach(function (item) { item.resolve(data); });
    }
  };

  function loadCourse(slug) {
    if (courseCache[slug]) {
      return Promise.resolve(courseCache[slug]);
    }
    return new Promise(function (resolve, reject) {
      if (!pendingResolvers[slug]) {
        pendingResolvers[slug] = [];
      }
      pendingResolvers[slug].push({ resolve: resolve, reject: reject });
      if (pendingResolvers[slug].length === 1) {
        var sc = document.createElement("script");
        sc.src = "site/data/courses/" + encodeURIComponent(slug) + ".js";
        sc.onerror = function () {
          var waiters = pendingResolvers[slug] || [];
          delete pendingResolvers[slug];
          waiters.forEach(function (w) {
            w.reject(new Error("Could not load course bundle: " + slug));
          });
        };
        document.head.appendChild(sc);
      }
    });
  }

  // ---------------- Progress Helpers ----------------
  function chapterKey(courseSlug, chSlug) {
    return courseSlug + "/" + chSlug;
  }

  function isCompleted(courseSlug, chSlug) {
    return !!state.completed[chapterKey(courseSlug, chSlug)];
  }

  function isBookmarked(courseSlug, chSlug) {
    return !!state.bookmarks[chapterKey(courseSlug, chSlug)];
  }

  function courseProgress(course) {
    var total = course.chapters.length;
    var done = 0;
    course.chapters.forEach(function (ch) {
      if (isCompleted(course.slug, ch.slug)) done += 1;
    });
    var pct = total ? Math.round((done / total) * 100) : 0;
    return { done: done, total: total, pct: pct };
  }

  function overallProgress() {
    var total = 0;
    var done = 0;
    var startedCourses = 0;
    CATALOG.courses.forEach(function (c) {
      var p = courseProgress(c);
      total += p.total;
      done += p.done;
      if (p.done > 0) startedCourses += 1;
    });
    return {
      done: done,
      total: total,
      pct: total ? Math.round((done / total) * 100) : 0,
      startedCourses: startedCourses,
    };
  }

  // ---------------- Math & Mermaid Post-Render ----------------
  function renderMathInContainer(container) {
    if (!container) return;
    var nodes = container.querySelectorAll(".math-display, .math-inline");
    if (!nodes.length) return;

    if (typeof window.katex !== "undefined" && typeof window.renderMathInElement === "function") {
      nodes.forEach(function (el) {
        try {
          window.renderMathInElement(el, {
            delimiters: [
              { left: "$$", right: "$$", display: true },
              { left: "$", right: "$", display: false },
            ],
            throwOnError: false,
            strict: false,
          });
        } catch (err) {
          // keep fallback text if malformed LaTeX
        }
      });
    }
  }

  var mermaidCounter = 0;
  function renderMermaidInContainer(container) {
    if (!container || typeof window.mermaid === "undefined") return;
    var blocks = container.querySelectorAll("pre.mermaid");
    if (!blocks.length) return;

    try {
      window.mermaid.initialize({
        startOnLoad: false,
        securityLevel: "loose",
        theme: state.theme === "dark" ? "dark" : "neutral",
      });
    } catch (err) {
      return;
    }

    blocks.forEach(function (pre) {
      var src = pre.getAttribute("data-mermaid-src");
      if (!src) {
        src = pre.textContent || "";
        pre.setAttribute("data-mermaid-src", src);
      }
      var id = "rkr-mmd-" + (++mermaidCounter);
      try {
        var res = window.mermaid.render(id, src);
        if (res && typeof res.then === "function") {
          res.then(function (out) {
            if (out && out.svg) {
              var host = pre.parentElement;
              if (host) {
                var svgWrap = host.querySelector(".mermaid-rendered") || document.createElement("div");
                svgWrap.className = "mermaid-rendered";
                svgWrap.innerHTML = out.svg;
                pre.style.display = "none";
                if (!svgWrap.parentElement) host.appendChild(svgWrap);
              }
            }
          }).catch(function () {
            pre.style.display = "block";
          });
        }
      } catch (err) {
        pre.style.display = "block";
      }
    });
  }

  // ---------------- Route Parsing ----------------
  function parseRoute() {
    var rawHash = (window.location.hash || "#/").replace(/^#/, "");
    if (!rawHash.startsWith("/")) rawHash = "/" + rawHash;
    var parts = rawHash.split("?");
    var path = parts[0];
    var query = new URLSearchParams(parts[1] || "");
    var segs = path.split("/").filter(Boolean);
    return { path: path, segs: segs, query: query };
  }

  function updateActiveNav(routeKey) {
    document.querySelectorAll(".main-nav .nav-pill").forEach(function (el) {
      el.classList.toggle("active", el.getAttribute("data-route") === routeKey);
    });
  }

  var stage = document.getElementById("app-stage");
  var activeReaderContext = null;

  // ---------------- View 1: Atlas Home (#/) ----------------
  function renderHome() {
    activeReaderContext = null;
    updateActiveNav("home");
    var ov = overallProgress();
    var masteredCards = Object.keys(state.flashcards).filter(function (id) {
      return state.flashcards[id] && state.flashcards[id].box === 3;
    }).length;

    var continueHtml = "";
    if (state.lastVisited && COURSE_MAP[state.lastVisited.courseSlug]) {
      var lc = COURSE_MAP[state.lastVisited.courseSlug];
      var lch = lc.chapters.find(function (x) { return x.slug === state.lastVisited.chapterSlug; }) || lc.chapters[0];
      if (lch) {
        continueHtml =
          '<div class="continue-strip">' +
          '<div><div style="font-size:12px;font-weight:700;color:var(--accent);text-transform:uppercase;">Continue Reading</div>' +
          '<div style="font-weight:700;font-size:16px;margin-top:2px;">' + esc(lc.shortTitle) + " · " + esc(lch.title) + "</div></div>" +
          '<a class="btn btn-primary" href="#/course/' + esc(lc.slug) + "/" + esc(lch.slug) + '">Resume Chapter →</a>' +
          "</div>";
      }
    }

    var pillarsHtml = CATALOG.pillars.map(function (pillar) {
      var accent = pillarAccent(pillar.id);
      var cards = pillar.courses.map(function (cslug) {
        var c = COURSE_MAP[cslug];
        if (!c) return "";
        var pr = courseProgress(c);
        var firstCh = c.chapters[0] ? c.chapters[0].slug : "";
        return (
          '<article class="course-card" style="--pillar-color:' + esc(accent) + '">' +
          "<div>" +
          "<h3>" + esc(c.title) + "</h3>" +
          '<p class="course-tagline">' + esc(c.tagline) + "</p>" +
          '<div class="course-meta">' + c.chapterCount + " chapters · ~" + c.wordCount.toLocaleString() + " words · ~" + Math.round(c.readMinutes / 60) + " hrs</div>" +
          "</div>" +
          "<div>" +
          '<div style="display:flex;justify-content:space-between;font-size:12px;color:var(--ink-muted);margin-bottom:5px;">' +
          "<span>Mastery</span><span>" + pr.done + "/" + pr.total + " (" + pr.pct + "%)</span>" +
          "</div>" +
          '<div class="progress-track"><div class="progress-fill" style="width:' + pr.pct + "%;background:" + esc(accent) + '"></div></div>' +
          '<div class="course-card-actions">' +
          '<a class="btn btn-primary btn-sm" href="#/course/' + esc(c.slug) + "/" + esc(firstCh) + '">Open Reader</a>' +
          '<a class="btn btn-sm" href="#/labs/' + esc(c.slug) + '">Interactive Lab</a>' +
          "</div>" +
          "</div>" +
          "</article>"
        );
      }).join("");

      return (
        '<section class="pillar-section">' +
        '<div class="pillar-header">' +
        '<div class="pillar-title-row">' +
        '<span class="pillar-icon" style="background:' + esc(accent) + '" aria-hidden="true">' + esc(pillar.icon) + "</span>" +
        "<div><h2>" + esc(pillar.title) + "</h2><p>" + esc(pillar.description) + "</p></div>" +
        "</div>" +
        "</div>" +
        '<div class="course-grid">' + cards + "</div>" +
        "</section>"
      );
    }).join("");

    stage.innerHTML =
      '<div class="container">' +
      '<section class="hero-banner">' +
      "<div>" +
      '<div class="hero-kicker">Unified ' + CATALOG.pillars.length + '-Pillar Knowledge Repository</div>' +
      "<h1>" + esc(CATALOG.site.title || "Ryan's Knowledge Repository") + "</h1>" +
      '<p class="hero-desc">All ' + CATALOG.stats.courses + ' learning journeys unified into one calm, offline-first polymath atlas — ' + CATALOG.stats.chapters + ' chapters, interactive simulations across every discipline, cross-domain concept bridges, unified glossary, and spaced review.</p>' +
      '<div class="hero-actions">' +
      '<a class="btn btn-primary" href="#/paths">Explore Interdisciplinary Paths</a>' +
      '<a class="btn" href="#/graph">Knowledge Graph</a>' +
      '<a class="btn" href="#/flashcards">Practice Flashcards</a>' +
      "</div>" +
      "</div>" +
      '<div class="stats-grid">' +
      '<div class="stat-card"><div class="stat-val">' + ov.done + " / " + ov.total + '</div><div class="stat-lbl">Chapters Completed (' + ov.pct + "%)</div></div>" +
      '<div class="stat-card"><div class="stat-val">' + CATALOG.stats.courses + '</div><div class="stat-lbl">Courses Across ' + CATALOG.pillars.length + ' Pillars</div></div>' +
      '<div class="stat-card"><div class="stat-val">' + CATALOG.stats.glossaryTerms.toLocaleString() + '</div><div class="stat-lbl">Glossary Terms (' + CATALOG.stats.glossaryBridges + " Bridges)</div></div>" +
      '<div class="stat-card"><div class="stat-val">' + masteredCards + " / " + FLASHCARDS.length + '</div><div class="stat-lbl">Flashcards Mastered</div></div>' +
      "</div>" +
      "</section>" +
      continueHtml +
      pillarsHtml +
      "</div>";
  }

  // ---------------- View 2: Unified Chapter Reader (#/course/:slug/:chapter) ----------------
  function renderReader(courseSlug, chSlug, query) {
    updateActiveNav("home");
    var cMeta = COURSE_MAP[courseSlug];
    if (!cMeta) {
      stage.innerHTML = '<div class="container"><h2>Course not found</h2><p><a href="#/">Return to Atlas</a></p></div>';
      return;
    }

    var targetChSlug = chSlug || (cMeta.chapters[0] && cMeta.chapters[0].slug);
    var chMeta = cMeta.chapters.find(function (x) { return x.slug === targetChSlug; }) || cMeta.chapters[0];
    targetChSlug = chMeta.slug;

    state.lastVisited = { courseSlug: courseSlug, chapterSlug: targetChSlug };
    saveState();

    stage.innerHTML = '<div class="container"><p style="color:var(--ink-muted)">Loading ' + esc(cMeta.title) + "...</p></div>";

    loadCourse(courseSlug)
      .then(function (courseData) {
        var chData = courseData.chapters.find(function (x) { return x.slug === targetChSlug; }) || courseData.chapters[0];
        var chIdx = courseData.chapters.indexOf(chData);
        var prevCh = chIdx > 0 ? courseData.chapters[chIdx - 1] : null;
        var nextCh = chIdx < courseData.chapters.length - 1 ? courseData.chapters[chIdx + 1] : null;
        var pillar = PILLAR_MAP[cMeta.pillar];
        var accent = pillarAccent(cMeta.pillar);
        var pr = courseProgress(cMeta);

        activeReaderContext = {
          courseSlug: courseSlug,
          chapterSlug: chData.slug,
        };

        var lastSec = null;
        var sidebarItems = cMeta.chapters.map(function (item) {
          var done = isCompleted(courseSlug, item.slug);
          var isAct = item.slug === chData.slug;
          var secHdr = "";
          if (item.section && item.section !== lastSec) {
            lastSec = item.section;
            secHdr = '<div class="sidebar-section-label">' + esc(item.section) + "</div>";
          }
          return (
            secHdr +
            '<a class="chapter-nav-item ' + (isAct ? "active" : "") + '" href="#/course/' + esc(courseSlug) + "/" + esc(item.slug) + '" data-ch-title="' + esc(item.title.toLowerCase()) + '">' +
            '<span class="ch-tick ' + (done ? "done" : "") + '">' + (done ? "✓" : item.index) + "</span>" +
            '<span>' + esc(item.title) + "</span>" +
            "</a>"
          );
        }).join("");

        var tocHtml = (chData.toc || []).map(function (t) {
          return '<a class="toc-link lvl-' + t.level + '" href="#/course/' + esc(courseSlug) + "/" + esc(chData.slug) + "?anchor=" + encodeURIComponent(t.id) + '" data-toc-id="' + esc(t.id) + '">' + esc(t.text) + "</a>";
        }).join("");

        var relatedHtml = "";
        if (chData.relatedChapters && chData.relatedChapters.length) {
          relatedHtml =
            '<section class="bridges-box">' +
            "<h3>Connected Concepts Across Other Courses</h3>" +
            '<div class="bridge-cards">' +
            chData.relatedChapters.map(function (rc) {
              return (
                '<a class="bridge-card" href="#/course/' + esc(rc.courseSlug) + "/" + esc(rc.chapterSlug) + '">' +
                '<span class="bridge-card-course">' + esc(rc.courseTitle) + "</span>" +
                '<span class="bridge-card-title">' + esc(rc.title) + "</span>" +
                '<span class="bridge-card-reason">' + esc(rc.reason) + "</span>" +
                "</a>"
              );
            }).join("") +
            "</div></section>";
        }

        var doneState = isCompleted(courseSlug, chData.slug);
        var bookmarkedState = isBookmarked(courseSlug, chData.slug);
        var savedNote = state.notes[chapterKey(courseSlug, chData.slug)] || "";

        stage.innerHTML =
          '<div class="reader-layout">' +
          '<div class="sidebar-backdrop" id="sidebar-backdrop"></div>' +
          '<aside class="reader-sidebar" id="reader-sidebar" aria-label="Course chapters">' +
          '<div class="sidebar-course-head">' +
          '<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">' +
          '<div style="font-size:11.5px;font-weight:700;color:' + esc(accent) + ';">' + esc(pillar ? pillar.shortTitle : "") + "</div>" +
          '<button type="button" class="btn-ghost-sm mobile-drawer-close" id="btn-drawer-close" aria-label="Close chapters drawer">✕</button>' +
          "</div>" +
          '<div class="sidebar-course-title">' + esc(cMeta.title) + "</div>" +
          '<div style="font-size:12px;color:var(--ink-muted);margin-bottom:6px;">' + pr.done + "/" + pr.total + " completed (" + pr.pct + "%)</div>" +
          '<div class="progress-track" style="margin-bottom:10px;"><div class="progress-fill" style="width:' + pr.pct + "%;background:" + esc(accent) + '"></div></div>' +
          '<a class="btn btn-sm" style="width:100%;justify-content:center;" href="#/labs/' + esc(courseSlug) + '">Open Course Interactive Lab</a>' +
          "</div>" +
          '<input type="search" id="sidebar-ch-filter" class="sidebar-filter" placeholder="Filter chapters..." />' +
          '<nav class="chapter-nav-list" id="sidebar-ch-list">' + sidebarItems + "</nav>" +
          "</aside>" +

          '<article class="reader-main" id="reader-main">' +
          '<div class="reader-article-wrap">' +
          '<div class="reader-crumb-bar">' +
          '<div><a href="#/">Atlas</a> / <span>' + esc(cMeta.shortTitle) + "</span> / <strong>Chapter " + chData.index + "</strong></div>" +
          "<div>~" + chData.readMinutes + " min read · " + chData.wordCount.toLocaleString() + " words</div>" +
          "</div>" +
          '<div class="reader-actions-bar">' +
          '<button type="button" id="btn-mark-complete" class="btn btn-sm ' + (doneState ? "btn-success" : "btn-primary") + '">' + (doneState ? "✓ Completed" : "Mark Chapter Complete") + "</button>" +
          '<button type="button" id="btn-bookmark" class="btn btn-sm">' + (bookmarkedState ? "★ Bookmarked" : "☆ Bookmark") + "</button>" +
          '<button type="button" id="btn-toggle-notes" class="btn btn-sm">' + (savedNote ? "Notes (" + savedNote.length + " chars)" : "Study Notes") + "</button>" +
          '<a class="btn btn-sm" href="#/labs/' + esc(courseSlug) + '">Interactive Lab ↗</a>' +
          "</div>" +
          '<div id="notes-drawer" class="notes-drawer ' + (savedNote ? "" : "hidden") + '">' +
          '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">' +
          '<strong style="font-size:13.5px;">Personal Study Notes (auto-saved offline)</strong>' +
          '<span id="notes-status" style="font-size:12px;color:var(--ink-muted);">Saved</span>' +
          "</div>" +
          '<textarea id="chapter-notes-input" placeholder="Jot down insights, questions, or connections for this chapter...">' + esc(savedNote) + "</textarea>" +
          "</div>" +
          '<div class="article-body" id="article-body">' + chData.html + "</div>" +
          relatedHtml +
          '<nav class="chapter-footer-nav" aria-label="Chapter navigation">' +
          (prevCh
            ? '<a class="pager-card prev" href="#/course/' + esc(courseSlug) + "/" + esc(prevCh.slug) + '"><span class="pager-dir">← Previous</span><span class="pager-title">' + esc(prevCh.title) + "</span></a>"
            : "<div></div>") +
          (nextCh
            ? '<a class="pager-card next" href="#/course/' + esc(courseSlug) + "/" + esc(nextCh.slug) + '"><span class="pager-dir">Next →</span><span class="pager-title">' + esc(nextCh.title) + "</span></a>"
            : "<div></div>") +
          "</nav>" +
          "</div>" +
          "</article>" +

          '<aside class="reader-toc" aria-label="On this page">' +
          '<div class="toc-heading">On This Page</div>' +
          (tocHtml || '<div style="color:var(--ink-muted);font-size:12px;">No subsections</div>') +
          "</aside>" +
          "</div>";

        var articleEl = document.getElementById("article-body");
        renderMathInContainer(articleEl);
        renderMermaidInContainer(articleEl);

        // Scroll to requested anchor or top
        var anchor = query.get("anchor");
        if (anchor) {
          setTimeout(function () {
            var target = document.getElementById(anchor) || document.querySelector('[name="' + CSS.escape(anchor) + '"]');
            if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
          }, 50);
        } else {
          window.scrollTo(0, 0);
        }

        // Mobile drawer backdrop close
        var backdropEl = document.getElementById("sidebar-backdrop");
        var sidebarEl = document.getElementById("reader-sidebar");
        function closeMobileSidebar() {
          if (sidebarEl) sidebarEl.classList.remove("open");
          if (backdropEl) backdropEl.classList.remove("open");
        }
        var closeDrawerBtn = document.getElementById("btn-drawer-close");
        if (backdropEl) {
          backdropEl.addEventListener("click", closeMobileSidebar);
        }
        if (closeDrawerBtn) {
          closeDrawerBtn.addEventListener("click", closeMobileSidebar);
        }
        document.querySelectorAll("#sidebar-ch-list .chapter-nav-item").forEach(function (item) {
          item.addEventListener("click", closeMobileSidebar);
        });

        // Sidebar filter
        var filterInput = document.getElementById("sidebar-ch-filter");
        if (filterInput) {
          filterInput.addEventListener("input", function () {
            var q = filterInput.value.trim().toLowerCase();
            document.querySelectorAll("#sidebar-ch-list .sidebar-section-label").forEach(function (lbl) {
              lbl.style.display = q ? "none" : "";
            });
            document.querySelectorAll("#sidebar-ch-list .chapter-nav-item").forEach(function (el) {
              var t = el.getAttribute("data-ch-title") || "";
              el.style.display = !q || t.indexOf(q) !== -1 ? "" : "none";
            });
          });
        }

        // Mark Complete
        document.getElementById("btn-mark-complete").addEventListener("click", function () {
          var key = chapterKey(courseSlug, chData.slug);
          if (state.completed[key]) {
            delete state.completed[key];
            showToast("Marked incomplete");
          } else {
            state.completed[key] = true;
            showToast("Chapter marked complete!");
          }
          saveState();
          renderReader(courseSlug, chData.slug, query);
        });

        // Bookmark
        document.getElementById("btn-bookmark").addEventListener("click", function () {
          var key = chapterKey(courseSlug, chData.slug);
          if (state.bookmarks[key]) {
            delete state.bookmarks[key];
            showToast("Bookmark removed");
          } else {
            state.bookmarks[key] = Date.now();
            showToast("Chapter bookmarked");
          }
          saveState();
          var btn = document.getElementById("btn-bookmark");
          if (btn) btn.textContent = state.bookmarks[key] ? "★ Bookmarked" : "☆ Bookmark";
        });

        // Notes drawer
        document.getElementById("btn-toggle-notes").addEventListener("click", function () {
          document.getElementById("notes-drawer").classList.toggle("hidden");
        });
        var notesEl = document.getElementById("chapter-notes-input");
        notesEl.addEventListener("input", function () {
          var key = chapterKey(courseSlug, chData.slug);
          var val = notesEl.value;
          if (val.trim()) {
            state.notes[key] = val;
          } else {
            delete state.notes[key];
          }
          saveState();
          var st = document.getElementById("notes-status");
          if (st) st.textContent = "Saved";
        });

        // Smooth scroll for same-page TOC & anchor links
        document.querySelectorAll(".reader-toc a[data-toc-id], .article-body a[data-anchor]").forEach(function (a) {
          a.addEventListener("click", function (ev) {
            var aid = a.getAttribute("data-toc-id") || a.getAttribute("data-anchor");
            var href = a.getAttribute("href") || "";
            if (aid && (a.hasAttribute("data-toc-id") || href.indexOf("#/course/" + courseSlug + "/" + chData.slug) === 0)) {
              var t = document.getElementById(aid) || document.querySelector('[name="' + CSS.escape(aid) + '"]');
              if (t) {
                ev.preventDefault();
                t.scrollIntoView({ behavior: "smooth", block: "start" });
              }
            }
          });
        });
      })
      .catch(function (err) {
        stage.innerHTML = '<div class="container"><h2>Failed to load course</h2><p>' + esc(err.message) + "</p></div>";
      });
  }

  // ---------------- View 3: Labs Gallery & Embedded Workspace (#/labs) ----------------
  function renderLabs(courseSlug) {
    activeReaderContext = null;
    updateActiveNav("labs");

    if (!courseSlug || !COURSE_MAP[courseSlug]) {
      var sections = CATALOG.pillars.map(function (pillar) {
        var accent = pillarAccent(pillar.id);
        var cards = pillar.courses.map(function (slug) {
          var c = COURSE_MAP[slug];
          return (
            '<article class="course-card" style="--pillar-color:' + esc(accent) + '">' +
            "<div><h3>" + esc(c.labTitle) + "</h3>" +
            '<p class="course-tagline">' + esc(c.labDescription) + "</p></div>" +
            '<div class="course-card-actions">' +
            '<a class="btn btn-primary btn-sm" href="#/labs/' + esc(c.slug) + '">Launch Embedded Lab</a>' +
            '<a class="btn btn-sm" href="' + esc(c.labUrl) + '" target="_blank" rel="noopener">Pop Out ↗</a>' +
            "</div></article>"
          );
        }).join("");
        return '<section class="pillar-section"><h2>' + esc(pillar.title) + '</h2><div class="course-grid">' + cards + "</div></section>";
      }).join("");

      stage.innerHTML =
        '<div class="container">' +
        '<h1 style="font-family:Georgia,serif;margin-top:0;">Interactive Simulations & Labs Gallery</h1>' +
        '<p style="color:var(--ink-muted);margin-bottom:24px;">All ' + CATALOG.courses.length + ' courses include hands-on interactive sandboxes, simulations, timelines, and visualizers running 100% offline.</p>' +
        sections +
        "</div>";
      return;
    }

    var c = COURSE_MAP[courseSlug];
    var opts = CATALOG.courses.map(function (item) {
      return '<option value="' + esc(item.slug) + '"' + (item.slug === courseSlug ? " selected" : "") + ">" + esc(item.shortTitle) + " — " + esc(item.labTitle) + "</option>";
    }).join("");

    var embedSrc = c.labUrl + "?embed=labs&theme=" + encodeURIComponent(state.theme || "light");
    var firstCh = c.chapters[0] ? c.chapters[0].slug : "";

    stage.innerHTML =
      '<div class="lab-workspace">' +
      '<div class="lab-toolbar">' +
      '<div class="lab-toolbar-left">' +
      '<a class="btn btn-sm" href="#/labs">All Labs</a>' +
      '<select id="lab-course-switch" class="lab-select" aria-label="Switch course lab">' + opts + "</select>" +
      '<a class="btn btn-sm" href="#/course/' + esc(c.slug) + "/" + esc(firstCh) + '">Back to Reader</a>' +
      "</div>" +
      '<div class="lab-toolbar-right">' +
      '<button type="button" class="btn btn-sm" id="btn-lab-reload">Reload Lab</button>' +
      '<a class="btn btn-primary btn-sm" href="' + esc(c.labUrl) + '" target="_blank" rel="noopener">Pop Out Full App ↗</a>' +
      "</div>" +
      "</div>" +
      '<iframe id="rkr-lab-iframe" class="lab-iframe" title="' + esc(c.labTitle) + '" src="' + esc(embedSrc) + '"></iframe>' +
      "</div>";

    document.getElementById("lab-course-switch").addEventListener("change", function (ev) {
      window.location.hash = "#/labs/" + ev.target.value;
    });
    document.getElementById("btn-lab-reload").addEventListener("click", function () {
      var fr = document.getElementById("rkr-lab-iframe");
      if (fr) fr.src = c.labUrl + "?embed=labs&theme=" + encodeURIComponent(state.theme || "light") + "&t=" + Date.now();
    });
  }

  // ---------------- View 4: Unified Master Glossary (#/glossary) ----------------
  function renderGlossary() {
    activeReaderContext = null;
    updateActiveNav("glossary");

    var letters = ["ALL", "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"];
    var courseOpts = ['<option value="ALL">All ' + CATALOG.courses.length + ' Courses</option>'].concat(
      CATALOG.courses.map(function (c) {
        return '<option value="' + esc(c.slug) + '">' + esc(c.shortTitle) + "</option>";
      })
    ).join("");

    stage.innerHTML =
      '<div class="container">' +
      '<h1 style="font-family:Georgia,serif;margin-top:0;">Unified Master Glossary</h1>' +
      '<p style="color:var(--ink-muted);">' + GLOSSARY.length.toLocaleString() + " plain-English concepts across all " + CATALOG.courses.length + " courses, highlighting <strong>" + CATALOG.stats.glossaryBridges + " cross-domain bridge concepts</strong> shared across multiple disciplines.</p>" +
      '<div class="toolbar-row">' +
      '<input type="search" id="gloss-search" class="input-field" style="flex:1;min-width:220px;" placeholder="Filter glossary terms or definitions..." />' +
      '<select id="gloss-course" class="input-field">' + courseOpts + "</select>" +
      '<label style="display:inline-flex;align-items:center;gap:6px;font-size:13.5px;font-weight:600;cursor:pointer;">' +
      '<input type="checkbox" id="gloss-bridges-only" /> Cross-Domain Bridges Only' +
      "</label>" +
      "</div>" +
      '<div class="az-bar" id="gloss-az">' +
      letters.map(function (l, i) {
        return '<button type="button" class="az-btn ' + (i === 0 ? "active" : "") + '" data-az="' + l + '">' + l + "</button>";
      }).join("") +
      "</div>" +
      '<div id="gloss-count" style="font-size:13px;color:var(--ink-muted);margin-bottom:12px;"></div>' +
      '<div id="gloss-list" class="glossary-list"></div>' +
      "</div>";

    var activeLetter = "ALL";
    var searchEl = document.getElementById("gloss-search");
    var courseEl = document.getElementById("gloss-course");
    var bridgesEl = document.getElementById("gloss-bridges-only");

    function updateGlossaryList() {
      var q = searchEl.value.trim().toLowerCase();
      var cf = courseEl.value;
      var onlyBridges = bridgesEl.checked;

      var filtered = GLOSSARY.filter(function (g) {
        if (onlyBridges && !g.isBridge) return false;
        if (cf !== "ALL" && g.courses.indexOf(cf) === -1) return false;
        if (activeLetter !== "ALL") {
          var firstCh = (g.term || "").trim().charAt(0).toUpperCase();
          if (firstCh !== activeLetter) return false;
        }
        if (q) {
          var hay = (g.term + " " + g.entries.map(function (e) { return e.definition; }).join(" ")).toLowerCase();
          if (hay.indexOf(q) === -1) return false;
        }
        return true;
      });

      document.getElementById("gloss-count").textContent = "Showing " + filtered.length + " of " + GLOSSARY.length + " terms";
      var shown = filtered.slice(0, 180);
      var html = shown.map(function (g) {
        var badges = (g.isBridge ? '<span class="badge badge-bridge">Cross-Domain Bridge (' + g.courses.length + " courses)</span> " : "") +
          g.entries.map(function (e) { return '<span class="badge">' + esc(e.courseTitle) + "</span>"; }).join(" ");
        var defs = g.entries.map(function (e) {
          return (
            '<div class="glossary-entry-row">' +
            "<strong>" + esc(e.courseTitle) + ":</strong> " + esc(e.definition) +
            ' <a href="#/course/' + esc(e.courseSlug) + "/" + esc(e.chapterSlug) + '" style="font-size:12px;margin-left:6px;">[Open]</a>' +
            "</div>"
          );
        }).join("");
        return (
          '<article class="glossary-card">' +
          '<div class="glossary-card-head"><span class="glossary-term">' + esc(g.term) + "</span><div>" + badges + "</div></div>" +
          defs +
          "</article>"
        );
      }).join("");

      if (filtered.length > shown.length) {
        html += '<p style="text-align:center;color:var(--ink-muted);margin-top:14px;">Showing first ' + shown.length + " matches — refine filter or A–Z letter to narrow further.</p>";
      }
      document.getElementById("gloss-list").innerHTML = html || '<p style="color:var(--ink-muted);">No matching terms found.</p>';
    }

    document.querySelectorAll("#gloss-az .az-btn").forEach(function (btn) {
      btn.addEventListener("click", function () {
        activeLetter = btn.getAttribute("data-az");
        document.querySelectorAll("#gloss-az .az-btn").forEach(function (b) {
          b.classList.toggle("active", b === btn);
        });
        updateGlossaryList();
      });
    });
    searchEl.addEventListener("input", updateGlossaryList);
    courseEl.addEventListener("change", updateGlossaryList);
    bridgesEl.addEventListener("change", updateGlossaryList);
    updateGlossaryList();
  }

  // ---------------- View 5: Interactive Knowledge Graph (#/graph) ----------------
  function renderGraph() {
    activeReaderContext = null;
    updateActiveNav("graph");

    var bridges = GRAPH.bridges || [];
    var courses = CATALOG.courses;
    var selectedType = "bridge";
    var selectedId = bridges[0] ? bridges[0].id : "";
    var filterPillar = "ALL";

    var svgW = 960;
    var svgH = Math.max(760, Math.max(courses.length * 36, bridges.length * 29) + 70);

    var coursePos = {};
    courses.forEach(function (c, i) {
      var y = 48 + i * ((svgH - 96) / Math.max(1, courses.length - 1));
      coursePos[c.slug] = { x: 210, y: y, course: c };
    });

    var bridgePos = {};
    bridges.forEach(function (b, i) {
      var y = 36 + i * ((svgH - 72) / Math.max(1, bridges.length - 1));
      bridgePos[b.id] = { x: 675, y: y, bridge: b };
    });

    function buildSvg() {
      var edgesSvg = [];
      bridges.forEach(function (b) {
        var bp = bridgePos[b.id];
        b.courses.forEach(function (cs) {
          var cp = coursePos[cs];
          if (!cp) return;
          if (filterPillar !== "ALL" && cp.course.pillar !== filterPillar) return;
          var isLit =
            (selectedType === "bridge" && selectedId === b.id) ||
            (selectedType === "course" && selectedId === cs);
          var stroke = isLit ? pillarAccent(cp.course.pillar) : "var(--border)";
          var opacity = isLit ? "0.92" : "0.35";
          var sw = isLit ? "2.4" : "1.1";
          var mx = (cp.x + bp.x) / 2;
          edgesSvg.push(
            '<path d="M ' + (cp.x + 12) + " " + cp.y + " C " + mx + " " + cp.y + ", " + mx + " " + bp.y + ", " + (bp.x - 10) + " " + bp.y +
            '" fill="none" stroke="' + stroke + '" stroke-width="' + sw + '" opacity="' + opacity + '" />'
          );
        });
      });

      var courseNodes = courses.map(function (c) {
        if (filterPillar !== "ALL" && c.pillar !== filterPillar) return "";
        var pos = coursePos[c.slug];
        var acc = pillarAccent(c.pillar);
        var active = selectedType === "course" && selectedId === c.slug;
        return (
          '<g class="graph-node" data-gtype="course" data-gid="' + esc(c.slug) + '">' +
          '<rect x="18" y="' + (pos.y - 14) + '" width="198" height="28" rx="8" fill="' + (active ? acc : "var(--bg-subtle)") + '" stroke="' + acc + '" stroke-width="' + (active ? 2.2 : 1.3) + '" />' +
          '<text x="30" y="' + (pos.y + 4) + '" font-size="12" font-weight="600" fill="' + (active ? "#ffffff" : "var(--ink)") + '">' + esc(c.shortTitle) + "</text>" +
          "</g>"
        );
      }).join("");

      var bridgeNodes = bridges.map(function (b) {
        var pos = bridgePos[b.id];
        var matchesCourse = selectedType === "course" && b.courses.indexOf(selectedId) !== -1;
        var active = (selectedType === "bridge" && selectedId === b.id) || matchesCourse;
        return (
          '<g class="graph-node" data-gtype="bridge" data-gid="' + esc(b.id) + '">' +
          '<rect x="' + (pos.x - 8) + '" y="' + (pos.y - 11) + '" width="268" height="22" rx="7" fill="' + (active ? "var(--accent)" : "var(--bg-subtle)") + '" stroke="' + (active ? "var(--accent)" : "var(--border)") + '" stroke-width="1.2" />' +
          '<text x="' + (pos.x + 2) + '" y="' + (pos.y + 4) + '" font-size="11.5" font-weight="600" fill="' + (active ? "#ffffff" : "var(--ink)") + '">' + esc(b.title) + "</text>" +
          "</g>"
        );
      }).join("");

      return (
        '<svg class="graph-svg" viewBox="0 0 ' + svgW + " " + svgH + '" role="img" aria-label="Cross-domain knowledge graph">' +
        '<text x="18" y="20" font-size="11" font-weight="700" fill="var(--ink-muted)">' + courses.length + ' COURSES (CLICK TO FOCUS)</text>' +
        '<text x="668" y="20" font-size="11" font-weight="700" fill="var(--ink-muted)">' + bridges.length + ' CROSS-DOMAIN BRIDGES</text>' +
        edgesSvg.join("") +
        courseNodes +
        bridgeNodes +
        "</svg>"
      );
    }

    function buildInspector() {
      if (selectedType === "course") {
        var c = COURSE_MAP[selectedId];
        if (!c) return "";
        var connectedBridges = bridges.filter(function (b) { return b.courses.indexOf(c.slug) !== -1; });
        return (
          '<span class="badge">' + esc(PILLAR_MAP[c.pillar].shortTitle) + "</span>" +
          '<h3 style="font-family:Georgia,serif;margin:10px 0 6px;">' + esc(c.title) + "</h3>" +
          '<p style="font-size:13.5px;color:var(--ink-muted);">' + esc(c.tagline) + "</p>" +
          '<div style="display:flex;gap:8px;margin-bottom:14px;">' +
          '<a class="btn btn-primary btn-sm" href="#/course/' + esc(c.slug) + '">Open Reader</a>' +
          '<a class="btn btn-sm" href="#/labs/' + esc(c.slug) + '">Open Lab</a>' +
          "</div>" +
          '<strong style="font-size:12.5px;text-transform:uppercase;color:var(--ink-muted);">Connected Bridges (' + connectedBridges.length + ")</strong>" +
          '<div style="display:flex;flex-direction:column;gap:6px;margin-top:8px;">' +
          connectedBridges.map(function (b) {
            return '<button type="button" class="btn btn-sm graph-jump-bridge" data-bid="' + esc(b.id) + '" style="justify-content:flex-start;text-align:left;">' + esc(b.title) + "</button>";
          }).join("") +
          "</div>"
        );
      }

      var b = bridges.find(function (x) { return x.id === selectedId; }) || bridges[0];
      if (!b) return "";
      return (
        '<span class="badge badge-bridge">Cross-Domain Bridge</span>' +
        '<h3 style="font-family:Georgia,serif;margin:10px 0 6px;">' + esc(b.title) + "</h3>" +
        '<p style="font-size:13.5px;color:var(--ink-muted);">' + esc(b.summary) + "</p>" +
        '<strong style="font-size:12.5px;text-transform:uppercase;color:var(--ink-muted);">Linked Courses & Chapters</strong>' +
        '<div style="display:flex;flex-direction:column;gap:8px;margin-top:8px;">' +
        b.links.map(function (lnk) {
          var cm = COURSE_MAP[lnk.courseSlug];
          var href = "#/course/" + esc(lnk.courseSlug) + (lnk.chapterSlug ? "/" + esc(lnk.chapterSlug) : "");
          return (
            '<a class="bridge-card" href="' + href + '">' +
            '<span class="bridge-card-course">' + esc(cm ? cm.shortTitle : lnk.courseSlug) + "</span>" +
            '<span class="bridge-card-title">' + esc(lnk.chapterTitle || "Explore Course") + "</span>" +
            "</a>"
          );
        }).join("") +
        "</div>"
      );
    }

    var pillarBtns = ['<button type="button" class="btn btn-sm ' + (filterPillar === "ALL" ? "btn-primary" : "") + '" data-gpillar="ALL">All Pillars</button>'].concat(
      CATALOG.pillars.map(function (p) {
        return '<button type="button" class="btn btn-sm" data-gpillar="' + esc(p.id) + '">' + esc(p.shortTitle) + "</button>";
      })
    ).join("");

    stage.innerHTML =
      '<div class="container">' +
      '<h1 style="font-family:Georgia,serif;margin-top:0;">Interactive Knowledge Graph</h1>' +
      '<p style="color:var(--ink-muted);">Click any Course or Bridge Concept to inspect how ideas weave across Math, Computing &amp; AI, Physics, Chemistry, Biology, Psychology, Economics, History, and Rhetoric.</p>' +
      '<div class="toolbar-row" id="graph-pillar-bar">' + pillarBtns + "</div>" +
      '<div class="graph-layout">' +
      '<div class="graph-canvas-wrap" id="graph-canvas-wrap"></div>' +
      '<aside class="graph-inspector" id="graph-inspector"></aside>' +
      "</div>" +
      "</div>";

    function repaintGraph() {
      document.getElementById("graph-canvas-wrap").innerHTML = buildSvg();
      document.getElementById("graph-inspector").innerHTML = buildInspector();
      document.querySelectorAll(".graph-node").forEach(function (node) {
        node.addEventListener("click", function () {
          selectedType = node.getAttribute("data-gtype");
          selectedId = node.getAttribute("data-gid");
          repaintGraph();
        });
      });
      document.querySelectorAll(".graph-jump-bridge").forEach(function (btn) {
        btn.addEventListener("click", function () {
          selectedType = "bridge";
          selectedId = btn.getAttribute("data-bid");
          repaintGraph();
        });
      });
    }

    document.querySelectorAll("#graph-pillar-bar [data-gpillar]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        filterPillar = btn.getAttribute("data-gpillar");
        document.querySelectorAll("#graph-pillar-bar [data-gpillar]").forEach(function (b) {
          b.classList.toggle("btn-primary", b === btn);
        });
        repaintGraph();
      });
    });

    repaintGraph();
  }

  // ---------------- View 6: Interdisciplinary Learning Paths (#/paths) ----------------
  function renderPaths() {
    activeReaderContext = null;
    updateActiveNav("paths");

    var cards = CATALOG.learningPaths.map(function (lp) {
      var doneCount = 0;
      var rows = lp.milestones.map(function (ms, idx) {
        var cm = COURSE_MAP[ms.course];
        var ch = cm && cm.chapters.find(function (x) { return x.slug === ms.chapter; });
        var done = isCompleted(ms.course, ms.chapter);
        if (done) doneCount += 1;
        return (
          '<div class="milestone-row">' +
          '<div style="display:flex;align-items:flex-start;gap:10px;">' +
          '<span class="ch-tick ' + (done ? "done" : "") + '">' + (done ? "✓" : idx + 1) + "</span>" +
          "<div>" +
          '<div style="font-size:12px;font-weight:700;color:' + esc(pillarAccent(cm ? cm.pillar : "")) + ';">' + esc(cm ? cm.shortTitle : ms.course) + "</div>" +
          '<div style="font-weight:600;font-size:14.5px;">' + esc(ch ? ch.title : ms.chapter) + "</div>" +
          '<div style="font-size:13px;color:var(--ink-muted);">' + esc(ms.note) + "</div>" +
          "</div>" +
          "</div>" +
          '<a class="btn btn-sm" href="#/course/' + esc(ms.course) + "/" + esc(ms.chapter) + '">Read →</a>' +
          "</div>"
        );
      }).join("");
      var pct = lp.milestones.length ? Math.round((doneCount / lp.milestones.length) * 100) : 0;

      return (
        '<section class="path-card">' +
        '<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-start;gap:12px;">' +
        "<div>" +
        '<h2 style="font-family:Georgia,serif;margin:0 0 4px;">' + esc(lp.title) + "</h2>" +
        '<div style="font-size:13.5px;font-weight:600;color:var(--accent);">' + esc(lp.subtitle) + "</div>" +
        '<p style="margin:6px 0 0;color:var(--ink-muted);font-size:14px;">' + esc(lp.description) + "</p>" +
        "</div>" +
        '<span class="badge ' + (pct === 100 ? "badge-done" : "") + '">' + doneCount + "/" + lp.milestones.length + " (" + pct + "%)</span>" +
        "</div>" +
        '<div class="progress-track" style="margin-top:12px;"><div class="progress-fill" style="width:' + pct + '%"></div></div>' +
        '<div class="milestone-list">' + rows + "</div>" +
        "</section>"
      );
    }).join("");

    stage.innerHTML =
      '<div class="container-narrow">' +
      '<h1 style="font-family:Georgia,serif;margin-top:0;">Interdisciplinary Learning Paths</h1>' +
      '<p style="color:var(--ink-muted);margin-bottom:24px;">' + CATALOG.learningPaths.length + ' curated routes weaving across all ' + CATALOG.pillars.length + ' Pillars so ideas reinforce each other naturally.</p>' +
      cards +
      "</div>";
  }

  // ---------------- View 7: Spaced-Review Flashcards (#/flashcards) ----------------
  var activeFlashcardsController = null;
  function renderFlashcards() {
    activeReaderContext = null;
    updateActiveNav("flashcards");

    var courseOpts = ['<option value="ALL">All ' + CATALOG.courses.length + ' Courses</option>'].concat(
      CATALOG.courses.map(function (c) {
        return '<option value="' + esc(c.slug) + '">' + esc(c.shortTitle) + "</option>";
      })
    ).join("");

    stage.innerHTML =
      '<div class="container-narrow">' +
      '<h1 style="font-family:Georgia,serif;margin-top:0;">Spaced-Review Flashcards</h1>' +
      '<p style="color:var(--ink-muted);">Built from all ' + CATALOG.courses.length + ' glossaries plus quizzes (' + FLASHCARDS.length.toLocaleString() + ' cards). Press <kbd>Space</kbd> to flip, <kbd>1</kbd> / <kbd>2</kbd> / <kbd>3</kbd> to rate.</p>' +
      '<div class="toolbar-row">' +
      '<select id="fc-course" class="input-field">' + courseOpts + "</select>" +
      '<select id="fc-mode" class="input-field">' +
      '<option value="all">All Cards</option>' +
      '<option value="due">Needs Review / Unseen</option>' +
      '<option value="bridges">Cross-Domain Bridges Only</option>' +
      '<option value="quiz">Quiz & Challenge Cards</option>' +
      "</select>" +
      '<button type="button" class="btn btn-sm" id="fc-shuffle">Shuffle</button>' +
      "</div>" +
      '<div id="fc-stats" style="font-size:13px;color:var(--ink-muted);margin-bottom:14px;"></div>' +
      '<div id="fc-stage" class="flashcard-stage"></div>' +
      "</div>";

    var deck = [];
    var idx = 0;
    var flipped = false;

    function rebuildDeck() {
      var cf = document.getElementById("fc-course").value;
      var mode = document.getElementById("fc-mode").value;
      deck = FLASHCARDS.filter(function (card) {
        if (cf !== "ALL" && card.courses.indexOf(cf) === -1) return false;
        if (mode === "bridges" && !card.isBridge) return false;
        if (mode === "quiz" && card.kind !== "quiz") return false;
        if (mode === "due") {
          var st = state.flashcards[card.id];
          if (st && st.box === 3) return false;
        }
        return true;
      });
      // Sort lower boxes / unseen first
      deck.sort(function (a, b) {
        var ba = (state.flashcards[a.id] && state.flashcards[a.id].box) || 0;
        var bb = (state.flashcards[b.id] && state.flashcards[b.id].box) || 0;
        return ba - bb;
      });
      idx = 0;
      flipped = false;
      paintCard();
    }

    function rateCard(box) {
      if (!deck.length) return;
      var card = deck[idx];
      state.flashcards[card.id] = { box: box, updatedAt: Date.now() };
      saveState();
      idx = (idx + 1) % deck.length;
      flipped = false;
      paintCard();
    }

    function paintCard() {
      var statsEl = document.getElementById("fc-stats");
      var boxEl = document.getElementById("fc-stage");
      if (!boxEl) return;

      var mastered = deck.filter(function (c) { return state.flashcards[c.id] && state.flashcards[c.id].box === 3; }).length;
      statsEl.textContent = "Deck: " + deck.length + " cards · Mastered in current filter: " + mastered;

      if (!deck.length) {
        boxEl.innerHTML = '<div class="flashcard-box"><div class="flashcard-front">No cards match this filter!</div><p style="color:var(--ink-muted);">Try switching to "All Cards" or another course.</p></div>';
        return;
      }

      var card = deck[idx];
      var curBox = (state.flashcards[card.id] && state.flashcards[card.id].box) || 0;
      var boxLabel = curBox === 3 ? "Mastered" : curBox === 2 ? "Getting There" : curBox === 1 ? "Still Learning" : "New";

      boxEl.innerHTML =
        '<div class="flashcard-box" id="fc-card-surface" tabindex="0">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">' +
        '<span class="badge">' + esc(card.hint) + "</span>" +
        '<span class="badge ' + (curBox === 3 ? "badge-done" : "") + '">Card ' + (idx + 1) + "/" + deck.length + " · " + boxLabel + "</span>" +
        "</div>" +
        '<div class="flashcard-front">' + esc(card.front) + "</div>" +
        (flipped
          ? '<div class="flashcard-back">' + esc(card.back) + "</div>"
          : '<div style="font-size:13px;color:var(--ink-muted);">Click card or press Space to reveal answer</div>') +
        "</div>" +
        '<div class="flashcard-controls">' +
        (flipped
          ? '<button type="button" class="btn btn-sm" id="fc-rate-1">1 · Still Learning</button>' +
            '<button type="button" class="btn btn-sm" id="fc-rate-2">2 · Getting There</button>' +
            '<button type="button" class="btn btn-success btn-sm" id="fc-rate-3">3 · Mastered</button>'
          : '<button type="button" class="btn btn-primary" id="fc-flip-btn">Reveal Answer (Space)</button>') +
        '<button type="button" class="btn btn-ghost btn-sm" id="fc-skip-btn">Skip →</button>' +
        "</div>";

      document.getElementById("fc-card-surface").addEventListener("click", function () {
        flipped = !flipped;
        paintCard();
      });
      var flipBtn = document.getElementById("fc-flip-btn");
      if (flipBtn) {
        flipBtn.addEventListener("click", function () {
          flipped = true;
          paintCard();
        });
      }
      var r1 = document.getElementById("fc-rate-1");
      var r2 = document.getElementById("fc-rate-2");
      var r3 = document.getElementById("fc-rate-3");
      if (r1) r1.addEventListener("click", function () { rateCard(1); });
      if (r2) r2.addEventListener("click", function () { rateCard(2); });
      if (r3) r3.addEventListener("click", function () { rateCard(3); });
      document.getElementById("fc-skip-btn").addEventListener("click", function () {
        idx = (idx + 1) % deck.length;
        flipped = false;
        paintCard();
      });
    }

    activeFlashcardsController = {
      isActive: function () { return window.location.hash.indexOf("#/flashcards") === 0; },
      flip: function () { flipped = !flipped; paintCard(); },
      rate: rateCard,
    };

    document.getElementById("fc-course").addEventListener("change", rebuildDeck);
    document.getElementById("fc-mode").addEventListener("change", rebuildDeck);
    document.getElementById("fc-shuffle").addEventListener("click", function () {
      for (var i = deck.length - 1; i > 0; i--) {
        var j = Math.floor(Math.random() * (i + 1));
        var tmp = deck[i];
        deck[i] = deck[j];
        deck[j] = tmp;
      }
      idx = 0;
      flipped = false;
      paintCard();
      showToast("Deck shuffled");
    });

    rebuildDeck();
  }

  // ---------------- View 8: Dashboard, Bookmarks, Notes & Backup (#/dashboard) ----------------
  function downloadText(filename, text, mime) {
    var blob = new Blob([text], { type: mime || "text/plain;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }

  function renderDashboard() {
    activeReaderContext = null;
    updateActiveNav("dashboard");
    var ov = overallProgress();
    var bmKeys = Object.keys(state.bookmarks);
    var noteKeys = Object.keys(state.notes);

    var courseRows = CATALOG.courses.map(function (c) {
      var pr = courseProgress(c);
      var acc = pillarAccent(c.pillar);
      return (
        '<div style="display:flex;align-items:center;gap:12px;padding:8px 0;border-bottom:1px solid var(--border);">' +
        '<div style="min-width:195px;font-weight:600;font-size:13.5px;"><a href="#/course/' + esc(c.slug) + '">' + esc(c.shortTitle) + "</a></div>" +
        '<div class="progress-track" style="flex:1;"><div class="progress-fill" style="width:' + pr.pct + "%;background:" + esc(acc) + '"></div></div>' +
        '<div style="min-width:85px;text-align:right;font-size:12.5px;color:var(--ink-muted);">' + pr.done + "/" + pr.total + " (" + pr.pct + "%)</div>" +
        "</div>"
      );
    }).join("");

    var bmHtml = bmKeys.length
      ? bmKeys.map(function (k) {
          var parts = k.split("/");
          var cm = COURSE_MAP[parts[0]];
          var ch = cm && cm.chapters.find(function (x) { return x.slug === parts[1]; });
          return '<div style="padding:7px 0;border-bottom:1px solid var(--border);"><a href="#/course/' + esc(parts[0]) + "/" + esc(parts[1]) + '">' + esc(cm ? cm.shortTitle : parts[0]) + " — " + esc(ch ? ch.title : parts[1]) + "</a></div>";
        }).join("")
      : '<p style="color:var(--ink-muted);font-size:14px;">No bookmarks yet. Click "Bookmark" while reading any chapter.</p>';

    var notesHtml = noteKeys.length
      ? noteKeys.map(function (k) {
          var parts = k.split("/");
          var cm = COURSE_MAP[parts[0]];
          var ch = cm && cm.chapters.find(function (x) { return x.slug === parts[1]; });
          return (
            '<div style="padding:10px 12px;border:1px solid var(--border);border-radius:9px;background:var(--bg-subtle);margin-bottom:8px;">' +
            '<div style="font-weight:600;font-size:13.5px;margin-bottom:4px;"><a href="#/course/' + esc(parts[0]) + "/" + esc(parts[1]) + '">' + esc(cm ? cm.shortTitle : parts[0]) + " — " + esc(ch ? ch.title : parts[1]) + "</a></div>" +
            '<div style="font-size:13.5px;white-space:pre-wrap;">' + esc(state.notes[k]) + "</div>" +
            "</div>"
          );
        }).join("")
      : '<p style="color:var(--ink-muted);font-size:14px;">No study notes yet. Open "Study Notes" inside any chapter to jot thoughts down.</p>';

    var SYNC = window.__RKR_SYNC__;
    var gistCfg = SYNC ? SYNC.loadGistConfig() : { token: "", gistId: "", lastSyncAt: null };
    var lastSyncLabel = gistCfg.lastSyncAt ? new Date(gistCfg.lastSyncAt).toLocaleString() : "Never";

    stage.innerHTML =
      '<div class="container-narrow">' +
      '<h1 style="font-family:Georgia,serif;margin-top:0;">Mastery Dashboard & Backup</h1>' +
      '<p style="color:var(--ink-muted);">Overall progress: <strong>' + ov.done + " / " + ov.total + " chapters (" + ov.pct + "%)</strong> across " + ov.startedCourses + " active courses.</p>" +
      '<section class="path-card">' +
      '<h2 style="font-family:Georgia,serif;margin-top:0;">Cross-Device Sync</h2>' +
      '<p style="font-size:14px;color:var(--ink-muted);margin:0;">Move or merge your completed chapters, bookmarks, study notes, and flashcards across laptop, tablet, and phone.</p>' +
      '<div class="sync-grid">' +
      '<div class="sync-box">' +
      '<h3>Quick Sync Code (No Login)</h3>' +
      '<p style="font-size:13px;color:var(--ink-muted);margin:0;">Copy a compact code on one device and paste + merge it on any other device.</p>' +
      '<div style="display:flex;flex-wrap:wrap;gap:8px;">' +
      '<button type="button" class="btn btn-primary btn-sm" id="btn-gen-sync-code">Generate & Copy Sync Code</button>' +
      '<button type="button" class="btn btn-sm" id="btn-merge-sync-code">Merge Code</button>' +
      '</div>' +
      '<textarea id="sync-code-input" class="sync-textarea" placeholder="Click Generate to copy your code, or paste an RKR1:... code from another device here..."></textarea>' +
      '<div id="quick-sync-status" style="font-size:12px;color:var(--ink-muted);"></div>' +
      '</div>' +
      '<div class="sync-box">' +
      '<h3>Private GitHub Gist Sync (Optional)</h3>' +
      '<p style="font-size:13px;color:var(--ink-muted);margin:0;">Token stays strictly in this browser. Create a fine-grained or classic token with <strong>gist</strong> permission only.</p>' +
      '<input type="password" id="gist-token-input" class="input-field" placeholder="GitHub Personal Access Token (gist scope)" value="' + esc(gistCfg.token) + '" autocomplete="off" />' +
      '<input type="text" id="gist-id-input" class="input-field" placeholder="Gist ID (auto-detected on first sync)" value="' + esc(gistCfg.gistId) + '" />' +
      '<div style="display:flex;flex-wrap:wrap;gap:8px;">' +
      '<button type="button" class="btn btn-primary btn-sm" id="btn-gist-sync">Sync Now (Smart Merge)</button>' +
      '<button type="button" class="btn btn-sm" id="btn-gist-disconnect">Disconnect</button>' +
      '</div>' +
      '<div id="gist-sync-status" style="font-size:12px;color:var(--ink-muted);">Last synced: ' + esc(lastSyncLabel) + '</div>' +
      '</div>' +
      '</div>' +
      '</section>' +
      '<section class="path-card">' +
      '<h2 style="font-family:Georgia,serif;margin-top:0;">Backup & Restore</h2>' +
      '<p style="font-size:14px;color:var(--ink-muted);">Progress, bookmarks, personal notes, and flashcard states stay locally in your browser. Export a JSON file anytime to back up or move devices.</p>' +
      '<div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">' +
      '<button type="button" class="btn btn-primary btn-sm" id="btn-export-json">Export Progress JSON</button>' +
      '<label class="btn btn-sm" style="cursor:pointer;">Import Progress JSON <input type="file" id="input-import-json" accept="application/json,.json" style="display:none;" /></label>' +
      '<button type="button" class="btn btn-sm" id="btn-export-notes-md">Export Study Notes (.md)</button>' +
      '<button type="button" class="btn btn-sm" id="btn-reset-state" style="color:var(--danger);">Reset Local Progress</button>' +
      "</div>" +
      "</section>" +
      '<section class="path-card"><h2 style="font-family:Georgia,serif;margin-top:0;">Course Progress</h2>' + courseRows + "</section>" +
      '<section class="path-card"><h2 style="font-family:Georgia,serif;margin-top:0;">Bookmarks (' + bmKeys.length + ")</h2>" + bmHtml + "</section>" +
      '<section class="path-card"><h2 style="font-family:Georgia,serif;margin-top:0;">Personal Study Notes (' + noteKeys.length + ")</h2>" + notesHtml + "</section>" +
      "</div>";

    if (SYNC) {
      var codeInput = document.getElementById("sync-code-input");
      var quickStatus = document.getElementById("quick-sync-status");
      document.getElementById("btn-gen-sync-code").addEventListener("click", function () {
        var code = SYNC.encodeSyncCode(state);
        codeInput.value = code;
        codeInput.focus();
        codeInput.select();
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(code).then(function () {
            quickStatus.textContent = "Sync code copied to clipboard (" + code.length + " chars).";
            showToast("Sync code copied!");
          }).catch(function () {
            quickStatus.textContent = "Sync code generated — copy it from the box above.";
          });
        } else {
          quickStatus.textContent = "Sync code generated — copy it from the box above.";
        }
      });

      document.getElementById("btn-merge-sync-code").addEventListener("click", function () {
        try {
          var remote = SYNC.decodeSyncCode(codeInput.value);
          state = SYNC.mergeStates(state, remote);
          saveState();
          applyComfortUI();
          renderDashboard();
          showToast("Synced & merged progress from code!");
        } catch (err) {
          quickStatus.textContent = err.message || "Invalid sync code.";
          showToast(err.message || "Invalid sync code");
        }
      });

      var tokenInput = document.getElementById("gist-token-input");
      var gistIdInput = document.getElementById("gist-id-input");
      var gistStatus = document.getElementById("gist-sync-status");

      document.getElementById("btn-gist-sync").addEventListener("click", function () {
        var btn = document.getElementById("btn-gist-sync");
        btn.disabled = true;
        gistStatus.textContent = "Syncing with private GitHub Gist...";
        SYNC.syncWithGist(state, tokenInput.value, gistIdInput.value)
          .then(function (res) {
            state = res.mergedState;
            saveState();
            applyComfortUI();
            renderDashboard();
            showToast(res.created ? "Created private Gist & synced!" : "Merged & synced with GitHub Gist!");
          })
          .catch(function (err) {
            btn.disabled = false;
            gistStatus.textContent = "Error: " + (err.message || "Sync failed");
            showToast("Gist sync failed");
          });
      });

      document.getElementById("btn-gist-disconnect").addEventListener("click", function () {
        SYNC.clearGistConfig();
        tokenInput.value = "";
        gistIdInput.value = "";
        gistStatus.textContent = "Disconnected from GitHub Gist.";
        showToast("GitHub Gist disconnected");
      });
    }

    document.getElementById("btn-export-json").addEventListener("click", function () {
      var fname = "ryan-knowledge-backup-" + new Date().toISOString().slice(0, 10) + ".json";
      downloadText(fname, JSON.stringify(state, null, 2), "application/json;charset=utf-8");
      showToast("Backup JSON exported");
    });

    document.getElementById("input-import-json").addEventListener("change", function (ev) {
      var file = ev.target.files && ev.target.files[0];
      if (!file) return;
      var reader = new FileReader();
      reader.onload = function () {
        try {
          var parsed = JSON.parse(reader.result);
          if (!parsed || typeof parsed !== "object" || typeof parsed.completed !== "object") {
            throw new Error("Invalid backup format");
          }
          var clean = defaultState();
          Object.keys(clean).forEach(function (k) {
            if (parsed[k] !== undefined) clean[k] = parsed[k];
          });
          state = clean;
          saveState();
          applyComfortUI();
          renderDashboard();
          showToast("Progress imported successfully!");
        } catch (err) {
          showToast("Invalid JSON backup file");
        }
      };
      reader.readAsText(file, "utf-8");
    });

    document.getElementById("btn-export-notes-md").addEventListener("click", function () {
      var keys = Object.keys(state.notes);
      if (!keys.length) {
        showToast("No notes to export yet");
        return;
      }
      var md = ["# Ryan's Study Notes", ""];
      keys.forEach(function (k) {
        var parts = k.split("/");
        var cm = COURSE_MAP[parts[0]];
        var ch = cm && cm.chapters.find(function (x) { return x.slug === parts[1]; });
        md.push("## " + (cm ? cm.shortTitle : parts[0]) + " — " + (ch ? ch.title : parts[1]));
        md.push("");
        md.push(state.notes[k]);
        md.push("");
      });
      downloadText("ryan-study-notes.md", md.join("\n"), "text/markdown;charset=utf-8");
      showToast("Study notes exported as Markdown");
    });

    var resetArmed = false;
    var resetBtn = document.getElementById("btn-reset-state");
    resetBtn.addEventListener("click", function () {
      if (!resetArmed) {
        resetArmed = true;
        resetBtn.textContent = "Click again to confirm reset";
        setTimeout(function () {
          resetArmed = false;
          if (document.getElementById("btn-reset-state")) {
            document.getElementById("btn-reset-state").textContent = "Reset Local Progress";
          }
        }, 4000);
        return;
      }
      state = defaultState();
      saveState();
      applyComfortUI();
      renderDashboard();
      showToast("Local progress reset");
    });
  }

  // ---------------- Global Instant Search (Ctrl+K) ----------------
  var searchModal = document.getElementById("search-modal");
  var searchInput = document.getElementById("search-modal-input");
  var searchResultsEl = document.getElementById("search-modal-results");
  var searchFiltersEl = document.getElementById("search-pillar-filters");
  var searchPillar = "ALL";
  var searchHits = [];
  var searchActiveIdx = 0;

  function renderSearchFilters() {
    var pills = ['<button type="button" class="btn btn-sm ' + (searchPillar === "ALL" ? "btn-primary" : "") + '" data-sp="ALL">All Pillars</button>'].concat(
      CATALOG.pillars.map(function (p) {
        return '<button type="button" class="btn btn-sm ' + (searchPillar === p.id ? "btn-primary" : "") + '" data-sp="' + esc(p.id) + '">' + esc(p.shortTitle) + "</button>";
      })
    );
    searchFiltersEl.innerHTML = pills.join("");
    searchFiltersEl.querySelectorAll("[data-sp]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        searchPillar = btn.getAttribute("data-sp");
        renderSearchFilters();
        runGlobalSearch();
        searchInput.focus();
      });
    });
  }

  function runGlobalSearch() {
    var q = searchInput.value.trim().toLowerCase();
    var hits = [];

    // 1. Labs
    SEARCH.labs.forEach(function (lb) {
      if (searchPillar !== "ALL" && lb.pillar !== searchPillar) return;
      var hay = (lb.title + " " + lb.courseTitle + " " + lb.description).toLowerCase();
      if (!q || hay.indexOf(q) !== -1) {
        hits.push({
          score: q && lb.title.toLowerCase().indexOf(q) !== -1 ? 90 : 30,
          kind: "Interactive Lab",
          title: lb.title,
          meta: lb.courseTitle + " · Interactive Sandbox",
          href: "#/labs/" + lb.courseSlug,
        });
      }
    });

    // 2. Glossary
    GLOSSARY.forEach(function (g) {
      if (searchPillar !== "ALL" && g.pillars.indexOf(searchPillar) === -1) return;
      var tlow = g.term.toLowerCase();
      if (!q) return;
      if (tlow.indexOf(q) !== -1) {
        var first = g.entries[0];
        hits.push({
          score: tlow === q ? 120 : tlow.indexOf(q) === 0 ? 85 : 55,
          kind: g.isBridge ? "Bridge Concept" : "Glossary",
          title: g.term,
          meta: first.courseTitle + " — " + first.definition.slice(0, 95) + (first.definition.length > 95 ? "..." : ""),
          href: "#/course/" + first.courseSlug + "/" + first.chapterSlug,
        });
      }
    });

    // 3. Chapters
    SEARCH.chapters.forEach(function (ch) {
      if (searchPillar !== "ALL" && ch.pillar !== searchPillar) return;
      if (!q) {
        if (ch.chapterSlug.indexOf("00") !== -1 || ch.chapterSlug === "readme") {
          hits.push({
            score: 10,
            kind: "Start Here",
            title: ch.title,
            meta: ch.courseTitle + " · ~" + ch.readMinutes + " min",
            href: "#/course/" + ch.courseSlug + "/" + ch.chapterSlug,
          });
        }
        return;
      }
      var score = 0;
      if (ch.title.toLowerCase().indexOf(q) !== -1) score += 80;
      if (ch.headings.toLowerCase().indexOf(q) !== -1) score += 45;
      if (ch.excerpt.toLowerCase().indexOf(q) !== -1) score += 20;
      if (score > 0) {
        hits.push({
          score: score,
          kind: "Chapter",
          title: ch.title,
          meta: ch.courseTitle + " · ~" + ch.readMinutes + " min",
          href: "#/course/" + ch.courseSlug + "/" + ch.chapterSlug,
        });
      }
    });

    hits.sort(function (a, b) { return b.score - a.score; });
    searchHits = hits.slice(0, 30);
    searchActiveIdx = 0;
    paintSearchHits();
  }

  function paintSearchHits() {
    if (!searchHits.length) {
      searchResultsEl.innerHTML = '<div style="padding:18px;text-align:center;color:var(--ink-muted);font-size:14px;">No matches found. Try another keyword.</div>';
      return;
    }
    searchResultsEl.innerHTML = searchHits.map(function (h, i) {
      return (
        '<a class="search-hit ' + (i === searchActiveIdx ? "active" : "") + '" href="' + esc(h.href) + '" data-hit-idx="' + i + '">' +
        '<div class="search-hit-title"><span class="badge" style="margin-right:6px;">' + esc(h.kind) + "</span>" + esc(h.title) + "</div>" +
        '<div class="search-hit-meta">' + esc(h.meta) + "</div>" +
        "</a>"
      );
    }).join("");

    searchResultsEl.querySelectorAll(".search-hit").forEach(function (el) {
      el.addEventListener("click", function () {
        closeSearchModal();
      });
    });
  }

  function openSearchModal() {
    searchModal.classList.remove("hidden");
    renderSearchFilters();
    runGlobalSearch();
    setTimeout(function () { searchInput.focus(); searchInput.select(); }, 20);
  }

  function closeSearchModal() {
    searchModal.classList.add("hidden");
  }

  // ---------------- Router & Event Wiring ----------------
  function handleRoute() {
    var r = parseRoute();
    var seg0 = r.segs[0] || "";
    if (!seg0) {
      renderHome();
    } else if (seg0 === "course") {
      renderReader(r.segs[1], r.segs[2], r.query);
    } else if (seg0 === "labs") {
      renderLabs(r.segs[1]);
    } else if (seg0 === "glossary") {
      renderGlossary();
    } else if (seg0 === "graph") {
      renderGraph();
    } else if (seg0 === "paths") {
      renderPaths();
    } else if (seg0 === "flashcards") {
      renderFlashcards();
    } else if (seg0 === "dashboard") {
      renderDashboard();
    } else {
      renderHome();
    }
  }

  // Topbar controls
  document.querySelectorAll("[data-set-theme]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      state.theme = btn.getAttribute("data-set-theme");
      saveState();
      applyComfortUI();
      if (activeReaderContext) {
        var art = document.getElementById("article-body");
        if (art) renderMermaidInContainer(art);
      }
      if (window.location.hash.indexOf("#/graph") === 0) {
        renderGraph();
      }
    });
  });

  document.querySelectorAll("[data-set-font]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      state.fontSize = btn.getAttribute("data-set-font");
      saveState();
      applyComfortUI();
    });
  });

  document.getElementById("btn-focus-toggle").addEventListener("click", function () {
    state.focusMode = !state.focusMode;
    saveState();
    applyComfortUI();
  });

  document.getElementById("btn-mobile-menu").addEventListener("click", function () {
    var sb = document.getElementById("reader-sidebar");
    var bd = document.getElementById("sidebar-backdrop");
    if (sb) {
      var willOpen = !sb.classList.contains("open");
      sb.classList.toggle("open", willOpen);
      if (bd) bd.classList.toggle("open", willOpen);
    } else {
      window.location.hash = "#/";
    }
  });

  document.getElementById("btn-search-open").addEventListener("click", openSearchModal);
  document.getElementById("btn-search-close").addEventListener("click", closeSearchModal);
  searchModal.addEventListener("click", function (ev) {
    if (ev.target === searchModal) closeSearchModal();
  });
  searchInput.addEventListener("input", runGlobalSearch);
  searchInput.addEventListener("keydown", function (ev) {
    if (ev.key === "ArrowDown") {
      ev.preventDefault();
      if (searchHits.length) {
        searchActiveIdx = (searchActiveIdx + 1) % searchHits.length;
        paintSearchHits();
      }
    } else if (ev.key === "ArrowUp") {
      ev.preventDefault();
      if (searchHits.length) {
        searchActiveIdx = (searchActiveIdx - 1 + searchHits.length) % searchHits.length;
        paintSearchHits();
      }
    } else if (ev.key === "Enter" && searchHits[searchActiveIdx]) {
      ev.preventDefault();
      var href = searchHits[searchActiveIdx].href;
      closeSearchModal();
      window.location.hash = href;
    }
  });

  document.addEventListener("keydown", function (ev) {
    var tag = (ev.target && ev.target.tagName) ? ev.target.tagName.toLowerCase() : "";
    var isTyping = tag === "input" || tag === "textarea" || tag === "select" || (ev.target && ev.target.isContentEditable);

    if ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === "k") {
      ev.preventDefault();
      if (searchModal.classList.contains("hidden")) openSearchModal();
      else closeSearchModal();
      return;
    }
    if (ev.key === "Escape" && !searchModal.classList.contains("hidden")) {
      ev.preventDefault();
      closeSearchModal();
      return;
    }
    if (!isTyping && ev.key === "/" && searchModal.classList.contains("hidden")) {
      ev.preventDefault();
      openSearchModal();
      return;
    }
    if (!isTyping && activeFlashcardsController && activeFlashcardsController.isActive()) {
      if (ev.key === " ") {
        ev.preventDefault();
        activeFlashcardsController.flip();
      } else if (ev.key === "1") {
        activeFlashcardsController.rate(1);
      } else if (ev.key === "2") {
        activeFlashcardsController.rate(2);
      } else if (ev.key === "3") {
        activeFlashcardsController.rate(3);
      }
    }
  });

  window.addEventListener("hashchange", handleRoute);
  applyComfortUI();
  handleRoute();

  // Register offline Service Worker only over HTTP(S) (skipped safely on file://)
  var proto = window.location.protocol;
  if ((proto === "https:" || proto === "http:") && "serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("./sw.js").catch(function () {
        // ignore if unsupported in sandboxed frames
      });
    });
  }
})();
