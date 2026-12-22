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
    "event_dates": "fatality-ledger/p1-audit/EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv",
    "null_dates": "fatality-ledger/p1-audit/NULL-EFFECTIVE-DATE-CLASSIFICATION-2026-12-21.csv",
    "initial_records": "fatality-ledger/p1-audit/INITIAL-RECORD-CROSSWALK-2026-12-21.csv",
    "delayed_timing": "fatality-ledger/p1-audit/DELAYED-DEATH-TIMING-CROSSWALK-2026-12-21.csv",
}
AUDIT_DOCS = {
    "timing_audit": "fatality-ledger/p1-audit/DELAYED-DEATH-TIMING-AUDIT-2026-12-21.md",
    "compatibility": "fatality-ledger/p1-audit/MIGRATION-LEGACY-CONSUMER-COMPATIBILITY-REPORT-2026-12-22.md",
}
SCHEMA_PATHS = [
    "fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json",
    "fatality-ledger/schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-source-relationship-assessment-identity-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-issue-vocabulary-infrastructure-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-publication-attempt-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json",
    "fatality-ledger/schemas/p1-v2-validation-run-report-1.0-proposed.schema.json",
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

def split_refs(value):
    return [x.strip() for x in value.split(";") if x.strip()] if value else []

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
        status = {"compatible":"matched", "incompatible":"exception",
                  "not_tested":"preserved", "not_applicable":"not_applicable"}[result]
        row = row_base("compatibility", cid, [source_ref])
        row.update({
            "row_status": status, "consumer_id": cid, "consumer_type": ctype,
            "legacy_interface": interface, "v1_version_or_commit": version,
            "expected_input_contract": expected, "observed_input_contract": observed,
            "compatibility_result": result,
            "test_ref": None if test_ref.lower() == "null" else "test:" + test_ref,
            "evidence_refs": [evidence] if evidence and evidence.lower() != "null" else [],
            "impact": impact, "required_action": action,
        })
        output.append(row)
    return output
