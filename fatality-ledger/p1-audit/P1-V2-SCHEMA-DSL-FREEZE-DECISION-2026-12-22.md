# P1 v2 schema and transformation freeze decision
Date: 22 December 2026
Repository: `abdymok/40`
PR: #384 (draft, open, unmerged)
Snapshot commit: `00f08ae2757a6d279d562962fad8c093e57c86d8`
Code/test validation head: `d74ff0daa04ffb7fd8e5757b406e90c1312b641c`

## Decision requested

Approve or reject freezing the exact schema/registry/transformation-catalog snapshot listed below as the P1 v2 contract, with no file renames, no `$id` changes, and no semantic changes in the freeze operation itself.

Recommended freeze identifier: `P1-V2-FREEZE-2026-12-22-01`.

The proposed operation is to pin these exact blobs in a freeze manifest and change the registry/catalog governance status to frozen in a separate, auditable commit. Existing path names and identifiers remain unchanged; any later schema or mapping change requires a new versioned file/catalog and a new freeze decision. This avoids in-place edits to a frozen contract and avoids renaming existing paths.

## Exact schema snapshot

All nine proposed JSON Schema files were meta-validated under JSON Schema Draft 2020-12; internal references resolve and no external references are used.

| Schema file | Git blob SHA |
|---|---|
| `fatality-ledger/schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json` | `c50d234529bbbd1c1a6094a2e7056870a02655fd` |
| `fatality-ledger/schemas/p1-v2-incident-identity-entity-1.0-proposed.schema.json` | `29546ad8d49063c112377e3543fe3e7f129e5027` |
| `fatality-ledger/schemas/p1-v2-issue-vocabulary-infrastructure-1.0-proposed.schema.json` | `9f254b68292ee60fd844e6306724a50c46203078` |
| `fatality-ledger/schemas/p1-v2-publication-attempt-1.0-proposed.schema.json` | `be484c31f1a8b415b0c3b506893edf8a11b677fd` |
| `fatality-ledger/schemas/p1-v2-source-relationship-assessment-identity-1.0-proposed.schema.json` | `98f67a60cc0847c73e82b042e9a40ee7aa395391` |
| `fatality-ledger/schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json` | `8cb8baf9971f3073be9580425c51aa61a6209d81` |
| `fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json` | `49ab3a1850bb94f7296dc7c8ef044963f2ee99ca` |
| `fatality-ledger/schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json` | `edd462f7d6b070d4a4a5effa26f3748227782ec0` |
| `fatality-ledger/schemas/p1-v2-validation-run-report-1.0-proposed.schema.json` | `d0d79b5234eedf716fd3249b9c7b9d9fe8b5f9a7` |

Registry:
- File: `fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json`
- Blob SHA: `7ca164f30f80cd3b0d8f582ef8dfa7999869453c`
- Current registry version: `0.1.0-proposed`; current status: `PROPOSED`.
- Coverage: 28 ledger record families, 2 shared infrastructure families, 10 migration report outputs, 2 artifact shapes, and one embedded raw-value-capture object; 44 registry branches and 30 family contracts checked.

## Exact transformation and digest snapshot

Transformation catalog:
- File: `fatality-ledger/config/p1-v2-target-transformation-specification-catalog-0.1.0-proposed.json`
- Blob SHA: `2af6c374115a7891b0a79803cdb986778d627163`
- Catalog version: `0.1.0-proposed`
- Current status: `MAINTAINER_APPROVED_NOT_EXECUTED`
- 29 canonical field writers approved; 21 no-write/assertion/expansion/grouping rows remain excluded from the writer catalog.
- The 29-row approval is recorded in PR #384 comment 7949913111.

Canonical digest implementation:
- File: `scripts/p1_v2_digest.py`
- Blob SHA: `cf4d3db5ac311e369a7a60a58b842f1d8d09e259`
- Profile: `RFC8785-JCS-SHA256-v1` (Decision 158).
- Safe-integer semantic paths are explicit; hashes are not treated as evidence of source preservation.

## Identity rules to freeze

- Incident entities: UUIDv4, immutable allocated manifest; legacy incident IDs remain exact external keys and are not v2 primary IDs.
- Sources: UUIDv5 from the exact legacy `source_id` string; no URL deduplication.
- Revision annotations: UUIDv5 from compact ordered pair `[legacy_incident_id, legacy_revision_id]`.
- Legacy mappings: UUIDv4 per occurrence keyed by `(canonical_mapping_plan_id, legacy_source_id, source_field_path)`.
- All four allocated manifests remain immutable: 291 incidents, 866 sources, 375 revision annotations, 1,732 legacy mappings.

## Existing decisions and invariants retained

- Decision 128: authoritative publication time is claim/evidence-level only. Legacy source-level `published_at`/`published_date` remains raw capture; it is not promoted to authoritative source publication time. Source record `created_at` is record creation time, not publication time.
- Decision 158: canonical serialization and digest profile remains `RFC8785-JCS-SHA256-v1`.
- Source-version and claim-source policy: no `source_version` or `claim_source_link` until exact preserved content, immutable locator and content digest exist. Current candidate count: zero source versions, zero claim-source links; all 866 `current_version_id` values are null.
- LMAP-003: date-only raw capture; no time, timezone or timing assertion inferred.
- D=666; P=616 through 21 December (cumulative history PARTIAL); A=NOT_COMPUTED. Never infer A from D, P, D−P or legacy accepted contribution.
- No injury tracking or person-level fatality allocation from legacy aggregate counts.
- Issue events and vocabulary entries are append-only; vocabulary supersession is a new entry, and release manifests are digest-verified.

## Validation evidence

- Nine schema files: Draft 2020-12 meta-validation PASS; internal references resolve; no external references.
- Registry coverage: 28 ledger families, 2 shared infrastructure families, 10 report outputs, 2 artifact shapes; all 44 branches mapped.
- Shared infrastructure JSON Schema validator: 136 records across 21 fixtures; 44 expected-PASS records across issue_event, vocabulary_entry and vocabulary_release_manifest, zero schema errors; two expected negative schema rejects.
- Shared infrastructure temporary SQLite prototype: PASS for append-only behavior, digest/event sequencing, supersession by new immutable entry, UPDATE/DELETE rejection, and reopen recovery.
- Candidate record set: 3,264 schema-validated records; candidate tests 8/8 PASS.
- Ten migration reports: 10 reports / 844 rows; structural validator PASS. Report-specific acceptance remains NOT_RUN and the migration gate remains BLOCKED.
- Candidate bundle staging transaction prototype: PASS in a temporary CI database with synthetic gates.
- Full push validation #3657 (122 steps), PR validation #3658, and GitLab backup #8644 all passed at code/test head `d74ff0daa04ffb7fd8e5757b406e90c1312b641c`.

## What this freeze would and would not do

If approved, this freezes only the exact schema/registry/catalog/digest contract. It does not itself:
- mark the ten migration reports accepted;
- create source versions or claim-source links without preserved content;
- generate Ladder or Black Square v2 consumer feeds;
- authorize production persistence beyond the user's existing migration authorization and the remaining technical gates;
- certify real production authorization/revocation, rollback/replay, backup/restore or recovery;
- merge PR #384 or publish any v2 output.

Those remain separate implementation and acceptance gates. No second Credis review is requested; the prior PASS remains accepted.
