import json
import subprocess
import unittest
from pathlib import Path

from scripts.build_p1_v2_bounded_validation_report import git_bytes, run_bounded_checkers


class BoundedValidationReportTests(unittest.TestCase):
    def test_source_pin_uses_real_git_blob_sha1_and_exact_commit_bytes(self):
        commit = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        path = "fatality-ledger/config/p1-v2-bounded-ci-config-0.1.0.json"
        blob_sha, content = git_bytes(commit, path)
        self.assertEqual(len(blob_sha), 40)
        self.assertEqual(content, Path(path).read_bytes())

    def test_report_schema_distinguishes_git_blob_sha1_from_content_sha256(self):
        schema = json.loads(Path(
            "fatality-ledger/schemas/p1-v2-validation-run-report-1.0-proposed.schema.json"
        ).read_text(encoding="utf-8"))
        source_pin = schema["properties"]["source_pins"]["items"]["properties"]
        self.assertEqual(source_pin["blob_sha"]["pattern"], "^[a-fA-F0-9]{40}$")
        self.assertEqual(source_pin["content_sha256"]["pattern"], "^[a-fA-F0-9]{64}$")

    def test_cross_record_expected_negative_outcomes_are_explicitly_matched(self):
        results = run_bounded_checkers()
        cross_record = results["cross_record_references"]
        self.assertEqual(cross_record["fixtures_evaluated"], 100)
        self.assertEqual(cross_record["expected_outcomes_matched"], 100)
        self.assertEqual(cross_record["unexpected_outcomes"], [])
        self.assertEqual(cross_record["scenario_states"], {"BLOCKED": 3, "PASS": 97})
        semantic = results["source_relationship_assessment_semantics"]
        self.assertEqual(semantic["fixtures_evaluated"], 30)
        self.assertEqual(semantic["expected_outcomes_matched"], 30)
        self.assertEqual(semantic["outcome_counts"], {"PASS": 11, "REJECT": 19})
        tranche_two = results["tranche_two_semantics"]
        self.assertEqual(tranche_two["fixtures_evaluated"], 14)
        self.assertEqual(tranche_two["expected_outcomes_matched"], 14)
        self.assertEqual(tranche_two["outcome_counts"], {"NOT_RUN": 3, "PASS": 7, "REJECT": 4})
        identity = results["incident_identity_semantics"]
        self.assertEqual(identity["fixtures_evaluated"], 2)
        self.assertEqual(identity["expected_outcomes_matched"], 2)
        self.assertEqual(identity["outcome_counts"], {"PASS": 1, "REJECT": 1})
        self.assertEqual(identity["structural_records_valid"], 2)
        self.assertEqual(identity["decision_lineage"]["state"], "PASS")
        self.assertEqual(identity["decision_lineage"]["record_count"], 2)
        self.assertEqual(identity["decision_lineage"]["supersession_edges"], 0)
        claim_lineage = results["claim_lineage_semantics"]
        self.assertEqual(claim_lineage["fixtures_evaluated"], 6)
        self.assertEqual(claim_lineage["expected_outcomes_matched"], 6)
        self.assertEqual(claim_lineage["outcome_counts"], {"PASS": 6})
        append_only = results["append_only_snapshot_semantics"]
        self.assertEqual(append_only["fixtures_evaluated"], 13)
        self.assertEqual(append_only["expected_outcomes_matched"], 13)
        self.assertEqual(append_only["outcome_counts"], {"PASS": 6, "REJECT": 7})
        self.assertEqual(append_only["production_storage_mutation_proof"], "NOT_RUN")
        legacy_graph = results["legacy_dataset_source_revision_references"]
        self.assertEqual(legacy_graph["state"], "PASS")
        self.assertEqual(legacy_graph["incident_count"], 286)
        self.assertEqual(legacy_graph["source_count"], 858)
        self.assertEqual(legacy_graph["revision_count"], 370)
        self.assertEqual(legacy_graph["revision_source_reference_count"], 744)
        dap = results["dap_nonmutation_semantics"]
        self.assertEqual(dap["fixtures_evaluated"], 10)
        self.assertEqual(dap["expected_outcomes_matched"], 10)
        self.assertEqual(dap["outcome_counts"], {"BLOCKED": 1, "PASS": 4, "REJECT": 5})
        self.assertEqual(dap["production_operation_integration_proof"], "NOT_RUN")
        meta = results["schema_meta_validation"]
        self.assertEqual(meta["state"], "PASS")
        self.assertEqual(meta["schema_count"], 9)
        self.assertEqual(meta["meta_valid_schema_count"], 9)
        self.assertGreater(meta["internal_references_checked"], 0)
        self.assertEqual(meta["external_references"], [])
        coverage = results["schema_family_coverage"]
        self.assertEqual(coverage["state"], "PASS")
        self.assertEqual(coverage["ledger_record_family_count"], 28)
        self.assertEqual(coverage["shared_infrastructure_family_count"], 2)
        self.assertEqual(coverage["migration_report_output_count"], 10)
        self.assertEqual(coverage["artifact_shape_count"], 2)
        self.assertEqual(coverage["schema_branches_checked"], 44)
        self.assertEqual(coverage["family_contracts_checked"], 30)
        self.assertEqual(coverage["family_contract_errors"], [])

    def test_bounded_config_keeps_unexecuted_full_phases_explicit(self):
        config = json.loads(Path(
            "fatality-ledger/config/p1-v2-bounded-ci-config-0.1.0.json"
        ).read_text(encoding="utf-8"))
        self.assertTrue(config["read_only"])
        self.assertIn("full_history_and_lineage_validation", config["checks_not_run"])
        self.assertIn("migration_certification_and_rollback", config["checks_not_run"])
        self.assertIn("canonical_vocabulary_manifest_digest_verification", config["checks_not_run"])
        self.assertIn("full_validation_result_reproducibility", config["checks_not_run"])
        self.assertIn("canonical_json_digest_profile_fixture_execution", config["checks_required"])
        self.assertIn("validation_run_report_digest_computation", config["executed_checks"])
        self.assertIn("scripts/p1_v2_digest.py", config["fixed_source_paths"])
        self.assertIn("incident_identity_merge_split_semantic_subset", config["executed_checks"])
        self.assertIn("scripts/check_p1_v2_incident_identity_semantics.py", config["fixed_source_paths"])
        self.assertIn("fatality-ledger/fixtures/incident-identity-contract/identity-merge-split-record-fixtures-v0.1.0-proposed.json", config["fixed_source_paths"])


if __name__ == "__main__":
    unittest.main()
