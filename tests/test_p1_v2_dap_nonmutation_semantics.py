import unittest

from scripts.check_p1_v2_dap_nonmutation_semantics import evaluate, run


class DAPNonMutationSemanticTests(unittest.TestCase):
    def test_all_registered_dap_nonmutation_scenarios_match(self):
        result, code = run()
        self.assertEqual(code, 0, result["unexpected_outcomes"])
        self.assertEqual(result["fixtures_evaluated"], 10)
        self.assertEqual(result["expected_outcomes_matched"], 10)
        self.assertEqual(result["outcome_counts"], {"BLOCKED": 1, "PASS": 4, "REJECT": 5})
        self.assertEqual(result["production_operation_integration_proof"], "NOT_RUN")

    def test_identity_claim_and_source_operations_preserve_dap(self):
        before = {"D": 10, "A": 2, "P": 8}
        for operation_type in (
            "incident_identity_merge",
            "incident_identity_split",
            "claim_supersession",
            "source_reassessment",
        ):
            result = evaluate({
                "fixture_id": operation_type,
                "operation": {"operation_type": operation_type},
                "before_measures": before,
                "after_measures": dict(before),
                "expected_state": "PASS",
            })
            self.assertEqual(result["actual"], "PASS", operation_type)

    def test_unadjudicated_measure_change_is_rejected(self):
        result = evaluate({
            "fixture_id": "UNADJUDICATED-CHANGE",
            "operation": {"operation_type": "incident_identity_merge"},
            "before_measures": {"D": 10, "A": 2, "P": 8},
            "after_measures": {"D": 11, "A": 2, "P": 8},
            "expected_state": "REJECT",
        })
        self.assertEqual(result["actual"], "REJECT")
        self.assertIn("D", result["changed_measures"])

    def test_separate_adjudication_reference_blocks_automatic_credit(self):
        result = evaluate({
            "fixture_id": "SEPARATE-ADJUDICATION",
            "operation": {
                "operation_type": "incident_identity_merge",
                "separate_adjudication_ref": "adjudication_0001",
            },
            "before_measures": {"D": 10, "A": 2, "P": 8},
            "after_measures": {"D": 11, "A": 2, "P": 8},
            "expected_state": "BLOCKED",
        })
        self.assertEqual(result["actual"], "BLOCKED")
        self.assertTrue(result["issues"])

    def test_operation_payload_cannot_carry_direct_measure_delta(self):
        result = evaluate({
            "fixture_id": "DIRECT-DELTA",
            "operation": {"operation_type": "claim_supersession", "d_delta": 1},
            "before_measures": {"D": 10, "A": 2, "P": 8},
            "after_measures": {"D": 10, "A": 2, "P": 8},
            "expected_state": "REJECT",
        })
        self.assertEqual(result["actual"], "REJECT")
        self.assertTrue(any("protected measure fields" in x for x in result["issues"]))


if __name__ == "__main__":
    unittest.main()
