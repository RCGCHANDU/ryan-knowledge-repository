"""
Run All Labs -- Automated Runner for Ryan's Computing Handbook Labs
===================================================================
Runs all 6 zero-dependency Python mini-labs in order using subprocess,
checks that every single lab exits cleanly with exit code 0, measures
how fast each ran, and prints a friendly summary banner!

Usage:
    python labs/run_all_labs.py            # Run all labs and show full output
    python labs/run_all_labs.py --summary  # Run all labs and print summary only
"""

import os
import subprocess
import sys
import time
from pathlib import Path

LABS = [
    ("01_binary_and_logic_gates.py", "Binary, Logic Gates & 4-Bit Adder"),
    ("02_algorithms_race.py", "Algorithms Race: Search & Sort Big-O"),
    ("03_internet_and_crypto_toy.py", "DNS, Packets, SHA-256 & Toy RSA"),
    ("04_clean_code_and_tests.py", "Clean Code Refactor & Unit Tests"),
    ("05_classical_ml_from_scratch.py", "Linear Regression, k-NN & Metrics"),
    ("06_neural_net_and_attention.py", "XOR Neural Net & Self-Attention"),
]


def main() -> None:
    summary_only = "--summary" in sys.argv
    labs_dir = Path(__file__).resolve().parent

    # Ensure UTF-8 encoding in child processes on Windows
    child_env = os.environ.copy()
    child_env["PYTHONIOENCODING"] = "utf-8"

    print("+" + "=" * 72 + "+")
    print("|" + " RYAN'S COMPUTING HANDBOOK -- HANDS-ON PYTHON LABS RUNNER ".center(72) + "|")
    print("+" + "=" * 72 + "+")
    print(f"Python version : {sys.version.split()[0]}")
    print(f"Labs directory : {labs_dir}")
    print(f"Total labs     : {len(LABS)}\n")

    results: list[tuple[str, str, int, float]] = []
    total_start = time.perf_counter()

    for filename, title in LABS:
        script_path = labs_dir / filename
        if not script_path.is_file():
            print(f"[MISSING] Could not find {script_path}")
            results.append((filename, title, 1, 0.0))
            continue

        if not summary_only:
            print("\n" + "#" * 74)
            print(f"# RUNNING: {filename} -- {title}")
            print("#" * 74)

        start = time.perf_counter()
        proc = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=child_env,
        )
        elapsed = time.perf_counter() - start
        results.append((filename, title, proc.returncode, elapsed))

        if not summary_only:
            if proc.stdout:
                print(proc.stdout.rstrip())
            if proc.stderr:
                print("--- STDERR ---")
                print(proc.stderr.rstrip())
        elif proc.returncode != 0:
            print(f"\n[ERROR] {filename} failed (exit code {proc.returncode}):")
            if proc.stdout:
                print(proc.stdout.rstrip())
            if proc.stderr:
                print(proc.stderr.rstrip())

    total_elapsed = time.perf_counter() - total_start
    passed_count = sum(1 for _, _, code, _ in results if code == 0)

    print("\n" + "+" + "=" * 72 + "+")
    print("|" + " FINAL LAB VERIFICATION SUMMARY ".center(72) + "|")
    print("+" + "=" * 72 + "+")
    print(f"  {'Lab Script':<34} | {'Status':<8} | {'Exit':>4} | {'Time':>7}")
    print("  " + "-" * 66)

    for filename, _title, code, elapsed in results:
        status = "[PASS]" if code == 0 else "[FAIL]"
        print(f"  {filename:<34} | {status:<8} | {code:>4} | {elapsed:>6.2f}s")

    print("  " + "-" * 66)
    print(f"  Result: {passed_count}/{len(LABS)} labs passed in {total_elapsed:.2f}s total!")
    print("+" + "=" * 72 + "+")

    if passed_count == len(LABS):
        print("\nAwesome job, Ryan! Every single lab ran cleanly with ZERO errors.")
        sys.exit(0)
    else:
        print("\nOne or more labs failed. Check the error output above!")
        sys.exit(1)


if __name__ == "__main__":
    main()
