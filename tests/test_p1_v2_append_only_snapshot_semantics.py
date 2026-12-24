import unittest

from scripts.check_p1_v2_append_only_snapshot_semantics import evaluate_transition, run


class AppendOnlySnapshotSemanticTests(unittest.TestCase):
    def test_all_registered_snapshot_scenarios_match(self):
        result, code = run()
        self.assertEqual(code, 0)
        self.assertEqual(result["fixtures_evaluated"], 13)
        self.assertEqual(result["expected_outcomes_matched"], 13)
        self.assertEqual(result["outcome_counts"], {"PASS": 6, "REJECT": 7})
        self.assertEqual(result["production_storage_mutation_proof"], "NOT_RUN")

    def test_source_version_assessment_relationship_and_observation_histories(self):
        result, code = run()
        self.assertEqual(code, 0)
        by_id = {item["fixture_id"]: item for item in result["results"]}
        for fixture_id in ("APHS-007", "APHS-009", "APHS-011", "APHS-013"):
            self.assertEqual(by_id[fixture_id]["actual"], "PASS")
            self.assertEqual(by_id[fixture_id]["appended_record_count"], 1)
        for fixture_id in ("APHS-008", "APHS-010", "APHS-012"):
            self.assertEqual(by_id[fixture_id]["actual"], "REJECT")
            self.assertEqual(len(by_id[fixture_id]["mutated_records"]), 1)

    def test_append_only_successor_preserves_predecessor(self):
        old = {
            "record_type": "claim",
            "claim_id": "clm_00000000-0000-4000-8000-000000000001",
            "proposition": "Original proposition",
        }
        new = {
            "record_type": "claim",
            "claim_id": "clm_00000000-0000-4000-8000-000000000002",
            "proposition": "Corrected proposition",
            "supersedes_claim_id": old["claim_id"],
        }
        result = evaluate_transition({
            "fixture_id": "APPEND-PASS",
            "expected_state": "PASS",
            "before_records": [old],
            "after_records": [old, new],
        })
        self.assertEqual(result["actual"], "PASS")
        self.assertEqual(result["preserved_record_count"], 1)
        self.assertEqual(result["appended_record_count"], 1)

    def test_mutating_a_predecessor_is_rejected(self):
        old = {
            "record_type": "claim_assessment",
            "claim_assessment_id": "cas_00000000-0000-4000-8000-000000000001",
            "status": "supported",
        }
        changed = {**old, "status": "disputed"}
        result = evaluate_transition({
            "fixture_id": "MUTATION",
            "expected_state": "REJECT",
            "before_records": [old],
            "after_records": [changed],
        })
        self.assertEqual(result["actual"], "REJECT")
        self.assertEqual(len(result["mutated_records"]), 1)

    def test_deleting_a_predecessor_is_rejected(self):
        old = {
            "record_type": "claim",
            "claim_id": "clm_00000000-0000-4000-8000-000000000001",
        }
        result = evaluate_transition({
            "fixture_id": "DELETION",
            "expected_state": "REJECT",
            "before_records": [old],
            "after_records": [],
        })
        self.assertEqual(result["actual"], "REJECT")
        self.assertEqual(len(result["deleted_records"]), 1)

    def test_duplicate_record_ids_are_rejected(self):
        record = {
            "record_type": "claim",
            "claim_id": "clm_00000000-0000-4000-8000-000000000001",
        }
        result = evaluate_transition({
            "fixture_id": "DUPLICATE",
            "expected_state": "REJECT",
            "before_records": [record],
            "after_records": [record, dict(record)],
        })
        self.assertEqual(result["actual"], "REJECT")
        self.assertTrue(any("duplicate" in issue for issue in result["issues"]))

    def test_object_member_order_does_not_change_canonical_record_content(self):
        first = {
            "record_type": "claim",
            "claim_id": "clm_00000000-0000-4000-8000-000000000001",
            "proposition": "Original proposition",
        }
        reordered = {
            "proposition": "Original proposition",
            "claim_id": "clm_00000000-0000-4000-8000-000000000001",
            "record_type": "claim",
        }
        result = evaluate_transition({
            "fixture_id": "CANONICAL-ORDER",
            "expected_state": "PASS",
            "before_records": [first],
            "after_records": [reordered],
        })
        self.assertEqual(result["actual"], "PASS")
        self.assertEqual(result["preserved_record_count"], 1)


if __name__ == "__main__":
    unittest.main()
