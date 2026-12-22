import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "fatality-ledger" / "p1-audit"


def read_csv(name):
    with (AUDIT / name).open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


class TestMigrationExceptions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.status = read_csv("IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv")
        cls.initial = read_csv("INITIAL-RECORD-CROSSWALK-2026-12-21.csv")
        cls.inventory = read_csv("P-CHECKPOINT-INVENTORY-2026-12-21.csv")

    def test_exactly_two_p_membership_indeterminacies(self):
        rows = [r for r in self.status if "INDETERMINATE" in r["P_review_status"].upper()]
        self.assertEqual(len(rows), 2)
        self.assertEqual(
            {r["incident_id"] for r in rows},
            {
                "UA-KYI-KYIV-2026-10-08-MORNING-ATTACK-UNALLOCATED",
                "UA-DON-BILENKE-2026-11-12-ATTACK",
            },
        )
        self.assertTrue(all(not r["legacy_ledger_effective_at"] for r in rows))

    def test_one_separate_incident_attribution_exception(self):
        rows = [r for r in self.status if "INCIDENT_ATTRIBUTION_UNRESOLVED" in r["source_review_status"]]
        self.assertEqual(len(rows), 1)
        self.assertEqual(
            rows[0]["incident_id"],
            "UA-KYI-KYIV-SVIATOSHYNSKY-2026-12-02-RESIDENTIAL-DEBRIS-STRIKE",
        )

    def test_one_zero_placeholder_not_a_fatality(self):
        rows = [r for r in self.initial if r["review_status"] == "SPECIAL_PLACEHOLDER; NOT A CONFIRMED FATALITY"]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["incident_id"], "UA-SUM-KRASNOPILLIA-2026-12-10-CIVILIAN-CAR-DRONE-STRIKE")
        self.assertEqual(rows[0]["new_value"], "0")
        self.assertFalse(rows[0]["ledger_effective_at"])

    def test_one_unmatched_public_addition_without_invented_id(self):
        rows = [r for r in self.inventory if r["reconciliation_status"] == "unmatched_public_addition"]
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]["from_total"], rows[0]["to_total"], rows[0]["increment"]), ("517", "518", "1"))
        self.assertFalse(rows[0]["incident_ids"])

    def test_withdrawn_checkpoints_remain_explicit(self):
        rows = [r for r in self.inventory if r["reconciliation_status"] == "withdrawn"]
        self.assertEqual(len(rows), 3)
        self.assertTrue(any(r["from_total"] == "495" and r["to_total"] == "499" for r in rows))


if __name__ == "__main__":
    unittest.main()
