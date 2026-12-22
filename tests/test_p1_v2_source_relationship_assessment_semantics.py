import json
import unittest
from pathlib import Path

from scripts.check_p1_v2_source_relationship_assessment_semantics import evaluate, run


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "fatality-ledger/fixtures/v2-evidence-model"


class SourceRelationshipAssessmentSemanticTests(unittest.TestCase):
    def test_all_declared_semantic_expectations_match(self):
        summary, code = run(FIXTURES)
        self.assertEqual(code, 0, summary["unexpected_outcomes"])
        self.assertEqual(summary["fixtures_evaluated"], 30)
        self.assertEqual(summary["expected_outcomes_matched"], 30)
        self.assertEqual(summary["outcome_counts"], {"PASS": 11, "REJECT": 19})
        self.assertEqual(summary["unexpected_outcomes"], [])

    def test_source_lineage_pack_rejects_cross_source_branch_and_cycle_cases(self):
        pack = json.loads((FIXTURES / "source-lineage-fixtures-v0.1.0-proposed.json").read_text())
        for fixture_id in ("SVL-002", "SVL-003", "SVL-004", "SVL-005", "SRL-002", "SRL-003", "SRL-004", "SAL-001", "SAL-002"):
            fixture = next(x for x in pack["fixtures"] if x["id"] == fixture_id)
            result = evaluate(fixture)
            self.assertEqual(result["actual"], "REJECT", fixture_id)
            self.assertTrue(result["issues"], fixture_id)

    def test_source_version_and_relationship_lineage_positive_cases(self):
        pack = json.loads((FIXTURES / "source-lineage-fixtures-v0.1.0-proposed.json").read_text())
        for fixture_id in ("SVL-001", "SRL-001"):
            fixture = next(x for x in pack["fixtures"] if x["id"] == fixture_id)
            result = evaluate(fixture)
            self.assertEqual(result["actual"], "PASS", fixture_id)
            self.assertEqual(result["issues"], [])

    def test_relationship_version_ownership_mismatch_is_rejected(self):
        pack = json.loads((FIXTURES / "source-relationship-fixtures-v0.1.0-proposed.json").read_text())
        fixture = next(x for x in pack["fixtures"] if x["id"] == "SREL-007")
        result = evaluate(fixture)
        self.assertEqual(result["actual"], "REJECT")
        self.assertTrue(any("different source" in x for x in result["issues"]))

    def test_source_assessment_numeric_score_is_rejected(self):
        pack = json.loads((FIXTURES / "source-assessment-fixtures-v0.1.0-proposed.json").read_text())
        fixture = next(x for x in pack["fixtures"] if x["id"] == "SASM-005")
        result = evaluate(fixture)
        self.assertEqual(result["actual"], "REJECT")
        self.assertTrue(any("numeric or ordinal" in x for x in result["issues"]))

    def test_independence_without_relationship_evidence_is_rejected(self):
        pack = json.loads((FIXTURES / "source-assessment-fixtures-v0.1.0-proposed.json").read_text())
        fixture = next(x for x in pack["fixtures"] if x["id"] == "SASM-007")
        result = evaluate(fixture)
        self.assertEqual(result["actual"], "REJECT")
        self.assertTrue(any("source_relationship evidence" in x for x in result["issues"]))

    def test_source_assessment_supersession_preserves_predecessor_status(self):
        pack = json.loads((FIXTURES / "source-assessment-fixtures-v0.1.0-proposed.json").read_text())
        fixture = next(x for x in pack["fixtures"] if x["id"] == "SASM-011")
        result = evaluate(fixture)
        self.assertEqual(result["actual"], "PASS")
        self.assertEqual(result["issues"], [])
        prior = next(x for x in fixture["records"] if x.get("source_assessment_id", "").endswith("098"))
        self.assertEqual(prior["assessment_status"], "current")

    def test_supersession_must_preserve_dimension_subject_and_scope(self):
        pack = json.loads((FIXTURES / "source-assessment-fixtures-v0.1.0-proposed.json").read_text())
        fixture = next(x for x in pack["fixtures"] if x["id"] == "SASM-010")
        result = evaluate(fixture)
        self.assertEqual(result["actual"], "REJECT")
        self.assertTrue(any("assessment dimension" in x for x in result["issues"]))
        self.assertTrue(any("subject lineage" in x for x in result["issues"]))
        self.assertTrue(any("assessment scope" in x for x in result["issues"]))


if __name__ == "__main__":
    unittest.main()
