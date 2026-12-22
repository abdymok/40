import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "fatality-ledger" / "p1-audit"


def read_csv(name):
    with (AUDIT / name).open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


class TestDelayedDeathTimingCrosswalk(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read_csv("DELAYED-DEATH-TIMING-CROSSWALK-2026-12-21.csv")

    def test_revision_and_death_cohort_totals(self):
        self.assertEqual(len(self.rows), 10)
        self.assertEqual(len({r["incident_id"] for r in self.rows}), 7)
        self.assertEqual(sum(int(r["death_cohort_quantity"]) for r in self.rows), 11)

    def test_only_evidenced_death_dates_are_populated(self):
        known = {r["incident_id"]: r["death_date"] for r in self.rows if r["death_date"]}
        self.assertEqual(
            known,
            {
                "UA-KYI-DYMER-2026-11-22-RESIDENTIAL": "2026-11-24",
                "UA-KHE-KHERSON-2026-10-17-KORABELNY-DOUBLE-TAP": "2026-10-18",
            },
        )
        self.assertEqual(sum(bool(r["injury_date"]) for r in self.rows), 1)

    def test_korabelny_is_included_and_p_excluded(self):
        rows = [
            r for r in self.rows
            if r["incident_id"] == "UA-KHE-KHERSON-2026-10-17-KORABELNY-DOUBLE-TAP"
        ]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["death_date"], "2026-10-18")
        self.assertEqual(rows[0]["injury_date"], "2026-10-17")
        self.assertIn("outside P through 609", rows[0]["historical_P_treatment"])

    def test_unknown_dates_are_not_filled_from_first_report(self):
        self.assertEqual(sum(not r["death_date"] for r in self.rows), 8)
        self.assertEqual(sum(not r["injury_date"] for r in self.rows), 9)

    def test_legacy_effective_dates_are_separate(self):
        self.assertEqual(sum(bool(r["legacy_ledger_effective_at"]) for r in self.rows), 4)


if __name__ == "__main__":
    unittest.main()
