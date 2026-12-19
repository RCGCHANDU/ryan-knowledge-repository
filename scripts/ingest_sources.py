#!/usr/bin/env python3
"""Copy all 25 courses' Markdown chapters and interactive lab runtimes cleanly
from the untouched original scratch directories into the unified repository.
"""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path

SKIP_MD = {"COMPLETE_TEXTBOOK.md", "master-guide-draft.md", "complete_multimodal_guide.md"}

COURSE_SPECS = [
    # Pillar I — Formal, Computing & Analytical Engines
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
        "slug": "applied-computing-ai",
        "pillar": "pillar-1-formal-engines",
        "src_dir": "ryans-computing-handbook",
        "extra_content": [
            "labs/01_binary_and_logic_gates.py",
            "labs/02_algorithms_race.py",
            "labs/03_internet_and_crypto_toy.py",
            "labs/04_clean_code_and_tests.py",
            "labs/05_classical_ml_from_scratch.py",
            "labs/06_neural_net_and_attention.py",
            "labs/run_all_labs.py",
        ],
        "lab_src_subdir": "portal",
        "lab_files": ["index.html", "app.js", "styles.css"],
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
        "slug": "empirical-data-craft",
        "pillar": "pillar-1-formal-engines",
        "src_dir": "empirical-data-craft-for-ryan",
        "extra_content": [],
        "lab_src_subdir": "interactive",
        "lab_files": ["index.html", "app.js", "chapters-data.js", "labs.js", "styles.css"],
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
    # Pillar II — Matter, Energy & Complex Systems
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
        "slug": "chemistry",
        "pillar": "pillar-2-physical-complex-systems",
        "src_dir": "complete-chemistry-for-ryan",
        "extra_content": [],
        "lab_src_subdir": "interactive-app",
        "lab_files": ["index.html", "app.js", "content-data.js", "labs.js", "styles.css"],
        "lab_rename": {},
    },
    {
        "slug": "material-science",
        "pillar": "pillar-2-physical-complex-systems",
        "src_dir": "ryan-material-science",
        "extra_content": [],
        "lab_src_subdir": "app",
        "lab_files": ["index.html", "curriculum-data.js", "labs.js", "styles.css"],
        "lab_rename": {},
    },
    {
        "slug": "earth-energy-systems",
        "pillar": "pillar-2-physical-complex-systems",
        "src_dir": "earth-energy-systems",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["earth-energy-interactive-lab.html"],
        "lab_rename": {"earth-energy-interactive-lab.html": "index.html"},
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
    # Pillar III — Life, Evolution & Biosphere
    {
        "slug": "genetics",
        "pillar": "pillar-3-life-evolution-biosphere",
        "src_dir": "complete-genetics-for-ryan",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["genetics_interactive_lab.html"],
        "lab_rename": {"genetics_interactive_lab.html": "index.html"},
    },
    {
        "slug": "evolutionary-biology",
        "pillar": "pillar-3-life-evolution-biosphere",
        "src_dir": "evolutionary-biology-for-ryan",
        "extra_content": [],
        "lab_src_subdir": "interactive",
        "lab_files": ["evolution-explorer.html"],
        "lab_rename": {"evolution-explorer.html": "index.html"},
    },
    {
        "slug": "ecology",
        "pillar": "pillar-3-life-evolution-biosphere",
        "src_dir": "ecology-for-ryan",
        "extra_content": [],
        "lab_src_subdir": "interactive",
        "lab_files": ["index.html", "app.js", "styles.css"],
        "lab_rename": {},
    },
    # Pillar IV — Mind, Brain & Truth
    {
        "slug": "neuroscience",
        "pillar": "pillar-4-mind-brain-truth",
        "src_dir": "complete-neuroscience-for-ryan",
        "extra_content": ["quizzes.json"],
        "lab_src_subdir": "web",
        "lab_files": ["index.html", "app.js", "data.js", "styles.css"],
        "lab_rename": {},
    },
    {
        "slug": "psychology",
        "pillar": "pillar-4-mind-brain-truth",
        "src_dir": "complete-psychology-for-ryan",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["index.html"],
        "lab_rename": {},
    },
    {
        "slug": "cognitive-epistemology",
        "pillar": "pillar-4-mind-brain-truth",
        "src_dir": "ryan-mind-and-truth",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["index.html"],
        "lab_rename": {},
    },
    {
        "slug": "philosophy",
        "pillar": "pillar-4-mind-brain-truth",
        "src_dir": "complete-philosophy-for-ryan",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["philosophy-explorer.html"],
        "lab_rename": {"philosophy-explorer.html": "index.html"},
    },
    # Pillar V — Society, Economy & Expression
    {
        "slug": "world-history",
        "pillar": "pillar-5-society-economy-expression",
        "src_dir": "ryan-complete-history",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["ryan_history_hub.html"],
        "lab_rename": {"ryan_history_hub.html": "index.html"},
    },
    {
        "slug": "institutional-history",
        "pillar": "pillar-5-society-economy-expression",
        "src_dir": "history-institutional-dynamics",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["study_hub.html"],
        "lab_rename": {"study_hub.html": "index.html"},
    },
    {
        "slug": "economics",
        "pillar": "pillar-5-society-economy-expression",
        "src_dir": "complete-economics-for-ryan",
        "extra_content": [],
        "lab_src_subdir": "app",
        "lab_files": ["index.html", "app.js", "curriculum-data.js", "simulators.js", "styles.css"],
        "lab_rename": {},
    },
    {
        "slug": "rhetoric-writing-negotiation",
        "pillar": "pillar-5-society-economy-expression",
        "src_dir": "ryans-mastery-guide",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["practice-lab.html"],
        "lab_rename": {"practice-lab.html": "index.html"},
    },
    # Pillar VI — Personal Research
    {
        "slug": "multimodal-representation-learning",
        "pillar": "pillar-6-personal-research",
        "src_dir": "multimodal-learning-guide",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["multimodal_lab.html"],
        "lab_rename": {"multimodal_lab.html": "index.html"},
    },
    {
        "slug": "information-retrieval",
        "pillar": "pillar-6-personal-research",
        "src_dir": "complete-information-retrieval",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["ir-playground.html"],
        "lab_rename": {"ir-playground.html": "index.html"},
    },
    {
        "slug": "academic-research-english",
        "pillar": "pillar-6-personal-research",
        "src_dir": "plain-international-research-english",
        "extra_content": [],
        "lab_src_subdir": ".",
        "lab_files": ["interactive-study-hub.html"],
        "lab_rename": {"interactive-study-hub.html": "index.html"},
    },
]


def ingest(source_root: Path, repo_root: Path, only_new: bool = True) -> None:
    ingested_md = 0
    ingested_labs = 0

    for spec in COURSE_SPECS:
        dst_content = repo_root / "content" / spec["pillar"] / spec["slug"]
        dst_labs = repo_root / "labs" / spec["slug"]
        if only_new and dst_content.exists() and dst_labs.exists():
            continue

        src_course = source_root / spec["src_dir"]
        if not src_course.is_dir():
            raise FileNotFoundError(f"Missing source directory: {src_course}")

        dst_content.mkdir(parents=True, exist_ok=True)
        dst_labs.mkdir(parents=True, exist_ok=True)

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
                ingested_md += 1

        for extra in spec["extra_content"]:
            src_extra = src_course / extra
            if not src_extra.is_file():
                raise FileNotFoundError(f"Missing extra content file: {src_extra}")
            dst_extra = dst_content / extra
            dst_extra.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_extra, dst_extra)

        lab_base = src_course / spec["lab_src_subdir"]
        for rel_str in spec["lab_files"]:
            src_lab = lab_base / rel_str
            if not src_lab.is_file():
                raise FileNotFoundError(f"Missing lab file: {src_lab}")
            dst_rel = spec["lab_rename"].get(rel_str, rel_str)
            dst_lab = dst_labs / dst_rel
            dst_lab.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_lab, dst_lab)
            ingested_labs += 1

        print(f"  {spec['slug']:32s} -> {course_md:2d} md, {len(spec['lab_files']):2d} lab files")

    total_md_in_repo = sum(1 for _ in (repo_root / "content").rglob("*.md"))
    print(f"\nIngested {ingested_md} new md, {ingested_labs} lab files. Total repo .md files: {total_md_in_repo}")
    if total_md_in_repo != 335:
        raise AssertionError(f"Expected 335 total Markdown files in content/, got {total_md_in_repo}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest courses into ryan-knowledge-repository.")
    parser.add_argument(
        "--source-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent.parent,
        help="Root directory containing the original course folders",
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Target ryan-knowledge-repository root",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Re-copy all 25 courses instead of only newly added ones",
    )
    args = parser.parse_args()
    ingest(args.source_root, args.repo_root, only_new=not args.all)


if __name__ == "__main__":
    main()
