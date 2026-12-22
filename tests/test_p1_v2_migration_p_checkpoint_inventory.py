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


class TestPCheckpointInventoryCurrentExtension(unittest.TestCase):
    """Pin structural facts for the 22 December extension; no migration is executed."""

    @classmethod
    def setUpClass(cls):
        cls.inventory = read_csv("P-CHECKPOINT-INVENTORY-2026-12-22.csv")
        cls.anchors = [row for row in cls.inventory if row["row_type"] == "checkpoint_anchor"]
        cls.transitions = [row for row in cls.inventory if row["row_type"] == "transition"]
        cls.corrections = [row for row in cls.inventory if row["row_type"] == "correction"]

    def test_extension_row_shape_and_cardinality(self):
        self.assertEqual(len(self.inventory), 227)
        self.assertEqual(
            {
                "checkpoint_anchor": len(self.anchors),
                "transition": len(self.transitions),
                "correction": len(self.corrections),
            },
            {"checkpoint_anchor": 23, "transition": 203, "correction": 1},
        )
        expected_fields = {
            "row_type", "date", "as_of_date", "from_total", "to_total", "increment",
            "incident_ids", "source_status", "reconciliation_status", "evidence_reference", "notes",
        }
        self.assertTrue(all(set(row) == expected_fields for row in self.inventory))

    def test_all_numeric_transition_arithmetic_reconciles(self):
        self.assertEqual(len(self.transitions), 203)
        for row in self.transitions:
            self.assertTrue(row["from_total"].isdigit(), row)
            self.assertTrue(row["to_total"].isdigit(), row)
            self.assertTrue(row["increment"].lstrip("-").isdigit(), row)
            self.assertEqual(
                int(row["to_total"]) - int(row["from_total"]),
                int(row["increment"]),
                row,
            )

    def test_approximate_and_withdrawn_anchors_are_preserved_as_such(self):
        approximate = [row for row in self.anchors if "≈" in row["to_total"]]
        self.assertEqual(len(approximate), 1)
        self.assertEqual(approximate[0]["to_total"], "≈80")
        withdrawn = [row for row in self.anchors if row["reconciliation_status"] == "withdrawn"]
        self.assertEqual({row["to_total"] for row in withdrawn}, {"500", "502"})

    def test_non_additive_and_withdrawn_transition_rows_are_not_conflated(self):
        summaries = [row for row in self.transitions if row["source_status"] == "aggregate_checkpoint_summary"]
        self.assertEqual(len(summaries), 1)
        self.assertEqual(
            (summaries[0]["from_total"], summaries[0]["to_total"], summaries[0]["increment"]),
            ("525", "557", "32"),
        )
        withdrawn = [row for row in self.transitions if row["reconciliation_status"] == "withdrawn"]
        self.assertEqual(len(withdrawn), 1)
        self.assertEqual(
            (withdrawn[0]["from_total"], withdrawn[0]["to_total"], withdrawn[0]["increment"]),
            ("495", "499", "4"),
        )

    def test_unmatched_public_addition_remains_explicit(self):
        rows = [
            row for row in self.transitions
            if row["reconciliation_status"] == "unmatched_public_addition"
        ]
        self.assertEqual(len(rows), 1)
        self.assertEqual(
            (rows[0]["from_total"], rows[0]["to_total"], rows[0]["increment"]),
            ("517", "518", "1"),
        )
        self.assertFalse(rows[0]["incident_ids"].strip())

    def test_separate_stage_336_correction_is_preserved(self):
        self.assertEqual(len(self.corrections), 1)
        row = self.corrections[0]
        self.assertEqual(
            (row["from_total"], row["to_total"], row["increment"]),
            ("502", "498", "-4"),
        )
        self.assertIn("Stage 336", row["source_status"])




class TestPCheckpointEndpointCandidateMatrix(unittest.TestCase):
    """The endpoint matrix is numeric lookup evidence, never identity resolution."""

    @classmethod
    def setUpClass(cls):
        cls.rows = read_csv("P-CHECKPOINT-TRANSITION-ENDPOINT-CANDIDATES-2026-12-22.csv")

    def test_matrix_covers_each_transition_source_row_once(self):
        self.assertEqual(len(self.rows), 203)
        keys = [row["source_row_key"] for row in self.rows]
        self.assertEqual(len(set(keys)), 203)
        self.assertTrue(all(key.startswith("P-CHECKPOINT-INVENTORY-2026-12-22.csv#row=") for key in keys))

    def test_matrix_does_not_claim_identity_resolution(self):
        self.assertTrue(all(row["numeric_candidate_warning"] for row in self.rows))
        self.assertTrue(all(row["numeric_candidate_warning"] != "IDENTITY_RESOLVED" for row in self.rows))

    def test_unresolved_numeric_predecessors_are_explicit(self):
        rows = [row for row in self.rows if row["numeric_candidate_warning"] == "NO_NUMERIC_FROM_TOTAL_MATCH"]
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]["from_total"], rows[0]["to_total"]), ("80", "81"))
        zero_delta = [
            row for row in self.rows
            if (row["from_total"], row["to_total"]) == ("192", "192")
        ]
        self.assertEqual(len(zero_delta), 1)
        self.assertEqual(zero_delta[0]["from_total_matching_anchor_rows"], "")
        self.assertEqual(zero_delta[0]["from_total_matching_transition_destination_rows"], "222")
        self.assertEqual(zero_delta[0]["numeric_candidate_warning"], "NUMERIC_MATCHES_ONLY_NOT_IDENTITY")



class TestPCheckpointSourceRowDispositionRegister(unittest.TestCase):
    """Read-only proposed dispositions cover the pinned source inventory once."""

    @classmethod
    def setUpClass(cls):
        cls.rows = read_csv("P-CHECKPOINT-TRANSITION-DISPOSITION-REGISTER-2026-12-22.csv")

    def test_register_covers_all_source_rows_once(self):
        self.assertEqual(len(self.rows), 227)
        keys = [row["source_row_key"] for row in self.rows]
        self.assertEqual(len(set(keys)), 227)
        self.assertEqual(
            {row["row_type"] for row in self.rows},
            {"checkpoint_anchor", "transition", "correction"},
        )

    def test_proposed_disposition_counts_are_pinned(self):
        counts = {}
        for row in self.rows:
            counts[row["proposed_disposition"]] = counts.get(row["proposed_disposition"], 0) + 1
        self.assertEqual(counts, {
            "CHECKPOINT_CANDIDATE": 20,
            "WITHDRAWN_SOURCE_ROW": 3,
            "BLOCKED_APPROXIMATE_VALUE": 2,
            "NON_ADDITIVE_SUMMARY": 1,
            "BLOCKED_SEMANTIC_CLASSIFICATION": 2,
            "UNALLOCATED_AGGREGATE_TRANSITION": 1,
            "BLOCKED_ENDPOINT_IDENTITY": 5,
            "PENDING_GRAPH_REVIEW": 193,
        })


    def test_temporal_review_dispositions_are_blocked(self):
        by_edge = {
            (row["from_total"], row["to_total"]): row
            for row in self.rows
            if row["row_type"] == "transition"
        }
        for edge in [("530", "532"), ("559", "562"), ("499", "500"), ("509", "510")]:
            self.assertEqual(by_edge[edge]["proposed_disposition"], "BLOCKED_ENDPOINT_IDENTITY")
        self.assertEqual(by_edge[("98", "105")]["proposed_disposition"], "BLOCKED_SEMANTIC_CLASSIFICATION")
        self.assertEqual(by_edge[("98", "105")]["date"], "net")

    def test_special_rows_are_not_promoted_to_incident_contributions(self):
        unmatched = [row for row in self.rows if row["proposed_disposition"] == "UNALLOCATED_AGGREGATE_TRANSITION"]
        self.assertEqual(len(unmatched), 1)
        self.assertEqual((unmatched[0]["from_total"], unmatched[0]["to_total"]), ("517", "518"))
        self.assertFalse(unmatched[0]["incident_ids"].strip())
        correction = [
            row for row in self.rows
            if row["proposed_disposition"] == "BLOCKED_ENDPOINT_IDENTITY"
            and (row["from_total"], row["to_total"]) == ("502", "498")
        ]
        self.assertEqual(len(correction), 1)



class TestPCheckpointTemporalEndpointCandidateMatrix(unittest.TestCase):
    """Date comparisons are hints only and invalid date strings remain unknown."""

    @classmethod
    def setUpClass(cls):
        cls.rows = read_csv("P-CHECKPOINT-TRANSITION-TEMPORAL-ENDPOINT-CANDIDATES-2026-12-22.csv")

    def test_temporal_matrix_covers_all_transitions_and_marks_no_match(self):
        transition_keys = {row["transition_source_row_key"] for row in self.rows}
        self.assertEqual(len(transition_keys), 203)
        no_match = [row for row in self.rows if row["candidate_temporal_relation"] == "NO_NUMERIC_CANDIDATE"]
        self.assertEqual(len(no_match), 1)
        self.assertEqual((no_match[0]["from_total"], no_match[0]["to_total"]), ("80", "81"))

    def test_later_as_of_candidates_are_not_treated_as_predecessors(self):
        rows = [row for row in self.rows if row["candidate_temporal_relation"] == "LATER_AS_OF"]
        self.assertEqual(
            {(row["from_total"], row["to_total"]) for row in rows},
            {("530", "532"), ("559", "562"), ("509", "510")},
        )

    def test_invalid_net_date_is_not_coerced(self):
        rows = [row for row in self.rows if row["transition_source_data_row"] == "67"]
        self.assertTrue(rows)
        self.assertTrue(all(row["transition_date"] == "net" for row in rows))
        self.assertTrue(all(row["candidate_temporal_relation"] == "UNKNOWN_DATE" for row in rows))




if __name__ == "__main__":
    unittest.main()
