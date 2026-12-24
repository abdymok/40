import unittest
from pathlib import Path

from scripts.check_p1_v2_tranche_two_semantics import run


class TrancheTwoSemanticTests(unittest.TestCase):
    def test_all_fourteen_scenarios_match_declared_semantic_outcomes(self):
        result = run(Path("fatality-ledger/fixtures/v2-evidence-model/tranche-two-ledger-record-schema-fixtures-v0.1.0-proposed.json"))
        self.assertEqual(result["fixtures_evaluated"], 14)
        self.assertEqual(result["expected_outcomes_matched"], 14)
        self.assertEqual(result["outcome_counts"], {"NOT_RUN": 3, "PASS": 7, "REJECT": 4})
        self.assertEqual(result["unexpected_outcomes"], [])

    def test_allocation_remainder_is_not_inferred(self):
        result = run()
        case = next(x for x in result["results"] if x["fixture_id"] == "T2SC-006")
        self.assertEqual(case["actual"], "REJECT")
        self.assertTrue(any("no remainder may be inferred" in issue for issue in case["issues"]))

    def test_transition_idempotency_conflict_is_rejected(self):
        result = run()
        case = next(x for x in result["results"] if x["fixture_id"] == "T2SC-012")
        self.assertEqual(case["actual"], "REJECT")
        self.assertTrue(case["issues"])


if __name__ == "__main__":
    unittest.main()
