import json
import tempfile
import unittest
from pathlib import Path

from scripts.run_p1_v2_structural_fixtures import load_schemas, run


class StructuralFixtureRunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.schemas = self.root / "schemas"
        self.fixtures = self.root / "fixtures"
        self.schemas.mkdir()
        self.fixtures.mkdir()
        schema = {
            "$schema": "https://json-schema.org/draft/2020-12/schema",
            "type": "object",
            "properties": {
                "record_type": {"const": "example_record"},
                "record_id": {"type": "string", "minLength": 1},
            },
            "required": ["record_type", "record_id"],
            "additionalProperties": False,
        }
        (self.schemas / "example.schema.json").write_text(
            json.dumps(schema), encoding="utf-8"
        )

    def tearDown(self):
        self.temp.cleanup()

    def write_pack(self, fixtures):
        pack = {"execution_status": "NOT_RUN", "fixtures": fixtures}
        (self.fixtures / "pack.json").write_text(json.dumps(pack), encoding="utf-8")

    def test_positive_embedded_record_is_structurally_checked(self):
        self.write_pack([{
            "fixture_id": "POS-1",
            "expected_outcome": "PASS",
            "records": [{"record_type": "example_record", "record_id": "one"}],
        }])
        result, exit_code = run(self.fixtures, self.schemas)
        self.assertEqual(exit_code, 0)
        self.assertEqual(result["embedded_record_instances_checked"], 1)
        self.assertEqual(result["positive_scenarios_structurally_valid"], 1)
        self.assertTrue(result["read_only"])

    def test_invalid_positive_record_fails_runner(self):
        self.write_pack([{
            "fixture_id": "POS-2",
            "expected_outcome": "PASS",
            "records": [{"record_type": "example_record", "record_id": ""}],
        }])
        result, exit_code = run(self.fixtures, self.schemas)
        self.assertEqual(exit_code, 1)
        self.assertEqual(len(result["positive_scenario_failures"]), 1)

    def test_negative_structural_failure_is_observed_not_misgraded(self):
        self.write_pack([{
            "fixture_id": "NEG-1",
            "expected_outcome": "REJECT",
            "records": [{"record_type": "example_record"}],
        }])
        result, exit_code = run(self.fixtures, self.schemas)
        self.assertEqual(exit_code, 0)
        self.assertEqual(result["negative_scenarios_with_structural_errors_not_graded"], 1)

    def test_explicit_structural_reject_is_matched(self):
        self.write_pack([{
            "fixture_id": "NEG-STRUCT-1",
            "expected_outcome": "REJECT",
            "expected_structural_outcome": "REJECT",
            "records": [{"record_type": "example_record"}],
        }])
        result, exit_code = run(self.fixtures, self.schemas)
        self.assertEqual(exit_code, 0)
        self.assertEqual(result["negative_structural_expected_outcomes_matched"], 1)
        self.assertEqual(result["structural_expected_outcome_mismatches"], [])

    def test_explicit_structural_reject_without_schema_error_fails(self):
        self.write_pack([{
            "fixture_id": "NEG-STRUCT-2",
            "expected_outcome": "REJECT",
            "expected_structural_outcome": "REJECT",
            "records": [{"record_type": "example_record", "record_id": "one"}],
        }])
        result, exit_code = run(self.fixtures, self.schemas)
        self.assertEqual(exit_code, 1)
        self.assertEqual(result["structural_expected_outcome_mismatches"][0]["actual"], "PASS")

    def test_descriptive_only_scenario_remains_without_payload(self):
        self.write_pack([{
            "fixture_id": "DESC-1",
            "expected_outcome": "PASS",
            "acceptance_criterion": "A scenario description is not an input record.",
        }])
        result, exit_code = run(self.fixtures, self.schemas)
        self.assertEqual(exit_code, 0)
        self.assertEqual(result["scenarios_without_record_payload"], 1)
        self.assertEqual(result["embedded_record_instances_checked"], 0)


    def test_explicitly_excluded_transitional_pack_is_reported_not_executed(self):
        pack = {
            "execution_status": "NOT_RUN",
            "structural_validation_eligibility": "EXCLUDED_PENDING_SCHEMA_RECONCILIATION",
            "structural_validation_exclusion_reason": "Transitional record shape.",
            "fixtures": [{
                "fixture_id": "EXCL-1",
                "expected_outcome": "PASS",
                "records": [{"record_type": "unknown_legacy_shape"}],
            }],
        }
        (self.fixtures / "pack.json").write_text(json.dumps(pack), encoding="utf-8")
        result, exit_code = run(self.fixtures, self.schemas)
        self.assertEqual(exit_code, 0)
        self.assertEqual(result["excluded_fixture_packs"], 1)
        self.assertEqual(result["excluded_fixture_scenarios"], 1)
        self.assertEqual(result["embedded_record_instances_checked"], 0)
        self.assertEqual(result["packs"][0]["structural_validation_status"], "EXCLUDED")


    def test_repository_schema_bundle_registers_all_ten_report_branches(self):
        schemas, errors = load_schemas(Path("fatality-ledger/schemas"))
        self.assertEqual(errors, [])
        expected = {
            "source_pin_report",
            "incident_preservation_report",
            "revision_map_report",
            "null_effective_date_report",
            "partial_inclusion_report",
            "historical_p_inventory_report",
            "indeterminacy_exception_report",
            "delayed_death_timing_report",
            "before_after_arithmetic_report",
            "compatibility_report",
        }
        self.assertTrue(expected.issubset(set(schemas)))


if __name__ == "__main__":
    unittest.main()
