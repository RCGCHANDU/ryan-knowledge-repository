#!/usr/bin/env python3
"""Hermetic stdlib unittest suite for the deterministic mobile export pipeline (F1, F2, F3, F12)."""

from __future__ import annotations

import hashlib
import json
import re
import sys
import tempfile
import time
import unittest
from copy import deepcopy
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))
import build as repo_build  # noqa: E402


def _words(n: int, prefix: str = "word") -> str:
    return " ".join(f"{prefix}{i}" for i in range(n))


class TestMicroCardChunker(unittest.TestCase):
    def setUp(self) -> None:
        self.course = {
            "slug": "demo-course",
            "pillar": "pillar-1-formal-engines",
            "title": "Demo Course",
            "shortTitle": "Demo",
            "contentDir": "content/demo",
            "disableInlineMath": False,
        }
        self.chapter_map = {"01-intro.md": "01-intro", "02-next.md": "02-next"}

    def test_short_lead_merges_into_first_h2_and_long_lead_stays_standalone(self) -> None:
        short_md = f"# Chapter Title\n\n{_words(60, 'lead')}\n\n## First Section\n\n{_words(220, 'sec')}"
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Chapter Title", "lesson", short_md, self.chapter_map
        )
        self.assertEqual(len(cards), 1)
        self.assertIn("lead0", cards[0]["plainText"])
        self.assertIn("sec0", cards[0]["plainText"])
        self.assertEqual(cards[0]["id"], "demo-course:01-intro:c0")
        self.assertEqual(cards[0]["order"], 0)

        long_md = f"# Chapter Title\n\n{_words(180, 'lead')}\n\n## First Section\n\n{_words(260, 'sec')}"
        cards_long, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Chapter Title", "lesson", long_md, self.chapter_map
        )
        self.assertEqual(len(cards_long), 2)
        self.assertEqual(cards_long[0]["title"], "Chapter Title")
        self.assertIsNone(cards_long[0]["headingId"])
        self.assertEqual(cards_long[1]["headingId"], "first-section")

    def test_oversized_h2_splits_at_h3_and_packs_short_sibling_h3s(self) -> None:
        md = (
            "# Main\n\n"
            "## Big Topic\n\n"
            f"### Sub A\n\n{_words(140, 'a')}\n\n"
            f"### Sub B\n\n{_words(150, 'b')}\n\n"
            f"### Sub C\n\n{_words(260, 'c')}\n"
        )
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Main", "lesson", md, self.chapter_map
        )
        self.assertEqual(len(cards), 2)
        # Sub A (140w) + Sub B (150w) pack cleanly into card 0 (~296w <= 460w); Sub C stays in card 1
        self.assertIn("a0", cards[0]["plainText"])
        self.assertIn("b0", cards[0]["plainText"])
        self.assertNotIn("c0", cards[0]["plainText"])
        self.assertIn("c0", cards[1]["plainText"])

    def test_atomic_blocks_never_split_mid_block(self) -> None:
        code_block = "```python\n" + "\n".join(f"x_{i} = {i} + 1" for i in range(30)) + "\n```"
        mermaid_block = "```mermaid\ngraph LR\nA[Start] --> B[Middle]\nB --> C[End]\n```"
        dmath_block = "$$\n\\begin{aligned}\na &= b + c \\\\\nd &= e + f\n\\end{aligned}\n$$"
        callout_block = "> [!WARNING]\n> Important multi-line warning.\n> Second line of warning."
        details_block = "<details>\n<summary>Show Answer</summary>\n\nThe answer is 42.\n\n</details>"

        md = "\n\n".join([
            "# Atomic Test",
            "## Mechanics",
            _words(220, "p1"),
            code_block,
            mermaid_block,
            dmath_block,
            callout_block,
            "Quick question: what is the answer?",
            details_block,
            _words(220, "p2"),
        ])
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Atomic Test", "lesson", md, self.chapter_map
        )
        composed = "\n".join(c["html"] for c in cards)
        self.assertEqual(composed.count('<div class="code-block">'), 1)
        self.assertEqual(composed.count('<pre class="mermaid">'), 1)
        self.assertEqual(composed.count('<div class="math-display">'), 1)
        self.assertEqual(composed.count('callout-warning'), 1)
        self.assertEqual(composed.count('<details class="study-details">'), 1)
        self.assertTrue(any(c["hasMermaid"] for c in cards))
        self.assertTrue(any(c["hasMath"] for c in cards))
        # Ensure the prompt and <=500w <details> stayed on the same card
        qa_cards = [c for c in cards if "<details" in c["html"]]
        self.assertEqual(len(qa_cards), 1)
        self.assertIn("Quick question: what is the answer?", qa_cards[0]["plainText"])

    def test_details_binding_avoids_mega_unit_and_binds_short_intro_to_giant_details(self) -> None:
        # 1) Large preceding list (~360w) + medium <details> (~260w) must NOT fuse into >600w mega-unit
        big_list = "\n".join(f"- Item {i}: {_words(34, f'it{i}_')}" for i in range(10))
        med_details = f"<details><summary>Show Answer</summary>\n\n{_words(260, 'ans')}\n\n</details>"
        md1 = f"# Exercises\n\n## Practice\n\n{big_list}\n\n{med_details}\n"
        cards1, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Exercises", "lesson", md1, self.chapter_map
        )
        self.assertGreaterEqual(len(cards1), 2)
        self.assertLessEqual(max(c["wordCount"] for c in cards1), 500)

        # 2) Short intro (<80w) preceding giant (>500w) <details> binds together and tags solutions
        giant_details = f"<details><summary>Step-by-Step Solutions</summary>\n\n{_words(560, 'sol')}\n\n</details>"
        md2 = f"# Workbook\n\n## Step-by-Step Solutions\n\nCheck your work below.\n\n{giant_details}\n"
        cards2, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Workbook", "workbook", md2, self.chapter_map
        )
        self.assertEqual(len(cards2), 1)
        self.assertIn("Check your work below.", cards2[0]["plainText"])
        self.assertEqual(cards2[0]["cardKind"], "solutions")

    def test_giant_list_splits_at_top_level_items_preserving_indented_table_and_code(self) -> None:
        items = [f"{i}. {_words(95, f'item{i}_')}" for i in range(1, 5)]
        item4_indented = (
            "5. Kinetics lab experiments gave:\n\n"
            "   | Trial | Rate |\n"
            "   |---|---|\n"
            "   | 1 | 0.02 |\n"
            "   | 2 | 0.08 |\n\n"
            "   **(a)** Find the order.\n\n"
            "     ```python\n"
            "     order = 2\n"
            "     ```\n"
        )
        items.append(item4_indented)
        items.extend(f"{i}. {_words(95, f'item{i}_')}" for i in range(6, 9))
        md = "# Kinetics\n\n## Problems\n\n" + "\n".join(items)
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Kinetics", "lesson", md, self.chapter_map
        )
        self.assertGreaterEqual(len(cards), 2)
        # Item 5 and its indented table + code block MUST remain in the same card and inside <li>
        kinetics_cards = [c for c in cards if "lab experiments gave:" in c["html"]]
        self.assertEqual(len(kinetics_cards), 1)
        chtml = kinetics_cards[0]["html"]
        self.assertIn("<table>", chtml)
        self.assertIn("order = 2", chtml)
        pos = chtml.find("lab experiments gave:")
        self.assertFalse(chtml[pos : pos + 25].startswith("lab experiments gave:</li></ol>"))

    def test_giant_table_splits_at_rows_repeating_header(self) -> None:
        rows = [f"| Term{i} | {_words(24, f'def{i}_')} |" for i in range(28)]
        md = "# Reference\n\n## Big Table\n\n| Term | Definition |\n|---|---|\n" + "\n".join(rows) + "\n"
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Reference", "lesson", md, self.chapter_map
        )
        self.assertGreaterEqual(len(cards), 2)
        for card in cards:
            self.assertIn("<thead><tr>", card["html"])
            self.assertIn(">Term</th>", card["html"])
            self.assertIn(">Definition</th>", card["html"])

    def test_post_pass_merges_short_cards_within_same_h2_and_rebalances_tail(self) -> None:
        # Three paragraphs inside one H2: 200w + 200w + 90w -> greedy packs [400w, 90w],
        # then Pass 2 rebalances into [200w, 290w] without crossing H2 boundaries.
        md = (
            "# Rebalance\n\n"
            f"## Section One\n\n{_words(200, 'p1_')}\n\n{_words(200, 'p2_')}\n\n{_words(90, 'p3_')}\n\n"
            f"## Section Two\n\n{_words(240, 's2_')}\n"
        )
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Rebalance", "lesson", md, self.chapter_map
        )
        self.assertEqual(len(cards), 3)
        self.assertGreaterEqual(cards[0]["wordCount"], 155)
        self.assertGreaterEqual(cards[1]["wordCount"], 155)
        # Ensure Section One tail did not bleed into Section Two
        self.assertIn("p3_0", cards[1]["plainText"])
        self.assertNotIn("s2_0", cards[1]["plainText"])
        self.assertEqual(cards[2]["headingId"], "section-two")

    def test_multi_h1_chapter_strips_only_first_h1(self) -> None:
        md = (
            "# Level 9: Toolkit & Arena\n\n"
            f"# Part A: Math Toolkit\n\n{_words(220, 'pa')}\n\n"
            f"# Part B: Glossary\n\n{_words(220, 'pb')}\n\n"
            f"# Part C: Arena\n\n{_words(220, 'pc')}\n"
        )
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Level 9: Toolkit & Arena", "lesson", md, self.chapter_map
        )
        self.assertEqual(len(cards), 3)
        self.assertNotIn("Level 9: Toolkit & Arena", cards[0]["html"])
        self.assertIn("Part A: Math Toolkit", cards[0]["title"])
        self.assertIn("Part B: Glossary", cards[1]["title"])
        self.assertIn("Part C: Arena", cards[2]["title"])

    def test_bare_hr_stripped_anchors_bound_and_backtick_details_ignored(self) -> None:
        md = (
            "# Guide\n\n"
            '<a id="letter-a"></a>\n\n'
            "## A\n\n"
            "Use hidden `<details>` answers inside lists.\n\n"
            "---\n\n"
            f"{_words(220, 'body')}\n\n"
            "***\n"
        )
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Guide", "lesson", md, self.chapter_map
        )
        self.assertEqual(len(cards), 1)
        self.assertNotIn("<hr />", cards[0]["html"])
        self.assertIn('<a id="letter-a"></a>', cards[0]["html"])
        self.assertNotIn('<details class="study-details">', cards[0]["html"])
        self.assertIn("<code>&lt;details&gt;</code>", cards[0]["html"])

    def test_shared_used_ids_parity_with_h1_h2_collision_and_details_headings(self) -> None:
        md = (
            "# Overview\n\n"
            f"## Overview\n\n{_words(250, 's1')}\n\n"
            "<details><summary>Extra</summary>\n\n### Deep Dive\n\nDetails body.\n\n</details>\n\n"
            f"## Deep Dive\n\n{_words(250, 's2')}\n\n"
            f"## Deep Dive\n\n{_words(250, 's3')}\n"
        )
        full_compiler = repo_build.MarkdownCompiler(
            self.course["slug"], "01-intro.md", self.chapter_map, content_dir=self.course["contentDir"]
        )
        _full_html, full_toc = full_compiler.compile(md)
        cards, composed_toc = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Overview", "lesson", md, self.chapter_map
        )
        self.assertEqual(composed_toc, full_toc)
        # First H2 "Overview" collided with stripped H1 "Overview" -> overview-2
        self.assertEqual(full_toc[0]["id"], "overview-2")
        # Second H2 "Deep Dive" collided with ### Deep Dive inside <details> -> deep-dive-2, then deep-dive-3
        self.assertEqual(full_toc[1]["id"], "deep-dive-2")
        self.assertEqual(full_toc[2]["id"], "deep-dive-3")
        composed_html = "\n".join(c["html"] for c in cards)
        for item in full_toc:
            self.assertIn(f'<h{item["level"]} id="{item["id"]}">', composed_html)

    def test_disable_inline_math_protects_currency(self) -> None:
        econ_course = dict(self.course, slug="economics", disableInlineMath=True)
        md = "# Markets\n\n## Pricing\n\nA $50 price vs $100 cost leaves $50 profit ($p = 50$).\n"
        cards, _ = repo_build.chunk_chapter_markdown(
            econ_course, "01-intro.md", "01-intro", "Markets", "lesson", md, self.chapter_map
        )
        self.assertEqual(len(cards), 1)
        self.assertFalse(cards[0]["hasMath"])
        self.assertNotIn('<span class="math-inline">', cards[0]["html"])
        self.assertIn("$50", cards[0]["ttsText"])

    def test_classify_chapter_kind_priority_and_variants(self) -> None:
        # Glossary MUST take priority over roadmap
        self.assertEqual(
            repo_build.classify_chapter_kind("chapters/17-rosetta-stone-glossary-and-roadmap.md", "Rosetta Stone", True),
            "glossary",
        )
        # Embedded-glossary lesson chapters MUST remain lesson
        self.assertEqual(
            repo_build.classify_chapter_kind("part4_frontiers.md", "Part 4: Frontiers", True),
            "lesson",
        )
        self.assertEqual(
            repo_build.classify_chapter_kind("part-7-real-world-systems-and-mastery.md", "Part 7", True),
            "lesson",
        )
        self.assertEqual(repo_build.classify_chapter_kind("README.md", "Overview", False), "roadmap")
        self.assertEqual(repo_build.classify_chapter_kind("labs/README.md", "Labs", False), "workbook")
        self.assertEqual(repo_build.classify_chapter_kind("05-practice-workbook.md", "Workbook", False), "workbook")
        self.assertEqual(repo_build.classify_chapter_kind("03-energy.md", "Energy", False), "lesson")

    def test_classify_card_kind_outro_reference_and_no_metaphorical_answer_key_fp(self) -> None:
        md = (
            "# Data Hygiene\n\n"
            f"## 5.7 Data Leakage: Never Peek at the Answer Key!\n\n{_words(240, 'leak')}\n\n"
            f"## Glossary\n\n{_words(200, 'ref')}\n\n"
            "## Up Next\n\nReady to begin Chapter 6? Let's dive in!\n"
        )
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Data Hygiene", "lesson", md, self.chapter_map
        )
        self.assertEqual(len(cards), 3)
        self.assertEqual(cards[0]["cardKind"], "concept")
        self.assertEqual(cards[1]["cardKind"], "reference")
        self.assertEqual(cards[2]["cardKind"], "outro")
        for c in cards:
            self.assertEqual(c["estSeconds"], max(30, round(c["wordCount"] / 200.0 * 60)))

    def test_inline_dmath_followed_by_prose_does_not_swallow_next_h2(self) -> None:
        md = (
            "# Title\n\n"
            f"## First\n\n$$x = 1$$ is the base case.\n\n{_words(220, 'first')}\n\n"
            f"## Second\n\n{_words(220, 'second')}\n"
        )
        full_comp = repo_build.MarkdownCompiler(
            self.course["slug"], "01-intro.md", self.chapter_map, content_dir=self.course["contentDir"]
        )
        _, full_toc = full_comp.compile(md)
        cards, composed_toc = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Title", "lesson", md, self.chapter_map
        )
        self.assertEqual(len(cards), 2)
        self.assertEqual([c["title"] for c in cards], ["First", "Second"])
        self.assertEqual(composed_toc, full_toc)

    def test_pre_h1_heading_same_title_toc_id_parity_separate_and_merged(self) -> None:
        for wcnt in (220, 20):
            with self.subTest(words_per_section=wcnt):
                md = (
                    f"## Same\n\n{_words(wcnt, 'pre')}\n\n"
                    "# Same\n\n"
                    f"## Same\n\n{_words(wcnt, 'post')}\n"
                )
                full_comp = repo_build.MarkdownCompiler(
                    self.course["slug"], "01-intro.md", self.chapter_map, content_dir=self.course["contentDir"]
                )
                _, full_toc = full_comp.compile(md)
                cards, composed_toc = repo_build.chunk_chapter_markdown(
                    self.course, "01-intro.md", "01-intro", "Same", "lesson", md, self.chapter_map
                )
                self.assertEqual(composed_toc, full_toc)
                self.assertEqual([t["id"] for t in composed_toc], ["same", "same-3"])
                composed_html = "\n".join(c["html"] for c in cards)
                self.assertIn('<h2 id="same">', composed_html)
                self.assertIn('<h2 id="same-3">', composed_html)

    def test_line_start_triple_backtick_inline_code_does_not_swallow_next_h2(self) -> None:
        md = (
            "# Title\n\n"
            "## First\n\n"
            "```inline code``` is not a fence.\n\n"
            f"{_words(220, 'first')}\n\n"
            "## Second\n\n"
            f"{_words(220, 'second')}\n"
        )
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Title", "lesson", md, self.chapter_map
        )
        self.assertEqual(len(cards), 2)
        self.assertEqual([c["title"] for c in cards], ["First", "Second"])

    def test_multiline_dmath_escaped_ddollar_midline_does_not_swallow_next_h2(self) -> None:
        md = (
            "# Title\n\n"
            "## First\n\n"
            "$$\n"
            r"\text{cost } \$$ + x" + "\n"
            "$$\n\n"
            f"{_words(220, 'first')}\n\n"
            "## Second\n\n"
            f"{_words(220, 'second')}\n"
        )
        cards, _ = repo_build.chunk_chapter_markdown(
            self.course, "01-intro.md", "01-intro", "Title", "lesson", md, self.chapter_map
        )
        self.assertEqual(len(cards), 2)
        self.assertEqual([c["title"] for c in cards], ["First", "Second"])


class TestCleanForTts(unittest.TestCase):
    GOLDEN_VECTORS: list[tuple[str, str, bool, str]] = [
        ("G01", r"Merge sort runs in $O(n \log n)$ time and $O(1)$ extra space.", False, "Merge sort runs in big O of n log n time and big O of 1 extra space."),
        ("G02", r"$P(A \mid B) = \frac{P(B \mid A) P(A)}{P(B)}$", False, "P of A given B equals P of B given A P of A over P of B"),
        ("G03", r"$\frac{1}{1 + \frac{a}{b}}$", False, "1 over 1 plus a over b"),
        ("G04", r"$\sqrt{x^2 + y^2}$ and $\sqrt[3]{27} = 3$ and $\sqrt[n]{a}$", False, "square root of x squared plus y squared and cube root of 27 equals 3 and nth root of a"),
        ("G05", r"$x^2 + y^3 + f^{-1}(x) + A^{T} + 2^{n} + x_0$", False, "x squared plus y cubed plus f inverse (x) plus A transpose plus 2 to the power of n plus x sub 0"),
        ("G06", r"$\binom{n}{k} = \frac{n!}{k!(n-k)!}$", False, "n choose k equals n factorial over k factorial (n minus k) factorial"),
        ("G07", r"$\alpha + \beta + \varepsilon + \varphi + \vartheta + \varrho + \Delta + \Omega$", False, "alpha plus beta plus epsilon plus phi plus theta plus rho plus delta plus omega"),
        ("G08", r"$$\sum_{i=1}^{n} x_i = \int_0^\infty e^{-t} dt$$", False, "sum from i equals 1 to n x sub i equals integral from 0 to infinity e to the power of negative t dt"),
        ("G09", r"$\lim_{x \to 0} \frac{\sin x}{x} = 1$", False, "limit as x approaches 0 sine x over x equals 1"),
        ("G10", r"$$i\hbar \frac{\partial \psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2 \psi}{\partial x^2} + V\psi$$", False, "i h bar partial psi over partial t equals negative h bar squared over 2m partial squared psi over partial x squared plus V psi"),
        ("G11", r"$\forall x \in \mathbb{R}, \exists n \in \mathbb{N}: n > x$ and $\mathbb{E}[X]$", False, "for all x in the real numbers, there exists n in the natural numbers: n greater than x and expected value of X"),
        ("G12", r"$P \land Q \implies \neg R \iff S \lor T$", False, "P and Q implies not R if and only if S or T"),
        ("G13", r"$A \cup B \subseteq C$, $A \cap B = \emptyset$, $x \notin A$", False, "A union B is a subset of C, A intersection B equals empty set, x is not in A"),
        ("G14", r"$P(Y \mid \operatorname{do}(X=x))$ and $A \perp\!\!\!\perp B$", False, "P of Y given do of X equals x and A is independent of B"),
        ("G15", r"$\vec{v}$, $\hat{y}$, $\bar{X}_n$, $\tilde{p}$, $\dot{x}$, $\ddot{x}$, $0.\overline{3}$", False, "vector v, y hat, X bar sub n, p tilde, x dot, x double dot, 0.3 repeating"),
        ("G16", r"Water boils at $100^\circ\text{C}$ and $\text{N}_2 + 3\text{H}_2 \rightleftharpoons 2\text{NH}_3$.", False, "Water boils at 100 degrees Celsius and N sub 2 plus 3 H sub 2 in equilibrium with 2 NH sub 3."),
        ("G17", r"$$\begin{bmatrix} 3 \\ 2 \end{bmatrix} \quad \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$$", False, "vector 3, 2 matrix 1, 2; 3, 4"),
        ("G18", r"$$|x| = \begin{cases} x & \text{if } x \ge 0 \\ -x & \text{if } x < 0 \end{cases}$$", False, "absolute value of x equals piecewise: x if x greater than or equal to 0; negative x if x less than 0"),
        ("G19", r"$\lfloor x \rfloor$, $\lceil y \rceil$, $\lVert v - c \rVert^2$, $|0\rangle$", False, "floor of x, ceiling of y, norm of v minus c squared, ket 0"),
        ("G20", "A $10 ticket saves $25 over $5 per hour.", False, "A $10 ticket saves $25 over $5 per hour."),
        ("G21", "Marginal cost is $4 per unit vs. $10 price ($p = 10$).", True, "Marginal cost is $4 per unit vs. $10 price ($p = 10$)."),
        ("G22", "## Flow\n```mermaid\ngraph LR\nA-->B\n```\nNext step.", False, "Flow. Diagram omitted. Next step."),
        ("G23", "```python\nx = 1 + 2\n```\n```text\nA -> B\n```", False, "Code example in Python omitted. Code example omitted."),
        ("G24", "| Term | Meaning |\n|---|---|\n| Bit | Binary digit |\n| Byte | 8 bits |", False, "Bit: Binary digit. Byte: 8 bits."),
        ("G25", "| A | B | C |\n|---|---|---|\n| 1 | 2 | 3 |\n| 4 | 5 | 6 |", False, "Table with 3 columns and 2 rows omitted."),
        ("G26", "> [!NOTE]\n> Key idea.\n\n> [!WARNING]\n> Watch out.\n\n> [!CAUTION]\n> High voltage.", False, "Note: Key idea. Warning: Watch out. Caution: High voltage."),
        ("G27", "<details><summary>Show Answer &amp; Why</summary>Signals enter at <strong>dendrites</strong>.</details>", False, "Show Answer & Why. Signals enter at dendrites."),
        ("G28", "## 🧪 **Check** [Links](a.md)\nSpeed $\\approx 3 \\times 10^8$ m/s → ~300,000 km/s at 25°C.", False, "Check Links. Speed approximately 3 times 10 to the power of 8 m/s to about 300,000 km/s at 25 degrees Celsius."),
    ]

    def test_all_28_golden_vectors(self) -> None:
        for vid, md_in, disable_im, expected in self.GOLDEN_VECTORS:
            with self.subTest(vector=vid):
                actual = repo_build.clean_for_tts(md_in, disable_inline_math=disable_im)
                self.assertEqual(actual, expected)
                self.assertNotIn("\\", actual)
                self.assertNotIn("{", actual)
                self.assertNotIn("}", actual)

    def test_inline_code_windows_path_and_braces_no_leak(self) -> None:
        md = r"Open `C:\Users\Demo\Projects\game.py` and set `{s0, s1}` with `\text{non-negative}`."
        out = repo_build.clean_for_tts(md)
        self.assertNotIn("\\", out)
        self.assertNotIn("{", out)
        self.assertNotIn("}", out)
        self.assertIn("backslash", out)

    def test_blockquote_nested_details_and_unknown_latex_fallback(self) -> None:
        md = "> <details><summary>Check</summary>Value is $\\unknowncmd{x}$ and $\\text{non-negative}$.</details>"
        out = repo_build.clean_for_tts(md)
        self.assertNotIn("\\", out)
        self.assertNotIn("<details", out)
        self.assertIn("non-negative", out)
        self.assertIn("Check.", out)

    def test_latex_sym_re_prefix_boundary_safety(self) -> None:
        cases = [
            (r"\cosh(x)", "cosh", "cosine h"),
            (r"\sinh(x)", "sinh", "sine h"),
            (r"\lim_{x \to 0} \limits", "limits", "limit its"),
            (r"\intertext{a}", "intertext", "integral ertext"),
            (r"\leadsto", "leadsto", "less than or equal to adsto"),
            (r"\lneq", "lneq", "natural log eq"),
            (r"\pitchfork", "pitchfork", "pi tchfork"),
            (r"\inner(x)", "inner", "in ner"),
            (r"\integral(x)", "integral", "integral egral"),
            (r"\triangleleft", "triangleleft", "triangle left"),
        ]
        for expr, expected_sub, forbidden_sub in cases:
            with self.subTest(expr=expr):
                out = repo_build.latex_to_speech(expr)
                self.assertIn(expected_sub, out)
                self.assertNotIn(forbidden_sub, out)
                self.assertNotIn("\\", out)

    def test_unclosed_latex_brace_preserves_final_char(self) -> None:
        self.assertEqual(repo_build.clean_for_tts(r"$\frac{a}{b$"), "a over b")
        self.assertEqual(repo_build.clean_for_tts(r"$\sqrt{x$"), "square root of x")
        self.assertEqual(repo_build.clean_for_tts(r"$\text{hello$"), "hello")
        self.assertEqual(repo_build.clean_for_tts(r"$\mathbb{R$"), "the real numbers")
        self.assertEqual(repo_build.clean_for_tts(r"$x^{n$"), "x to the power of n")

    def test_redos_50kb_pathological_inputs_complete_fast(self) -> None:
        payloads = {
            "details": "<details><summary>x</summary>" * 1700,
            "star": "*a " * 17000,
            "underscore": "_a " * 17000,
            "link": "[a](" * 12500,
            "backtick": "`a " * 17000,
            "comment": "<!--" * 12500,
        }
        for name, text in payloads.items():
            with self.subTest(case=name):
                t0 = time.perf_counter()
                repo_build.clean_for_tts(text)
                dt_tts = time.perf_counter() - t0
                t1 = time.perf_counter()
                repo_build.clean_display_text(text)
                dt_disp = time.perf_counter() - t1
                self.assertLess(dt_tts, 0.5, f"clean_for_tts ReDoS regression on {name}: {dt_tts:.3f}s")
                self.assertLess(dt_disp, 0.5, f"clean_display_text ReDoS regression on {name}: {dt_disp:.3f}s")

    def test_non_greedy_italics_and_nested_triple_asterisks(self) -> None:
        md1 = "1. **Population Size (*N*):** Simply the count. A forest might contain *N* = 400 deer."
        self.assertEqual(
            repo_build.clean_for_tts(md1),
            "1. Population Size (N): Simply the count. A forest might contain N = 400 deer.",
        )
        self.assertEqual(
            repo_build.clean_display_text(md1),
            "1. Population Size (N): Simply the count. A forest might contain N = 400 deer.",
        )
        md2 = "***Simple English Wikipedia* vs. *Standard Wikipedia***"
        self.assertEqual(repo_build.clean_for_tts(md2), "Simple English Wikipedia vs. Standard Wikipedia")
        self.assertEqual(repo_build.clean_display_text(md2), "Simple English Wikipedia vs. Standard Wikipedia")

    def test_html_comments_stripped_before_arrows(self) -> None:
        md = "Check Yourself. <!-- QUIZ_START --> Q1 <!-- multi\nline --> End. <!-- unclosed"
        out = repo_build.clean_for_tts(md)
        self.assertEqual(out, "Check Yourself. Q1 End.")
        self.assertNotIn("<!--", out)
        self.assertNotIn("-->", out)

    def test_details_line1_heading_nested_and_unclosed(self) -> None:
        md_hdr = "<details><summary>Step-by-step solutions</summary>### Problem 1\nSolve $x$.</details>"
        self.assertEqual(repo_build.clean_for_tts(md_hdr), "Step-by-step solutions. Problem 1. Solve x.")
        md_nested = "<details><summary>Outer</summary>Start.<details><summary>Inner</summary>Inner body.</details>Outer tail.</details>"
        self.assertEqual(repo_build.clean_for_tts(md_nested), "Outer. Start. Inner. Inner body. Outer tail.")
        md_unclosed = "<details><summary>Unclosed</summary>Some body text."
        self.assertEqual(repo_build.clean_for_tts(md_unclosed), "Unclosed. Some body text.")

    def test_indented_blockquote_longer_and_unclosed_fences_and_tilde_art(self) -> None:
        md_ind = "1. Step:\n     ```text\n     :O: || H -- C -- H\n     ```\n2. Next."
        self.assertEqual(repo_build.clean_for_tts(md_ind), "1. Step: Code example omitted. 2. Next.")
        md_bq = "> Intro\n> ```python\n> x = 1\n> ```\n> After."
        self.assertEqual(repo_build.clean_for_tts(md_bq), "Intro Code example in Python omitted. After.")
        md_long = "```python\nx = 1\n````\nAfter."
        self.assertEqual(repo_build.clean_for_tts(md_long), "Code example in Python omitted. After.")
        md_unclosed = "Before.\n```python\nx = 1\ny = 2"
        self.assertEqual(repo_build.clean_for_tts(md_unclosed), "Before. Code example in Python omitted.")
        md_tilde_art = "```text\n    ~~~~~~   ~~~~~~   |  |\n```\nAfter."
        self.assertEqual(repo_build.clean_for_tts(md_tilde_art), "Code example omitted. After.")

    def test_escaped_asterisk_footnote_and_astar_protection(self) -> None:
        md = r"*\*Note: P1 was slightly wilted.* Also **A\*** works."
        out = repo_build.clean_for_tts(md)
        self.assertEqual(out, "Note: P1 was slightly wilted. Also A* works.")
        self.assertNotIn("**", out)

    def test_inline_code_html_tags_and_prose_generics_preserved(self) -> None:
        md = "Use `<button>`, `git add <file>`, `<Blueprint of M>`, `<div>`, `__init__`, and `**kwargs`. In Rust, Vec<T> and HashMap<String, Int> satisfy a<b and c>d."
        out = repo_build.clean_for_tts(md)
        for expected in ("<button>", "git add <file>", "<Blueprint of M>", "<div>", "__init__", "**kwargs", "Vec<T>", "HashMap<String, Int>", "a<b and c>d"):
            self.assertIn(expected, out)

    def test_f12_math_matrix_nesting_hyphen_dmath_backtick_and_table_edge_cases(self) -> None:
        self.assertEqual(
            repo_build.clean_for_tts("CDT wins round 1 easily! ...or does it?"),
            "CDT wins round 1 easily! or does it?",
        )
        self.assertEqual(
            repo_build.clean_for_tts(r"$$\begin{bmatrix} \lambda_1 & & 0 \\ & \ddots & \\ 0 & & \lambda_n \end{bmatrix}$$"),
            "matrix lambda sub 1, 0; diagonal dots; 0, lambda sub n",
        )
        self.assertEqual(repo_build.clean_for_tts(r"$x_{-\pi}$"), "x sub negative pi")
        self.assertEqual(
            repo_build.clean_for_tts(r"$\frac{1}{\frac{1}{\frac{1}{\frac{1}{\frac{1}{\frac{1}{\frac{1}{2}}}}}}}$"),
            "1 over 1 over 1 over 1 over 1 over 1 over 1 over 2",
        )
        self.assertEqual(
            repo_build.clean_for_tts(r"$a^{b^{c^{d^{e}}}}$"),
            "a to the power of b to the power of c to the power of d to the power of e",
        )
        self.assertEqual(
            repo_build.clean_for_tts(r"$\mathrm{non-negative}$ and $\operatorname{cross-entropy}(p, q)$"),
            "non-negative and cross-entropy (p, q)",
        )
        self.assertEqual(
            repo_build.clean_for_tts(r"$$\text{``hello''} + \text{``world''}$$"),
            '"hello" plus "world"',
        )
        tbl = "| A | B |\n|---|---|\n| Norm | $\\|v\\|^2$ |\n| | only_right |\n| only_left | |"
        self.assertEqual(repo_build.clean_for_tts(tbl), "Norm: norm of v squared. only_right. only_left.")

    def test_clean_display_text_currency_backtick_disable_inline_math_and_table_sep(self) -> None:
        econ_md = "Total cost is **$8 + $36 = $44** and **`$10,000 × 10%`** = `$1,000`."
        econ_out = repo_build.clean_display_text(econ_md, disable_inline_math=True)
        self.assertEqual(econ_out, "Total cost is $8 + $36 = $44 and $10,000 × 10% = $1,000.")
        self.assertNotIn("**", econ_out)
        self.assertNotIn("`", econ_out)

        code_dollar_md = "Suppose `total_price = $60` and `price_per_pizza = $15` with **bold**."
        code_out = repo_build.clean_display_text(code_dollar_md, disable_inline_math=False)
        self.assertEqual(code_out, "Suppose total_price = $60 and price_per_pizza = $15 with bold.")

        rhet_md = "You'd love **$30 per mow**. Another offered **$20 per mow**."
        rhet_out = repo_build.clean_display_text(rhet_md, disable_inline_math=False)
        self.assertEqual(rhet_out, "You'd love $30 per mow. Another offered $20 per mow.")

        tbl_md = "| A | B |\n| :--- | :---: |\n| 1 | 2 |"
        tbl_out = repo_build.clean_display_text(tbl_md)
        self.assertNotIn(":---", tbl_out)
        self.assertIn("| A | B |", tbl_out)

    def test_truncate_clean_never_slices_mid_latex(self) -> None:
        txt_inline = "Compute carefully: " + ("word " * 15) + "and $P^{-1} = \\frac{1}{2}\\begin{bmatrix} 1 & 1 \\\\ 1 & -1 \\end{bmatrix}$ done."
        out1 = repo_build.truncate_clean(txt_inline, 120, disable_inline_math=False)
        self.assertTrue(out1.endswith("..."))
        self.assertEqual(len(re.findall(r"(?<!\\)\$", out1)) % 2, 0)
        self.assertEqual(out1.count("\\begin{"), out1.count("\\end{"))

        txt_dmath = "Step 1: " + ("word " * 14) + "Variances: $$\\operatorname{Var}(X) = \\mathbb{E}[X^2] - \\mu^2$$ next."
        out2 = repo_build.truncate_clean(txt_dmath, 110, disable_inline_math=False)
        self.assertTrue(out2.endswith("..."))
        self.assertEqual(len(re.findall(r"(?<!\\)\$\$", out2)) % 2, 0)

    def test_redos_50kb_and_100kb_latex_delims_html_tags_and_links_complete_fast(self) -> None:
        latex_payloads = {
            "lfloor_unclosed": r"\lfloor " * 7000,
            "lfloor_one_close": (r"\lfloor " * 7000) + r"\rfloor",
            "lceil_unclosed": r"\lceil " * 7000,
            "lVert_unclosed": r"\lVert " * 7000,
            "lVert_one_close": (r"\lVert " * 7000) + r"\rVert",
            "Vert_many": r"\Vert " * 8000,
            "pipe_norm_many": r"\| " * 16000,
            "overline_unclosed": r"0.\overline{" * 4500,
            "overline_one_close": (r"0.\overline{" * 4500) + "}",
        }
        for name, expr in latex_payloads.items():
            with self.subTest(latex_case=name):
                t0 = time.perf_counter()
                repo_build.latex_to_speech(expr)
                dt = time.perf_counter() - t0
                self.assertLess(dt, 0.5, f"latex_to_speech ReDoS on {name}: {dt:.3f}s")

        outer_payloads = {
            "lt_100k": "<" * 100000 + ">",
            "mdlink_100k": "](" * 50000 + ")",
            "mdlink_100k_double_rp": "](" * 50000 + "))",
            "dmath_then_bt": "$$x$$" * 5000 + "`a " * 5000,
        }
        for name, text in outer_payloads.items():
            with self.subTest(outer_case=name):
                t0 = time.perf_counter()
                repo_build.clean_for_tts(text)
                dt_tts = time.perf_counter() - t0
                t1 = time.perf_counter()
                repo_build.clean_display_text(text)
                dt_disp = time.perf_counter() - t1
                self.assertLess(dt_tts, 0.5, f"clean_for_tts quadratic on {name}: {dt_tts:.3f}s")
                self.assertLess(dt_disp, 0.5, f"clean_display_text quadratic on {name}: {dt_disp:.3f}s")

    def test_details_summary_preserves_inline_code_generics_math_entities_and_display_spacing(self) -> None:
        self.assertEqual(
            repo_build.clean_for_tts("<details><summary>Check `<button>` tag</summary>Body.</details>"),
            "Check <button> tag. Body.",
        )
        self.assertEqual(
            repo_build.clean_display_text("<details><summary>Check `<button>` tag</summary>Body.</details>"),
            "Check <button> tag Body.",
        )
        self.assertEqual(
            repo_build.clean_for_tts("<details><summary>Explain Vec<T> and HashMap<K, V></summary>Body.</details>"),
            "Explain Vec<T> and HashMap<K, V>. Body.",
        )
        self.assertEqual(
            repo_build.clean_for_tts("<details><summary>Solve $x < 5$ and $y > 3$</summary>Answer is 4.</details>"),
            "Solve x less than 5 and y greater than 3. Answer is 4.",
        )
        self.assertEqual(
            repo_build.clean_for_tts("<details><summary>How &lt;div&gt; works</summary>Body.</details>"),
            "How <div> works. Body.",
        )
        self.assertEqual(
            repo_build.clean_for_tts("<details><summary>Use `</summary>` carefully</summary>Body.</details>"),
            "Use </summary> carefully. Body.",
        )

    def test_scanner_ordering_inline_code_comments_line1_details_fence_and_dmath_vs_backticks(self) -> None:
        # 1. HTML comments inside inline code must never be stripped or swallow the document
        cmt1 = "HTML comments look like `<!-- comment -->` in source."
        self.assertEqual(repo_build.clean_for_tts(cmt1), "HTML comments look like <!-- comment --> in source.")
        self.assertEqual(repo_build.clean_display_text(cmt1), "HTML comments look like <!-- comment --> in source.")
        cmt2 = "Comments start with `<!--` and continue to the end of the line."
        self.assertEqual(repo_build.clean_for_tts(cmt2), "Comments start with <!-- and continue to the end of the line.")
        self.assertEqual(repo_build.clean_display_text(cmt2), "Comments start with <!-- and continue to the end of the line.")

        # 2. <details> inside fenced code stays omitted, while line-1 fence after </summary> does not swallow body
        det_in_fence = "```html\n<details><summary>Demo</summary>Body</details>\n```\nAfter."
        self.assertEqual(repo_build.clean_for_tts(det_in_fence), "Code example in HTML omitted. After.")
        self.assertEqual(repo_build.clean_display_text(det_in_fence), "After.")

        line1_fence = "<details><summary>Code</summary>```python\nx = 1\n```\nImportant conclusion after code.</details>"
        self.assertEqual(
            repo_build.clean_for_tts(line1_fence),
            "Code. Code example in Python omitted. Important conclusion after code.",
        )
        self.assertEqual(
            repo_build.clean_display_text(line1_fence),
            "Code Important conclusion after code.",
        )
        same_line_close = "<details><summary>Code</summary>```python\nx = 1\n```</details>\nAfter."
        self.assertEqual(repo_build.clean_for_tts(same_line_close), "Code. Code example in Python omitted. After.")

        # 3. Single left-to-right pass for $$...$$ vs `...`
        bash_dd = "In bash, `echo $$` prints 5-3 and `kill $$` sends signal."
        self.assertEqual(repo_build.clean_for_tts(bash_dd), "In bash, echo $$ prints 5-3 and kill $$ sends signal.")
        self.assertEqual(repo_build.clean_display_text(bash_dd), "In bash, echo $$ prints 5-3 and kill $$ sends signal.")
        self.assertEqual(
            repo_build.clean_for_tts(r"$$\text{``hello''} + \text{``world''}$$"),
            '"hello" plus "world"',
        )
        # Single backtick inside display math must not break subsequent inline code span on the same line
        mixed = r"$$\text{`a}$$ and `code` here."
        self.assertEqual(repo_build.clean_for_tts(mixed), "a and code here.")
        self.assertEqual(repo_build.clean_display_text(mixed), r"$$\text{`a}$$ and code here.")

    def test_multipass_emphasis_escaped_asterisk_with_nested_italic(self) -> None:
        raw = r"*\*Note: *inner* text*"
        self.assertEqual(repo_build.clean_for_tts(raw), "Note: inner text")
        self.assertEqual(repo_build.clean_display_text(raw), "Note: inner text")
        self.assertEqual(repo_build.clean_for_tts(r"## *\*Note: *inner* text*"), "Note: inner text.")

    def test_control_char_sentinel_hygiene_empty_unclosed_delims_and_double_period(self) -> None:
        ctrl = "Text with \x02IC0\x02 and \x05AST\x05 and \x03 and \x00 and `code`."
        tts_out = repo_build.clean_for_tts(ctrl)
        disp_out = repo_build.clean_display_text(ctrl)
        self.assertEqual(tts_out, "Text with IC0 and AST and and and code.")
        self.assertEqual(disp_out, "Text with IC0 and AST and and and code.")
        self.assertFalse(re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", tts_out))
        self.assertFalse(re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", disp_out))

        self.assertEqual(repo_build.clean_for_tts("Here is a stray ` backtick."), "Here is a stray backtick.")
        self.assertEqual(repo_build.clean_for_tts("Formula $$x = 1 without closing."), "Formula x = 1 without closing.")
        self.assertEqual(repo_build.clean_for_tts("Empty $$$$ marker."), "Empty marker.")
        self.assertEqual(repo_build.clean_display_text("Empty $$$$ marker."), "Empty marker.")
        self.assertEqual(repo_build.clean_for_tts("Ratio 363 over 365 . . Student 23."), "Ratio 363 over 365. Student 23.")
        self.assertEqual(repo_build.clean_for_tts("Calm sunny days.. and shatters."), "Calm sunny days. and shatters.")

    def test_truncate_clean_rejects_dangling_markers_abbrs_unclosed_parens_and_quotes(self) -> None:
        # 1. Dangling MCQ option label "- D." must never be accepted as a sentence boundary
        mcq = (
            "Question stem about evolution. " + ("Context detail sentence. " * 4)
            + "- A. First option text. - B. Second option text. - C. Third option text. - D. Fourth option text goes further."
        )
        cut_mcq = repo_build.truncate_clean(mcq, len(mcq) - 25)
        self.assertFalse(re.search(r"(?:^|\s)-\s*[A-D]\.$", cut_mcq), f"Bad MCQ cut: {cut_mcq!r}")

        # 2. Dangling numbered list marker "2." rejected, while genuine decimal "0.20." IS accepted
        num_txt = "First complete sentence here. Second complete sentence ends nicely! 2. Long continuation text that goes way past the limit."
        cut_num = repo_build.truncate_clean(num_txt, 82)
        self.assertEqual(cut_num, "First complete sentence here. Second complete sentence ends nicely!")

        dec_txt = "First check the calibration curve carefully over all trials. The final error rate dropped to 0.20. Further details continue on and on."
        cut_dec = repo_build.truncate_clean(dec_txt, 105)
        self.assertTrue(cut_dec.endswith("0.20."), f"Genuine decimal sentence end should be kept: {cut_dec!r}")

        # 3. Abbreviations "vs.", "p.m.", "e.g." and unclosed "(" / '"' must be rejected
        abbr_vs = "First sentence is complete. Compute the expected payoff of One-Box vs. Two-Box and explain carefully why CDT differs."
        cut_vs = repo_build.truncate_clean(abbr_vs, 80)
        self.assertFalse(cut_vs.endswith("vs."), f"Bad vs. cut: {cut_vs!r}")

        abbr_pm = 'Lead sentence finishes cleanly. He writes: "Hypothesis: Sleep before 9:30 p.m. improves math scores!"'
        cut_pm = repo_build.truncate_clean(abbr_pm, 82)
        self.assertFalse(cut_pm.endswith("p.m."), f"Bad p.m. cut: {cut_pm!r}")
        self.assertEqual(cut_pm.count('"') % 2, 0, f"Unclosed quote: {cut_pm!r}")

        unclosed_paren = "Rate of beginners was 4x Varsity players ($80$ vs. $20$) in every single subgroup tested across the campus."
        cut_p = repo_build.truncate_clean(unclosed_paren, 55)
        self.assertEqual(cut_p.count("("), cut_p.count(")"), f"Unclosed paren: {cut_p!r}")

        # 4. Fallback space-truncation path must also keep "(" balanced
        fallback_p = "Even though vector p points in the exact same direction as vector q (cosine equals plus one with large magnitude difference)."
        cut_fb = repo_build.truncate_clean(fallback_p, 95)
        self.assertEqual(cut_fb.count("("), cut_fb.count(")"), f"Fallback unclosed paren: {cut_fb!r}")
        self.assertTrue(cut_fb.endswith("..."))


class TestStableFlashcardsAndGlossaryResolver(unittest.TestCase):
    def _make_synthetic_fixture(self) -> tuple[dict, dict, dict, list, dict, dict]:
        course_meta_map = {
            "rhetoric-writing-negotiation": {
                "slug": "rhetoric-writing-negotiation",
                "pillar": "pillar-5-society-economy-expression",
                "shortTitle": "Rhetoric",
                "contentDir": "content/demo-rwn",
                "glossaryFile": "synthesis/glossary.md",
                "glossaryHeading": "## Glossary",
                "disableInlineMath": False,
            },
            "demo-sci": {
                "slug": "demo-sci",
                "pillar": "pillar-2-physical-complex-systems",
                "shortTitle": "Demo Sci",
                "contentDir": "content/demo-sci",
                "glossaryFile": "part4_frontiers.md",
                "glossaryHeading": "## Glossary",
                "disableInlineMath": False,
            },
        }
        course_chapter_maps = {
            "rhetoric-writing-negotiation": {
                "rhetoric/02-ethos.md": "02-ethos",
                "writing/02-clarity.md": "02-clarity",
                "negotiation/03-batna.md": "03-batna",
                "synthesis/glossary.md": "glossary",
            },
            "demo-sci": {
                "01-foundations.md": "01-foundations",
                "part4_frontiers.md": "part4_frontiers",
            },
        }
        rwn_chs = [
            {"slug": "02-ethos", "relPath": "rhetoric/02-ethos.md", "chapterKind": "lesson", "_mdText": "# Ethos\n\n## Core\n\n**Arete** means moral character.\n"},
            {"slug": "02-clarity", "relPath": "writing/02-clarity.md", "chapterKind": "lesson", "_mdText": "# Clarity\n\nActive voice makes sentences clear.\n"},
            {"slug": "03-batna", "relPath": "negotiation/03-batna.md", "chapterKind": "lesson", "_mdText": "# BATNA\n\nAlways calculate your fallback plan.\n"},
            {"slug": "glossary", "relPath": "synthesis/glossary.md", "chapterKind": "glossary", "_mdText": "# Glossary\n"},
        ]
        sci_chs = [
            {
                "slug": "01-foundations",
                "relPath": "01-foundations.md",
                "chapterKind": "lesson",
                "_mdText": (
                    "# Foundations\n\n## Core\n\n**Entropy** measures disorder.\n\n"
                    "## Key Takeaways\n\n"
                    "- **Entropy:** Measures disorder in a closed system.\n"
                    "- **Conservation of Momentum:** means total momentum stays constant without outside forces.\n"
                ),
            },
            {
                "slug": "part4_frontiers",
                "relPath": "part4_frontiers.md",
                "chapterKind": "lesson",
                "_mdText": "# Frontiers\n\nA Latent Space compresses features tightly.\n\n## Glossary\n\n| **Latent Space** | Compressed space. |\n",
            },
        ]
        course_chapters_map = {
            "rhetoric-writing-negotiation": rwn_chs,
            "demo-sci": sci_chs,
        }
        unified_glossary = [
            {
                "id": "batna",
                "term": "BATNA",
                "normKey": "batna",
                "courses": ["rhetoric-writing-negotiation"],
                "pillars": ["pillar-5-society-economy-expression"],
                "isBridge": False,
                "entries": [{
                    "courseSlug": "rhetoric-writing-negotiation",
                    "courseTitle": "Rhetoric",
                    "pillar": "pillar-5-society-economy-expression",
                    "definition": "Best alternative to a negotiated agreement.",
                    "sourceRef": "Negotiation Ch. 3",
                    "chapterSlug": "glossary",
                }],
            },
            {
                "id": "clarity-rule",
                "term": "Clarity Rule",
                "normKey": "clarity rule",
                "courses": ["rhetoric-writing-negotiation"],
                "pillars": ["pillar-5-society-economy-expression"],
                "isBridge": False,
                "entries": [{
                    "courseSlug": "rhetoric-writing-negotiation",
                    "courseTitle": "Rhetoric",
                    "pillar": "pillar-5-society-economy-expression",
                    "definition": "Prefer concrete verbs over jargon.",
                    "sourceRef": "Writing Ch. 2",
                    "chapterSlug": "glossary",
                }],
            },
            {
                "id": "arete",
                "term": "Arete",
                "normKey": "arete",
                "courses": ["rhetoric-writing-negotiation"],
                "pillars": ["pillar-5-society-economy-expression"],
                "isBridge": False,
                "entries": [{
                    "courseSlug": "rhetoric-writing-negotiation",
                    "courseTitle": "Rhetoric",
                    "pillar": "pillar-5-society-economy-expression",
                    "definition": "Moral character and integrity.",
                    "sourceRef": "",
                    "chapterSlug": "glossary",
                }],
            },
            {
                "id": "latent-space",
                "term": "Latent Space",
                "normKey": "latent space",
                "courses": ["demo-sci"],
                "pillars": ["pillar-2-physical-complex-systems"],
                "isBridge": False,
                "entries": [{
                    "courseSlug": "demo-sci",
                    "courseTitle": "Demo Sci",
                    "pillar": "pillar-2-physical-complex-systems",
                    "definition": "Compressed space of hidden features.",
                    "sourceRef": "",
                    "chapterSlug": "part4_frontiers",
                }],
            },
            {
                "id": "entropy",
                "term": "Entropy",
                "normKey": "entropy",
                "courses": ["demo-sci"],
                "pillars": ["pillar-2-physical-complex-systems"],
                "isBridge": False,
                "entries": [{
                    "courseSlug": "demo-sci",
                    "courseTitle": "Demo Sci",
                    "pillar": "pillar-2-physical-complex-systems",
                    "definition": "Measure of disorder.",
                    "sourceRef": "Ch. 1",
                    "chapterSlug": "part4_frontiers",
                }],
            },
            {
                "id": "unmentioned-concept",
                "term": "Unmentioned Concept",
                "normKey": "unmentioned concept",
                "courses": ["demo-sci"],
                "pillars": ["pillar-2-physical-complex-systems"],
                "isBridge": False,
                "entries": [{
                    "courseSlug": "demo-sci",
                    "courseTitle": "Demo Sci",
                    "pillar": "pillar-2-physical-complex-systems",
                    "definition": "Appears nowhere in chapter text.",
                    "sourceRef": "",
                    "chapterSlug": "part4_frontiers",
                }],
            },
        ]
        mobile_extra = {
            ("batna", "rhetoric-writing-negotiation", "Best alternative to a negotiated agreement."): {
                "_rawTerm": "BATNA",
                "_rawDef": "Best alternative to a negotiated agreement.",
                "_mdLinks": ["../negotiation/03-batna.md"],
                "_colRef": "",
            },
            ("clarity rule", "rhetoric-writing-negotiation", "Prefer concrete verbs over jargon."): {
                "_rawTerm": "Clarity Rule",
                "_rawDef": "Prefer concrete verbs over jargon.",
                "_mdLinks": [],
                "_colRef": "",
            },
        }
        chapter_cards_map = {
            ("demo-sci", "01-foundations"): [{
                "id": "demo-sci:01-foundations:c0",
                "plainText": "Entropy measures disorder. Conservation of Momentum means total momentum stays constant.",
                "_rawMd": sci_chs[0]["_mdText"],
                "_charSpans": [(0, len(sci_chs[0]["_mdText"]))],
            }],
        }
        return course_meta_map, course_chapters_map, course_chapter_maps, unified_glossary, mobile_extra, chapter_cards_map

    def test_three_tier_glossary_resolver_all_tiers_and_track_prefixes(self) -> None:
        cmeta, cchs, cmaps, ugl, mextra, _ = self._make_synthetic_fixture()
        resolved, tiers = repo_build.resolve_glossary_chapters(ugl, mextra, cmeta, cchs, cmaps)
        by_id = {g["id"]: g["entries"][0]["introducedChapterSlug"] for g in resolved}
        # Tier 1A (.md link)
        self.assertEqual(by_id["batna"], "03-batna")
        # Tier 1B (track-prefixed Writing Ch. 2 -> writing/02-clarity.md, NOT rhetoric/02-ethos.md!)
        self.assertEqual(by_id["clarity-rule"], "02-clarity")
        # Tier 2 (bold mention in rhetoric/02-ethos.md)
        self.assertEqual(by_id["arete"], "02-ethos")
        # Tier 2C (embedded-glossary lesson pre-glossary prose in part4_frontiers.md)
        self.assertEqual(by_id["latent-space"], "part4_frontiers")
        # Tier 1B (Ch. 1 -> 01-foundations)
        self.assertEqual(by_id["entropy"], "01-foundations")
        # Tier 3 (null fallback)
        self.assertIsNone(by_id["unmentioned-concept"])
        self.assertEqual(tiers["T1_link"], 1)
        self.assertEqual(tiers["T1_ref"], 2)
        self.assertEqual(tiers["T3_null"], 1)

    def test_stable_content_hashed_ids_invariant_to_insertions(self) -> None:
        cmeta, cchs, cmaps, ugl, mextra, ccmap = self._make_synthetic_fixture()
        mg1, _ = repo_build.resolve_glossary_chapters(ugl, mextra, cmeta, cchs, cmaps)
        fcs1 = repo_build.build_mobile_flashcards(mg1, ugl, mextra, cmeta, cchs, ccmap)
        ids1 = {c["id"] for c in fcs1}

        # Insert a brand-new glossary term at index 0
        ugl2 = deepcopy(ugl)
        ugl2.insert(0, {
            "id": "aaa-inserted",
            "term": "AAA Inserted",
            "normKey": "aaa inserted",
            "courses": ["demo-sci"],
            "pillars": ["pillar-2-physical-complex-systems"],
            "isBridge": False,
            "entries": [{
                "courseSlug": "demo-sci",
                "courseTitle": "Demo Sci",
                "pillar": "pillar-2-physical-complex-systems",
                "definition": "Newly inserted term to verify ID stability.",
                "sourceRef": "Ch. 1",
                "chapterSlug": "part4_frontiers",
            }],
        })
        mg2, _ = repo_build.resolve_glossary_chapters(ugl2, mextra, cmeta, cchs, cmaps)
        fcs2 = repo_build.build_mobile_flashcards(mg2, ugl2, mextra, cmeta, cchs, ccmap)
        ids2 = {c["id"] for c in fcs2}
        # Every single previously emitted ID MUST remain 100% identical
        self.assertTrue(ids1.issubset(ids2))
        self.assertEqual(ids2 - ids1, {"gl:aaa-inserted"})

    def test_neuroscience_quizzes_emits_both_48_mcqs_and_48_flashcards(self) -> None:
        manifest = json.loads((REPO_ROOT / "courses.json").read_text(encoding="utf-8"))
        neuro = next(c for c in manifest["courses"] if c["slug"] == "neuroscience")
        cmap = {rel: repo_build.chapter_slug_from_rel(rel) for rel in neuro["chapterOrder"]}
        chs = [
            {
                "slug": cmap[rel],
                "relPath": rel,
                "chapterKind": repo_build.classify_chapter_kind(rel, rel, rel == neuro["glossaryFile"]),
                "_mdText": "",
            }
            for rel in neuro["chapterOrder"]
        ]
        fcs = repo_build.build_mobile_flashcards(
            [], [], {}, {"neuroscience": neuro}, {"neuroscience": chs}, {}
        )
        mcqs = [c for c in fcs if c["id"].startswith("qz:neuroscience:") and not c["id"].startswith("qz:neuroscience:fc:")]
        concept_fcs = [c for c in fcs if c["id"].startswith("qz:neuroscience:fc:")]
        self.assertEqual(len(mcqs), 48)
        self.assertEqual(len(concept_fcs), 48)
        self.assertTrue(all(len(c["linkedChapters"]) == 1 for c in fcs))

    def test_extract_preceding_prompt_v2_skips_hint_and_filters_selfchecks(self) -> None:
        md = (
            "# Quiz Chapter\n\n"
            "## Practice\n\n"
            "**Question 1:** A ball is dropped from 20 meters.\n"
            "1. How long does it fall?\n"
            "2. What is its final speed?\n\n"
            "<details><summary>Hint</summary>Use $h = \\frac{1}{2}gt^2$.</details>\n\n"
            "<details><summary>Show Answer & Why</summary>It falls for about 2 seconds and hits at 20 m/s.</details>\n\n"
            "<details><summary>Go Deeper: Air Resistance</summary>Drag scales with $v^2$.</details>\n"
        )
        cmeta = {
            "demo-phys": {
                "slug": "demo-phys",
                "pillar": "pillar-2-physical-complex-systems",
                "shortTitle": "Demo Phys",
                "contentDir": "content/demo",
                "glossaryFile": "g.md",
                "glossaryHeading": "## Glossary",
                "disableInlineMath": False,
            }
        }
        cchs = {"demo-phys": [{"slug": "01-motion", "relPath": "01-motion.md", "chapterKind": "lesson", "_mdText": md}]}
        ccmap = {("demo-phys", "01-motion"): [{"id": "demo-phys:01-motion:c0", "plainText": md, "_rawMd": md, "_charSpans": [(0, len(md))]}]}
        fcs = repo_build.build_mobile_flashcards([], [], {}, cmeta, cchs, ccmap)
        scs = [c for c in fcs if c["kind"] == "selfcheck"]
        # Must emit ONLY the single Q&A card (excluding Hint and Go Deeper) and preserve multi-part prompt
        self.assertEqual(len(scs), 1)
        self.assertIn("How long does it fall?", scs[0]["front"])
        self.assertIn("What is its final speed?", scs[0]["front"])
        self.assertNotIn("Hint", scs[0]["front"])
        self.assertEqual(scs[0]["microCardId"], "demo-phys:01-motion:c0")

    def test_takeaway_deduplicates_against_glossary_and_completes_verbs(self) -> None:
        cmeta, cchs, cmaps, ugl, mextra, ccmap = self._make_synthetic_fixture()
        mg, _ = repo_build.resolve_glossary_chapters(ugl, mextra, cmeta, cchs, cmaps)
        fcs = repo_build.build_mobile_flashcards(mg, ugl, mextra, cmeta, cchs, ccmap)
        tks = [c for c in fcs if c["kind"] == "takeaway"]
        # "Entropy" is deduplicated against demo-sci glossary; only Conservation of Momentum remains
        self.assertEqual(len(tks), 1)
        self.assertEqual(tks[0]["front"], "Conservation of Momentum")
        # Grammatical verb completion prepends front before "means ..."
        self.assertTrue(tks[0]["back"].startswith("Conservation of Momentum means "))
        self.assertEqual(tks[0]["unlockScope"], "micro_card")
        self.assertEqual(tks[0]["microCardId"], "demo-sci:01-foundations:c0")

    def test_extract_course_glossary_nested_link_refs_clean_for_mobile(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            cdir = Path(tmp)
            wh_md = (
                "# Glossary\n\n## Master Glossary\n\n"
                "- **Abolitionism** *([Module 06](06_revolutions.md))*: The organized moral struggle against slavery.\n"
                "- **Caliphate** *([Module 04](04_empires.md))*: An Islamic political state led by a *caliph*.\n"
            )
            (cdir / "glossary.md").write_text(wh_md, encoding="utf-8")
            course_wh = {
                "slug": "world-history",
                "shortTitle": "World History",
                "pillar": "pillar-5-society-economy-expression",
                "glossaryFile": "glossary.md",
                "glossaryHeading": "## Master Glossary",
            }
            entries_wh = repo_build.extract_course_glossary(course_wh, cdir, {"glossary.md": "glossary"})
            self.assertEqual(len(entries_wh), 2)
            for e in entries_wh:
                self.assertFalse(e["_rawDef"].startswith((")*", "):", ")")))
                disp = repo_build.clean_display_text(e["_rawDef"])
                self.assertFalse(disp.startswith((")*", "):", ")")))
                self.assertNotIn("*caliph", disp)

            ih_md = (
                "# Glossary\n\n## Master Glossary\n\n"
                "### Accountability\n"
                "- **Definition:** Checks that force power-holders to answer for actions.\n"
                "- **Historical Example:** Constitutional democracies with courts ([Part 1](./01.md), [Part 6](./06.md)).\n"
            )
            (cdir / "ih_glossary.md").write_text(ih_md, encoding="utf-8")
            course_ih = {
                "slug": "institutional-history",
                "shortTitle": "Institutional History",
                "pillar": "pillar-5-society-economy-expression",
                "glossaryFile": "ih_glossary.md",
                "glossaryHeading": "## Master Glossary",
            }
            entries_ih = repo_build.extract_course_glossary(course_ih, cdir, {"ih_glossary.md": "ih_glossary"})
            self.assertEqual(len(entries_ih), 1)
            self.assertNotIn("Part 1", repo_build.clean_display_text(entries_ih[0]["_rawDef"]))

    def test_extract_preceding_prompt_v2_keeps_mcq_and_table_question_stems(self) -> None:
        mcq_md = (
            "---\n\n"
            "### Q2. The Missing Ingredient in V-I-S-T *(Intuition Check)*\n"
            "Suppose a population of beetles varies dramatically in shell hardness, and birds eat soft-shelled beetles twice as often. "
            "However, shell hardness is caused 100% by larval diet with zero genetic difference.\n\n"
            "What happens to the *average genetic shell hardness* of the next generation?\n\n"
            "- **A.** It increases rapidly because birds eliminated almost every soft-shelled beetle in the meadow.\n"
            "- **B.** It does not evolve at all, because the surviving trait was not heritable across generations.\n"
            "- **C.** It decreases rapidly because calcium-rich leaves will soon run out across the habitat.\n"
            "- **D.** The soft-shelled survivors will mutate hard shells before laying their eggs next spring.\n\n"
            "<details><summary>Show Answer & Explanation</summary>Correct Answer: B.</details>\n"
        )
        anchor = mcq_md.index("<details>")
        prompt = repo_build.extract_preceding_prompt_v2(mcq_md, anchor, 0)
        self.assertIn("Q2. The Missing Ingredient", prompt)
        self.assertIn("larval diet", prompt)
        self.assertIn("What happens to the", prompt)

        tbl_md = (
            "---\n\n"
            "### Pause & Try It, Ryan! #1: The Ice Cream Cart Showdown\n\n"
            "You and Maya each run an ice cream cart at the park. Pick Normal Price or Discount Sale:\n\n"
            "| Ryan \\ Maya | Normal Price | Discount Sale |\n"
            "| :--- | :---: | :---: |\n"
            "| **Normal Price** | `(8, 8)` | `(3, 10)` |\n"
            "| **Discount Sale** | `(10, 3)` | `(5, 5)` |\n\n"
            "1. Does Ryan have a strictly dominant strategy across both columns of the payoff matrix?\n"
            "2. What outcome will rational players end up in once both choose their best responses?\n"
            "3. Notice anything painful about that outcome compared to charging Normal Price together?\n\n"
            "<details><summary>Tap to reveal step-by-step answer</summary>Both pick Discount Sale.</details>\n"
        )
        t_anchor = tbl_md.index("<details>")
        t_prompt = repo_build.extract_preceding_prompt_v2(tbl_md, t_anchor, 0)
        self.assertIn("Ice Cream Cart Showdown", t_prompt)
        self.assertIn("You and Maya each run an ice cream cart", t_prompt)

    def test_long_mcq_selfcheck_prompt_keeps_all_four_options_under_1400_cap(self) -> None:
        long_mcq_md = (
            "# Master Quiz\n\n"
            "---\n\n"
            "### Q29. Stickleback Armor Loss *(Evo-Devo Case Study)*\n"
            "Marine threespine sticklebacks have prominent pelvic spines that defend against predatory fish, "
            "whereas freshwater sticklebacks that colonized post-glacial lakes independently lost their pelvic spines "
            "multiple times. Genetic mapping reveals that the coding region of the Pitx1 gene is identical in marine "
            "and freshwater fish, yet Pitx1 is never expressed in the developing freshwater pelvis.\n\n"
            "Which mechanism best explains this evolutionary transition?\n\n"
            "- **A.** Lake fish chewed off each other's spines and passed the acquired injury down to their fry.\n"
            "- **B.** Deletion of a tissue-specific cis-regulatory enhancer switched off Pitx1 only in the pelvis.\n"
            "- **C.** Complete deletion of the entire Pitx1 protein-coding gene across all body tissues simultaneously.\n"
            "- **D.** Random genetic drift with zero difference in predation or calcium availability in freshwater.\n\n"
            "<details><summary>Show Answer & Explanation</summary>\n"
            "- **Correct Answer: B**\n"
            "- **Why It's Right:** Regulatory enhancer evolution avoids lethal pleiotropy.\n"
            "</details>\n"
        )
        cmeta = {
            "demo-evo": {
                "slug": "demo-evo", "pillar": "pillar-3-life-evolution-biosphere",
                "shortTitle": "Evo Bio", "contentDir": "content/de",
                "glossaryFile": "g.md", "glossaryHeading": "## Glossary", "disableInlineMath": False,
            }
        }
        cchs = {"demo-evo": [{"slug": "quiz", "relPath": "quiz.md", "chapterKind": "workbook", "_mdText": long_mcq_md}]}
        ccmap = {("demo-evo", "quiz"): [{"id": "demo-evo:quiz:c0", "plainText": long_mcq_md, "_rawMd": long_mcq_md, "_charSpans": [(0, len(long_mcq_md))]}]}
        fcs = repo_build.build_mobile_flashcards([], [], {}, cmeta, cchs, ccmap)
        scs = [c for c in fcs if c["kind"] == "selfcheck"]
        self.assertEqual(len(scs), 1)
        for opt_phrase in ("chewed off", "cis-regulatory enhancer", "entire Pitx1 protein-coding", "Random genetic drift"):
            self.assertIn(opt_phrase, scs[0]["front"])
            self.assertIn(opt_phrase, scs[0]["frontTts"])

    def test_cross_domain_bridge_canonical_term_and_front_tts_alignment(self) -> None:
        cmeta = {
            "computation-info": {
                "slug": "computation-info", "pillar": "pillar-1-formal-engines",
                "shortTitle": "Comp & Info", "contentDir": "content/ci",
                "glossaryFile": "g.md", "glossaryHeading": "## Glossary", "disableInlineMath": False,
            },
            "chemistry": {
                "slug": "chemistry", "pillar": "pillar-2-physical-complex-systems",
                "shortTitle": "Chemistry", "contentDir": "content/ch",
                "glossaryFile": "g.md", "glossaryHeading": "## Glossary", "disableInlineMath": False,
            },
        }
        cmaps = {"computation-info": {"01.md": "01", "g.md": "g"}, "chemistry": {"01.md": "01", "g.md": "g"}}
        cchs = {
            "computation-info": [{"slug": "01", "relPath": "01.md", "chapterKind": "lesson", "_mdText": "Reduction and Neuron."}],
            "chemistry": [{"slug": "01", "relPath": "01.md", "chapterKind": "lesson", "_mdText": "Reduction and Activation Energy."}],
        }
        ugl = [
            {
                "id": "reduction", "term": "Reduction", "normKey": "reduction",
                "courses": ["computation-info", "chemistry"],
                "pillars": ["pillar-1-formal-engines", "pillar-2-physical-complex-systems"],
                "isBridge": True,
                "entries": [
                    {"courseSlug": "computation-info", "courseTitle": "Comp & Info", "pillar": "pillar-1-formal-engines", "definition": "Translating A to B.", "sourceRef": "Ch. 1", "chapterSlug": "g"},
                    {"courseSlug": "chemistry", "courseTitle": "Chemistry", "pillar": "pillar-2-physical-complex-systems", "definition": "Gain of electrons.", "sourceRef": "Ch. 1", "chapterSlug": "g"},
                ],
            },
            {
                "id": "activation-energy", "term": "Activation Energy ($Ea$)", "normKey": "activation energy",
                "courses": ["chemistry"], "pillars": ["pillar-2-physical-complex-systems"], "isBridge": False,
                "entries": [
                    {"courseSlug": "chemistry", "courseTitle": "Chemistry", "pillar": "pillar-2-physical-complex-systems", "definition": "Minimum barrier energy.", "sourceRef": "Ch. 1", "chapterSlug": "g"},
                ],
            },
        ]
        mextra = {
            ("reduction", "computation-info", "Translating A to B."): {
                "_rawTerm": r"Reduction ($A \le B$ or $A \le_p B$)", "_rawDef": "Translating A to B.", "_mdLinks": [], "_colRef": "",
            },
            ("reduction", "chemistry", "Gain of electrons."): {
                "_rawTerm": "Reduction", "_rawDef": "Gain of electrons.", "_mdLinks": [], "_colRef": "",
            },
            ("activation energy", "chemistry", "Minimum barrier energy."): {
                "_rawTerm": r"Activation Energy ($E_a$)", "_rawDef": "Minimum barrier energy.", "_mdLinks": [], "_colRef": "",
            },
        }
        mg, _ = repo_build.resolve_glossary_chapters(ugl, mextra, cmeta, cchs, cmaps)
        by_id = {g["id"]: g for g in mg}
        self.assertEqual(by_id["reduction"]["term"], "Reduction")
        self.assertEqual(by_id["activation-energy"]["term"], r"Activation Energy ($E_a$)")
        fcs = repo_build.build_mobile_flashcards(mg, ugl, mextra, cmeta, cchs, {})
        fc_by_id = {c["id"]: c for c in fcs}
        self.assertEqual(fc_by_id["gl:reduction"]["front"], "Reduction")
        self.assertEqual(fc_by_id["gl:reduction"]["frontTts"], "Reduction")
        self.assertEqual(fc_by_id["gl:activation-energy"]["frontTts"], "Activation Energy (E sub a)")

    def test_takeaway_lowercase_and_comma_continuation_prepending(self) -> None:
        md = (
            "# Relativity\n\n## Key Takeaways\n\n"
            "- **Asymptotic notation** compares pure growth families independent of hardware speed.\n"
            "- **Einstein's Field Equations**, $G_{\\mu\\nu} = T_{\\mu\\nu}$, link spacetime curvature directly to energy and momentum.\n"
        )
        cmeta = {
            "demo-phys": {
                "slug": "demo-phys", "pillar": "pillar-2-physical-complex-systems",
                "shortTitle": "Demo Phys", "contentDir": "content/dp",
                "glossaryFile": "g.md", "glossaryHeading": "## Glossary", "disableInlineMath": False,
            }
        }
        cchs = {"demo-phys": [{"slug": "01-rel", "relPath": "01-rel.md", "chapterKind": "lesson", "_mdText": md}]}
        ccmap = {("demo-phys", "01-rel"): [{"id": "demo-phys:01-rel:c0", "plainText": md, "_rawMd": md, "_charSpans": [(0, len(md))]}]}
        fcs = repo_build.build_mobile_flashcards([], [], {}, cmeta, cchs, ccmap)
        tks = {c["front"]: c for c in fcs if c["kind"] == "takeaway"}
        self.assertTrue(tks["Asymptotic notation"]["back"].startswith("Asymptotic notation compares "))
        self.assertTrue(tks["Einstein's Field Equations"]["back"].startswith("Einstein's Field Equations, $G_{\\mu\\nu}"))

    def test_three_way_identical_selfcheck_prompt_collision_proofing(self) -> None:
        repeated_qa = (
            "---\n\n**Question:** What is the invariant energy conservation quantity here?\n\n"
            "<details><summary>Show Answer</summary>" + ("A" * 90) + " exact same prefix and body.</details>\n\n"
        )
        md = "# Collisions\n\n## Practice\n\n" + (repeated_qa * 3)
        cmeta = {
            "demo-c": {
                "slug": "demo-c", "pillar": "pillar-1-formal-engines",
                "shortTitle": "Demo C", "contentDir": "content/dc",
                "glossaryFile": "g.md", "glossaryHeading": "## Glossary", "disableInlineMath": False,
            }
        }
        cchs = {"demo-c": [{"slug": "01-col", "relPath": "01-col.md", "chapterKind": "lesson", "_mdText": md}]}
        ccmap = {("demo-c", "01-col"): [{"id": "demo-c:01-col:c0", "plainText": md, "_rawMd": md, "_charSpans": [(0, len(md))]}]}
        fcs = repo_build.build_mobile_flashcards([], [], {}, cmeta, cchs, ccmap)
        scs = [c for c in fcs if c["kind"] == "selfcheck"]
        self.assertEqual(len(scs), 3)
        self.assertEqual(len({c["id"] for c in scs}), 3)

    def test_build_mobile_flashcards_hermetic_repo_root(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            fake_root = Path(tmp)
            qpath = fake_root / "content" / "neuro" / "quizzes.json"
            qpath.parent.mkdir(parents=True)
            qpath.write_text(
                json.dumps({
                    "chapters": [{
                        "part": 1,
                        "questions": [{
                            "question": "Hermetic synthetic neuro question?",
                            "options": ["Opt A", "Opt B"],
                            "answerIndex": 1,
                            "explanation": "Opt B is right.",
                        }],
                    }],
                    "flashcards": [{
                        "part": 1,
                        "term": "Hermetic Synapse",
                        "simple": "Junction between neurons.",
                        "detail": "Transmits chemical or electrical signals.",
                        "category": "Core",
                    }],
                }),
                encoding="utf-8",
            )
            cmeta = {
                "neuroscience": {
                    "slug": "neuroscience", "pillar": "pillar-3-life-evolution-biosphere",
                    "shortTitle": "Neuroscience", "contentDir": "content/neuro",
                    "quizFile": "quizzes.json", "glossaryFile": "g.md",
                    "glossaryHeading": "## Glossary", "disableInlineMath": False,
                }
            }
            cchs = {"neuroscience": [{"slug": "01-intro", "relPath": "01-intro.md", "chapterKind": "lesson", "_mdText": ""}]}
            fcs = repo_build.build_mobile_flashcards([], [], {}, cmeta, cchs, {}, repo_root=fake_root)
            self.assertEqual(len(fcs), 2)
            self.assertTrue(any(c["front"] == "Hermetic synthetic neuro question?" for c in fcs))
            self.assertTrue(any(c["front"] == "Hermetic Synapse" for c in fcs))


class TestMobileManifestAndSerialization(unittest.TestCase):
    def test_compute_manifest_content_hash_order_invariant_and_exact(self) -> None:
        f_a = {
            "b.json": {"sha256": "2222", "bytes": 10},
            "a.json": {"sha256": "1111", "bytes": 5},
        }
        f_b = {
            "a.json": {"sha256": "1111", "bytes": 5},
            "b.json": {"sha256": "2222", "bytes": 10},
        }
        expected = hashlib.sha256(b"a.json:1111\nb.json:2222\n").hexdigest()
        self.assertEqual(repo_build.compute_manifest_content_hash(f_a), expected)
        self.assertEqual(repo_build.compute_manifest_content_hash(f_b), expected)

    def test_write_json_deterministic_compact_and_pretty_match_disk_bytes(self) -> None:
        payload = {"b": 2, "a": "café", "list": [1, 2, 3]}
        with tempfile.TemporaryDirectory() as tmp:
            p1 = Path(tmp) / "compact.json"
            p2 = Path(tmp) / "pretty.json"
            h1, n1 = repo_build.write_json_deterministic(p1, payload, pretty=False)
            h2, n2 = repo_build.write_json_deterministic(p2, payload, pretty=True)
            b1 = p1.read_bytes()
            b2 = p2.read_bytes()
            self.assertEqual(len(b1), n1)
            self.assertEqual(hashlib.sha256(b1).hexdigest(), h1)
            self.assertEqual(len(b2), n2)
            self.assertEqual(hashlib.sha256(b2).hexdigest(), h2)
            self.assertTrue(b1.endswith(b"\n") and b"\r" not in b1)
            self.assertIn("café".encode("utf-8"), b1)
            self.assertLess(n1, n2)

    def test_enumerate_lab_files_excludes_junk_and_counts_71_on_repo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "labs" / "alpha").mkdir(parents=True)
            (root / "labs" / "__pycache__").mkdir(parents=True)
            (root / "labs" / ".hidden").mkdir(parents=True)
            (root / "labs" / "embed-bridge.js").write_text("ok", encoding="utf-8")
            (root / "labs" / "alpha" / "index.html").write_text("ok", encoding="utf-8")
            (root / "labs" / "alpha" / ".DS_Store").write_text("junk", encoding="utf-8")
            (root / "labs" / "alpha" / "Thumbs.db").write_text("junk", encoding="utf-8")
            (root / "labs" / "alpha" / "temp.pyc").write_bytes(b"00")
            (root / "labs" / "__pycache__" / "x.pyc").write_bytes(b"00")
            (root / "labs" / ".hidden" / "secret.js").write_text("junk", encoding="utf-8")
            found = repo_build.enumerate_lab_files(root)
            self.assertEqual([rel for rel, _ in found], ["labs/alpha/index.html", "labs/embed-bridge.js"])

        live_labs = repo_build.enumerate_lab_files(REPO_ROOT)
        self.assertEqual(len(live_labs), 71)
        self.assertTrue(all(rel.startswith("labs/") and "\\" not in rel for rel, _ in live_labs))

    def test_build_mobile_bridges_enriches_without_mutating_graph_data(self) -> None:
        graph_data = {
            "bridges": [{
                "id": "br-entropy",
                "title": "Entropy",
                "summary": "Order and information.",
                "courses": ["physics", "comp"],
                "links": [
                    {"courseSlug": "physics", "chapterSlug": "01-thermo", "chapterTitle": "Thermodynamics"},
                    {"courseSlug": "comp", "chapterSlug": "", "chapterTitle": ""},
                ],
            }]
        }
        snapshot = deepcopy(graph_data)
        cmeta = {
            "physics": {"shortTitle": "Physics", "pillar": "pillar-2-physical-complex-systems"},
            "comp": {"shortTitle": "Computing", "pillar": "pillar-1-formal-engines"},
        }
        enriched = repo_build.build_mobile_bridges(graph_data, cmeta)
        # Original graph_data MUST NOT be mutated
        self.assertEqual(graph_data, snapshot)
        links = enriched["bridges"][0]["links"]
        self.assertEqual(links[0]["courseTitle"], "Physics")
        self.assertEqual(links[0]["pillar"], "pillar-2-physical-complex-systems")
        self.assertEqual(links[1]["courseTitle"], "Computing")
        self.assertEqual(links[1]["chapterSlug"], "")

    def test_stale_course_json_pruned_and_no_timestamps_in_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "mobile"
            stale_file = out_dir / "courses" / "obsolete-course.json"
            stale_file.parent.mkdir(parents=True)
            stale_file.write_text("{}", encoding="utf-8")
            stale_root = out_dir / "stale-extra.json"
            stale_root.write_text("{}", encoding="utf-8")

            fake_repo = Path(tmp) / "repo"
            (fake_repo / "labs" / "demo").mkdir(parents=True)
            (fake_repo / "labs" / "demo" / "index.html").write_text("<html></html>", encoding="utf-8")

            manifest = {
                "site": {"title": "Demo", "subtitle": "Sub", "version": "1.0.0"},
                "pillars": [{"id": "p1", "title": "P1", "courses": ["demo"]}],
                "courses": [{
                    "slug": "demo",
                    "pillar": "p1",
                    "title": "Demo",
                    "shortTitle": "Demo",
                    "tagline": "Tag",
                    "contentDir": "content/demo",
                    "labTitle": "Lab",
                    "labDescription": "Desc",
                    "labType": "embedded-tab",
                    "glossaryFile": "01-intro.md",
                    "glossaryHeading": "## Glossary",
                    "prerequisites": [],
                    "chapterOrder": ["01-intro.md"],
                }],
                "learningPaths": [],
            }
            cmeta = {"demo": manifest["courses"][0]}
            md = "# Intro\n\n## Core\n\nHello world from demo course.\n"
            comp = repo_build.MarkdownCompiler("demo", "01-intro.md", {"01-intro.md": "01-intro"})
            ch_html, ch_toc = comp.compile(md)
            cchs = {
                "demo": [{
                    "index": 1,
                    "slug": "01-intro",
                    "relPath": "01-intro.md",
                    "section": "",
                    "courseSlug": "demo",
                    "pillar": "p1",
                    "title": "Intro",
                    "summary": "Hello world",
                    "chapterKind": "lesson",
                    "wordCount": 6,
                    "readMinutes": 2,
                    "toc": ch_toc,
                    "html": ch_html,
                    "relatedChapters": [],
                    "_mdText": md,
                }]
            }
            res = repo_build.build_mobile_exports(
                manifest,
                cmeta,
                cchs,
                {"demo": {"01-intro.md": "01-intro"}},
                [],
                {},
                {"bridges": []},
                output_dir=out_dir,
                repo_root=fake_repo,
            )
            self.assertFalse(stale_file.exists())
            self.assertFalse(stale_root.exists())
            m = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(m["schemaVersion"], 1)
            for forbidden in ("builtAt", "generatedAt", "timestamp", "createdAt", "updatedAt"):
                self.assertNotIn(forbidden, m)
            self.assertIn("labs/demo/index.html", m["files"])
            self.assertEqual(res["manifest"]["contentHash"], m["contentHash"])


if __name__ == "__main__":
    unittest.main()
