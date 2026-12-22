import unittest
from scripts.check_p1_v2_incident_identity_semantics import evaluate, evaluate_decision_lineage, run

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
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_old", "decision_status": "accepted", "supersedes_decision_id": None},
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

    def test_supersession_preserves_predecessor_decision_status(self):
        records = [
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_old", "decision_status": "accepted", "supersedes_decision_id": None},
            {"record_type": "incident_identity_decision", "incident_identity_decision_id": "iidc_new", "decision_status": "accepted", "supersedes_decision_id": "iidc_old"},
        ]
        result = evaluate_decision_lineage(records)
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["issues"], [])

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

    def identity_fixture(self, allocation_rows, successors=None):
        return {
            "fixture_id": "IIDC-R-001",
            "records": [{
                "record_type": "incident_identity_decision",
                "operation": "split",
                "predecessor_incident_refs": [{"record_type": "incident", "record_id": "incident-old"}],
                "successor_incident_refs": [
                    {"record_type": "incident", "record_id": item}
                    for item in (successors or ["incident-new-a", "incident-new-b"])
                ],
                "evidence_refs": [{"record_type": "source_version", "record_id": "srcv_evidence-1"}],
                "claim_evidence_allocation": allocation_rows,
            }],
        }

    def allocation(self, status, target=None, reason=None, shared=None):
        return {
            "item_ref": {"record_type": "source_version", "record_id": "srcv_evidence-1"},
            "allocation_status": status,
            "successor_incident_ref": (
                {"record_type": "incident", "record_id": target} if target else None
            ),
            "unallocated_reason": reason,
            "shared_application_rationale": shared,
        }

    def test_explicitly_unallocated_evidence_with_reason_is_valid(self):
        result = evaluate(self.identity_fixture([
            self.allocation("unallocated", reason="Evidence does not distinguish the successor incidents.")
        ]))
        self.assertEqual(result["actual"], "PASS")

    def test_allocation_must_target_a_declared_successor(self):
        result = evaluate(self.identity_fixture([
            self.allocation("allocated", target="incident-not-a-successor")
        ]))
        self.assertEqual(result["actual"], "REJECT")
        self.assertTrue(any("one of this decision's successors" in x for x in result["issues"]))

    def test_shared_evidence_requires_rationale_for_each_successor(self):
        result = evaluate(self.identity_fixture([
            self.allocation("allocated", target="incident-new-a", shared="The source independently supports both successor event records."),
            self.allocation("allocated", target="incident-new-b", shared="The source independently supports both successor event records."),
        ]))
        self.assertEqual(result["actual"], "PASS")

    def test_shared_evidence_without_rationale_is_rejected(self):
        result = evaluate(self.identity_fixture([
            self.allocation("allocated", target="incident-new-a"),
            self.allocation("allocated", target="incident-new-b"),
        ]))
        self.assertEqual(result["actual"], "REJECT")
        self.assertTrue(any("shared-application rationale" in x for x in result["issues"]))

    def test_same_evidence_cannot_be_allocated_twice_to_one_successor(self):
        result = evaluate(self.identity_fixture([
            self.allocation("allocated", target="incident-new-a", shared="Repeated allocation must not duplicate a target."),
            self.allocation("allocated", target="incident-new-a", shared="Repeated allocation must not duplicate a target."),
        ]))
        self.assertEqual(result["actual"], "REJECT")

    def test_split_cannot_silently_drop_evidence_item(self):
        result=run()
        case=next(x for x in result["results"] if x["fixture_id"]=="IIDC-R-002")
        self.assertEqual(case["actual"],"REJECT")
        self.assertTrue(any("silently omitted" in issue for issue in case["issues"]))

if __name__=="__main__": unittest.main()
