# Ryan's Knowledge Repository

Unified 6-Pillar Polymath & Personal Research Library — 25 Courses, 335 Chapters, Interactive Labs & Cross-Domain Synthesis

## Quick Start (100% Offline, Zero Server)

1. Double-click **[`index.html`](./index.html)** in your file explorer to open the unified web portal directly in any modern browser (`file://` works out of the box with zero internet or server required).
2. Or serve locally / deploy statically to GitHub Pages, Vercel, Cloudflare Pages, or Netlify — the exact same files work everywhere.
3. For raw Markdown browsing in VS Code, Obsidian, or GitHub, start at **[`INDEX.md`](./INDEX.md)** or explore `content/`.

## Repository Structure

```text
ryan-knowledge-repository/
├── index.html          # Unified offline-first web portal + PWA shell
├── INDEX.md            # Auto-generated Markdown catalog of all 335 chapters & 25 labs
├── courses.json        # Declarative manifest (pillars, courses, learning paths, concept bridges)
├── build.py            # Reproducible stdlib-only Python generator
├── content/            # Organized 6-pillar Markdown library (335 chapters, ~1,536,034 words)
├── labs/               # Offline-bundled copies of all 25 interactive HTML labs + embed-bridge.js
├── site/               # SPA assets, sync, local KaTeX + Mermaid v10 vendor libs, compiled JS bundles
└── tests/              # Automated build, link, math, glossary, privacy, and offline checks
```

## The 6 Pillars

- **Pillar I — Formal, Computing & Analytical Engines:** Mathematics, Computation & Info, Applied Computing & AI, Probability & Decisions, Empirical Data Craft, Game Theory
- **Pillar II — Matter, Energy & Complex Systems:** Theoretical Physics, Chemistry, Material Science, Earth & Energy, Systems Dynamics
- **Pillar III — Life, Evolution & Biosphere:** Genetics, Evolutionary Biology, Ecology
- **Pillar IV — Mind, Brain & Truth:** Neuroscience, Psychology, Mind & Truth, Philosophy
- **Pillar V — Society, Economy & Expression:** World History, Institutional Dynamics, Economics, Rhetoric & Negotiation
- **Pillar VI — Personal Research:** Multimodal Learning, Information Retrieval, Academic Research English

## Deploy to GitHub Pages (Access Anywhere & Any Device)

This repository includes `.nojekyll`, a **GitHub Actions** workflow ([`.github/workflows/deploy-pages.yml`](./.github/workflows/deploy-pages.yml)), and installable **PWA + offline Service Worker** support ([`manifest.webmanifest`](./manifest.webmanifest), [`sw.js`](./sw.js)):

1. Push `main` to a GitHub repository.
2. In your GitHub repo go to **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**.
3. Wait ~1 minute for the **Deploy to GitHub Pages** workflow to build, verify, and publish your site at `https://<your-username>.github.io/<repo-name>/`.
4. **Install on Phone / Tablet:** Open that URL in Safari (iOS/iPadOS) or Chrome/Edge (Android/Desktop) and tap **Add to Home Screen / Install** to read and practice offline anytime.
5. **Sync Across Devices:** Use **Dashboard → Cross-Device Sync** to move progress either with a zero-login **Quick Sync Code** (`RKR1:...`) or via an optional **Private GitHub Gist** token (kept strictly in each browser's `localStorage`).

## Adding Another Course

1. Place the course's Markdown chapters under `content/<pillar>/<new-slug>/` and its interactive lab HTML under `labs/<new-slug>/index.html`.
2. Add `<script src="../embed-bridge.js" data-rkr-lab="<new-slug>"></script>` before `</body>` in the lab HTML.
3. Register the course in `courses.json` (`pillars[*].courses` and `courses[]`).
4. Rebuild everything in one command:

```bash
python build.py
python tests/verify_repo.py
```
