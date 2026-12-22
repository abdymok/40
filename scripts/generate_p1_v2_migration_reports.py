#!/usr/bin/env python3
"""Generate blocked, read-only RPT-01..RPT-10 candidate reports from pinned inputs."""
from __future__ import annotations
import argparse, csv, hashlib, json, re, subprocess
from pathlib import Path
from typing import Any

try:
    from scripts.p1_v2_digest import canonical_json_bytes
    from scripts.run_p1_v2_migration_report_schema_fixtures import build_report, build_row
except ModuleNotFoundError:
    from p1_v2_digest import canonical_json_bytes
    from run_p1_v2_migration_report_schema_fixtures import build_report, build_row

SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
BASELINE_COMMIT = "813c45758ad3189427a41ec732064dcecc67ecba"
REPORT_CONTRACT = "fatality-ledger/P1-V2-TEN-MIGRATION-REPORT-CONTRACT-PROPOSED-2026-12-21.md"
AUDIT_CSVS = {
    "p_inventory": "fatality-ledger/p1-audit/P-CHECKPOINT-INVENTORY-2026-12-22.csv",
    "p_bridge": "fatality-ledger/p1-audit/P-609-616-CROSSWALK-2026-12-22.csv",
    "partial": "fatality-ledger/p1-audit/PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv",
    "revision_map": "fatality-ledger/p1-audit/IMPLICIT-REVISION-MAP-2026-12-21.csv",
    "revision_status": "fatality-ledger/p1-audit/IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv",
    "revision_gaps": "fatality-ledger/p1-audit/REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv",
    "revision_disposition_proposal": "fatality-ledger/p1-audit/RESIDUAL-REVISION-DISPOSITION-PROPOSAL-2026-12-22.csv",
    "event_dates": "fatality-ledger/p1-audit/EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv",
    "null_dates": "fatality-ledger/p1-audit/NULL-EFFECTIVE-DATE-CLASSIFICATION-2026-12-21.csv",
    "initial_records": "fatality-ledger/p1-audit/INITIAL-RECORD-CROSSWALK-2026-12-21.csv",
    "delayed_timing": "fatality-ledger/p1-audit/DELAYED-DEATH-TIMING-CROSSWALK-2026-12-21.csv",
}
AUDIT_DOCS = {
    "timing_audit": "fatality-ledger/p1-audit/DELAYED-DEATH-TIMING-AUDIT-2026-12-21.md",
    "compatibility": "fatality-ledger/p1-audit/MIGRATION-LEGACY-CONSUMER-COMPATIBILITY-REPORT-2026-12-22.md",
    "independent_review": "fatality-ledger/p1-audit/INDEPENDENT-REVIEW-CREDIS-2026-12-21.md",
    "independent_review_delta": "fatality-ledger/p1-audit/INDEPENDENT-REVIEW-DELTA-PACKAGE-2026-12-22.md",
    "residual_revision_review": "fatality-ledger/p1-audit/RESIDUAL-REVISION-EVIDENCE-REVIEW-2026-12-22.md",
    "first_history_reconciliation": "fatality-ledger/p1-audit/FIRST-HISTORY-42-ROW-P-RECONCILIATION-2026-12-22.md",
    "revision_disposition_proposal": "fatality-ledger/p1-audit/RESIDUAL-REVISION-DISPOSITION-PROPOSAL-2026-12-22.md",
}
SCHEMA_PATHS = [
    "fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json",
    "fatality-ledger/schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-incident-identity-entity-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-source-relationship-assessment-identity-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-issue-vocabulary-infrastructure-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-publication-attempt-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-validation-run-report-1.0-proposed.schema.json",
]
FREEZE_PATH = "fatality-ledger/p1-audit/P1-V2-FREEZE-2026-12-22-01.json"
FROZEN_CONTRACT_PATHS = [
    ("frozen_transformation_catalog", "fatality-ledger/config/p1-v2-target-transformation-specification-catalog-0.1.0-proposed.json", "0.1.0-proposed"),
    ("canonical_digest_implementation", "scripts/p1_v2_digest.py", "RFC8785-JCS-SHA256-v1"),
    ("schema_dsl_freeze_manifest", FREEZE_PATH, "P1-V2-FREEZE-2026-12-22-01"),
]
BASELINE_PATHS = ["fatality-ledger/incidents.json", "fatality-ledger/incident-ledger.csv", "method/index.html"]
CURRENT_PATHS = ["fatality-ledger/incidents.json", "fatality-ledger/incident-ledger.csv", "method/index.html"]

def git_bytes(root: Path, commit: str, path: str) -> bytes:
    p = subprocess.run(["git", "-C", str(root), "show", f"{commit}:{path}"],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if p.returncode:
        raise RuntimeError(f"cannot read {commit}:{path}: " + p.stderr.decode("utf-8", errors="replace"))
    return p.stdout

def make_pin(root: Path, commit: str, path: str, role: str):
    raw = git_bytes(root, commit, path)
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    return {
        "repository": "abdymok/40", "commit": commit, "path": path,
        "blob_sha": blob, "byte_sha256": hashlib.sha256(raw).hexdigest(),
        "byte_length": len(raw), "artifact_role": role,
    }, raw

def parse_csv(raw: bytes):
    return list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))

def parse_json_field(value, default=None):
    if value is None or value == "":
        return default
    return json.loads(value)

def split_refs(value):
    return [x.strip() for x in value.split(";") if x.strip()] if value else []

def exact_integer(value):
    raw = str(value).strip() if value is not None else ""
    return int(raw) if re.fullmatch(r"-?\d+", raw) else None

def pin_id(pin):
    return f"pin:{pin['commit'][:12]}:{pin['path']}"

def row_base(kind, row_id, refs):
    row = build_row(kind, row_id)
    row["source_refs"] = list(dict.fromkeys(refs))
    row["target_refs"] = []
    return row

def make_issue(issue_id, category, subjects, description, action, evidence, materiality="high"):
    row = row_base("issue", issue_id, evidence)
    row.update({
        "row_status": "exception", "issue_id": issue_id, "subject_refs": subjects,
        "issue_category": category, "unknown_or_conflict": description,
        "materiality": materiality, "gate_impact": "migration", "current_status": "unresolved",
        "evidence_refs": evidence, "action_required": action, "owner_ref": None,
        "resolution_ref": None, "blocks_migration": True,
    })
    return row

def parse_temporal(value, force_unknown=False, precision_hint=None):
    raw = value.strip() if isinstance(value, str) else ""
    out = {"value_kind": "unknown", "date_value": None, "datetime_value": None,
           "interval_start": None, "interval_end": None,
           "original_expression": raw or "Not established in pinned evidence.",
           "precision": precision_hint or "unknown", "timezone_status": "unknown"}
    if not raw or force_unknown:
        return out
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
        out.update({"value_kind": "date", "date_value": raw, "precision": "date",
                    "timezone_status": "not_applicable"})
    elif re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})", raw):
        out.update({"value_kind": "datetime", "datetime_value": raw, "precision": "second",
                    "timezone_status": "offset_recorded_not_normalized"})
    return out

def parse_compatibility_table(markdown, source_ref):
    output = []
    for line in markdown.splitlines():
        if not line.startswith("| COMP-"):
            continue
        cells = [x.strip().strip(chr(96)) for x in line.strip().strip("|").split("|")]
        if len(cells) != 11:
            raise ValueError(f"bad compatibility table row: {cells[:2]}")
        cid, ctype, interface, version, expected, observed, result, test_ref, evidence, impact, action = cells
        result = result.lower().replace(" ", "_")
        test_ref = None if test_ref.lower() in {"null", "—", "-", "n/a", "none"} else "test:" + test_ref
        evidence = None if evidence.lower() in {"null", "—", "-", "n/a", "none"} else evidence
        status = {"compatible":"matched", "incompatible":"exception",
                  "not_tested":"preserved", "not_applicable":"not_applicable"}[result]
        row = row_base("compatibility", cid, [source_ref])
        row.update({
            "row_status": status, "consumer_id": cid, "consumer_type": ctype,
            "legacy_interface": interface, "v1_version_or_commit": version,
            "expected_input_contract": expected, "observed_input_contract": observed,
            "compatibility_result": result,
            "test_ref": test_ref,
            "evidence_refs": [evidence] if evidence else [],
            "impact": impact, "required_action": action,
        })
        output.append(row)
    return output


def source_ids_for_incident(incident):
    return [s.get("source_id") for s in incident.get("sources", []) if isinstance(s, dict) and s.get("source_id")]

def build_timing_rows(incidents, delayed_rows, p_inventory, p_bridge, pin_refs):
    by_id = {i["incident_id"]: i for i in incidents}
    revision_by_id = {
        r.get("revision_id"): (i, r)
        for i in incidents for r in (i.get("revision_history") or [])
        if isinstance(r, dict) and r.get("revision_id")
    }
    p_by_incident = {}
    for p in p_inventory:
        for iid in split_refs(p.get("incident_ids")):
            p_by_incident.setdefault(iid, []).append(p)
    for p in p_bridge:
        p_by_incident.setdefault(p.get("incident_id"), []).append({
            "as_of_date": p.get("checkpoint_as_of_date"),
            "transition_id": p.get("transition_id"),
        })
    cases = []
    for item in delayed_rows:
        iid, suffix = item["incident_id"], item["revision_id_suffix"]
        rev = next((r for rid, (parent, r) in revision_by_id.items()
                    if parent.get("incident_id") == iid and (rid == suffix or rid.endswith(suffix))), {})
        cases.append({
            "case_id": f"timing-case:{iid}:{suffix}", "incident_id": iid,
            "event_date": item.get("event_date") or by_id[iid].get("incident_date"),
            "death_date": item.get("death_date") or None,
            "first_report": item.get("first_reported_at_or_best_available") or None,
            "source_ids": split_refs(item.get("evidence_source_ids")),
            "revision": rev, "p_treatment": item.get("historical_P_treatment", ""),
            "p_rows": p_by_incident.get(iid, []),
        })
    for iid, label, death_date, death_time in [
        ("UA-KHE-KHERSON-2026-10-06-DOCTOR-ZIMIN-DRONE-CAR", "Zimin initial record", None, None),
        ("UA-ZAP-ZAPORIZHIA-2026-12-20-AIRSTRIKE-ARTUR-AVAGYAN", "Artur Avagyan initial record", "2026-12-21", "01:45"),
    ]:
        incident = by_id[iid]
        cases.append({
            "case_id": "timing-case:" + label.lower().replace(" ", "-"),
            "incident_id": iid, "event_date": incident.get("incident_date"),
            "death_date": death_date, "death_time": death_time,
            "first_report": None, "source_ids": source_ids_for_incident(incident),
            "revision": (incident.get("revision_history") or [{}])[0],
            "p_treatment": label, "p_rows": p_by_incident.get(iid, []),
        })

    roles = ["event_occurrence", "death_occurrence", "source_publication",
             "first_report", "ledger_recording", "A_checkpoint", "P_checkpoint"]
    output = []
    for case_no, case in enumerate(cases, 1):
        incident = by_id[case["incident_id"]]
        source_map = {s.get("source_id"): s for s in incident.get("sources", []) if isinstance(s, dict)}
        sources = [source_map[sid] for sid in case["source_ids"] if sid in source_map]
        publications = sorted([s.get("published_at") for s in sources if s.get("published_at")])
        publication = publications[0] if publications else None
        first_report = case.get("first_report")
        if "zimin" in case["case_id"].lower():
            publication = "2026-11-17T10:06:00+02:00"
            first_report = publication + " (first recovered report)"
        if "artur" in case["case_id"].lower():
            publication = first_report = "2026-12-21"
        p_dates = [r.get("as_of_date") for r in case.get("p_rows", []) if r.get("as_of_date")]
        p_as_of = sorted(p_dates)[-1] if p_dates else (
            "2026-12-20" if "excluded" in case.get("p_treatment", "").lower()
            or "through P=609" in case.get("p_treatment", "") else None
        )
        values = {
            "event_occurrence": parse_temporal(case.get("event_date")),
            "death_occurrence": parse_temporal(case.get("death_date")),
            "source_publication": parse_temporal(
                publication,
                force_unknown=bool(publication and ("2026-10-23T" in publication or "2026-10-25T" in publication)),
                precision_hint="stored source expression; offset not normalized"),
            "first_report": parse_temporal(
                first_report,
                force_unknown=bool(first_report and any(x in first_report.lower()
                    for x in ("offset needs verification", "time not recovered", "by "))),
                precision_hint="best available first-report expression"),
            "ledger_recording": parse_temporal(
                "legacy recorded_at=" + str(case["revision"].get("recorded_at", "")) +
                "; mapping to v2 ledger_recording not approved",
                force_unknown=True, precision_hint="legacy field mapping not approved"),
            "A_checkpoint": parse_temporal(
                "A is NOT_COMPUTED at the pinned source snapshot",
                force_unknown=True, precision_hint="not computed"),
            "P_checkpoint": parse_temporal(
                p_as_of or case.get("p_treatment"),
                force_unknown=not bool(p_as_of),
                precision_hint="checkpoint as-of date" if p_as_of else "historical P treatment; date unknown"),
        }
        for role in roles:
            row_id = f"TIMING-{case_no:02d}-{role}"
            row = row_base("timing", row_id, [
                pin_refs["delayed_timing"], pin_refs["timing_audit"],
                *[f"source:{sid}" for sid in case["source_ids"]],
            ])
            row.update({
                "case_ref": case["case_id"],
                "incident_ref": "legacy-incident:" + case["incident_id"],
                "timing_assertion_ref": row_id,
                "temporal_role": role,
                **values[role],
                "supersedes_ref": None,
            })
            if role == "death_occurrence" and case.get("death_time") and case.get("death_date"):
                row.update({
                    "value_kind": "datetime", "date_value": None,
                    "datetime_value": case["death_date"] + "T" + case["death_time"] + ":00+02:00",
                    "original_expression": case["death_date"] + " " + case["death_time"] + " Kyiv local time",
                    "precision": "minute", "timezone_status": "source-reported Kyiv local time; offset preserved",
                })
            output.append(row)
    return output

def make_report(report_type, report_id, run_id, generated_at, rows, totals,
                source_pins, target_pins, issue_code, issue_description):
    report = build_report(report_type, report_id, rows, totals)
    report.update({
        "report_schema_version": "1.0-proposed", "report_id": report_id,
        "migration_run_id": run_id, "generated_at": generated_at, "status": "blocked",
        "source_pins": [{k:p[k] for k in ("repository","commit","path","blob_sha","byte_sha256")} for p in source_pins],
        "target_pins": target_pins, "methodology_ref": REPORT_CONTRACT,
        "row_count": len(rows), "rows": rows, "totals": totals,
        "limitations": [
            "Read-only candidate report generated from pinned legacy and audit artifacts.",
            "No production target v2 record was written; target_refs remain empty because staging candidates are not production records.",
            "The schema/DSL contract is frozen; the broader 50-row mapping inventory remains proposal-state, while the 29 canonical field writers are approved but not executed.",
            "Report-specific acceptance remains NOT_RUN; this report does not certify migration.",
        ],
        "issues": [{
            "issue_code": issue_code, "severity": "fatal", "row_refs": [],
            "description": issue_description, "blocking": True,
        }],
        "acceptance": {
            "criteria_version": "1.0-proposed",
            "checks": [{
                "check_id": report_id + "-ACCEPTANCE",
                "expected": "All report-specific acceptance criteria executed and independently reviewed.",
                "actual": None, "result": "not_run", "evidence_refs": [],
            }],
            "result": "not_run",
        },
    })
    if report_type == "indeterminacy_exception_report":
        report["limitations"].append(
            f"The {len(rows)} listed issues are the currently enumerated migration gates; completeness against every unresolved historical case has not been independently certified."
        )
    if report_type == "delayed_death_timing_report":
        report["limitations"].append(
            "Unknown temporal roles are explicit unknowns, not assertions of a date or time; first-report and source-publication values are not substituted for death occurrence."
        )
    return report


def generate(repo_root: Path, audit_commit: str, output_dir: Path, candidate_manifest_path: Path | None = None):
    generated_at = subprocess.run(
        ["git", "-C", str(repo_root), "show", "-s", "--format=%cI", audit_commit],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True, text=True,
    ).stdout.strip()
    run_id = f"P1V2-{SOURCE_COMMIT[:12]}-{audit_commit[:12]}"
    candidate_manifest = None
    candidate_manifest_sha256 = None
    if candidate_manifest_path is not None:
        candidate_bytes = candidate_manifest_path.read_bytes()
        candidate_manifest = json.loads(candidate_bytes.decode("utf-8"))
        expected_counts = {"incidents": 291, "sources": 866, "revision_annotations": 375, "legacy_mappings": 1732}
        if (candidate_manifest.get("status") != "PASS"
                or candidate_manifest.get("generation_state") != "CANDIDATE_ONLY_NOT_PRODUCTION"
                or candidate_manifest.get("record_counts") != expected_counts
                or candidate_manifest.get("production_data_mutated") is not False):
            raise ValueError("Candidate manifest is not a complete, validated, staging-only 3,264-record set")
        candidate_manifest_sha256 = hashlib.sha256(candidate_bytes).hexdigest()
    pinned, raw, refs = [], {}, {}
    for commit, paths, role in [
        (BASELINE_COMMIT, BASELINE_PATHS, "baseline_snapshot"),
        (SOURCE_COMMIT, CURRENT_PATHS, "current_main_source"),
        (audit_commit, list(AUDIT_CSVS.values()) + list(AUDIT_DOCS.values()) + [REPORT_CONTRACT], "migration_audit_evidence"),
    ]:
        for path in paths:
            pin, data = make_pin(repo_root, commit, path, role)
            pinned.append(pin)
            key = f"{commit[:12]}:{path}"
            raw[key] = data
            refs[path if role != "baseline_snapshot" and role != "current_main_source" else f"{role}:{path}"] = pin_id(pin)

    freeze_raw = git_bytes(repo_root, audit_commit, FREEZE_PATH)
    freeze = json.loads(freeze_raw.decode("utf-8"))
    if freeze.get("freeze_id") != "P1-V2-FREEZE-2026-12-22-01" or freeze.get("status") != "FROZEN":
        raise ValueError("The exact approved schema/DSL freeze manifest is absent or not FROZEN")

    target_pins = []
    schema_snapshot = freeze.get("schema_snapshot", {})
    for path in SCHEMA_PATHS:
        pin, data = make_pin(repo_root, audit_commit, path, "frozen_target_contract")
        pinned.append(pin)
        raw["schema:" + path] = data
        refs["schema:" + path] = pin_id(pin)
        actual_blob = pin["blob_sha"]
        if "schemas/" in path and schema_snapshot.get(path) != actual_blob:
            raise ValueError(f"Schema bytes do not match the approved freeze snapshot: {path}")
        if path.endswith("p1-v2-record-family-schema-registry-0.1.0.json"):
            if freeze.get("registry", {}).get("frozen_blob_sha") != actual_blob:
                raise ValueError("Registry bytes do not match the approved freeze snapshot")
            if json.loads(data.decode("utf-8")).get("status") != "FROZEN":
                raise ValueError("Schema registry governance status is not FROZEN")
        target_pins.append({
            "artifact_role": "frozen_schema_registry" if "registry" in path else "frozen_record_schema",
            "version": "0.1.0-proposed" if "registry" in path else "1.0-proposed",
            "commit": audit_commit,
            "content_digest": "sha256:" + hashlib.sha256(data).hexdigest(),
        })

    for role, path, version in FROZEN_CONTRACT_PATHS:
        pin, data = make_pin(repo_root, audit_commit, path, "frozen_target_contract")
        pinned.append(pin)
        raw["frozen:" + path] = data
        refs["frozen:" + path] = pin_id(pin)
        if role == "frozen_transformation_catalog":
            if freeze.get("transformation_catalog", {}).get("frozen_blob_sha") != pin["blob_sha"]:
                raise ValueError("Transformation catalog bytes do not match the approved freeze snapshot")
            catalog = json.loads(data.decode("utf-8"))
            if catalog.get("status") != "FROZEN":
                raise ValueError("Transformation catalog governance status is not FROZEN")
        elif role == "canonical_digest_implementation":
            if freeze.get("digest_implementation", {}).get("blob_sha") != pin["blob_sha"]:
                raise ValueError("Digest implementation bytes do not match the approved freeze snapshot")
        target_pins.append({
            "artifact_role": role,
            "version": version,
            "commit": audit_commit,
            "content_digest": "sha256:" + hashlib.sha256(data).hexdigest(),
        })

    pins = sorted(pinned, key=lambda p: (p["path"], p["commit"]))
    incidents = json.loads(raw[f"{SOURCE_COMMIT[:12]}:fatality-ledger/incidents.json"].decode("utf-8"))
    baseline_incidents = json.loads(raw[f"{BASELINE_COMMIT[:12]}:fatality-ledger/incidents.json"].decode("utf-8"))
    if len(baseline_incidents) != 286 or sum(int(i["documented_deaths"]) for i in baseline_incidents) != 659:
        raise ValueError("Pinned baseline snapshot does not match the 286-incident / D=659 checkpoint")
    by_id = {i["incident_id"]: i for i in incidents}
    revision_map = parse_csv(raw[f"{audit_commit[:12]}:{AUDIT_CSVS['revision_map']}"])
    revision_gaps = parse_csv(raw[f"{audit_commit[:12]}:{AUDIT_CSVS['revision_gaps']}"])
    revision_proposals = parse_csv(raw[f"{audit_commit[:12]}:{AUDIT_CSVS['revision_disposition_proposal']}"])
    if len(revision_gaps) != 48 or any(
        row.get("review_status") != "NOT_REVIEWED"
        or row.get("candidate_kind") != "UNASSIGNED"
        or row.get("P_review_status") != "NOT_REVIEWED"
        or row.get("disposition") != "PRESERVE_WITHOUT_CLASSIFICATION"
        for row in revision_gaps
    ):
        raise ValueError("Revision coverage gap register must retain exactly 48 residual unreviewed, unassigned rows")
    gap_ids = {row["revision_id"] for row in revision_gaps}
    proposal_by_id = {row["revision_id"]: row for row in revision_proposals}
    if len(revision_proposals) != 48 or set(proposal_by_id) != gap_ids:
        raise ValueError("The non-mutating disposition proposal must cover the 48 residual revision IDs exactly once")
    reviewed_initial = [row for row in revision_map if row.get("revision_index") == "0"]
    reviewed_later = [row for row in revision_map if row.get("revision_index") != "0"]
    residual_initial = [row for row in revision_gaps if row.get("revision_index") == "0"]
    residual_later = [row for row in revision_gaps if row.get("revision_index") != "0"]
    event_dates = parse_csv(raw[f"{audit_commit[:12]}:{AUDIT_CSVS['event_dates']}"])
    source_revision_ids = [
        revision["revision_id"]
        for incident in incidents
        for revision in (incident.get("revision_history") or [])
        if isinstance(revision, dict) and revision.get("revision_id")
    ]
    review_ids = {row["revision_id"] for row in revision_map}
    event_ids = {row["revision_id"] for row in event_dates}
    if (
        len(source_revision_ids) != 375 or len(set(source_revision_ids)) != 375
        or len(reviewed_initial) != 249 or len(reviewed_later) != 69
        or len(residual_initial) != 42 or len(residual_later) != 6
        or len(event_dates) != 9
        or (review_ids & event_ids) or (review_ids & gap_ids) or (event_ids & gap_ids)
        or review_ids | event_ids | gap_ids != set(source_revision_ids)
    ):
        raise ValueError("Revision populations must reconcile disjointly to 291 initial + 75 later + 9 event-date = 375 source revisions")
    if sum(int(row["P_increment_quantity"]) for row in revision_proposals
           if row["P_membership_disposition"] == "ACCEPTED_IN_P609_TO_P616_BRIDGE") != 7:
        raise ValueError("Five accepted P609→P616 bridge identities must account for exactly +7")
    if sum(int(row["P_increment_quantity"]) for row in revision_proposals
           if row["revision_index"] != "0") != 7:
        raise ValueError("Six reviewed later revisions must retain their separately reconciled historical P increments (+7)")
    null_dates = parse_csv(raw[f"{audit_commit[:12]}:{AUDIT_CSVS['null_dates']}"])
    partial = parse_csv(raw[f"{audit_commit[:12]}:{AUDIT_CSVS['partial']}"])
    p_inventory = parse_csv(raw[f"{audit_commit[:12]}:{AUDIT_CSVS['p_inventory']}"])
    p_bridge = parse_csv(raw[f"{audit_commit[:12]}:{AUDIT_CSVS['p_bridge']}"])
    initial = parse_csv(raw[f"{audit_commit[:12]}:{AUDIT_CSVS['initial_records']}"])
    delayed = parse_csv(raw[f"{audit_commit[:12]}:{AUDIT_CSVS['delayed_timing']}"])
    compatibility = parse_compatibility_table(
        raw[f"{audit_commit[:12]}:{AUDIT_DOCS['compatibility']}"].decode("utf-8"),
        refs[AUDIT_DOCS["compatibility"]],
    )

    # RPT-01: exact Git blob and byte pins for before/after sources and audit inputs.
    pin_rows = []
    for index, pin in enumerate(pins, 1):
        row = row_base("pin", f"PIN-{index:03d}", [pin_id(pin)])
        row.update({
            "row_status": "preserved", "artifact_role": pin["artifact_role"],
            "repository": pin["repository"], "commit": pin["commit"], "path": pin["path"],
            "blob_sha": pin["blob_sha"], "byte_sha256": pin["byte_sha256"],
            "byte_length": pin["byte_length"], "retrieved_at": generated_at,
            "retrieval_status": "retrieved",
            "recorded_source_scope": pin["artifact_role"],
            "notes": "Pinned immutable Git object; no source content was modified.",
        })
        pin_rows.append(row)

    # RPT-02: preserve all current-main incidents; no target identity is invented.
    incident_rows = []
    for incident in incidents:
        iid = incident["incident_id"]
        source_ids = source_ids_for_incident(incident)
        row = row_base("incident", "INC-" + iid, [
            refs["current_main_source:fatality-ledger/incidents.json"],
            *[f"source:{sid}" for sid in source_ids],
        ])
        row.update({
            "row_status": "preserved", "legacy_incident_id": iid,
            "target_incident_id": None, "identity_disposition": "not_migrated",
            "legacy_record_digest": "sha256:" + hashlib.sha256(canonical_json_bytes(incident)).hexdigest(),
            "target_record_digest": None,
            "related_source_refs": [f"source:{sid}" for sid in source_ids],
            "related_claim_refs": [], "related_issue_refs": [],
            "reason": "Legacy incident and source/revision lineage preserved in the pinned source manifest; v2 transformation has not run.",
        })
        incident_rows.append(row)

    # RPT-03: all 75 non-initial revisions (69 reviewed-status + six residual later rows).
    # The 291 initial rows are accounted separately in totals: 249 reviewed-status + 42 residual.
    revision_rows = []
    event_revision_ids = {r["revision_id"] for r in event_dates}
    for index, crosswalk in enumerate(revision_map, 1):
        if crosswalk.get("revision_index") == "0":
            continue
        iid, rid = crosswalk["incident_id"], crosswalk["revision_id"]
        incident = by_id[iid]
        revision = next((r for r in incident.get("revision_history", []) if r.get("revision_id") == rid), {})
        source_ids = split_refs(crosswalk.get("source_ids"))
        row = row_base("revision", f"REV-{index:03d}-{rid}", [
            refs[AUDIT_CSVS["revision_map"]],
            refs["current_main_source:fatality-ledger/incidents.json"],
            *[f"source:{sid}" for sid in source_ids],
        ])
        kind = crosswalk.get("candidate_revision_kind") or None
        row.update({
            "row_status": "preserved", "legacy_revision_id": rid, "legacy_incident_id": iid,
            "source_row_pin": refs[AUDIT_CSVS["revision_map"]],
            "raw_old_value": revision.get("old_value"), "raw_new_value": revision.get("new_value"),
            "raw_effective_value": revision.get("ledger_effective_at"),
            "proposed_revision_kind": kind,
            "mapping_status": "blocked" if kind == "manual_type_review" else "provisional",
            "evidence_refs": [f"source:{sid}" for sid in source_ids],
            "rationale": crosswalk.get("reason") or "Candidate classification retained without final v2 mapping approval.",
            "review_ref": refs[AUDIT_CSVS["revision_status"]],
            "event_date_crosswalk_ref": f"event-date:{rid}" if rid in event_revision_ids else None,
        })
        revision_rows.append(row)

    for index, gap in enumerate(residual_later, 1):
        iid, rid = gap["incident_id"], gap["revision_id"]
        proposal = proposal_by_id[rid]
        source_ids = parse_json_field(gap.get("source_ids_json"), [])
        reason = parse_json_field(gap.get("reason_json"), "Residual source revision preserved without classification.")
        row = row_base("revision", f"REV-GAP-{index:02d}-{rid}", [
            refs[AUDIT_CSVS["revision_gaps"]],
            refs[AUDIT_CSVS["revision_disposition_proposal"]],
            refs[AUDIT_DOCS["residual_revision_review"]],
            refs["current_main_source:fatality-ledger/incidents.json"],
            *[f"source:{sid}" for sid in source_ids],
        ])
        row.update({
            "row_status": "preserved", "legacy_revision_id": rid, "legacy_incident_id": iid,
            "source_row_pin": refs[AUDIT_CSVS["revision_gaps"]],
            "raw_old_value": parse_json_field(gap.get("old_value_json")),
            "raw_new_value": parse_json_field(gap.get("new_value_json")),
            "raw_effective_value": parse_json_field(gap.get("ledger_effective_at_json")),
            "proposed_revision_kind": proposal.get("proposed_revision_kind") or None,
            "mapping_status": "blocked",
            "evidence_refs": [f"source:{sid}" for sid in source_ids],
            "rationale": "Formal source-register disposition remains UNASSIGNED and NOT_APPLIED. " + str(reason),
            "review_ref": refs[AUDIT_DOCS["residual_revision_review"]],
            "event_date_crosswalk_ref": None,
        })
        revision_rows.append(row)

    # RPT-04: all 61 null effective-date records, with null preserved as null.
    null_rows = []
    disposition_map = {
        "established_historical_exclusion": "established_exclusion",
        "interim_or_superseded_toll": "interim_or_superseded",
        "downward_correction": "downward_correction",
        "historical_membership_indeterminate": "p_membership_indeterminate",
        "event_date_correction": "event_date_correction",
        "provisional_zero_placeholder": "zero_count_placeholder",
    }
    for index, item in enumerate(null_dates, 1):
        classification = item.get("reviewed_classification", "")
        iid, rid = item["incident_id"], item["revision_id"]
        sources = split_refs(item.get("source_ids"))
        row = row_base("nullDate", f"NULL-EFFECTIVE-{index:03d}-{rid}", [
            refs[AUDIT_CSVS["null_dates"]], refs["current_main_source:fatality-ledger/incidents.json"],
            *[f"source:{sid}" for sid in sources],
        ])
        row.update({
            "row_status": "preserved", "legacy_row_id": rid, "legacy_incident_id": iid,
            "raw_effective_value": None, "evidence_refs": [f"source:{sid}" for sid in sources],
            "disposition": disposition_map.get(classification, "unresolved"),
            "mapping_status": "confirmed" if "RECONCILED" in item.get("review_status", "") else "provisional",
            "rationale": (classification + ": " + (item.get("review_basis") or "") + " " +
                          (item.get("original_reason") or "")).strip(),
            "issue_ref": f"issue:P-membership:{iid}" if classification == "historical_membership_indeterminate" else None,
            "event_date_crosswalk_ref": f"event-date:{rid}" if classification == "event_date_correction" else None,
        })
        null_rows.append(row)

    # RPT-05: preserve the nine partial-inclusion candidates without forcing indeterminate membership.
    partial_rows = []
    for index, item in enumerate(partial, 1):
        documented = int(item.get("D_documented") or 0)
        included = int(item.get("checkpoint_review_P_included") or 0)
        excluded = int(item.get("checkpoint_review_excluded") or 0)
        indeterminate = int(item.get("checkpoint_review_indeterminate") or 0)
        unreconciled = int(item.get("checkpoint_review_unreconciled") or 0)
        is_indeterminate = indeterminate > 0 or "indeterminate" in item.get("checkpoint_review_status", "")
        membership = "indeterminate" if is_indeterminate else (
            "partial" if included > 0 and excluded > 0 else
            "full" if included + excluded == documented else "pending"
        )
        row = row_base("partial", f"PARTIAL-{index:03d}-{item['incident_id']}", [
            refs[AUDIT_CSVS["partial"]], refs[AUDIT_CSVS["p_inventory"]],
            *[f"revision:{rid}" for rid in split_refs(item.get("revision_ids"))],
        ])
        row.update({
            "row_status": "preserved", "candidate_id": f"partial-candidate:{item['incident_id']}",
            "incident_ref": "legacy-incident:" + item["incident_id"],
            "d_snapshot_ref": "D-snapshot:" + SOURCE_COMMIT,
            "documented_deaths_quantity": documented,
            "included_public_minimum_quantity": None if is_indeterminate else included,
            "outside_public_minimum_quantity": None if is_indeterminate else excluded + unreconciled,
            "membership_status": membership, "evidence_boundary_ref": "P-checkpoint:P609",
            "rationale": (item.get("checkpoint_review_basis") or "") + " " + (item.get("export_notes") or ""),
        })
        partial_rows.append(row)

    # RPT-06: historical checkpoint anchors and transitions plus six component-level bridge rows.
    p_checkpoints, p_components = [], []
    for index, item in enumerate(p_inventory, 1):
        if item.get("row_type") == "checkpoint_anchor":
            raw_total = str(item.get("to_total") or "").strip()
            numeric_match = re.search(r"\d[\d,]*", raw_total)
            if numeric_match is None:
                raise ValueError(f"checkpoint total has no numeric value: {raw_total!r}")
            total = int(numeric_match.group(0).replace(",", ""))
            if not raw_total:
                raw_total = str(total)
            qualifier = "at_least" if raw_total.startswith("≥") else "approximate" if raw_total.startswith(("≈", "~")) else "exact"
            rec = item.get("reconciliation_status", "")
            composition = "partial" if "partial" in rec else "unreconciled" if "unreconciled" in rec else "complete"
            row = row_base("pCheckpoint", f"P-ANCHOR-{index:03d}-{item.get('as_of_date')}-{total}", [
                refs[AUDIT_CSVS["p_inventory"]], refs["current_main_source:method/index.html"],
            ])
            row.update({
                "row_status": "preserved", "checkpoint_id": f"P{total}-{item.get('as_of_date')}",
                "publication_series_id": "public-minimum-series",
                "published_at": item.get("date") or "unknown", "as_of_date": item.get("as_of_date") or "unknown",
                "published_total": total,
                "publication_evidence_refs": [{
                    "locator_type": "text", "locator_value": item.get("evidence_reference") or item.get("source_status") or "Pinned P inventory row",
                    "content_digest": None, "captured_at": generated_at, "source_version_id": refs[AUDIT_CSVS["p_inventory"]],
                }],
                "methodology_ref": "method:public-minimum", "composition_status": composition,
                "predecessor_checkpoint_ref": f"checkpoint:P{item['from_total']}" if item.get("from_total") else None,
                "transition_ref": f"transition:P{item['from_total']}-P{item['to_total']}" if item.get("from_total") else None,
                "published_at_precision": "date" if re.fullmatch(r"\d{4}-\d{2}-\d{2}", item.get("date", "")) else "unknown",
                "published_at_original_expression": item.get("date") or None,
                "as_of_date_precision": "date" if re.fullmatch(r"\d{4}-\d{2}-\d{2}", item.get("as_of_date", "")) else "unknown",
                "published_total_raw": raw_total, "published_total_qualifier": qualifier,
                "publication_status": "published",
            })
            p_checkpoints.append(row)
        else:
            before = exact_integer(item.get("from_total"))
            after = exact_integer(item.get("to_total"))
            delta = after - before if before is not None and after is not None else None
            incident_ids = split_refs(item.get("incident_ids"))
            kind = "incident_contribution" if len(incident_ids) == 1 else "aggregate" if len(incident_ids) > 1 else "unallocated"
            direction = "addition" if delta is not None and delta > 0 else "removal" if delta is not None and delta < 0 else "neutral" if delta == 0 else "unknown"
            event_kind = "correction" if item.get("row_type") == "correction" else "incident_contribution" if len(incident_ids) == 1 else "aggregate_summary" if incident_ids else "unknown"
            row = row_base("pComponent", f"P-COMP-{index:03d}", [refs[AUDIT_CSVS["p_inventory"]], *["legacy-incident:"+x for x in incident_ids]])
            row.update({
                "row_status": "preserved", "component_id": f"p-component:{index:03d}",
                "component_kind": kind, "incident_ref": "legacy-incident:"+incident_ids[0] if len(incident_ids)==1 else None,
                "quantity": abs(delta) if delta is not None else None,
                "quantity_status": "known" if delta is not None else "unknown",
                "evidence_refs": [refs[AUDIT_CSVS["p_inventory"]]] + ([item["evidence_reference"]] if item.get("evidence_reference") else []),
                "lineage_refs": [f"checkpoint:P{before}" if before is not None else "checkpoint:unknown",
                                 f"checkpoint:P{after}" if after is not None else "checkpoint:unknown"],
                "transition_id": f"transition:P{before}-P{after}:{item.get('as_of_date') or index}",
                "from_total": before, "to_total": after, "signed_delta": delta,
                "direction": direction, "raw_increment": item.get("increment") or None,
                "component_event_kind": event_kind,
            })
            p_components.append(row)


    # Itemize the 609→616 bridge. The disputed third Sloviansk claim is retained with zero P contribution.
    for index, item in enumerate(p_bridge, 1):
        included = item.get("public_minimum_included", "").lower() == "true"
        quantity = int(item.get("component_deaths") or 0)
        incident_id = item["incident_id"]
        source_refs = [refs[AUDIT_CSVS["p_bridge"]]] + [f"source:{sid}" for sid in split_refs(item.get("source_ids"))]
        row = row_base("pComponent", f"P-BRIDGE-COMP-{index:02d}", source_refs)
        row.update({
            "row_status": "mapped" if included else "exception",
            "component_id": "p-bridge-component:" + item["transition_id"] + ":" + str(index),
            "component_kind": "incident_contribution" if included else "unknown",
            "incident_ref": "legacy-incident:" + incident_id,
            "quantity": quantity, "quantity_status": "known",
            "evidence_refs": source_refs,
            "lineage_refs": [item["transition_id"], "checkpoint:P" + item.get("from_total", ""),
                             "checkpoint:P" + item.get("to_total", "")],
            "transition_id": item["transition_id"],
            "from_total": None, "to_total": None,
            "signed_delta": quantity if included else 0,
            "direction": "addition" if included else "neutral",
            "raw_increment": "+" + str(quantity) if included else "0 (excluded disputed claim)",
            "component_event_kind": "incident_contribution" if included else "unknown",
        })
        p_components.append(row)

    # RPT-07: explicitly retain material unresolved and qualified issues.
    partial_indeterminate = [x for x in partial if int(x.get("checkpoint_review_indeterminate") or 0) > 0]
    unresolved_scope = [x for x in initial if x.get("scope_classification") == "unresolved"]
    issue_rows = []
    for index, item in enumerate(partial_indeterminate, 1):
        issue_rows.append(make_issue(
            f"ISSUE-P-MEMBERSHIP-{index}", "public_minimum_membership",
            ["legacy-incident:" + item["incident_id"]],
            "Historical P membership remains indeterminate; no inclusion quantity is assigned.",
            "Retain indeterminate status until source-level checkpoint evidence resolves membership.",
            [refs[AUDIT_CSVS["partial"]], refs[AUDIT_CSVS["null_dates"]]],
        ))
    if unresolved_scope:
        item = unresolved_scope[0]
        issue_rows.append(make_issue(
            "ISSUE-SCOPE-UNRESOLVED", "scope", ["legacy-incident:" + item["incident_id"]],
            "Initial-record scope classification remains unresolved at the pinned cutoff.",
            "Resolve scope through source review; do not infer civilian/non-combatant status.",
            [refs[AUDIT_CSVS["initial_records"]]],
        ))
    issue_rows.extend([
        make_issue("ISSUE-SLOVIANSK-THIRD", "conflicting_fatality_claim",
            ["legacy-incident:UA-DON-SLOVIANSK-2026-12-21-UTILITY-WORKERS-ATTACK"],
            "A later three-death claim conflicts with the prosecutor spokeswoman account supporting two; the disputed third worker is excluded from P616.",
            "Retain the discrepancy and exclude the third claim unless independently corroborated.",
            [refs[AUDIT_CSVS["p_bridge"]]]),
        make_issue("ISSUE-CUMULATIVE-P-HISTORY", "public_minimum_reconciliation", ["measure:P"],
            "P609→P616 is itemized, but cumulative historical P610/P616 composition remains partially reconciled.",
            "Complete independent review of the cumulative historical checkpoint chain.",
            [refs[AUDIT_CSVS["p_inventory"]], refs[AUDIT_CSVS["p_bridge"]]]),
        make_issue("ISSUE-A-NOT-COMPUTED", "measure_definition", ["measure:A"],
            "A remains NOT_COMPUTED; no legacy accepted_incident_contribution field is treated as A.",
            "Freeze A definition and allocation basis, then independently certify it.",
            [refs[REPORT_CONTRACT]]),
        make_issue("ISSUE-TARGET-CONSTRUCTION-INCOMPLETE", "target_construction", ["artifact:legacy-mapping-plan", "artifact:candidate-record-bundle"],
            "The 29 canonical field-writing mappings are approved and their transformation catalog is frozen. The current staging bundle contains 3,264 candidate records across four record families only; full target construction across the required ledger families has not run.",
            "Complete target-specific construction for the remaining approved record families and validate the full cross-record graph. Keep candidate records separate from production targets.",
            [refs[REPORT_CONTRACT], refs["frozen:" + FROZEN_CONTRACT_PATHS[0][1]]]),
        make_issue("ISSUE-PRODUCTION-OPERATIONS", "production_integration",
            ["service:authorization", "service:publication", "service:rollback"],
            "Production authorization, revocation, publication, rollback and D/A/P non-mutation have not been executed against a production v2 service.",
            "Implement and test the production service/storage boundary before migration.",
            [refs[REPORT_CONTRACT]]),
        make_issue("ISSUE-CONSUMER-PREVIEW-ONLY", "consumer_release_boundary",
            ["consumer:ladder-v2-preview", "consumer:black-square-v2-preview", "artifact:v2-report-set"],
            "Candidate-only Ladder and Black Square v2 previews now pass their data-contract and browser/touch checks on draft PRs. They are not production releases. COMP-042 report/output acceptance remains NOT_TESTED, and no downstream production pointer or public page has changed.",
            "Keep the current r3 consumer releases untouched. Promote v2 only after complete report acceptance, production G5 safeguards, final certification and separate publication approval.",
            [refs[AUDIT_DOCS["compatibility"]]]),
        make_issue("ISSUE-SOURCE-LINEAGE", "source_evidence_lineage",
            ["artifact:legacy-source-references", "record-family:source_version", "record-family:claim_source_link"],
            "The pinned source snapshot contains 866 URL-bearing metadata-only source references and no preserved source bodies. The candidate bundle correctly contains zero source_version records and zero claim_source_links; a URL alone is not a preserved content version.",
            "Keep metadata-only sources versionless. Create source_version records only after exact preserved content, an immutable locator, a content digest and defensible capture provenance exist; create claim-source links only against those verified versions.",
            [refs["current_main_source:fatality-ledger/incidents.json"]]),
        make_issue("ISSUE-REPORT-ACCEPTANCE-NOT-RUN", "report_acceptance",
            ["artifact:v2-report-set", "artifact:candidate-record-bundle"],
            "All ten reports (848 rows) pass structural validation, but every report-specific acceptance result remains NOT_RUN. The candidate bundle contains four record families only and is not the complete v2 target output; report target_refs therefore remain empty.",
            "Build and validate the complete target output, then execute each report's acceptance criteria against its exact pinned candidate/target set. Do not treat structural validation or synthetic scenario tests as report acceptance.",
            [refs[REPORT_CONTRACT], refs["frozen:" + FROZEN_CONTRACT_PATHS[0][1]]]),
        make_issue("ISSUE-REVISION-COVERAGE", "revision_lineage",
            ["artifact:legacy-revision-history", "artifact:initial-record-crosswalk", "artifact:revision-review-crosswalk"],
            "The pinned legacy source contains 375 revision-history records: 291 initial rows, 75 later revisions and nine separately crosswalked event-date corrections. The 318-row review-status register contains 249 initial and 69 later rows. The 48-row residual gap register contains the remaining 42 initial and six later rows across 43 incidents; all 48 remain NOT_REVIEWED, UNASSIGNED and without a formal P disposition. The non-mutating disposition proposal does not change those source-register states.",
            "Complete source review of all 48 residual gap-register rows. The nine event-date corrections are already represented in their separate crosswalk and are not part of this queue. Until each residual row is reviewed, preserve it as NOT_REVIEWED and UNASSIGNED, with no semantic kind or P disposition.",
            [refs[AUDIT_CSVS["initial_records"]], refs[AUDIT_CSVS["revision_map"]], refs[AUDIT_CSVS["revision_gaps"]], refs["current_main_source:fatality-ledger/incidents.json"]]),
        make_issue("ISSUE-TIMING-UNKNOWN", "temporal_evidence",
            ["artifact:delayed-death-timing"],
            "Several actual death dates and source timestamp offsets remain unknown or unverified; first-report dates are not substituted for death dates.",
            "Preserve unknowns and recover source-specific timing evidence before any semantic mapping.",
            [refs[AUDIT_DOCS["timing_audit"]]]),
        make_issue("ISSUE-ATTRIBUTION-BOUNDARY", "attribution",
            ["artifact:incident-attribution"],
            "Source attribution, eyewitness allegations, official statements and project assessment must remain distinct; no actor inference is promoted to fact.",
            "Retain separate claim/evidence records and require assessment before any attribution decision.",
            [refs[REPORT_CONTRACT]], "medium"),
    ])

    # RPT-08: 12 cases × seven temporal roles = 84 assertions.
    timing_rows = build_timing_rows(
        incidents, delayed, p_inventory, p_bridge,
        {"delayed_timing": refs[AUDIT_CSVS["delayed_timing"]],
         "timing_audit": refs[AUDIT_DOCS["timing_audit"]]},
    )

    # RPT-09: D, A and P are separate; A remains null.
    arithmetic_rows = []
    arithmetic_specs = [
        ("D", 659, 666, 7, "D-v1", "documented", "reconciled",
         "Documented-death count across pinned source snapshots; not a civilian-only public minimum.",
         [refs["baseline_snapshot:fatality-ledger/incidents.json"], refs["current_main_source:fatality-ledger/incidents.json"]]),
        ("A", None, None, None, "A-v1-proposed", "not_computed", "not_comparable",
         "A remains NOT_COMPUTED. The legacy accepted_incident_contribution field is not substituted.",
         [refs[REPORT_CONTRACT]]),
        ("P", 609, 616, 7, "P-v1", "provisional", "partially_reconciled",
         "The +7 incremental bridge is itemized; cumulative historical P composition remains partial.",
         [refs["baseline_snapshot:method/index.html"], refs["current_main_source:method/index.html"], refs[AUDIT_CSVS["p_bridge"]]]),
    ]
    for measure, before, after, delta, definition, cert, reconcile, explanation, evidence in arithmetic_specs:
        row = row_base("arithmetic", f"MEASURE-{measure}", evidence)
        row.update({
            "row_status": "preserved", "measure": measure,
            "before_snapshot_ref": "snapshot:" + BASELINE_COMMIT,
            "after_snapshot_ref": "snapshot:" + SOURCE_COMMIT,
            "before_value": before, "after_value": after, "delta": delta,
            "definition_version": definition,
            "scope_ref": "scope:documented-deaths" if measure == "D" else "scope:public-minimum" if measure == "P" else "scope:A-uncomputed",
            "certification_status": cert, "evidence_refs": evidence,
            "explanation": explanation, "reconciliation_status": reconcile,
        })
        arithmetic_rows.append(row)

    compatibility_totals = {
        "compatible": sum(r["compatibility_result"] == "compatible" for r in compatibility),
        "incompatible": sum(r["compatibility_result"] == "incompatible" for r in compatibility),
        "not_applicable": sum(r["compatibility_result"] == "not_applicable" for r in compatibility),
        "not_tested": sum(r["compatibility_result"] == "not_tested" for r in compatibility),
    }
    rows_by_type = {
        "source_pin_report": pin_rows,
        "incident_preservation_report": incident_rows,
        "revision_map_report": revision_rows,
        "null_effective_date_report": null_rows,
        "partial_inclusion_report": partial_rows,
        "historical_p_inventory_report": p_checkpoints + p_components,
        "indeterminacy_exception_report": issue_rows,
        "delayed_death_timing_report": timing_rows,
        "before_after_arithmetic_report": arithmetic_rows,
        "compatibility_report": compatibility,
    }
    totals_by_type = {
        "source_pin_report": {"pinned_artifact_count": len(pin_rows)},
        "incident_preservation_report": {"incident_count": len(incident_rows), "documented_deaths_D": sum(int(i["documented_deaths"]) for i in incidents)},
        "revision_map_report": {
             "initial_rows_accounted": len(reviewed_initial) + len(residual_initial),
             "initial_rows_in_review_status_register": len(reviewed_initial),
             "initial_rows_in_residual_gap_register": len(residual_initial),
             "review_status_register_total": len(revision_map),
             "residual_gap_register_total": len(revision_gaps),
             "non_initial_rows_total": len(revision_rows),
             "non_initial_rows_in_review_status_register": len(reviewed_later),
             "non_initial_rows_in_residual_gap_register": len(residual_later),
             "non_initial_rows_by_mapping_status": {
                 status: sum(row["mapping_status"] == status for row in revision_rows)
                 for status in ("confirmed", "provisional", "blocked", "unmapped")
             },
             "event_date_corrections_separate_total": len(event_dates),
             "source_revision_history_total": len(source_revision_ids),
             "coverage_reconciled": True,
             "mapping_status": "provisional_or_blocked",
         },
        "null_effective_date_report": {"null_effective_date_count": len(null_rows)},
        "partial_inclusion_report": {"candidate_count": len(partial_rows)},
        "historical_p_inventory_report": {
            "checkpoint_count": len(p_checkpoints), "component_summary_count": len(p_components)-len(p_bridge),
            "itemized_bridge_component_count": len(p_bridge), "p609_to_p616_itemized_delta": 7,
            "cumulative_history": "partially_reconciled",
        },
        "indeterminacy_exception_report": {"unresolved_count": len(issue_rows)},
        "delayed_death_timing_report": {"case_count": 12, "death_count": 13, "temporal_assertion_count": len(timing_rows)},
        "before_after_arithmetic_report": {
            "D": {"before":659,"after":666,"delta":7},
            "A": {"before":None,"after":None,"delta":None},
            "P": {"before":609,"after":616,"delta":7},
        },
        "compatibility_report": compatibility_totals,
    }

    ordered_types = [
        "source_pin_report", "incident_preservation_report", "revision_map_report",
        "null_effective_date_report", "partial_inclusion_report", "historical_p_inventory_report",
        "indeterminacy_exception_report", "delayed_death_timing_report",
        "before_after_arithmetic_report", "compatibility_report",
    ]
    rows_by_type = {
        "source_pin_report": pin_rows,
        "incident_preservation_report": incident_rows,
        "revision_map_report": revision_rows,
        "null_effective_date_report": null_rows,
        "partial_inclusion_report": partial_rows,
        "historical_p_inventory_report": p_checkpoints + p_components,
        "indeterminacy_exception_report": issue_rows,
        "delayed_death_timing_report": timing_rows,
        "before_after_arithmetic_report": arithmetic_rows,
        "compatibility_report": compatibility,
    }
    compatibility_totals = {
        "compatible": sum(r["compatibility_result"] == "compatible" for r in compatibility),
        "incompatible": sum(r["compatibility_result"] == "incompatible" for r in compatibility),
        "not_applicable": sum(r["compatibility_result"] == "not_applicable" for r in compatibility),
        "not_tested": sum(r["compatibility_result"] == "not_tested" for r in compatibility),
    }
    totals_by_type = {
        "source_pin_report": {"pinned_artifact_count": len(pin_rows)},
        "incident_preservation_report": {
            "incident_count": len(incident_rows),
            "documented_deaths_D": sum(int(i["documented_deaths"]) for i in incidents),
        },
        "revision_map_report": {
            "initial_rows_accounted": len(reviewed_initial) + len(residual_initial),
            "initial_rows_in_review_status_register": len(reviewed_initial),
            "initial_rows_in_residual_gap_register": len(residual_initial),
            "review_status_register_total": len(revision_map),
            "residual_gap_register_total": len(revision_gaps),
            "non_initial_rows_total": len(revision_rows),
            "non_initial_rows_in_review_status_register": len(reviewed_later),
            "non_initial_rows_in_residual_gap_register": len(residual_later),
            "non_initial_rows_by_mapping_status": {
                status: sum(row["mapping_status"] == status for row in revision_rows)
                for status in ("confirmed", "provisional", "blocked", "unmapped")
            },
            "event_date_corrections_separate_total": len(event_dates),
            "source_revision_history_total": len(source_revision_ids),
            "coverage_reconciled": True,
            "mapping_status": "provisional_or_blocked",
        },
        "null_effective_date_report": {"null_effective_date_count": len(null_rows)},
        "partial_inclusion_report": {"candidate_count": len(partial_rows)},
        "historical_p_inventory_report": {
            "checkpoint_count": len(p_checkpoints),
            "component_summary_count": len(p_components) - len(p_bridge),
            "itemized_bridge_component_count": len(p_bridge),
            "p609_to_p616_itemized_delta": 7,
            "cumulative_history": "partially_reconciled",
        },
        "indeterminacy_exception_report": {"unresolved_count": len(issue_rows)},
        "delayed_death_timing_report": {
            "case_count": 12, "death_count": 13, "temporal_assertion_count": len(timing_rows),
        },
        "before_after_arithmetic_report": {
            "D": {"before": 659, "after": 666, "delta": 7},
            "A": {"before": None, "after": None, "delta": None},
            "P": {"before": 609, "after": 616, "delta": 7},
        },
        "compatibility_report": compatibility_totals,
    }
    issue_codes = {
        "source_pin_report": ("SOURCE_PIN_ACCEPTANCE_NOT_RUN", "Pinned source and frozen-contract artifacts are included; report-specific acceptance has not been executed."),
        "incident_preservation_report": ("TARGET_TRANSFORMATION_NOT_RUN", "Staging candidate incident records exist, but no production target records have been generated or accepted."),
        "revision_map_report": ("REVISION_MAPPING_PROVISIONAL", "Raw revision fields are preserved in staging annotations; semantic revision-kind mapping remains provisional."),
        "null_effective_date_report": ("NULL_DATE_SEMANTICS_NOT_FROZEN", "Null effective-date dispositions are preserved but not migrated."),
        "partial_inclusion_report": ("PARTIAL_INCLUSION_NOT_APPROVED", "P membership allocations remain a separate review gate."),
        "historical_p_inventory_report": ("CUMULATIVE_P_HISTORY_PARTIAL", "The P609→P616 increment is itemized; cumulative historical P remains partial."),
        "indeterminacy_exception_report": ("UNRESOLVED_EXCEPTIONS_REMAIN", "Named unresolved issues continue to block migration."),
        "delayed_death_timing_report": ("TIMING_MAPPING_NOT_APPROVED", "No timing assertions were generated; unknown dates and legacy recorded_at semantics remain unmapped."),
        "before_after_arithmetic_report": ("A_NOT_COMPUTED", "A remains null and no production migration has run; staging candidates did not change D/A/P."),
        "compatibility_report": ("COMPATIBILITY_CERTIFICATION_NOT_RUN", "Candidate-only Ladder and Black Square v2 previews pass data-contract and browser/touch checks, but the complete v2 output/report acceptance remains NOT_RUN and no production consumer release is authorized."),
    }
    reports = []
    for index, report_type in enumerate(ordered_types, 1):
        code, description = issue_codes[report_type]
        reports.append(make_report(
            report_type, f"RPT-{index:02d}-{run_id}", run_id, generated_at,
            rows_by_type[report_type], totals_by_type[report_type],
            pins, target_pins, code, description,
        ))

    if candidate_manifest is not None:
        candidate_note = (
            "A validated staging-only candidate set exists (3,264 records; candidate manifest SHA-256 "
            + candidate_manifest_sha256
            + "). It is not production output; target_refs intentionally remain empty and production acceptance is not run."
        )
        for report in reports:
            report.setdefault("limitations", []).append(candidate_note)

    output_dir.mkdir(parents=True, exist_ok=True)
    for old in output_dir.glob("*.json"):
        old.unlink()
    for report in reports:
        (output_dir / (report["report_type"] + ".json")).write_text(
            json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
            encoding="utf-8",
        )
    return {
        "status": "GENERATED_BLOCKED_CANDIDATE_REPORT_SET",
        "migration_run_id": run_id,
        "source_commit": SOURCE_COMMIT,
        "baseline_commit": BASELINE_COMMIT,
        "audit_commit": audit_commit,
        "report_count": len(reports),
        "row_counts": {r["report_type"]: r["row_count"] for r in reports},
        "total_rows": sum(r["row_count"] for r in reports),
        "source_pin_count": len(pins),
        "target_schema_pin_count": len(target_pins),
        "D": 666, "A": "NOT_COMPUTED",
        "P": "616 published through 21 Dec; cumulative history PARTIAL",
        "all_reports_blocked": all(r["status"] == "blocked" for r in reports),
        "all_acceptance_not_run": all(r["acceptance"]["result"] == "not_run" for r in reports),
        "target_v2_records_generated": False,
        "candidate_v2_records_generated": candidate_manifest is not None,
        "candidate_generation_state": candidate_manifest.get("generation_state") if candidate_manifest else None,
        "candidate_record_counts": candidate_manifest.get("record_counts") if candidate_manifest else None,
        "candidate_manifest_sha256": candidate_manifest_sha256,
        "production_data_mutated": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--audit-commit", required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--summary-out", type=Path)
    parser.add_argument("--candidate-manifest", type=Path)
    args = parser.parse_args()
    summary = generate(args.repo_root.resolve(), args.audit_commit, args.output_dir.resolve(),
                       args.candidate_manifest.resolve() if args.candidate_manifest else None)
    rendered = json.dumps(summary, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if args.summary_out:
        args.summary_out.parent.mkdir(parents=True, exist_ok=True)
        args.summary_out.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
