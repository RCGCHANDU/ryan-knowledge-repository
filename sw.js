/* Service Worker for Ryan's Knowledge Repository (subpath & offline safe) */
const CACHE_NAME = "rkr-cache-v4";

const CORE_ASSETS = [
  "./",
  "./index.html",
  "./manifest.webmanifest",
  "./site/styles.css",
  "./site/app.js",
  "./site/sync.js",
  "./site/icons/icon.svg",
  "./site/icons/icon-192.png",
  "./site/icons/icon-512.png",
  "./site/vendor/katex/katex.min.css",
  "./site/vendor/katex/katex.min.js",
  "./site/vendor/katex/contrib/auto-render.min.js",
  "./site/vendor/mermaid/mermaid.min.js",
  "./site/data/catalog.js",
  "./site/data/glossary.js",
  "./site/data/graph.js",
  "./site/data/search_index.js",
  "./site/data/flashcards.js",
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return Promise.all(
        CORE_ASSETS.map((url) =>
          cache.add(url).catch(() => {
            // Keep install resilient if an optional asset fails momentarily
          })
        )
      );
    }).then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys
          .filter((k) => k.startsWith("rkr-cache-") && k !== CACHE_NAME)
          .map((k) => caches.delete(k))
      )
    ).then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;

  const url = new URL(req.url);
  if (url.origin !== self.location.origin) {
    // Never intercept cross-origin requests (e.g., https://api.github.com/gists)
    return;
  }

  // Immutable local vendor assets (KaTeX fonts/JS/CSS, Mermaid): cache-first
  if (url.pathname.indexOf("/site/vendor/") !== -1) {
    event.respondWith(
      caches.match(req).then((cached) => {
        if (cached) return cached;
        return fetch(req).then((resp) => {
          if (resp && resp.status === 200) {
            const copy = resp.clone();
            caches.open(CACHE_NAME).then((cache) => cache.put(req, copy));
          }
          return resp;
        });
      })
    );
    return;
  }

  // Same-origin portal, courses, labs: stale-while-revalidate
  event.respondWith(
    caches.open(CACHE_NAME).then((cache) =>
      cache.match(req, { ignoreSearch: url.pathname.endsWith(".html") || url.pathname.endsWith("/") }).then((cached) => {
        const fetchPromise = fetch(req)
          .then((resp) => {
            if (resp && resp.status === 200) {
              cache.put(req, resp.clone());
            }
            return resp;
          })
          .catch(() => cached);

        return cached || fetchPromise;
      })
    )
  );
});
