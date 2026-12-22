import json
import unittest
from pathlib import Path

from scripts.check_p1_v2_canonical_json_digest_fixtures import run
from scripts.p1_v2_digest import (
    DigestProfileError,
    MAX_SAFE_INTEGER,
    PROFILE_ID,
    assert_safe_integer_paths,
    canonical_json_bytes,
    compute_record_digest,
    strict_json_loads,
    verify_record_digest,
)

FIXTURE = Path("fatality-ledger/fixtures/v2-evidence-model/canonical-json-digest-profile-fixtures-v0.1.0-proposed.json")


class CanonicalJsonDigestTests(unittest.TestCase):
    def test_all_pinned_decision_158_fixture_outcomes_match(self):
        summary, code = run(FIXTURE)
        self.assertEqual(code, 0, summary["mismatches"])
        self.assertEqual(summary["fixtures_evaluated"], 12)
        self.assertEqual(summary["expected_outcomes_matched"], 12)
        self.assertEqual(summary["outcome_counts"], {"PASS": 10, "REJECT": 2, "FAIL": 0})

    def test_duplicate_members_are_rejected_at_nested_depth(self):
        with self.assertRaises(DigestProfileError):
            strict_json_loads(b'{"outer":{"x":1,"x":2}}')

    def test_digest_field_is_excluded_but_other_properties_are_included(self):
        base = {
            "record_type": "validation_run_report",
            "result_digest_profile": PROFILE_ID,
            "result_digest": None,
            "summary": "stable",
        }
        with_digest = dict(base, result_digest="f" * 64)
        self.assertEqual(compute_record_digest(base), compute_record_digest(with_digest))
        changed = dict(base, summary="changed")
        self.assertNotEqual(compute_record_digest(base), compute_record_digest(changed))

    def test_safe_integer_boundary(self):
        assert_safe_integer_paths({"quantity": MAX_SAFE_INTEGER}, ["/quantity"])
        with self.assertRaises(DigestProfileError):
            assert_safe_integer_paths({"quantity": MAX_SAFE_INTEGER + 1}, ["/quantity"])

    def test_null_and_absent_remain_distinct(self):
        common = {
            "record_type": "validation_run_report",
            "result_digest_profile": PROFILE_ID,
            "result_digest": None,
        }
        explicit_null = dict(common, note=None)
        absent = dict(common)
        self.assertNotEqual(canonical_json_bytes(explicit_null), canonical_json_bytes(absent))

    def test_digest_verification_requires_exact_profile(self):
        record = {
            "record_type": "validation_run_report",
            "result_digest_profile": PROFILE_ID,
            "result_digest": None,
            "summary": "verified",
        }
        record["result_digest"] = compute_record_digest(record)
        self.assertTrue(verify_record_digest(record))
        record["result_digest_profile"] = "other"
        with self.assertRaises(DigestProfileError):
            verify_record_digest(record)


if __name__ == "__main__":
    unittest.main()
