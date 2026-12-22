import hashlib
import unittest

from scripts.p1_v2_raw_token_capture import (
    RawTokenCaptureError,
    capture_json_pointer, capture_json_pointers,
)


class RawTokenCaptureTests(unittest.TestCase):
    def capture(self, source, pointer):
        return capture_json_pointer(
            source,
            pointer,
            source_commit="e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
            source_file_path="fatality-ledger/incidents.json",
            source_record_id="INC-001",
        )

    def test_multi_pointer_capture_matches_single_pointer_results(self):
        raw = b'{"revision_history":[{"reason":"x","revision_type":null,"source_ids":[]}]}' 
        requests = [
            {"pointer": "/revision_history/0/reason", "source_record_id": "INC-001"},
            {"pointer": "/revision_history/0/revision_type", "source_record_id": "INC-001"},
            {"pointer": "/revision_history/0/source_ids", "source_record_id": "INC-001"},
            {"pointer": "/revision_history/0/recorded_at", "source_record_id": "INC-001"},
        ]
        batch = capture_json_pointers(
            raw, requests,
            source_commit="e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
            source_file_path="fatality-ledger/incidents.json",
        )
        single = [
            self.capture(raw, item["pointer"])
            for item in requests
        ]
        self.assertEqual(batch, single)

    def test_present_empty_string_preserves_exact_token_and_empty_value(self):
        raw = b'{ "revision_history": [{"reason": ""}] }'
        result = self.capture(raw, "/revision_history/0/reason")
        self.assertEqual(result["presence_state"], "present")
        self.assertEqual(result["parsed_value"], "")
        self.assertEqual(result["raw_token_sha256"], hashlib.sha256(b'""').hexdigest())

    def test_explicit_null_is_distinct_and_hashes_exact_null_token(self):
        raw = b'{"revision_history":[{"ledger_effective_at": null}]}'
        result = self.capture(raw, "/revision_history/0/ledger_effective_at")
        self.assertEqual(result["presence_state"], "explicit_null")
        self.assertIsNone(result["parsed_value"])
        self.assertEqual(result["raw_token_sha256"], hashlib.sha256(b"null").hexdigest())

    def test_absent_field_has_no_parsed_value_or_token_digest(self):
        raw = b'{"revision_history":[{"recorded_at":"2026-12-01"}]}'
        result = self.capture(raw, "/revision_history/0/reason")
        self.assertEqual(result["presence_state"], "absent")
        self.assertNotIn("parsed_value", result)
        self.assertIsNone(result["raw_token_sha256"])

    def test_escaped_string_hashes_original_lexical_token_not_reserialized_value(self):
        raw = b'{"revision_history":[{"reason":"\\u0061"}]}'
        result = self.capture(raw, "/revision_history/0/reason")
        self.assertEqual(result["parsed_value"], "a")
        self.assertEqual(result["raw_token_sha256"], hashlib.sha256(b'"\\u0061"').hexdigest())
        self.assertNotEqual(result["raw_token_sha256"], hashlib.sha256(b'"a"').hexdigest())

    def test_present_empty_source_id_array_is_not_absent(self):
        raw = b'{"revision_history":[{"source_ids":[]}]}'
        result = self.capture(raw, "/revision_history/0/source_ids")
        self.assertEqual(result["presence_state"], "present")
        self.assertEqual(result["parsed_value"], [])
        self.assertEqual(result["raw_token_sha256"], hashlib.sha256(b"[]").hexdigest())

    def test_array_index_and_pointer_escaping_are_resolved(self):
        raw = b'{"a/b":{"~key":[10,20]}}'
        result = self.capture(raw, "/a~1b/~0key/1")
        self.assertEqual(result["presence_state"], "present")
        self.assertEqual(result["parsed_value"], 20)
        self.assertEqual(result["raw_token_sha256"], hashlib.sha256(b"20").hexdigest())

    def test_duplicate_object_member_is_rejected(self):
        with self.assertRaises(RawTokenCaptureError):
            self.capture(b'{"revision_history":[{"reason":"a","reason":"b"}]}', "/revision_history/0/reason")

    def test_invalid_pointer_escape_is_rejected(self):
        with self.assertRaises(RawTokenCaptureError):
            self.capture(b'{"a":1}', "/bad~2escape")

    def test_invalid_utf8_and_trailing_content_are_rejected(self):
        with self.assertRaises(RawTokenCaptureError):
            self.capture(b'{"a":"\xff"}', "/a")
        with self.assertRaises(RawTokenCaptureError):
            self.capture(b'{"a":1} trailing', "/a")

    def test_non_json_numeric_constants_are_rejected(self):
        with self.assertRaises(RawTokenCaptureError):
            self.capture(b'{"value":NaN}', "/value")
        with self.assertRaises(RawTokenCaptureError):
            self.capture(b'{"value":Infinity}', "/value")

    def test_noncanonical_array_index_is_rejected(self):
        with self.assertRaises(RawTokenCaptureError):
            self.capture(b'{"items":[10,20]}', "/items/01")

    def test_exact_source_metadata_is_required(self):
        with self.assertRaises(RawTokenCaptureError):
            capture_json_pointer(
                b'{"a":1}', "/a",
                source_commit="", source_file_path="x.json", source_record_id="INC-1",
            )


if __name__ == "__main__":
    unittest.main()
