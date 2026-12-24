#!/usr/bin/env python3
"""Capture exact incident/source legacy JSON tokens from the pinned source snapshot.

Read-only audit artifact only. Verifies source bytes and both identity crosswalk
skeletons, then records exact token hashes and tri-state presence. It does not
allocate IDs, create v2 records, or mutate canonical data.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.p1_v2_digest import strict_json_loads
from scripts.p1_v2_raw_token_capture import capture_json_pointers

INCIDENT_FIELDS = (
    "documented_deaths", "evidence_classification", "incident_date",
    "incident_description", "incident_id", "last_verified_date", "location",
    "location/country", "location/district", "location/region",
    "location/settlement", "scope_classification", "sources",
)
SOURCE_FIELDS = (
    "notes", "published_at", "publisher", "source_id", "source_type",
    "supports", "url",
)

class CaptureError(ValueError):
    pass


def git_blob_sha1(raw: bytes) -> str:
    return hashlib.sha1(f"blob {len(raw)}\0".encode("ascii") + raw).hexdigest()


def _verify_pin(raw: bytes, pin: dict[str, Any]) -> dict[str, Any]:
    expected_blob, expected_sha = pin.get("blob_sha"), pin.get("content_sha256")
    actual_blob, actual_sha = git_blob_sha1(raw), hashlib.sha256(raw).hexdigest()
    if actual_blob != expected_blob or actual_sha != expected_sha:
        raise CaptureError("pinned source bytes do not match both Git blob SHA-1 and byte SHA-256")
    return {"blob_sha": actual_blob, "byte_sha256": actual_sha, "verification": "PASS"}


def _check_crosswalks(incidents: list[dict[str, Any]], incident_manifest: dict[str, Any],
                      source_manifest: dict[str, Any], pin: dict[str, Any]) -> list[dict[str, Any]]:
    expected_pin = {"repository": "abdymok/40", "commit": pin.get("commit"),
                    "path": pin.get("path"), "blob_sha": pin.get("blob_sha")}
    for label, manifest, identity_path in (
        ("incident", incident_manifest, "/incident_id"),
        ("source", source_manifest, "/sources/*/source_id"),
    ):
        manifest_pin = manifest.get("source_pin")
        if not isinstance(manifest_pin, dict) or any(manifest_pin.get(k) != v for k, v in expected_pin.items()):
            raise CaptureError(f"{label} crosswalk source pin does not match the mapping-plan source pin")
        if manifest_pin.get("identity_field_path") != identity_path:
            raise CaptureError(f"{label} crosswalk identity field path is incorrect")
        if manifest.get("status") != "PROPOSED_NOT_ALLOCATED" or manifest.get("execution_status") != "NOT_RUN":
            raise CaptureError(f"{label} crosswalk must remain PROPOSED_NOT_ALLOCATED / NOT_RUN")
    if incident_manifest.get("source_record_count") != len(incidents):
        raise CaptureError("incident crosswalk declared source count does not match pinned source")
    if incident_manifest.get("unique_legacy_identity_count") != len(incidents):
        raise CaptureError("incident crosswalk declared unique identity count is incorrect")
    if incident_manifest.get("target_incident_ids_allocated") != 0:
        raise CaptureError("incident crosswalk must contain zero allocated target IDs")
    if source_manifest.get("source_incident_count") != len(incidents):
        raise CaptureError("source crosswalk incident count does not match pinned source")
    if source_manifest.get("source_record_count") != sum(len(row.get("sources", [])) for row in incidents):
        raise CaptureError("source crosswalk declared source count does not match embedded source population")
    if source_manifest.get("unique_legacy_source_id_count") != source_manifest.get("source_record_count"):
        raise CaptureError("source crosswalk declared unique source-ID count is incorrect")
    if source_manifest.get("target_source_ids_allocated") != 0:
        raise CaptureError("source crosswalk must contain zero allocated target IDs")
    if source_manifest.get("source_pin", {}).get("byte_sha256") != pin.get("content_sha256"):
        raise CaptureError("source crosswalk byte SHA-256 does not match the mapping-plan source pin")
    incident_rows = incident_manifest.get("rows")
    source_rows = source_manifest.get("rows")
    if not isinstance(incident_rows, list) or len(incident_rows) != len(incidents):
        raise CaptureError("incident crosswalk row count does not match pinned source")
    expected_sources = []
    for i, incident in enumerate(incidents):
        iid = incident.get("incident_id")
        row = incident_rows[i]
        if (row.get("source_record_ordinal") != i or row.get("source_record_id") != iid
                or row.get("legacy_incident_id") != iid
                or row.get("target_incident_entity_id") is not None):
            raise CaptureError(f"incident identity crosswalk mismatch at source ordinal {i}")
        sources = incident.get("sources")
        if not isinstance(sources, list):
            raise CaptureError(f"incident {iid} sources is not an array")
        for j, source in enumerate(sources):
            if not isinstance(source, dict):
                raise CaptureError(f"embedded source {iid}[{j}] is not an object")
            expected_sources.append((i, j, iid, source.get("source_id")))
    if not isinstance(source_rows, list) or len(source_rows) != len(expected_sources):
        raise CaptureError("source crosswalk row count does not match embedded source population")
    seen: set[str] = set()
    for ordinal, (expected, row) in enumerate(zip(expected_sources, source_rows)):
        incident_i, source_j, incident_id, source_id = expected
        if not isinstance(source_id, str) or not source_id or source_id in seen:
            raise CaptureError(f"missing or duplicate legacy source_id at global source ordinal {ordinal}")
        seen.add(source_id)
        if (row.get("source_record_ordinal") != ordinal
                or row.get("incident_record_ordinal") != incident_i
                or row.get("source_array_ordinal") != source_j
                or row.get("legacy_incident_id") != incident_id
                or row.get("legacy_source_id") != source_id
                or row.get("target_source_id") is not None):
            raise CaptureError(f"source identity crosswalk mismatch at global source ordinal {ordinal}")
    if incident_manifest.get("target_id_allocation_authorized") is not False:
        raise CaptureError("incident ID allocation must remain unauthorized")
    if source_manifest.get("target_id_allocation_authorized") is not False:
        raise CaptureError("source ID allocation must remain unauthorized")
    return [{"incident_ordinal": i, "source_ordinal": j, "incident_id": iid, "source_id": sid}
            for i, j, iid, sid in expected_sources]


def build_report(raw: bytes, pin: dict[str, Any], incident_manifest: dict[str, Any],
                 source_manifest: dict[str, Any], enforce_baseline: bool = True) -> dict[str, Any]:
    pin_result = _verify_pin(raw, pin)
    incidents = strict_json_loads(raw)
    if not isinstance(incidents, list):
        raise CaptureError("pinned source must be a JSON array")
    _check_crosswalks(incidents, incident_manifest, source_manifest, pin)

    requests: list[dict[str, str]] = []
    specs: list[tuple[str, int, int | None, str, str]] = []
    incident_rows = []
    source_rows = []
    counts: dict[str, Counter[str]] = {}

    def request(family: str, record_ordinal: int, source_ordinal: int | None,
                field_template: str, concrete_pointer: str, record_id: str) -> int:
        key = f"{family}:{field_template}"
        counts.setdefault(key, Counter())
        specs.append((family, record_ordinal, source_ordinal, field_template, key))
        requests.append({"pointer": concrete_pointer, "source_record_id": record_id})
        return len(requests) - 1

    source_cursor = 0
    for i, incident in enumerate(incidents):
        iid = incident["incident_id"]
        row = {"source_record_ordinal": i, "legacy_incident_id": iid, "raw_captures": {}}
        for field in INCIDENT_FIELDS:
            request("incident", i, None, "/" + field, f"/{i}/" + field, iid)
            row["raw_captures"]["/" + field] = len(requests) - 1
        sources = incident["sources"]
        for j, source in enumerate(sources):
            sid = source["source_id"]
            # Preserve the embedded support labels at their original incident path.
            request("incident", i, j, "/sources/*/supports", f"/{i}/sources/{j}/supports", iid)
            support_parent_idx = len(requests) - 1
            support_child_indices = []
            supports = source.get("supports")
            if not isinstance(supports, list):
                raise CaptureError(f"embedded source {sid} supports is not an array")
            for k, _ in enumerate(supports):
                request("incident", i, j, "/sources/*/supports/*",
                        f"/{i}/sources/{j}/supports/{k}", iid)
                support_child_indices.append(len(requests) - 1)
            row.setdefault("embedded_support_captures", []).append({
                "source_array_ordinal": j,
                "legacy_source_id": sid,
                "parent_capture_request": support_parent_idx,
                "child_capture_requests": support_child_indices,
            })

            srow = {
                "source_record_ordinal": source_cursor,
                "incident_record_ordinal": i,
                "source_array_ordinal": j,
                "legacy_incident_id": iid,
                "legacy_source_id": sid,
                "raw_captures": {},
            }
            for field in SOURCE_FIELDS:
                request("source", source_cursor, j, "/" + field,
                        f"/{i}/sources/{j}/" + field, sid)
                srow["raw_captures"]["/" + field] = len(requests) - 1
            support_child_indices = []
            for k, _ in enumerate(supports):
                request("source", source_cursor, j, "/supports/*",
                        f"/{i}/sources/{j}/supports/{k}", sid)
                support_child_indices.append(len(requests) - 1)
            srow["raw_captures"]["/supports/*"] = support_child_indices
            source_rows.append(srow)
            source_cursor += 1
        incident_rows.append(row)

    captures = capture_json_pointers(
        raw, requests, source_commit=pin["commit"], source_file_path=pin["path"]
    )
    if len(captures) != len(requests):
        raise CaptureError("capture count differs from request count")

    for idx, (family, record_ordinal, source_ordinal, field, key) in enumerate(specs):
        counts[key][captures[idx]["presence_state"]] += 1
    for row in incident_rows:
        for field, idx in list(row["raw_captures"].items()):
            row["raw_captures"][field] = captures[idx]
        for nested in row.get("embedded_support_captures", []):
            nested["parent_capture"] = captures[nested.pop("parent_capture_request")]
            nested["child_captures"] = [captures[x] for x in nested.pop("child_capture_requests")]
    for row in source_rows:
        for field, idx in list(row["raw_captures"].items()):
            if field == "/supports/*":
                row["raw_captures"][field] = [captures[x] for x in idx]
            else:
                row["raw_captures"][field] = captures[idx]

    presence = {key: {"present": value["present"], "explicit_null": value["explicit_null"],
                      "absent": value["absent"]} for key, value in sorted(counts.items())}
    report = {
        "report_type": "pinned_legacy_incident_source_raw_token_capture",
        "report_version": "1.0-proposed",
        "status": "PASS",
        "source_pin": {"repository": "abdymok/40", "commit": pin["commit"],
                       "path": pin["path"], **pin_result},
        "incident_count": len(incident_rows),
        "source_object_count": len(source_rows),
        "incident_capture_count": sum(1 for x in specs if x[0] == "incident"),
        "source_capture_count": sum(1 for x in specs if x[0] == "source"),
        "capture_count": len(captures),
        "token_digest_count": sum(x["raw_token_sha256"] is not None for x in captures),
        "field_presence_counts": presence,
        "incident_rows": incident_rows,
        "source_rows": source_rows,
        "mapping_execution": "NOT_RUN",
        "target_v2_records_generated": False,
        "target_ids_allocated": False,
        "production_data_mutated": False,
        "read_only": True,
    }
    if enforce_baseline:
        expected = {
            "incident:/documented_deaths": (291, 0, 0),
            "incident:/evidence_classification": (291, 0, 0),
            "incident:/incident_date": (291, 0, 0),
            "incident:/incident_description": (291, 0, 0),
            "incident:/incident_id": (291, 0, 0),
            "incident:/last_verified_date": (291, 0, 0),
            "incident:/location": (291, 0, 0),
            "incident:/location/country": (291, 0, 0),
            "incident:/location/district": (145, 146, 0),
            "incident:/location/region": (291, 0, 0),
            "incident:/location/settlement": (264, 27, 0),
            "incident:/scope_classification": (291, 0, 0),
            "incident:/sources": (291, 0, 0),
            "incident:/sources/*/supports": (866, 0, 0),
            "incident:/sources/*/supports/*": (2823, 0, 0),
            "source:/notes": (866, 0, 0),
            "source:/published_at": (858, 8, 0),
            "source:/publisher": (866, 0, 0),
            "source:/source_id": (866, 0, 0),
            "source:/source_type": (866, 0, 0),
            "source:/supports": (866, 0, 0),
            "source:/supports/*": (2823, 0, 0),
            "source:/url": (866, 0, 0),
        }
        actual = {k: (v["present"], v["explicit_null"], v["absent"])
                  for k, v in presence.items()}
        if actual != expected:
            raise CaptureError(f"pinned incident/source field-presence census mismatch: {actual!r}")
        if len(incident_rows) != 291 or len(source_rows) != 866 or len(captures) != 16357:
            raise CaptureError("pinned population/capture count differs from 291 incidents / 866 sources / 16,357 captures")
    return report


def load_inputs(plan_path: Path, incident_crosswalk_path: Path,
                source_crosswalk_path: Path) -> tuple[dict[str, Any], bytes, dict[str, Any], dict[str, Any]]:
    plan = strict_json_loads(plan_path.read_bytes())
    pin = plan.get("source_pin")
    if not isinstance(pin, dict):
        raise CaptureError("mapping plan source_pin is missing")
    try:
        raw = subprocess.run(
            ["git", "show", f"{pin['commit']}:{pin['path']}"], cwd=ROOT,
            check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        ).stdout
    except subprocess.CalledProcessError as exc:
        raise CaptureError("cannot retrieve exact pinned source: " +
                           exc.stderr.decode("utf-8", errors="replace")) from exc
    incident_manifest = strict_json_loads(incident_crosswalk_path.read_bytes())
    source_manifest = strict_json_loads(source_crosswalk_path.read_bytes())
    return pin, raw, incident_manifest, source_manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json"))
    parser.add_argument("--incident-crosswalk", type=Path, default=Path("fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json"))
    parser.add_argument("--source-crosswalk", type=Path, default=Path("fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json"))
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    try:
        pin, raw, incident_manifest, source_manifest = load_inputs(args.plan, args.incident_crosswalk, args.source_crosswalk)
        report = build_report(raw, pin, incident_manifest, source_manifest)
    except (CaptureError, ValueError, OSError, KeyError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, indent=2))
        return 1
    rendered = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered + "\n", encoding="utf-8")
    print(json.dumps({
        "status": report["status"], "incident_count": report["incident_count"],
        "source_object_count": report["source_object_count"],
        "incident_capture_count": report["incident_capture_count"],
        "source_capture_count": report["source_capture_count"],
        "capture_count": report["capture_count"], "token_digest_count": report["token_digest_count"],
        "source_pin_verification": report["source_pin"]["verification"],
        "mapping_execution": report["mapping_execution"],
        "target_v2_records_generated": report["target_v2_records_generated"],
        "target_ids_allocated": report["target_ids_allocated"],
        "production_data_mutated": report["production_data_mutated"],
        "output": str(args.json_out) if args.json_out else None,
    }, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
