import unittest
from scripts.check_p1_v2_incident_identity_semantics import run

class IncidentIdentityContractTests(unittest.TestCase):
    def test_merge_and_split_scenarios_match_expected_outcomes(self):
        result=run()
        self.assertEqual(result["fixtures_evaluated"],2)
        self.assertEqual(result["expected_outcomes_matched"],2)
        self.assertEqual(result["outcome_counts"],{"PASS":1,"REJECT":1})
        self.assertEqual(result["structural_record_count"],2)
        self.assertEqual(result["structural_records_valid"],2)

    def test_split_cannot_silently_drop_evidence_item(self):
        result=run()
        case=next(x for x in result["results"] if x["fixture_id"]=="IIDC-R-002")
        self.assertEqual(case["actual"],"REJECT")
        self.assertTrue(any("silently omitted" in issue for issue in case["issues"]))

if __name__=="__main__": unittest.main()
