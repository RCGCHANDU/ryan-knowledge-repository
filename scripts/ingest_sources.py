#!/usr/bin/env python3
"""Copy all 13 courses' Markdown chapters and interactive lab runtimes cleanly
from the untouched original scratch directories into the unified repository.
"""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path

SKIP_MD = {"COMPLETE_TEXTBOOK.md", "master-guide-draft.md"}

COURSE_SPECS = [
    # Pillar I — Formal & Analytical Engines
    {
        "slug": "mathematics",
        "pillar": "pillar-1-formal-engines",
        "src_dir": "complete-mathematics-for-ryan",
        "extra_content": [],
        "lab_src_subdir": "atlas",
        "lab_files": ["index.html", "app.js", "labs.js", "content-data.js", "styles.css"],
        "lab_rename": {},
    },
    {
        "slug": "computation-info",
        "pillar": "pillar-1-formal-engines",
        "src_dir": "computation-and-information-theory",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": [
            "index.html",
            "app.js",
            "book_data.js",
            "styles.css",
            "labs/comp_labs.js",
            "labs/info_labs.js",
        ],
        "lab_rename": {},
    },
    {
        "slug": "probability-causality-decisions",
        "pillar": "pillar-1-formal-engines",
        "src_dir": "ryan-probability-causality-decisions",
        "extra_content": [],
        "lab_src_subdir": "interactive",
        "lab_files": [
            "index.html",
            "app.js",
            "chapters-data.js",
            "labs-probability.js",
            "labs-causality.js",
            "labs-decisions.js",
            "styles.css",
        ],
        "lab_rename": {},
    },
    {
        "slug": "game-theory",
        "pillar": "pillar-1-formal-engines",
        "src_dir": "ryan-game-theory-academy",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["playground.html"],
        "lab_rename": {"playground.html": "index.html"},
    },
    # Pillar II — Physical & Complex Systems
    {
        "slug": "theoretical-physics",
        "pillar": "pillar-2-physical-complex-systems",
        "src_dir": "theoretical-physics-for-ryan",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["index.html", "app.js", "chapters_data.js", "labs.js", "styles.css"],
        "lab_rename": {},
    },
    {
        "slug": "systems-dynamics",
        "pillar": "pillar-2-physical-complex-systems",
        "src_dir": "systems-dynamics-for-ryan",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["lab.html"],
        "lab_rename": {"lab.html": "index.html"},
    },
    # Pillar III — Mind, Brain & Truth
    {
        "slug": "neuroscience",
        "pillar": "pillar-3-mind-brain-truth",
        "src_dir": "complete-neuroscience-for-ryan",
        "extra_content": ["quizzes.json"],
        "lab_src_subdir": "web",
        "lab_files": ["index.html", "app.js", "data.js", "styles.css"],
        "lab_rename": {},
    },
    {
        "slug": "psychology",
        "pillar": "pillar-3-mind-brain-truth",
        "src_dir": "complete-psychology-for-ryan",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["index.html"],
        "lab_rename": {},
    },
    {
        "slug": "cognitive-epistemology",
        "pillar": "pillar-3-mind-brain-truth",
        "src_dir": "ryan-mind-and-truth",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["index.html"],
        "lab_rename": {},
    },
    {
        "slug": "philosophy",
        "pillar": "pillar-3-mind-brain-truth",
        "src_dir": "complete-philosophy-for-ryan",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["philosophy-explorer.html"],
        "lab_rename": {"philosophy-explorer.html": "index.html"},
    },
    # Pillar IV — Society, History & Expression
    {
        "slug": "world-history",
        "pillar": "pillar-4-society-history-expression",
        "src_dir": "ryan-complete-history",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["ryan_history_hub.html"],
        "lab_rename": {"ryan_history_hub.html": "index.html"},
    },
    {
        "slug": "institutional-history",
        "pillar": "pillar-4-society-history-expression",
        "src_dir": "history-institutional-dynamics",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["study_hub.html"],
        "lab_rename": {"study_hub.html": "index.html"},
    },
    {
        "slug": "rhetoric-writing-negotiation",
        "pillar": "pillar-4-society-history-expression",
        "src_dir": "ryans-mastery-guide",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["practice-lab.html"],
        "lab_rename": {"practice-lab.html": "index.html"},
    },
]


def ingest(source_root: Path, repo_root: Path) -> None:
    total_md = 0
    total_lab_files = 0

    for spec in COURSE_SPECS:
        src_course = source_root / spec["src_dir"]
        if not src_course.is_dir():
            raise FileNotFoundError(f"Missing source directory: {src_course}")

        dst_content = repo_root / "content" / spec["pillar"] / spec["slug"]
        dst_labs = repo_root / "labs" / spec["slug"]
        dst_content.mkdir(parents=True, exist_ok=True)
        dst_labs.mkdir(parents=True, exist_ok=True)

        # Copy all Markdown chapters preserving relative subdirectories
        course_md = 0
        for root, dirs, files in os.walk(src_course):
            dirs[:] = sorted([d for d in dirs if d not in ("__pycache__", "node_modules", ".git")])
            for fname in sorted(files):
                if not fname.endswith(".md") or fname in SKIP_MD:
                    continue
                src_file = Path(root) / fname
                rel = src_file.relative_to(src_course)
                dst_file = dst_content / rel
                dst_file.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_file, dst_file)
                course_md += 1
                total_md += 1

        # Copy extra structured data files (e.g. neuroscience/quizzes.json)
        for extra in spec["extra_content"]:
            src_extra = src_course / extra
            if not src_extra.is_file():
                raise FileNotFoundError(f"Missing extra content file: {src_extra}")
            dst_extra = dst_content / extra
            dst_extra.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_extra, dst_extra)

        # Copy interactive lab runtime files
        lab_base = src_course / spec["lab_src_subdir"]
        for rel_str in spec["lab_files"]:
            src_lab = lab_base / rel_str
            if not src_lab.is_file():
                raise FileNotFoundError(f"Missing lab file: {src_lab}")
            dst_rel = spec["lab_rename"].get(rel_str, rel_str)
            dst_lab = dst_labs / dst_rel
            dst_lab.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_lab, dst_lab)
            total_lab_files += 1

        print(f"  {spec['slug']:32s} -> {course_md:2d} md, {len(spec['lab_files']):2d} lab files")

    print(f"\nIngested {len(COURSE_SPECS)} courses: {total_md} Markdown files, {total_lab_files} lab files.")
    if total_md != 174:
        raise AssertionError(f"Expected 174 Markdown files, got {total_md}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest 13 courses into ryan-knowledge-repository.")
    parser.add_argument(
        "--source-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent.parent,
        help="Root directory containing the 13 original course folders",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Target ryan-knowledge-repository root",
    )
    args = parser.parse_args()
    ingest(args.source_root, args.repo_root)


if __name__ == "__main__":
    main()
