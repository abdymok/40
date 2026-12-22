import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "fatality-ledger" / "p1-audit"


def read_csv(name):
    with (AUDIT / name).open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


class TestPCheckpointInventory(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = read_csv("P-CHECKPOINT-INVENTORY-2026-12-21.csv")
        cls.candidates = read_csv("PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv")
        cls.transitions_421_609 = [
            row for row in cls.inventory
            if row["row_type"] == "transition"
            and row["from_total"].isdigit()
            and row["to_total"].isdigit()
            and 421 <= int(row["from_total"])
            and int(row["to_total"]) <= 609
        ]

    def test_inventory_row_shape_and_status_counts(self):
        self.assertEqual(len(self.inventory), 223)
        row_types = {}
        statuses = {}
        for row in self.inventory:
            row_types[row["row_type"]] = row_types.get(row["row_type"], 0) + 1
            statuses[row["reconciliation_status"]] = statuses.get(row["reconciliation_status"], 0) + 1
        self.assertEqual(row_types, {"checkpoint_anchor": 21, "transition": 201, "correction": 1})
        self.assertEqual(statuses["partially_reconciled"], 22)
        self.assertEqual(statuses["withdrawn"], 3)
        self.assertEqual(statuses["reconciled_increment"], 182)
        self.assertEqual(statuses["itemized_increment"], 9)

    def test_421_to_609_additive_series_reconciles_exactly(self):
        self.assertEqual(len(self.transitions_421_609), 91)
        additive = [
            row for row in self.transitions_421_609
            if row["reconciliation_status"] in {
                "reconciled_increment", "retrospective_increment", "unmatched_public_addition"
            }
        ]
        self.assertEqual(len(additive), 88)
        self.assertEqual(sum(int(row["increment"]) for row in additive), 188)
        self.assertEqual(sum(1 for row in additive if row["incident_ids"].strip()), 87)

    def test_non_additive_and_withdrawn_rows_are_not_counted(self):
        non_additive = {
            (row["from_total"], row["to_total"], row["increment"], row["reconciliation_status"])
            for row in self.transitions_421_609
            if row["reconciliation_status"] in {"withdrawn", "itemized_increment"}
        }
        self.assertEqual(non_additive, {
            ("495", "499", "4", "withdrawn"),
            ("525", "537", "12", "itemized_increment"),
            ("525", "557", "32", "itemized_increment"),
        })

    def test_unmatched_addition_is_separately_identified(self):
        rows = [row for row in self.transitions_421_609 if row["reconciliation_status"] == "unmatched_public_addition"]
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]["from_total"], rows[0]["to_total"], rows[0]["increment"]), ("517", "518", "1"))
        self.assertFalse(rows[0]["incident_ids"].strip())

    def test_partial_candidates_do_not_enter_later_additive_transitions(self):
        candidate_ids = {row["incident_id"] for row in self.candidates}
        additive_ids = {
            incident_id.strip()
            for row in self.transitions_421_609
            if row["reconciliation_status"] in {
                "reconciled_increment", "retrospective_increment", "unmatched_public_addition"
            }
            for incident_id in row["incident_ids"].split(";")
            if incident_id.strip()
        }
        self.assertTrue(candidate_ids.isdisjoint(additive_ids))

    def test_late_checkpoint_bridges_are_pinned(self):
        berislav = [
            row for row in self.transitions_421_609
            if row["from_total"] == "608" and row["to_total"] == "609"
        ]
        self.assertEqual(len(berislav), 1)
        self.assertEqual(berislav[0]["increment"], "1")
        self.assertEqual(berislav[0]["incident_ids"], "UA-KHE-BERISLAV-2026-12-20-DRONE-MAN-KILLED")
        aggregate = [
            row for row in self.transitions_421_609
            if row["from_total"] == "598" and row["to_total"] == "608"
        ]
        self.assertEqual(len(aggregate), 1)
        self.assertEqual(aggregate[0]["increment"], "10")


if __name__ == "__main__":
    unittest.main()
