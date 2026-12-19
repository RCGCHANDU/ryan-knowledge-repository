#!/usr/bin/env python3
"""Automated verification suite for Ryan's Unified Knowledge Repository."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))
import build as repo_build  # noqa: E402


def parse_js_assignment(path: Path) -> object:
    raw = path.read_text(encoding="utf-8")
    idx = raw.find("=")
    if idx == -1:
        raise AssertionError(f"Expected JS assignment in {path}")
    payload = raw[idx + 1 :].strip()
    if payload.endswith(";"):
        payload = payload[:-1]
    return json.loads(payload)


def check_privacy_and_pwa() -> None:
    # 1. Privacy leak check (dynamic tokens so test file itself never embeds forbidden literals)
    banned_tokens = (
        "SRM" + "-AP",
        "C:" + "\\Users\\SRM",
        "C:" + "/Users/SRM",
        ".gemini" + "\\antigravity",
        ".gemini" + "/antigravity",
    )
    allowed_email_suffixes = (".invalid", "example.com", "example.org", "katex.org", "myapp.com", "domain.com")
    email_re = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

    for root, dirs, files in os.walk(REPO_ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__", "vendor")]
        for fname in files:
            fp = Path(root) / fname
            if fp.suffix.lower() not in (".md", ".html", ".js", ".css", ".json", ".py", ".yml", ".yaml", ".webmanifest"):
                continue
            txt = fp.read_text(encoding="utf-8", errors="ignore")
            for tok in banned_tokens:
                assert tok not in txt, f"Local machine path/username '{tok}' leaked in {fp}"
            for em in email_re.findall(txt):
                if not em.endswith(allowed_email_suffixes):
                    raise AssertionError(f"Unexpected email '{em}' found in {fp}")

    # 2. Deployment & PWA artifacts
    assert (REPO_ROOT / ".nojekyll").is_file(), "Missing .nojekyll"
    wf = REPO_ROOT / ".github/workflows/deploy-pages.yml"
    assert wf.is_file(), "Missing .github/workflows/deploy-pages.yml"
    wf_txt = wf.read_text(encoding="utf-8")
    assert "python build.py" in wf_txt and "verify_repo.py --ci" in wf_txt, "Workflow missing build/verify steps"

    manifest_path = REPO_ROOT / "manifest.webmanifest"
    assert manifest_path.is_file(), "Missing manifest.webmanifest"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest.get("start_url") == "./", "manifest start_url must be relative './'"
    assert manifest.get("scope") == "./", "manifest scope must be relative './'"
    for ic in manifest.get("icons", []):
        src = ic.get("src", "")
        assert not src.startswith("/"), f"Manifest icon must be relative: {src}"
        assert (REPO_ROOT / src).is_file(), f"Missing manifest icon: {src}"

    assert (REPO_ROOT / "sw.js").is_file(), "Missing sw.js"
    sw_txt = (REPO_ROOT / "sw.js").read_text(encoding="utf-8")
    assert '"./index.html"' in sw_txt and '"./site/sync.js"' in sw_txt, "sw.js missing core relative assets"

    assert (REPO_ROOT / "site/sync.js").is_file(), "Missing site/sync.js"

    # 3. Relative-path guarantee for GitHub Pages subpath hosting
    for rel in ("index.html", "site/app.js", "labs/embed-bridge.js"):
        txt = (REPO_ROOT / rel).read_text(encoding="utf-8")
        for m in re.finditer(r'(?:src|href)=["\'](/[^/"\'][^"\']*)["\']', txt):
            raise AssertionError(f"Root-absolute asset path '{m.group(1)}' in {rel} breaks subpath GitHub Pages")


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify Ryan's Unified Knowledge Repository")
    parser.add_argument("--ci", action="store_true", help="Run in CI mode (skip sibling scratch/ checks)")
    args = parser.parse_args()
    is_ci = args.ci or bool(os.environ.get("CI"))

    # 1. Catalog & counts
    catalog = parse_js_assignment(REPO_ROOT / "site/data/catalog.js")
    assert isinstance(catalog, dict)
    stats = catalog["stats"]
    assert stats["pillars"] == 6, f"Expected 6 pillars, got {stats['pillars']}"
    assert stats["courses"] == 25, f"Expected 25 courses, got {stats['courses']}"
    assert stats["chapters"] == 335, f"Expected 335 chapters, got {stats['chapters']}"
    assert stats["words"] >= 1500000, f"Expected >= 1.5M words, got {stats['words']}"
    assert len(catalog["learningPaths"]) == 11, f"Expected 11 learning paths, got {len(catalog['learningPaths'])}"

    # 2. Unresolved .md/.py links & currency regression check across all 21 course bundles
    course_ch_slugs: dict[str, set[str]] = {}
    for c in catalog["courses"]:
        slug = c["slug"]
        bundle_txt = (REPO_ROOT / f"site/data/courses/{slug}.js").read_text(encoding="utf-8")
        m = re.search(r"window\.__RKR_REGISTER_COURSE__\([^,]+,\s*(\{.*\})\s*\);\s*$", bundle_txt, re.S)
        assert m, f"Could not parse course bundle {slug}.js"
        cdata = json.loads(m.group(1))
        course_ch_slugs[slug] = {ch["slug"] for ch in cdata["chapters"]}
        for ch in cdata["chapters"]:
            for toc_item in ch.get("toc", []):
                assert not re.search(r"<(?:code|span|strong|em|a|sub|sup|del|/code|/span)", toc_item["text"], re.I), (
                    f"Raw HTML fragment in TOC of {slug}/{ch['slug']}: {toc_item['text']}"
                )
            for lm in re.finditer(r'href="([^"]+\.md(?:[#?][^"]*)?)"', ch["html"]):
                href = lm.group(1)
                if not href.startswith(("http://", "https://")):
                    raise AssertionError(f"Unresolved .md link in {slug}/{ch['slug']}: {href}")
            for pm in re.finditer(r'href="(\./content/[^"]+\.py)"', ch["html"]):
                py_target = REPO_ROOT / pm.group(1).lstrip("./")
                assert py_target.is_file(), f"Missing linked Python lab script: {py_target}"

        if slug in ("psychology", "rhetoric-writing-negotiation", "cognitive-epistemology", "economics", "academic-research-english"):
            for ch in cdata["chapters"]:
                assert '<span class="math-inline">' not in ch["html"], (
                    f"Currency/inline math false positive in {slug}/{ch['slug']}"
                )

        # Markdown table & list-continuation regression checks
        for ch in cdata["chapters"]:
            no_pre = re.sub(r"<pre[\s\S]*?</pre>", "", ch["html"])
            no_tbl = re.sub(r"<table[\s\S]*?</table>", "", no_pre)
            no_math = re.sub(
                r'<span class="math-inline"[\s\S]*?</span>|<div class="math-display"[\s\S]*?</div>',
                "",
                no_tbl,
            )
            assert not re.search(r"\|\s*:?-+:?\s*\|", no_math), (
                f"Unrendered markdown table separator outside <table> in {slug}/{ch['slug']}"
            )
            no_code = re.sub(r"<code[\s\S]*?</code>", "", no_pre)
            assert not re.search(r"(?:\*\*|(?<!\*)\*)<a\b", no_code), (
                f"Unrendered emphasis around link in {slug}/{ch['slug']}"
            )
            for tm in re.finditer(r"<table[\s\S]*?</table>", no_pre):
                for cm in re.finditer(r"<code>([\s\S]*?)</code>", tm.group(0)):
                    assert r"\|" not in cm.group(1), (
                        f"Escaped pipe leaked inside table code span in {slug}/{ch['slug']}: {cm.group(1)}"
                    )
            if slug == "chemistry" and ch["slug"] == "ch13-chemical-kinetics":
                pos = ch["html"].find("lab experiments gave:")
                assert pos != -1 and not ch["html"][pos : pos + 25].startswith("lab experiments gave:</li></ol>"), (
                    "Indented table in chemistry/ch13-chemical-kinetics split ordered list item 4"
                )

    # 3. Learning Paths integrity
    for lp in catalog["learningPaths"]:
        for ms in lp["milestones"]:
            assert ms["course"] in course_ch_slugs, f"Unknown course {ms['course']} in path {lp['id']}"
            assert ms["chapter"] in course_ch_slugs[ms["course"]], (
                f"Unknown chapter {ms['course']}/{ms['chapter']} in path {lp['id']}"
            )

    # 4. Unified Glossary integrity
    glossary = parse_js_assignment(REPO_ROOT / "site/data/glossary.js")
    assert isinstance(glossary, list)
    assert len(glossary) >= 1500, f"Expected >= 1500 unified terms, got {len(glossary)}"
    bridges = [g for g in glossary if g.get("isBridge")]
    assert len(bridges) >= 100, f"Expected >= 100 bridge terms, got {len(bridges)}"

    per_course = Counter()
    bogus_terms = {"definition", "everyday analogy", "historical example", "plain-english definition", "meaning"}
    for g in glossary:
        assert g["term"].lower() not in bogus_terms, f"Bogus glossary key found: {g['term']}"
        for cs in g["courses"]:
            per_course[cs] += 1

    for c in catalog["courses"]:
        cnt = per_course[c["slug"]]
        assert cnt >= 25, f"Course {c['slug']} has only {cnt} glossary terms (expected >= 25)"

    # 5. Offline guarantee: zero external active CDN URLs & zero module scripts in index.html
    index_txt = (REPO_ROOT / "index.html").read_text(encoding="utf-8")
    assert 'type="module"' not in index_txt, "index.html must not use ES modules for file:// compatibility"
    assert "manifest.webmanifest" in index_txt and "site/sync.js" in index_txt, "index.html missing PWA/sync refs"
    app_txt = (REPO_ROOT / "site/app.js").read_text(encoding="utf-8")
    assert "fetch(" not in app_txt, "site/app.js must not call fetch() for file:// compatibility"

    for sub in ("index.html", "site", "labs"):
        target = REPO_ROOT / sub
        files = [target] if target.is_file() else [
            Path(r) / f
            for r, _d, fs in os.walk(target)
            if "vendor" not in Path(r).parts
            for f in fs
            if f.endswith((".html", ".css", ".js"))
        ]
        for fp in files:
            txt = fp.read_text(encoding="utf-8", errors="ignore")
            is_sync_js = fp.resolve() == (REPO_ROOT / "site/sync.js").resolve()
            for um in re.finditer(r'https?://[^\s"\'<>)]+', txt):
                url = um.group(0)
                if url.startswith(("http://www.w3.org/", "https://www.w3.org/")):
                    continue
                if is_sync_js and url.startswith("https://api.github.com/gists"):
                    continue
                ctx = txt[max(0, um.start() - 80) : min(len(txt), um.end() + 40)].lower()
                if any(k in ctx for k in ("<script", "<link", "fetch(", "@import", "src=", "href=")):
                    raise AssertionError(f"External URL {url} found in {fp}")

    # 6. Check all 21 labs exist with embed-bridge.js wired
    for c in catalog["courses"]:
        lab_idx = REPO_ROOT / c["labUrl"]
        assert lab_idx.is_file(), f"Missing lab index: {lab_idx}"
        assert "embed-bridge.js" in lab_idx.read_text(encoding="utf-8"), f"Missing embed-bridge.js in {lab_idx}"

    # 7. Privacy, PWA, and GitHub Pages checks
    check_privacy_and_pwa()

    # 8. Idempotency check
    s1 = repo_build.build()
    s2 = repo_build.build()
    assert s1 == s2, f"Non-idempotent build stats: {s1} != {s2}"

    # 9. Confirm original 21 scratch dirs still exist intact locally
    if not is_ci:
        scratch_root = REPO_ROOT.parent
        orig_dirs = [
            "theoretical-physics-for-ryan",
            "complete-psychology-for-ryan",
            "complete-philosophy-for-ryan",
            "ryan-complete-history",
            "complete-neuroscience-for-ryan",
            "complete-mathematics-for-ryan",
            "history-institutional-dynamics",
            "computation-and-information-theory",
            "systems-dynamics-for-ryan",
            "ryans-mastery-guide",
            "ryan-mind-and-truth",
            "ryan-game-theory-academy",
            "ryan-probability-causality-decisions",
            "complete-genetics-for-ryan",
            "evolutionary-biology-for-ryan",
            "ryans-computing-handbook",
            "ecology-for-ryan",
            "complete-economics-for-ryan",
            "ryan-material-science",
            "earth-energy-systems",
            "complete-chemistry-for-ryan",
            "empirical-data-craft-for-ryan",
            "multimodal-learning-guide",
            "complete-information-retrieval",
            "plain-international-research-english",
        ]
        for od in orig_dirs:
            assert (scratch_root / od).is_dir(), f"Original folder missing: {od}"

    print("\nALL REPOSITORY VERIFICATION CHECKS PASSED!")
    print(f"Verified: {stats['pillars']} pillars, {stats['courses']} courses, {stats['chapters']} chapters, {stats['words']:,} words, {len(glossary)} glossary terms ({len(bridges)} bridges), {stats['flashcards']} flashcards.")


if __name__ == "__main__":
    main()
