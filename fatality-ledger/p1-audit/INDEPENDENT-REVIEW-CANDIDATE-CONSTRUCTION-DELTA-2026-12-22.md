# Internal delta record — candidate construction and report integration
Date: 22 December 2026
Repository: `abdymok/40`
PR: #384 (draft, open, unmerged)
Code/test head: `d74ff0daa04ffb7fd8e5757b406e90c1312b641c`
Documentation checkpoint commit: `43b15132157e3ef5e59bceaeeaec2f32870426bb`

## Delta scope — internal comparison against existing PASS

The prior post-PASS Credis verdict remains PASS and is accepted. No second Credis review is requested. This file is an internal implementation/audit breadcrumb that distinguishes genuinely new candidate-generation work from material already covered by the existing PASS. It does not reopen the original A–D review, the five-item delta review, the post-PASS identity architecture review, or the accepted semantic review of the 29 canonical field mappings.

The genuinely new/changed material recorded here is:
1. Correct use of the four immutable identity manifests and cross-record joins.
2. Presence-aware raw-token capture and preservation in the four candidate record families.
3. Conformance of candidate records to the proposed incident, source, revision_annotation and legacy_mapping schemas.
4. The distinction between staging candidates and production records.
5. The ten-report integration: 10 reports / 844 rows, structural validation PASS, while report acceptance remains NOT_RUN and the migration gate remains BLOCKED.
6. Preservation of migration invariants: no source versions or claim-source links without preserved source content; no timing assertion from LMAP-003; no D/A/P or canonical/public mutation.

No new independent verdict is requested. The new work is self-validated by the candidate workflow, schema checks, acceptance tests, report-set validator, staging transaction test, full CI and backup evidence below.

## Immutable identity allocations

All four identity manifests are allocated and committed. They must be reused exactly; no ID may be regenerated.

| Identity family | Count | Rule | Manifest blob SHA |
|---|---:|---|---|
| Incident entities | 291 | unique `inc_` UUIDv4 | `5dbff22ab2ebdb806b6215b75b697052b4dc3ee0` |
| Sources | 866 | UUIDv5 from exact legacy `source_id` string | `fcfa21ed407265efaa8d8d87399fa494ffd965da` |
| Revision annotations | 375 | UUIDv5 from compact ordered pair `[legacy_incident_id, legacy_revision_id]` | `07caf64b3be30c4ad961408d1773f89e37e8c776` |
| Legacy mappings | 1,732 | UUIDv4 keyed by `(canonical_mapping_plan_id, legacy_source_id, source_field_path)` for LMAP-043 and LMAP-046 | `eba686764e4c60a659946b98e9c9997b1a0db71e` |

Allocation workflow runs: incident IDs #51052462057; source + revision IDs #51053882698; legacy_mapping IDs #51054844714. All completed successfully. Source/revision joins preserve the 57 repeated URL values without deduplication.

## Candidate construction implementation

- Builder: `scripts/build_p1_v2_candidate_record_sets.py`
  - Blob SHA: `6db09ef1884cf9be7b6d26014a3985d76ef5d369`
- Candidate acceptance tests: `tests/test_p1_v2_candidate_record_sets.py`
  - Blob SHA: `100df4119db93955053267eb361a7cd7e464017c`
- Candidate workflow: `.github/workflows/generate-p1-v2-candidate-record-sets.yml`
  - Blob SHA: `a999a4aa1f49c44d7b85d8f1a036379163c715b2`

Candidate population:
- 291 incident records
- 866 source records
- 375 revision_annotation records
- 1,732 legacy_mapping records
- 3,264 records total

Proposed-schema validation PASS; cross-record identity validation PASS; candidate acceptance tests 8/8 PASS.

## Ten-report integration

- Generator: `scripts/generate_p1_v2_migration_reports.py`
  - Blob SHA: `1a957e7b807999476c0b8190f922953203c16fb1`
- Integration test: `tests/test_p1_v2_candidate_migration_report_integration.py`
  - Blob SHA: `df4a11816cd51367bc236e02a0060b3146681184`

Ten reports / 844 rows were generated and passed the report-set validator. All ten remain BLOCKED; every report-specific acceptance result remains NOT_RUN; production target_refs remain empty. The reports explicitly distinguish the staging candidate set from production output.

## Candidate artifact

Workflow run: [51057381389](https://github.com/abdymok/40/actions/runs/51057381389)

Artifact ID: `17546641175`
Artifact name: `p1-v2-candidate-records-and-reports-2026-12-22`
SHA-256: `0128e5e019735b18d58fde4d1d6a5e0867308a0314f3ea9100e984b70a0f18e8`
Retention expiry: 21 January 2027.

The artifact contains the four candidate record arrays, candidate-generation manifest, ten reports and report summary.

## Safety and non-mutation boundaries

- All 866 source `current_version_id` values are null.
- Source-version records created: 0.
- Claim-source links created: 0.
- Timing assertions created: 0. LMAP-003 is a date-only raw capture; no time or timezone is inferred.
- Production target records written: 0.
- Production store, canonical ledger and public export mutations: 0.
- D=666; P=616 through 21 December (cumulative history PARTIAL); A=NOT_COMPUTED.

## Validation

At code/test head `31b082e6ed157c2df707b0df452302cd003c07e5`:
- Full push validation #3598: SUCCESS (117 workflow steps; no failures).
- PR validation #3597: SUCCESS (119/119 steps).
- GitLab backup #8605: SUCCESS.
- Candidate generation + ten-report integration #5: SUCCESS.

## Explicit non-claims

This delta does not claim schema or transformation DSL freeze, production migration completion, report-specific acceptance, Ladder or Black Square v2 compatibility, production persistence/authorization/revocation/rollback/replay/restore/recovery acceptance, or final migration certification. PR #384 remains draft and unmerged.


## Superseding update — staging transaction test and latest validation (22 December 2026)

This update supersedes the earlier candidate artifact and code/test head in the sections below. The candidate construction and report integration were rerun with an additional actual-bundle staging transaction test.

- Latest code/test head: `8e10bbc93df850f627d1ee9a336291df8d2d576b`.
- Candidate workflow run #6: `51058444522`, SUCCESS (17/17 steps).
- New staging test: `tests/test_p1_v2_candidate_artifact_staging_transaction.py`, blob SHA `7e2237078db9251062fc560d864d12f67c338049`.
- Candidate workflow: `.github/workflows/generate-p1-v2-candidate-record-sets.yml`, blob SHA `3dd4300f45d1c772cfb3a5d160acda4c3962070b`.
- The test packaged the actual candidate-record/report bundle deterministically and exercised the SQLite append-only prototype in a temporary runner database: prepare without exposing a release; commit with explicitly synthetic test gates; verify artifact digest and event hash chain; recover after close/reopen; and confirm UPDATE/DELETE triggers reject mutation. This is a prototype-only test with a synthetic authorization binding, not production persistence or real authorization/revocation.
- Updated artifact ID: `17547750707`; SHA-256 `ca73fd7cb6245653c0716fbdd7f36675d065b196bc13343d6b3f5162bca0524e`; expires 21 January 2027. It contains the 3,264 candidate records, ten reports and report summary.
- Full push validation #3609: SUCCESS (117/117). PR validation #3608: SUCCESS (119/119). GitLab backup #8612: SUCCESS.

The internal delta inventory now includes this staging transaction test and the distinction between its synthetic gates and actual production authorization. No second review is requested; the earlier PASS remains accepted. All production non-mutation boundaries and remaining certification gates in the original package still apply.


## Shared infrastructure schema validator delta — 22 December 2026

The earlier Decision 157 semantic fixture runner was not itself a JSON Schema validator. A dedicated executable validator has now been added and wired into the main validation workflow:

- `scripts/validate_p1_v2_shared_infrastructure_schemas.py`, blob SHA `c72fe71b32b0242add87c670970c81d932d66b71`.
- `tests/test_p1_v2_shared_infrastructure_schema_validation.py`, blob SHA `5f862f3c9b39b4693d66343971a0a383d315a19a`.
- `.github/workflows/validate-fatality-ledger.yml`, blob SHA `f14d499d0658456faa9273dad67904187b11aca1`.

Result: PASS. Across 21 fixtures, 136 records were checked (42 issue_event, 74 vocabulary_entry, 20 vocabulary_release_manifest). All 44 records in expected-PASS fixtures across all three record families were schema-valid; zero positive-fixture errors. Two schema-invalid records in negative fixtures were rejected as expected. The validator is read-only and does not mutate the registry. Schema status remains `PROPOSED_NOT_FROZEN`.

Latest validation at `bc61dd9b393d60920e9eaa9a8482dceb647f48ea`: full push validation #3636 SUCCESS (119/119); PR validation #3635 SUCCESS (121/121); GitLab backup #8629 SUCCESS.

This closes the missing executable JSON Schema validation for the three shared infrastructure record families. It does not close storage-level append-only proof for issue_event/vocabulary tables; the separate candidate-artifact SQLite staging transaction test is not a substitute for that. No second Credis review is requested; the prior PASS remains accepted.


## Issue-event and vocabulary append-only prototype delta — 22 December 2026

The three shared infrastructure record families now have both executable JSON Schema validation and a type-aware temporary SQLite append-only prototype.

- Prototype: `scripts/p1_v2_issue_vocabulary_append_only_prototype.py`, blob SHA `367c9980d7b0f1d68a6f5ea9c74a65337de65674`.
- Tests: `tests/test_p1_v2_issue_vocabulary_append_only_prototype.py`, blob SHA `179915d2facc52b16390b01989110292f8bc3fc7`.
- The prototype inserted five vocabulary entries, one digest-verified release manifest and four hash-verified issue events; then tested a superseding entry as a new immutable row, a second digest-verified release, and a new event. It verified event sequencing, active vocabulary membership, release/event digests, and close/reopen recovery. UPDATE/DELETE attempts against all three tables were rejected; duplicate code, bad manifest digest and unknown release references were rejected.
- CI: push validation #3657 SUCCESS (122 steps); PR validation #3658 SUCCESS; GitLab backup #8644 SUCCESS at code/test head `d74ff0daa04ffb7fd8e5757b406e90c1312b641c`.

This is an isolated temporary SQLite prototype, not production storage. It closes the prototype-level append-only test gap for issue_event/vocabulary records. Production persistence, real authorization/revocation, rollback/replay and backup/restore acceptance remain open. The JSON Schemas remain PROPOSED_NOT_FROZEN. No second Credis review is requested; the prior PASS remains accepted.
