import json
import tempfile
import unittest
from pathlib import Path

from scripts.check_p1_v2_schema_family_coverage import _family_contract_errors, evaluate_registry, run


class SchemaFamilyCoverageTests(unittest.TestCase):
    def test_authoritative_registry_maps_all_declared_schema_branches(self):
        result, code = run()
        self.assertEqual(code, 0, result["issues"])
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["ledger_record_family_count"], 27)
        self.assertEqual(result["shared_infrastructure_family_count"], 2)
        self.assertEqual(result["migration_report_output_count"], 10)
        self.assertEqual(result["artifact_shape_count"], 2)
        self.assertEqual(result["schema_branches_checked"], 43)
        self.assertEqual(result["family_contracts_checked"], 29)
        self.assertEqual(result["family_contract_errors"], [])
        self.assertEqual(result["unique_registry_names"], 43)
        self.assertEqual(result["missing_or_unmapped_branches"], [])
        self.assertEqual(result["production_schema_approval"], "NOT_RUN")

    def test_revision_annotation_preserves_raw_legacy_revision_metadata(self):
        root = Path(__file__).resolve().parents[1]
        schema_path = root / "fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        revision = schema["$defs"]["revision_annotation"]
        required = set(revision["required"])
        properties = revision["properties"]
        raw_fields = (
            "legacy_recorded_at_raw",
            "legacy_reason_raw",
            "legacy_revision_type_raw",
            "legacy_source_ids_raw",
        )
        for field in raw_fields:
            self.assertIn(field, required)
            self.assertEqual(properties[field]["$ref"], "#/$defs/raw_value_capture")
        self.assertNotEqual(properties["recorded_at"].get("$ref"), "#/$defs/raw_value_capture")
        self.assertNotEqual(properties["proposed_revision_kind"].get("$ref"), "#/$defs/raw_value_capture")
        self.assertNotEqual(properties["evidence_refs"].get("$ref"), "#/$defs/raw_value_capture")
        self.assertFalse(revision["additionalProperties"])

    def test_family_contract_rejects_wrong_schema_version_and_unrequired_primary_id(self):
        schema = {
            "$defs": {
                "source": {
                    "type": "object",
                    "properties": {
                        "record_type": {"const": "source"},
                        "schema_version": {"const": "1.0"},
                        "source_id": {"type": "string"},
                    },
                    "required": ["record_type", "schema_version"],
                    "additionalProperties": True,
                }
            }
        }
        entry = {
            "name": "source",
            "location": "$defs",
            "primary_id_field": "source_id",
        }
        errors = _family_contract_errors(schema, entry)
        self.assertTrue(any("schema_version" in x for x in errors))
        self.assertTrue(any("not required" in x for x in errors))
        self.assertTrue(any("additionalProperties=false" in x for x in errors))

    def test_same_name_in_distinct_categories_is_allowed(self):
        registry = {
            "ledger_record_families": [{"name": "issue", "schema_file": "x.json", "location": "$defs"}],
            "shared_infrastructure_record_families": [],
            "migration_report_outputs": [{"name": "issue", "schema_file": "x.json", "location": "$defs"}],
            "artifact_shapes": [],
            "common_report_definitions": [],
            "embedded_objects": [],
            "counts": {
                "ledger_record_families": 1,
                "shared_infrastructure_record_families": 0,
                "migration_report_outputs": 1,
                "artifact_shapes": 0,
            },
        }
        result = evaluate_registry(registry, Path("/nonexistent"))
        self.assertTrue(any("missing or unsafe schema file" in x for x in result["issues"]))
        self.assertFalse(any("duplicated within" in x for x in result["issues"]))

    def test_registry_count_mismatch_is_rejected(self):
        registry = {
            "ledger_record_families": [],
            "shared_infrastructure_record_families": [],
            "migration_report_outputs": [],
            "artifact_shapes": [],
            "common_report_definitions": [],
            "embedded_objects": [],
            "counts": {
                "ledger_record_families": 27,
                "shared_infrastructure_record_families": 2,
                "migration_report_outputs": 10,
                "artifact_shapes": 2,
            },
        }
        result = evaluate_registry(registry, Path("/nonexistent"))
        self.assertEqual(result["state"], "REJECT")
        self.assertTrue(any("must contain exactly 27" in x for x in result["issues"]))


if __name__ == "__main__":
    unittest.main()
