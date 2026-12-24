#!/usr/bin/env python3
"""Verify proposed mapping target JSON Pointers against pinned v2 schemas.

This is a read-only structural path check. It does not approve mappings,
validate source semantics, execute transformations, or generate records.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

DEFAULT_PLAN = Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json")


def git_blob_sha1(raw: bytes) -> str:
    header = f"blob {len(raw)}\0".encode("ascii")
    return hashlib.sha1(header + raw).hexdigest()


def decode_pointer(pointer: Any) -> list[str] | None:
    if not isinstance(pointer, str) or not pointer.startswith("/") or pointer == "/":
        return None
    tokens = pointer[1:].split("/")
    if any(token == "" or re.search(r"~(?![01])", token) for token in tokens):
        return None
    if any(token == "*" or token == "-" for token in tokens):
        return None
    return [token.replace("~1", "/").replace("~0", "~") for token in tokens]


def resolve_schema_property(schema: dict[str, Any], family: str, tokens: list[str]) -> bool:
    node = schema.get("$defs", {}).get(family)
    if not isinstance(node, dict):
        return False
    for token in tokens:
        properties = node.get("properties")
        if not isinstance(properties, dict) or token not in properties:
            return False
        node = properties[token]
    return True


def verify(
    plan: dict[str, Any],
    registry: dict[str, Any],
    schema_documents: dict[str, dict[str, Any]],
    schema_blob_shas: dict[str, str],
    registry_blob_sha: str,
) -> dict[str, Any]:
    issues: list[dict[str, str]] = []

    def add(code: str, path: str, message: str) -> None:
        issues.append({"code": code, "path": path, "message": message})

    registry_pin = plan.get("target_schema_registry_pin", {})
    if registry_pin.get("status") != "FROZEN":
        add("TARGET_PATH-001", "/target_schema_registry_pin/status", "Registry must remain FROZEN under the approved freeze decision.")
    if registry_blob_sha != registry_pin.get("blob_sha"):
        add("TARGET_PATH-002", "/target_schema_registry_pin/blob_sha", "Registry bytes do not match the pinned Git blob SHA.")

    pins = plan.get("target_schema_file_pins")
    if not isinstance(pins, list):
        pins = []
        add("TARGET_PATH-003", "/target_schema_file_pins", "Schema file pins must be an array.")
    pin_by_path: dict[str, dict[str, Any]] = {}
    for index, pin in enumerate(pins):
        if not isinstance(pin, dict):
            add("TARGET_PATH-004", f"/target_schema_file_pins/{index}", "Schema pin must be an object.")
            continue
        path = pin.get("path")
        if not isinstance(path, str) or path in pin_by_path:
            add("TARGET_PATH-005", f"/target_schema_file_pins/{index}/path", "Schema paths must be non-empty and unique.")
            continue
        pin_by_path[path] = pin
        if pin.get("status") != "FROZEN":
            add("TARGET_PATH-006", f"/target_schema_file_pins/{index}/status", "Schema pin must remain FROZEN under the approved freeze decision.")
        if schema_blob_shas.get(path) != pin.get("blob_sha"):
            add("TARGET_PATH-007", f"/target_schema_file_pins/{index}/blob_sha", "Schema bytes do not match the pinned Git blob SHA.")

    registry_families = registry.get("ledger_record_families", [])
    family_entries: dict[str, dict[str, Any]] = {}
    for entry in registry_families:
        if isinstance(entry, dict) and isinstance(entry.get("name"), str):
            family_entries[entry["name"]] = entry

    mappings = plan.get("mappings", [])
    resolved = 0
    non_field_write_rows = 0
    no_field_write_roles = {"collection_expansion", "parent_array_grouping_assertion", "source_projection_assertion"}
    for index, row in enumerate(mappings):
        base = f"/mappings/{index}"
        if not isinstance(row, dict):
            add("TARGET_PATH-008", base, "Mapping row must be an object.")
            continue
        role = row.get("mapping_role")
        family = row.get("candidate_target_record_family")
        pointer = row.get("candidate_target_field_path")
        if role in no_field_write_roles:
            non_field_write_rows += 1
            if row.get("candidate_target_field") is not None or pointer is not None:
                add("TARGET_PATH-014", base, "No-write assertion/expansion rows must not carry candidate target field pointers.")
            if role != "collection_expansion" and family is not None:
                add("TARGET_PATH-015", base + "/candidate_target_record_family", "Assertion rows must not claim a target record family.")
            if role == "collection_expansion" and not isinstance(family, str):
                add("TARGET_PATH-016", base + "/candidate_target_record_family", "Expansion rows must identify the destination record family.")
            continue
        tokens = decode_pointer(pointer)
        if tokens is None:
            add("TARGET_PATH-009", base + "/candidate_target_field_path", "Candidate target field path must be a non-root RFC 6901 pointer without wildcards or append tokens.")
            continue
        dotted = row.get("candidate_target_field")
        if not isinstance(dotted, str) or dotted.split(".") != tokens:
            add("TARGET_PATH-010", base + "/candidate_target_field_path", "Pointer tokens must exactly match the legacy dotted candidate field notation.")
            continue
        entry = family_entries.get(family)
        if not entry:
            add("TARGET_PATH-011", base + "/candidate_target_record_family", "Candidate target family is absent from the pinned registry.")
            continue
        schema_path = "fatality-ledger/schemas/" + entry.get("schema_file", "")
        if schema_path not in pin_by_path or schema_path not in schema_documents:
            add("TARGET_PATH-012", base + "/candidate_target_record_family", "Candidate target schema is not included in the exact schema-file pins.")
            continue
        schema = schema_documents[schema_path]
        if not resolve_schema_property(schema, family, tokens):
            add("TARGET_PATH-013", base + "/candidate_target_field_path", "Candidate target pointer does not resolve to a property in the pinned family schema.")
            continue
        resolved += 1

    return {
        "runner": "p1-v2-proposed-mapping-target-path-verifier",
        "runner_version": "0.1.0-proposed",
        "state": "PASS" if not issues else "FAIL",
        "mapping_count": len(mappings) if isinstance(mappings, list) else 0,
        "target_paths_resolved": resolved,
        "non_field_write_rows": non_field_write_rows,
        "issue_count": len(issues),
        "issues": issues,
        "target_schema_status": "FROZEN",
        "mapping_approval_status": "NOT_APPROVED",
        "mapping_execution": "NOT_RUN",
        "target_generation_authorized": False,
        "read_only": True,
        "production_data_mutated": False,
    }


def run(plan_path: Path = DEFAULT_PLAN) -> tuple[dict[str, Any], int]:
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    registry_path = Path(plan["target_schema_registry_pin"]["path"])
    registry_raw = registry_path.read_bytes()
    registry = json.loads(registry_raw.decode("utf-8"))
    schema_documents: dict[str, dict[str, Any]] = {}
    schema_blob_shas: dict[str, str] = {}
    for pin in plan.get("target_schema_file_pins", []):
        path = pin["path"]
        raw = Path(path).read_bytes()
        schema_blob_shas[path] = git_blob_sha1(raw)
        schema_documents[path] = json.loads(raw.decode("utf-8"))
    result = verify(plan, registry, schema_documents, schema_blob_shas, git_blob_sha1(registry_raw))
    result["plan_path"] = str(plan_path)
    return result, 0 if result["state"] == "PASS" else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=DEFAULT_PLAN)
    args = parser.parse_args()
    result, code = run(args.plan)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
