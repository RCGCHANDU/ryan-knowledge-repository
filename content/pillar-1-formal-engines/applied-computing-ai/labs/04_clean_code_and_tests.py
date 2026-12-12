"""
Lab 04: Clean Code, Refactoring & Automated Unit Tests (Quest Tracker!)
=======================================================================
Welcome, Ryan!

Writing code that "just works once" is easy. Writing code that you (and your
teammates!) can still understand, upgrade, and trust six months later is a
REAL software engineering superpower.

In this lab, you will compare TWO versions of the exact same Homework / Quest
Tracker:
  1. BEFORE: One messy monolithic function full of cryptic names & magic numbers.
  2. AFTER:  Clean modular functions, clear names, a typed dataclass, and zero
             duplicated logic.
  3. TESTS:  A real Python `unittest` suite that proves every piece behaves
             correctly -- including tricky edge cases!

Run me with:
    python labs/04_clean_code_and_tests.py
"""

import sys
import unittest
from dataclasses import dataclass


# Sample raw quest entries: "Title|Subject|XP|DueInDays|Done(yes/no)"
SAMPLE_RAW_QUESTS = [
    "Build 4-Bit Adder Lab|Computing|150|1|yes",
    "Read Chapter on Big-O|Algorithms|100|2|no",
    "Practice Fractions Worksheet|Math|80|5|no",
    "Draw Logic Gate Diagram|Computing|120|0|no",
    "Setup Git Repository|Engineering|90|3|yes",
]


# ---------------------------------------------------------------------------
# PART 1: BEFORE -- The Messy Monolithic Function (Hard to Read & Test!)
# ---------------------------------------------------------------------------

def messy_do_stuff(data: list[str]) -> tuple[int, float, list[str]]:
    """
    ANTI-PATTERN EXAMPLE:
    Notice how parsing, XP math, urgency filtering, AND printing are all glued
    together with mystery variables (t, d, u, p) and unexplained magic numbers!
    """
    t = 0
    d = 0
    u = []
    for r in data:
        p = r.split("|")
        if p[4] == "yes":
            t += int(p[2])
            d += 1
        else:
            if int(p[3]) <= 2:  # Wait... why 2?! Magic number!
                u.append(p[0] + " (" + p[1] + ", due in " + p[3] + "d)")
    pct = (d / len(data)) * 100  # BUG waiting to happen if data is empty!
    print("  [Messy Output] XP=" + str(t) + " Done=" + str(round(pct, 1)) + "% Urgent=" + str(len(u)))
    return t, pct, u


# ---------------------------------------------------------------------------
# PART 2: AFTER -- Clean, Modular, Self-Documenting Refactor!
# ---------------------------------------------------------------------------

URGENT_DAYS_THRESHOLD = 2  # Named constant -- no mystery magic numbers!


@dataclass(frozen=True)
class Quest:
    """Represents a single homework assignment or learning quest."""
    title: str
    subject: str
    xp: int
    due_days: int
    completed: bool


def parse_quest(raw_line: str) -> Quest:
    """
    Parse one pipe-delimited string into a validated Quest object.
    Raises ValueError if the format or values are invalid.
    """
    parts = [part.strip() for part in raw_line.split("|")]
    if len(parts) != 5:
        raise ValueError(f"Expected 5 pipe-separated fields, got {len(parts)}: '{raw_line}'")

    title, subject, xp_str, due_str, done_str = parts
    if not title or not subject:
        raise ValueError("Quest title and subject cannot be empty.")

    xp = int(xp_str)
    due_days = int(due_str)
    if xp < 0:
        raise ValueError(f"XP cannot be negative (got {xp}).")
    if due_days < 0:
        raise ValueError(f"Due days cannot be negative (got {due_days}).")

    done_lower = done_str.lower()
    if done_lower not in ("yes", "no"):
        raise ValueError(f"Completion flag must be 'yes' or 'no' (got '{done_str}').")

    return Quest(
        title=title,
        subject=subject,
        xp=xp,
        due_days=due_days,
        completed=(done_lower == "yes"),
    )


def is_urgent(quest: Quest, threshold_days: int = URGENT_DAYS_THRESHOLD) -> bool:
    """A quest is urgent if it is NOT finished yet and due within threshold_days."""
    return (not quest.completed) and (quest.due_days <= threshold_days)


def calculate_earned_xp(quests: list[Quest]) -> int:
    """Sum XP from all completed quests."""
    return sum(q.xp for q in quests if q.completed)


def calculate_completion_rate(quests: list[Quest]) -> float:
    """Return percent of quests completed (0.0% safely if the list is empty)."""
    if not quests:
        return 0.0
    completed_count = sum(1 for q in quests if q.completed)
    return (completed_count / len(quests)) * 100.0


def find_urgent_quests(quests: list[Quest]) -> list[Quest]:
    """Return urgent quests sorted soonest-due first."""
    return sorted((q for q in quests if is_urgent(q)), key=lambda q: q.due_days)


def format_quest_dashboard(quests: list[Quest]) -> str:
    """Build a friendly text dashboard without mixing formatting into business logic."""
    earned_xp = calculate_earned_xp(quests)
    total_xp = sum(q.xp for q in quests)
    rate = calculate_completion_rate(quests)
    urgent = find_urgent_quests(quests)

    lines = [
        "  +----------------------------------------------------------+",
        "  |               RYAN'S QUEST TRACKER BOARD                 |",
        "  +----------------------------------------------------------+",
        f"  | Progress : {rate:5.1f}% complete | Earned XP: {earned_xp} / {total_xp} XP",
        f"  | Urgent   : {len(urgent)} quest(s) due within {URGENT_DAYS_THRESHOLD} days:",
    ]
    if urgent:
        for q in urgent:
            due_label = "TODAY!" if q.due_days == 0 else f"in {q.due_days} day(s)"
            lines.append(f"  |   * [{q.subject}] {q.title} (+{q.xp} XP, due {due_label})")
    else:
        lines.append("  |   * None! You are all caught up!")
    lines.append("  +----------------------------------------------------------+")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# PART 3: Automated Unit Tests Using Python's Built-In `unittest`
# ---------------------------------------------------------------------------

class TestQuestTracker(unittest.TestCase):
    """Automated safety net: catches bugs instantly whenever we edit our code!"""

    def test_parse_valid_quest(self) -> None:
        quest = parse_quest("Build Adder|Computing|150|1|yes")
        self.assertEqual(quest.title, "Build Adder")
        self.assertEqual(quest.subject, "Computing")
        self.assertEqual(quest.xp, 150)
        self.assertEqual(quest.due_days, 1)
        self.assertTrue(quest.completed)

    def test_parse_invalid_field_count_raises(self) -> None:
        with self.assertRaises(ValueError):
            parse_quest("Missing|Fields|OnlyThree")

    def test_parse_negative_xp_raises(self) -> None:
        with self.assertRaises(ValueError):
            parse_quest("Bad Quest|Math|-50|2|no")

    def test_urgency_boundary_conditions(self) -> None:
        due_in_2 = Quest("Soon", "CS", 50, due_days=2, completed=False)
        due_in_3 = Quest("Later", "CS", 50, due_days=3, completed=False)
        already_done = Quest("Finished", "CS", 50, due_days=0, completed=True)

        self.assertTrue(is_urgent(due_in_2))      # Exactly at threshold -> urgent
        self.assertFalse(is_urgent(due_in_3))     # 1 day past threshold -> not urgent
        self.assertFalse(is_urgent(already_done)) # Done quests are never urgent!

    def test_earned_xp_and_completion_rate(self) -> None:
        quests = [parse_quest(line) for line in SAMPLE_RAW_QUESTS]
        self.assertEqual(calculate_earned_xp(quests), 240)  # 150 + 90
        self.assertAlmostEqual(calculate_completion_rate(quests), 40.0)

    def test_empty_quest_list_never_crashes(self) -> None:
        # The messy version crashed with ZeroDivisionError on an empty list!
        self.assertEqual(calculate_earned_xp([]), 0)
        self.assertEqual(calculate_completion_rate([]), 0.0)
        self.assertEqual(find_urgent_quests([]), [])

    def test_urgent_quests_are_sorted_soonest_first(self) -> None:
        quests = [parse_quest(line) for line in SAMPLE_RAW_QUESTS]
        urgent = find_urgent_quests(quests)
        self.assertEqual([q.title for q in urgent], [
            "Draw Logic Gate Diagram",  # due in 0 days
            "Read Chapter on Big-O",    # due in 2 days
        ])


def main() -> None:
    print("=" * 70)
    print("PART 1: RUNNING THE MESSY MONOLITHIC VERSION")
    print("=" * 70)
    messy_xp, messy_pct, messy_urgent = messy_do_stuff(SAMPLE_RAW_QUESTS)

    print("\n" + "=" * 70)
    print("PART 2: RUNNING THE CLEAN REFACTORED VERSION")
    print("=" * 70)
    quests = [parse_quest(line) for line in SAMPLE_RAW_QUESTS]
    print(format_quest_dashboard(quests))

    # Prove our refactor kept the exact right core results while fixing edge cases!
    assert calculate_earned_xp(quests) == messy_xp
    assert calculate_completion_rate(quests) == messy_pct
    assert len(find_urgent_quests(quests)) == len(messy_urgent)

    print("\n" + "=" * 70)
    print("PART 3: RUNNING AUTOMATED UNIT TESTS (unittest)")
    print("=" * 70)
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestQuestTracker)
    runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=2)
    result = runner.run(suite)

    if not result.wasSuccessful():
        sys.exit(1)

    print("\nAll clean-code unit tests PASSED! [PASS]")
    print("\nTRY TWEAKING THIS:")
    print("  1. Change URGENT_DAYS_THRESHOLD to 3 and see which test catches the change!")
    print("  2. Add a new function `xp_by_subject(quests)` and write a unit test for it!")


if __name__ == "__main__":
    main()
