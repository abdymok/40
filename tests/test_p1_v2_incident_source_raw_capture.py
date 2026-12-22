import hashlib
import unittest

from scripts.capture_p1_v2_incident_source_raw_values import (
    CaptureError,
    build_report,
    git_blob_sha1,
)


class IncidentSourceRawCaptureTests(unittest.TestCase):
    def fixture(self):
        source = [{
            "documented_deaths": 1,
            "evidence_classification": "official_only",
            "incident_date": "2026-01-01",
            "incident_description": "A synthetic incident.",
            "incident_id": "INC-1",
            "last_verified_date": "2026-01-02",
            "location": {
                "country": "Ukraine", "district": None,
                "region": "Kyiv", "settlement": None,
            },
            "scope_classification": "civilian",
            "sources": [{
                "notes": "raw note",
                "published_at": None,
                "publisher": "Example publisher",
                "source_id": "SRC-1",
                "source_type": "media",
                "supports": ["deaths", "location"],
                "url": "https://example.test/report",
            }],
        }]
        import json
        raw = json.dumps(source, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        pin = {
            "commit": "e" * 40,
            "path": "fatality-ledger/incidents.json",
            "blob_sha": git_blob_sha1(raw),
            "content_sha256": hashlib.sha256(raw).hexdigest(),
        }
        incident_manifest = {
            "status": "PROPOSED_NOT_ALLOCATED",
            "execution_status": "NOT_RUN",
            "target_id_allocation_authorized": False,
            "source_record_count": 1,
            "unique_legacy_identity_count": 1,
            "target_incident_ids_allocated": 0,
            "source_pin": {
                "repository": "abdymok/40", "commit": pin["commit"],
                "path": pin["path"], "blob_sha": pin["blob_sha"],
                "identity_field_path": "/incident_id",
            },
            "rows": [{
                "source_record_ordinal": 0,
                "source_record_id": "INC-1",
                "legacy_incident_id": "INC-1",
                "target_incident_entity_id": None,
            }],
        }
        source_manifest = {
            "status": "PROPOSED_NOT_ALLOCATED",
            "execution_status": "NOT_RUN",
            "target_id_allocation_authorized": False,
            "source_incident_count": 1,
            "source_record_count": 1,
            "unique_legacy_source_id_count": 1,
            "target_source_ids_allocated": 0,
            "source_pin": {
                "repository": "abdymok/40", "commit": pin["commit"],
                "path": pin["path"], "blob_sha": pin["blob_sha"],
                "byte_sha256": pin["content_sha256"],
                "identity_field_path": "/sources/*/source_id",
            },
            "rows": [{
                "source_record_ordinal": 0,
                "incident_record_ordinal": 0,
                "source_array_ordinal": 0,
                "legacy_incident_id": "INC-1",
                "legacy_source_id": "SRC-1",
                "target_source_id": None,
            }],
        }
        return raw, pin, incident_manifest, source_manifest

    def test_exact_capture_preserves_incident_and_source_paths(self):
        raw, pin, incident_manifest, source_manifest = self.fixture()
        report = build_report(raw, pin, incident_manifest, source_manifest, enforce_baseline=False)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["incident_count"], 1)
        self.assertEqual(report["source_object_count"], 1)
        self.assertEqual(report["capture_count"], 25)
        self.assertFalse(report["target_v2_records_generated"])
        self.assertFalse(report["target_ids_allocated"])
        self.assertEqual(
            report["incident_rows"][0]["raw_captures"]["/location/district"]["presence_state"],
            "explicit_null",
        )
        embedded = report["incident_rows"][0]["embedded_support_captures"][0]
        self.assertEqual(embedded["parent_capture"]["source_field_path"], "/0/sources/0/supports")
        self.assertEqual(
            [x["parsed_value"] for x in embedded["child_captures"]],
            ["deaths", "location"],
        )
        source = report["source_rows"][0]
        self.assertEqual(source["raw_captures"]["/published_at"]["presence_state"], "explicit_null")
        self.assertEqual(source["raw_captures"]["/source_id"]["source_record_id"], "SRC-1")
        self.assertEqual(
            [x["parsed_value"] for x in source["raw_captures"]["/supports/*"]],
            ["deaths", "location"],
        )

    def test_source_pin_mismatch_fails_closed(self):
        raw, pin, incident_manifest, source_manifest = self.fixture()
        pin["content_sha256"] = "0" * 64
        with self.assertRaisesRegex(CaptureError, "pinned source bytes"):
            build_report(raw, pin, incident_manifest, source_manifest, enforce_baseline=False)

    def test_incident_crosswalk_order_or_identity_mismatch_fails(self):
        raw, pin, incident_manifest, source_manifest = self.fixture()
        incident_manifest["rows"][0]["source_record_ordinal"] = 1
        with self.assertRaisesRegex(CaptureError, "incident identity crosswalk mismatch"):
            build_report(raw, pin, incident_manifest, source_manifest, enforce_baseline=False)

    def test_source_crosswalk_ordinal_or_identity_mismatch_fails(self):
        raw, pin, incident_manifest, source_manifest = self.fixture()
        source_manifest["rows"][0]["source_array_ordinal"] = 1
        with self.assertRaisesRegex(CaptureError, "source identity crosswalk mismatch"):
            build_report(raw, pin, incident_manifest, source_manifest, enforce_baseline=False)


    def test_crosswalk_source_pin_mismatch_fails_closed(self):
        raw, pin, incident_manifest, source_manifest = self.fixture()
        incident_manifest["source_pin"] = {
            "repository": "abdymok/40", "commit": "f" * 40,
            "path": pin["path"], "blob_sha": pin["blob_sha"],
            "identity_field_path": "/incident_id",
        }
        with self.assertRaisesRegex(CaptureError, "incident crosswalk source pin"):
            build_report(raw, pin, incident_manifest, source_manifest, enforce_baseline=False)

    def test_nonzero_allocated_id_count_fails_closed(self):
        raw, pin, incident_manifest, source_manifest = self.fixture()
        incident_manifest.update({
            "source_pin": {"repository": "abdymok/40", "commit": pin["commit"],
                           "path": pin["path"], "blob_sha": pin["blob_sha"],
                           "identity_field_path": "/incident_id"},
            "status": "PROPOSED_NOT_ALLOCATED", "execution_status": "NOT_RUN",
            "source_record_count": 1, "unique_legacy_identity_count": 1,
            "target_incident_ids_allocated": 1,
        })
        source_manifest.update({
            "source_pin": {"repository": "abdymok/40", "commit": pin["commit"],
                           "path": pin["path"], "blob_sha": pin["blob_sha"],
                           "byte_sha256": pin["content_sha256"],
                           "identity_field_path": "/sources/*/source_id"},
            "status": "PROPOSED_NOT_ALLOCATED", "execution_status": "NOT_RUN",
            "source_incident_count": 1, "target_source_ids_allocated": 0,
        })
        with self.assertRaisesRegex(CaptureError, "zero allocated target IDs"):
            build_report(raw, pin, incident_manifest, source_manifest, enforce_baseline=False)

    def test_allocation_authority_or_existing_target_id_rejected(self):
        raw, pin, incident_manifest, source_manifest = self.fixture()
        incident_manifest["target_id_allocation_authorized"] = True
        with self.assertRaisesRegex(CaptureError, "incident ID allocation"):
            build_report(raw, pin, incident_manifest, source_manifest, enforce_baseline=False)
        raw, pin, incident_manifest, source_manifest = self.fixture()
        source_manifest["rows"][0]["target_source_id"] = "src_00000000-0000-4000-8000-000000000001"
        with self.assertRaisesRegex(CaptureError, "source identity crosswalk mismatch"):
            build_report(raw, pin, incident_manifest, source_manifest, enforce_baseline=False)


if __name__ == "__main__":
    unittest.main()
