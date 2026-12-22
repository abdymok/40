import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"


def pinned_readme():
    raw = subprocess.check_output([
        "git", "-C", str(ROOT), "show",
        f"{SOURCE_COMMIT}:fatality-ledger/README.md",
    ])
    return raw.decode("utf-8")


class CompatibilityReadmeStatusTests(unittest.TestCase):
    def test_current_status_note_matches_pinned_main_snapshot(self):
        readme = pinned_readme()
        self.assertIn("## Current status — 22 December 2026", readme)
        current, _, historical = readme.partition(
            "## Historical reconciliation notes and prior inventories (superseded)"
        )
        self.assertTrue(historical, "historical section must be explicitly marked superseded")
        self.assertIn("291 incident records, 666 documented deaths, 866 source records and 375 revisions", current)
        self.assertIn("≥616 through Dec. 21", current)
        self.assertIn("The Dec. 20 public minimum is ≥610", current)
        self.assertIn("Injuries are excluded.", current)
        self.assertIn("The raw arithmetic difference remains 50 (666 − 616)", current)
        self.assertIn("not a list of individually identified missing deaths", current)
        self.assertNotIn("286 incident records", current)
        self.assertNotIn("D=659", current)
        self.assertNotIn("P=609", current)

    def test_historical_totals_are_not_presented_as_current_status(self):
        readme = pinned_readme()
        current, _, historical = readme.partition(
            "## Historical reconciliation notes and prior inventories (superseded)"
        )
        self.assertTrue(historical)
        self.assertNotIn("547 ledger deaths versus 498 public deaths", current)
        self.assertIn("superseded", historical.lower())


if __name__ == "__main__":
    unittest.main()
