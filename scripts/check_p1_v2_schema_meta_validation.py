#!/usr/bin/env python3
"""Meta-validate all proposed v2 JSON Schemas with JSON Schema Draft 2020-12."""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

DEFAULT_SCHEMA_DIR = Path("fatality-ledger/schemas")
DRAFT = "https://json-schema.org/draft/2020-12/schema"


def _walk(node: Any, path: str = ""):
    if isinstance(node, dict):
        for key, value in node.items():
            child = f"{path}/{key}" if path else key
            if key in {"$ref", "$dynamicRef"} and isinstance(value, str):
                yield child, value
            yield from _walk(value, child)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from _walk(value, f"{path}/{index}")


def _unescape(segment: str) -> str:
    return segment.replace("~1", "/").replace("~0", "~")


def _resolve_pointer(document: Any, pointer: str) -> bool:
    if pointer == "#":
        return True
    if not pointer.startswith("#/"):
        return False
    current = document
    for raw in pointer[2:].split("/"):
        segment = _unescape(raw)
        if isinstance(current, dict) and segment in current:
            current = current[segment]
        elif isinstance(current, list) and segment.isdigit() and int(segment) < len(current):
            current = current[int(segment)]
        else:
            return False
    return True


def evaluate_schemas(schema_documents: list[tuple[str, dict[str, Any]]]) -> dict[str, Any]:
    issues: list[str] = []
    ids: dict[str, str] = {}
    meta_valid = 0
    internal_refs_checked = 0
    external_refs: list[dict[str, str]] = []
    broken_internal_refs: list[dict[str, str]] = []

    for path, schema in schema_documents:
        if not isinstance(schema, dict):
            issues.append(f"{path}: schema root must be an object")
            continue
        if schema.get("$schema") != DRAFT:
            issues.append(f"{path}: $schema must identify Draft 2020-12")
        schema_id = schema.get("$id")
        if not isinstance(schema_id, str) or not schema_id:
            issues.append(f"{path}: schema must have a non-empty $id")
        elif schema_id in ids:
            issues.append(f"{path}: duplicate $id {schema_id} also used by {ids[schema_id]}")
        else:
            ids[schema_id] = path

        try:
            Draft202012Validator.check_schema(schema)
            meta_valid += 1
        except SchemaError as exc:
            issues.append(f"{path}: Draft 2020-12 meta-schema validation failed: {exc.message}")

        for location, reference in _walk(schema):
            if reference.startswith("#"):
                internal_refs_checked += 1
                if not _resolve_pointer(schema, reference):
                    broken_internal_refs.append({
                        "schema_path": path,
                        "json_path": location,
                        "reference": reference,
                    })
            else:
                external_refs.append({
                    "schema_path": path,
                    "json_path": location,
                    "reference": reference,
                })

    if broken_internal_refs:
        issues.extend(
            f"{item['schema_path']} {item['json_path']}: unresolved internal reference {item['reference']}"
            for item in broken_internal_refs
        )
    if external_refs:
        issues.append("external schema references require a separately pinned retrieval/registry contract")

    state = "REJECT" if issues and (broken_internal_refs or meta_valid != len(schema_documents) or len(ids) != len(schema_documents) or any("must identify" in x or "must have" in x for x in issues)) else ("BLOCKED" if issues else "PASS")
    return {
        "state": state,
        "schema_count": len(schema_documents),
        "meta_valid_schema_count": meta_valid,
        "unique_schema_id_count": len(ids),
        "internal_references_checked": internal_refs_checked,
        "broken_internal_references": broken_internal_refs,
        "external_references": external_refs,
        "issues": issues,
        "read_only": True,
        "production_schema_approval": "NOT_RUN",
    }


def run(schema_dir: Path = DEFAULT_SCHEMA_DIR) -> tuple[dict[str, Any], int]:
    documents = []
    for path in sorted(schema_dir.glob("*.schema.json")):
        documents.append((str(path), json.loads(path.read_text(encoding="utf-8"))))
    result = evaluate_schemas(documents)
    result.update({
        "runner": "p1-v2-json-schema-draft-2020-12-meta-validation",
        "runner_version": "0.1.0-proposed",
        "schema_directory": str(schema_dir),
    })
    return result, 0 if result["state"] == "PASS" else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema-dir", type=Path, default=DEFAULT_SCHEMA_DIR)
    args = parser.parse_args()
    result, code = run(args.schema_dir)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
