import unittest
from scripts.check_p1_v2_incident_identity_semantics import evaluate_decision_lineage, run

class IncidentIdentityContractTests(unittest.TestCase):
    def test_merge_and_split_scenarios_match_expected_outcomes(self):
        result=run()
        self.assertEqual(result["fixtures_evaluated"],2)
        self.assertEqual(result["expected_outcomes_matched"],2)
        self.assertEqual(result["outcome_counts"],{"PASS":1,"REJECT":1})
        self.assertEqual(result["structural_record_count"],2)
        self.assertEqual(result["structural_records_valid"],2)
        self.assertEqual(result["decision_lineage"]["state"], "PASS")
        self.assertEqual(result["decision_lineage"]["record_count"], 2)

    def test_valid_identity_decision_supersession_chain(self):
        records = [
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_old", "decision_status": "superseded", "supersedes_decision_id": None},
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_new", "decision_status": "accepted", "supersedes_decision_id": "iidc_old"},
        ]
        result = evaluate_decision_lineage(records)
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["supersession_edges"], 1)

    def test_identity_decision_cannot_supersede_missing_record(self):
        records = [
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_new", "decision_status": "accepted", "supersedes_decision_id": "iidc_missing"},
        ]
        result = evaluate_decision_lineage(records)
        self.assertEqual(result["state"], "REJECT")
        self.assertTrue(any("missing decision" in x for x in result["issues"]))

    def test_superseded_predecessor_status_is_required(self):
        records = [
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_old", "decision_status": "accepted", "supersedes_decision_id": None},
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_new", "decision_status": "accepted", "supersedes_decision_id": "iidc_old"},
        ]
        result = evaluate_decision_lineage(records)
        self.assertTrue(any("must be marked superseded" in x for x in result["issues"]))

    def test_identity_decision_lineage_cannot_branch(self):
        records = [
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_old", "decision_status": "superseded", "supersedes_decision_id": None},
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_new1", "decision_status": "accepted", "supersedes_decision_id": "iidc_old"},
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_new2", "decision_status": "accepted", "supersedes_decision_id": "iidc_old"},
        ]
        result = evaluate_decision_lineage(records)
        self.assertTrue(any("branches" in x for x in result["issues"]))

    def test_identity_decision_lineage_cycles_are_rejected(self):
        records = [
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_a", "decision_status": "superseded", "supersedes_decision_id": "iidc_b"},
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_b", "decision_status": "superseded", "supersedes_decision_id": "iidc_a"},
        ]
        result = evaluate_decision_lineage(records)
        self.assertTrue(any("cycle" in x for x in result["issues"]))

    def test_duplicate_identity_decision_ids_are_rejected(self):
        record = {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_dup", "decision_status": "accepted", "supersedes_decision_id": None}
        result = evaluate_decision_lineage([record, dict(record)])
        self.assertTrue(any("duplicate" in x for x in result["issues"]))

    def test_split_cannot_silently_drop_evidence_item(self):
        result=run()
        case=next(x for x in result["results"] if x["fixture_id"]=="IIDC-R-002")
        self.assertEqual(case["actual"],"REJECT")
        self.assertTrue(any("silently omitted" in issue for issue in case["issues"]))

if __name__=="__main__": unittest.main()
