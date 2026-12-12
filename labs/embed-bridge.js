(function () {
  "use strict";

  var params = new URLSearchParams(window.location.search || "");
  var hashStr = window.location.hash || "";
  var isEmbedded = params.get("embed") === "labs" || hashStr.indexOf("embed=labs") !== -1;
  if (!isEmbedded) {
    return;
  }

  var scriptEl =
    document.currentScript ||
    document.querySelector("script[data-rkr-lab]");
  var labSlug = (scriptEl && scriptEl.getAttribute("data-rkr-lab")) || "";

  var CONFIGS = {
    "theoretical-physics": {
      hide: "header.topbar, #sidebar, .sidebar, #sidebar-backdrop, .read-progress-track",
      css: ".app-shell { padding-top: 0 !important; } .main-stage { margin-left: 0 !important; padding-top: 18px !important; }",
      activate: "#tab-labs",
      themes: { light: "light", sepia: "sepia", dark: "dark" },
    },
    "psychology": {
      hide: "header.topbar",
      css: ".app-main { padding-top: 16px !important; }",
      activate: '[data-nav-tab="labs"]',
      pills: [
        { label: "Interactive Labs", selector: '[data-nav-tab="labs"]' },
        { label: "Practice Arena", selector: '[data-nav-tab="practice"]' },
      ],
      themes: { light: "daylight", sepia: "sepia", dark: "midnight" },
    },
    "mathematics": {
      hide: "header.topbar",
      css: ".app-main { padding-top: 16px !important; }",
      activate: '[data-view="labs"]',
      themes: { light: "light", sepia: "light", dark: "dark" },
    },
    "computation-info": {
      hide: "header.topbar, aside.sidebar, #sidebar-backdrop, .read-progress-track",
      css: ".app-shell { min-height: 100vh !important; } .main-content { padding-top: 18px !important; }",
      activate: "#nav-labs-link",
      themes: { light: "light", sepia: "light", dark: "dark" },
    },
    "cognitive-epistemology": {
      hide: "header.topbar, aside.sidebar, #sidebar-backdrop",
      css: ".main-area { margin-left: 0 !important; } .content-container { padding-top: 18px !important; }",
      activate: '[data-route="labs"]',
      themes: { light: "light", sepia: "light", dark: "dark" },
    },
    "probability-causality-decisions": {
      hide: "header.topbar, aside.sidebar, #sidebar-backdrop",
      css: ".main-column { margin-left: 0 !important; } .main-content { padding-top: 18px !important; }",
      activate: '[data-view="labs"]',
      pills: [
        { label: "Interactive Labs", selector: '[data-view="labs"]' },
        { label: "Mastery Quiz", selector: '[data-view="quiz"]' },
      ],
      bodyDarkClass: true,
    },
    "neuroscience": {
      hide: "header.topbar, aside.sidebar, #sidebarBackdrop",
      css: ".main-column { margin-left: 0 !important; } .main-content { padding-top: 18px !important; }",
      activate: '[data-nav="lab1"]',
      pills: [
        { label: "Lab 1: Neuron Firing", selector: '[data-nav="lab1"]' },
        { label: "Lab 2: Brain Regions", selector: '[data-nav="lab2"]' },
        { label: "Lab 3: Circuits & Memory", selector: '[data-nav="lab3"]' },
        { label: "Lab 4: Quiz Arena", selector: '[data-nav="lab4"]' },
      ],
      themes: { light: "light", sepia: "light", dark: "dark" },
    },
    "world-history": {
      hide: "header.topbar, aside.sidebar, #sidebarBackdrop",
      css: ".main-wrap { margin-left: 0 !important; } .content-area { padding-top: 18px !important; }",
      activate: '[data-nav="timeline"]',
      pills: [
        { label: "Interactive Timeline", selector: '[data-nav="timeline"]' },
        { label: "Mastery Quiz", selector: '[data-nav="quiz"]' },
      ],
      themes: { light: "light", sepia: "sepia", dark: "dark" },
    },
    "philosophy": {
      standalone: true,
      themes: { light: "light", sepia: "light", dark: "dark" },
    },
    "institutional-history": {
      standalone: true,
      themes: { light: "light", sepia: "light", dark: "dark" },
    },
    "systems-dynamics": {
      standalone: true,
      cssVarsTheme: true,
      css: 'nav[aria-label="Lab Modules"] { overflow-x: visible !important; white-space: normal !important; } nav[aria-label="Lab Modules"] [role="tablist"] { display: flex !important; flex-wrap: wrap !important; }',
    },
    "rhetoric-writing-negotiation": {
      standalone: true,
      themes: { light: "light", sepia: "light", dark: "dark" },
    },
    "game-theory": {
      standalone: true,
      htmlDarkClass: true,
      css: 'nav[aria-label="Game Theory Labs"] { flex-wrap: wrap !important; overflow-x: visible !important; white-space: normal !important; }',
      themes: { light: "light", sepia: "light", dark: "dark" },
    },
  };

  var cfg = CONFIGS[labSlug] || {};

  function applyTheme(rawTheme) {
    var theme = rawTheme === "dark" || rawTheme === "sepia" ? rawTheme : "light";
    var html = document.documentElement;

    if (cfg.cssVarsTheme) {
      if (theme === "dark") {
        html.style.setProperty("--background", "#111318");
        html.style.setProperty("--foreground", "#e6e8ec");
        html.style.setProperty("--card", "#1a1d24");
        html.style.setProperty("--card-border", "#2c313d");
        html.style.setProperty("--border", "#2c313d");
        html.style.setProperty("--secondary", "#222631");
        html.style.setProperty("--muted-foreground", "#a0a8b8");
        html.style.setProperty("--primary", "#60a5fa");
        html.style.setProperty("--primary-foreground", "#0b1120");
      } else if (theme === "sepia") {
        html.style.setProperty("--background", "#f4ecd8");
        html.style.setProperty("--foreground", "#2b2118");
        html.style.setProperty("--card", "#fbf6ea");
        html.style.setProperty("--card-border", "#d9cbb3");
        html.style.setProperty("--border", "#dfd2ba");
        html.style.setProperty("--secondary", "#ebe0ca");
        html.style.setProperty("--muted-foreground", "#6b5947");
        html.style.setProperty("--primary", "#1d4ed8");
        html.style.setProperty("--primary-foreground", "#ffffff");
      } else {
        ["--background", "--foreground", "--card", "--card-border", "--border", "--secondary", "--muted-foreground", "--primary", "--primary-foreground"].forEach(function (v) {
          html.style.removeProperty(v);
        });
      }
      return;
    }

    if (cfg.bodyDarkClass) {
      if (document.body) {
        document.body.classList.toggle("dark", theme === "dark");
      }
      html.setAttribute("data-theme", theme === "dark" ? "dark" : "light");
      return;
    }

    if (cfg.htmlDarkClass) {
      var mappedGt = (cfg.themes && cfg.themes[theme]) || "light";
      html.setAttribute("data-theme", mappedGt);
      html.classList.toggle("dark", mappedGt === "dark");
      html.classList.toggle("light", mappedGt !== "dark");
      return;
    }

    if (cfg.themes) {
      var mapped = cfg.themes[theme] || cfg.themes.light || "light";
      html.setAttribute("data-theme", mapped);
    }
  }

  function injectEmbedStyles() {
    var rules = [];
    if (cfg.hide) {
      rules.push(cfg.hide + " { display: none !important; }");
    }
    if (cfg.css) {
      rules.push(cfg.css);
    }
    rules.push(
      ".rkr-embed-pills { display: flex; flex-wrap: wrap; gap: 8px; padding: 10px 18px; border-bottom: 1px solid rgba(128,128,128,0.2); background: rgba(128,128,128,0.05); position: sticky; top: 0; z-index: 900; backdrop-filter: blur(8px); }" +
        ".rkr-embed-pill { appearance: none; border: 1px solid rgba(128,128,128,0.28); background: transparent; color: inherit; font: 600 13px/1.2 system-ui, -apple-system, sans-serif; padding: 6px 13px; border-radius: 999px; cursor: pointer; transition: all 0.15s ease; }" +
        ".rkr-embed-pill:hover { border-color: #2563eb; }" +
        ".rkr-embed-pill.active { background: #2563eb; border-color: #2563eb; color: #ffffff; }"
    );
    var style = document.createElement("style");
    style.id = "rkr-embed-bridge-style";
    style.textContent = rules.join("\n");
    (document.head || document.documentElement).appendChild(style);
  }

  function injectPillBar() {
    if (!cfg.pills || !cfg.pills.length || !document.body) return;
    if (document.getElementById("rkr-embed-pills")) return;

    var bar = document.createElement("div");
    bar.id = "rkr-embed-pills";
    bar.className = "rkr-embed-pills";

    var buttons = [];
    cfg.pills.forEach(function (pill, idx) {
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "rkr-embed-pill" + (idx === 0 ? " active" : "");
      btn.textContent = pill.label;
      btn.addEventListener("click", function () {
        var target = document.querySelector(pill.selector);
        if (target) target.click();
        buttons.forEach(function (b) { b.classList.remove("active"); });
        btn.classList.add("active");
      });
      buttons.push(btn);
      bar.appendChild(btn);
    });

    document.body.insertBefore(bar, document.body.firstChild);
  }

  function activateLabView() {
    if (cfg.standalone || !cfg.activate) return;
    var attempts = 0;
    var maxAttempts = 30;
    var timer = setInterval(function () {
      attempts += 1;
      var target = document.querySelector(cfg.activate);
      if (target) {
        try {
          target.click();
        } catch (err) {
          // ignore
        }
        clearInterval(timer);
      } else if (attempts >= maxAttempts) {
        clearInterval(timer);
      }
    }, 60);
  }

  function init() {
    injectEmbedStyles();
    applyTheme(params.get("theme") || "light");
    injectPillBar();
    activateLabView();
  }

  window.addEventListener("message", function (ev) {
    if (ev && ev.data && ev.data.type === "rkr-theme" && ev.data.theme) {
      applyTheme(ev.data.theme);
    }
  });

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
