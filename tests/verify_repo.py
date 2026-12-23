#!/usr/bin/env python3
"""Automated verification suite for Ryan's Unified Knowledge Repository."""

from __future__ import annotations

import argparse
import hashlib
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


def _snapshot_mobile_dir(mobile_dir: Path) -> tuple[bytes, dict[str, str]]:
    manifest_bytes = (mobile_dir / "manifest.json").read_bytes()
    hashes = {
        p.relative_to(mobile_dir).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(mobile_dir.rglob("*"))
        if p.is_file()
    }
    return manifest_bytes, hashes


_PILLAR_COUNT_COPY_RE = re.compile(r"\b(?:all\s+(\d+)\s+pillars|(\d+)-pillar)\b", re.I)


def _check_pillar_count_copy(catalog_obj: dict, source_label: str) -> None:
    pillar_count = len(catalog_obj["pillars"])
    copy_fields = [
        ("site.subtitle", catalog_obj.get("site", {}).get("subtitle", "")),
        *[
            (f"learningPath:{lp['id']}.{fld}", lp.get(fld, ""))
            for lp in catalog_obj.get("learningPaths", [])
            for fld in ("title", "subtitle", "description")
        ],
    ]
    for label, text in copy_fields:
        for pm in _PILLAR_COUNT_COPY_RE.finditer(text):
            mentioned = int(pm.group(1) or pm.group(2))
            assert mentioned == pillar_count, (
                f"Pillar-count copy drift in {source_label} ({label}): "
                f"mentions {mentioned} pillars, but catalog defines {pillar_count} ({text!r})"
            )


def check_mobile_exports(
    catalog: dict,
    web_course_tocs: dict[str, dict[str, list[dict]]],
    course_ch_slugs: dict[str, set[str]],
) -> dict:
    mobile_dir = REPO_ROOT / "site" / "mobile"
    manifest_path = mobile_dir / "manifest.json"
    assert manifest_path.is_file(), "Missing site/mobile/manifest.json"

    m = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert type(m.get("schemaVersion")) is int and m["schemaVersion"] == 1, f"Bad schemaVersion: {m.get('schemaVersion')}"
    assert m.get("repoVersion") == catalog["site"]["version"], "manifest repoVersion mismatch"
    forbidden_ts = {"builtAt", "generatedAt", "timestamp", "createdAt", "updatedAt", "buildTime"}
    assert not (forbidden_ts & set(m.keys())), f"Wall-clock timestamp key leaked in manifest.json: {forbidden_ts & set(m.keys())}"
    assert re.fullmatch(r"[0-9a-f]{64}", str(m.get("contentHash", ""))), "Invalid manifest contentHash"

    m_stats = m.get("stats", {})
    expected_stat_keys = {
        "pillars", "courses", "chapters", "microCards", "flashcards",
        "glossaryTerms", "bridges", "labs", "labFiles",
    }
    assert set(m_stats.keys()) == expected_stat_keys, f"Unexpected manifest stats keys: {set(m_stats.keys())}"
    assert m_stats["pillars"] == 6, f"Expected 6 pillars in manifest, got {m_stats['pillars']}"
    assert m_stats["courses"] == 25, f"Expected 25 courses in manifest, got {m_stats['courses']}"
    assert m_stats["chapters"] == 335, f"Expected 335 chapters in manifest, got {m_stats['chapters']}"
    assert m_stats["microCards"] >= 4000, f"Expected >= 4000 microCards, got {m_stats['microCards']}"
    assert m_stats["flashcards"] >= 2404, f"Expected >= 2404 flashcards, got {m_stats['flashcards']}"
    assert m_stats["glossaryTerms"] == 2310, f"Expected 2310 glossaryTerms, got {m_stats['glossaryTerms']}"
    assert m_stats["bridges"] == 43, f"Expected 43 bridges, got {m_stats['bridges']}"
    assert m_stats["labs"] == 25, f"Expected 25 labs, got {m_stats['labs']}"
    assert m_stats["labFiles"] == 71, f"Expected 71 labFiles, got {m_stats['labFiles']}"

    # Exact 100 entries in manifest["files"] & exact 30 JSON files on disk in site/mobile/
    files_map = m.get("files", {})
    course_slugs = [c["slug"] for c in catalog["courses"]]
    live_labs = repo_build.enumerate_lab_files(REPO_ROOT)
    assert len(live_labs) == 71, f"Expected 71 lab files on disk, got {len(live_labs)}"
    expected_keys = (
        {"catalog.json", "glossary.json", "flashcards.json", "bridges.json"}
        | {f"courses/{s}.json" for s in course_slugs}
        | {rel for rel, _ in live_labs}
    )
    assert set(files_map.keys()) == expected_keys, f"manifest files key mismatch (len={len(files_map)})"
    assert len(files_map) == 100, f"Expected 100 manifest files entries, got {len(files_map)}"

    disk_mobile_files = sorted(p.relative_to(mobile_dir).as_posix() for p in mobile_dir.rglob("*") if p.is_file())
    expected_disk_mobile = sorted({"manifest.json", "catalog.json", "glossary.json", "flashcards.json", "bridges.json"} | {f"courses/{s}.json" for s in course_slugs})
    assert disk_mobile_files == expected_disk_mobile, f"Stale/missing files in site/mobile/: {set(disk_mobile_files) ^ set(expected_disk_mobile)}"

    for key, entry in files_map.items():
        assert not key.startswith("/"), f"Root-absolute key in manifest: {key}"
        if key.startswith("labs/"):
            assert entry.get("kind") == "lab" and entry.get("sourcePath") == key, f"Bad lab entry: {key}"
            fp = REPO_ROOT / entry["sourcePath"]
        elif key.startswith("courses/"):
            slug = key[len("courses/") : -len(".json")]
            assert entry.get("kind") == "course" and entry.get("courseSlug") == slug and "sourcePath" not in entry, f"Bad course entry: {key}"
            fp = mobile_dir / key
        else:
            stem = key[:-len(".json")]
            assert entry.get("kind") == stem and "sourcePath" not in entry, f"Bad top-level entry: {key}"
            fp = mobile_dir / key
        assert fp.is_file(), f"Manifest listed file missing on disk: {fp}"
        raw = fp.read_bytes()
        assert len(raw) == entry["bytes"], f"Byte length mismatch for {key}: {len(raw)} != {entry['bytes']}"
        actual_sha = hashlib.sha256(raw).hexdigest()
        assert actual_sha == entry["sha256"], f"SHA-256 mismatch for {key}"

    recomputed_hash = repo_build.compute_manifest_content_hash(files_map)
    assert m["contentHash"] == recomputed_hash, f"manifest contentHash mismatch: {m['contentHash']} != {recomputed_hash}"

    # Validate catalog.json
    mcat = json.loads((mobile_dir / "catalog.json").read_text(encoding="utf-8"))
    assert set(mcat.keys()) == {"site", "pillars", "courses", "learningPaths"}, f"Unexpected catalog.json keys: {set(mcat.keys())}"
    assert len(mcat["pillars"]) == 6 and len(mcat["courses"]) == 25 and len(mcat["learningPaths"]) == 11
    _check_pillar_count_copy(mcat, "site/mobile/catalog.json")
    valid_pillars = {p["id"] for p in mcat["pillars"]}
    for lp in mcat["learningPaths"]:
        for ms in lp["milestones"]:
            assert ms["course"] in course_ch_slugs and ms["chapter"] in course_ch_slugs[ms["course"]]
    cat_ch_meta: dict[tuple[str, str], dict] = {}
    valid_chapter_kinds = {"lesson", "roadmap", "glossary", "workbook"}
    total_cat_cards = 0
    for c in mcat["courses"]:
        total_cat_cards += c["cardCount"]
        assert c["cardCount"] == sum(ch["cardCount"] for ch in c["chapters"]), f"Course cardCount mismatch for {c['slug']}"
        for ch in c["chapters"]:
            assert ch["index"] >= 1, f"chapter.index must be 1-based in {c['slug']}/{ch['slug']}"
            assert ch["chapterKind"] in valid_chapter_kinds, f"Invalid chapterKind {ch['chapterKind']}"
            assert ch["cardCount"] >= 1, f"Empty chapter cardCount in {c['slug']}/{ch['slug']}"
            assert type(ch["hasMath"]) is bool and type(ch["hasMermaid"]) is bool
            cat_ch_meta[(c["slug"], ch["slug"])] = ch
    assert len(cat_ch_meta) == 335, f"Expected 335 chapters in catalog.json, got {len(cat_ch_meta)}"
    assert total_cat_cards == m_stats["microCards"], f"catalog cardCount {total_cat_cards} != manifest {m_stats['microCards']}"

    # Validate all 25 courses/<slug>.json bundles
    non_math_courses = {"psychology", "rhetoric-writing-negotiation", "cognitive-epistemology", "economics", "academic-research-english"}
    valid_card_kinds = {"concept", "solutions", "outro", "reference"}
    tts_latex_leak_re = re.compile(r"\\[a-zA-Z]{2,}")
    tts_md_hdr_re = re.compile(r"(?<!\S)#{2,6}\s")
    tts_ctrl_re = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
    md_tbl_sep_re = re.compile(r"\|\s*:?-{2,}:?\s*\|")
    all_micro_card_ids: set[str] = set()
    toc_mismatches = 0

    def _assert_clean_tts(tts: str, label: str) -> None:
        m_lat = tts_latex_leak_re.search(tts)
        assert not m_lat, f"Raw LaTeX command leaked in {label}: {m_lat.group(0)}"
        assert "\\" not in tts and "{" not in tts and "}" not in tts and "$$" not in tts, (
            f"Stray backslash/brace/$$ leaked in {label}"
        )
        assert "<!--" not in tts and "-->" not in tts, f"Raw HTML comment leaked in {label}"
        m_hdr = tts_md_hdr_re.search(tts)
        assert not m_hdr, f"Raw Markdown heading leaked in {label}: {m_hdr.group(0)!r}"
        assert "```" not in tts and "~~~" not in tts and "`" not in tts, f"Raw code fence/backtick leaked in {label}"
        assert "**" not in tts, f"Raw bold delimiter leaked in {label}"
        assert not tts_ctrl_re.search(tts), f"Control character leaked in {label}"

    for c in mcat["courses"]:
        slug = c["slug"]
        cdata = json.loads((mobile_dir / "courses" / f"{slug}.json").read_text(encoding="utf-8"))
        assert cdata["slug"] == slug and cdata["pillar"] in valid_pillars
        assert len(cdata["chapters"]) == len(c["chapters"])
        for ch in cdata["chapters"]:
            ch_slug = ch["slug"]
            cards = ch["cards"]
            assert len(cards) >= 1
            meta_ch = cat_ch_meta[(slug, ch_slug)]
            assert ch["chapterKind"] == meta_ch["chapterKind"]
            assert len(cards) == meta_ch["cardCount"]
            assert any(x["hasMath"] for x in cards) == meta_ch["hasMath"]
            assert any(x["hasMermaid"] for x in cards) == meta_ch["hasMermaid"]

            # 0/335 TOC heading ID parity against site/data/courses/<slug>.js
            web_toc = web_course_tocs[slug][ch_slug]
            composed_html = "\n".join(x["html"] for x in cards)
            if ch["toc"] != web_toc:
                toc_mismatches += 1
            for t in ch["toc"]:
                assert f'<h{t["level"]} id="{t["id"]}">' in composed_html, (
                    f"Missing TOC heading id '{t['id']}' in composed cards for {slug}/{ch_slug}"
                )
            all_hids = re.findall(r'<h[1-6]\s+id="([^"]+)"', composed_html)
            assert len(all_hids) == len(set(all_hids)), (
                f"Duplicate <h1..h6 id> found across composed cards in {slug}/{ch_slug}"
            )

            seen_hids: set[str] = set()
            for idx, card in enumerate(cards):
                assert not any(k.startswith("_") for k in card), f"Internal key leaked in card {card.get('id')}"
                expected_cid = f"{slug}:{ch_slug}:c{idx}"
                assert card["id"] == expected_cid, f"Bad card id {card['id']} != {expected_cid}"
                assert card["order"] == idx, f"Non-contiguous card.order in {expected_cid}"
                assert card["id"] not in all_micro_card_ids, f"Duplicate card id {card['id']}"
                all_micro_card_ids.add(card["id"])
                assert card["cardKind"] in valid_card_kinds, f"Invalid cardKind {card['cardKind']} in {expected_cid}"
                assert card["wordCount"] > 0
                assert card["estSeconds"] == max(30, round(card["wordCount"] / 200.0 * 60)), f"Bad estSeconds in {expected_cid}"
                assert type(card["hasMath"]) is bool and type(card["hasMermaid"]) is bool
                assert card["title"].strip() and card["html"].strip() and card["plainText"].strip() and card["ttsText"].strip(), (
                    f"Empty text/html in {expected_cid}"
                )

                hid = card["headingId"]
                if hid is not None:
                    assert f'id="{hid}"' in card["html"], f"headingId {hid} missing from card.html in {expected_cid}"
                    assert hid not in seen_hids, f"Duplicate headingId {hid} in {slug}/{ch_slug}"
                    seen_hids.add(hid)

                if slug in non_math_courses:
                    assert '<span class="math-inline">' not in card["html"], (
                        f"Inline math false positive in mobile card {expected_cid}"
                    )
                for lm in re.finditer(r'href="([^"]+\.md(?:[#?][^"]*)?)"', card["html"]):
                    if not lm.group(1).startswith(("http://", "https://")):
                        raise AssertionError(f"Unresolved .md link in mobile card {expected_cid}: {lm.group(1)}")

                # TTS cleanliness checks
                _assert_clean_tts(card["ttsText"], f"ttsText of {expected_cid}")
                assert ".." not in card["ttsText"], f"Double period '..' leaked in ttsText of {expected_cid}"

            # Composed HTML table & list regression checks
            no_pre = re.sub(r"<pre[\s\S]*?</pre>", "", composed_html)
            no_tbl = re.sub(r"<table[\s\S]*?</table>", "", no_pre)
            no_math = re.sub(
                r'<span class="math-inline"[\s\S]*?</span>|<div class="math-display"[\s\S]*?</div>',
                "",
                no_tbl,
            )
            assert not re.search(r"\|\s*:?-+:?\s*\|", no_math), (
                f"Unrendered markdown table separator outside <table> in mobile {slug}/{ch_slug}"
            )
            for tm in re.finditer(r"<table[\s\S]*?</table>", no_pre):
                for cm in re.finditer(r"<code>([\s\S]*?)</code>", tm.group(0)):
                    assert r"\|" not in cm.group(1), (
                        f"Escaped pipe leaked inside mobile table code span in {slug}/{ch_slug}"
                    )
            if slug == "chemistry" and ch_slug == "ch13-chemical-kinetics":
                pos = composed_html.find("lab experiments gave:")
                assert pos != -1 and not composed_html[pos : pos + 25].startswith("lab experiments gave:</li></ol>"), (
                    "Indented table in mobile chemistry/ch13-chemical-kinetics split ordered list item 4"
                )

    assert toc_mismatches == 0, f"TOC heading ID parity failed on {toc_mismatches}/335 chapters"
    assert len(all_micro_card_ids) == m_stats["microCards"]

    # Validate glossary.json
    mgloss = json.loads((mobile_dir / "glossary.json").read_text(encoding="utf-8"))
    assert len(mgloss) == 2310, f"Expected 2310 mobile glossary terms, got {len(mgloss)}"
    seen_gid: set[str] = set()
    seen_gnk: set[str] = set()
    total_g_entries = 0
    resolved_g_entries = 0
    for g in mgloss:
        assert not any(k.startswith("_") for k in g)
        assert g["id"] not in seen_gid and g["normKey"] not in seen_gnk
        seen_gid.add(g["id"])
        seen_gnk.add(g["normKey"])
        for e in g["entries"]:
            assert not any(k.startswith("_") for k in e)
            assert e["courseSlug"] in course_ch_slugs and e["pillar"] in valid_pillars
            assert e["definition"].strip()
            assert not e["definition"].startswith((")*", "):")), (
                f"Corrupted leading ref prefix in glossary {e['courseSlug']}/{g['id']}: {e['definition'][:40]!r}"
            )
            assert "**" not in e["definition"] and "```" not in e["definition"] and "`" not in e["definition"], (
                f"Raw Markdown bold/code leaked in glossary {e['courseSlug']}/{g['id']}"
            )
            assert "introducedChapterSlug" in e
            total_g_entries += 1
            if e["introducedChapterSlug"] is not None:
                assert e["introducedChapterSlug"] in course_ch_slugs[e["courseSlug"]], (
                    f"Invalid introducedChapterSlug {e['courseSlug']}/{e['introducedChapterSlug']}"
                )
                resolved_g_entries += 1
    res_rate = resolved_g_entries / total_g_entries if total_g_entries else 0.0
    assert res_rate >= 0.95, f"Glossary exact chapter mapping rate {res_rate:.3%} below 95% threshold"

    # Validate flashcards.json
    mfcs = json.loads((mobile_dir / "flashcards.json").read_text(encoding="utf-8"))
    assert len(mfcs) == m_stats["flashcards"] >= 2404
    fc_id_re = re.compile(
        r"^(?:gl:[a-z0-9-]+|qz:neuroscience:(?:fc:)?[0-9a-f]{12}|(?:sc|tk):[a-z0-9-]+:[a-z0-9_-]+:[0-9a-f]{12})$"
    )
    prefix_kind_map = {"gl": "glossary", "qz": "quiz", "sc": "selfcheck", "tk": "takeaway"}
    seen_fc_ids: set[str] = set()
    fc_kind_counts = Counter()
    neuro_mcq = 0
    neuro_fc = 0
    evo_bio_mcqs = 0
    fc_dangling_opt_re = re.compile(r"(?:(?:^|\s)-\s*[A-D]|(?:^|[.!?:)\"”'’—–]\s+)[A-D])\.$")
    fc_dangling_num_re = re.compile(r"(?:^|[.!?:)\"”'’—–]\s+)\d{1,2}\.$")
    fc_dangling_abbr_re = re.compile(r"\b(?:vs|p\.m|a\.m|e\.g|i\.e)\.$", re.I)

    def _has_unclosed_paren(val: str, is_display: bool, disable_im: bool) -> bool:
        chk = val
        if is_display:
            spans = repo_build._find_math_spans(val, disable_inline_math=disable_im)
            if spans:
                parts: list[str] = []
                p = 0
                for st, en in spans:
                    parts.append(val[p:st])
                    p = en
                parts.append(val[p:])
                chk = "".join(parts)
        chk = re.sub(r"\([^()\[\]]+\]", " ", chk)
        depth = 0
        for ch in chk:
            if ch == "(":
                depth += 1
            elif ch == ")" and depth > 0:
                depth -= 1
        return depth > 0

    for fc in mfcs:
        fid = fc["id"]
        assert fc_id_re.fullmatch(fid), f"Invalid flashcard id format: {fid}"
        assert fid not in seen_fc_ids, f"Duplicate flashcard id: {fid}"
        seen_fc_ids.add(fid)
        pref = fid.split(":", 1)[0]
        assert fc["kind"] == prefix_kind_map[pref], f"Kind mismatch for {fid}: {fc['kind']}"
        fc_kind_counts[fc["kind"]] += 1
        if fid.startswith("qz:neuroscience:fc:"):
            neuro_fc += 1
        elif fid.startswith("qz:neuroscience:"):
            neuro_mcq += 1

        for fld in ("front", "back", "frontTts", "backTts", "hint"):
            assert isinstance(fc.get(fld), str) and fc[fld].strip(), f"Empty {fld} in flashcard {fid}"
        assert not fc["back"].startswith((")*", "):")) and "] )*:" not in fc["back"] and "] ):" not in fc["back"], (
            f"Corrupted leading ref prefix in back of {fid}"
        )
        assert not fc["backTts"].startswith((")*", "):")), f"Corrupted leading ref prefix in backTts of {fid}"
        all_non_math = all(cs in non_math_courses for cs in fc["courses"])
        for fld in ("front", "back"):
            val = fc[fld]
            assert "**" not in val and "```" not in val and "`" not in val, (
                f"Raw Markdown bold/code leaked in {fld} of {fid}"
            )
            assert not md_tbl_sep_re.search(val), f"Raw Markdown table separator leaked in {fld} of {fid}"
            if val.endswith("..."):
                assert len(re.findall(r"(?<!\\)\$\$", val)) % 2 == 0, (
                    f"Truncated flashcard {fid} ({fld}) has unbalanced $$ delimiter"
                )
                assert val.count("\\begin{") == val.count("\\end{"), (
                    f"Truncated flashcard {fid} ({fld}) has mismatched \\begin/\\end"
                )
                if not all_non_math:
                    no_dd = repo_build._replace_display_math_linear(val, lambda _: " ")
                    assert len(re.findall(r"(?<!\\)\$", no_dd)) % 2 == 0, (
                        f"Truncated flashcard {fid} ({fld}) has unbalanced inline $ delimiter"
                    )
        for tts_fld in ("frontTts", "backTts"):
            _assert_clean_tts(fc[tts_fld], f"{tts_fld} of {fid}")
        for fld in ("front", "back", "frontTts", "backTts"):
            v = fc[fld]
            assert not fc_dangling_opt_re.search(v), f"Dangling MCQ option label in {fld} of {fid}: {v[-40:]!r}"
            assert not fc_dangling_num_re.search(v), f"Dangling numbered marker in {fld} of {fid}: {v[-40:]!r}"
            assert not fc_dangling_abbr_re.search(v), f"Broken abbreviation ending in {fld} of {fid}: {v[-40:]!r}"
            if v.endswith("...") or (fc["kind"] == "selfcheck" and len(v) >= 510):
                assert not _has_unclosed_paren(v, fld in ("front", "back"), all_non_math), (
                    f"Truncated flashcard {fid} ({fld}) leaves unclosed '('"
                )
        if fid.startswith("sc:evolutionary-biology:master-quiz-and-answer-key:"):
            evo_bio_mcqs += 1
            m_ans = re.search(r"Correct Answer:\s*([A-D])\b", fc["back"])
            assert m_ans, f"Missing Correct Answer letter in back of {fid}"
            ans_ltr = m_ans.group(1)
            assert re.search(rf"(?:^|\s)-\s*{ans_ltr}\.\s+\S", fc["front"]), (
                f"Correct Answer option {ans_ltr} missing text in front of {fid}"
            )
            assert re.search(rf"(?:^|\s){ans_ltr}\.\s+\S", fc["frontTts"]), (
                f"Correct Answer option {ans_ltr} missing text in frontTts of {fid}"
            )
        assert fc["pillar"] in valid_pillars
        assert isinstance(fc["courses"], list) and len(fc["courses"]) >= 1
        for cs in fc["courses"]:
            assert cs in course_ch_slugs
        assert type(fc["isBridge"]) is bool
        assert fc["unlockScope"] in {"micro_card", "chapter", "course_started"}
        lc_pairs = set()
        for lc in fc["linkedChapters"]:
            pair = (lc["courseSlug"], lc["chapterSlug"])
            assert pair not in lc_pairs, f"Duplicate linkedChapter {pair} in {fid}"
            lc_pairs.add(pair)
            assert lc["courseSlug"] in course_ch_slugs and lc["chapterSlug"] in course_ch_slugs[lc["courseSlug"]], (
                f"Invalid linkedChapter {pair} in {fid}"
            )
        mc_id = fc["microCardId"]
        if mc_id is not None:
            assert mc_id in all_micro_card_ids, f"Invalid microCardId {mc_id} in {fid}"
        if fc["unlockScope"] == "micro_card":
            assert mc_id is not None and len(fc["linkedChapters"]) >= 1, f"micro_card scope missing link in {fid}"
        elif fc["unlockScope"] == "chapter":
            assert len(fc["linkedChapters"]) >= 1, f"chapter scope missing linkedChapters in {fid}"
        elif fc["unlockScope"] == "course_started":
            assert mc_id is None and len(fc["linkedChapters"]) == 0, (
                f"course_started scope must have null microCardId and empty linkedChapters in {fid}"
            )

    assert fc_kind_counts["glossary"] == 2310, f"Expected 2310 glossary flashcards, got {fc_kind_counts['glossary']}"
    assert neuro_mcq == 48 and neuro_fc == 48, f"Expected 48+48 neuro quiz cards, got {neuro_mcq}+{neuro_fc}"
    assert evo_bio_mcqs == 39, f"Expected 39 evolutionary-biology master quiz cards, got {evo_bio_mcqs}"
    assert fc_kind_counts["selfcheck"] >= 46, f"Expected >= 46 selfcheck cards, got {fc_kind_counts['selfcheck']}"
    assert fc_kind_counts["takeaway"] >= 100, f"Expected >= 100 takeaway cards, got {fc_kind_counts['takeaway']}"

    # Validate bridges.json
    mbridges = json.loads((mobile_dir / "bridges.json").read_text(encoding="utf-8"))
    blist = mbridges.get("bridges", [])
    assert len(blist) == 43, f"Expected 43 bridges, got {len(blist)}"
    seen_bids: set[str] = set()
    for br in blist:
        assert br["id"] not in seen_bids
        seen_bids.add(br["id"])
        non_empty_links = 0
        for lk in br["links"]:
            assert set(lk.keys()) == {"courseSlug", "courseTitle", "pillar", "chapterSlug", "chapterTitle"}
            assert lk["courseSlug"] in course_ch_slugs
            assert lk["courseTitle"].strip() and lk["pillar"] in valid_pillars
            if lk["chapterSlug"]:
                assert lk["chapterSlug"] in course_ch_slugs[lk["courseSlug"]], (
                    f"Invalid bridge chapter {lk['courseSlug']}/{lk['chapterSlug']}"
                )
                assert lk["chapterTitle"].strip(), f"Empty bridge chapterTitle for {lk}"
                non_empty_links += 1
        assert non_empty_links >= 2, f"Bridge {br['id']} has fewer than 2 resolved chapter links"

    return {
        "stats": m_stats,
        "glossaryResolutionRate": res_rate,
        "flashcardKinds": dict(fc_kind_counts),
    }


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
    courses_cfg = json.loads((REPO_ROOT / "courses.json").read_text(encoding="utf-8"))
    _check_pillar_count_copy(courses_cfg, "courses.json")
    _check_pillar_count_copy(catalog, "site/data/catalog.js")

    # 2. Unresolved .md/.py links & currency regression check across all 21 course bundles
    course_ch_slugs: dict[str, set[str]] = {}
    web_course_tocs: dict[str, dict[str, list[dict]]] = {}
    for c in catalog["courses"]:
        slug = c["slug"]
        bundle_txt = (REPO_ROOT / f"site/data/courses/{slug}.js").read_text(encoding="utf-8")
        m = re.search(r"window\.__RKR_REGISTER_COURSE__\([^,]+,\s*(\{.*\})\s*\);\s*$", bundle_txt, re.S)
        assert m, f"Could not parse course bundle {slug}.js"
        cdata = json.loads(m.group(1))
        course_ch_slugs[slug] = {ch["slug"] for ch in cdata["chapters"]}
        web_course_tocs[slug] = {ch["slug"]: ch["toc"] for ch in cdata["chapters"]}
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

    # 7b. Mobile export pipeline integrity checks
    mobile_report = check_mobile_exports(catalog, web_course_tocs, course_ch_slugs)

    # 8. Idempotency & byte-for-byte determinism check
    s1 = repo_build.build()
    m1_bytes, m1_hashes = _snapshot_mobile_dir(REPO_ROOT / "site/mobile")
    s2 = repo_build.build()
    m2_bytes, m2_hashes = _snapshot_mobile_dir(REPO_ROOT / "site/mobile")
    assert s1 == s2, f"Non-idempotent build stats: {s1} != {s2}"
    assert m1_bytes == m2_bytes, "site/mobile/manifest.json is not byte-for-byte deterministic"
    assert m1_hashes == m2_hashes, "site/mobile/ bundle hashes differ across rebuilds"
    assert len(m1_hashes) == 30, f"Expected 30 JSON files in site/mobile/, got {len(m1_hashes)}"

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

    ms = mobile_report["stats"]
    print("\nALL REPOSITORY VERIFICATION CHECKS PASSED!")
    print(f"Verified: {stats['pillars']} pillars, {stats['courses']} courses, {stats['chapters']} chapters, {stats['words']:,} words, {len(glossary)} glossary terms ({len(bridges)} bridges), {stats['flashcards']} flashcards.")
    print(
        f"Verified Mobile Export: {ms['microCards']} micro-cards, {ms['flashcards']} flashcards "
        f"({mobile_report['flashcardKinds']}), {ms['glossaryTerms']} glossary terms "
        f"({mobile_report['glossaryResolutionRate']:.2%} exact chapter mapped), {ms['bridges']} bridges, "
        f"{ms['labFiles']} lab files, 0/335 TOC mismatches, byte-for-byte deterministic."
    )


if __name__ == "__main__":
    main()
