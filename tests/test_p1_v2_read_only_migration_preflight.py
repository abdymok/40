import csv
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.p1_v2_read_only_migration_preflight import (
    AUDIT_FILES,
    ENGINE_FILES,
    CSV_EXPECTATION_PATHS,
    PreflightError,
    _residual_revision_proposal_status,
    run_preflight,
)


def git(root, *args):
    return subprocess.run(
        ["git", "-C", str(root), *args],
        check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout.decode().strip()


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    if rows:
        headers = list(rows[0])
    else:
        headers = ["id"]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


class ReadOnlyMigrationPreflightTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "repo"
        self.root.mkdir()
        git(self.root, "init")
        git(self.root, "config", "user.email", "test@example.invalid")
        git(self.root, "config", "user.name", "Preflight Test")
        self._write_fixture_repo()
        git(self.root, "add", ".")
        git(self.root, "commit", "-m", "fixture source")
        self.commit = git(self.root, "rev-parse", "HEAD")
        self.out = Path(self.temp.name) / "outside-output"

    def tearDown(self):
        self.temp.cleanup()

    def _write_fixture_repo(self):
        incident = {
            "incident_id": "TEST-INCIDENT-001",
            "incident_date": "2026-12-01",
            "documented_deaths": 2,
            "scope_classification": "mixed",
            "sources": [{"source_id": "TEST-SOURCE-001"}],
            "revision_history": [{
                "revision_id": "TEST-REVISION-001",
                "source_ids": ["TEST-SOURCE-001"],
                "old_value": 1,
                "new_value": 2,
                "ledger_effective_at": None,
            }],
        }
        source = self.root / "fatality-ledger/incidents.json"
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text(json.dumps([incident]), encoding="utf-8")
        write_csv(self.root / "fatality-ledger/incident-ledger.csv", [{
            "incident_id": "TEST-INCIDENT-001", "documented_deaths": "2"
        }])

        for path in ENGINE_FILES:
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("pinned engine fixture\\n", encoding="utf-8")

        for path in AUDIT_FILES:
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            if path.endswith("p1-v2-record-family-schema-registry-0.1.0.json"):
                target.write_text(json.dumps({
                    "registry_version": "test-proposed",
                    "status": "FROZEN",
                }), encoding="utf-8")
            elif path.endswith("P-609-616-CROSSWALK-2026-12-22.csv"):
                write_csv(target, [
                    {"incident_id": "TEST-INCIDENT-001", "public_minimum_included": "true",
                     "component_deaths": "7", "decision": "accepted_two",
                     "notes": "same incident also has a separately excluded third claim"},
                    {"incident_id": "TEST-INCIDENT-001", "public_minimum_included": "false",
                     "component_deaths": "1", "decision": "excluded_pending_corroboration",
                     "notes": "third disputed excluded"},
                ])
            elif path.endswith("IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv"):
                write_csv(target, [{
                    "incident_id": "TEST-INCIDENT-001", "revision_id": "TEST-REVISION-001",
                    "revision_index": "0", "source_review_status": "UNREVIEWED",
                    "P_review_status": "UNREVIEWED",
                }])
            elif path.endswith("IMPLICIT-REVISION-CLASSIFICATION-2026-12-21.csv"):
                write_csv(target, [{
                    "incident_id": "TEST-INCIDENT-001", "revision_id": "TEST-REVISION-001",
                    "revision_index": "0", "candidate_revision_kind": "initial_record_candidate",
                }])
            elif path.endswith("EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv"):
                write_csv(target, [])
            elif path.endswith("REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv"):
                write_csv(target, [])
            elif path.endswith("RESIDUAL-REVISION-DISPOSITION-PROPOSAL-2026-12-22.csv"):
                write_csv(target, [])
            elif path.endswith(".csv"):
                write_csv(target, [{"id": "TEST-ROW-001"}])
            else:
                target.write_text("proposed fixture\n", encoding="utf-8")

    def expectations(self):
        return {
            "incident_count": 1,
            "documented_deaths": 2,
            "source_count": 1,
            "revision_count": 1,
            "revision_source_links": 1,
            "p_inventory_rows": 1,
            "p_609_616_rows": 2,
            "p_609_616_included_delta": 7,
            "partial_inclusion_rows": 1,
            "revision_status_rows": 1,
            "revision_classification_rows": 1,
            "event_date_rows": 0,
            "null_effective_date_rows": 1,
            "initial_record_crosswalk_rows": 1,
            "revision_gap_rows": 0,
            "revision_disposition_proposal_rows": 0,
            "residual_initial_rows": 0,
            "residual_later_rows": 0,
        }

    def test_pinned_preflight_emits_record_manifest_outside_repo(self):
        before = git(self.root, "status", "--porcelain")
        result = run_preflight(
            self.root, self.commit, self.commit, self.out, self.expectations()
        )
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["source_snapshot"]["documented_deaths_D"], 2)
        self.assertEqual(result["A"], {"status": "NOT_COMPUTED", "value": None})
        self.assertEqual(result["P"]["itemized_609_to_616_delta"], 7)
        self.assertEqual(result["P"]["cumulative_historical_reconciliation"], "PARTIAL")
        self.assertFalse(result["P"]["disputed_third_sloviansk_worker_included"])
        self.assertEqual(result["revision_population"], {
            "source_total": 1, "initial": 1, "later_non_date": 0, "event_date": 0,
            "review_status_register": 1, "residual_gap_register": 0,
            "review_status_register_disjoint": True, "residual_gap_register_disjoint": True,
            "all_source_revision_ids_reconciled": True,
        })
        self.assertTrue(result["residual_revision_proposal"]["all_ids_match_gap_register"])
        manifest = json.loads((self.out / "record-preservation-manifest.json").read_text())
        self.assertEqual(manifest["record_count"], 1)
        self.assertEqual(manifest["records"][0]["legacy_incident_id"], "TEST-INCIDENT-001")
        self.assertTrue((self.out / "preflight-summary.md").exists())
        field_inventory = json.loads((self.out / "legacy-field-inventory.json").read_text())
        revision_null = next(
            row for row in field_inventory["field_occurrences"]
            if row["record_type"] == "revision"
            and row["field_pointer"] == "/ledger_effective_at"
        )
        self.assertTrue(revision_null["explicit_null"])
        self.assertEqual(revision_null["value_type"], "null")
        self.assertEqual(field_inventory["families"]["source"]["record_count"], 1)
        self.assertEqual(before, git(self.root, "status", "--porcelain"))


    def test_approved_review_register_does_not_change_canonical_source_status(self):
        rows = [{
            "revision_id": "REV-001",
            "revision_index": "0",
            "disposition_state": "MAINTAINER_APPROVED_REVIEW_REGISTER_ONLY",
            "source_register_status": "NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION",
            "source_evidence_review": "NOT_REVIEWED_IN_THIS_TRANCHE",
        }]
        result = _residual_revision_proposal_status(rows, {"REV-001"})
        self.assertTrue(all(result.values()))
        self.assertTrue(result["review_register_approved_only"])
        self.assertTrue(result["source_register_states_unchanged"])

    def test_preflight_rejects_any_canonical_source_register_status_change(self):
        rows = [{
            "revision_id": "REV-001",
            "revision_index": "0",
            "disposition_state": "MAINTAINER_APPROVED_REVIEW_REGISTER_ONLY",
            "source_register_status": "REVIEWED / ACCEPTED",
            "source_evidence_review": "NOT_REVIEWED_IN_THIS_TRANCHE",
        }]
        result = _residual_revision_proposal_status(rows, {"REV-001"})
        self.assertTrue(result["review_register_approved_only"])
        self.assertFalse(result["source_register_states_unchanged"])
        self.assertFalse(all(result.values()))

    def test_preflight_rejects_unapproved_or_misapplied_review_register_rows(self):
        rows = [{
            "revision_id": "REV-001",
            "revision_index": "0",
            "disposition_state": "PROPOSED_NOT_APPLIED",
            "source_register_status": "NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION",
            "source_evidence_review": "NOT_REVIEWED_IN_THIS_TRANCHE",
        }]
        result = _residual_revision_proposal_status(rows, {"REV-001"})
        self.assertFalse(result["review_register_approved_only"])
        self.assertTrue(result["source_register_states_unchanged"])
        self.assertFalse(all(result.values()))

    def test_preflight_rejects_registry_reverted_to_proposed_after_freeze(self):
        path = self.root / "fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        data["status"] = "PROPOSED"
        path.write_text(json.dumps(data), encoding="utf-8")
        git(self.root, "add", ".")
        git(self.root, "commit", "-m", "registry reverted to proposed")
        bad_commit = git(self.root, "rev-parse", "HEAD")
        result = run_preflight(
            self.root, bad_commit, bad_commit,
            self.out, self.expectations()
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("V2_SCHEMA_REGISTRY_IS_FROZEN", {
            item["check_id"] for item in result["blocking_failures"]
        })

    def test_refuses_output_inside_repository(self):
        with self.assertRaises(PreflightError):
            run_preflight(
                self.root, self.commit, self.commit,
                self.root / "forbidden-output", self.expectations()
            )

    def test_rejects_json_csv_death_mismatch(self):
        path = self.root / "fatality-ledger/incident-ledger.csv"
        write_csv(path, [{
            "incident_id": "TEST-INCIDENT-001", "documented_deaths": "3"
        }])
        git(self.root, "add", ".")
        git(self.root, "commit", "-m", "bad CSV fixture")
        bad_commit = git(self.root, "rev-parse", "HEAD")
        with self.assertRaises(PreflightError):
            run_preflight(
                self.root, bad_commit, bad_commit,
                self.out, self.expectations()
            )

    def test_rejects_dangling_revision_source_reference(self):
        path = self.root / "fatality-ledger/incidents.json"
        data = json.loads(path.read_text())
        data[0]["revision_history"][0]["source_ids"] = ["MISSING-SOURCE"]
        path.write_text(json.dumps(data), encoding="utf-8")
        git(self.root, "add", ".")
        git(self.root, "commit", "-m", "dangling revision fixture")
        bad_commit = git(self.root, "rev-parse", "HEAD")
        with self.assertRaises(PreflightError):
            run_preflight(
                self.root, bad_commit, bad_commit,
                self.out, self.expectations()
            )


if __name__ == "__main__":
    unittest.main()
