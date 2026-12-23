#!/usr/bin/env python3
"""Build script for Ryan's Unified Knowledge Repository.

Stdlib-only, UTF-8, offline-first, and idempotent.
Reads `courses.json` + `content/` + `labs/`, compiles all Markdown chapters,
builds the unified glossary, spaced-review flashcards, search index, concept graph,
cross-domain chapter links, lazy-loaded JS course bundles, `INDEX.md`, and `README.md`.
"""

from __future__ import annotations

import bisect
import hashlib
import html
import json
import os
import re
from pathlib import Path
from typing import Any, Callable


REPO_ROOT = Path(__file__).resolve().parent
MANIFEST_PATH = REPO_ROOT / "courses.json"
SITE_DATA_DIR = REPO_ROOT / "site" / "data"
COURSES_DATA_DIR = SITE_DATA_DIR / "courses"
SITE_MOBILE_DIR = REPO_ROOT / "site" / "mobile"


def slugify(text: str, used: set[str] | None = None) -> str:
    clean = re.sub(r"<[^>]+>", "", text)
    clean = re.sub(r"`([^`]+)`", r"\1", clean)
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
    clean = clean.lower().strip()
    clean = re.sub(r"[^\w\s-]", "", clean)
    clean = re.sub(r"[\s_]+", "-", clean).strip("-")
    if not clean:
        clean = "section"
    if used is None:
        return clean
    cand = clean
    i = 2
    while cand in used:
        cand = f"{clean}-{i}"
        i += 1
    used.add(cand)
    return cand


def chapter_slug_from_rel(rel_path: str) -> str:
    stem = Path(rel_path).stem.lower()
    stem = re.sub(r"[^a-z0-9_-]+", "-", stem).strip("-")
    return stem or "chapter"


def strip_md_inline(text: str) -> str:
    t = re.sub(r"```[\s\S]*?```", " ", text)
    t = re.sub(r"\$\$[\s\S]*?\$\$", " ", t)
    t = re.sub(r"`([^`]+)`", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    t = re.sub(r"(?m)^>\s*", "", t)
    t = re.sub(r"[*_~#]+", "", t)
    t = re.sub(r"\\\$", "$", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


def clean_heading_text(raw_restored: str) -> str:
    s = re.sub(r"</?(?:code|span|strong|em|del|a|sub|sup|kbd)[^>]*>", "", raw_restored, flags=re.I)
    s = html.unescape(s)
    s = re.sub(r"\$\$([^$]+)\$\$", r"\1", s)
    s = re.sub(r"\$([^$]+)\$", r"\1", s)
    return strip_md_inline(s)


def extract_title_and_summary(md_text: str, fallback: str) -> tuple[str, str]:
    title = fallback
    for line in md_text.splitlines():
        m = re.match(r"^#\s+(.+?)\s*$", line)
        if m:
            title = strip_md_inline(m.group(1))
            break
    summary = ""
    in_code = False
    for line in md_text.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s or s.startswith("#") or s.startswith("---") or s.startswith("|") or s.startswith("<a "):
            continue
        if s.startswith(">"):
            cand = strip_md_inline(s.lstrip("> "))
            if cand.startswith("[!"):
                continue
        else:
            cand = strip_md_inline(s)
        if len(cand) >= 30:
            summary = cand[:220] + ("..." if len(cand) > 220 else "")
            break
    return title, summary


# ---------------------------------------------------------------------------
# Currency-safe LaTeX + GFM Markdown Compiler
# ---------------------------------------------------------------------------

CURRENCY_WORDS = (
    " dollar", " buck", " cent", " ticket", " cash", " profit", " loss",
    " price", " cost", " million", " billion", " thousand", " vs.", " vs ",
    " or ", " and ", " per ", " more ", " less ", " with ", " from ",
    " instead ", " flat ", " average ", " worth ", " fee", " budget",
)
MATH_HINT_CHARS = set("\\=<>^_{}")


def looks_like_inline_math(inner: str, next_char: str) -> bool:
    if not inner or "\n" in inner or len(inner) > 260:
        return False
    if inner[0].isspace() or inner[-1].isspace():
        return False
    if next_char and next_char.isdigit():
        return False
    # Reject obvious currency spans like "$10 and $20" or "$2**. If you roll..."
    if re.match(r"^\d[\d,.]*(?:\*\*|__)", inner):
        return False
    has_math_hint = any(c in inner for c in MATH_HINT_CHARS)
    if not has_math_hint:
        low = " " + inner.lower() + " "
        if any(w in low for w in CURRENCY_WORDS):
            return False
        if re.match(r"^\d[\d,.]*\s+[A-Za-z]{2,}", inner):
            return False
    return True


class MarkdownCompiler:
    TABLE_SEP_RE = re.compile(r"^\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?$")

    def __init__(
        self,
        course_slug: str,
        chapter_rel: str,
        chapter_map: dict[str, str],
        content_dir: str = "",
        disable_inline_math: bool = False,
        used_ids: set[str] | None = None,
    ):
        self.course_slug = course_slug
        self.chapter_rel = chapter_rel
        self.chapter_dir = Path(chapter_rel).parent
        self.chapter_map = chapter_map
        self.content_dir = content_dir.strip("/")
        self.disable_inline_math = disable_inline_math
        self.toc: list[dict[str, Any]] = []
        self.used_ids: set[str] = used_ids if used_ids is not None else set()
        self.placeholders: dict[str, str] = {}
        self.ph_counter = 0

    def _add_ph(self, prefix: str, value: str) -> str:
        key = f"\x00{prefix}_{self.ph_counter}\x00"
        self.ph_counter += 1
        self.placeholders[key] = value
        return key

    def _protect_blocks(self, text: str) -> str:
        # 1. Fenced code blocks (``` or ~~~)
        fence_re = re.compile(r"(?m)^[ \t]{0,3}(`{3,}|~{3,})([^\n]*)\n([\s\S]*?)^[ \t]{0,3}\1[ \t]*$")

        def repl_fence(m: re.Match[str]) -> str:
            lang = m.group(2).strip().split()[0].lower() if m.group(2).strip() else ""
            body = m.group(3).rstrip("\n")
            if lang == "mermaid":
                rendered = f'<div class="mermaid-block"><pre class="mermaid">{html.escape(body)}</pre></div>'
            else:
                lang_label = html.escape(lang) if lang else "text"
                rendered = (
                    f'<div class="code-block">'
                    f'<div class="code-header"><span class="code-lang">{lang_label}</span></div>'
                    f'<pre><code class="language-{lang_label}">{html.escape(body)}</code></pre>'
                    f'</div>'
                )
            return self._add_ph("CODE", rendered)

        text = fence_re.sub(repl_fence, text)

        # 2. Display math $$...$$
        disp_re = re.compile(r"(?<!\\)\$\$([\s\S]+?)(?<!\\)\$\$")

        def repl_disp(m: re.Match[str]) -> str:
            inner = m.group(1).strip()
            # Check surrounding line context: if inside a table row or inline prose, keep inline wrapper
            start_pos = m.start()
            line_start = text.rfind("\n", 0, start_pos) + 1
            line_end = text.find("\n", m.end())
            if line_end == -1:
                line_end = len(text)
            line_ctx = text[line_start:line_end].strip()
            escaped = html.escape(inner)
            if line_ctx.startswith("|") or (not line_ctx.startswith("$$") and len(line_ctx) > len(m.group(0)) + 4):
                rendered = f'<span class="math-inline">$${escaped}$$</span>'
                return self._add_ph("IMATH", rendered)
            rendered = f'<div class="math-display">$${escaped}$$</div>'
            return "\n" + self._add_ph("DMATH", rendered) + "\n"

        text = disp_re.sub(repl_disp, text)

        # 3. Protect inline code `...` BEFORE inline math so `$...$` never collides
        icode_re = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1")

        def repl_icode(m: re.Match[str]) -> str:
            rendered = f"<code>{html.escape(m.group(2))}</code>"
            return self._add_ph("ICODE", rendered)

        text = icode_re.sub(repl_icode, text)

        # 4. Inline math $...$ with currency-safe matching (optional skip for currency-heavy courses)
        if self.disable_inline_math:
            return text
        out_lines = []
        for line in text.splitlines():
            out_lines.append(self._protect_inline_math_line(line))
        return "\n".join(out_lines)

    def _protect_inline_math_line(self, line: str) -> str:
        res: list[str] = []
        i = 0
        n = len(line)
        while i < n:
            if line[i] == "$" and (i == 0 or line[i - 1] != "\\"):
                # find next unescaped $ on the same line
                j = i + 1
                matched = False
                while j < n:
                    if line[j] == "$" and line[j - 1] != "\\":
                        inner = line[i + 1 : j]
                        next_ch = line[j + 1] if j + 1 < n else ""
                        if looks_like_inline_math(inner, next_ch):
                            ph = self._add_ph("IMATH", f'<span class="math-inline">${html.escape(inner)}$</span>')
                            res.append(ph)
                            i = j + 1
                            matched = True
                            break
                        else:
                            # If j is a currency sign like "$10 ... $20", advance i to j so j gets checked fairly
                            break
                    j += 1
                if not matched:
                    res.append(line[i])
                    i += 1
            else:
                res.append(line[i])
                i += 1
        return "".join(res)

    def _resolve_link(self, raw_url: str) -> tuple[str, bool, str]:
        url = raw_url.strip()
        if url.startswith(("http://", "https://", "mailto:")):
            return url, True, ""
        if url.startswith("#"):
            anchor = url[1:]
            cur_slug = self.chapter_map.get(self.chapter_rel, "")
            return f"#/course/{self.course_slug}/{cur_slug}?anchor={anchor}", False, anchor

        base_part, anchor = (url.split("#", 1) + [""])[:2]
        if base_part.lower().endswith(".html"):
            return f"#/labs/{self.course_slug}", False, ""
        if base_part.lower().endswith(".py") and self.content_dir:
            norm_py = os.path.normpath(os.path.join(str(self.chapter_dir), base_part)).replace("\\", "/")
            if norm_py.startswith("./"):
                norm_py = norm_py[2:]
            if (REPO_ROOT / self.content_dir / norm_py).is_file():
                return f"./{self.content_dir}/{norm_py}", True, ""
            return "./build.py", True, ""
        if base_part.lower().endswith(".md"):
            norm_rel = os.path.normpath(os.path.join(str(self.chapter_dir), base_part)).replace("\\", "/")
            if norm_rel.startswith("./"):
                norm_rel = norm_rel[2:]
            target_slug = self.chapter_map.get(norm_rel)
            if not target_slug:
                # Try basename match as safe fallback
                base_name = Path(base_part).name
                for k, v in self.chapter_map.items():
                    if Path(k).name == base_name:
                        target_slug = v
                        break
            if target_slug:
                href = f"#/course/{self.course_slug}/{target_slug}"
                if anchor:
                    href += f"?anchor={anchor}"
                return href, False, anchor
        return url, False, anchor

    def _render_inline(self, text: str) -> str:
        # Unescape escaped markdown dollar/punct in prose (placeholders are already protected)
        text = text.replace(r"\$", "$")
        text = html.escape(text, quote=False)

        # Inline markdown links [label](url): swap rendered <a> tags with delimiter-free tokens
        # before inline formatting so **[label](url)** and *[label](url)* render properly.
        link_re = re.compile(r"\[([^\]]+)\]\(([^)\s]+)(?:\s+&quot;[^&]*&quot;)?\)")
        link_tokens: dict[str, str] = {}

        def repl_link(m: re.Match[str]) -> str:
            label = m.group(1)
            raw_url = html.unescape(m.group(2))
            href, is_ext, anchor = self._resolve_link(raw_url)
            label_rendered = self._render_inline_formatting(label)
            if is_ext:
                rendered_a = f'<a href="{html.escape(href)}" target="_blank" rel="noopener noreferrer">{label_rendered}</a>'
            else:
                data_attr = f' data-anchor="{html.escape(anchor)}"' if anchor else ""
                rendered_a = f'<a href="{html.escape(href)}"{data_attr}>{label_rendered}</a>'
            tok = f"\x01L{len(link_tokens)}\x01"
            link_tokens[tok] = rendered_a
            return tok

        text = link_re.sub(repl_link, text)

        # Preserve inline <br> or <sup>/<sub>/<kbd> if escaped
        text = re.sub(r"&lt;(br\s*/?|/?sup|/?sub|/?kbd|/?mark|/?em|/?strong)&gt;", r"<\1>", text, flags=re.I)
        formatted = self._render_inline_formatting(text)
        for tok, rendered_a in link_tokens.items():
            formatted = formatted.replace(tok, rendered_a)
        return formatted

    def _render_inline_formatting(self, text: str) -> str:
        # Don't run formatting inside HTML tags (<a ...> etc.)
        parts = re.split(r"(<[^>]+>)", text)
        out = []
        for idx, part in enumerate(parts):
            if idx % 2 == 1:
                out.append(part)
                continue
            s = part
            s = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", s)
            s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
            s = re.sub(r"__(.+?)__", r"<strong>\1</strong>", s)
            s = re.sub(r"(?<!\*)\*([^\s*](?:.*?[^\s*])?)\*(?!\*)", r"<em>\1</em>", s)
            s = re.sub(r"(?<![A-Za-z0-9_])_([^\s_](?:.*?[^\s_])?)_(?![A-Za-z0-9_])", r"<em>\1</em>", s)
            s = re.sub(r"~~(.+?)~~", r"<del>\1</del>", s)
            out.append(s)
        return "".join(out)

    def _restore_placeholders(self, text: str) -> str:
        # Restore iteratively because IMATH could sit inside table/headings, and ICODE/CODE never nest
        for _ in range(3):
            found = False
            for k, v in self.placeholders.items():
                if k in text:
                    text = text.replace(k, v)
                    found = True
            if not found:
                break
        return text

    def _unescape_table_code_pipes(self, cell_text: str) -> str:
        # Authors write `a \| b` inside GFM table cells so pipes inside backticks don't split columns;
        # strip the escaping backslash from ICODE placeholders only (never IMATH, where \| is norm).
        for ph in re.findall(r"\x00ICODE_\d+\x00", cell_text):
            if ph in self.placeholders:
                self.placeholders[ph] = self.placeholders[ph].replace(r"\|", "|")
        return cell_text

    def _parse_table(self, lines: list[str], start: int) -> tuple[str, int]:
        header_line = lines[start].strip()
        sep_line = lines[start + 1].strip()

        def split_row(row: str) -> list[str]:
            r = row.strip()
            if r.startswith("|"):
                r = r[1:]
            if r.endswith("|"):
                r = r[:-1]
            # Respect escaped pipes \|
            cells = re.split(r"(?<!\\)\|", r)
            return [c.replace(r"\|", "|").strip() for c in cells]

        headers = split_row(header_line)
        seps = split_row(sep_line)
        aligns = []
        for s in seps:
            st = s.strip()
            if st.startswith(":") and st.endswith(":"):
                aligns.append("center")
            elif st.endswith(":"):
                aligns.append("right")
            else:
                aligns.append("left")

        i = start + 2
        rows = []
        while i < len(lines):
            ln = lines[i].strip()
            if not ln or "|" not in ln:
                break
            rows.append(split_row(ln))
            i += 1

        ths = []
        for idx, h in enumerate(headers):
            al = aligns[idx] if idx < len(aligns) else "left"
            ths.append(f'<th style="text-align:{al}">{self._render_inline(self._unescape_table_code_pipes(h))}</th>')

        trs = []
        for row in rows:
            tds = []
            for idx in range(len(headers)):
                val = row[idx] if idx < len(row) else ""
                al = aligns[idx] if idx < len(aligns) else "left"
                tds.append(f'<td style="text-align:{al}">{self._render_inline(self._unescape_table_code_pipes(val))}</td>')
            trs.append("<tr>" + "".join(tds) + "</tr>")

        tbl_html = (
            '<div class="table-wrap"><table>'
            f"<thead><tr>{''.join(ths)}</tr></thead>"
            f"<tbody>{''.join(trs)}</tbody>"
            "</table></div>"
        )
        return tbl_html, i

    def _parse_list(self, lines: list[str], start: int) -> tuple[str, int]:
        list_re = re.compile(r"^([ ]*)([-*+]|\d+[.)])\s+(.*)$")
        m0 = list_re.match(lines[start])
        assert m0 is not None
        base_indent = len(m0.group(1))
        is_ol = bool(re.match(r"\d+[.)]", m0.group(2)))
        tag = "ol" if is_ol else "ul"
        items: list[str] = []
        i = start
        n = len(lines)

        while i < n:
            line = lines[i]
            if not line.strip():
                # Peek ahead to see if list continues at >= base_indent
                j = i + 1
                while j < n and not lines[j].strip():
                    j += 1
                if j < n and list_re.match(lines[j]):
                    m_next = list_re.match(lines[j])
                    if m_next and len(m_next.group(1)) >= base_indent:
                        i = j
                        continue
                break

            m = list_re.match(line)
            if m:
                indent = len(m.group(1))
                marker = m.group(2)
                item_is_ol = bool(re.match(r"\d+[.)]", marker))
                if indent < base_indent:
                    break
                if indent > base_indent:
                    sub_html, i = self._parse_list(lines, i)
                    if items:
                        items[-1] = items[-1][:-5] + sub_html + "</li>"
                    else:
                        items.append(f"<li>{sub_html}</li>")
                    continue
                if item_is_ol != is_ol:
                    break

                content = m.group(3)
                # Task list checkbox
                task_m = re.match(r"^\[([ xX])\]\s+(.*)$", content)
                if task_m:
                    checked = " checked" if task_m.group(1).lower() == "x" else ""
                    content_html = (
                        f'<label class="task-item"><input type="checkbox" disabled{checked} /> '
                        f"<span>{self._render_inline(task_m.group(2))}</span></label>"
                    )
                else:
                    content_html = self._render_inline(content)

                i += 1
                # Continuation lines / nested blocks belonging to this list item
                cont_indent = base_indent + 2
                extra_parts: list[str] = []

                def has_cont_indent(raw_ln: str) -> bool:
                    return raw_ln.startswith(" " * cont_indent) or raw_ln.startswith("\t")

                def dedent_block(block_lines: list[str]) -> list[str]:
                    nonempty = [bl for bl in block_lines if bl.strip()]
                    if not nonempty:
                        return block_lines
                    indents = []
                    for bl in nonempty:
                        sp = len(bl) - len(bl.lstrip(" "))
                        indents.append(sp if sp > 0 else (cont_indent if bl.startswith("\t") else 0))
                    cut = min(indents)
                    out_bl: list[str] = []
                    for bl in block_lines:
                        if not bl.strip():
                            out_bl.append("")
                        elif bl.startswith(" " * cut):
                            out_bl.append(bl[cut:])
                        elif bl.startswith("\t"):
                            out_bl.append(bl[1:])
                        else:
                            out_bl.append(bl)
                    return out_bl

                def collect_indented_blocks(start_idx: int) -> tuple[list[str], int]:
                    collected: list[str] = []
                    k = start_idx
                    in_details = False
                    while k < n:
                        raw_k = lines[k]
                        st_k = raw_k.strip()
                        if not st_k:
                            peek = k + 1
                            while peek < n and not lines[peek].strip():
                                peek += 1
                            if peek < n and (has_cont_indent(lines[peek]) or in_details):
                                while k < peek:
                                    collected.append(lines[k])
                                    k += 1
                                continue
                            break
                        if not (has_cont_indent(raw_k) or in_details):
                            break
                        if "<details" in st_k.lower():
                            in_details = True
                        collected.append(raw_k)
                        if "</details>" in st_k.lower():
                            in_details = False
                        k += 1
                    return collected, k

                while i < n:
                    nxt = lines[i]
                    if not nxt.strip():
                        # Keep indented continuation blocks (tables, <details>, sub-paragraphs) inside this <li>
                        j = i + 1
                        while j < n and not lines[j].strip():
                            j += 1
                        if j < n and has_cont_indent(lines[j]):
                            nxt_m = list_re.match(lines[j])
                            if nxt_m and len(nxt_m.group(1)) > base_indent:
                                i = j
                                sub_html, i = self._parse_list(lines, i)
                                extra_parts.append(sub_html)
                                continue
                            sub_lines, i = collect_indented_blocks(j)
                            if sub_lines:
                                extra_parts.append(self._parse_blocks(dedent_block(sub_lines), collect_toc=False))
                                continue
                        break
                    nxt_m = list_re.match(nxt)
                    if nxt_m:
                        if len(nxt_m.group(1)) > base_indent:
                            sub_html, i = self._parse_list(lines, i)
                            extra_parts.append(sub_html)
                            continue
                        break
                    if has_cont_indent(nxt):
                        stripped = nxt.strip()
                        is_indented_table = (
                            "|" in stripped
                            and i + 1 < n
                            and "|" in lines[i + 1]
                            and self.TABLE_SEP_RE.match(lines[i + 1].strip())
                        )
                        if (
                            stripped.lower().startswith("<details")
                            or stripped.startswith((">", "#"))
                            or is_indented_table
                        ):
                            sub_lines, i = collect_indented_blocks(i)
                            if sub_lines:
                                extra_parts.append(self._parse_blocks(dedent_block(sub_lines), collect_toc=False))
                                continue
                        if re.match(r"^\x00(?:CODE|DMATH)_\d+\x00$", stripped):
                            extra_parts.append(stripped)
                        else:
                            extra_parts.append(" " + self._render_inline(stripped))
                        i += 1
                        continue
                    break

                items.append(f"<li>{content_html}{''.join(extra_parts)}</li>")
            else:
                break

        return f"<{tag}>{''.join(items)}</{tag}>", i

    def _parse_blocks(self, lines: list[str], collect_toc: bool = True) -> str:
        out: list[str] = []
        i = 0
        n = len(lines)
        list_re = re.compile(r"^([ ]*)([-*+]|\d+[.)])\s+(.*)$")

        while i < n:
            line = lines[i]
            stripped = line.strip()

            if not stripped:
                i += 1
                continue

            # Standalone block placeholder
            if re.match(r"^\x00(?:CODE|DMATH)_\d+\x00$", stripped):
                out.append(stripped)
                i += 1
                continue

            # Explicit anchor tag <a id="..."></a>
            if re.match(r'^<a\s+(?:id|name)=["\'][^"\']+["\']\s*>\s*</a>$', stripped, re.I):
                out.append(stripped)
                i += 1
                continue

            # <details> ... </details>
            if stripped.lower().startswith("<details"):
                detail_lines = [line]
                i += 1
                while i < n and "</details>" not in lines[i].lower():
                    detail_lines.append(lines[i])
                    i += 1
                if i < n:
                    detail_lines.append(lines[i])
                    i += 1
                raw_block = "\n".join(detail_lines)
                sum_m = re.search(r"<summary[^>]*>([\s\S]*?)</summary>", raw_block, re.I)
                summary_txt = sum_m.group(1).strip() if sum_m else "Details"
                inner_start = raw_block.find("</summary>")
                inner_end = raw_block.lower().rfind("</details>")
                if inner_start != -1 and inner_end != -1:
                    inner_md = raw_block[inner_start + len("</summary>") : inner_end]
                    inner_html = self._parse_blocks(inner_md.splitlines(), collect_toc=False)
                else:
                    inner_html = ""
                out.append(
                    f'<details class="study-details"><summary>{self._render_inline(summary_txt)}</summary>'
                    f'<div class="details-body">{inner_html}</div></details>'
                )
                continue

            # Headings
            h_m = re.match(r"^(#{1,6})\s+(.+?)\s*#*$", stripped)
            if h_m:
                level = len(h_m.group(1))
                raw_title = h_m.group(2)
                plain_title = clean_heading_text(self._restore_placeholders(raw_title))
                hid = slugify(plain_title, self.used_ids)
                if collect_toc and level in (2, 3):
                    self.toc.append({"level": level, "id": hid, "text": plain_title})
                out.append(f'<h{level} id="{hid}">{self._render_inline(raw_title)}</h{level}>')
                i += 1
                continue

            # Horizontal rule
            if re.match(r"^(?:---+|___+|\*\*\*+)$", stripped):
                out.append("<hr />")
                i += 1
                continue

            # Blockquotes & GitHub Callout Alerts
            if stripped.startswith(">"):
                bq_lines = []
                while i < n and lines[i].strip().startswith(">"):
                    raw_bq = lines[i].strip()[1:]
                    if raw_bq.startswith(" "):
                        raw_bq = raw_bq[1:]
                    bq_lines.append(raw_bq)
                    i += 1
                alert_m = re.match(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$", bq_lines[0].strip(), re.I)
                if alert_m:
                    kind = alert_m.group(1).lower()
                    title_rest = alert_m.group(2).strip()
                    body_lines = ([title_rest] if title_rest else []) + bq_lines[1:]
                    inner_html = self._parse_blocks(body_lines, collect_toc=False)
                    icons = {
                        "note": "Info",
                        "tip": "Tip",
                        "important": "Important",
                        "warning": "Warning",
                        "caution": "Caution",
                    }
                    out.append(
                        f'<div class="callout callout-{kind}">'
                        f'<div class="callout-title">{icons.get(kind, kind.title())}</div>'
                        f'<div class="callout-body">{inner_html}</div>'
                        f"</div>"
                    )
                else:
                    inner_html = self._parse_blocks(bq_lines, collect_toc=False)
                    out.append(f"<blockquote>{inner_html}</blockquote>")
                continue

            # Tables
            if i + 1 < n and "|" in stripped and "|" in lines[i + 1] and self.TABLE_SEP_RE.match(lines[i + 1].strip()):
                tbl_html, i = self._parse_table(lines, i)
                out.append(tbl_html)
                continue

            # Lists
            if list_re.match(line):
                lst_html, i = self._parse_list(lines, i)
                out.append(lst_html)
                continue

            # Paragraph (collect lines until blank or block starter)
            para_lines = [stripped]
            i += 1
            while i < n:
                nxt = lines[i]
                nxt_s = nxt.strip()
                if (
                    not nxt_s
                    or nxt_s.startswith(("#", ">", "<details", "<a "))
                    or re.match(r"^(?:---+|___+|\*\*\*+)$", nxt_s)
                    or re.match(r"^\x00(?:CODE|DMATH)_\d+\x00$", nxt_s)
                    or list_re.match(nxt)
                    or (i + 1 < n and "|" in nxt_s and "|" in lines[i + 1] and self.TABLE_SEP_RE.match(lines[i + 1].strip()))
                ):
                    break
                para_lines.append(nxt_s)
                i += 1
            out.append(f"<p>{self._render_inline(' '.join(para_lines))}</p>")

        return "\n".join(out)

    def compile(self, md_text: str) -> tuple[str, list[dict[str, Any]]]:
        protected = self._protect_blocks(md_text)
        body_html = self._parse_blocks(protected.splitlines(), collect_toc=True)
        final_html = self._restore_placeholders(body_html)
        return final_html, self.toc


# ---------------------------------------------------------------------------
# Unified Master Glossary Extractor
# ---------------------------------------------------------------------------

def normalize_term_key(raw_term: str) -> str:
    t = strip_md_inline(raw_term)
    # Remove pronunciation guides or symbol tags in parentheses e.g. "Ad Hominem (*ad HOM...*)" or "Action ($S$)"
    t = re.sub(r"\([^)]*\)", "", t)
    t = re.sub(r"\$[^$]*\$", "", t)
    t = t.lower().strip()
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return t


def clean_term_display(raw_term: str) -> str:
    t = strip_md_inline(raw_term)
    t = re.sub(r"\s+", " ", t).strip()
    return t.rstrip(":—–- ")


def extract_course_glossary(course: dict[str, Any], content_dir: Path, chapter_map: dict[str, str]) -> list[dict[str, Any]]:
    g_rel = course["glossaryFile"]
    g_path = content_dir / g_rel
    text = g_path.read_text(encoding="utf-8")
    target_heading = course["glossaryHeading"].strip()
    lines = text.splitlines()

    start_idx = -1
    start_level = 2
    for idx, line in enumerate(lines):
        if line.strip() == target_heading:
            start_idx = idx + 1
            start_level = len(line.split()[0])
            break
    if start_idx == -1:
        # Case-insensitive fallback match
        for idx, line in enumerate(lines):
            if re.match(r"^#{1,3}\s+", line) and target_heading.lstrip("# ").lower() in line.lower():
                start_idx = idx + 1
                start_level = len(line.split()[0])
                break
    if start_idx == -1:
        raise RuntimeError(f"Could not find glossary heading '{target_heading}' in {g_path}")

    section_lines: list[str] = []
    for line in lines[start_idx:]:
        hm = re.match(r"^(#{1,3})\s+(.+?)\s*$", line)
        if hm:
            lvl = len(hm.group(1))
            htxt = strip_md_inline(hm.group(2))
            # Allow letter/sub-range headings inside glossary (e.g. "## A", "### A–C", "## 0–9")
            is_letter_hdr = bool(re.match(r"^(?:[A-Z0-9](?:\s*[–-]\s*[A-Z0-9])?)$", htxt))
            if lvl <= start_level and not is_letter_hdr:
                break
        section_lines.append(line)

    entries: list[dict[str, Any]] = []
    g_slug = chapter_map[g_rel]
    md_link_re = re.compile(r"\[[^\]]+\]\(([^)\s]+\.md(?:#[^)\s]*)?)\)", re.I)
    current_section_links: list[str] = []
    current_section_ref: str = ""

    def add_entry(
        raw_term: str,
        raw_def: str,
        ref: str = "",
        md_links: list[str] | None = None,
        col_ref: str = "",
        raw_def_override: str | None = None,
    ) -> None:
        term = clean_term_display(raw_term)
        defn = strip_md_inline(raw_def)
        had_explicit_ref = bool(ref)
        # Extract inline source ref like *(Ch. 01)* or (Vol 02) or *([Module 06](...))*
        if not ref:
            m_ref = re.match(r"^\*?\(([^)]{1,60})\)\*?\s*[:—–-]?\s*(.*)$", defn)
            if m_ref:
                ref = m_ref.group(1).strip()
                defn = m_ref.group(2).strip()
        if not ref:
            m_tail = re.search(r"\((Vol\s+\d+[^)]*|Ch\.?\s*\d+[^)]*|Part\s+\d+[^)]*|Level\s+\d+[^)]*|Module\s+\d+[^)]*)\)\s*\.?$", defn, re.I)
            if m_tail:
                ref = m_tail.group(1).strip()
        defn = re.sub(r"^[:—–\s-]+", "", defn).strip()

        raw_def_src = (raw_def_override if raw_def_override is not None else raw_def).strip()
        raw_def_mobile = raw_def_src
        if not had_explicit_ref:
            m_raw_ref = re.match(
                r"^\*?\(((?:[^()]|\([^()]*\)){1,200})\)\*?\s*[:—–-]?\s*(.*)$",
                raw_def_mobile,
            )
            if (
                m_raw_ref
                and len(strip_md_inline(m_raw_ref.group(1))) <= 60
                and m_raw_ref.group(2).strip()
            ):
                raw_def_mobile = m_raw_ref.group(2).strip()
            else:
                m_raw_tail = re.search(
                    r"\s*\(\s*\*?\[?(?:Vol\.?\s+\d+|Ch\.?\s*\d+|Part\s+\d+|Level\s+\d+|Module\s+\d+)(?:[^()]|\([^()]*\))*\)\s*\.?$",
                    raw_def_mobile,
                    re.I,
                )
                if m_raw_tail:
                    raw_def_mobile = raw_def_mobile[: m_raw_tail.start()].strip()
        raw_def_mobile = re.sub(r"^[:—–\s-]+", "", raw_def_mobile).strip() or raw_def_src

        combined_links = list(
            dict.fromkeys(
                (md_links or [])
                + md_link_re.findall(raw_def_src)
                + md_link_re.findall(raw_term)
                + current_section_links
            )
        )

        if term and defn and len(term) <= 100 and len(defn) >= 8:
            entries.append({
                "term": term,
                "normKey": normalize_term_key(raw_term),
                "definition": defn,
                "sourceRef": ref,
                "courseSlug": course["slug"],
                "courseTitle": course["shortTitle"],
                "pillar": course["pillar"],
                "chapterSlug": g_slug,
                "_rawTerm": raw_term.strip(),
                "_rawDef": raw_def_mobile,
                "_mdLinks": combined_links,
                "_colRef": col_ref or current_section_ref,
            })

    bullet_re = re.compile(r"^(?:-|\*|\d+\.)\s+\*\*(.+?)\*\*\s*(.*)$")
    sub_bullet_re = re.compile(r"^\s*(?:-|\*)\s+(.*)$")
    def_col = int(course.get("glossaryDefCol", 1))
    pending_term: str | None = None
    pending_parts: list[str] = []
    pending_raw_parts: list[str] = []
    pending_links: list[str] = []
    pending_ref: str = ""
    heading_term_mode = False

    def flush_pending() -> None:
        nonlocal pending_term, pending_parts, pending_raw_parts, pending_links, pending_ref, heading_term_mode
        if pending_term and pending_parts:
            add_entry(
                pending_term,
                " ".join(pending_parts),
                pending_ref,
                md_links=list(pending_links),
                raw_def_override=" ".join(pending_raw_parts) if pending_raw_parts else None,
            )
        pending_term = None
        pending_parts = []
        pending_raw_parts = []
        pending_links = []
        pending_ref = ""
        heading_term_mode = False

    for line in section_lines:
        s = line.strip()
        if not s:
            continue

        # Indented sub-bullets OR direct sub-bullets under a ### Term heading
        is_indented = line.startswith(("  ", "\t"))
        if is_indented or (heading_term_mode and pending_term and (s.startswith("- ") or s.startswith("* "))):
            if pending_term:
                sm = sub_bullet_re.match(line)
                sub_raw = sm.group(1).strip() if sm else s
                pending_links.extend(md_link_re.findall(sub_raw))
                # Extract [Part X](...) or [Module X](...) links into pending_ref before stripping
                refs_found = re.findall(r"\[((?:Part|Module|Unit|Ch(?:apter)?)\s+\d+[^]]*)\]\([^)]+\)", sub_raw, re.I)
                if refs_found and not pending_ref:
                    pending_ref = ", ".join(dict.fromkeys(refs_found))
                sub_clean = strip_md_inline(sub_raw)
                # Skip pronunciation lines in Evolutionary Biology glossary
                if re.match(r"^Pronunciation:\s*", sub_clean, re.I):
                    continue
                m_mod = re.match(r"^(?:Module|Unit|Part|Chapter):\s*(.+)$", sub_clean, re.I)
                if m_mod:
                    if not pending_ref:
                        pending_ref = m_mod.group(1).strip()
                    continue
                sub_clean = re.sub(r"^(?:Definition|Plain-English Definition|Meaning):\s*", "", sub_clean, flags=re.I)
                sub_clean = re.sub(r"\s*\((?:Part\s+\d+[^)]*)\)\.?\s*$", ".", sub_clean).strip()
                if sub_clean:
                    pending_parts.append(sub_clean)
                sub_raw_clean = re.sub(
                    r"^(?:\*\*)?(?:Definition|Plain-English Definition|Meaning)(?:\*\*)?:\s*(?:\*\*)?\s*",
                    "",
                    sub_raw,
                    flags=re.I,
                )
                sub_raw_clean = re.sub(
                    r"\s*\(\s*\[?(?:Part\s+\d+(?:[^()]|\([^()]*\))*)\)\.?\s*$",
                    ".",
                    sub_raw_clean,
                ).strip()
                if sub_raw_clean:
                    pending_raw_parts.append(sub_raw_clean)
            continue

        if s.startswith("#"):
            flush_pending()
            hm_any = re.match(r"^(#{2,3})\s+(.+?)\s*$", s)
            if hm_any:
                lvl_h = len(hm_any.group(1))
                htxt_any = clean_term_display(hm_any.group(2))
                is_letter_hdr = bool(re.match(r"^(?:[A-Z0-9](?:\s*[–-]\s*[A-Z0-9])?)$", htxt_any))
                is_mod_hdr = bool(re.match(r"^Module\s+\d+.*$", htxt_any, re.I))
                hdr_links = md_link_re.findall(hm_any.group(2))
                if is_letter_hdr:
                    current_section_links = []
                    current_section_ref = ""
                elif is_mod_hdr or lvl_h == 2 or hdr_links:
                    current_section_links = hdr_links
                    current_section_ref = htxt_any if is_mod_hdr else ""
            hm3 = re.match(r"^###\s+(.+?)\s*$", s)
            if hm3:
                htxt3 = clean_term_display(hm3.group(1))
                is_letter_or_module = bool(
                    re.match(r"^(?:[A-Z0-9](?:\s*[–-]\s*[A-Z0-9])?|Module\s+\d+.*)$", htxt3, re.I)
                )
                if htxt3 and not is_letter_or_module:
                    pending_term = hm3.group(1).strip()
                    pending_parts = []
                    pending_raw_parts = []
                    pending_links = []
                    pending_ref = ""
                    heading_term_mode = True
            continue

        # Format 1 & 2: Top-level bullet or numbered "**Term** ..."
        bm = bullet_re.match(s)
        if bm:
            flush_pending()
            raw_term = bm.group(1)
            rest = bm.group(2).strip()
            if raw_term.endswith((":", "—", "–")):
                raw_term = raw_term[:-1]
            if rest:
                add_entry(raw_term, rest)
            else:
                pending_term = raw_term
                pending_parts = []
                pending_raw_parts = []
                pending_links = []
                pending_ref = ""
                heading_term_mode = False
            continue

        # Format 3: Pipe table row "| **Term** | ... | Definition | ... |"
        if s.startswith("|") and "**" in s:
            flush_pending()
            cells = [c.strip() for c in s.strip("|").split("|")]
            if len(cells) > def_col:
                c0 = cells[0]
                c0_low = c0.lower()
                if c0_low.startswith(("term", "concept", "symbol", "**term")) or set(c0) <= set("-: "):
                    continue
                m_t = re.match(r"^\*\*(.+?)\*\*(.*)$", c0)
                if m_t:
                    raw_t = m_t.group(1) + (" " + m_t.group(2).strip() if m_t.group(2).strip() else "")
                    # For Ecology 4-col tables, col 0 has "(M1)", col 3 has hook; pick trailing ref cleanly
                    ref = ""
                    if def_col == 1 and len(cells) >= 3:
                        ref = strip_md_inline(cells[2])
                    elif def_col >= 2:
                        ref_m = re.search(r"\(([A-Z]\d+(?:,\s*[A-Z]?\d+)*)\)$", raw_t)
                        if ref_m:
                            ref = ref_m.group(1)
                    row_links: list[str] = []
                    for ci, cell in enumerate(cells):
                        if ci != def_col:
                            row_links.extend(md_link_re.findall(cell))
                    col_ref = strip_md_inline(cells[3]) if len(cells) >= 4 else ""
                    add_entry(raw_t, cells[def_col], ref, md_links=row_links, col_ref=col_ref)

    flush_pending()
    return entries


# ---------------------------------------------------------------------------
# Flashcard Builder (Unified Glossary + Quizzes)
# ---------------------------------------------------------------------------

def build_flashcards(
    unified_glossary: list[dict[str, Any]],
    courses: list[dict[str, Any]],
    course_meta_map: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    cards: list[dict[str, Any]] = []
    cid = 1

    # 1. Glossary cards (every unified concept -> 1 crisp active-recall card)
    for item in unified_glossary:
        if len(item["entries"]) == 1:
            e = item["entries"][0]
            back = e["definition"]
        else:
            parts = [f"[{e['courseTitle']}] {e['definition']}" for e in item["entries"][:3]]
            back = "\n\n".join(parts)
        cards.append({
            "id": f"gl-{item['id']}",
            "kind": "glossary",
            "front": item["term"],
            "back": back,
            "pillar": item["pillars"][0],
            "courses": item["courses"],
            "isBridge": item["isBridge"],
            "hint": "Cross-domain bridge concept" if item["isBridge"] else item["entries"][0]["courseTitle"],
        })
        cid += 1

    # 2. Neuroscience quizzes.json
    neuro_meta = course_meta_map.get("neuroscience")
    neuro_quiz_path = (
        REPO_ROOT / neuro_meta["contentDir"] / neuro_meta["quizFile"]
        if neuro_meta and neuro_meta.get("quizFile")
        else None
    )
    if neuro_quiz_path and neuro_quiz_path.exists():
        nq = json.loads(neuro_quiz_path.read_text(encoding="utf-8"))
        for fc in nq.get("flashcards", []):
            front = fc.get("front") or fc.get("question") or ""
            back = fc.get("back") or fc.get("answer") or ""
            if front and back:
                cards.append({
                    "id": f"nq-fc-{cid}",
                    "kind": "quiz",
                    "front": front.strip(),
                    "back": back.strip(),
                    "pillar": neuro_meta["pillar"],
                    "courses": ["neuroscience"],
                    "isBridge": False,
                    "hint": "Neuroscience Concept Card",
                })
                cid += 1
        for ch in nq.get("chapters", []):
            for q in ch.get("questions", []):
                qtext = q.get("question", "").strip()
                opts = q.get("options", [])
                ans_idx = q.get("answerIndex")
                if ans_idx is None:
                    ans_idx = q.get("correctIndex")
                exp = q.get("explanation", "").strip()
                if qtext and opts and isinstance(ans_idx, int) and 0 <= ans_idx < len(opts):
                    back = f"Answer: {opts[ans_idx]}" + (f"\n\n{exp}" if exp else "")
                    cards.append({
                        "id": f"nq-q-{cid}",
                        "kind": "quiz",
                        "front": qtext,
                        "back": back,
                        "pillar": neuro_meta["pillar"],
                        "courses": ["neuroscience"],
                        "isBridge": False,
                        "hint": f"Neuroscience Part {ch.get('part', '')}",
                    })
                    cid += 1

    # 3. Extract <details><summary>...</summary> Challenge Q&A from challenge/quiz files
    qa_sources = [
        ("game-theory", "09-math-toolkit-glossary-and-challenges.md", r"^###\s+Challenge\s+\d+.*$"),
        ("systems-dynamics", "12-master-cheat-sheet-and-quiz.md", r"^\*\*Question\s+\d+.*$"),
        ("institutional-history", "08_master_glossary_timeline_and_quizzes.md", r"^\*\*Question\s+\d+.*$"),
    ]
    for slug, rel_file, q_pat in qa_sources:
        cmeta = course_meta_map[slug]
        fpath = REPO_ROOT / cmeta["contentDir"] / rel_file
        if not fpath.exists():
            continue
        txt = fpath.read_text(encoding="utf-8")
        # Pair each <details> with the preceding prompt up to the nearest Question/Challenge heading
        for dm in re.finditer(r"<details>\s*<summary>[^<]*</summary>([\s\S]*?)</details>", txt, re.I):
            before = txt[: dm.start()]
            q_matches = list(re.finditer(q_pat, before, re.M))
            if not q_matches:
                continue
            q_start = q_matches[-1].start()
            prompt_raw = before[q_start:].strip()
            if len(prompt_raw) > 850:
                prompt_raw = prompt_raw[:850] + "..."
            ans_raw = dm.group(1).strip()
            if len(ans_raw) > 850:
                ans_raw = ans_raw[:850] + "..."
            front = strip_md_inline(prompt_raw)
            back = strip_md_inline(ans_raw)
            if front and back:
                cards.append({
                    "id": f"qa-{slug}-{cid}",
                    "kind": "quiz",
                    "front": front,
                    "back": back,
                    "pillar": cmeta["pillar"],
                    "courses": [slug],
                    "isBridge": False,
                    "hint": f"{cmeta['shortTitle']} Mastery Challenge",
                })
                cid += 1

    return cards


# ---------------------------------------------------------------------------
# Cross-Domain Bridge Scoring & Graph Construction
# ---------------------------------------------------------------------------

def score_bridges_for_text(text_low: str, bridges: list[dict[str, Any]]) -> list[tuple[str, str, int]]:
    hits = []
    for br in bridges:
        score = 0
        for kw in br["keywords"]:
            cnt = text_low.count(kw.lower())
            if cnt > 0:
                score += min(cnt, 4) + 1  # reward distinct keyword breadth
        if score >= 3:
            hits.append((br["id"], br["title"], score))
    hits.sort(key=lambda x: -x[2])
    return hits


def attach_cross_links(
    all_chapters: list[dict[str, Any]],
    bridges: list[dict[str, Any]],
    course_meta_map: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    # Pre-compute bridge scores for every chapter
    ch_bridges: dict[tuple[str, str], list[tuple[str, str, int]]] = {}
    bridge_course_best: dict[tuple[str, str], tuple[int, dict[str, Any]]] = {}

    for ch in all_chapters:
        key = (ch["courseSlug"], ch["slug"])
        text_low = (ch["title"] + " " + " ".join(ch["headingTexts"]) + " " + ch["_plainText"][:8000]).lower()
        scores = score_bridges_for_text(text_low, bridges)
        ch_bridges[key] = scores
        for bid, _btitle, sc in scores:
            bc_key = (bid, ch["courseSlug"])
            if bc_key not in bridge_course_best or sc > bridge_course_best[bc_key][0]:
                bridge_course_best[bc_key] = (sc, ch)

    # For each chapter, link top 4 chapters from OTHER courses sharing strongest bridge
    for ch in all_chapters:
        key = (ch["courseSlug"], ch["slug"])
        my_scores = ch_bridges[key]
        candidates: list[tuple[int, str, dict[str, Any]]] = []
        seen_courses = {ch["courseSlug"]}
        for bid, btitle, my_sc in my_scores:
            br_obj = next((b for b in bridges if b["id"] == bid), None)
            if not br_obj:
                continue
            for other_slug in br_obj["courses"]:
                if other_slug in seen_courses:
                    continue
                best = bridge_course_best.get((bid, other_slug))
                if not best:
                    continue
                other_sc, other_ch = best
                candidates.append((my_sc + other_sc, f"Bridge: {btitle}", other_ch))
                seen_courses.add(other_slug)
        candidates.sort(key=lambda x: -x[0])
        ch["relatedChapters"] = [
            {
                "courseSlug": item[2]["courseSlug"],
                "courseTitle": course_meta_map[item[2]["courseSlug"]]["shortTitle"],
                "pillar": item[2]["pillar"],
                "chapterSlug": item[2]["slug"],
                "title": item[2]["title"],
                "reason": item[1],
            }
            for item in candidates[:4]
        ]

    # Build graph payload
    graph_bridges = []
    for br in bridges:
        linked_nodes = []
        for cslug in br["courses"]:
            best = bridge_course_best.get((br["id"], cslug))
            rep_ch = best[1] if best else None
            linked_nodes.append({
                "courseSlug": cslug,
                "chapterSlug": rep_ch["slug"] if rep_ch else "",
                "chapterTitle": rep_ch["title"] if rep_ch else "",
            })
        graph_bridges.append({
            "id": br["id"],
            "title": br["title"],
            "summary": br["summary"],
            "courses": br["courses"],
            "links": linked_nodes,
        })
    return {"bridges": graph_bridges}


# ---------------------------------------------------------------------------
# INDEX.md & README.md Generators
# ---------------------------------------------------------------------------

def write_docs(
    manifest: dict[str, Any],
    course_meta_map: dict[str, dict[str, Any]],
    course_chapters_map: dict[str, list[dict[str, Any]]],
    stats: dict[str, Any],
) -> None:
    lines = [
        "# Ryan's Knowledge Repository — Master Index",
        "",
        f"> **Total Scope:** {stats['pillars']} Pillars · {stats['courses']} Courses · {stats['chapters']} Chapters · ~{stats['words']:,} Words · {stats['glossaryTerms']} Glossary Terms · {stats['flashcards']} Flashcards · 13 Interactive Labs",
        "",
        "Browse in the unified offline Web Portal by opening [`index.html`](./index.html), or jump directly into any raw Markdown chapter or interactive lab below.",
        "",
    ]

    for pillar in manifest["pillars"]:
        lines.append(f"## {pillar['title']}")
        lines.append("")
        lines.append(pillar["description"])
        lines.append("")
        for cslug in pillar["courses"]:
            c = course_meta_map[cslug]
            chs = course_chapters_map[cslug]
            words = sum(x["wordCount"] for x in chs)
            lines.append(f"### {c['title']} ({len(chs)} chapters · ~{words:,} words)")
            lines.append("")
            lines.append(f"- **Interactive Lab:** [{c['labTitle']}](./{c['labDir']}/index.html)")
            lines.append(f"- **Tagline:** {c['tagline']}")
            lines.append("")
            for idx, ch in enumerate(chs, 1):
                rel = f"./{c['contentDir']}/{ch['relPath']}"
                lines.append(f"  {idx}. [{ch['title']}]({rel}) *(~{ch['readMinutes']} min)*")
            lines.append("")

    (REPO_ROOT / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")

    pillar_lines = []
    for p in manifest["pillars"]:
        cnames = ", ".join(course_meta_map[cs]["shortTitle"] for cs in p["courses"] if cs in course_meta_map)
        pillar_lines.append(f"- **{p['title']}:** {cnames}")
    pillars_md = "\n".join(pillar_lines)

    readme = f"""# {manifest['site']['title']}

{manifest['site']['subtitle']}

## Quick Start (100% Offline, Zero Server)

1. Double-click **[`index.html`](./index.html)** in your file explorer to open the unified web portal directly in any modern browser (`file://` works out of the box with zero internet or server required).
2. Or serve locally / deploy statically to GitHub Pages, Vercel, Cloudflare Pages, or Netlify — the exact same files work everywhere.
3. For raw Markdown browsing in VS Code, Obsidian, or GitHub, start at **[`INDEX.md`](./INDEX.md)** or explore `content/`.

## Repository Structure

```text
ryan-knowledge-repository/
├── index.html          # Unified offline-first web portal + PWA shell
├── INDEX.md            # Auto-generated Markdown catalog of all {stats['chapters']} chapters & {stats['labs']} labs
├── courses.json        # Declarative manifest (pillars, courses, learning paths, concept bridges)
├── build.py            # Reproducible stdlib-only Python generator
├── content/            # Organized {stats['pillars']}-pillar Markdown library ({stats['chapters']} chapters, ~{stats['words']:,} words)
├── labs/               # Offline-bundled copies of all {stats['labs']} interactive HTML labs + embed-bridge.js
├── site/               # SPA assets, sync, local KaTeX + Mermaid v10 vendor libs, compiled JS bundles
└── tests/              # Automated build, link, math, glossary, privacy, and offline checks
```

## The {stats['pillars']} Pillars

{pillars_md}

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
"""
    (REPO_ROOT / "README.md").write_text(readme, encoding="utf-8")


# ---------------------------------------------------------------------------
# Mobile Export Pipeline: F12 TTS Normalizer (LaTeX / Markdown -> Spoken Prose)
# ---------------------------------------------------------------------------

TTS_CODE_LANG_NAMES: dict[str, str] = {
    "python": "Python",
    "py": "Python",
    "bash": "Bash",
    "sh": "Shell",
    "shell": "Shell",
    "html": "HTML",
    "css": "CSS",
    "js": "JavaScript",
    "javascript": "JavaScript",
    "ts": "TypeScript",
    "typescript": "TypeScript",
    "json": "JSON",
    "yaml": "YAML",
    "yml": "YAML",
    "sql": "SQL",
    "kotlin": "Kotlin",
    "kt": "Kotlin",
    "java": "Java",
    "c": "C",
    "cpp": "C plus plus",
    "c++": "C plus plus",
    "rust": "Rust",
    "go": "Go",
}

TTS_OPERATORNAME_MAP: dict[str, str] = {
    "Var": "variance",
    "Cov": "covariance",
    "SD": "standard deviation",
    "SE": "standard error",
    "lcm": "l c m",
    "do": "do",
    "curl": "curl",
    "div": "divergence",
    "Res": "residue",
}

TTS_MATHBB_MAP: dict[str, str] = {
    "R": "the real numbers",
    "N": "the natural numbers",
    "Z": "the integers",
    "Q": "the rational numbers",
    "C": "the complex numbers",
    "E": "expected value",
    "P": "probability",
    "F": "field F",
}

LATEX_SYMBOLS: dict[str, str] = {
    # Greek letters (lowercase + uppercase)
    r"\alpha": "alpha",
    r"\beta": "beta",
    r"\gamma": "gamma",
    r"\delta": "delta",
    r"\epsilon": "epsilon",
    r"\varepsilon": "epsilon",
    r"\zeta": "zeta",
    r"\eta": "eta",
    r"\theta": "theta",
    r"\vartheta": "theta",
    r"\iota": "iota",
    r"\kappa": "kappa",
    r"\lambda": "lambda",
    r"\mu": "mu",
    r"\nu": "nu",
    r"\xi": "xi",
    r"\pi": "pi",
    r"\rho": "rho",
    r"\varrho": "rho",
    r"\sigma": "sigma",
    r"\tau": "tau",
    r"\upsilon": "upsilon",
    r"\phi": "phi",
    r"\varphi": "phi",
    r"\chi": "chi",
    r"\psi": "psi",
    r"\omega": "omega",
    r"\Gamma": "gamma",
    r"\Delta": "delta",
    r"\Theta": "theta",
    r"\Lambda": "lambda",
    r"\Xi": "xi",
    r"\Pi": "pi",
    r"\Sigma": "sigma",
    r"\Upsilon": "upsilon",
    r"\Phi": "phi",
    r"\Psi": "psi",
    r"\Omega": "omega",
    # Arrows & logic
    r"\Longleftrightarrow": "if and only if",
    r"\longleftrightarrow": "if and only if",
    r"\rightleftharpoons": "in equilibrium with",
    r"\Longrightarrow": "implies",
    r"\longrightarrow": "to",
    r"\longleftarrow": "from",
    r"\Leftrightarrow": "if and only if",
    r"\leftrightarrow": "if and only if",
    r"\Rightarrow": "implies",
    r"\rightarrow": "to",
    r"\leftarrow": "from",
    r"\implies": "implies",
    r"\iff": "if and only if",
    r"\mapsto": "maps to",
    r"\uparrow": "up",
    r"\downarrow": "down",
    r"\forall": "for all",
    r"\exists": "there exists",
    r"\neg": "not",
    r"\land": "and",
    r"\lor": "or",
    r"\not": "not",
    r"\vdash": "proves",
    r"\to": "to",
    # Relations & sets
    r"\trianglerighteq": "is a normal subgroup containing",
    r"\trianglelefteq": "is a normal subgroup of",
    r"\subseteq": "is a subset of",
    r"\supseteq": "is a superset of",
    r"\setminus": "minus",
    r"\emptyset": "empty set",
    r"\parallel": "is parallel to",
    r"\approx": "approximately",
    r"\propto": "is proportional to",
    r"\succeq": "is at least as preferred as",
    r"\subset": "is a proper subset of",
    r"\supset": "is a proper superset of",
    r"\gtrsim": "is greater than or approximately equal to",
    r"\equiv": "is congruent to",
    r"\notin": "is not in",
    r"\simeq": "is isomorphic to",
    r"\cong": "is congruent to",
    r"\perp": "is perpendicular to",
    r"\succ": "is preferred to",
    r"\nmid": "does not divide",
    r"\neq": "not equal to",
    r"\leq": "less than or equal to",
    r"\geq": "greater than or equal to",
    r"\mid": "given",
    r"\cap": "intersection",
    r"\cup": "union",
    r"\sim": "distributed as",
    r"\ne": "not equal to",
    r"\le": "less than or equal to",
    r"\ge": "greater than or equal to",
    r"\in": "in",
    r"\ll": "much less than",
    r"\gg": "much greater than",
    # Calculus, algebra & named functions
    r"\partial": "partial",
    r"\bigcap": "intersection",
    r"\bigcup": "union",
    r"\arctan": "arc tangent",
    r"\arcsin": "arc sine",
    r"\arccos": "arc cosine",
    r"\iiint": "triple integral",
    r"\infty": "infinity",
    r"\nabla": "del",
    r"\iint": "double integral",
    r"\oint": "closed integral",
    r"\tanh": "hyperbolic tangent",
    r"\prod": "product",
    r"\bmod": "mod",
    r"\sin": "sine",
    r"\cos": "cosine",
    r"\tan": "tangent",
    r"\sec": "secant",
    r"\log": "log",
    r"\sum": "sum",
    r"\int": "integral",
    r"\lim": "limit",
    r"\det": "determinant",
    r"\max": "max",
    r"\min": "min",
    r"\gcd": "g c d",
    r"\dim": "dimension",
    r"\deg": "degree",
    r"\sup": "supremum",
    r"\inf": "infimum",
    r"\ker": "kernel",
    r"\exp": "exp",
    r"\arg": "arg",
    r"\ln": "natural log",
    # Binary operators & special symbols
    r"\checkmark": "check",
    r"\backslash": "backslash",
    r"\triangle": "triangle",
    r"\otimes": "tensor product",
    r"\bullet": "bullet",
    r"\dagger": "dagger",
    r"\square": "box",
    r"\times": "times",
    r"\cdots": "dot dot dot",
    r"\ldots": "dot dot dot",
    r"\ddots": "diagonal dots",
    r"\oplus": "x o r",
    r"\angle": "angle",
    r"\aleph": "aleph",
    r"\prime": "prime",
    r"\cdot": "times",
    r"\circ": "composed with",
    r"\dots": "dot dot dot",
    r"\hbar": "h bar",
    r"\odot": "solar",
    r"\star": "star",
    r"\div": "divided by",
    r"\ell": "l",
    r"\top": "transpose",
    r"\bot": "bottom",
    r"\pm": "plus or minus",
    # Delimiters (fallback when unpaired)
    r"\ulcorner": "corner",
    r"\urcorner": "",
    r"\langle": "angle",
    r"\rangle": "",
    r"\lfloor": "floor",
    r"\rfloor": "",
    r"\lceil": "ceiling",
    r"\rceil": "",
    r"\lVert": "norm",
    r"\rVert": "",
    r"\Vert": "norm",
    r"\vert": "bar",
}

LATEX_SYM_RE = re.compile(
    r"(?:" + "|".join(re.escape(k) for k in sorted(LATEX_SYMBOLS, key=len, reverse=True)) + r")(?![a-zA-Z])"
)

LATEX_SIZING_RE = re.compile(
    r"\\(?:displaystyle|textstyle|scriptstyle|scriptscriptstyle|"
    r"left\.?|right\.?|biggl|biggr|Bigl|Bigr|bigl|bigr|Bigg|bigg|Big|big)(?![a-zA-Z])"
)

TTS_EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]")


_LATEX_BRACE_TOK_RE = re.compile(r"\\.|[{}]", re.S)


def _read_latex_arg(s: str, pos: int) -> tuple[str, int]:
    n = len(s)
    while pos < n and s[pos] in " \t":
        pos += 1
    if pos >= n:
        return "", pos
    if s[pos] == "{":
        if s.find("}", pos + 1) == -1:
            return s[pos + 1 : n], n
        depth = 1
        for m in _LATEX_BRACE_TOK_RE.finditer(s, pos + 1):
            tok = m.group(0)
            if tok == "{":
                depth += 1
            elif tok == "}":
                depth -= 1
                if depth == 0:
                    return s[pos + 1 : m.start()], m.end()
        return s[pos + 1 : n], n
    if s[pos] == "\\":
        m = re.match(r"\\(?:[a-zA-Z]+|.)", s[pos:])
        if m:
            return m.group(0), pos + m.end()
    return s[pos], pos + 1


def _find_cmd(s: str, cmd: str, start: int = 0) -> int:
    clen = len(cmd)
    pos = start
    while True:
        idx = s.find(cmd, pos)
        if idx == -1:
            return -1
        after = idx + clen
        if after >= len(s) or not s[after].isalpha():
            return idx
        pos = after


def _replace_macro_1(s: str, cmd: str, fn: Callable[[str, str], str]) -> str:
    out: list[str] = []
    pos = 0
    clen = len(cmd)
    while True:
        idx = _find_cmd(s, cmd, pos)
        if idx == -1:
            out.append(s[pos:])
            break
        out.append(s[pos:idx])
        arg, end = _read_latex_arg(s, idx + clen)
        next_ch = s[end] if end < len(s) else ""
        repl = fn(arg, next_ch)
        if next_ch in "^_":
            repl = repl.rstrip(" ")
        out.append(repl)
        pos = end
    return "".join(out)


def _replace_macro_2(s: str, cmd: str, fn: Callable[[str, str, str], str]) -> str:
    out: list[str] = []
    pos = 0
    clen = len(cmd)
    while True:
        idx = _find_cmd(s, cmd, pos)
        if idx == -1:
            out.append(s[pos:])
            break
        out.append(s[pos:idx])
        a1, p1 = _read_latex_arg(s, idx + clen)
        a2, p2 = _read_latex_arg(s, p1)
        next_ch = s[p2] if p2 < len(s) else ""
        repl = fn(a1, a2, next_ch)
        if next_ch in "^_":
            repl = repl.rstrip(" ")
        out.append(repl)
        pos = p2
    return "".join(out)


def _expand_latex_envs(s: str) -> str:
    env_re = re.compile(r"\\begin\{([a-zA-Z*]+)\}((?:(?!\\begin\{).)*?)\\end\{\1\}", re.S)

    def repl_env(m: re.Match[str]) -> str:
        env = m.group(1).lower()
        body = m.group(2).strip()
        if env == "array":
            body = re.sub(r"^\s*\{[^}]*\}", "", body, count=1).strip()
        raw_rows = re.split(r"\\\\(?:\[[^\]]*\])?", body)
        rows = [r.strip() for r in raw_rows if r.strip()]
        if env == "cases":
            parts = [re.sub(r"\s*&\s*", " ", r).strip() for r in rows]
            return " piecewise: " + "; ".join(parts) + " "
        if env in ("bmatrix", "pmatrix", "matrix", "vmatrix", "smallmatrix", "array"):
            if any("&" in r for r in rows):
                row_strs = [
                    ", ".join(cell for cell in (c.strip() for c in r.split("&")) if cell)
                    for r in rows
                ]
                row_strs = [rs for rs in row_strs if rs]
                return " matrix " + "; ".join(row_strs) + " "
            return " vector " + ", ".join(rows) + " "
        parts = [re.sub(r"\s*&\s*", " ", r).strip() for r in rows]
        return " " + "; ".join(parts) + " "

    for _ in range(16):
        ns = env_re.sub(repl_env, s)
        if ns == s:
            break
        s = ns
    return s


def _replace_sqrt(s: str) -> str:
    out: list[str] = []
    pos = 0
    cmd = r"\sqrt"
    while True:
        idx = _find_cmd(s, cmd, pos)
        if idx == -1:
            out.append(s[pos:])
            break
        out.append(s[pos:idx])
        p = idx + len(cmd)
        while p < len(s) and s[p] in " \t":
            p += 1
        root_idx = ""
        if p < len(s) and s[p] == "[":
            close_b = s.find("]", p + 1)
            if close_b != -1:
                root_idx = s[p + 1 : close_b].strip()
                p = close_b + 1
        rad, end = _read_latex_arg(s, p)
        if root_idx == "3":
            repl = f" cube root of {rad} "
        elif root_idx and root_idx != "2":
            repl = f" {root_idx}th root of {rad} "
        else:
            repl = f" square root of {rad} "
        if end < len(s) and s[end] in "^_":
            repl = repl.rstrip(" ")
        out.append(repl)
        pos = end
    return "".join(out)


def _replace_underbrace_like(s: str, cmd: str, bound_char: str) -> str:
    out: list[str] = []
    pos = 0
    while True:
        idx = _find_cmd(s, cmd, pos)
        if idx == -1:
            out.append(s[pos:])
            break
        out.append(s[pos:idx])
        base, p = _read_latex_arg(s, idx + len(cmd))
        q = p
        while q < len(s) and s[q] in " \t":
            q += 1
        if q < len(s) and s[q] == bound_char:
            lbl, end = _read_latex_arg(s, q + 1)
            out.append(f" {base} ({lbl}) ")
            pos = end
        else:
            out.append(f" {base} ")
            pos = p
    return "".join(out)


def _replace_operatorname(s: str) -> str:
    out: list[str] = []
    pos = 0
    cmd = r"\operatorname"
    while True:
        idx = _find_cmd(s, cmd, pos)
        if idx == -1:
            out.append(s[pos:])
            break
        out.append(s[pos:idx])
        p = idx + len(cmd)
        if p < len(s) and s[p] == "*":
            p += 1
        arg, end = _read_latex_arg(s, p)
        spoken = TTS_OPERATORNAME_MAP.get(arg.strip(), arg.strip())
        spoken = re.sub(r"(?<=[A-Za-z])-(?=[A-Za-z])", "\x03", spoken)
        repl = f" {spoken} "
        if end < len(s) and s[end] in "^_":
            repl = repl.rstrip(" ")
        out.append(repl)
        pos = end
    return "".join(out)


def _replace_big_op_bounds(s: str) -> str:
    ops = [
        (r"\lim", "limit"),
        (r"\sum", "sum"),
        (r"\prod", "product"),
        (r"\iiint", "triple integral"),
        (r"\iint", "double integral"),
        (r"\oint", "closed integral"),
        (r"\int", "integral"),
    ]
    for cmd, spoken_op in ops:
        out: list[str] = []
        pos = 0
        while True:
            idx = _find_cmd(s, cmd, pos)
            if idx == -1:
                out.append(s[pos:])
                break
            p = idx + len(cmd)
            while p < len(s) and s[p] in " \t":
                p += 1
            if p >= len(s) or s[p] not in "_^":
                out.append(s[pos:p])
                pos = p
                continue
            out.append(s[pos:idx])
            lower: str | None = None
            upper: str | None = None
            for _ in range(2):
                while p < len(s) and s[p] in " \t":
                    p += 1
                if p < len(s) and s[p] == "_" and lower is None:
                    lower, p = _read_latex_arg(s, p + 1)
                elif p < len(s) and s[p] == "^" and upper is None:
                    upper, p = _read_latex_arg(s, p + 1)
                else:
                    break
            if cmd == r"\lim" and lower is not None:
                low_sp = re.sub(r"\\(?:rightarrow|longrightarrow|to)(?![a-zA-Z])", " approaches ", lower)
                out.append(f" limit as {low_sp} ")
            elif lower is not None and upper is not None:
                out.append(f" {spoken_op} from {lower} to {upper} ")
            elif lower is not None:
                out.append(f" {spoken_op} over {lower} ")
            elif upper is not None:
                out.append(f" {spoken_op} to {upper} ")
            else:
                out.append(f" {spoken_op} ")
            pos = p
        s = "".join(out)
    return s


def _replace_log_base(s: str) -> str:
    out: list[str] = []
    pos = 0
    cmd = r"\log"
    while True:
        idx = _find_cmd(s, cmd, pos)
        if idx == -1:
            out.append(s[pos:])
            break
        p = idx + len(cmd)
        if p < len(s) and s[p] == "_":
            out.append(s[pos:idx])
            base, end = _read_latex_arg(s, p + 1)
            out.append(f" log base {base.strip()} ")
            pos = end
        else:
            out.append(s[pos:p])
            pos = p
    return "".join(out)


def _replace_scripts(s: str) -> str:
    for _ in range(16):
        changed = False
        out: list[str] = []
        i = 0
        n = len(s)
        while i < n:
            ch = s[i]
            if ch == "\\" and i + 1 < n:
                out.append(s[i : i + 2])
                i += 2
                continue
            if ch == "^" and i + 1 < n:
                arg, end = _read_latex_arg(s, i + 1)
                a = arg.strip()
                if a == "2":
                    repl = " squared "
                elif a == "3":
                    repl = " cubed "
                elif a == "-1":
                    repl = " inverse "
                elif a in ("T", r"\top"):
                    repl = " transpose "
                elif a == "*":
                    repl = " star "
                elif a == r"\dagger":
                    repl = " dagger "
                elif a in (r"\prime", "'"):
                    repl = " prime "
                elif a == "+":
                    repl = " plus "
                elif a == "-":
                    repl = " minus "
                elif a in ("2+", "3+", "2-", "3-"):
                    repl = f" {a[0]} {'plus' if a[1] == '+' else 'minus'} "
                elif a:
                    repl = f" to the power of {a} "
                else:
                    repl = " "
                if end < n and s[end] in "^_":
                    repl = repl.rstrip(" ")
                out.append(repl)
                i = end
                changed = True
                continue
            if ch == "_" and i + 1 < n:
                arg, end = _read_latex_arg(s, i + 1)
                a = arg.strip()
                if a in (r"\min", "min"):
                    repl = " min "
                elif a in (r"\max", "max"):
                    repl = " max "
                elif a == r"\odot":
                    repl = " solar "
                elif a:
                    repl = f" sub {a} "
                else:
                    repl = " "
                if end < n and s[end] in "^_":
                    repl = repl.rstrip(" ")
                out.append(repl)
                i = end
                changed = True
                continue
            out.append(ch)
            i += 1
        s = "".join(out)
        if not changed:
            break
    return s


_CTRL_CHARS_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
_NORM_TOK_RE = re.compile(r"\\(?:lVert|rVert|Vert)(?![a-zA-Z])|\\\|")


def _replace_paired_delims_linear(s: str, open_tok: str, close_tok: str, spoken_prefix: str) -> str:
    """Replace paired LaTeX delimiters (e.g. \\lfloor ... \\rfloor) in strict O(N) time."""
    if open_tok not in s or close_tok not in s:
        return s
    olen = len(open_tok)
    clen = len(close_tok)
    for _ in range(2):
        if open_tok not in s or close_tok not in s:
            break
        n = len(s)
        out: list[str] = []
        pos = 0
        close_pos = -1
        changed = False
        while pos < n:
            o = s.find(open_tok, pos)
            if o == -1:
                out.append(s[pos:])
                break
            if o + olen < n and s[o + olen].isalpha():
                out.append(s[pos : o + olen])
                pos = o + olen
                continue
            if close_pos < o + olen:
                search_c = o + olen
                close_pos = -1
                while search_c < n:
                    cand_c = s.find(close_tok, search_c)
                    if cand_c == -1:
                        break
                    if not (cand_c + clen < n and s[cand_c + clen].isalpha()):
                        close_pos = cand_c
                        break
                    search_c = cand_c + clen
            if close_pos == -1:
                out.append(s[pos:])
                break
            inner_o = s.find(open_tok, o + olen, close_pos)
            while inner_o != -1 and (inner_o + olen < n and s[inner_o + olen].isalpha()):
                inner_o = s.find(open_tok, inner_o + olen, close_pos)
            if inner_o != -1:
                out.append(s[pos:inner_o])
                pos = inner_o
                continue
            out.append(s[pos:o])
            inner = s[o + olen : close_pos].strip()
            out.append(f" {spoken_prefix} {inner} ")
            pos = close_pos + clen
            changed = True
        s = "".join(out)
        if not changed:
            break
    return s


def _replace_norm_delims_linear(s: str) -> str:
    """Replace paired LaTeX norm delimiters (\\lVert/\\Vert/\\| ... \\rVert/\\Vert/\\|) in strict O(N) time."""
    if r"\lVert" not in s and r"\Vert" not in s and r"\|" not in s:
        return s
    for _ in range(2):
        if r"\lVert" not in s and r"\Vert" not in s and r"\|" not in s:
            break
        n = len(s)
        out: list[str] = []
        pos = 0
        open_tok: tuple[int, int] | None = None
        changed = False
        for m in _NORM_TOK_RE.finditer(s):
            tok = m.group(0)
            st, en = m.start(), m.end()
            if open_tok is None:
                if tok != r"\rVert":
                    open_tok = (st, en)
            elif tok == r"\lVert":
                open_tok = (st, en)
            else:
                ost, oen = open_tok
                out.append(s[pos:ost])
                inner = s[oen:st].strip()
                if en < n and s[en] in "_^":
                    out.append(f" norm of {inner}")
                else:
                    out.append(f" norm of {inner} ")
                pos = en
                open_tok = None
                changed = True
        out.append(s[pos:])
        s = "".join(out)
        if not changed:
            break
    return s


def latex_to_speech(expr: str) -> str:
    """Convert a LaTeX math expression (without outer $ delimiters) into natural spoken prose."""
    s = _CTRL_CHARS_RE.sub("", expr).strip()
    if not s:
        return ""

    # 1. Expand environments (\begin{...}...\end{...})
    s = _expand_latex_envs(s)

    # 2. Multi-command idioms BEFORE spacing strip
    s = re.sub(r"\\perp(?:\\!|\\,|\\;|\s)*\\perp(?![a-zA-Z])", " is independent of ", s)
    s = re.sub(r"\\not\s*\\equiv(?![a-zA-Z])", " is not congruent to ", s)
    s = re.sub(r"\\not\s*\\in(?![a-zA-Z])", " is not in ", s)
    s = re.sub(r"\\not\s*=", " is not equal to ", s)
    s = re.sub(r"\\not\s*\\subset(?![a-zA-Z])", " is not a subset of ", s)

    # 3. Drop pure layout, phantom, sizing & spacing commands
    s = _replace_macro_1(s, r"\phantom", lambda _a, _n: "")
    s = LATEX_SIZING_RE.sub(" ", s)
    s = re.sub(r"\\(?:qquad|quad)(?![a-zA-Z])", " ", s)
    s = re.sub(r"\\[,;:! ]", " ", s)

    # 4. Iterative structural macro expansion (nested \frac, \sqrt, \text, accents, etc.)
    def _unwrap_text(a: str, _n: str) -> str:
        protected = a.replace("``", '"').replace("''", '"').replace("`", "")
        protected = re.sub(r"(?<=[A-Za-z])-(?=[A-Za-z])", "\x03", protected)
        return f" {protected} "

    def _unwrap_styled_math(a: str, _n: str) -> str:
        protected = re.sub(r"(?<=[A-Za-z])-(?=[A-Za-z]{2})", "\x03", a)
        return f" {protected} "

    def _repl_mathbb(a: str, nxt: str) -> str:
        key = a.strip()
        if key == "R" and nxt == "^":
            return " R"
        return f" {TTS_MATHBB_MAP.get(key, key)} "

    def _repl_mathcal(a: str, nxt: str) -> str:
        key = a.strip()
        if key == "N" and nxt == "(":
            return " normal distribution "
        if key == "O" and nxt == "(":
            return " O"
        return f" {key} "

    for _ in range(16):
        prev = s
        s = _replace_underbrace_like(s, r"\underbrace", "_")
        s = _replace_underbrace_like(s, r"\overbrace", "^")
        for fcmd in (r"\frac", r"\dfrac", r"\tfrac", r"\cfrac"):
            s = _replace_macro_2(s, fcmd, lambda a, b, _n: f" {a} over {b} ")
        s = _replace_macro_2(s, r"\binom", lambda a, b, _n: f" {a} choose {b} ")
        s = _replace_macro_2(
            s,
            r"\stackrel",
            lambda top, base, _n: " is it equal to " if top.strip() == "?" and base.strip() == "=" else f" {base} ",
        )
        s = _replace_macro_1(
            s,
            r"\xrightarrow",
            lambda lbl, _n: (
                " converges in distribution to "
                if lbl.strip() == "d"
                else (" converges in probability to " if lbl.strip() == "p" else f" goes via {lbl.strip()} to ")
            ),
        )
        s = _replace_sqrt(s)
        s = _replace_macro_1(s, r"\pmod", lambda n_arg, _n: f" mod {n_arg.strip()} ")
        s = _replace_operatorname(s)
        for tcmd in (r"\text", r"\textbf", r"\texttt"):
            s = _replace_macro_1(s, tcmd, _unwrap_text)
        for wcmd in (r"\mathrm", r"\mathbf", r"\boldsymbol"):
            s = _replace_macro_1(s, wcmd, _unwrap_styled_math)
        for wcmd in (r"\underline", r"\boxed"):
            s = _replace_macro_1(s, wcmd, lambda a, _n: f" {a} ")
        s = _replace_macro_1(s, r"\mathbb", _repl_mathbb)
        s = _replace_macro_1(s, r"\mathcal", _repl_mathcal)
        s = _replace_macro_1(
            s,
            r"\mathfrak",
            lambda a, _n: " cardinality of the continuum " if a.strip() == "c" else f" {a} ",
        )
        # Repeating decimal 0.\overline{3} before general \overline (strict O(N) via [^}{}]+)
        if r"\overline{" in s and "}" in s:
            s = re.sub(r"(\d+\.)\\overline\{([^}{}]+)\}", r"\1\2 repeating ", s)
        s = _replace_macro_1(s, r"\vec", lambda a, _n: f" vector {a.strip()} ")
        s = _replace_macro_1(s, r"\widehat", lambda a, _n: f" {a.strip()} hat ")
        s = _replace_macro_1(s, r"\hat", lambda a, _n: f" {a.strip()} hat ")
        s = _replace_macro_1(s, r"\overline", lambda a, _n: f" {a.strip()} bar ")
        s = _replace_macro_1(s, r"\bar", lambda a, _n: f" {a.strip()} bar ")
        s = _replace_macro_1(s, r"\widetilde", lambda a, _n: f" {a.strip()} tilde ")
        s = _replace_macro_1(s, r"\tilde", lambda a, _n: f" {a.strip()} tilde ")
        s = _replace_macro_1(s, r"\ddot", lambda a, _n: f" {a.strip()} double dot ")
        s = _replace_macro_1(s, r"\dot", lambda a, _n: f" {a.strip()} dot ")
        if s == prev:
            break

    # 5. Numbers, paired delimiters (strict O(N)), Dirac kets, Big-O, conditional prob, degrees, log base, big-op bounds
    s = re.sub(r"(\d)\{,\}(\d)", r"\1,\2", s)
    s = _replace_paired_delims_linear(s, r"\lfloor", r"\rfloor", "floor of")
    s = _replace_paired_delims_linear(s, r"\lceil", r"\rceil", "ceiling of")
    s = _replace_norm_delims_linear(s)
    if r"\rangle" in s:
        s = re.sub(r"(?:\||\\vert)\s*([^|\\<>]{1,25}?)\s*\\rangle", r" ket \1 ", s)
    if ")" in s:
        s = re.sub(r"(?<![A-Za-z])O\(((?:[^()]|\([^()]*\))+)\)", r" big O of \1 ", s)
        s = re.sub(r"\\Omega\(((?:[^()]|\([^()]*\))+)\)", r" big omega of \1 ", s)
        s = re.sub(r"\\Theta\(((?:[^()]|\([^()]*\))+)\)", r" big theta of \1 ", s)
        if r"\mid" in s:
            s = re.sub(
                r"([PHE])\(((?:[^()]|\([^()]*\))*?)\\mid\s*((?:[^()]|\([^()]*\))*?)\)",
                lambda m: f"{m.group(1)} of {m.group(2).strip()} given {m.group(3).strip()}",
                s,
            )
        if "do" in s:
            s = re.sub(r"\bdo\s*\(([^()]+)\)", r"do of \1", s)
    if "expected value" in s and "]" in s:
        s = re.sub(r"expected value\s*\[([^\[\]]+)\]", r"expected value of \1", s)
    s = re.sub(r"\^\s*\{\\circ\s*\\prime\}", " standard prime ", s)
    s = re.sub(r"\^\s*(?:\{\\circ\}|\\circ)\s*C\b", " degrees Celsius ", s)
    s = re.sub(r"\^\s*(?:\{\\circ\}|\\circ)\s*F\b", " degrees Fahrenheit ", s)
    s = re.sub(r"\^\s*(?:\{\\circ\}|\\circ)", " degrees ", s)
    s = _replace_log_base(s)
    s = _replace_big_op_bounds(s)

    # 6. Superscripts (^) and subscripts (_)
    s = _replace_scripts(s)

    # 7. Longest-first 193-command symbol table
    s = LATEX_SYM_RE.sub(lambda m: f" {LATEX_SYMBOLS[m.group(0)]} ", s)

    # 8. Math non-alpha escapes & safety fallback (zero raw LaTeX leaks guaranteed)
    s = s.replace(r"\%", " percent ")
    s = s.replace(r"\$", "$")
    s = s.replace(r"\|", " versus ")
    s = s.replace(r"\{", " ").replace(r"\}", " ")
    s = s.replace(r"\\", "; ")
    s = s.replace(r"\_", " ")
    s = s.replace(r"\&", " and ")
    s = s.replace(r"\#", "#")
    s = re.sub(r"\\([a-zA-Z]+)", r" \1 ", s)
    s = s.replace("\\", " ")

    # 9. Absolute value, factorial, function calls, comparisons & arithmetic
    s = re.sub(r"\|([^|\n]{1,40}?)\|", r" absolute value of \1 ", s)
    s = re.sub(r"([A-Za-z0-9\)])!", r"\1 factorial ", s)
    s = re.sub(r"(?<![A-Za-z])([Pfgh])\(([^()]{1,40})\)", r"\1 of \2", s)
    s = s.replace("<=", " less than or equal to ")
    s = s.replace(">=", " greater than or equal to ")
    s = s.replace("!=", " not equal to ")
    s = re.sub(
        r"(^|[=<>(\[,;:]|\bof\s+|\bsub\s+|\bpower\s+of\s+|\bfrom\s+|\bto\s+|\bequals\s+|\bplus\s+|\btimes\s+|\bover\s+)\s*-(?=\s*[A-Za-z0-9(])",
        r"\1 negative ",
        s,
    )
    s = s.replace("-", " minus ")
    s = s.replace("+", " plus ")
    s = s.replace("=", " equals ")
    s = s.replace("<", " less than ")
    s = s.replace(">", " greater than ")
    s = s.replace("\x03", "-")
    s = s.replace("`", "")
    s = s.replace("{", " ").replace("}", " ")
    s = re.sub(r"\(\s+", "(", s)
    s = re.sub(r"\s+\)", ")", s)
    s = re.sub(r"\s+([,.;:!?])", r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def _convert_inline_math_line_tts(line: str) -> str:
    res: list[str] = []
    i = 0
    n = len(line)
    while i < n:
        if line[i : i + 2] == "$$" and (i == 0 or line[i - 1] != "\\"):
            res.append("$$")
            i += 2
            continue
        if line[i] == "$" and (i == 0 or line[i - 1] != "\\"):
            j = i + 1
            matched = False
            while j < n:
                if line[j] == "$" and line[j - 1] != "\\":
                    inner = line[i + 1 : j]
                    next_ch = line[j + 1] if j + 1 < n else ""
                    if looks_like_inline_math(inner, next_ch):
                        res.append(latex_to_speech(inner))
                        i = j + 1
                        matched = True
                        break
                    else:
                        break
                j += 1
            if not matched:
                res.append(line[i])
                i += 1
        else:
            res.append(line[i])
            i += 1
    return "".join(res)


KNOWN_HTML_TAG_NAMES: frozenset[str] = frozenset({
    "a", "abbr", "article", "aside", "b", "blockquote", "br", "caption", "cite",
    "code", "col", "colgroup", "dd", "del", "details", "dfn", "div", "dl", "dt",
    "em", "figcaption", "figure", "footer", "h1", "h2", "h3", "h4", "h5", "h6",
    "header", "hr", "i", "img", "ins", "kbd", "li", "main", "mark", "nav", "ol",
    "p", "pre", "q", "rp", "rt", "ruby", "s", "samp", "section", "small", "span",
    "strong", "sub", "summary", "sup", "table", "tbody", "td", "tfoot", "th",
    "thead", "time", "tr", "u", "ul", "var", "wbr",
})

_HTML_ATTRS_RE = re.compile(
    r'^(?:\s+(?:[a-zA-Z_:][a-zA-Z0-9_.:-]*\s*=\s*(?:"[^"]*"|\'[^\']*\'|[^\s"\'=<>`]+)|'
    r'open|disabled|checked|selected|readonly|hidden|controls))*\s*/?$',
    re.I,
)
_FENCE_OPEN_SCAN_RE = re.compile(r"^([ \t]*(?:>[ \t]*)*)(`{3,}|~{3,})([^\n]*)$")
_BQ_PREFIX_SCAN_RE = re.compile(r"^[ \t]*(?:>[ \t]*)*")


_INLINE_FENCE_AFTER_DETAILS_RE = re.compile(r"^[ \t]*(`{3,}|~{3,})([^\n]*)$")


def _strip_fenced_code_blocks_linear(s: str, *, emit_spoken: bool = True) -> str:
    """CommonMark-aware O(N) fenced code scanner supporting arbitrary indent, blockquotes, longer/unclosed fences, and line-1 <details> fences."""
    if "```" not in s and "~~~" not in s:
        return s
    lines = s.split("\n")
    out: list[str] = []
    open_fence: tuple[int, str, int, str, bool] | None = None

    def _emit_placeholder(info: str) -> None:
        if not emit_spoken:
            out.append("")
            return
        lang = info.split()[0].lower() if info else ""
        if lang == "mermaid":
            out.append("Diagram omitted.")
        elif lang in TTS_CODE_LANG_NAMES:
            out.append(f"Code example in {TTS_CODE_LANG_NAMES[lang]} omitted.")
        else:
            out.append("Code example omitted.")

    def _strip_n_bq(line: str, count: int) -> str:
        idx = 0
        rem = count
        n = len(line)
        while idx < n and rem > 0:
            if line[idx] in " \t":
                idx += 1
            elif line[idx] == ">":
                idx += 1
                rem -= 1
            else:
                break
        return line[idx:]

    def _valid_fence_info(fchar: str, info: str) -> bool:
        if fchar == "`" and "`" in info:
            return False
        if fchar == "~" and ("~" in info or "|" in info):
            return False
        return True

    def _split_details_line1_fence(line: str) -> tuple[str, int, str, int, str] | None:
        low_ln = line.lower()
        if "</summary>" not in low_ln and "<details" not in low_ln:
            return None
        ic_spans = _find_inline_code_spans_in_text(line)
        ic_starts = [st for st, _en, _tl in ic_spans]

        def _in_ic(p: int) -> bool:
            idx = bisect.bisect_right(ic_starts, p) - 1
            return idx >= 0 and p < ic_spans[idx][1]

        # Check after last outside-icode </summary> or <details...> tag whose tail is a valid fence opener
        split_candidates: list[int] = []
        p_search = 0
        while True:
            idx = low_ln.find("</summary>", p_search)
            if idx == -1:
                break
            if not _in_ic(idx):
                split_candidates.append(idx + 10)
            p_search = idx + 10
        if not split_candidates:
            p_search = 0
            while True:
                idx = low_ln.find("<details", p_search)
                if idx == -1:
                    break
                if not _in_ic(idx) and idx + 8 < len(low_ln) and low_ln[idx + 8] in "> \t\r\n/":
                    gt = line.find(">", idx + 8)
                    if gt != -1:
                        split_candidates.append(gt + 1)
                p_search = idx + 8
        for sp in reversed(split_candidates):
            tail = line[sp:]
            m_tail = _INLINE_FENCE_AFTER_DETAILS_RE.match(tail)
            if m_tail:
                fchar = m_tail.group(1)[0]
                flen = len(m_tail.group(1))
                info = m_tail.group(2)
                if _valid_fence_info(fchar, info):
                    m_bq = _BQ_PREFIX_SCAN_RE.match(line)
                    bq_depth = m_bq.group(0).count(">") if m_bq else 0
                    return (line[:sp], bq_depth, fchar, flen, info.strip())
        return None

    i = 0
    n_lines = len(lines)
    while i < n_lines:
        ln = lines[i]
        if open_fence is not None:
            open_bq, fchar, flen, info, after_details = open_fence
            m_bq = _BQ_PREFIX_SCAN_RE.match(ln)
            line_bq = m_bq.group(0).count(">") if m_bq else 0
            if open_bq > 0 and line_bq < open_bq:
                _emit_placeholder(info)
                open_fence = None
                continue  # re-process current line outside the ended blockquote
            rest = _strip_n_bq(ln, open_bq) if open_bq > 0 else ln
            stripped_rest = rest.strip()
            if len(stripped_rest) >= flen and set(stripped_rest) == {fchar}:
                _emit_placeholder(info)
                open_fence = None
            elif after_details and stripped_rest.lower().endswith("</details>"):
                before_det = stripped_rest[:-10].strip()
                if len(before_det) >= flen and set(before_det) == {fchar}:
                    _emit_placeholder(info)
                    out.append("</details>")
                    open_fence = None
            i += 1
            continue

        fm = _FENCE_OPEN_SCAN_RE.match(ln)
        if fm:
            bq_depth = fm.group(1).count(">")
            fchar = fm.group(2)[0]
            flen = len(fm.group(2))
            info = fm.group(3)
            if _valid_fence_info(fchar, info):
                open_fence = (bq_depth, fchar, flen, info.strip(), False)
                i += 1
                continue
        elif "```" in ln or "~~~" in ln:
            split_res = _split_details_line1_fence(ln)
            if split_res is not None:
                prefix_part, bq_depth, fchar, flen, info = split_res
                out.append(prefix_part)
                open_fence = (bq_depth, fchar, flen, info, True)
                i += 1
                continue
        out.append(ln)
        i += 1

    if open_fence is not None:
        _emit_placeholder(open_fence[3])
    return "\n".join(out)


def _strip_html_comments(s: str) -> str:
    """Strip HTML comments <!-- ... --> outside inline-code spans in strict O(N) time."""
    if "<!--" not in s:
        return s
    icode_spans = _find_inline_code_spans_in_text(s)
    icode_starts = [st for st, _en, _tl in icode_spans]

    def _icode_end_at(p: int) -> int:
        idx = bisect.bisect_right(icode_starts, p) - 1
        if idx >= 0 and p < icode_spans[idx][1]:
            return icode_spans[idx][1]
        return -1

    out: list[str] = []
    pos = 0
    n = len(s)
    while pos < n:
        start = s.find("<!--", pos)
        if start == -1:
            out.append(s[pos:])
            break
        ic_end = _icode_end_at(start)
        if ic_end != -1:
            out.append(s[pos:ic_end])
            pos = ic_end
            continue
        out.append(s[pos:start])
        end = s.find("-->", start + 4)
        if end == -1:
            break
        out.append(" ")
        pos = end + 3
    return "".join(out)


def _find_inline_code_spans_in_text(s: str) -> list[tuple[int, int, int]]:
    """Return sorted non-overlapping (start, end, tick_len) ranges of single-line inline code spans in O(N)."""
    if "`" not in s:
        return []
    spans: list[tuple[int, int, int]] = []
    line_start = 0
    n = len(s)
    while line_start < n:
        nl = s.find("\n", line_start)
        line_end = nl if nl != -1 else n
        if "`" in s[line_start:line_end]:
            runs: list[tuple[int, int]] = []
            by_len: dict[int, list[int]] = {}
            i = line_start
            while i < line_end:
                if s[i] == "`":
                    j = i + 1
                    while j < line_end and s[j] == "`":
                        j += 1
                    rlen = j - i
                    by_len.setdefault(rlen, []).append(len(runs))
                    runs.append((i, rlen))
                    i = j
                else:
                    i += 1
            cursors = {rlen: 0 for rlen in by_len}
            r_idx = 0
            num_runs = len(runs)
            while r_idx < num_runs:
                r_start, r_len = runs[r_idx]
                lst = by_len[r_len]
                c = cursors[r_len]
                while c < len(lst) and lst[c] <= r_idx:
                    c += 1
                cursors[r_len] = c
                if c < len(lst):
                    close_idx = lst[c]
                    close_start, _ = runs[close_idx]
                    if close_start > r_start + r_len:
                        spans.append((r_start, close_start + r_len, r_len))
                        cursors[r_len] = c + 1
                        r_idx = close_idx + 1
                        continue
                r_idx += 1
        line_start = line_end + 1
    return spans


def _replace_inline_code_linear(s: str, fn: Callable[[str], str]) -> str:
    spans = _find_inline_code_spans_in_text(s)
    if not spans:
        return s
    out: list[str] = []
    pos = 0
    for st, en, tlen in spans:
        out.append(s[pos:st])
        out.append(fn(s[st + tlen : en - tlen]))
        pos = en
    out.append(s[pos:])
    return "".join(out)


def _find_unescaped_ddollar(s: str, start: int) -> int:
    pos = start
    while True:
        idx = s.find("$$", pos)
        if idx == -1:
            return -1
        bs = 0
        k = idx - 1
        while k >= 0 and s[k] == "\\":
            bs += 1
            k -= 1
        if bs % 2 == 0:
            return idx
        pos = idx + 2


def _replace_display_math_linear(s: str, fn: Callable[[str], str]) -> str:
    if "$$" not in s:
        return s
    out: list[str] = []
    pos = 0
    n = len(s)
    while pos < n:
        o = _find_unescaped_ddollar(s, pos)
        if o == -1:
            out.append(s[pos:])
            break
        c = _find_unescaped_ddollar(s, o + 2)
        if c == -1:
            out.append(s[pos:])
            break
        out.append(s[pos:o])
        if c > o + 2:
            out.append(fn(s[o + 2 : c]))
        else:
            out.append(" ")
        pos = c + 2
    return "".join(out)


def _replace_display_math_and_inline_code_linear(
    s: str,
    dmath_fn: Callable[[str], str],
    icode_fn: Callable[[str], str],
) -> str:
    """Single left-to-right strict O(N) pass resolving $$...$$ display math and `...` inline code (whichever opens first wins)."""
    has_dm = "$$" in s
    has_bt = "`" in s
    if not has_dm and not has_bt:
        return s
    if not has_dm:
        return _replace_inline_code_linear(s, icode_fn)
    if not has_bt:
        return _replace_display_math_linear(s, dmath_fn)

    n = len(s)
    out: list[str] = []
    pos = 0
    no_more_dmath = False
    cached_dmath_o = -2

    # Lazily indexed per-line backtick runs (each line indexed at most once -> strict O(N))
    cur_line_end = -1
    runs: list[tuple[int, int]] = []
    by_len: dict[int, list[int]] = {}
    cursors: dict[int, int] = {}
    r_idx = 0

    def _index_line_from(bt_pos: int) -> None:
        nonlocal cur_line_end, runs, by_len, cursors, r_idx
        nl_after = s.find("\n", bt_pos)
        cur_line_end = nl_after if nl_after != -1 else n
        runs = []
        by_len = {}
        i = bt_pos
        while i < cur_line_end:
            if s[i] == "`":
                j = i + 1
                while j < cur_line_end and s[j] == "`":
                    j += 1
                rlen = j - i
                by_len.setdefault(rlen, []).append(len(runs))
                runs.append((i, rlen))
                i = j
            else:
                i += 1
        cursors = {rlen: 0 for rlen in by_len}
        r_idx = 0

    def _find_next_icode_before(from_pos: int, limit: int) -> tuple[int, int, int, int, int] | None:
        nonlocal r_idx
        search_from = from_pos
        while search_from < limit:
            if search_from >= cur_line_end:
                next_bt = s.find("`", search_from, limit)
                if next_bt == -1:
                    return None
                _index_line_from(next_bt)
            num_runs = len(runs)
            while r_idx < num_runs and runs[r_idx][0] < search_from:
                r_idx += 1
            while r_idx < num_runs:
                r_start, r_len = runs[r_idx]
                if r_start >= limit:
                    return None
                lst = by_len[r_len]
                c_i = cursors[r_len]
                while c_i < len(lst) and lst[c_i] <= r_idx:
                    c_i += 1
                cursors[r_len] = c_i
                if c_i < len(lst):
                    close_idx = lst[c_i]
                    close_start, _ = runs[close_idx]
                    if close_start > r_start + r_len:
                        return (r_start, close_start + r_len, r_len, close_idx, c_i)
                r_idx += 1
            if cur_line_end >= limit:
                return None
            search_from = cur_line_end + 1
        return None

    while pos < n:
        if not no_more_dmath and cached_dmath_o < pos:
            cached_dmath_o = _find_unescaped_ddollar(s, pos)
            if cached_dmath_o == -1:
                no_more_dmath = True
        o = -1 if no_more_dmath else cached_dmath_o
        ic_limit = o if o != -1 else n
        ic = _find_next_icode_before(pos, ic_limit) if pos < ic_limit else None

        if ic is not None:
            ic_st, ic_en, tlen, close_idx, c_i = ic
            out.append(s[pos:ic_st])
            out.append(icode_fn(s[ic_st + tlen : ic_en - tlen]))
            cursors[tlen] = c_i + 1
            r_idx = close_idx + 1
            pos = ic_en
            continue

        if o == -1:
            out.append(s[pos:])
            break

        c = _find_unescaped_ddollar(s, o + 2)
        if c == -1:
            # Unclosed $$: no more $$ anywhere; continue scanning any remaining inline code spans
            no_more_dmath = True
            continue

        out.append(s[pos:o])
        if c > o + 2:
            out.append(dmath_fn(s[o + 2 : c]))
        else:
            out.append(" ")
        pos = c + 2

    return "".join(out)


def _unwrap_details_tts(s: str) -> str:
    """Linear-time <details>/<summary> unwrapper preserving inline code, generics, entities, and math inside <summary>."""
    low = s.lower()
    if "<details" not in low and "</details>" not in low and "<summary" not in low:
        return s
    icode_spans = _find_inline_code_spans_in_text(s)
    icode_starts = [st for st, _en, _tl in icode_spans]

    def _in_icode(p: int) -> bool:
        idx = bisect.bisect_right(icode_starts, p) - 1
        return idx >= 0 and p < icode_spans[idx][1]

    out: list[str] = []
    pos = 0
    n = len(s)
    no_more_close_summary = False
    while pos < n:
        lt = s.find("<", pos)
        if lt == -1:
            out.append(s[pos:])
            break
        if _in_icode(lt):
            out.append(s[pos : lt + 1])
            pos = lt + 1
            continue
        if low.startswith("<details", lt) and (lt + 8 < n and low[lt + 8] in "> \t\r\n/"):
            gt = s.find(">", lt + 8)
            if gt != -1:
                out.append(s[pos:lt])
                out.append("\n")
                pos = gt + 1
                continue
        elif low.startswith("</details>", lt):
            out.append(s[pos:lt])
            out.append("\n")
            pos = lt + 10
            continue
        elif low.startswith("<summary", lt) and (lt + 8 < n and low[lt + 8] in "> \t\r\n/"):
            gt = s.find(">", lt + 8)
            if gt != -1:
                out.append(s[pos:lt])
                close_sum = -1
                if not no_more_close_summary:
                    search_p = gt + 1
                    while True:
                        cand_close = low.find("</summary>", search_p)
                        if cand_close == -1:
                            no_more_close_summary = True
                            break
                        if not _in_icode(cand_close):
                            close_sum = cand_close
                            break
                        search_p = cand_close + 10
                if close_sum != -1:
                    raw_sum = s[gt + 1 : close_sum].strip()
                    if raw_sum:
                        # Inspect visible text without mutating raw_sum so inline code, generics, math & entities flow cleanly
                        vis = _replace_inline_code_linear(raw_sum, lambda inner: inner)
                        vis = html.unescape(_strip_known_html_tags(vis, br_repl=" ")).strip()
                        vis_trim = vis.rstrip("*_~ \t")
                        if vis_trim:
                            punct = "" if vis_trim[-1] in ".!?:" else "."
                            out.append(f"\n{raw_sum}{punct}\n")
                        else:
                            out.append("\n")
                    else:
                        out.append("\n")
                    pos = close_sum + 10
                else:
                    out.append("\n")
                    pos = gt + 1
                continue
        elif low.startswith("</summary>", lt):
            out.append(s[pos:lt])
            out.append("\n")
            pos = lt + 10
            continue
        out.append(s[pos : lt + 1])
        pos = lt + 1
    return "".join(out)


def _strip_known_html_tags(s: str, *, br_repl: str = ", ") -> str:
    """Strict O(N) known HTML tag stripper preserving prose generics like Vec<T> and a<b and c>d."""
    if "<" not in s or ">" not in s:
        return s
    out: list[str] = []
    pos = 0
    n = len(s)
    gt = -1
    while pos < n:
        lt = s.find("<", pos)
        if lt == -1:
            out.append(s[pos:])
            break
        if gt <= lt:
            gt = s.find(">", lt + 1)
            if gt == -1:
                out.append(s[pos:])
                break
        nested_lt = s.rfind("<", lt + 1, gt)
        if nested_lt != -1:
            out.append(s[pos:nested_lt])
            pos = nested_lt
            continue
        if gt - lt - 1 > 520:
            out.append(s[pos : lt + 1])
            pos = lt + 1
            continue
        inner = s[lt + 1 : gt]
        is_close = inner.startswith("/")
        rest = inner[1:] if is_close else inner
        m_name = re.match(r"^([a-zA-Z][a-zA-Z0-9]*)(.*)$", rest, re.S)
        if m_name and m_name.group(1).lower() in KNOWN_HTML_TAG_NAMES:
            tag_name = m_name.group(1).lower()
            after_name = m_name.group(2)
            if is_close:
                if not after_name.strip():
                    out.append(s[pos:lt])
                    pos = gt + 1
                    continue
            else:
                if (after_name == "" or after_name[0] in " \t\r\n/") and len(after_name) <= 500:
                    if _HTML_ATTRS_RE.match(after_name):
                        out.append(s[pos:lt])
                        if tag_name == "br":
                            out.append(br_repl)
                        pos = gt + 1
                        continue
        out.append(s[pos : lt + 1])
        pos = lt + 1
    return "".join(out)


def _strip_md_links_linear(s: str) -> str:
    """Strict O(N) Markdown image & link unwrapper (linear even on 100KB '](' chains with trailing ')')."""
    for _ in range(2):
        if "](" not in s or "[" not in s:
            return s
        out: list[str] = []
        pos = 0
        n = len(s)
        changed = False
        line_end = -1
        cached_rp = -1
        while pos < n:
            mid = s.find("](", pos)
            if mid == -1:
                out.append(s[pos:])
                break
            if mid >= line_end:
                nl_before = s.rfind("\n", pos, mid)
                seg_start = nl_before + 1 if nl_before != -1 else pos
                nl_after = s.find("\n", mid + 2)
                line_end = nl_after if nl_after != -1 else n
                cached_rp = s.find(")", mid + 2, line_end)
            else:
                seg_start = pos
                if cached_rp != -1 and cached_rp < mid + 2:
                    cached_rp = s.find(")", mid + 2, line_end)
            rp = cached_rp
            if rp == -1:
                # No closing ')' anywhere on the rest of this line — skip line in O(1)
                out.append(s[pos:line_end])
                pos = line_end
                continue
            lb = s.rfind("[", seg_start, mid)
            if lb == -1 or s.find("]", lb + 1, mid) != -1:
                out.append(s[pos : mid + 2])
                pos = mid + 2
                continue
            inner_lp = s.find("(", mid + 2, rp)
            if inner_lp != -1:
                rp2 = s.find(")", rp + 1, line_end)
                if rp2 != -1 and s.find(" ", mid + 2, rp2) == -1:
                    rp = rp2
            is_img = lb > seg_start and s[lb - 1] == "!"
            label = s[lb + 1 : mid]
            if is_img:
                out.append(s[pos : lb - 1])
                out.append(label)
                pos = rp + 1
                changed = True
            elif label:
                out.append(s[pos:lb])
                out.append(label)
                pos = rp + 1
                changed = True
            else:
                out.append(s[pos : rp + 1])
                pos = rp + 1
        s = "".join(out)
        if not changed:
            break
    return s


def _unescape_table_pipes_outside_math(cell: str, disable_inline_math: bool = False) -> str:
    """Replace escaped \\| with | only outside math spans so $\\|v\\|^2$ stays a LaTeX norm."""
    if r"\|" not in cell:
        return cell.strip()
    if "$" not in cell:
        return cell.replace(r"\|", "|").strip()
    spans = _find_math_spans(cell, disable_inline_math=disable_inline_math)
    if not spans:
        return cell.replace(r"\|", "|").strip()
    out: list[str] = []
    pos = 0
    for st, en in spans:
        out.append(cell[pos:st].replace(r"\|", "|"))
        out.append(cell[st:en])
        pos = en
    out.append(cell[pos:].replace(r"\|", "|"))
    return "".join(out).strip()


def _split_gfm_table_row_tts(row: str, disable_inline_math: bool = False) -> list[str]:
    r = row.strip()
    if r.startswith("|"):
        r = r[1:]
    if r.endswith("|"):
        r = r[:-1]
    cells = re.split(r"(?<!\\)\|", r)
    return [_unescape_table_pipes_outside_math(c, disable_inline_math=disable_inline_math) for c in cells]


def _protect_inline_math_line_custom(line: str, fn: Callable[[str], str]) -> str:
    res: list[str] = []
    i = 0
    n = len(line)
    while i < n:
        if line[i : i + 2] == "$$" and (i == 0 or line[i - 1] != "\\"):
            res.append("$$")
            i += 2
            continue
        if line[i] == "$" and (i == 0 or line[i - 1] != "\\"):
            j = i + 1
            matched = False
            while j < n:
                if line[j] == "$" and line[j - 1] != "\\":
                    inner = line[i + 1 : j]
                    next_ch = line[j + 1] if j + 1 < n else ""
                    if looks_like_inline_math(inner, next_ch):
                        res.append(fn(inner))
                        i = j + 1
                        matched = True
                        break
                    else:
                        break
                j += 1
            if not matched:
                res.append(line[i])
                i += 1
        else:
            res.append(line[i])
            i += 1
    return "".join(res)


def _find_math_spans(text: str, disable_inline_math: bool = False) -> list[tuple[int, int]]:
    """Return sorted non-overlapping (start, end) spans for $$...$$, \\begin{}...\\end{}, and currency-safe $...$."""
    raw_spans: list[tuple[int, int]] = []
    n = len(text)
    i = 0

    def _is_unescaped(idx: int) -> bool:
        bs = 0
        k = idx - 1
        while k >= 0 and text[k] == "\\":
            bs += 1
            k -= 1
        return bs % 2 == 0

    while i < n:
        if text[i : i + 2] == "$$" and _is_unescaped(i):
            c = _find_unescaped_ddollar(text, i + 2)
            if c != -1:
                raw_spans.append((i, c + 2))
                i = c + 2
                continue
            i += 2
            continue
        if not disable_inline_math and text[i] == "$" and _is_unescaped(i):
            j = i + 1
            matched = False
            while j < n:
                if text[j] == "\n":
                    break
                if text[j] == "$" and _is_unescaped(j) and text[j : j + 2] != "$$":
                    inner = text[i + 1 : j]
                    next_ch = text[j + 1] if j + 1 < n else ""
                    if looks_like_inline_math(inner, next_ch) or (
                        "\\begin{" in inner and "\\end{" in inner and not inner[0].isspace()
                    ):
                        raw_spans.append((i, j + 1))
                        i = j + 1
                        matched = True
                    break
                j += 1
            if not matched:
                i += 1
            continue
        i += 1

    # Also capture any bare \begin{...}...\end{...} spans (with balanced nesting)
    if "\\begin{" in text:
        env_tok_re = re.compile(r"\\(begin|end)\{[a-zA-Z*]+\}")
        stack: list[int] = []
        for m in env_tok_re.finditer(text):
            if m.group(1) == "begin":
                stack.append(m.start())
            elif stack:
                st = stack.pop()
                if not stack:
                    raw_spans.append((st, m.end()))

    if not raw_spans:
        return []
    raw_spans.sort()
    merged: list[tuple[int, int]] = [raw_spans[0]]
    for st, en in raw_spans[1:]:
        if st <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], en))
        else:
            merged.append((st, en))
    return merged


def clean_for_tts(md_text: str, disable_inline_math: bool = False) -> str:
    """Deterministic Markdown/LaTeX/HTML-to-natural-spoken-prose normalizer for Android TTS."""
    if not md_text:
        return ""
    s = _CTRL_CHARS_RE.sub("", md_text.replace("\r\n", "\n").replace("\r", "\n"))

    # 1. Fenced code blocks & Mermaid diagrams (CommonMark-aware O(N): indented, blockquote-nested, line-1 <details>, longer/unclosed)
    s = _strip_fenced_code_blocks_linear(s, emit_spoken=True)

    # 2. GitHub callouts & blockquote prefixes (runs before <details> & tables; linear-time regex)
    s = re.sub(
        r"(?mi)^[ \t]*(?:>[ \t]*)+\[!(NOTE|TIP|WARNING|IMPORTANT|CAUTION)\][ \t]*(.*)$",
        lambda m: f"{m.group(1).capitalize()}: {m.group(2).strip()}",
        s,
    )
    s = re.sub(r"(?m)^[ \t]*(?:>[ \t]*)+", "", s)

    # 3. Strip HTML comments (<!-- ... -->) outside inline code in O(N) BEFORE <details>, arrows, and HTML tags
    s = _strip_html_comments(s)

    # 4. <details> blocks (O(N) scanner; joins summary & body with newline so line-1 headings/tables/lists parse)
    s = _unwrap_details_tts(s)

    # 5. GFM tables (2 cols & 1-4 data rows spoken; larger tables summarized)
    lines = s.splitlines()
    out_lines: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        st = lines[i].strip()
        if (
            i + 1 < n
            and "|" in st
            and "|" in lines[i + 1]
            and MarkdownCompiler.TABLE_SEP_RE.match(lines[i + 1].strip())
        ):
            headers = _split_gfm_table_row_tts(lines[i], disable_inline_math=disable_inline_math)
            j = i + 2
            data_rows: list[list[str]] = []
            while j < n:
                ln = lines[j].strip()
                if not ln or "|" not in ln:
                    break
                data_rows.append(_split_gfm_table_row_tts(ln, disable_inline_math=disable_inline_math))
                j += 1
            cols = len(headers)
            nrows = len(data_rows)
            if cols == 2 and 1 <= nrows <= 4:
                for row in data_rows:
                    c1 = row[0] if len(row) > 0 else ""
                    c2 = row[1] if len(row) > 1 else ""
                    if c1 and c2:
                        punct = "" if c2[-1] in ".!?" else "."
                        out_lines.append(f"{c1}: {c2}{punct}")
                    elif c1:
                        punct = "" if c1[-1] in ".!?" else "."
                        out_lines.append(f"{c1}{punct}")
                    elif c2:
                        punct = "" if c2[-1] in ".!?" else "."
                        out_lines.append(f"{c2}{punct}")
            elif nrows >= 1:
                out_lines.append(f"Table with {cols} columns and {nrows} rows omitted.")
            i = j
            continue
        out_lines.append(lines[i])
        i += 1
    s = "\n".join(out_lines)

    # 6A/6B. Unified left-to-right strict O(N) pass for $$...$$ display math and `...` inline code
    saved_dmath: dict[str, str] = {}
    saved_icodes: dict[str, str] = {}

    def repl_dmath(inner: str) -> str:
        tok = f"\x02DM{len(saved_dmath)}\x02"
        saved_dmath[tok] = " " + latex_to_speech(inner) + " "
        return tok

    def repl_icode(inner: str) -> str:
        val = inner.replace("\\\\", " ").replace("\\", " backslash ")
        val = val.replace("{", " ").replace("}", " ").replace("`", "")
        if "<!--" in val and "-->" in val:
            val = val.replace("-->", "\x05CMTEND\x05")
        tok = f"\x02IC{len(saved_icodes)}\x02"
        saved_icodes[tok] = val
        return tok

    s = _replace_display_math_and_inline_code_linear(s, repl_dmath, repl_icode)

    # 6C. Currency-safe inline math $...$
    if not disable_inline_math:
        s = "\n".join(_convert_inline_math_line_tts(ln) for ln in s.splitlines())

    # 7. HTML & Markdown inline cleanup (while saved_icodes & saved_dmath stay protected)
    s = re.sub(r'<a\s+(?:id|name)=["\'][^"\']+["\']\s*>\s*</a>', "", s, flags=re.I)
    s = _strip_known_html_tags(s, br_repl=", ")
    s = html.unescape(s)
    s = re.sub(r"(?m)^[ \t]*(?:---+|___+|\*\*\*+)[ \t]*$", "", s)
    s = _strip_md_links_linear(s)
    s = re.sub(r"(?:\\_){2,}|_{3,}", " blank ", s)
    # Protect escaped \* and \_ before emphasis stripping so *\*Note: ...* and **A\*** strip cleanly
    s = s.replace(r"\*", "\x05AST\x05").replace(r"\_", "\x05UND\x05")
    s = re.sub(r"\\([\$|&#%{}()\[\]~`+\-!])", r"\1", s)
    s = s.replace("\\", " ")

    # Convert headings to spoken sentences (after unwrapping links/tags)
    def repl_heading(m: re.Match[str]) -> str:
        txt = m.group(1).strip()
        txt = re.sub(r"\*\*\*([^*\n]+?)\*\*\*", r"\1", txt)
        txt = re.sub(r"\*\*(.+?)\*\*", r"\1", txt)
        txt = re.sub(r"__(.+?)__", r"\1", txt)
        for _ in range(3):
            prev_txt = txt
            txt = re.sub(r"(?<!\*)\*([^\s*](?:[^*\n]*[^\s*])?)\*(?!\*)", r"\1", txt)
            txt = re.sub(r"(?<![A-Za-z0-9_])_([^\s_](?:[^_\n]*[^\s_])?)_(?![A-Za-z0-9_])", r"\1", txt)
            if txt == prev_txt:
                break
        txt = TTS_EMOJI_RE.sub("", txt).strip()
        if not txt:
            return ""
        punct = "" if txt[-1] in ".!?:" else "."
        return f"{txt}{punct}"

    s = re.sub(r"(?m)^#{1,6}\s+(.+?)\s*#*$", repl_heading, s)
    s = re.sub(r"\*\*\*([^*\n]+?)\*\*\*", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"__(.+?)__", r"\1", s)
    s = re.sub(r"~~(.+?)~~", r"\1", s)
    for _ in range(3):
        prev_em = s
        s = re.sub(r"(?<!\*)\*([^\s*](?:[^*\n]*[^\s*])?)\*(?!\*)", r"\1", s)
        s = re.sub(r"(?<![A-Za-z0-9_])_([^\s_](?:[^_\n]*[^\s_])?)_(?![A-Za-z0-9_])", r"\1", s)
        if s == prev_em:
            break
    s = re.sub(r"(?m)^[ \t]*[-*+][ \t]+", "", s)

    # Strip leading footnote escaped asterisk (e.g. *\*Note: ...* -> Note: ...) and restore remaining \* / \_
    s = re.sub(r"(?m)^[ \t]*\x05AST\x05[ \t]*", "", s)
    s = s.replace("\x05AST\x05", "*").replace("\x05UND\x05", "_")

    # Strip any remaining stray unclosed $$ and stray unclosed ` before restoring protected inline code & display math
    s = s.replace("$$", " ").replace("`", "")

    # Restore protected inline code spans & display math AFTER HTML and emphasis stripping (single-pass O(N))
    if saved_icodes:
        s = re.sub(r"\x02IC\d+\x02", lambda m: saved_icodes.get(m.group(0), m.group(0)), s)
    if saved_dmath:
        s = re.sub(r"\x02DM\d+\x02", lambda m: saved_dmath.get(m.group(0), m.group(0)), s)

    # 8. Prose Unicode, tilde, emoji & punctuation normalization
    s = re.sub(r"(?<!\w)~(?=\s*[\d$+\-])", "about ", s)
    prose_replacements = (
        ("°C", " degrees Celsius"),
        ("°F", " degrees Fahrenheit"),
        ("°", " degrees"),
        ("<->", " if and only if "),
        ("↔", " if and only if "),
        ("--->", " to "),
        ("-->", " to "),
        ("->", " to "),
        ("→", " to "),
        ("←", " from "),
        ("≈", " approximately "),
        ("≠", " not equal to "),
        ("≤", " less than or equal to "),
        ("≥", " greater than or equal to "),
        ("×", " times "),
        ("÷", " divided by "),
        ("±", " plus or minus "),
        ("∞", " infinity "),
        ("−", "-"),
        ("²", " squared"),
        ("³", " cubed"),
        ("·", ", "),
        ("•", ", "),
    )
    for src, dst in prose_replacements:
        s = s.replace(src, dst)
    if "\x05CMTEND\x05" in s:
        s = s.replace("\x05CMTEND\x05", "-->")

    s = TTS_EMOJI_RE.sub("", s)
    s = s.replace("{", " ").replace("}", " ")
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+([,.;:!?])", r"\1", s)
    s = re.sub(r"\.{2,}(?=[A-Za-z0-9])", ". ", s)
    s = re.sub(r"\.{2,}", ".", s)
    s = re.sub(r"([?!:])\.", r"\1", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def clean_display_text(raw: str, disable_inline_math: bool = False) -> str:
    """Math-safe plain display cleaner that preserves subscripts inside $...$/$$...$$ and protects currency/code."""
    if not raw:
        return ""
    s = _CTRL_CHARS_RE.sub("", raw.replace("\r\n", "\n").replace("\r", "\n"))
    s = _strip_fenced_code_blocks_linear(s, emit_spoken=False)
    s = _strip_html_comments(s)
    # Drop Markdown table separator rows before flattening lines
    s = re.sub(r"(?m)^[ \t]*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)+\|?[ \t]*$", "", s)

    saved_math: dict[str, str] = {}
    saved_icodes: dict[str, str] = {}

    def save_dmath(inner: str) -> str:
        tok = f"\x04M{len(saved_math)}\x04"
        saved_math[tok] = f"$${inner}$$"
        return tok

    def save_imath(inner: str) -> str:
        tok = f"\x04M{len(saved_math)}\x04"
        saved_math[tok] = f"${inner}$"
        return tok

    def save_icode(inner: str) -> str:
        tok = f"\x04IC{len(saved_icodes)}\x04"
        saved_icodes[tok] = inner
        return tok

    # 1/2. Unified left-to-right strict O(N) pass for $$...$$ display math and `...` inline code
    s = _replace_display_math_and_inline_code_linear(s, save_dmath, save_icode)

    # 3. Currency-safe inline math $...$ (skipped when disable_inline_math is True)
    if not disable_inline_math:
        s = "\n".join(_protect_inline_math_line_custom(ln, save_imath) for ln in s.splitlines())

    s = _strip_md_links_linear(s)
    s = re.sub(r"(?m)^[ \t]*(?:>[ \t]*)+", "", s)
    s = re.sub(r"</(?:summary|p|div|li|h[1-6]|tr)\s*>", " ", s, flags=re.I)
    s = _strip_known_html_tags(s, br_repl=" ")
    s = html.unescape(s)
    s = s.replace(r"\*", "\x05AST\x05").replace(r"\_", "\x05UND\x05")
    s = re.sub(r"\*\*\*([^*\n]+?)\*\*\*", r"\1", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"__(.+?)__", r"\1", s)
    s = re.sub(r"~~(.+?)~~", r"\1", s)
    for _ in range(3):
        prev_em = s
        s = re.sub(r"(?<!\*)\*([^\s*](?:[^*\n]*[^\s*])?)\*(?!\*)", r"\1", s)
        s = re.sub(r"(?<![A-Za-z0-9_])_([^\s_](?:[^_\n]*[^\s_])?)_(?![A-Za-z0-9_])", r"\1", s)
        if s == prev_em:
            break
    s = re.sub(r"(?m)^[ \t]*\x05AST\x05[ \t]*", "", s)
    s = s.replace("\x05AST\x05", "*").replace("\x05UND\x05", "_")
    s = re.sub(r"(?m)^#{1,6}\s+", "", s)
    s = re.sub(r"\\\$", "$", s)
    s = s.replace("`", "")
    if saved_icodes:
        s = re.sub(r"\x04IC\d+\x04", lambda m: saved_icodes.get(m.group(0), m.group(0)), s)
    if saved_math:
        s = re.sub(r"\x04M\d+\x04", lambda m: saved_math.get(m.group(0), m.group(0)), s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


_TRUNC_OPT_MARKER_RE = re.compile(r"(?:^|[\s.!?:(\[\"”'’—–-])(?:-\s*)?[A-Z]\.$")
_TRUNC_NUM_MARKER_RE = re.compile(r"(?:^|[\s!?:(\[\"”'’—–]|-\s+)\d{1,2}\.$")
_TRUNC_ABBR_RE = re.compile(
    r"\b(?:vs|p\.m|a\.m|e\.g|i\.e|fig|eq|ch|vol|no|dr|mr|ms|mrs|prof|st|approx|etc|sec|ref|def|thm|prop|jr|sr|inc|ltd|est|dept|al)\.$",
    re.I,
)
_TRUNC_TRAIL_MARKER_RE = re.compile(
    r"(?:(?:^|\s)(?:-\s*[A-D]\.?|\d{1,2}\.)|(?:^|(?<=[.!?:)\"”'’—–]))\s+(?:-\s*)?[A-D]\.?)\s*$"
)


def truncate_clean(text: str, limit: int, disable_inline_math: bool = False) -> str:
    if len(text) <= limit:
        return text
    math_spans = _find_math_spans(text, disable_inline_math=disable_inline_math)

    def _back_out_of_math(pos: int) -> int:
        for _ in range(2):
            for st, en in math_spans:
                if st < pos < en:
                    pos = st
                    break
        return pos

    def _in_math(pos: int) -> bool:
        return any(st <= pos < en for st, en in math_spans)

    def _balance_info(prefix: str) -> tuple[int, int, int]:
        """Return (first_unclosed_paren_idx, last_unclosed_dquote_idx, first_unclosed_curly_dquote_idx), -1 if balanced."""
        paren_stack: list[int] = []
        quote_positions: list[int] = []
        curly_stack: list[int] = []
        m_idx = 0
        num_m = len(math_spans)
        plen = len(prefix)
        k = 0
        while k < plen:
            while m_idx < num_m and math_spans[m_idx][1] <= k:
                m_idx += 1
            if m_idx < num_m and math_spans[m_idx][0] <= k < math_spans[m_idx][1]:
                k = math_spans[m_idx][1]
                continue
            ch = prefix[k]
            if ch == "(":
                paren_stack.append(k)
            elif ch == ")":
                if paren_stack:
                    paren_stack.pop()
            elif ch == '"' and (k == 0 or prefix[k - 1] != "\\"):
                quote_positions.append(k)
            elif ch == "“":
                curly_stack.append(k)
            elif ch == "”":
                if curly_stack:
                    curly_stack.pop()
            k += 1
        unclosed_p = paren_stack[0] if paren_stack else -1
        unclosed_q = quote_positions[-1] if len(quote_positions) % 2 == 1 else -1
        unclosed_cq = curly_stack[0] if curly_stack else -1
        return unclosed_p, unclosed_q, unclosed_cq

    def _is_bad_dot_end(cand: str) -> bool:
        return bool(
            _TRUNC_OPT_MARKER_RE.search(cand)
            or _TRUNC_NUM_MARKER_RE.search(cand)
            or _TRUNC_ABBR_RE.search(cand)
        )

    def _finalize_fallback(cut_pos: int) -> str:
        prefix = text[: _back_out_of_math(cut_pos)]
        min_keep = int(limit * 0.30)
        for _ in range(5):
            prev_p = prefix
            unclosed_p, unclosed_q, unclosed_cq = _balance_info(prefix)
            if unclosed_p >= min_keep:
                prefix = prefix[: _back_out_of_math(unclosed_p)]
            elif unclosed_q >= min_keep:
                prefix = prefix[: _back_out_of_math(unclosed_q)]
            elif unclosed_cq >= min_keep:
                prefix = prefix[: _back_out_of_math(unclosed_cq)]
            prefix = prefix.rstrip(",;:-–—: (")
            prefix = _TRUNC_TRAIL_MARKER_RE.sub("", prefix)
            prefix = re.sub(r"(?:^|\s)[*•]\s*$", "", prefix)
            prefix = re.sub(r"(?:,\s*)?\b(?:and|or|vs\.?|e\.g\.?|i\.e\.?)\s*$", "", prefix, flags=re.I)
            prefix = prefix.rstrip(",;:-–—: (")
            prefix = text[: _back_out_of_math(len(prefix))] if prefix else ""
            if prefix == prev_p:
                break
        if not prefix:
            return ""
        # Check if trimming landed on a clean complete sentence boundary
        unclosed_p, unclosed_q, unclosed_cq = _balance_info(prefix)
        is_balanced = unclosed_p == -1 and unclosed_q == -1 and unclosed_cq == -1
        if is_balanced and len(prefix) >= int(limit * 0.45):
            if prefix[-1] in "?!" or (prefix[-1] == "." and not _is_bad_dot_end(prefix)):
                return prefix
            if len(prefix) >= 2 and prefix[-2:] in ('."', '?"', '!"', ".)", "?)", "!)"):
                return prefix
        prefix = prefix.rstrip(".")
        if not prefix:
            return ""
        # Ensure quotes/parens remain balanced even if opener sat before min_keep
        unclosed_p, unclosed_q, unclosed_cq = _balance_info(prefix)
        suffix = "..."
        if unclosed_p != -1:
            suffix = "...)"
        if unclosed_q != -1:
            suffix = suffix + '"'
        elif unclosed_cq != -1:
            suffix = suffix + "”"
        return prefix + suffix

    safe_limit = _back_out_of_math(limit)
    cut_window = text[:safe_limit]

    # Prefer sentence boundary in last ~40% of window that is outside math, not a list/abbr marker, and balanced
    best_end = -1
    min_sent = int(limit * 0.60)
    for sep in (". ", "? ", "! ", '." ', '?" ', '!" ', ".) ", "?) ", "!) "):
        search_end = len(cut_window)
        while search_end > 0:
            idx = cut_window.rfind(sep, 0, search_end)
            if idx < min_sent:
                break
            end_pos = idx + len(sep) - 1
            if _in_math(idx) or _in_math(end_pos - 1):
                search_end = idx
                continue
            cand = text[:end_pos]
            if sep == ". " and _is_bad_dot_end(cand):
                search_end = idx
                continue
            unclosed_p, unclosed_q, unclosed_cq = _balance_info(cand)
            if unclosed_p != -1 or unclosed_q != -1 or unclosed_cq != -1:
                search_end = idx
                continue
            best_end = max(best_end, end_pos)
            break
    if best_end >= min_sent:
        return text[:best_end].strip()

    if safe_limit < limit and safe_limit > 0:
        res = _finalize_fallback(safe_limit)
        if res:
            return res

    sp = _back_out_of_math(cut_window.rfind(" "))
    if sp >= int(limit * 0.45):
        res = _finalize_fallback(sp)
        if res:
            return res

    if safe_limit == 0 and math_spans:
        return text[: math_spans[0][1]]
    res = _finalize_fallback(safe_limit)
    return res if res else text[:safe_limit].rstrip(",;:-–— ") + "..."


# ---------------------------------------------------------------------------
# Mobile Export Pipeline: F1 Deterministic V2 Atomic-Block Micro-Card Chunker
# ---------------------------------------------------------------------------

CARD_LIST_RE = re.compile(r"^([ ]*)([-*+]|\d+[.)])\s+(.*)$")
CARD_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*$")
CARD_HR_RE = re.compile(r"^(?:---+|___+|\*\*\*+)$")
CARD_ANCHOR_RE = re.compile(r'^<a\s+(?:id|name)=["\'][^"\']+["\']\s*>\s*</a>$', re.I)
CARD_FENCE_OPEN_RE = re.compile(r"^[ \t]{0,3}(`{3,}|~{3,})(.*)$")

OUTRO_HEADING_RE = re.compile(
    r"^(?:up next|next up|navigation|ready to (?:begin|start|step|dive|go|explore)|"
    r"ready for step|where (?:this connects|to go next)|bridge to (?:the )?next|"
    r"what comes next|continue your journey|a final note|congratulations|"
    r"you now have the planetary lens)\b",
    re.I,
)
BRIDGE_FWD_RE = re.compile(r"^bridge forward\b", re.I)
OUTRO_BODY_RE = re.compile(r"congratulations|ready to begin|up next|next up|finished a few", re.I)
SOL_HEADING_RE = re.compile(
    r"(?:step-by-step solutions?|answer key|worked solutions?|complete worked solutions?|"
    r"solutions? key|check your answers?|tier\s+\d+\s+solutions?)",
    re.I,
)
SOL_SUMMARY_RE = re.compile(
    r"(?:solutions?|answer key|answers?\s*(?:&|and)\s*explanations?|check your answers?|worked solutions?)",
    re.I,
)
REF_HEADING_RE = re.compile(
    r"(?:glossary|(?:symbol|notation|jargon)\s+decoder|cheat\s*sheet|quick[- ]reference|"
    r"formula\s+sheet|reference\s+table|equation\s+rosetta|visual\s+symbol\s+dictionary|"
    r"desk\s+phrasebank|(?:master|visual)\s+timeline|(?:further|next-step)\s+reading|"
    r"free\s+tools\s*&|table\s+of\s+contents|complete\s+curriculum\s+directory|"
    r"^[A-Z](?:\s*[–-]\s*[A-Z])?$|^0[–-]9$)",
    re.I,
)
GLOSSARY_NON_REF_RE = re.compile(r"(?:challenge|quiz|puzzle|arena|boss battle|myths?\s+debunked)", re.I)


def classify_chapter_kind(rel_path: str, title: str, is_glossary_file: bool) -> str:
    low_rel = rel_path.lower().replace("\\", "/")
    stem = Path(rel_path).stem.lower()
    if "glossary" in stem or (
        is_glossary_file
        and any(k in stem for k in ("cheatsheet", "cheat-sheet", "cheat_sheet", "reference", "synthesis-and-challenges"))
    ):
        return "glossary"
    if (
        (stem == "readme" and not low_rel.startswith("labs/"))
        or any(k in stem for k in ("start-here", "start_here", "roadmap", "master_overview_guide", "complete-master-guide"))
        or low_rel.startswith("00-start-here/")
    ):
        return "roadmap"
    if low_rel.startswith("labs/") or any(
        k in stem
        for k in (
            "workbook",
            "quiz",
            "quizzes",
            "cheatsheet",
            "cheat-sheet",
            "cheat_sheet",
            "editing-labs",
            "kitchen-labs",
            "hands-on-experiments",
            "math-survival-kit",
            "misconceptions-field-guide",
        )
    ):
        return "workbook"
    return "lesson"


def tokenize_markdown_blocks(md_text: str) -> list[dict[str, Any]]:
    raw_lines = md_text.splitlines(keepends=True)
    lines: list[str] = []
    line_starts: list[int] = []
    line_ends: list[int] = []
    offset = 0
    for rl in raw_lines:
        line_starts.append(offset)
        offset += len(rl)
        line_ends.append(offset)
        lines.append(rl.rstrip("\r\n"))

    blocks: list[dict[str, Any]] = []
    i = 0
    n = len(lines)

    def make_block(kind: str, start_i: int, end_i: int, blines: list[str], **extra: Any) -> dict[str, Any]:
        txt = "\n".join(blines)
        w = 0 if kind == "anchor" else len(txt.split())
        d: dict[str, Any] = {
            "kind": kind,
            "text": txt,
            "lines": blines,
            "words": w,
            "start_pos": line_starts[start_i] if start_i < n else offset,
            "end_pos": line_ends[end_i - 1] if end_i > start_i else offset,
        }
        d.update(extra)
        return d

    while i < n:
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if CARD_HR_RE.match(stripped):
            i += 1
            continue

        # Fenced code or Mermaid (enforce CommonMark backtick info-string rule)
        fm = CARD_FENCE_OPEN_RE.match(line)
        if fm and not (fm.group(1)[0] == "`" and "`" in fm.group(2)):
            fchar = fm.group(1)[0]
            flen = len(fm.group(1))
            info = fm.group(2).strip()
            lang = info.split()[0].lower() if info else ""
            close_re = re.compile(rf"^[ \t]{{0,3}}{re.escape(fchar)}{{{flen},}}[ \t]*$")
            start_i = i
            blines = [line]
            i += 1
            while i < n:
                blines.append(lines[i])
                if close_re.match(lines[i]):
                    i += 1
                    break
                i += 1
            kind = "mermaid" if lang == "mermaid" else "code"
            blocks.append(make_block(kind, start_i, i, blines))
            continue

        # Display math $$...$$ (if single-line $$...$$ is followed by prose, treat as paragraph so headings aren't swallowed)
        if stripped.startswith("$$"):
            close_idx = _find_unescaped_ddollar(stripped, 2)
            if close_idx != -1:
                trailing = stripped[close_idx + 2 :].strip()
                if not trailing:
                    blocks.append(make_block("dmath", i, i + 1, [line]))
                    i += 1
                    continue
                # Else fall through to Paragraph block
            else:
                start_i = i
                blines = [line]
                i += 1
                while i < n:
                    blines.append(lines[i])
                    st_cur = lines[i].strip()
                    i += 1
                    if _find_unescaped_ddollar(st_cur, 0) != -1:
                        break
                blocks.append(make_block("dmath", start_i, i, blines))
                continue

        # Explicit anchor tag <a id="..."></a>
        if CARD_ANCHOR_RE.match(stripped):
            blocks.append(make_block("anchor", i, i + 1, [line]))
            i += 1
            continue

        # <details> ... </details> (only when line STARTS with <details)
        if stripped.lower().startswith("<details"):
            start_i = i
            blines = [line]
            i += 1
            if "</details>" not in stripped.lower():
                while i < n:
                    blines.append(lines[i])
                    has_close = "</details>" in lines[i].lower()
                    i += 1
                    if has_close:
                        break
            blocks.append(make_block("details", start_i, i, blines))
            continue

        # Headings h1..h6
        hm = CARD_HEADING_RE.match(stripped)
        if hm:
            lvl = len(hm.group(1))
            blocks.append(make_block(f"h{lvl}", i, i + 1, [line], level=lvl, raw_title=hm.group(2)))
            i += 1
            continue

        # Blockquote / Callout
        if stripped.startswith(">"):
            start_i = i
            blines = []
            while i < n and lines[i].strip().startswith(">"):
                blines.append(lines[i])
                i += 1
            blocks.append(make_block("blockquote", start_i, i, blines))
            continue

        # GFM Table
        if (
            i + 1 < n
            and "|" in stripped
            and "|" in lines[i + 1]
            and MarkdownCompiler.TABLE_SEP_RE.match(lines[i + 1].strip())
        ):
            start_i = i
            header_lines = [lines[i], lines[i + 1]]
            row_lines: list[str] = []
            i += 2
            while i < n:
                ln_s = lines[i].strip()
                if not ln_s or "|" not in ln_s:
                    break
                row_lines.append(lines[i])
                i += 1
            blocks.append(
                make_block(
                    "table",
                    start_i,
                    i,
                    header_lines + row_lines,
                    header_lines=header_lines,
                    row_lines=row_lines,
                )
            )
            continue

        # Lists (keeping every top-level item + all indented continuations intact)
        lm0 = CARD_LIST_RE.match(line)
        if lm0:
            start_i = i
            base_indent = len(lm0.group(1))
            is_ol = bool(re.match(r"\d+[.)]", lm0.group(2)))
            cont_indent = base_indent + 2
            items: list[list[str]] = []
            item_spans: list[tuple[int, int]] = []
            all_lines: list[str] = []

            def _is_cont(raw_ln: str) -> bool:
                return raw_ln.startswith(" " * cont_indent) or raw_ln.startswith("\t")

            while i < n:
                cur_m = CARD_LIST_RE.match(lines[i])
                if not cur_m:
                    break
                if len(cur_m.group(1)) != base_indent:
                    break
                cur_ol = bool(re.match(r"\d+[.)]", cur_m.group(2)))
                if cur_ol != is_ol:
                    break

                item_start_i = i
                cur_item = [lines[i]]
                i += 1
                in_indented_fence: tuple[str, int] | None = None
                in_indented_details = False

                while i < n:
                    nxt = lines[i]
                    nxt_s = nxt.strip()
                    if in_indented_fence is not None:
                        cur_item.append(nxt)
                        f_ch, f_len = in_indented_fence
                        if re.match(rf"^{re.escape(f_ch)}{{{f_len},}}[ \t]*$", nxt_s):
                            in_indented_fence = None
                        i += 1
                        continue
                    if in_indented_details:
                        cur_item.append(nxt)
                        if "</details>" in nxt_s.lower():
                            in_indented_details = False
                        i += 1
                        continue
                    if not nxt_s:
                        peek = i + 1
                        while peek < n and not lines[peek].strip():
                            peek += 1
                        if peek < n and _is_cont(lines[peek]):
                            while i < peek:
                                cur_item.append(lines[i])
                                i += 1
                            continue
                        if peek < n:
                            pm = CARD_LIST_RE.match(lines[peek])
                            if pm and len(pm.group(1)) == base_indent and bool(re.match(r"\d+[.)]", pm.group(2))) == is_ol:
                                i = peek
                                break
                        break
                    nxt_m = CARD_LIST_RE.match(nxt)
                    if nxt_m and len(nxt_m.group(1)) <= base_indent:
                        break
                    if _is_cont(nxt):
                        f_m = re.match(r"^(`{3,}|~{3,})([^\n]*)$", nxt_s)
                        if f_m and not (f_m.group(1)[0] == "`" and "`" in f_m.group(2)):
                            in_indented_fence = (f_m.group(1)[0], len(f_m.group(1)))
                        elif nxt_s.lower().startswith("<details") and "</details>" not in nxt_s.lower():
                            in_indented_details = True
                        cur_item.append(nxt)
                        i += 1
                        continue
                    break

                items.append(cur_item)
                item_spans.append((line_starts[item_start_i], line_ends[min(i - 1, n - 1)]))
                all_lines.extend(cur_item)

            blocks.append(
                make_block(
                    "list",
                    start_i,
                    i,
                    all_lines,
                    items=items,
                    item_spans=item_spans,
                )
            )
            continue

        # Paragraph
        start_i = i
        blines = [line]
        i += 1
        while i < n:
            nxt = lines[i]
            nxt_s = nxt.strip()
            nxt_fm = CARD_FENCE_OPEN_RE.match(nxt)
            nxt_is_fence = bool(nxt_fm and not (nxt_fm.group(1)[0] == "`" and "`" in nxt_fm.group(2)))
            if (
                not nxt_s
                or CARD_HR_RE.match(nxt_s)
                or nxt_is_fence
                or nxt_s.startswith("$$")
                or CARD_ANCHOR_RE.match(nxt_s)
                or nxt_s.lower().startswith("<details")
                or CARD_HEADING_RE.match(nxt_s)
                or nxt_s.startswith(">")
                or CARD_LIST_RE.match(nxt)
                or (
                    i + 1 < n
                    and "|" in nxt_s
                    and "|" in lines[i + 1]
                    and MarkdownCompiler.TABLE_SEP_RE.match(lines[i + 1].strip())
                )
            ):
                break
            blines.append(nxt)
            i += 1
        blocks.append(make_block("para", start_i, i, blines))

    return blocks


def _expand_giant_blocks(
    blocks: list[dict[str, Any]],
    split_threshold: int = 530,
    target_max: int = 410,
) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for b in blocks:
        if b["kind"] == "list" and b["words"] > split_threshold and len(b.get("items", [])) > 1:
            items: list[list[str]] = b["items"]
            item_spans: list[tuple[int, int]] = b.get("item_spans", [])
            cur_items: list[list[str]] = []
            cur_spans: list[tuple[int, int]] = []
            cur_w = 0
            for idx_it, it_lines in enumerate(items):
                it_w = len("\n".join(it_lines).split())
                if cur_items and cur_w + it_w > target_max:
                    sub_lines = [ln for sub in cur_items for ln in sub]
                    sub_txt = "\n".join(sub_lines)
                    out.append({
                        "kind": "list",
                        "text": sub_txt,
                        "lines": sub_lines,
                        "words": len(sub_txt.split()),
                        "items": list(cur_items),
                        "start_pos": cur_spans[0][0] if cur_spans else b["start_pos"],
                        "end_pos": cur_spans[-1][1] if cur_spans else b["end_pos"],
                    })
                    cur_items = []
                    cur_spans = []
                    cur_w = 0
                cur_items.append(it_lines)
                if idx_it < len(item_spans):
                    cur_spans.append(item_spans[idx_it])
                cur_w += it_w
            if cur_items:
                sub_lines = [ln for sub in cur_items for ln in sub]
                sub_txt = "\n".join(sub_lines)
                out.append({
                    "kind": "list",
                    "text": sub_txt,
                    "lines": sub_lines,
                    "words": len(sub_txt.split()),
                    "items": list(cur_items),
                    "start_pos": cur_spans[0][0] if cur_spans else b["start_pos"],
                    "end_pos": cur_spans[-1][1] if cur_spans else b["end_pos"],
                })
        elif b["kind"] == "table" and b["words"] > split_threshold and len(b.get("row_lines", [])) > 1:
            hdr = b["header_lines"]
            hdr_w = len("\n".join(hdr).split())
            cur_rows: list[str] = []
            cur_w = hdr_w
            for row in b["row_lines"]:
                rw = len(row.split())
                if cur_rows and cur_w + rw > target_max:
                    sub_lines = hdr + cur_rows
                    sub_txt = "\n".join(sub_lines)
                    out.append({
                        "kind": "table",
                        "text": sub_txt,
                        "lines": sub_lines,
                        "words": len(sub_txt.split()),
                        "header_lines": hdr,
                        "row_lines": list(cur_rows),
                        "start_pos": b["start_pos"],
                        "end_pos": b["end_pos"],
                    })
                    cur_rows = []
                    cur_w = hdr_w
                cur_rows.append(row)
                cur_w += rw
            if cur_rows:
                sub_lines = hdr + cur_rows
                sub_txt = "\n".join(sub_lines)
                out.append({
                    "kind": "table",
                    "text": sub_txt,
                    "lines": sub_lines,
                    "words": len(sub_txt.split()),
                    "header_lines": hdr,
                    "row_lines": list(cur_rows),
                    "start_pos": b["start_pos"],
                    "end_pos": b["end_pos"],
                })
        else:
            out.append(b)
    return out


def _unit_words(unit: list[dict[str, Any]]) -> int:
    return sum(b["words"] for b in unit)


def _group_words(group: list[list[dict[str, Any]]]) -> int:
    return sum(_unit_words(u) for u in group)


def _rebalance_unit_groups(
    card_units: list[list[list[dict[str, Any]]]],
    min_w: int = 155,
    max_w: int = 480,
) -> list[list[dict[str, Any]]]:
    groups = [list(g) for g in card_units if g]
    if not groups:
        return []

    # Pass 1: merge short cards (< min_w) into smaller neighbor within cap
    changed = True
    while changed and len(groups) > 1:
        changed = False
        for i in range(len(groups)):
            cw = _group_words(groups[i])
            if cw >= min_w:
                continue
            cap = 540 if cw < 60 else max_w
            cands: list[tuple[int, int]] = []
            if i > 0:
                lw = _group_words(groups[i - 1])
                if lw + cw <= cap:
                    cands.append((lw, i - 1))
            if i + 1 < len(groups):
                rw = _group_words(groups[i + 1])
                if rw + cw <= cap:
                    cands.append((rw, i + 1))
            if cands:
                cands.sort(key=lambda x: x[0])
                target = cands[0][1]
                if target < i:
                    groups[target].extend(groups[i])
                    del groups[i]
                else:
                    groups[target] = groups[i] + groups[target]
                    del groups[i]
                changed = True
                break

    # Pass 2: rebalance short trailing card against preceding multi-unit card
    if len(groups) >= 2 and _group_words(groups[-1]) < min_w and len(groups[-2]) > 1:
        combined = groups[-2] + groups[-1]
        best_k = -1
        best_diff = 10**9
        for k in range(1, len(combined)):
            lw = _group_words(combined[:k])
            rw = _group_words(combined[k:])
            if min_w <= lw <= max_w and min_w <= rw <= max_w:
                diff = abs(lw - rw)
                if diff < best_diff:
                    best_diff = diff
                    best_k = k
        if best_k != -1:
            groups[-2] = combined[:best_k]
            groups[-1] = combined[best_k:]

    return [[b for u in g for b in u] for g in groups]


def _pack_atomic_blocks(
    blocks: list[dict[str, Any]],
    min_w: int = 190,
    max_w: int = 460,
) -> list[list[dict[str, Any]]]:
    if not blocks:
        return []
    expanded = _expand_giant_blocks(blocks, 530, 410)
    units: list[list[dict[str, Any]]] = []
    pending_prefix: list[dict[str, Any]] = []

    for b in expanded:
        if b["kind"] in ("h1", "h2", "h3", "h4", "h5", "h6", "anchor"):
            pending_prefix.append(b)
            continue
        unit = pending_prefix + [b]
        pending_prefix = []
        if len(unit) == 1 and b["kind"] == "details" and b["words"] <= 500 and units:
            prev_w = _unit_words(units[-1])
            if prev_w + b["words"] <= 550 or prev_w < 150:
                units[-1].extend(unit)
                continue
        units.append(unit)

    if pending_prefix:
        if units:
            units[-1].extend(pending_prefix)
        else:
            units.append(pending_prefix)

    # Bind < 80w intro unit immediately preceding a giant unit (>460w or details >500w)
    merged_units: list[list[dict[str, Any]]] = []
    for u in units:
        is_giant = _unit_words(u) > max_w or any(x["kind"] == "details" and x["words"] > 500 for x in u)
        if merged_units and is_giant and _unit_words(merged_units[-1]) < 80:
            merged_units[-1].extend(u)
        else:
            merged_units.append(u)

    # Greedy pack into card unit groups
    card_units: list[list[list[dict[str, Any]]]] = []
    cur: list[list[dict[str, Any]]] = []
    cur_w = 0
    for u in merged_units:
        uw = _unit_words(u)
        if not cur or cur_w + uw <= max_w or (cur_w < min_w and cur_w + uw <= 510):
            cur.append(u)
            cur_w += uw
        else:
            card_units.append(cur)
            cur = [u]
            cur_w = uw
    if cur:
        card_units.append(cur)

    return _rebalance_unit_groups(card_units, 155, 480)


def _split_h2_section(
    sec_blocks: list[dict[str, Any]],
    min_w: int = 190,
    max_w: int = 460,
) -> list[list[dict[str, Any]]]:
    if not sec_blocks:
        return []
    if sum(b["words"] for b in sec_blocks) <= max_w:
        return [sec_blocks]

    h3_starts: list[int] = []
    for idx, b in enumerate(sec_blocks):
        if b["kind"] == "h3":
            s = idx
            while s > 0 and sec_blocks[s - 1]["kind"] == "anchor":
                s -= 1
            if not h3_starts or s > h3_starts[-1]:
                h3_starts.append(s)

    if not h3_starts:
        return _pack_atomic_blocks(sec_blocks, min_w, max_w)

    subs: list[list[dict[str, Any]]] = []
    if h3_starts[0] > 0:
        subs.append(sec_blocks[: h3_starts[0]])
    for k, st in enumerate(h3_starts):
        en = h3_starts[k + 1] if k + 1 < len(h3_starts) else len(sec_blocks)
        subs.append(sec_blocks[st:en])

    # If preamble is headings/anchors only, prepend to first H3 sub-section
    if len(subs) >= 2 and all(b["kind"] in ("h1", "h2", "h3", "h4", "h5", "h6", "anchor") for b in subs[0]):
        subs[1] = subs[0] + subs[1]
        subs = subs[1:]

    card_units: list[list[list[dict[str, Any]]]] = []
    cur: list[list[dict[str, Any]]] = []
    cur_w = 0
    for sub in subs:
        sub_w = sum(b["words"] for b in sub)
        if sub_w > max_w:
            if cur:
                cur_flat = [b for u in cur for b in u]
                if cur_w < 80 or all(b["kind"] in ("h1", "h2", "h3", "h4", "h5", "h6", "anchor") for b in cur_flat):
                    sub = cur_flat + sub
                    cur = []
                    cur_w = 0
                else:
                    card_units.append(cur)
                    cur = []
                    cur_w = 0
            for c_blks in _pack_atomic_blocks(sub, min_w, max_w):
                card_units.append([c_blks])
        else:
            if not cur or cur_w + sub_w <= max_w:
                cur.append(sub)
                cur_w += sub_w
            else:
                card_units.append(cur)
                cur = [sub]
                cur_w = sub_w
    if cur:
        card_units.append(cur)

    return _rebalance_unit_groups(card_units, 155, 480)


def html_to_plain_text(card_html: str) -> str:
    s = re.sub(r'<div class="mermaid-block">[\s\S]*?</div>', " ", card_html)
    s = re.sub(r'<div class="code-header">[\s\S]*?</div>', " ", s)
    s = re.sub(
        r"</?(?:p|div|li|tr|td|th|h[1-6]|blockquote|details|summary|br|pre|code|ul|ol|table|thead|tbody)[^>]*>",
        " ",
        s,
        flags=re.I,
    )
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def strip_heading_prefix(title: str) -> str:
    s = TTS_EMOJI_RE.sub("", title).strip()
    s = re.sub(r"^(?:Part\s+[A-Z0-9]+|Section\s+\d+)\s*[:.\s—–-]+\s*", "", s, flags=re.I)
    s = re.sub(r"^\d+(?:\.\d+)*\s*[:.)\s—–-]+\s*", "", s)
    return s.strip()


def classify_card_kind(
    blks: list[dict[str, Any]],
    card_title: str,
    card_md: str,
    card_words: int,
    chapter_kind: str,
    is_last_card: bool,
) -> str:
    h_core = strip_heading_prefix(card_title)
    if (
        (OUTRO_HEADING_RE.search(h_core) and card_words <= 180)
        or (BRIDGE_FWD_RE.search(h_core) and card_words <= 120)
        or (is_last_card and card_words <= 90 and OUTRO_BODY_RE.search(card_md))
    ):
        return "outro"

    details_blocks = [b for b in blks if b["kind"] == "details"]
    if details_blocks:
        details_words = sum(b["words"] for b in details_blocks)
        has_sol_summary = any(
            SOL_SUMMARY_RE.search(m.group(1))
            for b in details_blocks
            for m in [re.search(r"<summary[^>]*>([\s\S]*?)</summary>", b["text"], re.I)]
            if m
        )
        has_giant_sol = any(
            b["words"] > 450
            and (
                bool(SOL_HEADING_RE.search(h_core))
                or any(
                    SOL_SUMMARY_RE.search(m.group(1))
                    for m in [re.search(r"<summary[^>]*>([\s\S]*?)</summary>", b["text"], re.I)]
                    if m
                )
            )
            for b in details_blocks
        )
        if (
            has_giant_sol
            or SOL_HEADING_RE.search(h_core)
            or (has_sol_summary and details_words >= 0.85 * card_words and details_words >= 180)
        ):
            return "solutions"

    if chapter_kind == "glossary" and not GLOSSARY_NON_REF_RE.search(h_core):
        return "reference"
    if REF_HEADING_RE.search(h_core):
        return "reference"
    return "concept"


def _preview_title(blks: list[dict[str, Any]], fallback: str) -> str:
    for b in blks:
        if b["kind"] in ("h1", "h2", "h3", "h4", "h5", "h6"):
            return clean_heading_text(b.get("raw_title", "")) or fallback
    return fallback


def chunk_chapter_markdown(
    course: dict[str, Any],
    rel_path: str,
    ch_slug: str,
    ch_title: str,
    chapter_kind: str,
    md_text: str,
    chapter_map: dict[str, str],
    tts_fn: Callable[[str, bool], str] = clean_for_tts,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    disable_im = bool(course.get("disableInlineMath", False))
    blocks = tokenize_markdown_blocks(md_text)

    # Strip ONLY the first H1 block (chapter title), saving raw_title & offset to seed shared_used_ids in doc order
    lead_h1_raw: str | None = None
    lead_h1_pos: int = -1
    filtered_blocks: list[dict[str, Any]] = []
    for b in blocks:
        if lead_h1_raw is None and b["kind"] == "h1":
            lead_h1_raw = b.get("raw_title", "")
            lead_h1_pos = b.get("start_pos", 0)
            continue
        filtered_blocks.append(b)

    # Partition remaining blocks at H2 and subsequent mid-chapter H1 boundaries
    sec_starts: list[int] = []
    for idx, b in enumerate(filtered_blocks):
        if b["kind"] in ("h1", "h2"):
            s = idx
            while s > 0 and filtered_blocks[s - 1]["kind"] == "anchor":
                s -= 1
            if not sec_starts or s > sec_starts[-1]:
                sec_starts.append(s)

    lead_blocks: list[dict[str, Any]] = []
    h2_sections: list[list[dict[str, Any]]] = []
    if not sec_starts:
        lead_blocks = filtered_blocks
    else:
        if sec_starts[0] > 0:
            lead_blocks = filtered_blocks[: sec_starts[0]]
        for k, st in enumerate(sec_starts):
            en = sec_starts[k + 1] if k + 1 < len(sec_starts) else len(filtered_blocks)
            h2_sections.append(filtered_blocks[st:en])

    # Merge short lead (< 150w) into first H2 section; otherwise pack lead independently
    chunk_items: list[tuple[list[dict[str, Any]], bool]] = []
    if lead_blocks:
        if sum(b["words"] for b in lead_blocks) < 150 and h2_sections:
            h2_sections[0] = lead_blocks + h2_sections[0]
        else:
            for c_blks in _pack_atomic_blocks(lead_blocks, 190, 460):
                chunk_items.append((c_blks, False))

    for sec in h2_sections:
        split_cards = _split_h2_section(sec, 190, 460)
        is_whole = len(split_cards) == 1
        for c_blks in split_cards:
            chunk_items.append((c_blks, is_whole))

    # Whole-H2 coalescing pass: merge short whole-H2 cards (<155w, non-outro, non-solutions)
    def _is_special(idx_item: int) -> bool:
        blks_i = chunk_items[idx_item][0]
        w_i = sum(b["words"] for b in blks_i)
        md_i = "\n\n".join(b["text"] for b in blks_i)
        t_i = _preview_title(blks_i, ch_title)
        ck = classify_card_kind(blks_i, t_i, md_i, w_i, chapter_kind, idx_item == len(chunk_items) - 1)
        return ck in ("outro", "solutions")

    changed = True
    while changed and len(chunk_items) > 1:
        changed = False
        for i in range(len(chunk_items)):
            blks_i, is_whole_i = chunk_items[i]
            if not is_whole_i:
                continue
            wi = sum(b["words"] for b in blks_i)
            if wi >= 155 or _is_special(i):
                continue
            cands: list[tuple[int, int]] = []
            if i > 0 and not _is_special(i - 1):
                lw = sum(b["words"] for b in chunk_items[i - 1][0])
                if lw + wi <= 480:
                    cands.append((lw, i - 1))
            if i + 1 < len(chunk_items) and not _is_special(i + 1):
                rw = sum(b["words"] for b in chunk_items[i + 1][0])
                if rw + wi <= 480:
                    cands.append((rw, i + 1))
            if cands:
                cands.sort(key=lambda x: x[0])
                target = cands[0][1]
                if target < i:
                    merged_blks = chunk_items[target][0] + blks_i
                    merged_whole = chunk_items[target][1] and is_whole_i
                    chunk_items[target] = (merged_blks, merged_whole)
                    del chunk_items[i]
                else:
                    merged_blks = blks_i + chunk_items[target][0]
                    merged_whole = is_whole_i and chunk_items[target][1]
                    chunk_items[target] = (merged_blks, merged_whole)
                    del chunk_items[i]
                changed = True
                break

    all_card_blocks = [blks for blks, _ in chunk_items if blks]
    if not all_card_blocks:
        fallback_txt = ch_title or ch_slug
        all_card_blocks = [[{"kind": "para", "text": fallback_txt, "lines": [fallback_txt], "words": len(fallback_txt.split()), "start_pos": 0, "end_pos": len(md_text)}]]

    # Precompute plain text of stripped lead H1 so shared_used_ids is seeded strictly in document order
    shared_used_ids: set[str] = set()
    lead_h1_plain: str | None = None
    if lead_h1_raw is not None:
        seed_compiler = MarkdownCompiler(
            course["slug"],
            rel_path,
            chapter_map,
            content_dir=course["contentDir"],
            disable_inline_math=disable_im,
        )
        prot_h1 = seed_compiler._protect_blocks(f"# {lead_h1_raw}").strip()
        hm = re.match(r"^#\s+(.+?)\s*#*$", prot_h1)
        if hm:
            lead_h1_plain = clean_heading_text(seed_compiler._restore_placeholders(hm.group(1)))
    lead_h1_seeded = False

    cards: list[dict[str, Any]] = []
    composed_toc: list[dict[str, Any]] = []
    last_section_title = ch_title
    cont_num = 1
    first_hdr_re = re.compile(r'<h([1-6])\s+id="([^"]+)">([\s\S]*?)</h\1>')

    for order, blks in enumerate(all_card_blocks):
        card_md = "\n\n".join(b["text"] for b in blks)
        if lead_h1_plain is not None and not lead_h1_seeded:
            pre_blks = [b for b in blks if b.get("start_pos", 0) < lead_h1_pos]
            post_blks = [b for b in blks if b.get("start_pos", 0) >= lead_h1_pos]
            if not pre_blks:
                slugify(lead_h1_plain, shared_used_ids)
                lead_h1_seeded = True
                compiler = MarkdownCompiler(
                    course["slug"],
                    rel_path,
                    chapter_map,
                    content_dir=course["contentDir"],
                    disable_inline_math=disable_im,
                    used_ids=shared_used_ids,
                )
                card_html, card_toc = compiler.compile(card_md)
            elif not post_blks:
                compiler = MarkdownCompiler(
                    course["slug"],
                    rel_path,
                    chapter_map,
                    content_dir=course["contentDir"],
                    disable_inline_math=disable_im,
                    used_ids=shared_used_ids,
                )
                card_html, card_toc = compiler.compile(card_md)
            else:
                pre_comp = MarkdownCompiler(
                    course["slug"],
                    rel_path,
                    chapter_map,
                    content_dir=course["contentDir"],
                    disable_inline_math=disable_im,
                    used_ids=shared_used_ids,
                )
                pre_html, pre_toc = pre_comp.compile("\n\n".join(b["text"] for b in pre_blks))
                slugify(lead_h1_plain, shared_used_ids)
                lead_h1_seeded = True
                post_comp = MarkdownCompiler(
                    course["slug"],
                    rel_path,
                    chapter_map,
                    content_dir=course["contentDir"],
                    disable_inline_math=disable_im,
                    used_ids=shared_used_ids,
                )
                post_html, post_toc = post_comp.compile("\n\n".join(b["text"] for b in post_blks))
                card_html = (pre_html + "\n" + post_html).strip()
                card_toc = pre_toc + post_toc
        else:
            compiler = MarkdownCompiler(
                course["slug"],
                rel_path,
                chapter_map,
                content_dir=course["contentDir"],
                disable_inline_math=disable_im,
                used_ids=shared_used_ids,
            )
            card_html, card_toc = compiler.compile(card_md)
        composed_toc.extend(card_toc)

        hm = first_hdr_re.search(card_html)
        if hm:
            heading_id: str | None = hm.group(2)
            title = clean_heading_text(hm.group(3)) or ch_title
            last_section_title = title
            cont_num = 1
        else:
            heading_id = None
            if order == 0:
                title = ch_title
            else:
                cont_num += 1
                title = f"{last_section_title} (Part {cont_num})"

        plain_text = html_to_plain_text(card_html) or title
        tts_text = tts_fn(card_md, disable_im)
        if not tts_text:
            tts_text = clean_for_tts(plain_text, disable_inline_math=disable_im) or plain_text
        word_count = max(1, len(card_md.split()))
        est_seconds = max(30, round(word_count / 200.0 * 60))
        has_math = ('<span class="math-inline">' in card_html) or ('<div class="math-display">' in card_html)
        has_mermaid = '<pre class="mermaid">' in card_html
        card_kind = classify_card_kind(
            blks,
            title,
            card_md,
            word_count,
            chapter_kind,
            order == len(all_card_blocks) - 1,
        )

        spans = [(b["start_pos"], b["end_pos"]) for b in blks if "start_pos" in b and "end_pos" in b]
        cards.append({
            "id": f"{course['slug']}:{ch_slug}:c{order}",
            "order": order,
            "title": title,
            "headingId": heading_id,
            "cardKind": card_kind,
            "wordCount": word_count,
            "estSeconds": est_seconds,
            "hasMath": has_math,
            "hasMermaid": has_mermaid,
            "html": card_html,
            "plainText": plain_text,
            "ttsText": tts_text,
            "_rawMd": card_md,
            "_charSpans": spans,
        })

    return cards, composed_toc


# ---------------------------------------------------------------------------
# Mobile Export Pipeline: F2 3-Tier Glossary Resolver & Stable Flashcards
# ---------------------------------------------------------------------------

CH_NUM_STEM_RE = re.compile(r"^(?:vol|ch|unit|part|module|level|m)?[-_]?0*(\d+)(?:[-_]|$)", re.I)
TRACK_REF_RE = re.compile(r"\b(rhetoric|writing|negotiation|synthesis)\s+(?:ch\.?|chapter)\s*0*(\d+)\b", re.I)
STD_REF_RE = re.compile(
    r"\b(?:vol\.?|ch\.?|chapter|module|part|unit|level)\s*0*(\d+)\b|\b([MU])0*(\d+)\b",
    re.I,
)

SINGLE_QA_SUMMARY_RE = re.compile(
    r"^(?:"
    r"(?:tap|click)\s+to\s+(?:reveal|check)\s+(?:the\s+)?(?:step-by-step\s+answer|your\s+thinking|your\s+answer|answer|tool\s+\d+\s+answer)|"
    r"(?:show|reveal|check)\s+(?:your\s+|the\s+)?(?:answer|thinking|reasoning|prediction|step-by-step\s+solution)(?:\s*(?:&|and)\s*(?:why|reasoning|explanation))?|"
    r"step-by-step\s+solution|"
    r"worked\s+solution|"
    r"how\s+philosophers\s+(?:tackle\s+this|break\s+it\s+down)"
    r")[\s.!?]*$",
    re.I,
)

HINT_SUMMARY_RE = re.compile(r"^\s*(?:show\s+)?hints?\b", re.I)

PROMPT_LEAD_RE = re.compile(
    r"^\s*\*\*(?:Question|Challenge|Quick\s+Check|Pause\s*&|Check\s+Your|Problem\s+\d+|"
    r"Exercise\s+\d+|Try\s+It|Self-Check|Mini-Challenge|Scenario|Thought\s+Experiment|Brain\s+Check)\b",
    re.I,
)
PROMPT_HDR_KEEP_RE = re.compile(
    r"(?:challenge|question|check|puzzle|pause\s*(?:&|and)\s*try\s+it|try\s+it|pause|think|problem|exercise|example|spot|\?|\bq\d+\b)",
    re.I,
)

TAKEAWAY_HDR_RE = re.compile(
    r"^(#{2,3})\s+(?:(?:\d+\.\s+|[\d.]+\s+)?(?:"
    r"quick\s+summary\s+cheat\s+card|chapter\s+recap\b|60-second\s+recap|"
    r"chapter\s+summary\b|chapter\s+takeaways?|key\s+takeaways?|"
    r"3-bullet\s+recap|5-bullet\s+recap|5-line\s+unit\s+recap|"
    r"chapter\s+cheat-card\s+summary|checkpoint\s+recap|"
    r"module\s+\d+\s+summary\s+card|keep\s+these\s+\d+\s+ideas\s+in\s+your\s+pocket|"
    r"\d+-minute\s+cheat\s+sheet))",
    re.I,
)

CONTINUATION_VERB_RE = re.compile(
    r"^(?:is|are|was|were|be|has|have|had|means|mean|does|do|can|will|must|should|"
    r"turn|turns|give|gives|make|makes|keep|keeps|help|helps|let|lets|show|shows|"
    r"tell|tells|create|creates|cause|causes|drive|drives|measure|measures|explain|explains|"
    r"connect|connects|shape|shapes|build|builds|reduce|reduces|increase|increases|"
    r"prevent|prevents|require|requires|allow|allows|represent|represents|convert|converts|"
    r"combine|combines|occur|occurs|happen|happens|work|works|use|uses|depend|depends|"
    r"arise|arises|emerge|emerges|flow|flows|store|stores|set|sets|define|defines|"
    r"determine|determines|govern|governs|control|controls|produce|produces|provide|provides|"
    r"enable|enables|protect|protects|carry|carries|encode|encodes|operate|operates|"
    r"shift|shifts|change|changes|break|breaks|limit|limits|boost|boosts|cut|cuts|"
    r"raise|raises|lower|lowers|split|splits|merge|merges|match|matches|rank|ranks|"
    r"score|scores|trade|trades|weigh|weighs|balance|balances|push|pushes|pull|pulls|"
    r"lock|locks|unlock|unlocks|act|acts|run|runs|hold|holds|bind|binds|move|moves|"
    r"send|sends|pass|passes|link|links|map|maps|track|tracks|scale|scales)\b"
)


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def _build_course_chapter_indices(
    course_chapters_map: dict[str, list[dict[str, Any]]],
) -> tuple[dict[str, dict[int, str]], dict[str, dict[tuple[str, int], str]], dict[str, list[dict[str, Any]]]]:
    num_to_slug_all: dict[str, dict[int, str]] = {}
    dir_num_to_slug_all: dict[str, dict[tuple[str, int], str]] = {}
    search_chs_all: dict[str, list[dict[str, Any]]] = {}

    for cslug, chs in course_chapters_map.items():
        n2s: dict[int, str] = {}
        dn2s: dict[tuple[str, int], str] = {}
        lessons: list[dict[str, Any]] = []
        others: list[dict[str, Any]] = []
        for ch in chs:
            ck = ch.get("chapterKind", "lesson")
            if ck == "glossary":
                continue
            if ck == "lesson":
                lessons.append(ch)
            else:
                others.append(ch)
            stem = Path(ch["relPath"]).stem
            m = CH_NUM_STEM_RE.match(stem)
            if m:
                num = int(m.group(1))
                n2s.setdefault(num, ch["slug"])
                pdir = Path(ch["relPath"]).parent.name.lower()
                if pdir and pdir != ".":
                    dn2s.setdefault((pdir, num), ch["slug"])
        num_to_slug_all[cslug] = n2s
        dir_num_to_slug_all[cslug] = dn2s
        search_chs_all[cslug] = lessons + others

    return num_to_slug_all, dir_num_to_slug_all, search_chs_all


def _term_search_candidates(term: str) -> list[str]:
    cands: list[str] = []
    # Main term without (...) and $...$
    main = re.sub(r"\([^)]*\)", "", term)
    main = re.sub(r"\$[^$]*\$", "", main)
    main = re.sub(r"\s+", " ", main).strip(" :—–-")
    if len(main) >= 3:
        cands.append(main)
    if "/" in main:
        for part in main.split("/"):
            p = part.strip()
            if len(p) >= 3 and p not in cands:
                cands.append(p)
    # Descriptive parenthetical aliases (3-40 chars, not all-caps acronyms or math)
    for pm in re.finditer(r"\(([^)]{3,40})\)", term):
        alias = pm.group(1).strip()
        if "$" in alias or alias.isupper() or re.match(r"^[A-Z]\d+$", alias):
            continue
        if alias not in cands:
            cands.append(alias)
    return cands


def resolve_glossary_chapters(
    unified_glossary: list[dict[str, Any]],
    mobile_glossary_extra: dict[tuple[str, str, str], dict[str, Any]],
    course_meta_map: dict[str, dict[str, Any]],
    course_chapters_map: dict[str, list[dict[str, Any]]],
    course_chapter_maps: dict[str, dict[str, str]],
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    num_to_slug_all, dir_num_to_slug_all, search_chs_all = _build_course_chapter_indices(course_chapters_map)

    # Pre-build chapter lookup structures & pre-glossary prose for embedded-glossary lessons
    ch_kind_by_key: dict[tuple[str, str], str] = {}
    pre_glossary_text: dict[str, tuple[str, str]] = {}
    chapter_map_ci: dict[str, dict[str, str]] = {}
    valid_slugs: dict[str, set[str]] = {}

    for cslug, chs in course_chapters_map.items():
        valid_slugs[cslug] = {ch["slug"] for ch in chs}
        for ch in chs:
            ch_kind_by_key[(cslug, ch["slug"])] = ch.get("chapterKind", "lesson")
        cmap = course_chapter_maps.get(cslug, {})
        chapter_map_ci[cslug] = {Path(k).name.lower(): v for k, v in cmap.items()}

        cmeta = course_meta_map[cslug]
        g_rel = cmeta["glossaryFile"]
        g_slug = cmap.get(g_rel, "")
        if g_slug and ch_kind_by_key.get((cslug, g_slug)) == "lesson":
            g_ch = next((c for c in chs if c["slug"] == g_slug), None)
            if g_ch and "_mdText" in g_ch:
                md_full = g_ch["_mdText"]
                ghdr = cmeta["glossaryHeading"].strip()
                pos = md_full.find(ghdr)
                if pos == -1:
                    pos = md_full.lower().find(ghdr.lstrip("# ").lower())
                if pos > 0:
                    pre_glossary_text[cslug] = (g_slug, md_full[:pos])

    tier_counts = {"T1_link": 0, "T1_ref": 0, "T2_bold_hdr": 0, "T2_body": 0, "T2_same_lesson": 0, "T3_null": 0}
    mobile_glossary: list[dict[str, Any]] = []

    for item in unified_glossary:
        nk = item["normKey"]
        mg_entries: list[dict[str, Any]] = []
        matching_raw_term: str | None = None
        matching_term_dim = False

        for idx_e, e in enumerate(item["entries"]):
            cslug = e["courseSlug"]
            extra = mobile_glossary_extra.get((nk, cslug, e["definition"]), {})
            raw_term = extra.get("_rawTerm", item["term"])
            raw_def = extra.get("_rawDef", e["definition"])
            md_links: list[str] = extra.get("_mdLinks", [])
            col_ref: str = extra.get("_colRef", "")
            cmeta = course_meta_map[cslug]
            c_dim = bool(cmeta.get("disableInlineMath", False))
            if matching_raw_term is None and raw_term:
                if clean_term_display(raw_term).lower() == item["term"].lower():
                    matching_raw_term = raw_term
                    matching_term_dim = c_dim
            g_rel = cmeta["glossaryFile"]
            g_dir = Path(g_rel).parent
            cmap = course_chapter_maps.get(cslug, {})
            g_slug = cmap.get(g_rel, e.get("chapterSlug", ""))
            g_is_lesson = ch_kind_by_key.get((cslug, g_slug)) == "lesson"

            resolved: str | None = None
            tier_used = "T3_null"

            # Tier 1A: Direct .md links captured from table/heading/sub-bullets
            for href in md_links:
                base_href = href.split("#", 1)[0].strip()
                if not base_href:
                    continue
                norm_rel = os.path.normpath((g_dir / base_href).as_posix()).replace("\\", "/")
                if norm_rel.startswith("./"):
                    norm_rel = norm_rel[2:]
                cand_slug = cmap.get(norm_rel) or chapter_map_ci[cslug].get(Path(base_href).name.lower())
                if cand_slug and cand_slug in valid_slugs[cslug]:
                    if cand_slug != g_slug or g_is_lesson:
                        resolved = cand_slug
                        tier_used = "T1_link"
                        break

            # Tier 1B: Structured sourceRef / colRef regex
            if resolved is None:
                n2s = num_to_slug_all[cslug]
                dn2s = dir_num_to_slug_all[cslug]
                for ref_txt in (e.get("sourceRef", ""), col_ref):
                    if not ref_txt:
                        continue
                    tm = TRACK_REF_RE.search(ref_txt)
                    if tm:
                        sub_dir = tm.group(1).lower()
                        num = int(tm.group(2))
                        cand = dn2s.get((sub_dir, num))
                        if cand:
                            resolved = cand
                            tier_used = "T1_ref"
                            break
                    sm = STD_REF_RE.search(ref_txt)
                    if sm:
                        num = int(sm.group(1) or sm.group(3))
                        cand = n2s.get(num)
                        if cand:
                            resolved = cand
                            tier_used = "T1_ref"
                            break

            # Tier 2: First non-glossary chapter mention (2A bold/heading -> 2B body -> 2C embedded-glossary pre-prose)
            if resolved is None:
                cands = _term_search_candidates(item["term"])
                s_chs = search_chs_all[cslug]
                for cand in cands:
                    esc = re.escape(cand)
                    bold_hdr_re = re.compile(
                        rf"\*\*[^*\n]{{0,20}}{esc}[^*\n]{{0,20}}\*\*|^#{{1,4}}\s+[^\n]*{esc}",
                        re.I | re.M,
                    )
                    for ch in s_chs:
                        if ch["slug"] == g_slug and g_is_lesson:
                            txt_chk = pre_glossary_text.get(cslug, ("", ""))[1]
                        else:
                            txt_chk = ch.get("_mdText", "")
                        if bold_hdr_re.search(txt_chk):
                            resolved = ch["slug"]
                            tier_used = "T2_bold_hdr"
                            break
                    if resolved is not None:
                        break

                if resolved is None:
                    for cand in cands:
                        body_re = re.compile(rf"\b{re.escape(cand)}\b", re.I)
                        for ch in s_chs:
                            if ch["slug"] == g_slug and g_is_lesson:
                                continue
                            if body_re.search(ch.get("_mdText", "")):
                                resolved = ch["slug"]
                                tier_used = "T2_body"
                                break
                        if resolved is not None:
                            break

                if resolved is None and cslug in pre_glossary_text:
                    pg_slug, pg_txt = pre_glossary_text[cslug]
                    for cand in cands:
                        if re.search(rf"\b{re.escape(cand)}\b", pg_txt, re.I):
                            resolved = pg_slug
                            tier_used = "T2_same_lesson"
                            break

            tier_counts[tier_used] += 1
            clean_def = clean_display_text(raw_def, disable_inline_math=c_dim) or e["definition"]
            mg_entries.append({
                "courseSlug": cslug,
                "courseTitle": e["courseTitle"],
                "pillar": e["pillar"],
                "definition": clean_def,
                "sourceRef": e["sourceRef"],
                "introducedChapterSlug": resolved,
            })

        display_term = item["term"]
        if matching_raw_term and "$" in matching_raw_term and "_" in matching_raw_term:
            display_term = (
                clean_display_text(matching_raw_term, disable_inline_math=matching_term_dim).rstrip(":—–- ")
                or display_term
            )

        mobile_glossary.append({
            "id": item["id"],
            "term": display_term,
            "normKey": nk,
            "courses": list(item["courses"]),
            "pillars": list(item["pillars"]),
            "isBridge": bool(item["isBridge"]),
            "entries": mg_entries,
        })

    return mobile_glossary, tier_counts


_PROMPT_LIST_OR_TABLE_RE = re.compile(r"^(?:(?:[-*+]|\d+[.)])\s+|\|)")


def extract_preceding_prompt_v2(txt: str, anchor_pos: int, prev_details_end: int) -> str:
    """Extract the clean question/challenge prompt immediately preceding a single-Q&A <details> block."""
    seg = txt[prev_details_end:anchor_pos]
    lines = seg.splitlines()
    # Trim trailing blank lines
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines:
        return ""

    ends_in_bq = lines[-1].strip().startswith(">")
    collected: list[str] = []
    non_blank_norm: list[str] = []
    total_chars = 0

    def _has_nearby_prompt_anchor(above_idx: int, cur_chars: int) -> bool:
        """Check if a matching prompt heading or **Question/Challenge** lead sits above within budget."""
        extra_chars = 0
        for k in range(above_idx, -1, -1):
            st_k = lines[k].strip()
            if ends_in_bq and st_k and not st_k.startswith(">"):
                return False
            if CARD_HR_RE.match(st_k):
                return False
            if re.match(r"^(?:>\s*)?\[!(?:NOTE|TIP|WARNING|IMPORTANT|CAUTION)\]", st_k, re.I):
                return False
            norm_k = st_k.lstrip("> ").strip()
            hm_k = CARD_HEADING_RE.match(norm_k)
            if hm_k:
                return bool(PROMPT_HDR_KEEP_RE.search(hm_k.group(2)))
            if PROMPT_LEAD_RE.match(norm_k):
                return True
            if st_k:
                extra_chars += len(st_k) + 1
                if cur_chars + extra_chars > 1400:
                    return False
        return False

    for idx in range(len(lines) - 1, -1, -1):
        ln = lines[idx]
        st = ln.strip()
        if ends_in_bq and st and not st.startswith(">"):
            break
        if CARD_HR_RE.match(st):
            break
        if re.match(r"^(?:>\s*)?\[!(?:NOTE|TIP|WARNING|IMPORTANT|CAUTION)\]", st, re.I):
            break
        norm_st = st.lstrip("> ").strip()
        hm = CARD_HEADING_RE.match(norm_st)
        if hm:
            if PROMPT_HDR_KEEP_RE.search(hm.group(2)):
                collected.append(ln)
            break
        if not st:
            only_opts_or_tables = bool(non_blank_norm) and all(
                _PROMPT_LIST_OR_TABLE_RE.match(x) for x in non_blank_norm
            )
            top_is_opt_or_table = bool(non_blank_norm) and bool(
                _PROMPT_LIST_OR_TABLE_RE.match(non_blank_norm[-1])
            )
            if (
                total_chars >= 350
                and not only_opts_or_tables
                and not top_is_opt_or_table
                and not _has_nearby_prompt_anchor(idx - 1, total_chars)
            ):
                break
            collected.append(ln)
            continue
        collected.append(ln)
        non_blank_norm.append(norm_st)
        total_chars += len(st) + 1
        if PROMPT_LEAD_RE.match(norm_st):
            break
        only_opts_or_tables = all(_PROMPT_LIST_OR_TABLE_RE.match(x) for x in non_blank_norm)
        hard_cap = 1400 if (only_opts_or_tables or _has_nearby_prompt_anchor(idx - 1, total_chars)) else 900
        if total_chars >= hard_cap:
            break

    collected.reverse()
    return "\n".join(collected).strip()


def _find_micro_card_by_offset(cards: list[dict[str, Any]], pos: int, fallback_snippet: str = "") -> str | None:
    for c in cards:
        for s_pos, e_pos in c.get("_charSpans", []):
            if s_pos <= pos <= e_pos:
                return c["id"]
    if fallback_snippet:
        needle = fallback_snippet[:60].lower()
        for c in cards:
            if needle in c["plainText"].lower() or needle in c.get("_rawMd", "").lower():
                return c["id"]
    return None


def _find_micro_card_for_term(cards: list[dict[str, Any]], term: str) -> str | None:
    cands = _term_search_candidates(term)
    for cand in cands:
        pat = re.compile(rf"\b{re.escape(cand)}\b", re.I)
        for c in cards:
            if pat.search(c["plainText"]):
                return c["id"]
    return None


def _safe_tts(raw: str, fallback: str, disable_inline_math: bool = False, max_chars: int = 0) -> str:
    txt = clean_for_tts(raw, disable_inline_math=disable_inline_math)
    if not txt:
        txt = clean_for_tts(fallback, disable_inline_math=disable_inline_math)
    if not txt:
        txt = re.sub(r"[\\{}]", " ", fallback).strip()
        txt = re.sub(r"\s+", " ", txt)
    if max_chars and len(txt) > max_chars:
        txt = truncate_clean(txt, max_chars, disable_inline_math=True)
    return txt


def _alloc_sc_id(cslug: str, ch_slug: str, front: str, back: str, seen_ids: set[str]) -> str:
    prefix = f"sc:{cslug}:{ch_slug}:"
    cid = f"{prefix}{sha12(front)}"
    if cid not in seen_ids:
        return cid
    cid = f"{prefix}{sha12(f'{front}|{back}')}"
    if cid not in seen_ids:
        return cid
    n = 2
    while True:
        cand = f"{prefix}{sha12(f'{front}|{back}#{n}')}"
        if cand not in seen_ids:
            return cand
        n += 1


def build_mobile_flashcards(
    mobile_glossary: list[dict[str, Any]],
    unified_glossary: list[dict[str, Any]],
    mobile_glossary_extra: dict[tuple[str, str, str], dict[str, Any]],
    course_meta_map: dict[str, dict[str, Any]],
    course_chapters_map: dict[str, list[dict[str, Any]]],
    chapter_cards_map: dict[tuple[str, str], list[dict[str, Any]]],
    repo_root: Path = REPO_ROOT,
) -> list[dict[str, Any]]:
    cards_out: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    num_to_slug_all, _dn2s, _schs = _build_course_chapter_indices(course_chapters_map)
    course_dim = {slug: bool(meta.get("disableInlineMath", False)) for slug, meta in course_meta_map.items()}

    # Build lookup of per-course glossary normKeys for takeaway deduplication
    course_gloss_nks: set[tuple[str, str]] = set()
    for item in unified_glossary:
        for e in item["entries"]:
            course_gloss_nks.add((e["courseSlug"], item["normKey"]))

    # Map original web definitions for extra lookup
    web_def_lookup: dict[tuple[str, str, int], str] = {}
    for item in unified_glossary:
        for idx_e, e in enumerate(item["entries"]):
            web_def_lookup[(item["normKey"], e["courseSlug"], idx_e)] = e["definition"]

    def _emit_card(card: dict[str, Any]) -> None:
        if card["id"] in seen_ids:
            return
        seen_ids.add(card["id"])
        cards_out.append(card)

    # Family 1: Unified Glossary Cards (gl:<item['id']>)
    for item in mobile_glossary:
        nk = item["normKey"]
        entries = item["entries"]
        e0 = entries[0]
        raw_def_list: list[tuple[dict[str, Any], str, str]] = []
        for idx_e, e in enumerate(entries[:3]):
            orig_def = web_def_lookup.get((nk, e["courseSlug"], idx_e), e["definition"])
            extra = mobile_glossary_extra.get((nk, e["courseSlug"], orig_def), {})
            raw_def_list.append((e, extra.get("_rawTerm", item["term"]), extra.get("_rawDef", e["definition"])))

        primary_dim = course_dim.get(e0["courseSlug"], False)
        front = item["term"]
        if len(entries) == 1:
            back = entries[0]["definition"]
            back_tts = _safe_tts(raw_def_list[0][2], back, disable_inline_math=primary_dim)
        else:
            back = "\n\n".join(f"[{e['courseTitle']}] {e['definition']}" for e in entries[:3])
            tts_parts = [
                f"{e['courseTitle']}: {_safe_tts(rdef, e['definition'], disable_inline_math=course_dim.get(e['courseSlug'], False))}"
                for e, _rt, rdef in raw_def_list
            ]
            back_tts = " ".join(tts_parts)
        front_dim = all(course_dim.get(e["courseSlug"], False) for e in entries)
        front_tts = _safe_tts(front, front, disable_inline_math=front_dim)

        linked: list[dict[str, str]] = []
        seen_lc: set[tuple[str, str]] = set()
        for e in entries:
            ch_slug = e.get("introducedChapterSlug")
            if ch_slug:
                pair = (e["courseSlug"], ch_slug)
                if pair not in seen_lc:
                    seen_lc.add(pair)
                    linked.append({"courseSlug": e["courseSlug"], "chapterSlug": ch_slug})

        if linked:
            unlock_scope = "chapter"
            first_lc = linked[0]
            ch_cards = chapter_cards_map.get((first_lc["courseSlug"], first_lc["chapterSlug"]), [])
            micro_card_id = _find_micro_card_for_term(ch_cards, front)
        else:
            unlock_scope = "course_started"
            micro_card_id = None

        _emit_card({
            "id": f"gl:{item['id']}",
            "kind": "glossary",
            "front": front,
            "back": back,
            "frontTts": front_tts,
            "backTts": back_tts,
            "pillar": item["pillars"][0],
            "courses": list(item["courses"]),
            "linkedChapters": linked,
            "microCardId": micro_card_id,
            "unlockScope": unlock_scope,
            "isBridge": bool(item["isBridge"]),
            "hint": "Cross-domain bridge concept" if item["isBridge"] else e0["courseTitle"],
        })

    # Family 2 & 3: Neuroscience quizzes.json (48 MCQs + 48 flashcards[])
    neuro_meta = course_meta_map.get("neuroscience")
    neuro_n2s = num_to_slug_all.get("neuroscience", {})
    neuro_quiz_path = (
        repo_root / neuro_meta["contentDir"] / neuro_meta["quizFile"]
        if neuro_meta and neuro_meta.get("quizFile")
        else None
    )
    if neuro_meta and neuro_quiz_path and neuro_quiz_path.is_file():
        nq = json.loads(neuro_quiz_path.read_text(encoding="utf-8"))
        for ch in nq.get("chapters", []):
            part = ch.get("part")
            ch_slug = neuro_n2s.get(int(part)) if isinstance(part, int) or (isinstance(part, str) and part.isdigit()) else None
            linked = [{"courseSlug": "neuroscience", "chapterSlug": ch_slug}] if ch_slug else []
            for q in ch.get("questions", []):
                qtext = q.get("question", "").strip()
                opts = q.get("options", [])
                ans_idx = q.get("answerIndex")
                if ans_idx is None:
                    ans_idx = q.get("correctIndex")
                exp = q.get("explanation", "").strip()
                if qtext and opts and isinstance(ans_idx, int) and 0 <= ans_idx < len(opts):
                    back = f"Answer: {opts[ans_idx]}" + (f"\n\n{exp}" if exp else "")
                    back_tts_raw = f"Answer: {opts[ans_idx]}. {exp}" if exp else f"Answer: {opts[ans_idx]}"
                    cid = f"qz:neuroscience:{sha12(f'{part}|{qtext}')}"
                    _emit_card({
                        "id": cid,
                        "kind": "quiz",
                        "front": qtext,
                        "back": back,
                        "frontTts": _safe_tts(qtext, qtext),
                        "backTts": _safe_tts(back_tts_raw, back),
                        "pillar": neuro_meta["pillar"],
                        "courses": ["neuroscience"],
                        "linkedChapters": linked,
                        "microCardId": None,
                        "unlockScope": "chapter" if linked else "course_started",
                        "isBridge": False,
                        "hint": f"Neuroscience Part {part}",
                    })

        for fc in nq.get("flashcards", []):
            term = (fc.get("term") or fc.get("front") or fc.get("question") or "").strip()
            simple = (fc.get("simple") or "").strip()
            detail = (fc.get("detail") or "").strip()
            if simple and detail:
                back = f"{simple}\n\n{detail}"
                back_tts_raw = f"{simple} {detail}"
            else:
                back = (simple or detail or fc.get("back") or fc.get("answer") or "").strip()
                back_tts_raw = back
            part = fc.get("part")
            ch_slug = neuro_n2s.get(int(part)) if isinstance(part, int) or (isinstance(part, str) and part.isdigit()) else None
            linked = [{"courseSlug": "neuroscience", "chapterSlug": ch_slug}] if ch_slug else []
            if term and back:
                cid = f"qz:neuroscience:fc:{sha12(f'{part}|{term}')}"
                cat = (fc.get("category") or "Concept Card").strip()
                _emit_card({
                    "id": cid,
                    "kind": "quiz",
                    "front": term,
                    "back": back,
                    "frontTts": _safe_tts(term, term),
                    "backTts": _safe_tts(back_tts_raw, back),
                    "pillar": neuro_meta["pillar"],
                    "courses": ["neuroscience"],
                    "linkedChapters": linked,
                    "microCardId": None,
                    "unlockScope": "chapter" if linked else "course_started",
                    "isBridge": False,
                    "hint": f"Neuroscience · {cat}",
                })

    # Family 4A: Curated 3 Challenge Files (preserve 46/46 mastery challenges)
    curated_sources = [
        ("game-theory", "09-math-toolkit-glossary-and-challenges.md", r"^###\s+Challenge\s+\d+.*$"),
        ("systems-dynamics", "12-master-cheat-sheet-and-quiz.md", r"^\*\*Question\s+\d+.*$"),
        ("institutional-history", "08_master_glossary_timeline_and_quizzes.md", r"^\*\*Question\s+\d+.*$"),
    ]
    curated_keys: set[tuple[str, str]] = set()
    ref_in_curated_re = re.compile(r"\b(?:Level|Module|Part)\s*0*(\d+)\b", re.I)

    for cslug, rel_file, q_pat in curated_sources:
        cmeta = course_meta_map.get(cslug)
        if not cmeta:
            continue
        ch_obj = next((c for c in course_chapters_map.get(cslug, []) if c["relPath"] == rel_file), None)
        if not ch_obj:
            continue
        ch_slug = ch_obj["slug"]
        curated_keys.add((cslug, ch_slug))
        txt = ch_obj.get("_mdText", "")
        dim = course_dim.get(cslug, False)
        ch_cards = chapter_cards_map.get((cslug, ch_slug), [])
        n2s = num_to_slug_all.get(cslug, {})

        for dm in re.finditer(r"<details[^>]*>\s*<summary[^>]*>[\s\S]*?</summary>([\s\S]*?)</details>", txt, re.I):
            before = txt[: dm.start()]
            q_matches = list(re.finditer(q_pat, before, re.M))
            if not q_matches:
                continue
            q_start = q_matches[-1].start()
            prompt_raw = before[q_start:].strip()
            ans_raw = dm.group(1).strip()
            front = truncate_clean(clean_display_text(prompt_raw, disable_inline_math=dim), 1400, disable_inline_math=dim)
            back = truncate_clean(clean_display_text(ans_raw, disable_inline_math=dim), 850, disable_inline_math=dim)
            if not front or not back:
                continue

            linked: list[dict[str, str]] = []
            seen_lc: set[tuple[str, str]] = set()
            ref_m = ref_in_curated_re.search(prompt_raw + "\n" + ans_raw)
            if ref_m:
                ref_slug = n2s.get(int(ref_m.group(1)))
                if ref_slug and ref_slug != ch_slug:
                    seen_lc.add((cslug, ref_slug))
                    linked.append({"courseSlug": cslug, "chapterSlug": ref_slug})
            if (cslug, ch_slug) not in seen_lc:
                linked.append({"courseSlug": cslug, "chapterSlug": ch_slug})

            cid = _alloc_sc_id(cslug, ch_slug, front, back, seen_ids)
            mc_id = _find_micro_card_by_offset(ch_cards, dm.start(), front)
            _emit_card({
                "id": cid,
                "kind": "selfcheck",
                "front": front,
                "back": back,
                "frontTts": _safe_tts(prompt_raw, front, disable_inline_math=dim, max_chars=1450),
                "backTts": _safe_tts(ans_raw, back, disable_inline_math=dim, max_chars=950),
                "pillar": cmeta["pillar"],
                "courses": [cslug],
                "linkedChapters": linked,
                "microCardId": mc_id,
                "unlockScope": "chapter",
                "isBridge": False,
                "hint": f"{cmeta['shortTitle']} Mastery Challenge",
            })

    # Family 4B: General Single-Q&A <details> Scanner across all other chapters
    details_re = re.compile(r"<details[^>]*>\s*<summary[^>]*>([\s\S]*?)</summary>([\s\S]*?)</details>", re.I)
    for cslug, chs in course_chapters_map.items():
        cmeta = course_meta_map[cslug]
        dim = course_dim.get(cslug, False)
        for ch in chs:
            ch_slug = ch["slug"]
            if (cslug, ch_slug) in curated_keys:
                continue
            txt = ch.get("_mdText", "")
            if "<details" not in txt.lower():
                continue
            ch_cards = chapter_cards_map.get((cslug, ch_slug), [])
            matches = list(details_re.finditer(txt))
            for idx_m, dm in enumerate(matches):
                sum_clean = strip_md_inline(html.unescape(re.sub(r"<[^>]+>", "", dm.group(1)))).strip()
                if not SINGLE_QA_SUMMARY_RE.match(sum_clean):
                    continue
                ans_raw = dm.group(2).strip()
                if len(ans_raw) > 1800:
                    continue
                numbered_lines = len(re.findall(r"(?m)^\s*\d+[.)]\s+", ans_raw))
                if numbered_lines >= 4 and len(ans_raw) > 900:
                    continue

                # Preceding-Hint skip: walk backward past immediately adjacent Hint <details>
                anchor_pos = dm.start()
                j = idx_m - 1
                while j >= 0:
                    prev_m = matches[j]
                    prev_sum = strip_md_inline(html.unescape(re.sub(r"<[^>]+>", "", prev_m.group(1)))).strip()
                    between = txt[prev_m.end() : anchor_pos].strip()
                    if HINT_SUMMARY_RE.match(prev_sum) and len(between) <= 60:
                        anchor_pos = prev_m.start()
                        j -= 1
                    else:
                        break
                prev_non_hint_end = matches[j].end() if j >= 0 else 0

                prompt_raw = extract_preceding_prompt_v2(txt, anchor_pos, prev_non_hint_end)
                if not prompt_raw or "```mermaid" in prompt_raw.lower():
                    continue
                front = truncate_clean(clean_display_text(prompt_raw, disable_inline_math=dim), 1400, disable_inline_math=dim)
                back = truncate_clean(clean_display_text(ans_raw, disable_inline_math=dim), 850, disable_inline_math=dim)
                if len(front) < 20 or len(back) < 15:
                    continue

                cid = _alloc_sc_id(cslug, ch_slug, front, back, seen_ids)
                mc_id = _find_micro_card_by_offset(ch_cards, dm.start(), front)
                _emit_card({
                    "id": cid,
                    "kind": "selfcheck",
                    "front": front,
                    "back": back,
                    "frontTts": _safe_tts(prompt_raw, front, disable_inline_math=dim, max_chars=1450),
                    "backTts": _safe_tts(ans_raw, back, disable_inline_math=dim, max_chars=950),
                    "pillar": cmeta["pillar"],
                    "courses": [cslug],
                    "linkedChapters": [{"courseSlug": cslug, "chapterSlug": ch_slug}],
                    "microCardId": mc_id,
                    "unlockScope": "chapter",
                    "isBridge": False,
                    "hint": f"{cmeta['shortTitle']} Self-Check",
                })

    # Family 5: Summary / Takeaway Bold-Lead Bullets (tk:<course>:<ch>:<sha12>)
    tk_bullet_re = re.compile(r"^(?:[-*]|\d+\.)\s+\*\*(.+?)\*\*\s*([:—–-])?\s*(.*)$")
    ineligible_slug_tokens = ("glossary", "cheatsheet", "cheat-sheet", "workbook", "roadmap", "start-here", "readme")

    for cslug, chs in course_chapters_map.items():
        cmeta = course_meta_map[cslug]
        dim = course_dim.get(cslug, False)
        seen_tk_nks: set[str] = set()

        for ch in chs:
            ch_slug = ch["slug"]
            low_slug = ch_slug.lower()
            if any(tok in low_slug for tok in ineligible_slug_tokens):
                continue
            txt = ch.get("_mdText", "")
            ch_cards = chapter_cards_map.get((cslug, ch_slug), [])
            raw_lines = txt.splitlines(keepends=True)

            in_code = False
            in_tk_lvl = 0
            offset = 0
            for rl in raw_lines:
                line_start = offset
                offset += len(rl)
                ln = rl.rstrip("\r\n")
                st = ln.strip()
                if re.match(r"^[ \t]{0,3}(?:`{3,}|~{3,})", ln):
                    in_code = not in_code
                    continue
                if in_code:
                    continue

                hm = CARD_HEADING_RE.match(st)
                if hm:
                    lvl = len(hm.group(1))
                    if TAKEAWAY_HDR_RE.match(st):
                        in_tk_lvl = lvl
                    elif in_tk_lvl and lvl <= in_tk_lvl:
                        in_tk_lvl = 0
                    continue

                if not in_tk_lvl:
                    continue

                bm = tk_bullet_re.match(st)
                if not bm:
                    continue
                raw_front = bm.group(1).strip()
                had_sep = bool(bm.group(2))
                raw_back = bm.group(3).strip()
                front = clean_display_text(raw_front, disable_inline_math=dim).rstrip(":—–- ")
                back = clean_display_text(raw_back, disable_inline_math=dim)
                if back.startswith("="):
                    back = back.lstrip("= ").strip()
                    if back:
                        back = back[0].upper() + back[1:]
                if raw_back.startswith("="):
                    raw_back = raw_back.lstrip("= ").strip()
                if not (4 <= len(front) <= 120) or len(back) < 20:
                    continue

                nk = normalize_term_key(raw_front)
                if not nk or (cslug, nk) in course_gloss_nks or nk in seen_tk_nks:
                    continue
                seen_tk_nks.add(nk)

                raw_back_tts = raw_back
                needs_prepend = bool(back) and (
                    bool(CONTINUATION_VERB_RE.match(back))
                    or (
                        not had_sep
                        and not raw_front.rstrip().endswith((":", "—", "–", "-"))
                        and (back[0].islower() or back.startswith(", "))
                    )
                )
                if needs_prepend:
                    joiner = "" if back.startswith(", ") else " "
                    back = f"{front}{joiner}{back}"
                    raw_back_tts = f"{raw_front.rstrip(':—–- ')}{joiner}{raw_back}"

                cid = f"tk:{cslug}:{ch_slug}:{sha12(front)}"
                mc_id = _find_micro_card_by_offset(ch_cards, line_start, front)
                _emit_card({
                    "id": cid,
                    "kind": "takeaway",
                    "front": front,
                    "back": back,
                    "frontTts": _safe_tts(raw_front.rstrip(":—–- "), front, disable_inline_math=dim),
                    "backTts": _safe_tts(raw_back_tts, back, disable_inline_math=dim),
                    "pillar": cmeta["pillar"],
                    "courses": [cslug],
                    "linkedChapters": [{"courseSlug": cslug, "chapterSlug": ch_slug}],
                    "microCardId": mc_id,
                    "unlockScope": "micro_card" if mc_id is not None else "chapter",
                    "isBridge": False,
                    "hint": f"{cmeta['shortTitle']} Key Takeaway",
                })

    return cards_out


# ---------------------------------------------------------------------------
# Mobile Export Pipeline: F3 Deterministic Bundle Emitter & Manifest Builder
# ---------------------------------------------------------------------------

LAB_IGNORED_NAMES = {".DS_Store", "Thumbs.db", "__pycache__"}
LAB_IGNORED_SUFFIXES = {".pyc", ".pyo"}


def write_json_deterministic(path: Path, obj: Any, *, pretty: bool = False) -> tuple[str, int]:
    if pretty:
        raw = (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    else:
        raw = (json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n").encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest(), len(raw)


def enumerate_lab_files(repo_root: Path = REPO_ROOT) -> list[tuple[str, Path]]:
    labs_root = repo_root / "labs"
    if not labs_root.is_dir():
        return []
    found: list[tuple[str, Path]] = []
    for root, dirs, files in os.walk(labs_root):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d not in LAB_IGNORED_NAMES)
        for fname in sorted(files):
            if fname.startswith(".") or fname in LAB_IGNORED_NAMES:
                continue
            fp = Path(root) / fname
            if fp.suffix.lower() in LAB_IGNORED_SUFFIXES or not fp.is_file():
                continue
            rel_posix = fp.relative_to(repo_root).as_posix()
            found.append((rel_posix, fp))
    found.sort(key=lambda x: x[0])
    return found


def compute_manifest_content_hash(files_map: dict[str, dict[str, Any]]) -> str:
    lines = "".join(f"{k}:{files_map[k]['sha256']}\n" for k in sorted(files_map))
    return hashlib.sha256(lines.encode("utf-8")).hexdigest()


def build_mobile_bridges(
    graph_data: dict[str, Any],
    course_meta_map: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    enriched: list[dict[str, Any]] = []
    for br in graph_data["bridges"]:
        links_out = []
        for lk in br["links"]:
            cslug = lk["courseSlug"]
            cmeta = course_meta_map[cslug]
            links_out.append({
                "courseSlug": cslug,
                "courseTitle": cmeta["shortTitle"],
                "pillar": cmeta["pillar"],
                "chapterSlug": lk["chapterSlug"],
                "chapterTitle": lk["chapterTitle"],
            })
        enriched.append({
            "id": br["id"],
            "title": br["title"],
            "summary": br["summary"],
            "courses": list(br["courses"]),
            "links": links_out,
        })
    return {"bridges": enriched}


def build_mobile_exports(
    manifest: dict[str, Any],
    course_meta_map: dict[str, dict[str, Any]],
    course_chapters_map: dict[str, list[dict[str, Any]]],
    course_chapter_maps: dict[str, dict[str, str]],
    unified_glossary: list[dict[str, Any]],
    mobile_glossary_extra: dict[tuple[str, str, str], dict[str, Any]],
    graph_data: dict[str, Any],
    output_dir: Path = SITE_MOBILE_DIR,
    repo_root: Path = REPO_ROOT,
) -> dict[str, Any]:
    courses_out_dir = output_dir / "courses"
    output_dir.mkdir(parents=True, exist_ok=True)
    courses_out_dir.mkdir(parents=True, exist_ok=True)

    # Prune any stale root JSON files and stale course bundles before writing active outputs
    active_root_files = {"manifest.json", "catalog.json", "glossary.json", "flashcards.json", "bridges.json"}
    for existing in output_dir.glob("*.json"):
        if existing.name not in active_root_files:
            existing.unlink()
    active_course_files = {f"{c['slug']}.json" for c in manifest["courses"]}
    for existing in courses_out_dir.glob("*.json"):
        if existing.name not in active_course_files:
            existing.unlink()

    files_map: dict[str, dict[str, Any]] = {}
    chapter_cards_map: dict[tuple[str, str], list[dict[str, Any]]] = {}
    mobile_catalog_courses: list[dict[str, Any]] = []
    total_micro_cards = 0

    # 1. Chunk all 335 chapters & emit 25 DEDUP courses/<slug>.json bundles
    # Note: chapter.index is 1-based (matching site/data/catalog.js), card.order is 0-based (matching :c0).
    for course in manifest["courses"]:
        cslug = course["slug"]
        cmap = course_chapter_maps[cslug]
        chs = course_chapters_map[cslug]
        bundle_chapters: list[dict[str, Any]] = []
        catalog_chapters: list[dict[str, Any]] = []

        for ch in chs:
            cards_with_meta, composed_toc = chunk_chapter_markdown(
                course,
                ch["relPath"],
                ch["slug"],
                ch["title"],
                ch["chapterKind"],
                ch["_mdText"],
                cmap,
                clean_for_tts,
            )
            if composed_toc != ch["toc"]:
                raise RuntimeError(f"TOC mismatch between full chapter and composed cards in {cslug}/{ch['slug']}")
            chapter_cards_map[(cslug, ch["slug"])] = cards_with_meta
            total_micro_cards += len(cards_with_meta)

            clean_cards = [
                {
                    "id": c["id"],
                    "order": c["order"],
                    "title": c["title"],
                    "headingId": c["headingId"],
                    "cardKind": c["cardKind"],
                    "wordCount": c["wordCount"],
                    "estSeconds": c["estSeconds"],
                    "hasMath": c["hasMath"],
                    "hasMermaid": c["hasMermaid"],
                    "html": c["html"],
                    "plainText": c["plainText"],
                    "ttsText": c["ttsText"],
                }
                for c in cards_with_meta
            ]
            ch_has_math = any(c["hasMath"] for c in clean_cards)
            ch_has_mermaid = any(c["hasMermaid"] for c in clean_cards)

            bundle_chapters.append({
                "index": ch["index"],
                "slug": ch["slug"],
                "section": ch.get("section", ""),
                "title": ch["title"],
                "summary": ch["summary"],
                "chapterKind": ch["chapterKind"],
                "wordCount": ch["wordCount"],
                "readMinutes": ch["readMinutes"],
                "toc": ch["toc"],
                "relatedChapters": ch.get("relatedChapters", []),
                "cards": clean_cards,
            })
            catalog_chapters.append({
                "index": ch["index"],
                "slug": ch["slug"],
                "section": ch.get("section", ""),
                "title": ch["title"],
                "summary": ch["summary"],
                "chapterKind": ch["chapterKind"],
                "wordCount": ch["wordCount"],
                "readMinutes": ch["readMinutes"],
                "cardCount": len(clean_cards),
                "hasMath": ch_has_math,
                "hasMermaid": ch_has_mermaid,
            })

        course_payload = {
            "slug": cslug,
            "pillar": course["pillar"],
            "title": course["title"],
            "shortTitle": course["shortTitle"],
            "chapters": bundle_chapters,
        }
        rel_key = f"courses/{cslug}.json"
        digest, nbytes = write_json_deterministic(courses_out_dir / f"{cslug}.json", course_payload)
        files_map[rel_key] = {
            "sha256": digest,
            "bytes": nbytes,
            "kind": "course",
            "courseSlug": cslug,
        }

        mobile_catalog_courses.append({
            "slug": cslug,
            "pillar": course["pillar"],
            "title": course["title"],
            "shortTitle": course["shortTitle"],
            "tagline": course["tagline"],
            "labTitle": course["labTitle"],
            "labDescription": course["labDescription"],
            "labType": course["labType"],
            "labUrl": f"labs/{cslug}/index.html",
            "prerequisites": list(course["prerequisites"]),
            "wordCount": sum(x["wordCount"] for x in chs),
            "readMinutes": sum(x["readMinutes"] for x in chs),
            "chapterCount": len(chs),
            "cardCount": sum(x["cardCount"] for x in catalog_chapters),
            "chapters": catalog_chapters,
        })

    # 2. Emit catalog.json
    mobile_catalog = {
        "site": manifest["site"],
        "pillars": manifest["pillars"],
        "courses": mobile_catalog_courses,
        "learningPaths": manifest["learningPaths"],
    }
    digest, nbytes = write_json_deterministic(output_dir / "catalog.json", mobile_catalog)
    files_map["catalog.json"] = {"sha256": digest, "bytes": nbytes, "kind": "catalog"}

    # 3. Resolve glossary chapters (3-tier) & emit glossary.json
    mobile_glossary, tier_counts = resolve_glossary_chapters(
        unified_glossary,
        mobile_glossary_extra,
        course_meta_map,
        course_chapters_map,
        course_chapter_maps,
    )
    digest, nbytes = write_json_deterministic(output_dir / "glossary.json", mobile_glossary)
    files_map["glossary.json"] = {"sha256": digest, "bytes": nbytes, "kind": "glossary"}

    # 4. Build stable content-hashed flashcards & emit flashcards.json
    mobile_flashcards = build_mobile_flashcards(
        mobile_glossary,
        unified_glossary,
        mobile_glossary_extra,
        course_meta_map,
        course_chapters_map,
        chapter_cards_map,
        repo_root=repo_root,
    )
    digest, nbytes = write_json_deterministic(output_dir / "flashcards.json", mobile_flashcards)
    files_map["flashcards.json"] = {"sha256": digest, "bytes": nbytes, "kind": "flashcards"}

    # 5. Enrich bridges (fresh copy) & emit bridges.json
    mobile_bridges = build_mobile_bridges(graph_data, course_meta_map)
    digest, nbytes = write_json_deterministic(output_dir / "bridges.json", mobile_bridges)
    files_map["bridges.json"] = {"sha256": digest, "bytes": nbytes, "kind": "bridges"}

    # 6. Hash all deterministic labs/ files
    lab_files = enumerate_lab_files(repo_root)
    for rel_posix, fp in lab_files:
        raw_lab = fp.read_bytes()
        files_map[rel_posix] = {
            "sha256": hashlib.sha256(raw_lab).hexdigest(),
            "bytes": len(raw_lab),
            "kind": "lab",
            "sourcePath": rel_posix,
        }

    # 7. Assemble deterministic manifest.json (ZERO wall-clock timestamps)
    sorted_files = dict(sorted(files_map.items()))
    content_hash = compute_manifest_content_hash(sorted_files)
    total_chapters = sum(len(chs) for chs in course_chapters_map.values())
    mobile_manifest = {
        "schemaVersion": 1,
        "repoVersion": manifest["site"]["version"],
        "contentHash": content_hash,
        "stats": {
            "pillars": len(manifest["pillars"]),
            "courses": len(manifest["courses"]),
            "chapters": total_chapters,
            "microCards": total_micro_cards,
            "flashcards": len(mobile_flashcards),
            "glossaryTerms": len(mobile_glossary),
            "bridges": len(mobile_bridges["bridges"]),
            "labs": len(manifest["courses"]),
            "labFiles": len(lab_files),
        },
        "files": sorted_files,
    }
    write_json_deterministic(output_dir / "manifest.json", mobile_manifest, pretty=True)
    return {
        "manifest": mobile_manifest,
        "glossaryTiers": tier_counts,
    }


# ---------------------------------------------------------------------------
# Main Build Pipeline
# ---------------------------------------------------------------------------

def build() -> dict[str, Any]:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    SITE_DATA_DIR.mkdir(parents=True, exist_ok=True)
    COURSES_DATA_DIR.mkdir(parents=True, exist_ok=True)

    course_meta_map: dict[str, dict[str, Any]] = {c["slug"]: c for c in manifest["courses"]}
    course_chapters_map: dict[str, list[dict[str, Any]]] = {}
    course_chapter_maps: dict[str, dict[str, str]] = {}
    all_chapters: list[dict[str, Any]] = []
    raw_glossary_entries: list[dict[str, Any]] = []
    per_course_gloss_counts: dict[str, int] = {}

    total_words = 0

    for course in manifest["courses"]:
        slug = course["slug"]
        content_dir = REPO_ROOT / course["contentDir"]
        chapter_order = course["chapterOrder"]

        # Map relative path -> unique chapter slug
        chapter_map: dict[str, str] = {}
        used_ch_slugs: set[str] = set()
        for rel in chapter_order:
            cs = chapter_slug_from_rel(rel)
            if cs in used_ch_slugs:
                i = 2
                while f"{cs}-{i}" in used_ch_slugs:
                    i += 1
                cs = f"{cs}-{i}"
            used_ch_slugs.add(cs)
            chapter_map[rel] = cs
        course_chapter_maps[slug] = chapter_map

        parent_dirs = {Path(rel).parent.as_posix() for rel in chapter_order}
        use_sections = len(parent_dirs) >= 2

        def humanize_section(rel_str: str) -> str:
            if not use_sections:
                return ""
            pdir = Path(rel_str).parent.as_posix()
            if pdir in ("", "."):
                return "Overview"
            if pdir == "chapters":
                return "Core Chapters"
            if pdir == "units":
                return "Core Units"
            if pdir == "reference":
                return "Reference & Toolkits"
            m_part = re.match(r"^part(\d+)[-_](.+)$", pdir, re.I)
            if m_part:
                return f"Part {m_part.group(1)} · {m_part.group(2).replace('-', ' ').title()}"
            m_num = re.match(r"^(\d+)[-_](.+)$", pdir)
            if m_num:
                return f"{m_num.group(1)} · {m_num.group(2).replace('-', ' ').title()}"
            return pdir.replace("-", " ").replace("_", " ").title()

        compiled_chapters: list[dict[str, Any]] = []
        for idx, rel in enumerate(chapter_order):
            md_path = content_dir / rel
            if not md_path.is_file():
                raise FileNotFoundError(f"Missing chapter file: {md_path}")
            md_text = md_path.read_text(encoding="utf-8")
            ch_slug = chapter_map[rel]
            title, summary = extract_title_and_summary(md_text, fallback=ch_slug.replace("-", " ").title())
            words = len(md_text.split())
            total_words += words
            read_mins = max(2, round(words / 210))

            compiler = MarkdownCompiler(
                slug,
                rel,
                chapter_map,
                content_dir=course["contentDir"],
                disable_inline_math=bool(course.get("disableInlineMath", False)),
            )
            ch_html, toc = compiler.compile(md_text)
            plain_text = strip_md_inline(md_text)

            ch_obj = {
                "index": idx + 1,
                "slug": ch_slug,
                "relPath": rel,
                "section": humanize_section(rel),
                "courseSlug": slug,
                "pillar": course["pillar"],
                "title": title,
                "summary": summary,
                "chapterKind": classify_chapter_kind(rel, title, is_glossary_file=(rel == course["glossaryFile"])),
                "wordCount": words,
                "readMinutes": read_mins,
                "toc": toc,
                "headingTexts": [t["text"] for t in toc],
                "html": ch_html,
                "_plainText": plain_text,
                "_mdText": md_text,
            }
            compiled_chapters.append(ch_obj)
            all_chapters.append(ch_obj)

        course_chapters_map[slug] = compiled_chapters

        g_entries = extract_course_glossary(course, content_dir, chapter_map)
        per_course_gloss_counts[slug] = len(g_entries)
        raw_glossary_entries.extend(g_entries)

    # Merge glossary entries across courses by normKey
    grouped: dict[str, dict[str, Any]] = {}
    mobile_glossary_extra: dict[tuple[str, str, str], dict[str, Any]] = {}
    for e in raw_glossary_entries:
        nk = e["normKey"]
        if not nk:
            continue
        if nk not in grouped:
            grouped[nk] = {
                "id": slugify(nk),
                "term": e["term"],
                "normKey": nk,
                "courses": [],
                "pillars": [],
                "entries": [],
            }
        grp = grouped[nk]
        # Prefer cleaner / slightly shorter display term if multiple
        if len(e["term"]) < len(grp["term"]) and "(" not in e["term"]:
            grp["term"] = e["term"]
        if e["courseSlug"] not in grp["courses"]:
            grp["courses"].append(e["courseSlug"])
        if e["pillar"] not in grp["pillars"]:
            grp["pillars"].append(e["pillar"])
        # Avoid exact duplicate definition from same course
        if not any(x["courseSlug"] == e["courseSlug"] and x["definition"] == e["definition"] for x in grp["entries"]):
            grp["entries"].append({
                "courseSlug": e["courseSlug"],
                "courseTitle": e["courseTitle"],
                "pillar": e["pillar"],
                "definition": e["definition"],
                "sourceRef": e["sourceRef"],
                "chapterSlug": e["chapterSlug"],
            })
            mobile_glossary_extra[(nk, e["courseSlug"], e["definition"])] = {
                "_rawTerm": e.get("_rawTerm", e["term"]),
                "_rawDef": e.get("_rawDef", e["definition"]),
                "_mdLinks": list(e.get("_mdLinks", [])),
                "_colRef": e.get("_colRef", ""),
            }

    unified_glossary = sorted(grouped.values(), key=lambda x: x["term"].lower())
    for g in unified_glossary:
        g["isBridge"] = len(g["courses"]) >= 2

    bridge_count = sum(1 for g in unified_glossary if g["isBridge"])

    # Attach cross-domain chapter links and build graph
    graph_data = attach_cross_links(all_chapters, manifest["conceptBridges"], course_meta_map)

    # Build flashcards
    flashcards = build_flashcards(unified_glossary, manifest["courses"], course_meta_map)

    # Write per-course JS bundles (lazy-loaded over file://)
    for course in manifest["courses"]:
        slug = course["slug"]
        chs_out = []
        for ch in course_chapters_map[slug]:
            chs_out.append({
                "index": ch["index"],
                "slug": ch["slug"],
                "relPath": ch["relPath"],
                "section": ch.get("section", ""),
                "title": ch["title"],
                "summary": ch["summary"],
                "wordCount": ch["wordCount"],
                "readMinutes": ch["readMinutes"],
                "toc": ch["toc"],
                "html": ch["html"],
                "relatedChapters": ch.get("relatedChapters", []),
            })
        payload = {
            "slug": slug,
            "pillar": course["pillar"],
            "title": course["title"],
            "shortTitle": course["shortTitle"],
            "chapters": chs_out,
        }
        js = (
            "window.__RKR_REGISTER_COURSE__ && window.__RKR_REGISTER_COURSE__("
            + json.dumps(slug, ensure_ascii=False)
            + ", "
            + json.dumps(payload, ensure_ascii=False)
            + ");\n"
        )
        (COURSES_DATA_DIR / f"{slug}.js").write_text(js, encoding="utf-8")

    # Write catalog.js
    catalog_courses = []
    for c in manifest["courses"]:
        chs = course_chapters_map[c["slug"]]
        catalog_courses.append({
            "slug": c["slug"],
            "pillar": c["pillar"],
            "title": c["title"],
            "shortTitle": c["shortTitle"],
            "tagline": c["tagline"],
            "labTitle": c["labTitle"],
            "labDescription": c["labDescription"],
            "labType": c["labType"],
            "labUrl": f"labs/{c['slug']}/index.html",
            "prerequisites": c["prerequisites"],
            "wordCount": sum(x["wordCount"] for x in chs),
            "readMinutes": sum(x["readMinutes"] for x in chs),
            "chapterCount": len(chs),
            "chapters": [
                {
                    "index": x["index"],
                    "slug": x["slug"],
                    "section": x.get("section", ""),
                    "title": x["title"],
                    "summary": x["summary"],
                    "wordCount": x["wordCount"],
                    "readMinutes": x["readMinutes"],
                }
                for x in chs
            ],
        })

    catalog_obj = {
        "site": manifest["site"],
        "stats": {
            "pillars": len(manifest["pillars"]),
            "courses": len(manifest["courses"]),
            "chapters": len(all_chapters),
            "words": total_words,
            "glossaryTerms": len(unified_glossary),
            "glossaryBridges": bridge_count,
            "flashcards": len(flashcards),
            "labs": len(manifest["courses"]),
        },
        "pillars": manifest["pillars"],
        "courses": catalog_courses,
        "learningPaths": manifest["learningPaths"],
    }
    (SITE_DATA_DIR / "catalog.js").write_text(
        "window.__RKR_CATALOG__ = " + json.dumps(catalog_obj, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    # Write search_index.js
    search_chapters = [
        {
            "courseSlug": ch["courseSlug"],
            "courseTitle": course_meta_map[ch["courseSlug"]]["shortTitle"],
            "pillar": ch["pillar"],
            "chapterSlug": ch["slug"],
            "title": ch["title"],
            "headings": " | ".join(ch["headingTexts"]),
            "excerpt": ch["_plainText"][:1800],
            "readMinutes": ch["readMinutes"],
        }
        for ch in all_chapters
    ]
    search_labs = [
        {
            "courseSlug": c["slug"],
            "courseTitle": c["shortTitle"],
            "pillar": c["pillar"],
            "title": c["labTitle"],
            "description": c["labDescription"],
        }
        for c in manifest["courses"]
    ]
    (SITE_DATA_DIR / "search_index.js").write_text(
        "window.__RKR_SEARCH__ = "
        + json.dumps({"chapters": search_chapters, "labs": search_labs}, ensure_ascii=False)
        + ";\n",
        encoding="utf-8",
    )

    # Write glossary.js
    (SITE_DATA_DIR / "glossary.js").write_text(
        "window.__RKR_GLOSSARY__ = " + json.dumps(unified_glossary, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    # Write flashcards.js
    (SITE_DATA_DIR / "flashcards.js").write_text(
        "window.__RKR_FLASHCARDS__ = " + json.dumps(flashcards, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    # Write graph.js
    (SITE_DATA_DIR / "graph.js").write_text(
        "window.__RKR_GRAPH__ = " + json.dumps(graph_data, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    # Write INDEX.md and README.md
    write_docs(manifest, course_meta_map, course_chapters_map, catalog_obj["stats"])

    # Emit deterministic site/mobile/ JSON bundles (strictly after web outputs)
    mobile_res = build_mobile_exports(
        manifest,
        course_meta_map,
        course_chapters_map,
        course_chapter_maps,
        unified_glossary,
        mobile_glossary_extra,
        graph_data,
    )
    m_stats = mobile_res["manifest"]["stats"]

    print("=== BUILD SUMMARY ===")
    print(f"Pillars: {catalog_obj['stats']['pillars']} | Courses: {catalog_obj['stats']['courses']} | Chapters: {catalog_obj['stats']['chapters']} | Words: {total_words:,}")
    print(f"Glossary: {len(unified_glossary)} unified terms ({bridge_count} cross-domain bridges)")
    print("Per-course glossary term counts:")
    for slug, cnt in per_course_gloss_counts.items():
        print(f"  {slug:32s}: {cnt}")
    print(f"Flashcards: {len(flashcards)} cards | Concept Bridges: {len(graph_data['bridges'])}")
    print(
        f"Mobile Export: {m_stats['microCards']} micro-cards | {m_stats['flashcards']} flashcards | "
        f"{m_stats['labFiles']} lab files | contentHash={mobile_res['manifest']['contentHash'][:12]}"
    )
    return catalog_obj["stats"]


if __name__ == "__main__":
    build()
