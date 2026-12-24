import json
import tempfile
import unittest
from pathlib import Path

from scripts.check_p1_v2_json_pointer_fixtures import PointerError, evaluate_pointer_case, resolve_pointer, run


class JsonPointerFixtureTests(unittest.TestCase):
    def test_nested_pointer_resolves(self):
        self.assertEqual(resolve_pointer({"a": {"b": "value"}}, "/a/b"), "value")

    def test_rfc6901_escape_order_and_tokens(self):
        self.assertEqual(resolve_pointer({"a/b": {"~name": "ok"}}, "/a~1b/~0name"), "ok")
        self.assertEqual(resolve_pointer({"~1": "literal tilde-one"}, "/~01"), "literal tilde-one")

    def test_dotted_path_rejected(self):
        with self.assertRaises(PointerError) as ctx:
            resolve_pointer({"a": {"b": 1}}, "a.b")
        self.assertEqual(ctx.exception.rule, "not_json_pointer")

    def test_invalid_tilde_escape_rejected(self):
        with self.assertRaises(PointerError) as ctx:
            resolve_pointer({"a": 1}, "/a~2")
        self.assertEqual(ctx.exception.rule, "invalid_tilde_escape")

    def test_empty_root_pointer_rejected(self):
        with self.assertRaises(PointerError) as ctx:
            resolve_pointer({"a": 1}, "")
        self.assertEqual(ctx.exception.rule, "empty_pointer")

    def test_wildcard_and_array_append_rejected(self):
        with self.assertRaises(PointerError) as ctx:
            resolve_pointer({"items": [{"id": 1}]}, "/items/*/id")
        self.assertEqual(ctx.exception.rule, "wildcard_token")
        with self.assertRaises(PointerError) as ctx:
            resolve_pointer({"items": [{"id": 1}]}, "/items/-/id")
        self.assertEqual(ctx.exception.rule, "append_token")

    def test_array_index_leading_zero_rejected(self):
        with self.assertRaises(PointerError) as ctx:
            resolve_pointer({"items": [{"name": "zero"}]}, "/items/00/name")
        self.assertEqual(ctx.exception.rule, "array_index_leading_zero")

    def test_unresolved_target_rejected(self):
        with self.assertRaises(PointerError) as ctx:
            resolve_pointer({"target": {"present": 1}}, "/target/missing/value")
        self.assertEqual(ctx.exception.rule, "unresolved_target")

    def test_complete_decision_156_fixture_pack_matches_expected_outcomes(self):
        path = Path("fatality-ledger/fixtures/v2-evidence-model/json-pointer-mapping-path-fixtures-v0.1.0-proposed.json")
        if not path.exists():
            self.skipTest("repository fixture pack is not present in this test environment")
        result, exit_code = run(path)
        self.assertEqual(exit_code, 0, json.dumps(result["mismatches"], indent=2))
        self.assertEqual(result["fixtures_evaluated"], 8)
        self.assertEqual(result["expected_outcomes_matched"], 8)
        self.assertFalse(result["fixture_pack_execution_status_mutated"])


if __name__ == "__main__":
    unittest.main()
