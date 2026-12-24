#!/usr/bin/env python3
"""Read-only reference-integrity check for the canonical legacy incident dataset."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

DEFAULT_DATASET = Path("fatality-ledger/incidents.json")


def evaluate_dataset(incidents: Any) -> dict[str, Any]:
    issues: list[str] = []
    if not isinstance(incidents, list):
        return {
            "state": "REJECT",
            "incident_count": 0,
            "source_count": 0,
            "revision_count": 0,
            "revision_source_reference_count": 0,
            "issues": ["canonical incident dataset must be an array"],
        }

    incident_ids: set[str] = set()
    source_owners: dict[str, str] = {}
    revision_ids: set[str] = set()
    source_count = 0
    revision_count = 0
    revision_source_reference_count = 0
    duplicate_incidents = 0
    duplicate_sources = 0
    duplicate_revisions = 0
    dangling_revision_source_references = 0

    for incident_index, incident in enumerate(incidents):
        if not isinstance(incident, dict):
            issues.append(f"incident at index {incident_index} must be an object")
            continue
        incident_id = incident.get("incident_id")
        if not isinstance(incident_id, str) or not incident_id:
            issues.append(f"incident at index {incident_index} has no incident_id")
            continue
        if incident_id in incident_ids:
            duplicate_incidents += 1
            issues.append(f"duplicate incident_id {incident_id}")
        incident_ids.add(incident_id)

        sources = incident.get("sources")
        if not isinstance(sources, list) or not sources:
            issues.append(f"incident {incident_id} must contain a non-empty sources array")
            sources = []
        local_source_ids: set[str] = set()
        for source_index, source in enumerate(sources):
            if not isinstance(source, dict):
                issues.append(f"incident {incident_id} source {source_index} must be an object")
                continue
            source_id = source.get("source_id")
            if not isinstance(source_id, str) or not source_id:
                issues.append(f"incident {incident_id} source {source_index} has no source_id")
                continue
            source_count += 1
            if source_id in local_source_ids or source_id in source_owners:
                duplicate_sources += 1
                issues.append(f"duplicate source_id {source_id}")
            local_source_ids.add(source_id)
            source_owners[source_id] = incident_id

        revisions = incident.get("revision_history")
        if not isinstance(revisions, list):
            issues.append(f"incident {incident_id} revision_history must be an array")
            continue
        for revision_index, revision in enumerate(revisions):
            if not isinstance(revision, dict):
                issues.append(f"incident {incident_id} revision {revision_index} must be an object")
                continue
            revision_id = revision.get("revision_id")
            if not isinstance(revision_id, str) or not revision_id:
                issues.append(f"incident {incident_id} revision {revision_index} has no revision_id")
            elif revision_id in revision_ids:
                duplicate_revisions += 1
                issues.append(f"duplicate revision_id {revision_id}")
            else:
                revision_ids.add(revision_id)
            revision_count += 1

            referenced_sources = revision.get("source_ids")
            if not isinstance(referenced_sources, list) or not referenced_sources:
                issues.append(f"revision {revision_id or revision_index} must contain a non-empty source_ids array")
                continue
            if len(referenced_sources) != len(set(referenced_sources)):
                issues.append(f"revision {revision_id or revision_index} repeats a source_id")
            for source_id in referenced_sources:
                revision_source_reference_count += 1
                if source_id not in local_source_ids:
                    dangling_revision_source_references += 1
                    owner = source_owners.get(source_id)
                    if owner is None:
                        issues.append(
                            f"revision {revision_id or revision_index} references missing source {source_id}"
                        )
                    else:
                        issues.append(
                            f"revision {revision_id or revision_index} references source {source_id} "
                            f"owned by different incident {owner}"
                        )

    return {
        "state": "REJECT" if issues else "PASS",
        "incident_count": len(incident_ids),
        "source_count": source_count,
        "unique_source_id_count": len(source_owners),
        "revision_count": revision_count,
        "unique_revision_id_count": len(revision_ids),
        "revision_source_reference_count": revision_source_reference_count,
        "duplicate_incident_ids": duplicate_incidents,
        "duplicate_source_ids": duplicate_sources,
        "duplicate_revision_ids": duplicate_revisions,
        "dangling_revision_source_references": dangling_revision_source_references,
        "issues": issues,
        "read_only": True,
        "production_data_mutated": False,
    }


def run(path: Path = DEFAULT_DATASET) -> tuple[dict[str, Any], int]:
    raw = path.read_bytes()
    incidents = json.loads(raw.decode("utf-8"))
    result = evaluate_dataset(incidents)
    result.update({
        "runner": "legacy-dataset-source-revision-reference-integrity",
        "runner_version": "0.1.0-proposed",
        "dataset_path": str(path),
        "dataset_file_sha256": hashlib.sha256(raw).hexdigest(),
    })
    return result, 0 if result["state"] == "PASS" else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET)
    args = parser.parse_args()
    result, code = run(args.dataset)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
