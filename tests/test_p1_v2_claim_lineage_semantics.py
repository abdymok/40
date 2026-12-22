import unittest

from scripts.check_p1_v2_claim_lineage_semantics import evaluate


def rid(prefix, number):
    return f"{prefix}00000000-0000-4000-8000-{number:012d}"


def claim(number, prior=None, proposition_type="location", incident="inc-1", subject=None):
    return {
        "record_type": "claim", "claim_id": rid("clm_", number),
        "incident_id": incident, "proposition_type": proposition_type,
        "proposition": f"Proposition {number}", "subject_ref": subject,
        "supersedes_claim_id": rid("clm_", prior) if prior else None,
    }


def link(number, claim_number):
    return {
        "record_type": "claim_source_link", "claim_source_link_id": rid("csl_", number),
        "claim_id": rid("clm_", claim_number),
    }


def assessment(number, claim_number, status="supported", prior=None, prior_claim=None, evidence=None):
    return {
        "record_type": "claim_assessment", "claim_assessment_id": rid("cas_", number),
        "claim_id": rid("clm_", claim_number), "status": status,
        "supersedes_assessment_id": rid("cas_", prior) if prior else None,
        "supersedes_claim_id": rid("clm_", prior_claim) if prior_claim else None,
        "evidence_link_ids": [rid("csl_", x) for x in (evidence or [])],
    }


class ClaimLineageSemanticTests(unittest.TestCase):
    def test_valid_claim_correction_keeps_assessment_lineage_separate(self):
        records = [
            claim(1), claim(2, prior=1),
            link(1, 1), link(2, 2),
            assessment(1, 1, "supported", evidence=[1]),
            assessment(2, 2, prior_claim=1, evidence=[2]),
        ]
        result = evaluate({"id": "valid-correction", "expected_semantic_outcome": "PASS", "records": records})
        self.assertEqual(result["actual"], "PASS")
        self.assertEqual(result["issues"], [])

    def test_claim_correction_cannot_change_proposition_type(self):
        records = [claim(1), claim(2, prior=1, proposition_type="event_date")]
        result = evaluate({"id": "wrong-type", "expected_semantic_outcome": "REJECT", "records": records})
        self.assertEqual(result["actual"], "REJECT")
        self.assertTrue(any("proposition type" in x for x in result["issues"]))

    def test_claim_lineage_cannot_branch(self):
        records = [claim(1), claim(2, prior=1), claim(3, prior=1)]
        result = evaluate({"id": "branch", "expected_semantic_outcome": "REJECT", "records": records})
        self.assertTrue(any("branches" in x for x in result["issues"]))

    def test_assessment_supersession_must_stay_on_same_claim(self):
        records = [
            claim(1), claim(2, prior=1),
            assessment(1, 1, "superseded"),
            assessment(2, 2, prior=1, prior_claim=1),
        ]
        result = evaluate({"id": "cross-claim-assessment", "expected_semantic_outcome": "REJECT", "records": records})
        self.assertTrue(any("different claim" in x for x in result["issues"]))

    def test_claim_supersession_preserves_predecessor_assessment_status(self):
        records = [
            claim(1), claim(2, prior=1),
            assessment(1, 1, "supported"),
            assessment(2, 2, prior_claim=1),
        ]
        result = evaluate({"id": "preserved-predecessor-assessment", "expected_semantic_outcome": "PASS", "records": records})
        self.assertEqual(result["actual"], "PASS")
        self.assertEqual(result["issues"], [])

    def test_assessment_record_supersession_preserves_prior_status(self):
        records = [
            claim(1), link(1, 1), link(2, 1),
            assessment(1, 1, "supported", evidence=[1]),
            assessment(2, 1, "disputed", prior=1, evidence=[2]),
        ]
        result = evaluate({"id": "assessment-history", "expected_semantic_outcome": "PASS", "records": records})
        self.assertEqual(result["actual"], "PASS")
        self.assertEqual(result["issues"], [])

    def test_assessment_evidence_link_must_belong_to_assessed_claim(self):
        records = [claim(1), claim(2), link(1, 1), assessment(2, 2, evidence=[1])]
        result = evaluate({"id": "wrong-evidence-owner", "expected_semantic_outcome": "REJECT", "records": records})
        self.assertTrue(any("another claim" in x for x in result["issues"]))

    def test_claim_lineage_cycle_is_rejected(self):
        records = [claim(1, prior=2), claim(2, prior=1)]
        result = evaluate({"id": "cycle", "expected_semantic_outcome": "REJECT", "records": records})
        self.assertTrue(any("cycle" in x for x in result["issues"]))


if __name__ == "__main__":
    unittest.main()
