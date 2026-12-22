#!/usr/bin/env python3
"""Build and schema-validate P1 v2 candidate record sets without production writes."""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
SOURCE_PATH = "fatality-ledger/incidents.json"
SOURCE_BLOB = "d3d14459599ef778f5c869629a47695444918567"
INCIDENT_CAPTURE_FIELDS = (
    "/documented_deaths", "/evidence_classification", "/incident_date",
    "/incident_description", "/last_verified_date", "/location",
    "/location/country", "/location/district", "/location/region",
    "/location/settlement", "/scope_classification", "/sources",
)
SOURCE_CAPTURE_FIELDS = ("/published_at", "/supports")


class CandidateBuildError(ValueError):
    pass


def _load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _schema_wrapper(document: dict[str, Any], definition: str) -> dict[str, Any]:
    return {
        "$schema": document.get("$schema", "https://json-schema.org/draft/2020-12/schema"),
        "$defs": document.get("$defs", {}),
        "$ref": f"#/$defs/{definition}",
    }


def _validate(records: list[dict[str, Any]], schema: dict[str, Any], label: str) -> None:
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = []
    for index, record in enumerate(records):
        for error in validator.iter_errors(record):
            errors.append(f"{label}[{index}] {error.json_path}: {error.message}")
            if len(errors) >= 40:
                break
        if len(errors) >= 40:
            break
    if errors:
        raise CandidateBuildError("schema validation failed:\n" + "\n".join(errors))


def _capture_entry(field_path: str, capture: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(capture, dict) or capture.get("presence_state") not in ("present", "explicit_null", "absent"):
        raise CandidateBuildError(f"invalid presence-aware capture for {field_path}")
    return {"field_path": field_path, "capture": capture}


def build_candidate_sets(
    incidents: list[dict[str, Any]],
    incident_capture: dict[str, Any],
    revision_capture: dict[str, Any],
    incident_ids: dict[str, Any],
    source_ids: dict[str, Any],
    revision_ids: dict[str, Any],
    legacy_mapping_ids: dict[str, Any],
    mapping_plan: dict[str, Any],
    transformation_catalog: dict[str, Any],
    *,
    recorded_at: str,
    recorded_by: str,
) -> dict[str, list[dict[str, Any]]]:
    if incident_capture.get("status") != "PASS" or incident_capture.get("source_pin", {}).get("commit") != SOURCE_COMMIT:
        raise CandidateBuildError("incident/source raw-token capture must PASS on the exact pinned source")
    if revision_capture.get("status") != "PASS" or revision_capture.get("source_pin", {}).get("commit") != SOURCE_COMMIT:
        raise CandidateBuildError("revision raw-token capture must PASS on the exact pinned source")
    if len(incidents) != 291:
        raise CandidateBuildError("pinned source must contain 291 incidents")
    if incident_capture.get("incident_count") != 291 or incident_capture.get("source_object_count") != 866:
        raise CandidateBuildError("incident/source raw capture population mismatch")
    if revision_capture.get("revision_row_count") != 375:
        raise CandidateBuildError("revision raw capture must contain 375 rows")

    if any(m.get("status") != "ALLOCATED" for m in (incident_ids, source_ids, revision_ids, legacy_mapping_ids)):
        raise CandidateBuildError("all four committed identity manifests must be ALLOCATED")
    incident_map = {r["legacy_incident_id"]: r["target_incident_entity_id"] for r in incident_ids["rows"]}
    source_map = {r["legacy_source_id"]: r for r in source_ids["rows"]}
    revision_map = {(r["legacy_incident_id"], r["legacy_revision_id"]): r for r in revision_ids["rows"]}
    legacy_mapping_map = {
        (r["canonical_mapping_plan_id"], r["legacy_source_id"], r["source_field_path"]): r
        for r in legacy_mapping_ids["rows"]
    }
    if len(incident_map) != 291 or len(source_map) != 866 or len(revision_map) != 375 or len(legacy_mapping_map) != 1732:
        raise CandidateBuildError("one or more committed identity manifests have incomplete populations")
    incident_target_ids = set(incident_map.values())
    source_target_ids = {r["target_source_id"] for r in source_ids["rows"]}
    if any(r["target_incident_entity_id"] not in incident_target_ids or r["target_source_id"] not in source_target_ids
           for r in legacy_mapping_ids["rows"]):
        raise CandidateBuildError("legacy mapping identity manifest contains unresolved incident/source target IDs")

    raw_incidents = {r["legacy_incident_id"]: r for r in incident_capture["incident_rows"]}
    raw_sources = {r["legacy_source_id"]: r for r in incident_capture["source_rows"]}
    raw_revisions = {(r["incident_id"], r["legacy_revision_id"]): r for r in revision_capture["rows"]}
    if len(raw_incidents) != 291 or len(raw_sources) != 866 or len(raw_revisions) != 375:
        raise CandidateBuildError("raw capture reports have duplicate or missing identity keys")

    incident_records = []
    source_records = []
    revision_records = []
    legacy_mapping_records = []

    for incident in incidents:
        legacy_id = incident["incident_id"]
        incident_id = incident_map.get(legacy_id)
        raw_row = raw_incidents.get(legacy_id)
        if not incident_id or raw_row is None:
            raise CandidateBuildError(f"incident identity/capture join failed for {legacy_id}")
        captures = raw_row["raw_captures"]
        identity_capture = captures["/incident_id"]
        incident_records.append({
            "schema_version": "2.0",
            "record_type": "incident",
            "incident_entity_id": incident_id,
            "legacy_identity": {
                "legacy_incident_id": legacy_id,
                "source_commit": SOURCE_COMMIT,
                "source_file_path": SOURCE_PATH,
                "source_record_id": legacy_id,
                "source_field_path": "/incident_id",
                "raw_token_sha256": identity_capture.get("raw_token_sha256"),
            },
            "legacy_field_captures": [
                _capture_entry(field, captures[field]) for field in INCIDENT_CAPTURE_FIELDS
            ],
            "recorded_at": recorded_at,
            "recorded_by": recorded_by,
        })

    for incident_index, incident in enumerate(incidents):
        legacy_incident_id = incident["incident_id"]
        for source_index, source in enumerate(incident.get("sources") or []):
            legacy_source_id = source["source_id"]
            source_identity = source_map.get(legacy_source_id)
            raw_row = raw_sources.get(legacy_source_id)
            if source_identity is None or raw_row is None:
                raise CandidateBuildError(f"source identity/capture join failed for {legacy_source_id}")
            raw_captures = raw_row["raw_captures"]
            source_records.append({
                "schema_version": "2.0",
                "record_type": "source",
                "source_id": source_identity["target_source_id"],
                "original_url": source.get("url"),
                "publisher": source.get("publisher"),
                "title": None,
                "source_type": source.get("source_type"),
                "language": None,
                "current_version_id": None,
                "created_at": recorded_at,
                "created_by": recorded_by,
                "legacy_field_captures": [
                    _capture_entry("/published_at", raw_captures["/published_at"]),
                    _capture_entry("/supports", raw_captures["/supports"]),
                    *[_capture_entry("/supports/*", item) for item in raw_captures["/supports/*"]],
                ],
            })

    for row in revision_capture["rows"]:
        key = (row["incident_id"], row["legacy_revision_id"])
        identity = revision_map.get(key)
        if identity is None:
            raise CandidateBuildError(f"revision identity join failed for {key!r}")
        raw = row["raw_captures"]
        revision_records.append({
            "schema_version": "2.0",
            "record_type": "revision_annotation",
            "revision_annotation_id": identity["target_revision_annotation_id"],
            "legacy_source_pin": SOURCE_COMMIT,
            "legacy_file_path": SOURCE_PATH,
            "incident_id": identity["target_incident_entity_id"],
            "legacy_revision_id": row["legacy_revision_id"],
            "legacy_revision_index": row["revision_index"],
            "legacy_old_value_raw": raw["old_value"],
            "legacy_new_value_raw": raw["new_value"],
            "legacy_effective_at_raw": raw["ledger_effective_at"],
            "legacy_source_ids_raw": raw["source_ids"],
            "legacy_revision_type_raw": raw["revision_type"],
            "legacy_reason_raw": raw["reason"],
            "legacy_recorded_at_raw": raw["recorded_at"],
            "proposed_revision_kind": None,
            "mapping_status": "confirmed",
            "evidence_refs": [],
            "rationale": "Preserve the exact legacy revision values and original array index. No semantic revision-kind inference or source-version evidence link is created.",
            "supersedes_annotation_id": None,
            "recorded_at": recorded_at,
            "recorded_by": recorded_by,
        })

    plan_rows = {r["mapping_id"]: r for r in mapping_plan["mappings"]}
    catalog_rows = {r["mapping_id"]: r for r in transformation_catalog["mappings"]}
    mapping_ids = legacy_mapping_ids["rows"]
    for allocated in mapping_ids:
        mapping_id = allocated["canonical_mapping_plan_id"]
        plan_row = plan_rows[mapping_id]
        catalog_row = catalog_rows[mapping_id]
        source_row = raw_sources.get(allocated["legacy_source_id"])
        if source_row is None:
            raise CandidateBuildError(f"legacy_mapping raw source capture missing for {allocated['legacy_source_id']}")
        raw_value = source_row["raw_captures"][allocated["source_field_path"]]
        if raw_value.get("source_record_id") != allocated["legacy_source_id"]:
            raise CandidateBuildError("legacy_mapping raw value source identity mismatch")
        transformation = {
            "transformation_id": mapping_id,
            "version": catalog_row["version"],
            "operation": catalog_row["operation"],
            "specification": catalog_row["specification"],
            "deterministic": True,
            "pure": True,
            "test_refs": catalog_row["test_refs"],
        }
        legacy_mapping_records.append({
            "schema_version": "2.0",
            "record_type": "legacy_mapping",
            "legacy_mapping_id": allocated["target_legacy_mapping_id"],
            "source_pin": f"{SOURCE_COMMIT}:{SOURCE_PATH}#blob={SOURCE_BLOB}",
            "source_file_path": SOURCE_PATH,
            "source_record_type": "source",
            "source_record_id": allocated["legacy_source_id"],
            "source_field_path": allocated["source_field_path"],
            "legacy_value_raw": raw_value,
            "mapping_status": "confirmed",
            "evidence_refs": catalog_row["evidence_refs"],
            "rationale": plan_row["justification"],
            "exception_issue_id": None,
            "supersedes_mapping_id": None,
            "recorded_at": recorded_at,
            "recorded_by": recorded_by,
            "source_schema_ref": "fatality-ledger/incident.schema.json#/properties/sources/items",
            "target_schema_ref": "fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json#/$defs/legacy_mapping",
            "mapping_cardinality": plan_row["cardinality"],
            "mapping_group_id": None,
            "proposed_targets": [{
                "target_record_type": "legacy_mapping",
                "target_field_path": "/legacy_value_raw",
                "justification": plan_row["justification"],
                "transformation": transformation,
                "evidence_refs": catalog_row["evidence_refs"],
                "approval_ref": catalog_row["approval_ref"],
            }],
            "many_to_one_reconciliation_ref": None,
            "cardinality_rule": None,
            "mapping_role": plan_row["mapping_role"],
            "candidate_target_record_family": plan_row["candidate_target_record_family"],
            "projection_group_id": plan_row["projection_group_id"],
            "projection_write_policy": plan_row["projection_write_policy"],
            "canonical_mapping_plan_id": mapping_id,
            "asserts_parent_mapping_plan_id": None,
        })

    if len(incident_records) != 291 or len(source_records) != 866 or len(revision_records) != 375 or len(legacy_mapping_records) != 1732:
        raise CandidateBuildError("candidate record family counts do not match allocated identity manifests")
    return {
        "incidents": incident_records,
        "sources": source_records,
        "revision_annotations": revision_records,
        "legacy_mappings": legacy_mapping_records,
    }


def validate_and_write(
    sets: dict[str, list[dict[str, Any]]],
    schemas_dir: Path,
    output_dir: Path,
    *,
    recorded_at: str,
    recorded_by: str,
) -> dict[str, Any]:
    incident_schema = _load(schemas_dir / "p1-v2-incident-identity-entity-1.0-proposed.schema.json")
    core_schema = _load(schemas_dir / "p1-v2-core-evidence-records-1.0-proposed.schema.json")
    governance_schema = _load(schemas_dir / "p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json")
    _validate(sets["incidents"], incident_schema, "incidents")
    _validate(sets["sources"], _schema_wrapper(core_schema, "source"), "sources")
    _validate(sets["revision_annotations"], _schema_wrapper(governance_schema, "revision_annotation"), "revision_annotations")
    _validate(sets["legacy_mappings"], _schema_wrapper(governance_schema, "legacy_mapping"), "legacy_mappings")

    incident_ids = {r["incident_entity_id"] for r in sets["incidents"]}
    source_ids = {r["source_id"] for r in sets["sources"]}
    revision_ids = {r["revision_annotation_id"] for r in sets["revision_annotations"]}
    mapping_ids = {r["legacy_mapping_id"] for r in sets["legacy_mappings"]}
    if (len(incident_ids), len(source_ids), len(revision_ids), len(mapping_ids)) != (291, 866, 375, 1732):
        raise CandidateBuildError("candidate target IDs are missing or duplicated")
    if any(r["incident_id"] not in incident_ids for r in sets["revision_annotations"]):
        raise CandidateBuildError("revision annotation references an unknown incident")
    if any(r["current_version_id"] is not None for r in sets["sources"]):
        raise CandidateBuildError("source current_version_id must remain null without a preserved source version")
    if any(r["record_type"] == "timing_assertion" for family in sets.values() for r in family):
        raise CandidateBuildError("LMAP-003 must not create a timing_assertion")
    if any("D" in r or "A" in r or "P" in r for family in sets.values() for r in family):
        raise CandidateBuildError("candidate records must not carry or mutate D/A/P measures")

    output_dir.mkdir(parents=True, exist_ok=True)
    for family, records in sets.items():
        (output_dir / f"{family}.json").write_text(
            json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    summary = {
        "status": "PASS",
        "generation_state": "CANDIDATE_ONLY_NOT_PRODUCTION",
        "record_counts": {family: len(records) for family, records in sets.items()},
        "total_candidate_records": sum(len(records) for records in sets.values()),
        "source_version_records": 0,
        "claim_source_links": 0,
        "timing_assertions": 0,
        "source_current_version_id_null_count": len(sets["sources"]),
        "schema_validation": "PASS",
        "cross_record_identity_validation": "PASS",
        "production_data_mutated": False,
        "canonical_ledger_mutated": False,
        "public_export_changed": False,
        "D": 666,
        "P": 616,
        "P_history": "PARTIAL",
        "A": "NOT_COMPUTED",
        "recorded_at": recorded_at,
        "recorded_by": recorded_by,
    }
    (output_dir / "candidate-generation-manifest.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--incident-source-capture", type=Path, required=True)
    parser.add_argument("--revision-capture", type=Path, required=True)
    parser.add_argument("--incident-ids", type=Path, default=Path(
        "fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json"))
    parser.add_argument("--source-ids", type=Path, default=Path(
        "fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json"))
    parser.add_argument("--revision-ids", type=Path, default=Path(
        "fatality-ledger/p1-audit/REVISION-ANNOTATION-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json"))
    parser.add_argument("--legacy-mapping-ids", type=Path, default=Path(
        "fatality-ledger/p1-audit/LEGACY-MAPPING-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json"))
    parser.add_argument("--plan", type=Path, default=Path(
        "fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json"))
    parser.add_argument("--catalog", type=Path, default=Path(
        "fatality-ledger/config/p1-v2-target-transformation-specification-catalog-0.1.0-proposed.json"))
    parser.add_argument("--schemas-dir", type=Path, default=Path("fatality-ledger/schemas"))
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--recorded-by", required=True)
    parser.add_argument("--recorded-at", default=None)
    args = parser.parse_args()

    recorded_at = args.recorded_at or datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    source = _load(args.source)
    raw_incident = _load(args.incident_source_capture)
    raw_revision = _load(args.revision_capture)
    incidents = source
    sets = build_candidate_sets(
        incidents, raw_incident, raw_revision,
        _load(args.incident_ids), _load(args.source_ids),
        _load(args.revision_ids), _load(args.legacy_mapping_ids),
        _load(args.plan), _load(args.catalog),
        recorded_at=recorded_at, recorded_by=args.recorded_by,
    )
    summary = validate_and_write(sets, args.schemas_dir, args.output_dir,
                                 recorded_at=recorded_at, recorded_by=args.recorded_by)
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except CandidateBuildError as exc:
        raise SystemExit(json.dumps({"status": "FAIL_CLOSED", "error": str(exc)}))
