import hashlib
import json
import unittest

from scripts.capture_p1_v2_revision_raw_values import (
    RevisionCaptureError,
    build_capture_report,
    git_blob_sha1,
)


class RevisionRawCaptureRunTests(unittest.TestCase):
    def build(self, value):
        raw = json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        pin = {
            "commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
            "path": "fatality-ledger/incidents.json",
            "blob_sha": git_blob_sha1(raw),
            "content_sha256": hashlib.sha256(raw).hexdigest(),
        }
        return raw, pin

    def test_report_captures_all_revision_fields_with_presence_states(self):
        source = [{
            "incident_id": "INC-001",
            "revision_history": [
                {
                    "revision_id": "REV-001",
                    "old_value": None,
                    "new_value": 2,
                    "ledger_effective_at": None,
                    "recorded_at": "2026-12-01",
                    "reason": "",
                    "source_ids": [],
                },
                {
                    "revision_id": "REV-002",
                    "old_value": 2,
                    "new_value": 3,
                    "ledger_effective_at": "2026-12-02",
                    "recorded_at": "2026-12-02",
                    "reason": "correction",
                    "revision_type": "fatality_count_increase",
                    "source_ids": ["SRC-1"],
                },
            ],
        }]
        raw, pin = self.build(source)
        report = build_capture_report(raw, pin)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["incident_count"], 1)
        self.assertEqual(report["revision_row_count"], 2)
        self.assertEqual(report["capture_count"], 16)
        self.assertEqual(report["field_presence_counts"]["revision_type"], {
            "present": 1, "explicit_null": 0, "absent": 1,
        })
        self.assertEqual(report["field_presence_counts"]["old_value"], {
            "present": 1, "explicit_null": 1, "absent": 0,
        })
        self.assertEqual(report["rows"][0]["raw_captures"]["reason"]["parsed_value"], "")
        self.assertEqual(report["rows"][0]["raw_captures"]["source_ids"]["parsed_value"], [])
        self.assertEqual(report["rows"][0]["raw_captures"]["revision_type"]["presence_state"], "absent")
        self.assertFalse(report["target_v2_records_generated"])
        self.assertFalse(report["production_data_mutated"])

    def test_wrong_source_blob_or_byte_pin_is_rejected(self):
        raw, pin = self.build([{"incident_id": "INC-001", "revision_history": []}])
        pin["content_sha256"] = "0" * 64
        with self.assertRaises(RevisionCaptureError):
            build_capture_report(raw, pin)

    def test_empty_revision_history_is_valid_and_captures_zero_rows(self):
        raw, pin = self.build([{"incident_id": "INC-001", "revision_history": []}])
        report = build_capture_report(raw, pin)
        self.assertEqual(report["revision_row_count"], 0)
        self.assertEqual(report["capture_count"], 0)


if __name__ == "__main__":
    unittest.main()
