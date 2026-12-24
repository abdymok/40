#!/usr/bin/env python3
"""Fail-closed validator for proposed legacy-to-v2 mapping plans.

This validates mapping-plan metadata only. It does not resolve target fields
against frozen schemas, execute transformations, or generate v2 records.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
ALLOWED_DISPOSITIONS = {"blocked", "provisional", "unmapped_exception"}
ALLOWED_CARDINALITIES = {"undetermined", "one_to_one", "one_to_many", "one_to_many_variable", "many_to_one", "unmapped"}
PRESENCE_POLICY = "preserve_present_null_absent"
RAW_PRESERVATION_ONLY_TARGETS = {
    "/documented_deaths": ("incident", "legacy_field_captures"),
}
DYNAMIC_EXPANSION_RULES = {
    "/revision_history": ("revision_annotation", "legacy_revision_id", "expand_revision_history_elements_in_source_order"),
    "/sources": ("source", "source_id", "expand_source_objects_in_source_order_without_url_deduplication"),
}
PROTECTED_TARGET_NAMES = {"D", "A", "P", "scope", "scope_classification", "incident_identity"}
MANY_TO_ONE_RAW_GROUP_RULES = {
    ("incident", "/revision_history/*/source_ids/*"): ("revision_annotation", "legacy_source_ids_raw", "preserve_items_in_parent_raw_array_by_source_ordinal"),
    ("revision", "/source_ids/*"): ("revision_annotation", "legacy_source_ids_raw", "preserve_items_in_parent_raw_array_by_source_ordinal"),
}
PUBLICATION_TIME_RULES = {("incident", "/sources/*/published_at"), ("source", "/published_at")}
PUBLICATION_RAW_CAPTURE_RULE = "preserve_publication_value_raw_with_date_datetime_kind_no_assertion_creation"
ALLOWED_MAPPING_ROLES = {"field_capture", "collection_expansion", "expanded_record_field_capture", "parent_array_grouping_assertion", "source_projection_assertion"}
NO_FIELD_WRITE_ROLES = {"collection_expansion", "parent_array_grouping_assertion", "source_projection_assertion"}


def _is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _valid_pointer_template(value: Any) -> bool:
    if not isinstance(value, str) or not value.startswith("/") or value == "/":
        return False
    for segment in value[1:].split("/"):
        if not segment:
            return False
        if re.search(r"~(?![01])", segment):
            return False
    return True


def validate_mapping_plan(plan: Any) -> dict[str, Any]:
    issues: list[dict[str, str]] = []

    def add(code: str, path: str, message: str) -> None:
        issues.append({"code": code, "path": path, "message": message})

    if not isinstance(plan, dict):
        return {"state": "REJECT", "mapping_count": 0,
                "issue_count": 1, "issues": [{"code": "MAP-001", "path": "/", "message": "plan must be an object"}]}

    if plan.get("mapping_plan_version") != "0.1.0-proposed":
        add("MAP-002", "/mapping_plan_version", "mapping plan version must be 0.1.0-proposed")
    if plan.get("status") != "PROPOSED":
        add("MAP-003", "/status", "mapping plan must remain PROPOSED")
    if plan.get("execution_status") != "NOT_RUN":
        add("MAP-004", "/execution_status", "mapping plan execution status must remain NOT_RUN")
    if plan.get("target_generation_authorized") is not False:
        add("MAP-005", "/target_generation_authorized", "target generation must remain explicitly unauthorized")
    if plan.get("transformation_dsl_status") != "FROZEN":
        add("MAP-006", "/transformation_dsl_status", "transformation DSL must match the approved FROZEN contract")
    if plan.get("target_schema_status") != "FROZEN":
        add("MAP-007", "/target_schema_status", "target schema registry must match the approved FROZEN contract")

    source_pin = plan.get("source_pin")
    if not isinstance(source_pin, dict):
        add("MAP-008", "/source_pin", "exact source pin is required")
    else:
        if not HEX40.fullmatch(str(source_pin.get("commit", ""))):
            add("MAP-009", "/source_pin/commit", "source commit must be a full lowercase 40-character SHA")
        if not _is_nonempty_string(source_pin.get("path")):
            add("MAP-010", "/source_pin/path", "source path is required")
        if not HEX40.fullmatch(str(source_pin.get("blob_sha", ""))):
            add("MAP-011", "/source_pin/blob_sha", "Git blob SHA-1 must be a full 40-character digest")
        if not HEX64.fullmatch(str(source_pin.get("content_sha256", ""))):
            add("MAP-012", "/source_pin/content_sha256", "source byte SHA-256 must be a full 64-character digest")

    registry_pin = plan.get("target_schema_registry_pin")
    if not isinstance(registry_pin, dict):
        add("MAP-013", "/target_schema_registry_pin", "exact frozen schema-registry pin is required")
    else:
        if not HEX40.fullmatch(str(registry_pin.get("commit", ""))):
            add("MAP-014", "/target_schema_registry_pin/commit", "registry commit must be a full lowercase 40-character SHA")
        if not _is_nonempty_string(registry_pin.get("path")):
            add("MAP-015", "/target_schema_registry_pin/path", "registry path is required")
        if not HEX40.fullmatch(str(registry_pin.get("blob_sha", ""))):
            add("MAP-016", "/target_schema_registry_pin/blob_sha", "registry Git blob SHA-1 must be a full 40-character digest")
        if registry_pin.get("status") != "FROZEN":
            add("MAP-017", "/target_schema_registry_pin/status", "registry pin must explicitly identify the FROZEN registry")

    schema_pins = plan.get("target_schema_file_pins")
    if not isinstance(schema_pins, list) or not schema_pins:
        add("MAP-052", "/target_schema_file_pins", "exact frozen target schema-file pins are required")
        schema_pins = []
    schema_paths: set[str] = set()
    for i, pin in enumerate(schema_pins):
        base = f"/target_schema_file_pins/{i}"
        if not isinstance(pin, dict):
            add("MAP-053", base, "schema-file pin must be an object")
            continue
        path = pin.get("path")
        if not _is_nonempty_string(path) or not path.startswith("fatality-ledger/schemas/"):
            add("MAP-053", base + "/path", "schema-file pin requires a repository-relative schema path")
        elif path in schema_paths:
            add("MAP-054", base + "/path", "schema-file paths must be unique")
        else:
            schema_paths.add(path)
        if not HEX40.fullmatch(str(pin.get("commit", ""))):
            add("MAP-053", base + "/commit", "schema-file pin commit must be a full lowercase 40-character SHA")
        if not HEX40.fullmatch(str(pin.get("blob_sha", ""))):
            add("MAP-053", base + "/blob_sha", "schema-file pin blob SHA must be a full lowercase 40-character SHA")
        if pin.get("status") != "FROZEN":
            add("MAP-053", base + "/status", "schema-file pin must identify the approved FROZEN contract")

    mappings = plan.get("mappings")
    if not isinstance(mappings, list) or not mappings:
        add("MAP-018", "/mappings", "at least one mapping or explicit unmapped-exception row is required")
        mappings = []

    ids: set[str] = set()
    source_keys: set[tuple[str, str]] = set()
    groups: dict[str, list[dict[str, Any]]] = {}

    for i, row in enumerate(mappings):
        base = f"/mappings/{i}"
        if not isinstance(row, dict):
            add("MAP-019", base, "mapping row must be an object")
            continue
        mid = row.get("mapping_id")
        if not _is_nonempty_string(mid):
            add("MAP-020", base + "/mapping_id", "stable mapping_id is required")
        elif mid in ids:
            add("MAP-021", base + "/mapping_id", "mapping_id must be unique")
        else:
            ids.add(mid)

        family = row.get("source_record_family")
        if not isinstance(family, str) or family not in {"incident", "source", "revision"}:
            add("MAP-022", base + "/source_record_family", "source record family must be incident, source or revision")
        pointer = row.get("source_pointer_template")
        if not _valid_pointer_template(pointer):
            add("MAP-023", base + "/source_pointer_template", "source pointer template must be an RFC 6901-style absolute pointer; array wildcard '*' is allowed")
        elif isinstance(family, str):
            key = (family, pointer)
            if key in source_keys:
                add("MAP-024", base + "/source_pointer_template", "source field template is covered more than once")
            source_keys.add(key)

        if row.get("source_presence_policy") != PRESENCE_POLICY:
            add("MAP-025", base + "/source_presence_policy", "present, explicit null and absent must remain distinct")
        disposition = row.get("disposition")
        if not isinstance(disposition, str) or disposition not in ALLOWED_DISPOSITIONS:
            add("MAP-026", base + "/disposition", "only blocked, provisional or unmapped_exception is permitted in this non-executed mapping inventory")
        cardinality = row.get("cardinality")
        if not isinstance(cardinality, str) or cardinality not in ALLOWED_CARDINALITIES:
            add("MAP-027", base + "/cardinality", "mapping cardinality must be explicit")
        if row.get("mapping_executed") is not False:
            add("MAP-028", base + "/mapping_executed", "mapping execution must remain false")

        candidate_family = row.get("candidate_target_record_family")
        candidate_field = row.get("candidate_target_field")
        mapping_role = row.get("mapping_role", "field_capture")
        if mapping_role not in ALLOWED_MAPPING_ROLES:
            add("MAP-060", base + "/mapping_role", "mapping_role must be one of the registered proposal-only roles")
        if mapping_role in NO_FIELD_WRITE_ROLES and (candidate_field is not None or row.get("candidate_target_field_path") is not None):
            add("MAP-061", base, "assertion and collection-expansion rows must not declare a candidate target field or field path")
        if mapping_role == "source_projection_assertion":
            if candidate_family is not None or not _is_nonempty_string(row.get("canonical_mapping_plan_id")) or row.get("projection_write_policy") != "ASSERT_ONLY":
                add("MAP-062", base, "source projection assertion must have no target family and must reference its canonical mapping with ASSERT_ONLY policy")
        elif mapping_role == "parent_array_grouping_assertion":
            if candidate_family is not None or not _is_nonempty_string(row.get("canonical_mapping_plan_id")) or not _is_nonempty_string(row.get("asserts_parent_mapping_plan_id")) or row.get("projection_write_policy") != "ASSERT_ONLY":
                add("MAP-063", base, "parent-array grouping assertion must be no-write and identify its canonical parent capture")
        elif mapping_role == "collection_expansion":
            if not _is_nonempty_string(candidate_family) or row.get("projection_write_policy") != "EXPANSION_ONLY":
                add("MAP-064", base, "collection expansion must identify its destination record family and use EXPANSION_ONLY")
        elif mapping_role in {"field_capture", "expanded_record_field_capture"}:
            if not _is_nonempty_string(candidate_family) or not _is_nonempty_string(candidate_field):
                add("MAP-065", base, "field-writing mappings require a target record family and target field")
            if row.get("projection_write_policy") not in (None, "CANONICAL_WRITE"):
                add("MAP-066", base, "field-writing mappings may only use CANONICAL_WRITE or no projection policy")
        if disposition == "unmapped_exception":
            if cardinality != "unmapped":
                add("MAP-029", base + "/cardinality", "unmapped exception must use unmapped cardinality")
            if candidate_family is not None or candidate_field is not None:
                add("MAP-030", base, "unmapped exception cannot claim a target family or field")
            if not _is_nonempty_string(row.get("exception_reason")):
                add("MAP-031", base + "/exception_reason", "unmapped exception requires an explicit reason")
            if not _is_nonempty_string(row.get("issue_ref")):
                add("MAP-032", base + "/issue_ref", "unmapped exception requires a traceable issue reference")
        else:
            if cardinality == "unmapped":
                add("MAP-033", base + "/cardinality", "non-exception mapping cannot use unmapped cardinality")
            if candidate_family is not None and not _is_nonempty_string(candidate_family):
                add("MAP-034", base + "/candidate_target_record_family", "candidate target family must be non-empty when supplied")
            if candidate_field is not None and not _is_nonempty_string(candidate_field):
                add("MAP-035", base + "/candidate_target_field", "candidate target field must be non-empty when supplied")
            if not _is_nonempty_string(row.get("justification")):
                add("MAP-036", base + "/justification", "every proposed mapping requires a written justification")

        if row.get("approval_ref") is not None:
            add("MAP-037", base + "/approval_ref", "approval evidence belongs in the frozen transformation catalog, not inline on this mapping inventory")
        if row.get("transformation") is not None:
            add("MAP-038", base + "/transformation", "inline transformation definitions are prohibited; the frozen catalog is the authoritative transformation specification")

        if pointer in RAW_PRESERVATION_ONLY_TARGETS:
            expected_family, expected_field = RAW_PRESERVATION_ONLY_TARGETS[pointer]
            if disposition != "provisional" or row.get("candidate_target_record_family") != expected_family or candidate_field != expected_field or cardinality != "one_to_one":
                add("MAP-056", base, "documented_deaths may be proposed only as a one-to-one raw capture on the incident entity; no count-cohort or person-level mapping is allowed in this plan")
        if isinstance(candidate_field, str) and candidate_field in PROTECTED_TARGET_NAMES:
            add("MAP-040", base + "/candidate_target_field", "mapping cannot write directly to protected D/A/P, scope or identity fields")

        if cardinality == "one_to_many":
            group = row.get("destination_group_id")
            count = row.get("destination_count")
            index = row.get("destination_index")
            if not _is_nonempty_string(group):
                add("MAP-041", base + "/destination_group_id", "one-to-many mapping requires a destination group")
            if type(count) is not int or count < 2 or type(index) is not int or not 1 <= index <= count:
                add("MAP-042", base, "one-to-many requires a valid destination_index and destination_count")
            if _is_nonempty_string(group):
                groups.setdefault(group, []).append(row)
        elif cardinality == "one_to_many_variable":
            expected = DYNAMIC_EXPANSION_RULES.get(pointer)
            if mapping_role == "collection_expansion":
                valid_expansion = bool(expected) and candidate_family == expected[0] and candidate_field is None and row.get("cardinality_rule") == expected[2]
            else:
                valid_expansion = bool(expected) and candidate_family == expected[0] and candidate_field == expected[1] and row.get("cardinality_rule") == expected[2]
            if not valid_expansion:
                add("MAP-057", base, "variable one-to-many requires the exact registered collection expansion rule and destination family")
            if any(k in row for k in ("destination_group_id", "destination_count", "destination_index")):
                add("MAP-043", base, "variable one-to-many uses its cardinality_rule, not fixed destination group metadata")
        elif cardinality != "many_to_one" and not ((family, pointer) in PUBLICATION_TIME_RULES and row.get("cardinality_rule") == PUBLICATION_RAW_CAPTURE_RULE) and any(k in row for k in ("destination_group_id", "destination_count", "destination_index", "cardinality_rule")):
            add("MAP-043", base, "destination group or cardinality rule metadata is only valid for its matching one-to-many or registered raw-array many-to-one cardinality")

        if cardinality == "many_to_one":
            expected_group = MANY_TO_ONE_RAW_GROUP_RULES.get((family, pointer))
            if mapping_role == "parent_array_grouping_assertion":
                valid_group = bool(expected_group) and candidate_family is None and candidate_field is None and row.get("cardinality_rule") == expected_group[2]
            else:
                valid_group = bool(expected_group) and candidate_family == expected_group[0] and candidate_field == expected_group[1] and row.get("cardinality_rule") == expected_group[2]
            if not valid_group:
                add("MAP-044", base + "/cardinality", "many-to-one is permitted only for the exact registered raw-array grouping assertion; semantic aggregation remains blocked")
        elif cardinality not in {"one_to_many_variable", "many_to_one"} and not ((family, pointer) in PUBLICATION_TIME_RULES and row.get("cardinality_rule") == PUBLICATION_RAW_CAPTURE_RULE) and row.get("cardinality_rule") is not None:
            add("MAP-043", base + "/cardinality_rule", "cardinality_rule is valid only for a registered variable one-to-many, raw-array many-to-one, or publication-time raw-capture rule")

        if (family, pointer) in PUBLICATION_TIME_RULES:
            if mapping_role == "source_projection_assertion":
                valid_publication_projection = (
                    candidate_family is None
                    and candidate_field is None
                    and row.get("canonical_mapping_plan_id") == "LMAP-044"
                    and row.get("projection_write_policy") == "ASSERT_ONLY"
                    and row.get("cardinality_rule") == PUBLICATION_RAW_CAPTURE_RULE
                    and row.get("target_field_rule") is None
                )
                if not valid_publication_projection:
                    add("MAP-058", base, "nested publication-time projection must be ASSERT_ONLY against canonical source mapping LMAP-044; do not create timing assertions without Decision 128 lineage")
            elif candidate_family != "source" or candidate_field != "legacy_field_captures" or row.get("cardinality_rule") != PUBLICATION_RAW_CAPTURE_RULE or row.get("target_field_rule") is not None:
                add("MAP-058", base, "publication-time legacy values must be preserved raw on source records; do not create timing assertions without Decision 128 claim/evidence lineage")
        elif row.get("target_field_rule") is not None:
            add("MAP-059", base + "/target_field_rule", "conditional target-field rule is not permitted outside registered publication-time fields")

    declared_templates = plan.get("source_field_templates")
    declared_keys: set[tuple[str, str]] = set()
    if not isinstance(declared_templates, list):
        add("MAP-047", "/source_field_templates", "complete pinned source-field template inventory is required")
        declared_templates = []
    for i, item in enumerate(declared_templates):
        if not isinstance(item, dict):
            add("MAP-048", f"/source_field_templates/{i}", "source-field inventory item must be an object")
            continue
        family, pointer = item.get("source_record_family"), item.get("source_pointer_template")
        if not isinstance(family, str) or family not in {"incident", "source", "revision"} or not _valid_pointer_template(pointer):
            add("MAP-048", f"/source_field_templates/{i}", "source-field inventory item has invalid family or pointer template")
            continue
        key = (family, pointer)
        if key in declared_keys:
            add("MAP-049", f"/source_field_templates/{i}", "source-field inventory contains a duplicate template")
        declared_keys.add(key)
    for key in sorted(declared_keys - source_keys):
        add("MAP-050", "/mappings", f"source field is not covered by a mapping or explicit exception: {key[0]}:{key[1]}")
    for key in sorted(source_keys - declared_keys):
        add("MAP-051", "/source_field_templates", f"mapping references a field outside the pinned source inventory: {key[0]}:{key[1]}")
    for group, rows in groups.items():
        counts = [r.get("destination_count") for r in rows]
        indexes = [r.get("destination_index") for r in rows]
        valid_counts = all(type(value) is int and value >= 2 for value in counts)
        same_count = valid_counts and len(set(counts)) == 1
        if not same_count or len(rows) != counts[0] or any(type(value) is not int for value in indexes) or sorted(indexes) != list(range(1, len(rows) + 1)):
            add("MAP-045", f"/mappings/{group}", "every one-to-many destination must be a separate, complete, uniquely indexed mapping row")

    state = "PASS" if not issues else "REJECT"
    return {
        "runner": "p1-v2-legacy-mapping-plan-validator",
        "runner_version": "0.1.0-proposed",
        "state": state,
        "mapping_count": len(mappings),
        "unique_mapping_count": len(ids),
        "source_field_template_count": len(source_keys),
        "declared_source_field_template_count": len(declared_keys),
        "issue_count": len(issues),
        "issues": issues,
        "target_generation_authorized": False,
        "mapping_execution": "NOT_RUN",
        "read_only": True,
        "production_data_mutated": False,
    }


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    args = parser.parse_args()
    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    result = validate_mapping_plan(plan)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if result["state"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
