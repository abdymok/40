#!/usr/bin/env python3
"""Read-only, pinned-source preflight for the P1 v2 migration.

Inventories and verifies legacy inputs. It deliberately does not transform
records, create v2 ledger records, calculate A, or write into the repository.
Output must be placed outside the repository working tree.
"""
from __future__ import annotations
import argparse, csv, hashlib, io, json, os, re, subprocess, sys
from pathlib import Path
from typing import Any

DEFAULT_SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
DEFAULT_EXPECTATIONS = {
    "incident_count": 291, "documented_deaths": 666, "source_count": 866,
    "revision_count": 375, "revision_source_links": 752,
    "p_inventory_rows": 227, "p_609_616_rows": 6,
    "p_609_616_included_delta": 7, "partial_inclusion_rows": 9,
    "revision_status_rows": 318, "revision_classification_rows": 318,
    "event_date_rows": 9, "null_effective_date_rows": 61,
    "initial_record_crosswalk_rows": 249,
    "revision_gap_rows": 48, "revision_disposition_proposal_rows": 48,
    "residual_initial_rows": 42, "residual_later_rows": 6,
}
SOURCE_FILES = ["fatality-ledger/incidents.json", "fatality-ledger/incident-ledger.csv"]
AUDIT_FILES = [
    "fatality-ledger/p1-audit/P-CHECKPOINT-INVENTORY-2026-12-22.csv",
    "fatality-ledger/p1-audit/P-609-616-CROSSWALK-2026-12-22.csv",
    "fatality-ledger/p1-audit/P-609-616-BRIDGE-2026-12-22.md",
    "fatality-ledger/p1-audit/PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv",
    "fatality-ledger/p1-audit/PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.csv",
    "fatality-ledger/p1-audit/IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv",
    "fatality-ledger/p1-audit/IMPLICIT-REVISION-CLASSIFICATION-2026-12-21.csv",
    "fatality-ledger/p1-audit/EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv",
    "fatality-ledger/p1-audit/NULL-EFFECTIVE-DATE-CLASSIFICATION-2026-12-21.csv",
    "fatality-ledger/p1-audit/INITIAL-RECORD-CROSSWALK-2026-12-21.csv",
    "fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json",
    "fatality-ledger/schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-source-relationship-assessment-identity-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-issue-vocabulary-infrastructure-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-publication-attempt-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-validation-run-report-1.0-proposed.schema.json",
    "fatality-ledger/p1-audit/REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv",
    "fatality-ledger/p1-audit/RESIDUAL-REVISION-DISPOSITION-PROPOSAL-2026-12-22.csv",
    "fatality-ledger/p1-audit/RESIDUAL-REVISION-EVIDENCE-REVIEW-2026-12-22.md",
    "fatality-ledger/p1-audit/FIRST-HISTORY-42-ROW-P-RECONCILIATION-2026-12-22.md",
    "fatality-ledger/p1-audit/RESIDUAL-REVISION-DISPOSITION-PROPOSAL-2026-12-22.md",
]
ENGINE_FILES = [
    "scripts/p1_v2_read_only_migration_preflight.py",
    ".github/workflows/validate-fatality-ledger.yml",
    "requirements-v2-validation.txt",
    "fatality-ledger/config/p1-v2-bounded-ci-config-0.1.0.json",
]
CSV_EXPECTATION_PATHS = {
    "p_inventory_rows": AUDIT_FILES[0],
    "p_609_616_rows": AUDIT_FILES[1],
    "partial_inclusion_rows": AUDIT_FILES[3],
    "revision_status_rows": AUDIT_FILES[5],
    "revision_classification_rows": AUDIT_FILES[6],
    "event_date_rows": AUDIT_FILES[7],
    "null_effective_date_rows": AUDIT_FILES[8],
    "initial_record_crosswalk_rows": AUDIT_FILES[9],
    "revision_gap_rows": AUDIT_FILES[19],
    "revision_disposition_proposal_rows": AUDIT_FILES[20],
}

class PreflightError(RuntimeError):
    pass

def _git(root: Path, *args: str) -> bytes:
    result = subprocess.run(["git", "-C", str(root), *args],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if result.returncode:
        raise PreflightError("git command failed: " +
            result.stderr.decode("utf-8", errors="replace").strip())
    return result.stdout

def _verify_commit(root: Path, commit: str) -> str:
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise PreflightError("Commit must be a full 40-character SHA")
    actual = _git(root, "rev-parse", "--verify", f"{commit}^{{commit}}").decode("ascii").strip()
    if actual != commit:
        raise PreflightError(f"Commit resolution mismatch: requested {commit}, got {actual}")
    return actual

def _read_pinned(root: Path, commit: str, path: str) -> bytes:
    return _git(root, "show", f"{commit}:{path}")

def _pin(root: Path, commit: str, path: str, role: str):
    raw = _read_pinned(root, commit, path)
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
    return raw, {"role": role, "repository_path": path, "commit": commit,
        "git_blob_sha1": blob, "byte_sha256": hashlib.sha256(raw).hexdigest(),
        "byte_length": len(raw)}

def _csv_rows(raw: bytes, path: str):
    try:
        return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))
    except Exception as exc:
        raise PreflightError(f"Cannot parse CSV {path}: {exc}") from exc

def _canonical_digest(value: Any) -> str:
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()

def _pointer_escape(token: str) -> str:
    return token.replace("~", "~0").replace("/", "~1")

def _walk_fields(value: Any, pointer: str = ""):
    if isinstance(value, dict):
        if pointer:
            yield pointer, "object", False
        for key in sorted(value):
            yield from _walk_fields(value[key], pointer + "/" + _pointer_escape(str(key)))
    elif isinstance(value, list):
        if pointer:
            yield pointer, "array", False
        for index, item in enumerate(value):
            yield from _walk_fields(item, pointer + "/" + str(index))
    else:
        value_type = "null" if value is None else (
            "boolean" if isinstance(value, bool) else
            "integer" if isinstance(value, int) else
            "number" if isinstance(value, float) else
            "string" if isinstance(value, str) else type(value).__name__
        )
        yield pointer, value_type, value is None

def _field_inventory(families: dict[str, list[tuple[str, dict[str, Any]]]]):
    result = {"families": {}, "field_occurrences": []}
    for family, records in sorted(families.items()):
        stats, occurrences = {}, []
        for record_id, record in records:
            seen_patterns = set()
            for pointer, value_type, explicit_null in _walk_fields(record):
                pattern = re.sub(r"/[0-9]+(?=/|$)", "/*", pointer)
                row = stats.setdefault(pattern, {
                    "field_path_pattern": pattern,
                    "records_with_field": 0,
                    "occurrences": 0,
                    "explicit_null_occurrences": 0,
                    "value_types": {},
                })
                row["occurrences"] += 1
                row["explicit_null_occurrences"] += int(explicit_null)
                row["value_types"][value_type] = row["value_types"].get(value_type, 0) + 1
                seen_patterns.add(pattern)
                occurrences.append({
                    "record_type": family,
                    "record_id": record_id,
                    "field_pointer": pointer,
                    "value_type": value_type,
                    "explicit_null": explicit_null,
                })
            for pattern in seen_patterns:
                stats[pattern]["records_with_field"] += 1
        result["families"][family] = {
            "record_count": len(records),
            "fields": [stats[key] for key in sorted(stats)],
        }
        result["field_occurrences"].extend(occurrences)
    result["field_occurrences"].sort(
        key=lambda row: (row["record_type"], row["record_id"], row["field_pointer"])
    )
    return result

def _int_value(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise PreflightError(f"{label} must be a non-negative integer; got {value!r}")
    return value

def _residual_revision_proposal_status(proposal_rows, gap_ids):
    """Check approved review-register state without treating it as a source-ledger write."""
    proposal_ids = {row.get("revision_id") for row in proposal_rows}
    return {
        "all_ids_match_gap_register": proposal_ids == gap_ids,
        "review_register_approved_only": all(
            row.get("disposition_state") == "MAINTAINER_APPROVED_REVIEW_REGISTER_ONLY"
            for row in proposal_rows
        ),
        "source_register_states_unchanged": all(
            row.get("source_register_status") ==
            "NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION"
            for row in proposal_rows
        ),
        "evidence_review_status_consistent": all(
            row.get("source_evidence_review") ==
            ("NOT_REVIEWED_IN_THIS_TRANCHE" if row.get("revision_index") == "0"
             else "EVIDENCE_REVIEWED_SUPPORTED") for row in proposal_rows
        ),
    }


def run_preflight(repo_root, source_commit, audit_commit, output_dir, expectations=None):
    root, out = Path(repo_root).resolve(), Path(output_dir).resolve()
    expected = dict(DEFAULT_EXPECTATIONS if expectations is None else expectations)
    if not (root / ".git").exists():
        raise PreflightError(f"Not a Git working tree: {root}")
    if out == root or root in out.parents:
        raise PreflightError("Output directory must be outside the repository working tree")
    if out.exists() and any(out.iterdir()):
        raise PreflightError(f"Output directory must be new or empty: {out}")
    before_status = _git(root, "status", "--porcelain").decode("utf-8")
    source_commit, audit_commit = _verify_commit(root, source_commit), _verify_commit(root, audit_commit)

    pins, payloads = [], {}
    for path in SOURCE_FILES:
        payloads[path], pin = _pin(root, source_commit, path, "legacy_source")
        pins.append(pin)
    for path in AUDIT_FILES:
        payloads[path], pin = _pin(root, audit_commit, path, "audit_or_proposed_target_contract")
        pins.append(pin)
    for path in ENGINE_FILES:
        _, pin = _pin(root, audit_commit, path, "execution_code_runtime_or_configuration")
        pins.append(pin)

    incidents = json.loads(payloads[SOURCE_FILES[0]].decode("utf-8"))
    if not isinstance(incidents, list):
        raise PreflightError("incidents.json must contain a top-level array")
    csv_incidents = _csv_rows(payloads[SOURCE_FILES[1]], SOURCE_FILES[1])
    incident_by_id, source_to_incident, revision_ids = {}, {}, set()
    revision_source_links, inventory, documented_deaths = 0, [], 0

    for index, incident in enumerate(incidents):
        if not isinstance(incident, dict):
            raise PreflightError(f"Incident row {index} is not an object")
        iid = incident.get("incident_id")
        if not isinstance(iid, str) or not iid or iid in incident_by_id:
            raise PreflightError(f"Missing or duplicate incident_id at row {index}: {iid!r}")
        deaths = _int_value(incident.get("documented_deaths"), f"{iid}.documented_deaths")
        documented_deaths += deaths
        sources, revisions = incident.get("sources") or [], incident.get("revision_history") or []
        local_sources, local_revisions = [], []
        for source in sources:
            sid = source.get("source_id") if isinstance(source, dict) else None
            if not isinstance(sid, str) or not sid or sid in source_to_incident:
                raise PreflightError(f"Missing or duplicate source_id in {iid}: {sid!r}")
            source_to_incident[sid] = iid
            local_sources.append(sid)
        local_source_set = set(local_sources)
        for revision in revisions:
            rid = revision.get("revision_id") if isinstance(revision, dict) else None
            if not isinstance(rid, str) or not rid or rid in revision_ids:
                raise PreflightError(f"Missing or duplicate revision_id in {iid}: {rid!r}")
            revision_ids.add(rid)
            local_revisions.append(rid)
            refs = revision.get("source_ids") or []
            if not isinstance(refs, list):
                raise PreflightError(f"{rid}.source_ids must be an array")
            revision_source_links += len(refs)
            dangling = [sid for sid in refs if sid not in local_source_set]
            if dangling:
                raise PreflightError(f"Revision {rid} has unresolved incident-local source refs: {dangling}")
        incident_by_id[iid] = incident
        inventory.append({
            "legacy_incident_id": iid,
            "record_canonical_sha256": _canonical_digest(incident),
            "documented_deaths_D": deaths,
            "source_ids": sorted(local_sources),
            "revision_ids": sorted(local_revisions),
            "scope_classification_legacy": incident.get("scope_classification"),
            "source_record_count": len(local_sources),
            "revision_record_count": len(local_revisions),
        })

    csv_by_id, csv_deaths = {}, 0
    for row in csv_incidents:
        iid = row.get("incident_id", "")
        if not iid or iid in csv_by_id:
            raise PreflightError(f"Missing or duplicate CSV incident_id: {iid!r}")
        try:
            deaths = int(row.get("documented_deaths", ""))
        except (TypeError, ValueError) as exc:
            raise PreflightError(f"Invalid CSV documented_deaths for {iid}") from exc
        if deaths < 0:
            raise PreflightError(f"Negative CSV documented_deaths for {iid}")
        csv_deaths += deaths
        csv_by_id[iid] = row
    if set(incident_by_id) != set(csv_by_id):
        raise PreflightError("JSON/CSV incident identity sets differ")
    for iid, incident in incident_by_id.items():
        if int(csv_by_id[iid]["documented_deaths"]) != incident["documented_deaths"]:
            raise PreflightError(f"JSON/CSV D mismatch for {iid}")

    audit_rows = {key: _csv_rows(payloads[path], path)
        for key, path in CSV_EXPECTATION_PATHS.items()}
    p_bridge_rows = audit_rows["p_609_616_rows"]
    p_included_delta, disputed_exclusion = 0, False
    for row in p_bridge_rows:
        if str(row.get("public_minimum_included", "")).lower() == "true":
            try:
                p_included_delta += int(row.get("component_deaths", ""))
            except (TypeError, ValueError) as exc:
                raise PreflightError("P609→P616 row has invalid component_deaths") from exc
        marker = (row.get("decision", "") + " " + row.get("notes", "")).lower()
        if "excluded_pending_corroboration" in marker and "third" in marker:
            if str(row.get("public_minimum_included", "")).lower() != "false":
                raise PreflightError("Disputed third Sloviansk worker must remain excluded from P")
            if int(row.get("component_deaths", "0")) != 1:
                raise PreflightError("Disputed Sloviansk row must remain a separate one-death excluded claim")
            disputed_exclusion = True

    review_rows = audit_rows["revision_status_rows"]
    classification_rows = audit_rows["revision_classification_rows"]
    event_date_rows = audit_rows["event_date_rows"]
    gap_rows = audit_rows["revision_gap_rows"]
    proposal_rows = audit_rows["revision_disposition_proposal_rows"]
    source_revision_positions = {
        revision["revision_id"]: position
        for incident in incidents
        for position, revision in enumerate(incident.get("revision_history") or [])
        if isinstance(revision, dict) and isinstance(revision.get("revision_id"), str)
    }
    source_revision_id_set = set(source_revision_positions)
    review_ids = {row.get("revision_id") for row in review_rows}
    classification_ids = {row.get("revision_id") for row in classification_rows}
    event_ids = {row.get("revision_id") for row in event_date_rows}
    gap_ids = {row.get("revision_id") for row in gap_rows}
    proposal_ids = {row.get("revision_id") for row in proposal_rows}
    review_initial = {row.get("revision_id") for row in review_rows if row.get("revision_index") == "0"}
    review_later = review_ids - review_initial
    gap_initial = {row.get("revision_id") for row in gap_rows if row.get("revision_index") == "0"}
    gap_later = gap_ids - gap_initial
    source_initial = {rid for rid, position in source_revision_positions.items() if position == 0}
    source_later = source_revision_id_set - source_initial
    revision_sets_disjoint = not (review_ids & event_ids or review_ids & gap_ids or event_ids & gap_ids)
    revision_sets_exhaustive = (review_ids | event_ids | gap_ids) == source_revision_id_set
    source_initial_covered = (review_initial | gap_initial) == source_initial
    source_later_covered = (review_later | gap_later | event_ids) == source_later
    revision_population_ok = all((
        len(source_revision_id_set) == expected["revision_count"],
        len(review_ids) == expected["revision_status_rows"],
        len(classification_ids) == expected["revision_classification_rows"],
        classification_ids == review_ids,
        len(review_initial) == expected["initial_record_crosswalk_rows"],
        len(review_later) == expected["revision_status_rows"] - expected["initial_record_crosswalk_rows"],
        len(gap_ids) == expected["revision_gap_rows"],
        len(gap_initial) == expected["residual_initial_rows"],
        len(gap_later) == expected["residual_later_rows"],
        len(event_ids) == expected["event_date_rows"],
        len(proposal_ids) == expected["revision_disposition_proposal_rows"],
        revision_sets_disjoint, revision_sets_exhaustive,
        source_initial_covered, source_later_covered,
    ))
    proposal_status = _residual_revision_proposal_status(proposal_rows, gap_ids)
    proposal_ids_match_gap_register = proposal_status["all_ids_match_gap_register"]
    proposal_review_register_approved = proposal_status["review_register_approved_only"]
    source_register_states_unchanged = proposal_status["source_register_states_unchanged"]
    proposal_evidence_review_consistent = proposal_status["evidence_review_status_consistent"]
    proposal_status_ok = all(proposal_status.values())
    initial_through_609 = [
        row for row in proposal_rows if row.get("revision_index") == "0"
        and row.get("P_membership_disposition") == "ALREADY_REPRESENTED_THROUGH_P609"
    ]
    initial_bridge = [
        row for row in proposal_rows if row.get("revision_index") == "0"
        and row.get("P_membership_disposition") == "ACCEPTED_IN_P609_TO_P616_BRIDGE"
    ]
    later_proposal = [row for row in proposal_rows if row.get("revision_index") != "0"]
    proposal_bridge_map = {
        row.get("incident_id"): int(row.get("P_increment_quantity", "")) for row in initial_bridge
    }
    accepted_bridge_map = {
        row.get("incident_id"): int(row.get("component_deaths", ""))
        for row in p_bridge_rows
        if str(row.get("public_minimum_included", "")).lower() == "true"
        and str(row.get("decision", "")).lower().startswith("accepted")
    }
    # Accepted and excluded components may share one incident_id; for example,
    # two utility workers are accepted while a disputed third worker is excluded.
    # Only included rows enter accepted_bridge_map. The separate disputed_exclusion
    # check above validates the excluded component; incident-level set disjointness
    # would incorrectly reject this valid mixed-component incident.
    p_membership_ok = (
        not proposal_rows or (
            len(initial_through_609) == 37 and len(initial_bridge) == 5
            and sum(proposal_bridge_map.values()) == 7 and len(later_proposal) == 6
            and sum(int(row.get("P_increment_quantity", "")) for row in later_proposal) == 7
            and proposal_bridge_map == accepted_bridge_map
        )
    )

    field_families = {
        "incident": [(row["incident_id"], row) for row in incidents],
        "source": [
            (source["source_id"], source)
            for incident in incidents for source in (incident.get("sources") or [])
        ],
        "revision": [
            (revision["revision_id"], revision)
            for incident in incidents for revision in (incident.get("revision_history") or [])
        ],
    }
    field_inventory = _field_inventory(field_families)

    actual = {
        "incident_count": len(incidents), "documented_deaths": documented_deaths,
        "source_count": len(source_to_incident), "revision_count": len(revision_ids),
        "revision_source_links": revision_source_links,
        **{key: len(rows) for key, rows in audit_rows.items()},
        "csv_incident_count": len(csv_incidents), "csv_documented_deaths": csv_deaths,
        "p_609_616_included_delta": p_included_delta,
        "residual_initial_rows": len(gap_initial),
        "residual_later_rows": len(gap_later),
    }
    checks = []
    for key, wanted in expected.items():
        got = actual.get(key)
        checks.append({"check_id": f"PINNED_SOURCE_{key.upper()}",
            "expected": wanted, "actual": got, "result": "PASS" if got == wanted else "FAIL"})
    parity = len(incidents) == len(csv_incidents) and documented_deaths == csv_deaths
    checks.append({"check_id": "JSON_CSV_D_RECONCILIATION",
        "expected": {"incident_count": len(incidents), "D": documented_deaths},
        "actual": {"incident_count": len(csv_incidents), "D": csv_deaths},
        "result": "PASS" if parity else "FAIL"})
    checks.append({"check_id": "P_DISPUTED_SLOVIANSK_THIRD_EXCLUDED",
        "expected": True, "actual": disputed_exclusion,
        "result": "PASS" if disputed_exclusion else "FAIL"})
    revision_population_expected = {
        "source_total": expected["revision_count"],
        "initial": expected["initial_record_crosswalk_rows"] + expected["residual_initial_rows"],
        "later_non_date": expected["revision_status_rows"] - expected["initial_record_crosswalk_rows"] + expected["residual_later_rows"],
        "event_date": expected["event_date_rows"],
        "review_status_register": expected["revision_status_rows"],
        "residual_gap_register": expected["revision_gap_rows"],
    }
    revision_population_actual = {
        "source_total": len(source_revision_id_set),
        "initial": len(review_initial) + len(gap_initial),
        "later_non_date": len(review_later) + len(gap_later),
        "event_date": len(event_ids),
        "review_status_register": len(review_ids),
        "residual_gap_register": len(gap_ids),
    }
    checks.append({"check_id": "PINNED_SOURCE_REVISION_POPULATION_RECONCILIATION",
        "expected": revision_population_expected, "actual": revision_population_actual,
        "result": "PASS" if revision_population_ok else "FAIL"})
    checks.append({"check_id": "RESIDUAL_REVISION_APPROVAL_PRESERVES_CANONICAL_SOURCE_STATUS",
        "expected": {"proposal_rows": expected["revision_disposition_proposal_rows"],
                     "all_ids_match_gap_register": True,
                     "review_register_approved_only": True,
                     "source_register_states_unchanged": True,
                     "evidence_review_status_consistent": True},
        "actual": {"proposal_rows": len(proposal_rows),
                   "all_ids_match_gap_register": proposal_ids_match_gap_register,
                   "review_register_approved_only": proposal_review_register_approved,
                   "source_register_states_unchanged": source_register_states_unchanged,
                   "evidence_review_status_consistent": proposal_evidence_review_consistent},
        "result": "PASS" if proposal_status_ok else "FAIL"})
    checks.append({"check_id": "FIRST_HISTORY_P_MEMBERSHIP_CROSSWALK",
        "expected": {"through_P609": 37 if proposal_rows else 0,
                     "P609_to_P616_bridge_identities": 5 if proposal_rows else 0,
                     "bridge_delta": 7 if proposal_rows else 0,
                     "six_later_historical_increments": 7 if proposal_rows else 0},
        "actual": {"through_P609": len(initial_through_609),
                   "P609_to_P616_bridge_identities": len(initial_bridge),
                   "bridge_delta": sum(proposal_bridge_map.values()),
                   "six_later_historical_increments": sum(
                       int(row.get("P_increment_quantity", "")) for row in later_proposal
                   )},
        "result": "PASS" if p_membership_ok else "FAIL"})
    registry = json.loads(payloads[AUDIT_FILES[10]].decode("utf-8"))
    schema_status = registry.get("status", "UNKNOWN")
    checks.append({"check_id": "V2_SCHEMA_REGISTRY_IS_FROZEN",
        "expected": "FROZEN", "actual": schema_status,
        "result": "PASS" if schema_status == "FROZEN" else "FAIL"})
    after_status = _git(root, "status", "--porcelain").decode("utf-8")
    checks.append({"check_id": "WORKING_TREE_NONMUTATION",
        "expected": before_status, "actual": after_status,
        "result": "PASS" if before_status == after_status else "FAIL"})

    failures = [c for c in checks if c["result"] != "PASS"]
    summary = {
        "preflight_schema_version": "0.1.0-proposed",
        "run_type": "read_only_source_preservation_preflight",
        "status": "PASS" if not failures else "FAIL",
        "source_commit": source_commit, "audit_commit": audit_commit,
        "source_snapshot": {"incident_count": len(incidents),
            "documented_deaths_D": documented_deaths, "source_count": len(source_to_incident),
            "revision_count": len(revision_ids), "revision_source_links": revision_source_links},
        "csv_reconciliation": {"incident_count": len(csv_incidents),
            "documented_deaths_D": csv_deaths, "identity_and_D_match_json": parity},
        "P": {"last_fully_crosswalked_checkpoint": 609, "published_current_claim": 616,
            "published_as_of_date": "2026-12-21", "itemized_609_to_616_delta": p_included_delta,
            "cumulative_historical_reconciliation": "PARTIAL",
            "disputed_third_sloviansk_worker_included": False},
        "A": {"status": "NOT_COMPUTED", "value": None},
        "schema_state": {"registry_version": registry.get("registry_version"),
            "registry_status": schema_status, "migration_transform_authorized_by_this_tool": False},
        "execution_environment": {
            "python_version": sys.version,
            "python_implementation": sys.implementation.name,
            "platform": sys.platform,
            "preflight_dependency_profile": "Python standard library only",
        },
        "revision_population": {
            **revision_population_actual,
            "review_status_register_disjoint": not (review_ids & event_ids or review_ids & gap_ids),
            "residual_gap_register_disjoint": not (event_ids & gap_ids),
            "all_source_revision_ids_reconciled": revision_sets_exhaustive,
        },
        "residual_revision_proposal": {
            "proposal_rows": len(proposal_rows),
            "all_ids_match_gap_register": proposal_ids_match_gap_register,
            "review_register_approved_only": proposal_review_register_approved,
            "source_register_states_unchanged": source_register_states_unchanged,
            "evidence_review_status_consistent": proposal_evidence_review_consistent,
            "initial_through_P609": len(initial_through_609),
            "initial_in_P609_to_P616_bridge": len(initial_bridge),
            "P609_to_P616_bridge_delta": sum(proposal_bridge_map.values()),
            "six_later_historical_P_increment": sum(
                int(row.get("P_increment_quantity", "")) for row in later_proposal
            ),
        },
        "audit_row_counts": {key: len(rows) for key, rows in audit_rows.items()},
        "pins": pins, "checks": checks, "blocking_failures": failures,
        "explicit_non_actions": [
            "No v2 record transformation was performed.",
            "No candidate v2 ledger was created.",
            "No canonical source, production ledger, public page, or D/A/P value was changed.",
            "No A value was inferred or calculated.",
            "No unresolved P membership or attribution was changed.",
            "The approved schema registry was verified as FROZEN; this preflight does not authorize schema changes or target transformations.",
        ],
    }
    out.mkdir(parents=True, exist_ok=True)
    manifest = {"manifest_schema_version": "0.1.0-proposed",
        "source_commit": source_commit, "audit_commit": audit_commit,
        "record_count": len(inventory),
        "records": sorted(inventory, key=lambda row: row["legacy_incident_id"]),
        "source_count": len(source_to_incident), "revision_count": len(revision_ids),
        "revision_source_links": revision_source_links}
    (out / "preflight-summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    (out / "record-preservation-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    field_inventory["source_commit"] = source_commit
    field_inventory["source_file"] = SOURCE_FILES[0]
    field_inventory["inventory_note"] = (
        "Field census only: values are not copied. Exact source bytes remain pinned by the source file digest. "
        "field_path_pattern is an aggregate pattern, not a resolvable JSON Pointer. "
        "field_occurrences contains record-relative RFC 6901 pointers."
    )
    (out / "legacy-field-inventory.json").write_text(
        json.dumps(field_inventory, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    md = [
        "# P1 v2 read-only source preflight", "",
        f"- Status: **{summary['status']}**",
        f"- Source commit: {source_commit}", f"- Audit commit: {audit_commit}",
        f"- Incidents: {len(incidents)}", f"- D: {documented_deaths}",
        f"- Sources: {len(source_to_incident)}", f"- Revisions: {len(revision_ids)}",
        f"- Revision-to-source links: {revision_source_links}",
        f"- Revision population: {revision_population_actual['initial']} initial; {revision_population_actual['later_non_date']} later non-date; {revision_population_actual['event_date']} separate event-date corrections; {revision_population_actual['source_total']} total",
        f"- Residual revisions: {len(gap_ids)} gap rows and {len(proposal_ids)} proposed dispositions; source statuses unchanged",
        "- A: NOT_COMPUTED",
        "- P: published claim 616 through 21 Dec; last fully crosswalked 609; cumulative history PARTIAL",
        "- Transformation: NOT_RUN", "", "## Checks", "",
    ]
    md += [f"- {c['result']} — {c['check_id']}: {c['actual']}" for c in checks]
    md += ["", "This is a read-only source preservation preflight, not a v2 migration or certification."]
    (out / "preflight-summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return summary

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--source-commit", default=DEFAULT_SOURCE_COMMIT)
    parser.add_argument("--audit-commit", required=True)
    parser.add_argument("--output-dir", required=True)
    args = parser.parse_args()
    try:
        summary = run_preflight(args.repo_root, args.source_commit, args.audit_commit, args.output_dir)
    except (PreflightError, OSError, json.JSONDecodeError) as exc:
        print(f"PRE-FLIGHT ERROR: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"status": summary["status"], "source_commit": summary["source_commit"],
        "audit_commit": summary["audit_commit"],
        "incident_count": summary["source_snapshot"]["incident_count"],
        "D": summary["source_snapshot"]["documented_deaths_D"],
        "A": summary["A"]["status"], "P": summary["P"],
        "revision_population": summary["revision_population"],
        "residual_revision_proposal": summary["residual_revision_proposal"],
        "checks_passed": sum(c["result"] == "PASS" for c in summary["checks"]),
        "checks_failed": len(summary["blocking_failures"]),
        "failed_checks": summary["blocking_failures"]}, ensure_ascii=False, sort_keys=True))
    return 0 if summary["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
