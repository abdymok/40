import json
import tempfile
import unittest
from pathlib import Path

from scripts.verify_p1_v2_mapping_target_paths import git_blob_sha1, verify


class MappingTargetPathTests(unittest.TestCase):
    def fixture(self):
        registry = {"ledger_record_families": [{
            "name": "incident",
            "schema_file": "incident.schema.json",
        }]}
        schema = {"$defs": {"incident": {"properties": {
            "legacy_identity": {"type": "object", "properties": {
                "legacy_incident_id": {"type": "string"},
            }},
            "legacy_field_captures": {"type": "array"},
        }}}}
        raw = json.dumps(schema, separators=(",", ":")).encode()
        registry_raw = json.dumps(registry, separators=(",", ":")).encode()
        path = "fatality-ledger/schemas/incident.schema.json"
        plan = {
            "target_schema_registry_pin": {"status": "PROPOSED", "blob_sha": git_blob_sha1(registry_raw)},
            "target_schema_file_pins": [{"path": path, "blob_sha": git_blob_sha1(raw), "status": "PROPOSED"}],
            "mappings": [{
                "mapping_id": "MAP-001",
                "candidate_target_record_family": "incident",
                "candidate_target_field": "legacy_identity.legacy_incident_id",
                "candidate_target_field_path": "/legacy_identity/legacy_incident_id",
            }],
        }
        return plan, registry, {path: schema}, {path: git_blob_sha1(raw)}, git_blob_sha1(registry_raw)

    def test_exact_nested_pointer_resolves(self):
        result = verify(*self.fixture())
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertEqual(result["target_paths_resolved"], 1)
        self.assertFalse(result["target_generation_authorized"])
        self.assertEqual(result["mapping_execution"], "NOT_RUN")

    def test_missing_target_property_fails(self):
        args = list(self.fixture())
        args[0]["mappings"][0]["candidate_target_field_path"] = "/legacy_identity/missing"
        args[0]["mappings"][0]["candidate_target_field"] = "legacy_identity.missing"
        result = verify(*args)
        self.assertEqual(result["state"], "FAIL")
        self.assertIn("TARGET_PATH-013", {x["code"] for x in result["issues"]})

    def test_wildcard_and_append_tokens_fail(self):
        for pointer in ("/legacy_field_captures/*", "/legacy_field_captures/-", "legacy_field_captures"):
            args = list(self.fixture())
            args[0]["mappings"][0]["candidate_target_field_path"] = pointer
            result = verify(*args)
            self.assertIn("TARGET_PATH-009", {x["code"] for x in result["issues"]})

    def test_schema_blob_mismatch_fails(self):
        args = list(self.fixture())
        args[3]["fatality-ledger/schemas/incident.schema.json"] = "0" * 40
        result = verify(*args)
        self.assertIn("TARGET_PATH-007", {x["code"] for x in result["issues"]})

    def test_current_50_mapping_candidates_resolve_against_pinned_schemas(self):
        from scripts.verify_p1_v2_mapping_target_paths import run
        root = Path(__file__).resolve().parents[1]
        plan_path = root / "fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json"
        result, code = run(plan_path)
        self.assertEqual(code, 0, result["issues"])
        self.assertEqual(result["mapping_count"], 50)
        self.assertEqual(result["target_paths_resolved"], 29)
        self.assertEqual(result["non_field_write_rows"], 21)
        self.assertEqual(result["mapping_approval_status"], "NOT_APPROVED")
        self.assertFalse(result["target_generation_authorized"])


if __name__ == "__main__":
    unittest.main()
