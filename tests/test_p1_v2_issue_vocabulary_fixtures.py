import json
import re
import tempfile
import unittest
from pathlib import Path

from scripts.check_p1_v2_issue_vocabulary_fixtures import ERROR_SEVERITY, evaluate_fixture, run


def event(seq, kind, prior, change, evidence=None):
    return {
        "record_type": "issue_event",
        "issue_event_id": f"event-{seq}",
        "issue_id": "issue-1",
        "sequence": seq,
        "event_kind": kind,
        "prior_event_id": prior,
        "change": change,
        "evidence_refs": evidence or [],
        "vocabulary_release_id": "release-1",
    }


def vocab_entry(entry_id, code, status="active", supersedes=None):
    return {
        "record_type": "vocabulary_entry",
        "vocab_entry_id": entry_id,
        "vocabulary_name": "issue_event_kind",
        "code": code,
        "status": status,
        "introduced_in": "release-1",
        "supersedes_entry_id": supersedes,
    }


def manifest(ids, content_hash=None):
    return {
        "record_type": "vocabulary_release_manifest",
        "release_id": "release-1",
        "entries": [{"vocabulary_name": "issue_event_kind", "entry_ids": ids}],
        "content_hash": content_hash,
    }


class IssueVocabularySemanticFixtureTests(unittest.TestCase):
    def test_sequence_gap_uses_approved_code(self):
        f = {
            "id": "T1",
            "expected": "REJECT",
            "records": [
                event(1, "opened", None, {"status": "open"}),
                event(3, "triaged", "event-1", {"status": "under_review"}),
                vocab_entry("v1", "opened"),
                vocab_entry("v2", "triaged"),
                manifest(["v1", "v2"]),
            ],
        }
        result = evaluate_fixture(f)
        self.assertEqual(result["actual"], "REJECT")
        self.assertIn("V2-ISS-001", {x["code"] for x in result["findings"]})
        self.assertIn("V2-SCH-003", {x["code"] for x in result["findings"]})

    def test_projection_replay_mismatch_uses_approved_code(self):
        f = {
            "id": "T2",
            "expected": "REJECT",
            "records": [
                event(1, "opened", None, {"status": "open"}),
                event(2, "triaged", "event-1", {"status": "under_review"}),
                vocab_entry("v1", "opened"),
                vocab_entry("v2", "triaged"),
                manifest(["v1", "v2"]),
            ],
            "projection": {"issue_id": "issue-1", "status": "open", "terminal_event_id": "event-2"},
        }
        result = evaluate_fixture(f)
        self.assertIn("V2-ISS-002", {x["code"] for x in result["findings"]})

    def test_resolution_requires_matching_evidence_and_rationale(self):
        f = {
            "id": "T3",
            "expected": "REJECT",
            "records": [
                event(1, "opened", None, {"status": "open"}),
                event(2, "resolved", "event-1", {
                    "status": "resolved",
                    "resolution_refs": [],
                    "resolution_rationale": "No evidence.",
                }),
                vocab_entry("v1", "opened"),
                vocab_entry("v2", "resolved"),
                manifest(["v1", "v2"]),
            ],
        }
        result = evaluate_fixture(f)
        self.assertIn("V2-ISS-003", {x["code"] for x in result["findings"]})

    def test_event_kind_must_match_its_approved_payload_shape(self):
        f = {
            "id": "T8",
            "expected": "REJECT",
            "records": [
                event(1, "opened", None, {
                    "status": "under_review",
                    "next_action": "Review evidence",
                }),
                vocab_entry("v1", "opened"),
                manifest(["v1"]),
            ],
        }
        result = evaluate_fixture(f)
        self.assertEqual(result["actual"], "REJECT")
        self.assertIn("V2-VOC-001", {x["code"] for x in result["findings"]})

    def test_issue_history_must_begin_with_exactly_one_opened_event(self):
        f = {
            "id": "T9",
            "expected": "REJECT",
            "records": [
                event(1, "triaged", None, {"status": "under_review", "next_action": "Review"}),
                vocab_entry("v1", "triaged"),
                manifest(["v1"]),
            ],
        }
        result = evaluate_fixture(f)
        self.assertEqual(result["actual"], "REJECT")
        self.assertIn("V2-ISS-001", {x["code"] for x in result["findings"]})

    def test_reopened_event_must_reference_exact_prior_resolution(self):
        f = {
            "id": "T10",
            "expected": "REJECT",
            "records": [
                event(1, "opened", None, {"status": "open", "materiality": "blocking", "affected_gates": ["validation"], "unknown_or_conflict": "Question"}),
                event(2, "resolved", "event-1", {"status": "resolved", "resolution_refs": [{"record_type": "claim", "record_id": "clm-1"}], "resolution_rationale": "Resolved."}, [{"record_type": "claim", "record_id": "clm-1"}]),
                event(3, "reopened", "event-2", {"status": "open", "reopen_reason": "New evidence", "resolution_event_id": "event-1"}),
                vocab_entry("v1", "opened"),
                vocab_entry("v2", "resolved"),
                vocab_entry("v3", "reopened"),
                manifest(["v1", "v2", "v3"]),
            ],
        }
        result = evaluate_fixture(f)
        self.assertEqual(result["actual"], "REJECT")
        self.assertIn("V2-ISS-005", {x["code"] for x in result["findings"]})

    def test_checker_emits_only_codes_in_the_approved_catalogue(self):
        catalogue = Path("fatality-ledger/P1-V2-VALIDATION-CONTRACT-AND-ERROR-CATALOGUE-PROPOSED-2026-12-21.md").read_text(encoding="utf-8")
        approved = set(re.findall(r"V2-[A-Z]+-\\d{3}", catalogue))
        self.assertTrue(set(ERROR_SEVERITY).issubset(approved))
        self.assertNotIn("V2-ISS-004", ERROR_SEVERITY)
        self.assertNotIn("V2-ISS-005", ERROR_SEVERITY)

    def test_invalid_evidence_added_payload_uses_typed_reference_code(self):
        f = {
            "id": "T13",
            "expected": "REJECT",
            "records": [
                event(1, "opened", None, {"status": "open", "materiality": "blocking", "affected_gates": ["validation"], "unknown_or_conflict": "Question"}),
                event(2, "evidence_added", "event-1", {"status": "open", "evidence_refs_added": ["bare-string"]}),
                vocab_entry("v1", "opened"),
                vocab_entry("v2", "evidence_added"),
                manifest(["v1", "v2"]),
            ],
        }
        result = evaluate_fixture(f)
        self.assertIn("V2-REF-001", {x["code"] for x in result["findings"]})

    def test_duplicate_code_is_rejected(self):
        f = {
            "id": "T4",
            "expected": "REJECT",
            "records": [
                vocab_entry("v1", "opened"),
                vocab_entry("v2", "opened", "deprecated"),
                manifest(["v1", "v2"]),
            ],
        }
        result = evaluate_fixture(f)
        self.assertIn("V2-VOC-002", {x["code"] for x in result["findings"]})

    def test_frozen_release_without_digest_is_blocked(self):
        f = {
            "id": "T5",
            "expected": "BLOCK",
            "pinned_release": "release-1",
            "release_state": "frozen",
            "records": [vocab_entry("v1", "opened"), manifest(["v1"])],
        }
        result = evaluate_fixture(f)
        self.assertEqual(result["actual"], "BLOCK")
        self.assertIn("V2-VOC-004", {x["code"] for x in result["findings"]})


    def test_valid_frozen_release_manifest_digest_passes(self):
        entry = {
            "record_type": "vocabulary_entry",
            "schema_version": "2.0",
            "vocab_entry_id": "vocab_11111111-1111-4111-8111-111111111111",
            "vocabulary_name": "issue_event_kind",
            "code": "opened",
            "definition": "An issue is opened.",
            "scope": "Synthetic fixture only.",
            "inclusion_notes": "The issue begins in open state.",
            "exclusion_notes": "Does not represent resolution.",
            "status": "active",
            "introduced_in": "vocab-release-test-1",
            "supersedes_entry_id": None,
            "approval_ref": "DECISION-157",
            "recorded_at": "2026-12-22T00:00:00Z",
            "recorded_by": "synthetic-test-authority",
        }
        release = {
            "record_type": "vocabulary_release_manifest",
            "schema_version": "2.0",
            "release_id": "vocab-release-test-1",
            "entries": [{
                "vocabulary_name": "issue_event_kind",
                "entry_ids": ["vocab_11111111-1111-4111-8111-111111111111"],
            }],
            "content_hash": "970b8ad17e6a437be51bed49d78d99c99bd5dc67c901befcfe3d73dfa58f33a5",
            "content_hash_profile": "RFC8785-JCS-SHA256-v1",
        }
        result = evaluate_fixture({
            "id": "T11",
            "expected": "PASS",
            "release_state": "frozen",
            "pinned_release": "vocab-release-test-1",
            "records": [entry, release],
        })
        self.assertEqual(result["actual"], "PASS")
        self.assertTrue(result["manifest_digest_checked"])

    def test_frozen_release_manifest_digest_mismatch_is_blocked(self):
        entry = {
            "record_type": "vocabulary_entry",
            "vocab_entry_id": "vocab_11111111-1111-4111-8111-111111111111",
            "vocabulary_name": "issue_event_kind",
            "code": "opened",
            "status": "active",
            "introduced_in": "vocab-release-test-1",
            "supersedes_entry_id": None,
        }
        release = {
            "record_type": "vocabulary_release_manifest",
            "release_id": "vocab-release-test-1",
            "entries": [{
                "vocabulary_name": "issue_event_kind",
                "entry_ids": ["vocab_11111111-1111-4111-8111-111111111111"],
            }],
            "content_hash": "0000000000000000000000000000000000000000000000000000000000000000",
            "schema_version": "2.0",
            "content_hash_profile": "RFC8785-JCS-SHA256-v1",
        }
        result = evaluate_fixture({
            "id": "T12",
            "expected": "BLOCK",
            "release_state": "frozen",
            "pinned_release": "vocab-release-test-1",
            "records": [entry, release],
        })
        self.assertEqual(result["actual"], "BLOCK")
        self.assertTrue(result["manifest_digest_checked"])
        self.assertIn("V2-VOC-004", {x["code"] for x in result["findings"]})

    def test_in_place_definition_mutation_is_fatal(self):
        before = {"vocab_entry_id": "v1", "definition": "original"}
        after = {"vocab_entry_id": "v1", "definition": "changed"}
        result = evaluate_fixture({
            "id": "T6", "expected": "REJECT", "records": [],
            "before": before, "after": after,
        })
        self.assertIn("V2-VOC-003", {x["code"] for x in result["findings"]})

    def test_append_only_storage_requirement_remains_blocked(self):
        result = evaluate_fixture({
            "id": "T7", "expected": "BLOCK", "records": [],
            "history_assertion": "A before/after storage mutation harness is required.",
        })
        self.assertEqual(result["actual"], "BLOCK")
        self.assertIn("append_only_storage_mutation_harness", result["checks_not_run"])

    def test_complete_decision_157_fixture_pack_matches_expected_outcomes(self):
        path = Path("fatality-ledger/fixtures/v2-evidence-model/issue-vocabulary-fixtures-v0.1.0-proposed.json")
        if not path.exists():
            self.skipTest("repository fixture pack is not present in this test environment")
        result, exit_code = run(path)
        self.assertEqual(exit_code, 0, json.dumps(result["mismatches"], indent=2))
        self.assertEqual(result["fixtures_evaluated"], 21)
        self.assertEqual(result["expected_outcomes_matched"], 21)
        self.assertEqual(result["synthetic_manifest_digest_checks"], 2)
        self.assertEqual(result["synthetic_manifest_digest_verification"], "EXECUTED")
        self.assertEqual(result["production_manifest_digest_verification"], "NOT_RUN")
        self.assertFalse(result["fixture_pack_execution_status_mutated"])


if __name__ == "__main__":
    unittest.main()
