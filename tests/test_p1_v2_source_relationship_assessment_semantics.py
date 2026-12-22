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
        self.assertEqual(summary["fixtures_evaluated"], 19)
        self.assertEqual(summary["expected_outcomes_matched"], 19)
        self.assertEqual(summary["outcome_counts"], {"PASS": 9, "REJECT": 10})
        self.assertEqual(summary["unexpected_outcomes"], [])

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
