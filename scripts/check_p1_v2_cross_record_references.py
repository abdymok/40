#!/usr/bin/env python3
"""Resolve schema-identified references among records in each embedded fixture.

This is a bounded cross-record pass over record-bearing fixture scenarios. It
never consults live production data, repairs inputs, or promotes a fixture pack
from NOT_RUN. References whose target is outside the scenario dataset are
reported as blockers rather than silently treated as present.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

UUID_ID = re.compile(r"^[a-z][a-z0-9]*_[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$")
SEVERITY = {
    "V2-REF-002": "error",
    "V2-REF-003": "blocker",
    "V2-REF-004": "error",
    "V2-REF-005": "blocker",
}


def schema_fixed_reference_fields(schema_dir: Path) -> dict[tuple[str, str], str]:
    """Derive fixed-target scalar/array references from explicit schema ID patterns.

    A UUID-looking value is not a reference merely because its prefix resembles
    another record family. Only schema properties whose own pattern (or array
    item pattern) names exactly one target namespace are treated as references.
    Multi-target object references remain handled by the typed-reference path.
    """
    result: dict[tuple[str, str], str] = {}
    namespaces_by_prefix = {prefix: family for family, prefix in schema_namespaces(schema_dir).items()}
    for path in sorted(schema_dir.glob("*.schema.json")):
        schema = json.loads(path.read_text(encoding="utf-8"))
        for definition in schema.get("$defs", {}).values():
            if not isinstance(definition, dict):
                continue
            props = definition.get("properties", {})
            family = props.get("record_type", {}).get("const") if isinstance(props.get("record_type"), dict) else None
            if not isinstance(family, str):
                continue
            primary_key = PRIMARY_ID_FIELDS.get(family, f"{family}_id")
            for field, spec in props.items():
                if field in {primary_key, "record_type"} or not isinstance(spec, dict):
                    continue
                # timing_assertion.subject_id is a conditional typed reference:
                # its target family is selected by subject_type, not by one fixed namespace.
                if family == "timing_assertion" and field == "subject_id":
                    continue
                patterns: set[str] = set()
                def collect(node: Any) -> None:
                    if isinstance(node, dict):
                        pattern = node.get("pattern")
                        if isinstance(pattern, str):
                            match = re.match(r"^\^([A-Za-z][A-Za-z0-9]*)_", pattern)
                            if match:
                                patterns.add(match.group(1) + "_")
                        for child in node.values():
                            collect(child)
                    elif isinstance(node, list):
                        for child in node:
                            collect(child)
                # Typed object alternatives can contain several namespaces;
                # those are intentionally excluded from fixed-target handling.
                collect(spec)
                if len(patterns) == 1:
                    prefix = next(iter(patterns))
                    target = namespaces_by_prefix.get(prefix)
                    if target:
                        result[(family, field)] = target
    return result


def schema_namespaces(schema_dir: Path) -> dict[str, str]:
    """Read each record family's primary-ID namespace from its schema definition."""
    aliases = {
        "incident": "incident_entity_id",
        "count_cohort": "cohort_id",
        "scope_decision": "decision_id",
        "p_checkpoint": "checkpoint_id",
        "p_contribution": "contribution_id",
        "p_transition": "transition_id",
        "count_partition": "partition_id",
        "p_public_correction": "public_correction_id",
        "a_certification": "certification_id",
        "migration_reconciliation": "reconciliation_id",
        "review_signoff": "review_id",
        "dry_run_manifest": "dry_run_id",
    }
    result: dict[str, str] = {}
    for path in sorted(schema_dir.glob("*.schema.json")):
        schema = json.loads(path.read_text(encoding="utf-8"))
        for definition_name, definition in schema.get("$defs", {}).items():
            if not isinstance(definition, dict):
                continue
            props = definition.get("properties", {})
            family = props.get("record_type", {}).get("const") if isinstance(props.get("record_type"), dict) else None
            if not isinstance(family, str):
                continue
            primary_key = aliases.get(family, f"{family}_id")
            spec = props.get(primary_key)
            pattern = spec.get("pattern") if isinstance(spec, dict) else None
            if not isinstance(pattern, str):
                continue
            match = re.match(r"^\^([A-Za-z][A-Za-z0-9]*)_", pattern)
            if match:
                result[family] = match.group(1) + "_"
    return result

SCALAR_ID_ARRAY_REFERENCE_FIELDS = {
    "fatality_unit_refs": "fatality_unit",
    "cohort_refs": "count_cohort",
    "evidence_link_ids": "claim_source_link",
}

PRIMARY_ID_FIELDS = {
    "incident": "incident_entity_id",
    "count_cohort": "cohort_id",
    "scope_decision": "decision_id",
    "p_checkpoint": "checkpoint_id",
    "p_contribution": "contribution_id",
    "p_transition": "transition_id",
    "count_partition": "partition_id",
    "p_public_correction": "public_correction_id",
    "a_certification": "certification_id",
    "migration_reconciliation": "reconciliation_id",
    "review_signoff": "review_id",
    "dry_run_manifest": "dry_run_id",
}


def id_field_for(record: dict[str, Any], namespaces: dict[str, str]) -> tuple[str, str] | None:
    family = record.get("record_type")
    if not isinstance(family, str) or family not in namespaces:
        return None
    key = PRIMARY_ID_FIELDS.get(family, f"{family}_id")
    value = record.get(key)
    if isinstance(value, str) and value.startswith(namespaces[family]) and UUID_ID.fullmatch(value):
        return key, value
    return None

def walk_values(value: Any, path: str = ""):
    if isinstance(value, dict):
        yield path, value
        for key, child in value.items():
            yield from walk_values(child, f"{path}/{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk_values(child, f"{path}/{index}")


def resolve_scenario(
    fixture: dict[str, Any],
    namespaces: dict[str, str],
    fixed_reference_fields: dict[tuple[str, str], str] | None = None,
) -> dict[str, Any]:
    fixture_id = str(fixture.get("fixture_id") or fixture.get("id") or "UNIDENTIFIED")
    fixed_reference_fields = fixed_reference_fields or {}
    records = fixture.get("records")
    if not isinstance(records, list):
        return {"fixture_id": fixture_id, "records": 0, "references_checked": 0, "findings": [], "state": "NOT_APPLICABLE"}
    index: dict[tuple[str, str], int] = Counter()
    own_ids: set[tuple[str, str]] = set()
    for record in records:
        if not isinstance(record, dict):
            continue
        family = record.get("record_type")
        own = id_field_for(record, namespaces)
        if isinstance(family, str) and own:
            key = (family, own[1])
            index[key] += 1
            own_ids.add(key)

    findings: list[dict[str, str]] = []
    checked = 0
    for record_index, record in enumerate(records):
        if not isinstance(record, dict):
            continue
        source_family = str(record.get("record_type", "unknown"))
        own = id_field_for(record, namespaces)
        own_id = own[1] if own else None
        seen_by_array: dict[str, set[tuple[str, str]]] = {}
        for path, node in walk_values(record):
            # Known schema fields that carry arrays of bare, namespaced IDs.
            # These are references even though they are not typed-reference objects.
            for key, value in node.items():
                target_type = SCALAR_ID_ARRAY_REFERENCE_FIELDS.get(key)
                if not target_type or not isinstance(value, list):
                    continue
                expected_prefix = namespaces.get(target_type)
                for item_index, target_id in enumerate(value):
                    if not isinstance(target_id, str) or not target_id:
                        continue
                    checked += 1
                    if expected_prefix and not target_id.startswith(expected_prefix):
                        findings.append({
                            "code": "V2-REF-002", "severity": SEVERITY["V2-REF-002"],
                            "fixture_id": fixture_id, "source_record_type": source_family,
                            "source_record_id": own_id or "", "json_path": f"{path}/{key}/{item_index}",
                            "description": f"Reference field {key} must target {target_type} IDs with prefix {expected_prefix}.",
                        })
                    elif (target_type, target_id) not in index:
                        findings.append({
                            "code": "V2-REF-003", "severity": SEVERITY["V2-REF-003"],
                            "fixture_id": fixture_id, "source_record_type": source_family,
                            "source_record_id": own_id or "", "json_path": f"{path}/{key}/{item_index}",
                            "description": f"Schema-namespaced reference target {target_type}:{target_id} is absent from this fixture's pinned record set.",
                        })
            # Explicit typed references: exact two-key object only.
            if set(node.keys()) == {"record_type", "record_id"}:
                target_type, target_id = node.get("record_type"), node.get("record_id")
                if isinstance(target_type, str) and isinstance(target_id, str) and target_id:
                    checked += 1
                    expected_prefix = namespaces.get(target_type)
                    if expected_prefix and not target_id.startswith(expected_prefix):
                        findings.append({
                            "code": "V2-REF-002", "severity": SEVERITY["V2-REF-002"],
                            "fixture_id": fixture_id, "source_record_type": source_family,
                            "source_record_id": own_id or "", "json_path": path,
                            "description": f"Typed reference declares {target_type!r} but ID {target_id!r} has a different namespace.",
                        })
                        continue
                    key = (target_type, target_id)
                    if key not in index:
                        findings.append({
                            "code": "V2-REF-003", "severity": SEVERITY["V2-REF-003"],
                            "fixture_id": fixture_id, "source_record_type": source_family,
                            "source_record_id": own_id or "", "json_path": path,
                            "description": f"Typed reference target {target_type}:{target_id} is absent from this fixture's pinned record set.",
                        })
                    continue

            # Tranche-two allocation component references use their own
            # schema-defined component_type/component_id object shape.
            if set(node.keys()) == {"component_type", "component_id"}:
                target_type, target_id = node.get("component_type"), node.get("component_id")
                if isinstance(target_type, str) and isinstance(target_id, str) and target_id:
                    checked += 1
                    if target_type not in {"fatality_unit", "count_cohort"}:
                        findings.append({
                            "code": "V2-REF-002", "severity": SEVERITY["V2-REF-002"],
                            "fixture_id": fixture_id, "source_record_type": source_family,
                            "source_record_id": own_id or "", "json_path": path,
                            "description": f"Allocation component type {target_type!r} is not permitted.",
                        })
                    else:
                        expected_prefix = namespaces.get(target_type)
                        if expected_prefix and not target_id.startswith(expected_prefix):
                            findings.append({
                                "code": "V2-REF-002", "severity": SEVERITY["V2-REF-002"],
                                "fixture_id": fixture_id, "source_record_type": source_family,
                                "source_record_id": own_id or "", "json_path": path,
                                "description": f"Allocation component {target_type!r} has an invalid ID namespace.",
                            })
                        elif (target_type, target_id) not in index:
                            findings.append({
                                "code": "V2-REF-003", "severity": SEVERITY["V2-REF-003"],
                                "fixture_id": fixture_id, "source_record_type": source_family,
                                "source_record_id": own_id or "", "json_path": path,
                                "description": f"Allocation component target {target_type}:{target_id} is absent from this fixture's pinned record set.",
                            })
                    continue

            # Fixed-target scalar references are recognized only when the
            # schema explicitly assigns this exact property to one target family.
            # Never infer reference meaning from a UUID-like value or prefix alone.
            for key, value in node.items():
                target_type = fixed_reference_fields.get((source_family, key))
                if source_family == "timing_assertion" and key == "subject_id":
                    target_type = node.get("subject_type")
                if target_type is None or not isinstance(value, str) or not value:
                    continue
                checked += 1
                expected_prefix = namespaces.get(target_type)
                if expected_prefix and not value.startswith(expected_prefix):
                    findings.append({
                        "code": "V2-REF-002", "severity": SEVERITY["V2-REF-002"],
                        "fixture_id": fixture_id, "source_record_type": source_family,
                        "source_record_id": own_id or "", "json_path": f"{path}/{key}",
                        "description": f"Fixed-target reference field {key} must target {target_type} IDs with prefix {expected_prefix}.",
                    })
                elif (target_type, value) not in index:
                    findings.append({
                        "code": "V2-REF-003", "severity": SEVERITY["V2-REF-003"],
                        "fixture_id": fixture_id, "source_record_type": source_family,
                        "source_record_id": own_id or "", "json_path": f"{path}/{key}",
                        "description": f"Fixed-target reference {target_type}:{value} is absent from this fixture's pinned record set.",
                    })

        # Detect repeated explicit typed references in the same array.
        def duplicate_scan(value: Any, path: str = "") -> None:
            if isinstance(value, dict):
                for key, child in value.items():
                    if isinstance(child, list):
                        refs = [
                            (item.get("record_type"), item.get("record_id"))
                            for item in child if isinstance(item, dict)
                            and set(item) == {"record_type", "record_id"}
                        ]
                        counts = Counter(refs)
                        for target, count in counts.items():
                            if count > 1:
                                findings.append({
                                    "code": "V2-REF-004", "severity": SEVERITY["V2-REF-004"],
                                    "fixture_id": fixture_id, "source_record_type": source_family,
                                    "source_record_id": own_id or "", "json_path": f"{path}/{key}",
                                    "description": f"Duplicate logical reference {target[0]}:{target[1]} appears {count} times in one collection.",
                                })
                    duplicate_scan(child, f"{path}/{key}")
            elif isinstance(value, list):
                for i, child in enumerate(value):
                    duplicate_scan(child, f"{path}/{i}")
        duplicate_scan(record, f"/records/{record_index}")

    unique = {(x["code"], x["json_path"], x["description"]): x for x in findings}
    findings = sorted(unique.values(), key=lambda x: (x["code"], x["source_record_type"], x["source_record_id"], x["json_path"], x["description"]))
    if any(x["severity"] == "error" for x in findings):
        state = "FAIL"
    elif findings:
        state = "BLOCKED"
    else:
        state = "PASS"
    expected_state = fixture.get("expected_cross_record_state", "PASS")
    return {
        "fixture_id": fixture_id, "records": len(records),
        "references_checked": checked, "finding_count": len(findings),
        "state": state, "expected_state": expected_state,
        "expected_outcome_matched": state == expected_state,
        "findings": findings,
    }



def resolve_dataset(
    dataset: dict[str, Any],
    namespaces: dict[str, str],
    fixed_reference_fields: dict[tuple[str, str], str] | None = None,
) -> dict[str, Any]:
    """Resolve one pinned dataset as a single graph, across all record partitions.

    External references are never silently accepted: a separately pinned external
    target declaration converts an otherwise dangling reference to V2-REF-005
    (BLOCKED), until that target dataset is included in the resolved graph.
    """
    if not isinstance(dataset, dict):
        return {
            "dataset_id": "UNIDENTIFIED", "state": "FAIL",
            "records": 0, "references_checked": 0, "findings": [],
            "manifest_errors": ["dataset must be an object"],
            "dataset_pin_syntax": "FAIL", "dataset_pin_verification": "NOT_RUN",
            "production_data_mutated": False, "read_only": True,
        }

    dataset_id = dataset.get("dataset_id")
    records = dataset.get("records")
    pin = dataset.get("dataset_pin")
    manifest_errors: list[str] = []
    if not isinstance(dataset_id, str) or not dataset_id.strip():
        manifest_errors.append("dataset_id must be a non-empty string")
    if not isinstance(records, list):
        manifest_errors.append("records must be an array")
        records = []
    required_pin = ("repository", "commit", "path", "blob_sha", "byte_sha256")
    if not isinstance(pin, dict) or any(not isinstance(pin.get(k), str) or not pin[k].strip() for k in required_pin):
        manifest_errors.append("dataset_pin must contain repository, commit, path, blob_sha and byte_sha256")
    else:
        if not re.fullmatch(r"[0-9a-f]{40}", pin["commit"]):
            manifest_errors.append("dataset_pin.commit must be a full lowercase 40-character SHA")
        if not re.fullmatch(r"[0-9a-f]{40}", pin["blob_sha"]):
            manifest_errors.append("dataset_pin.blob_sha must be a full lowercase 40-character Git blob SHA")
        if not re.fullmatch(r"[0-9a-f]{64}", pin["byte_sha256"]):
            manifest_errors.append("dataset_pin.byte_sha256 must be a full lowercase 64-character SHA-256")

    external_pins = dataset.get("external_pins", [])
    external_refs = dataset.get("external_reference_manifest", [])
    if not isinstance(external_pins, list):
        manifest_errors.append("external_pins must be an array")
        external_pins = []
    if not isinstance(external_refs, list):
        manifest_errors.append("external_reference_manifest must be an array")
        external_refs = []

    pin_ids: set[str] = set()
    for i, external_pin in enumerate(external_pins):
        if not isinstance(external_pin, dict):
            manifest_errors.append(f"external_pins[{i}] must be an object")
            continue
        pin_id = external_pin.get("pin_id")
        if not isinstance(pin_id, str) or not pin_id.strip() or pin_id in pin_ids:
            manifest_errors.append(f"external_pins[{i}].pin_id must be non-empty and unique")
            continue
        pin_ids.add(pin_id)
        for key in required_pin:
            if not isinstance(external_pin.get(key), str) or not external_pin[key].strip():
                manifest_errors.append(f"external_pins[{i}].{key} is required")
        if isinstance(external_pin.get("commit"), str) and not re.fullmatch(r"[0-9a-f]{40}", external_pin["commit"]):
            manifest_errors.append(f"external_pins[{i}].commit must be a full lowercase 40-character SHA")
        if isinstance(external_pin.get("blob_sha"), str) and not re.fullmatch(r"[0-9a-f]{40}", external_pin["blob_sha"]):
            manifest_errors.append(f"external_pins[{i}].blob_sha must be a full lowercase 40-character Git blob SHA")
        if isinstance(external_pin.get("byte_sha256"), str) and not re.fullmatch(r"[0-9a-f]{64}", external_pin["byte_sha256"]):
            manifest_errors.append(f"external_pins[{i}].byte_sha256 must be a full lowercase 64-character SHA-256")

    external_targets: dict[tuple[str, str], dict[str, str]] = {}
    for i, item in enumerate(external_refs):
        if not isinstance(item, dict):
            manifest_errors.append(f"external_reference_manifest[{i}] must be an object")
            continue
        target_type, target_id = item.get("record_type"), item.get("record_id")
        pin_id, reason = item.get("pin_id"), item.get("reason")
        if not isinstance(target_type, str) or not target_type.strip() or not isinstance(target_id, str) or not target_id.strip():
            manifest_errors.append(f"external_reference_manifest[{i}] requires record_type and record_id")
            continue
        if not isinstance(pin_id, str) or pin_id not in pin_ids:
            manifest_errors.append(f"external_reference_manifest[{i}] must reference a declared external pin")
            continue
        if not isinstance(reason, str) or not reason.strip():
            manifest_errors.append(f"external_reference_manifest[{i}] requires a non-empty reason")
            continue
        key = (target_type, target_id)
        if key in external_targets:
            manifest_errors.append(f"external reference {target_type}:{target_id} is declared more than once")
            continue
        external_targets[key] = {"pin_id": pin_id, "reason": reason}

    if manifest_errors:
        return {
            "dataset_id": dataset_id if isinstance(dataset_id, str) else "UNIDENTIFIED",
            "state": "FAIL" if records else "BLOCKED",
            "records": len(records), "references_checked": 0, "findings": [],
            "manifest_errors": manifest_errors,
            "dataset_pin_syntax": "FAIL", "dataset_pin_verification": "NOT_RUN",
            "production_dataset_pin_verification": "NOT_RUN",
            "full_history_domain_release_and_migration_validation": "NOT_RUN",
            "production_data_mutated": False, "read_only": True,
        }

    result = resolve_scenario(
        {"fixture_id": dataset_id, "records": records},
        namespaces,
        fixed_reference_fields,
    )
    findings = result["findings"]
    for finding in findings:
        if finding["code"] != "V2-REF-003":
            continue
        for (target_type, target_id), declaration in external_targets.items():
            if f"{target_type}:{target_id}" in finding["description"]:
                finding["code"] = "V2-REF-005"
                finding["severity"] = SEVERITY["V2-REF-005"]
                finding["description"] += (
                    f" Target is explicitly declared outside this dataset under pin "
                    f"{declaration['pin_id']}; {declaration['reason']} External target "
                    "content has not been loaded into this graph."
                )
                break

    findings = sorted(findings, key=lambda x: (
        x["code"], x.get("source_record_type", ""), x.get("source_record_id", ""),
        x.get("json_path", ""), x.get("description", ""),
    ))
    if any(x["severity"] == "error" for x in findings):
        state = "FAIL"
    elif findings:
        state = "BLOCKED"
    else:
        state = "PASS"
    return {
        "runner": "p1-v2-whole-dataset-cross-record-reference-resolver",
        "runner_version": "0.1.0-proposed",
        "dataset_id": dataset_id,
        "state": state,
        "record_count": len(records),
        "references_checked": result["references_checked"],
        "finding_count": len(findings),
        "findings": findings,
        "external_reference_declarations": len(external_targets),
        "external_reference_blockers": sum(1 for x in findings if x["code"] == "V2-REF-005"),
        "dataset_pin_syntax": "PASS",
        "dataset_pin_verification": "NOT_RUN",
        "production_dataset_pin_verification": "NOT_RUN",
        "full_history_domain_release_and_migration_validation": "NOT_RUN",
        "production_data_mutated": False,
        "read_only": True,
    }

def run(fixtures_dir: Path, schemas_dir: Path) -> tuple[dict[str, Any], int]:
    namespaces = schema_namespaces(schemas_dir)
    fixed_reference_fields = schema_fixed_reference_fields(schemas_dir)
    results = []
    for path in sorted(fixtures_dir.glob("*.json")):
        pack = json.loads(path.read_text(encoding="utf-8"))
        if pack.get("structural_validation_eligibility", "IN_SCOPE") != "IN_SCOPE":
            continue
        for fixture in pack.get("fixtures", []):
            if isinstance(fixture, dict) and isinstance(fixture.get("records"), list) and fixture["records"]:
                result = resolve_scenario(fixture, namespaces, fixed_reference_fields)
                result["fixture_pack"] = path.name
                results.append(result)
    counts = Counter(x["state"] for x in results)
    findings = [
        {**finding, "fixture_pack": result["fixture_pack"]}
        for result in results for finding in result["findings"]
    ]
    summary = {
        "runner": "p1-v2-bounded-cross-record-reference-resolver",
        "runner_version": "0.1.0-proposed",
        "scope": "schema-namespaced scalar IDs and explicit typed references within each embedded fixture record set",
        "fixture_scenarios_evaluated": len(results),
        "record_instances_indexed": sum(x["records"] for x in results),
        "references_checked": sum(x["references_checked"] for x in results),
        "scenario_states": dict(sorted(counts.items())),
        "expected_outcomes_matched": sum(1 for item in results if item["expected_outcome_matched"]),
        "expected_outcome_count": len(results),
        "fixtures_evaluated": len(results),
        "outcome_counts": dict(sorted(Counter(item["state"] for item in results).items())),
        "unexpected_outcomes": [
            {"fixture_pack": item["fixture_pack"], "fixture_id": item["fixture_id"],
             "expected": item["expected_state"], "actual": item["state"]}
            for item in results if not item["expected_outcome_matched"]
        ],
        "finding_counts": dict(sorted(Counter(x["code"] for x in findings).items())),
        "findings": findings,
        "schema_id_namespaces": namespaces,
        "production_dataset_pin_verification": "NOT_RUN",
        "full_history_domain_release_and_migration_validation": "NOT_RUN",
        "fixture_pack_execution_status_mutated": False,
        "production_data_mutated": False,
        "read_only": True,
    }
    # Findings are reported as FAIL/BLOCKED. The bounded resolver exits non-zero
    # only for execution/schema errors, not for legitimate unresolved targets.
    return summary, 0 if not summary["unexpected_outcomes"] else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixtures-dir", type=Path, default=Path("fatality-ledger/fixtures/v2-evidence-model"))
    parser.add_argument("--schemas-dir", type=Path, default=Path("fatality-ledger/schemas"))
    args = parser.parse_args()
    result, code = run(args.fixtures_dir, args.schemas_dir)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
