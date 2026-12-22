import hashlib
import json
import unittest

from scripts.verify_p1_v2_mapping_field_inventory import verify


def inputs():
    inventory = {
        "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
        "source_file": "fatality-ledger/incidents.json",
        "families": {
            "incident": {
                "record_count": 1,
                "fields": [{
                    "field_path_pattern": "/incident_date",
                    "occurrences": 1,
                    "explicit_null_occurrences": 0,
                    "value_types": {"string": 1},
                }],
            },
            "revision": {"record_count": 0, "fields": []},
            "source": {"record_count": 0, "fields": []},
        },
    }
    raw = (json.dumps(inventory, sort_keys=True, separators=(",", ":")) + "\n").encode()
    plan = {
        "source_pin": {
            "commit": inventory["source_commit"],
            "path": inventory["source_file"],
        },
        "source_field_inventory": {
            "sha256": hashlib.sha256(raw).hexdigest(),
            "field_template_count": 1,
        },
        "source_field_templates": [{
            "source_record_family": "incident",
            "source_pointer_template": "/incident_date",
        }],
        "mappings": [{
            "source_record_family": "incident",
            "source_pointer_template": "/incident_date",
        }],
    }
    return plan, inventory, raw


class MappingFieldInventoryTests(unittest.TestCase):
    def test_exact_pinned_census_match_passes(self):
        plan, inventory, raw = inputs()
        result = verify(plan, inventory, raw)
        self.assertEqual(result["state"], "PASS", result["blocking_failures"])
        self.assertEqual(result["field_template_count"], 1)
        self.assertFalse(result["target_generation_authorized"])
        self.assertEqual(result["mapping_execution"], "NOT_RUN")

    def test_wrong_inventory_digest_fails(self):
        plan, inventory, raw = inputs()
        plan["source_field_inventory"]["sha256"] = "0" * 64
        result = verify(plan, inventory, raw)
        self.assertIn("FIELD_CENSUS_BYTE_DIGEST", {
            item["check_id"] for item in result["blocking_failures"]
        })

    def test_missing_mapping_template_fails(self):
        plan, inventory, raw = inputs()
        plan["mappings"] = []
        result = verify(plan, inventory, raw)
        self.assertIn("MAPPING_ROWS_COVER_CENSUS", {
            item["check_id"] for item in result["blocking_failures"]
        })

    def test_inventory_from_different_source_commit_fails(self):
        plan, inventory, raw = inputs()
        inventory["source_commit"] = "f" * 40
        raw = (json.dumps(inventory, sort_keys=True, separators=(",", ":")) + "\n").encode()
        plan["source_field_inventory"]["sha256"] = hashlib.sha256(raw).hexdigest()
        result = verify(plan, inventory, raw)
        self.assertIn("FIELD_CENSUS_SOURCE_COMMIT", {
            item["check_id"] for item in result["blocking_failures"]
        })

    def test_inconsistent_null_and_occurrence_counts_fail(self):
        plan, inventory, raw = inputs()
        inventory["families"]["incident"]["fields"][0]["explicit_null_occurrences"] = 2
        raw = (json.dumps(inventory, sort_keys=True, separators=(",", ":")) + "\n").encode()
        plan["source_field_inventory"]["sha256"] = hashlib.sha256(raw).hexdigest()
        result = verify(plan, inventory, raw)
        self.assertIn("FIELD_CENSUS_STRUCTURE", {
            item["check_id"] for item in result["blocking_failures"]
        })


if __name__ == "__main__":
    unittest.main()
