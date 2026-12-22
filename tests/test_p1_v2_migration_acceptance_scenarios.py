import json
import unittest
from pathlib import Path

from scripts.run_p1_v2_migration_acceptance_scenarios import (
    PTransitionLedger,
    PublicationCoordinator,
    certify_a,
    run,
    valid_authorization,
    valid_request,
    verify_authorization,
)


ROOT = Path(__file__).resolve().parents[1]


class MigrationAcceptanceScenarioExecutionTests(unittest.TestCase):
    def test_all_70_synthetic_scenarios_match_expected_outcomes(self):
        result, code = run(ROOT)
        self.assertEqual(code, 0, result["mismatches"])
        self.assertEqual(result["scenario_count"], 70)
        self.assertEqual(result["scenarios_executed"], 70)
        self.assertEqual(result["expected_outcomes_matched"], 70)
        self.assertEqual(result["outcome_counts"], {"PASS": 37, "REJECT": 33})
        self.assertEqual(result["fixture_authoring_status_before"], "NOT_RUN")
        self.assertEqual(result["fixture_authoring_status_after"], "NOT_RUN")
        self.assertFalse(result["fixture_authoring_status_mutated"])
        self.assertFalse(result["production_data_mutated"])
        self.assertFalse(result["target_v2_records_generated"])
        self.assertEqual(result["migration_certification"], "NOT_RUN")

    def test_fixture_packs_are_byte_identical_before_and_after_execution(self):
        before = {}
        for path in ROOT.glob("fatality-ledger/fixtures/v2-evidence-model/*.json"):
            before[path] = path.read_bytes()
        run(ROOT)
        for path, content in before.items():
            self.assertEqual(path.read_bytes(), content)

    def test_authorization_is_exact_scope_and_revocation_is_effective_at_commit(self):
        auth, request = valid_authorization(), valid_request()
        self.assertTrue(verify_authorization(auth, request, "2026-12-22T12:00:00Z"))
        auth["revoked_at"] = "2026-12-22T11:59:59Z"
        self.assertFalse(verify_authorization(auth, request, "2026-12-22T12:00:00Z"))

    def test_publication_timeout_after_commit_recovers_durable_release_once(self):
        store = PublicationCoordinator()
        binding = {"checkpoint_id": "checkpoint:P616", "artifact_digest": "sha256:" + "a" * 64}
        store.prepare("attempt-1", binding)
        with self.assertRaises(TimeoutError):
            store.commit("attempt-1", gates_pass=True, authorization_valid=True,
                         artifact_durable=True, fault="after_commit")
        recovered = store.recover("attempt-1")
        self.assertEqual(recovered["state"], "committed")
        self.assertEqual(len(store.events), 1)
        self.assertEqual(store.current_release["release_id"], "release:attempt-1")

    def test_P_transition_retry_is_idempotent_but_changed_binding_is_not(self):
        ledger = PTransitionLedger()
        ledger.seed("series-A", "P609")
        transition = {
            "transition_id": "P610",
            "idempotency_key": "key:P610",
            "series_id": "series-A",
            "predecessor_id": "P609",
            "from_total": 609,
            "to_total": 610,
            "signed_delta": 1,
        }
        first = ledger.apply(transition)
        self.assertEqual(ledger.apply(dict(transition)), first)
        changed = {**transition, "to_total": 611}
        with self.assertRaises(ValueError):
            ledger.apply(changed)

    def test_A_projection_counts_only_accepted_allocations(self):
        state, value = certify_a(
            [{"status": "approved", "current": True, "decision_digest": "d"}],
            [{"status": "confirmed", "partition_digest": "p"}],
            [
                {"allocation_id": "a1", "component_id": "c1", "disposition": "accepted", "quantity": 3},
                {"allocation_id": "a2", "component_id": "c2", "disposition": "excluded", "quantity": 5},
                {"allocation_id": "a3", "component_id": "c3", "disposition": "pending", "quantity": 7},
            ],
            3, "basis", "basis",
        )
        self.assertEqual((state, value), ("PASS", 3))


if __name__ == "__main__":
    unittest.main()
