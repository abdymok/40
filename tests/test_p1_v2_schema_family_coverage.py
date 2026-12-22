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
        self.assertEqual(result["ledger_record_family_count"], 28)
        self.assertEqual(result["shared_infrastructure_family_count"], 2)
        self.assertEqual(result["migration_report_output_count"], 10)
        self.assertEqual(result["artifact_shape_count"], 2)
        self.assertEqual(result["schema_branches_checked"], 44)
        self.assertEqual(result["family_contracts_checked"], 30)
        self.assertEqual(result["family_contract_errors"], [])
        self.assertEqual(result["unique_registry_names"], 44)
        self.assertEqual(result["missing_or_unmapped_branches"], [])
        self.assertEqual(result["production_schema_approval"], "NOT_RUN")

    def test_all_typed_incident_id_fields_use_the_incident_entity_namespace(self):
        root = Path(__file__).resolve().parents[1]
        registry = json.loads(
            (root / "fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json")
            .read_text(encoding="utf-8")
        )
        schema_files = sorted({x["schema_file"] for x in registry["ledger_record_families"]})
        expected = "^inc_[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$"
        checked = 0

        def walk(node):
            nonlocal checked
            if isinstance(node, list):
                for child in node:
                    walk(child)
            elif isinstance(node, dict):
                field = node.get("properties", {}).get("incident_id")
                if isinstance(field, dict):
                    patterns = []
                    if field.get("type") == "string" and field.get("pattern"):
                        patterns.append(field["pattern"])
                    for branch in field.get("oneOf", []):
                        if isinstance(branch, dict) and branch.get("type") == "string":
                            patterns.append(branch.get("pattern"))
                    self.assertTrue(patterns, "typed incident_id field must declare an ID pattern")
                    self.assertTrue(all(x == expected for x in patterns))
                    checked += 1
                for child in node.values():
                    walk(child)

        schemas = {}
        for name in schema_files:
            schemas[name] = json.loads(
                (root / "fatality-ledger/schemas" / name).read_text(encoding="utf-8")
            )
            walk(schemas[name])
        self.assertGreaterEqual(checked, 9)

        tranche_two = schemas["p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json"]
        timing = tranche_two["$defs"]["timing_assertion"]
        expected_subject_prefixes = {
            "incident": "inc_", "fatality_unit": "funit_", "count_cohort": "coh_",
            "source": "src_", "claim": "clm_", "scope_decision": "sdec_",
            "p_checkpoint": "pchk_",
        }
        conditions = {
            item["if"]["properties"]["subject_type"]["const"]:
            item["then"]["properties"]["subject_id"]["pattern"]
            for item in timing["allOf"]
            if item.get("if", {}).get("properties", {}).get("subject_type", {}).get("const")
        }
        self.assertEqual(set(conditions), set(expected_subject_prefixes))
        for subject_type, prefix in expected_subject_prefixes.items():
            self.assertTrue(conditions[subject_type].startswith("^" + prefix))

    def test_legacy_mapping_schema_accepts_variable_one_to_many_cardinality(self):
        root = Path(__file__).resolve().parents[1]
        schema_path = root / "fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        cardinalities = schema["$defs"]["legacy_mapping"]["properties"]["mapping_cardinality"]["enum"]
        self.assertIn("one_to_many_variable", cardinalities)

    def test_source_support_labels_have_raw_capture_only_destination(self):
        from jsonschema import Draft202012Validator

        root = Path(__file__).resolve().parents[1]
        schema_path = root / "fatality-ledger/schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        source_schema = {"$schema": schema["$schema"], "$ref": "#/$defs/source", "$defs": schema["$defs"]}
        validator = Draft202012Validator(source_schema)
        record = {
            "schema_version": "2.0",
            "record_type": "source",
            "source_id": "src_00000000-0000-4000-8000-000000000001",
            "original_url": None,
            "publisher": None,
            "title": None,
            "source_type": "official",
            "language": "uk",
            "current_version_id": None,
            "created_at": "2026-12-22T00:00:00Z",
            "created_by": "fixture",
            "legacy_field_captures": [
                {
                    "field_path": "/supports",
                    "capture": {
                        "presence_state": "present",
                        "parsed_value": ["event_date"],
                        "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                        "source_file_path": "fatality-ledger/incidents.json",
                        "source_record_id": "LEGACY-SOURCE-001",
                        "source_field_path": "/supports",
                        "raw_token_sha256": "a" * 64,
                    },
                },
                {
                    "field_path": "/supports/*",
                    "capture": {
                        "presence_state": "present",
                        "parsed_value": "event_date",
                        "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                        "source_file_path": "fatality-ledger/incidents.json",
                        "source_record_id": "LEGACY-SOURCE-001",
                        "source_field_path": "/supports/0",
                        "raw_token_sha256": "b" * 64,
                    },
                },
                {
                    "field_path": "/published_at",
                    "capture": {
                        "presence_state": "present",
                        "parsed_value": "2026-12-21T14:35:00+02:00",
                        "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                        "source_file_path": "fatality-ledger/incidents.json",
                        "source_record_id": "LEGACY-SOURCE-001",
                        "source_field_path": "/published_at",
                        "raw_token_sha256": "c" * 64,
                    },
                },
            ],
        }
        self.assertEqual(list(validator.iter_errors(record)), [])

        invalid = json.loads(json.dumps(record))
        invalid["supports"] = ["event_date"]
        self.assertTrue(list(validator.iter_errors(invalid)))

    def test_incident_entity_requires_v2_identity_and_preserves_legacy_key(self):
        from jsonschema import Draft202012Validator

        root = Path(__file__).resolve().parents[1]
        schema_path = root / "fatality-ledger/schemas/p1-v2-incident-identity-entity-1.0-proposed.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        record = {
            "schema_version": "2.0",
            "record_type": "incident",
            "incident_entity_id": "inc_00000000-0000-4000-8000-000000000001",
            "legacy_identity": {
                "legacy_incident_id": "LEGACY-001",
                "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                "source_file_path": "fatality-ledger/incidents.json",
                "source_record_id": "LEGACY-001",
                "source_field_path": "/incident_id",
                "raw_token_sha256": None,
            },
            "legacy_field_captures": [],
            "recorded_at": "2026-12-22T00:00:00Z",
            "recorded_by": "fixture",
        }
        self.assertEqual(list(validator.iter_errors(record)), [])

        invalid = json.loads(json.dumps(record))
        invalid["incident_entity_id"] = "LEGACY-001"
        self.assertTrue(list(validator.iter_errors(invalid)))

        invalid = json.loads(json.dumps(record))
        invalid["legacy_identity"]["legacy_incident_id"] = ""
        self.assertTrue(list(validator.iter_errors(invalid)))

    def test_incident_entity_preserves_explicit_null_and_absent_states_distinctly(self):
        from jsonschema import Draft202012Validator

        root = Path(__file__).resolve().parents[1]
        schema_path = root / "fatality-ledger/schemas/p1-v2-incident-identity-entity-1.0-proposed.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)
        field_paths = schema["$defs"]["incident"]["properties"]["legacy_field_captures"]["items"]["properties"]["field_path"]["enum"]
        self.assertIn("/sources/*/supports", field_paths)
        self.assertIn("/sources/*/supports/*", field_paths)
        base = {
            "schema_version": "2.0",
            "record_type": "incident",
            "incident_entity_id": "inc_00000000-0000-4000-8000-000000000001",
            "legacy_identity": {
                "legacy_incident_id": "LEGACY-001",
                "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                "source_file_path": "fatality-ledger/incidents.json",
                "source_record_id": "LEGACY-001",
                "source_field_path": "/incident_id",
                "raw_token_sha256": None,
            },
            "legacy_field_captures": [
                {
                    "field_path": "/location/district",
                    "capture": {
                        "presence_state": "explicit_null",
                        "parsed_value": None,
                        "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                        "source_file_path": "fatality-ledger/incidents.json",
                        "source_record_id": "LEGACY-001",
                        "source_field_path": "/location/district",
                        "raw_token_sha256": "a" * 64,
                    },
                },
                {
                    "field_path": "/location/settlement",
                    "capture": {
                        "presence_state": "absent",
                        "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                        "source_file_path": "fatality-ledger/incidents.json",
                        "source_record_id": "LEGACY-001",
                        "source_field_path": "/location/settlement",
                        "raw_token_sha256": None,
                    },
                },
            ],
            "recorded_at": "2026-12-22T00:00:00Z",
            "recorded_by": "fixture",
        }
        self.assertEqual(list(validator.iter_errors(base)), [])

        invalid = json.loads(json.dumps(base))
        invalid["legacy_field_captures"][0]["capture"].pop("parsed_value")
        self.assertTrue(list(validator.iter_errors(invalid)))

        invalid = json.loads(json.dumps(base))
        invalid["legacy_field_captures"][1]["capture"]["parsed_value"] = None
        self.assertTrue(list(validator.iter_errors(invalid)))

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

    def test_revision_annotation_raw_metadata_preserves_present_null_absent_and_empty_array(self):
        from jsonschema import Draft202012Validator

        root = Path(__file__).resolve().parents[1]
        schema_path = root / "fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        validator = Draft202012Validator(schema)

        def capture(state, field_path, parsed_value_marker=...):
            value = {
                "presence_state": state,
                "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                "source_file_path": "fatality-ledger/incidents.json",
                "source_record_id": "INC-001",
                "source_field_path": field_path,
                "raw_token_sha256": None if state == "absent" else "a" * 64,
            }
            if parsed_value_marker is not ...:
                value["parsed_value"] = parsed_value_marker
            return value

        record = {
            "schema_version": "2.0",
            "record_type": "revision_annotation",
            "revision_annotation_id": "rann_00000000-0000-4000-8000-000000000001",
            "legacy_source_pin": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
            "legacy_file_path": "fatality-ledger/incidents.json",
            "incident_id": "inc_00000000-0000-4000-8000-000000000001",
            "legacy_revision_id": "REV-001",
            "legacy_revision_index": 0,
            "legacy_old_value_raw": capture("present", "/revision_history/0/old_value", 1),
            "legacy_new_value_raw": capture("present", "/revision_history/0/new_value", 2),
            "legacy_effective_at_raw": capture("explicit_null", "/revision_history/0/ledger_effective_at", None),
            "legacy_recorded_at_raw": capture("present", "/revision_history/0/recorded_at", "2026-12-01"),
            "legacy_reason_raw": capture("explicit_null", "/revision_history/0/reason", None),
            "legacy_revision_type_raw": capture("absent", "/revision_history/0/revision_type"),
            "legacy_source_ids_raw": capture("present", "/revision_history/0/source_ids", []),
            "proposed_revision_kind": None,
            "mapping_status": "blocked",
            "evidence_refs": [],
            "rationale": "Raw legacy values are retained without semantic substitution.",
            "supersedes_annotation_id": None,
            "recorded_at": "2026-12-22T00:00:00Z",
            "recorded_by": None,
        }
        self.assertEqual(list(validator.iter_errors(record)), [])

        invalid = json.loads(json.dumps(record))
        invalid["legacy_revision_type_raw"]["parsed_value"] = None
        self.assertTrue(list(validator.iter_errors(invalid)))

        invalid_absent = json.loads(json.dumps(record))
        invalid_absent["legacy_revision_type_raw"]["parsed_value"] = "fatality_count_increase"
        self.assertTrue(list(validator.iter_errors(invalid_absent)))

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
                "ledger_record_families": 28,
                "shared_infrastructure_record_families": 2,
                "migration_report_outputs": 10,
                "artifact_shapes": 2,
            },
        }
        result = evaluate_registry(registry, Path("/nonexistent"))
        self.assertEqual(result["state"], "REJECT")
        self.assertTrue(any("must contain exactly 28" in x for x in result["issues"]))


if __name__ == "__main__":
    unittest.main()
