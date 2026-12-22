import unittest
from pathlib import Path

from scripts.check_p1_v2_cross_record_references import (
    resolve_scenario, resolve_dataset, schema_fixed_reference_fields, schema_namespaces,
)


NS = {"source": "src_", "source_version": "srcv_", "claim": "clm_"}


def record(record_type, record_id, **fields):
    return {"record_type": record_type, f"{record_type}_id": record_id, **fields}


class CrossRecordReferenceTests(unittest.TestCase):
    def test_primary_namespaces_are_derived_for_core_and_aliased_families(self):
        namespaces = schema_namespaces(Path("fatality-ledger/schemas"))
        expected = {
            "source": "src_",
            "claim": "clm_",
            "incident": "inc_",
            "fatality_unit": "funit_",
            "count_cohort": "coh_",
            "scope_decision": "sdec_",
            "p_checkpoint": "pchk_",
            "count_partition": "part_",
            "issue_event": "issev_",
        }
        for family, prefix in expected.items():
            self.assertEqual(namespaces.get(family), prefix)


    def test_incident_entity_primary_namespace_is_derived_and_resolves(self):
        incident_id = "inc_00000000-0000-4000-8000-000000000001"
        incident = {
            "schema_version": "2.0",
            "record_type": "incident",
            "incident_entity_id": incident_id,
            "legacy_identity": {
                "legacy_incident_id": "LEGACY-001",
                "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                "source_file_path": "fatality-ledger/incidents.json",
                "source_record_id": "LEGACY-001",
                "source_field_path": "/incident_id",
                "raw_token_sha256": None,
            },
            "legacy_field_captures": [],
            "recorded_at": "2026-12-22T00:00:00Z",
            "recorded_by": "fixture",
        }
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={"record_type": "incident", "record_id": incident_id},
        )
        namespaces = schema_namespaces(Path("fatality-ledger/schemas"))
        result = resolve_scenario({"id": "XREF-INCIDENT-001", "records": [incident, claim]}, namespaces)
        self.assertEqual(result["state"], "PASS", result["findings"])
        self.assertEqual(result["references_checked"], 1)

    def test_all_scalar_incident_id_fields_are_fixed_to_incident_namespace(self):
        fields = schema_fixed_reference_fields(Path("fatality-ledger/schemas"))
        self.assertEqual(fields[("count_cohort", "incident_id")], "incident")
        self.assertEqual(fields[("count_partition", "incident_id")], "incident")
        self.assertEqual(fields[("scope_decision", "incident_id")], "incident")
        self.assertEqual(fields[("fatality_unit", "incident_id")], "incident")
        self.assertEqual(fields[("revision_annotation", "incident_id")], "incident")
        self.assertNotIn(("timing_assertion", "subject_id"), fields)

    def test_timing_assertion_subject_reference_uses_subject_type(self):
        incident_id = "inc_00000000-0000-4000-8000-000000000001"
        incident = {
            "schema_version": "2.0",
            "record_type": "incident",
            "incident_entity_id": incident_id,
            "legacy_identity": {
                "legacy_incident_id": "LEGACY-001",
                "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                "source_file_path": "fatality-ledger/incidents.json",
                "source_record_id": "LEGACY-001",
                "source_field_path": "/incident_id",
                "raw_token_sha256": None,
            },
            "legacy_field_captures": [],
            "recorded_at": "2026-12-22T00:00:00Z",
            "recorded_by": "fixture",
        }
        timing = record(
            "timing_assertion",
            "time_00000000-0000-4000-8000-000000000001",
            subject_type="incident",
            subject_id=incident_id,
        )
        result = resolve_scenario(
            {"id": "XREF-TIME-INCIDENT", "records": [incident, timing]},
            schema_namespaces(Path("fatality-ledger/schemas")),
            schema_fixed_reference_fields(Path("fatality-ledger/schemas")),
        )
        self.assertEqual(result["state"], "PASS", result["findings"])
        self.assertEqual(result["references_checked"], 1)

    def test_timing_assertion_subject_reference_rejects_wrong_family_namespace(self):
        timing = record(
            "timing_assertion",
            "time_00000000-0000-4000-8000-000000000001",
            subject_type="incident",
            subject_id="src_00000000-0000-4000-8000-000000000001",
        )
        result = resolve_scenario(
            {"id": "XREF-TIME-WRONG-NAMESPACE", "records": [timing]},
            schema_namespaces(Path("fatality-ledger/schemas")),
            schema_fixed_reference_fields(Path("fatality-ledger/schemas")),
        )
        self.assertEqual(result["state"], "FAIL")
        self.assertEqual(result["findings"][0]["code"], "V2-REF-002")

    def test_incident_typed_reference_with_wrong_namespace_fails(self):
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={"record_type": "incident", "record_id": "LEGACY-001"},
        )
        result = resolve_scenario(
            {"id": "XREF-INCIDENT-002", "records": [claim]},
            schema_namespaces(Path("fatality-ledger/schemas")),
        )
        self.assertEqual(result["state"], "FAIL")
        self.assertEqual(result["findings"][0]["code"], "V2-REF-002")

    def test_dangling_incident_entity_reference_blocks(self):
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={
                "record_type": "incident",
                "record_id": "inc_00000000-0000-4000-8000-000000000099",
            },
        )
        result = resolve_scenario(
            {"id": "XREF-INCIDENT-003", "records": [claim]},
            schema_namespaces(Path("fatality-ledger/schemas")),
        )
        self.assertEqual(result["state"], "BLOCKED")
        self.assertEqual(result["findings"][0]["code"], "V2-REF-003")

    def test_fixed_target_fields_are_derived_from_schema_not_value_prefixes(self):
        fields = schema_fixed_reference_fields(Path("fatality-ledger/schemas"))
        self.assertEqual(fields.get(("source_version", "source_id")), "source")
        self.assertEqual(fields.get(("claim_source_link", "claim_id")), "claim")
        # A multi-family subject_ref must remain a typed object, not a scalar ref.
        self.assertNotIn(("claim", "subject_ref"), fields)

    def test_fixed_target_scalar_reference_resolves(self):
        source_id = "src_00000000-0000-4000-8000-000000000001"
        source = record("source", source_id)
        version = record(
            "source_version",
            "srcv_00000000-0000-4000-8000-000000000001",
            source_id=source_id,
        )
        fields = {("source_version", "source_id"): "source"}
        result = resolve_scenario(
            {"id": "XREF-FIXED-001", "records": [source, version]},
            {"source": "src_", "source_version": "srcv_"},
            fields,
        )
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["references_checked"], 1)

    def test_uuid_looking_free_text_is_not_inferred_as_reference(self):
        source_id = "src_00000000-0000-4000-8000-000000000099"
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            incident_id=source_id,
            explanatory_note=source_id,
        )
        result = resolve_scenario({"id": "XREF-NO-INFERENCE", "records": [claim]}, NS, {})
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["references_checked"], 0)

    def test_typed_reference_resolves_within_exact_fixture_dataset(self):
        source = record("source", "src_00000000-0000-4000-8000-000000000001")
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={
                "record_type": "source",
                "record_id": source["source_id"],
            },
        )
        result = resolve_scenario({"id": "XREF-001", "records": [source, claim]}, NS)
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["finding_count"], 0)
        self.assertEqual(result["references_checked"], 1)

    def test_dangling_target_blocks_instead_of_passing(self):
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={
                "record_type": "source",
                "record_id": "src_00000000-0000-4000-8000-000000000099",
            },
        )
        result = resolve_scenario({"id": "XREF-002", "records": [claim]}, NS)
        self.assertEqual(result["state"], "BLOCKED")
        self.assertEqual(result["findings"][0]["code"], "V2-REF-003")


    def test_expected_blocked_negative_fixture_is_matched_without_hiding_finding(self):
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={
                "record_type": "source",
                "record_id": "src_00000000-0000-4000-8000-000000000099",
            },
        )
        result = resolve_scenario({
            "id": "XREF-005",
            "expected_cross_record_state": "BLOCKED",
            "records": [claim],
        }, NS)
        self.assertEqual(result["state"], "BLOCKED")
        self.assertTrue(result["expected_outcome_matched"])
        self.assertEqual(result["finding_count"], 1)

    def test_unexpected_cross_record_state_is_not_matched(self):
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={
                "record_type": "source",
                "record_id": "src_00000000-0000-4000-8000-000000000099",
            },
        )
        result = resolve_scenario({
            "id": "XREF-006",
            "expected_cross_record_state": "PASS",
            "records": [claim],
        }, NS)
        self.assertEqual(result["state"], "BLOCKED")
        self.assertFalse(result["expected_outcome_matched"])

    def test_whole_dataset_graph_resolves_references_across_record_partitions(self):
        source = record("source", "src_00000000-0000-4000-8000-000000000001")
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={"record_type": "source", "record_id": source["source_id"]},
            partition_label="claims",
        )
        source["partition_label"] = "sources"
        result = resolve_dataset({
            "dataset_id": "PINNED-SYNTHETIC-DATASET",
            "dataset_pin": {
                "repository": "example/repo", "commit": "a" * 40,
                "path": "records.json", "blob_sha": "b" * 40,
                "byte_sha256": "c" * 64,
            },
            "records": [claim, source],
        }, {"source": "src_", "claim": "clm_"})
        self.assertEqual(result["state"], "PASS", result["findings"])
        self.assertEqual(result["record_count"], 2)
        self.assertEqual(result["references_checked"], 1)
        self.assertEqual(result["dataset_pin_verification"], "NOT_RUN")

    def test_whole_dataset_unlisted_missing_target_remains_blocked(self):
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={"record_type": "source", "record_id": "src_00000000-0000-4000-8000-000000000099"},
        )
        result = resolve_dataset({
            "dataset_id": "PINNED-SYNTHETIC-DATASET",
            "dataset_pin": {
                "repository": "example/repo", "commit": "a" * 40,
                "path": "records.json", "blob_sha": "b" * 40,
                "byte_sha256": "c" * 64,
            },
            "records": [claim],
        }, {"source": "src_", "claim": "clm_"})
        self.assertEqual(result["state"], "BLOCKED")
        self.assertEqual(result["findings"][0]["code"], "V2-REF-003")

    def test_external_incident_reference_is_explicitly_reported_as_ref005(self):
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={"record_type": "source", "record_id": "src_00000000-0000-4000-8000-000000000099"},
        )
        pin = {
            "pin_id": "legacy-source-pin",
            "repository": "example/repo", "commit": "d" * 40,
            "path": "legacy/incidents.json", "blob_sha": "e" * 40,
            "byte_sha256": "f" * 64,
        }
        result = resolve_dataset({
            "dataset_id": "PINNED-SYNTHETIC-DATASET",
            "dataset_pin": {
                "repository": "example/repo", "commit": "a" * 40,
                "path": "records.json", "blob_sha": "b" * 40,
                "byte_sha256": "c" * 64,
            },
            "records": [claim],
            "external_pins": [pin],
            "external_reference_manifest": [{
                "record_type": "source",
                "record_id": "src_00000000-0000-4000-8000-000000000099",
                "pin_id": "legacy-source-pin",
                "reason": "Legacy source identity is intentionally retained outside this v2 dataset.",
            }],
        }, {"source": "src_", "claim": "clm_"})
        self.assertEqual(result["state"], "BLOCKED")
        self.assertEqual(result["external_reference_blockers"], 1)
        self.assertEqual(result["findings"][0]["code"], "V2-REF-005")
        self.assertIn("External target content has not been loaded", result["findings"][0]["description"])

    def test_external_reference_without_a_declared_pin_is_rejected(self):
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={"record_type": "source", "record_id": "src_00000000-0000-4000-8000-000000000099"},
        )
        result = resolve_dataset({
            "dataset_id": "PINNED-SYNTHETIC-DATASET",
            "dataset_pin": {
                "repository": "example/repo", "commit": "a" * 40,
                "path": "records.json", "blob_sha": "b" * 40,
                "byte_sha256": "c" * 64,
            },
            "records": [claim],
            "external_reference_manifest": [{
                "record_type": "source",
                "record_id": "src_00000000-0000-4000-8000-000000000099",
                "pin_id": "missing-pin",
                "reason": "Claimed external target.",
            }],
        }, {"source": "src_", "claim": "clm_"})
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("declared external pin" in x for x in result["manifest_errors"]))

    def test_type_namespace_disagreement_is_error(self):
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            subject_ref={
                "record_type": "source",
                "record_id": "clm_00000000-0000-4000-8000-000000000099",
            },
        )
        result = resolve_scenario({"id": "XREF-003", "records": [claim]}, NS)
        self.assertEqual(result["state"], "FAIL")
        self.assertEqual(result["findings"][0]["code"], "V2-REF-002")

    def test_wrong_primary_id_namespace_is_not_reclassified_as_dangling_reference(self):
        malformed_source = record(
            "source",
            "srcv_00000000-0000-4000-8000-000000000002",
        )
        result = resolve_scenario({"id": "XREF-007", "records": [malformed_source]}, {
            "source": "src_",
            "source_version": "srcv_",
        })
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["finding_count"], 0)

    def test_bare_id_reference_arrays_are_resolved(self):
        unit_id = "funit_00000000-0000-4000-8000-000000000001"
        cohort_id = "coh_00000000-0000-4000-8000-000000000001"
        unit = {"record_type": "fatality_unit", "fatality_unit_id": unit_id}
        cohort = {"record_type": "count_cohort", "cohort_id": cohort_id}
        partition = {
            "record_type": "count_partition",
            "partition_id": "part_00000000-0000-4000-8000-000000000001",
            "fatality_unit_refs": [unit_id],
            "cohort_refs": [cohort_id],
        }
        result = resolve_scenario({"id": "XREF-008", "records": [unit, cohort, partition]}, {
            "fatality_unit": "funit_",
            "count_cohort": "coh_",
            "count_partition": "part_",
        })
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["references_checked"], 2)

    def test_dangling_bare_id_reference_array_blocks(self):
        partition = {
            "record_type": "count_partition",
            "partition_id": "part_00000000-0000-4000-8000-000000000001",
            "fatality_unit_refs": ["funit_00000000-0000-4000-8000-000000000099"],
            "cohort_refs": [],
        }
        result = resolve_scenario({"id": "XREF-009", "records": [partition]}, {
            "fatality_unit": "funit_",
            "count_cohort": "coh_",
            "count_partition": "part_",
        })
        self.assertEqual(result["state"], "BLOCKED")
        self.assertEqual(result["findings"][0]["code"], "V2-REF-003")

    def test_evidence_link_id_array_resolves(self):
        link_id = "csl_00000000-0000-4000-8000-000000000001"
        link = {"record_type": "claim_source_link", "claim_source_link_id": link_id}
        assessment = {
            "record_type": "claim_assessment",
            "claim_assessment_id": "cas_00000000-0000-4000-8000-000000000001",
            "evidence_link_ids": [link_id],
        }
        result = resolve_scenario({"id": "XREF-010", "records": [link, assessment]}, {
            "claim_source_link": "csl_",
            "claim_assessment": "cas_",
        })
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["references_checked"], 1)

    def test_allocation_component_reference_shape_resolves(self):
        cohort_id = "coh_00000000-0000-4000-8000-000000000001"
        cohort = {"record_type": "count_cohort", "cohort_id": cohort_id}
        allocation = {"component_type": "count_cohort", "component_id": cohort_id}
        decision = {"record_type": "scope_decision", "decision_id": "sdec_00000000-0000-4000-8000-000000000001", "component_refs": [allocation]}
        result = resolve_scenario({"id": "XREF-011", "records": [cohort, decision]}, {
            "count_cohort": "coh_",
            "scope_decision": "sdec_",
        })
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["references_checked"], 1)

    def test_duplicate_typed_reference_in_one_array_is_error(self):
        source_id = "src_00000000-0000-4000-8000-000000000001"
        source = record("source", source_id)
        ref = {"record_type": "source", "record_id": source_id}
        claim = record(
            "claim",
            "clm_00000000-0000-4000-8000-000000000001",
            evidence_refs=[ref, ref],
        )
        result = resolve_scenario({"id": "XREF-004", "records": [source, claim]}, NS)
        self.assertEqual(result["state"], "FAIL")
        self.assertIn("V2-REF-004", {item["code"] for item in result["findings"]})


if __name__ == "__main__":
    unittest.main()
