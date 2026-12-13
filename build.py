#!/usr/bin/env python3
"""Build script for Ryan's Unified Knowledge Repository.

Stdlib-only, UTF-8, offline-first, and idempotent.
Reads `courses.json` + `content/` + `labs/`, compiles all Markdown chapters,
builds the unified glossary, spaced-review flashcards, search index, concept graph,
cross-domain chapter links, lazy-loaded JS course bundles, `INDEX.md`, and `README.md`.
"""

from __future__ import annotations

import html
import json
import os
import re
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parent
MANIFEST_PATH = REPO_ROOT / "courses.json"
SITE_DATA_DIR = REPO_ROOT / "site" / "data"
COURSES_DATA_DIR = SITE_DATA_DIR / "courses"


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
    ):
        self.course_slug = course_slug
        self.chapter_rel = chapter_rel
        self.chapter_dir = Path(chapter_rel).parent
        self.chapter_map = chapter_map
        self.content_dir = content_dir.strip("/")
        self.disable_inline_math = disable_inline_math
        self.toc: list[dict[str, Any]] = []
        self.used_ids: set[str] = set()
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

    def add_entry(raw_term: str, raw_def: str, ref: str = "") -> None:
        term = clean_term_display(raw_term)
        defn = strip_md_inline(raw_def)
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
            })

    bullet_re = re.compile(r"^(?:-|\*|\d+\.)\s+\*\*(.+?)\*\*\s*(.*)$")
    sub_bullet_re = re.compile(r"^\s*(?:-|\*)\s+(.*)$")
    def_col = int(course.get("glossaryDefCol", 1))
    pending_term: str | None = None
    pending_parts: list[str] = []
    pending_ref: str = ""
    heading_term_mode = False

    def flush_pending() -> None:
        nonlocal pending_term, pending_parts, pending_ref, heading_term_mode
        if pending_term and pending_parts:
            add_entry(pending_term, " ".join(pending_parts), pending_ref)
        pending_term = None
        pending_parts = []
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
            continue

        if s.startswith("#"):
            flush_pending()
            hm3 = re.match(r"^###\s+(.+?)\s*$", s)
            if hm3:
                htxt3 = clean_term_display(hm3.group(1))
                is_letter_or_module = bool(
                    re.match(r"^(?:[A-Z0-9](?:\s*[–-]\s*[A-Z0-9])?|Module\s+\d+.*)$", htxt3, re.I)
                )
                if htxt3 and not is_letter_or_module:
                    pending_term = hm3.group(1).strip()
                    pending_parts = []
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
                    add_entry(raw_t, cells[def_col], ref)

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
# Main Build Pipeline
# ---------------------------------------------------------------------------

def build() -> dict[str, Any]:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    SITE_DATA_DIR.mkdir(parents=True, exist_ok=True)
    COURSES_DATA_DIR.mkdir(parents=True, exist_ok=True)

    course_meta_map: dict[str, dict[str, Any]] = {c["slug"]: c for c in manifest["courses"]}
    course_chapters_map: dict[str, list[dict[str, Any]]] = {}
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
                "wordCount": words,
                "readMinutes": read_mins,
                "toc": toc,
                "headingTexts": [t["text"] for t in toc],
                "html": ch_html,
                "_plainText": plain_text,
            }
            compiled_chapters.append(ch_obj)
            all_chapters.append(ch_obj)

        course_chapters_map[slug] = compiled_chapters

        g_entries = extract_course_glossary(course, content_dir, chapter_map)
        per_course_gloss_counts[slug] = len(g_entries)
        raw_glossary_entries.extend(g_entries)

    # Merge glossary entries across courses by normKey
    grouped: dict[str, dict[str, Any]] = {}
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

    print("=== BUILD SUMMARY ===")
    print(f"Pillars: {catalog_obj['stats']['pillars']} | Courses: {catalog_obj['stats']['courses']} | Chapters: {catalog_obj['stats']['chapters']} | Words: {total_words:,}")
    print(f"Glossary: {len(unified_glossary)} unified terms ({bridge_count} cross-domain bridges)")
    print("Per-course glossary term counts:")
    for slug, cnt in per_course_gloss_counts.items():
        print(f"  {slug:32s}: {cnt}")
    print(f"Flashcards: {len(flashcards)} cards | Concept Bridges: {len(graph_data['bridges'])}")
    return catalog_obj["stats"]


if __name__ == "__main__":
    build()
