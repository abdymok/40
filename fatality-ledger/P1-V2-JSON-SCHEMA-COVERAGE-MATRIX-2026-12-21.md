# P1 v2 JSON Schema coverage matrix

**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Status:** Working coverage register; no production schema freeze.

## Purpose

This matrix prevents structural-schema work from being mistaken for completion of the whole v2 model. It distinguishes the named record families from shared infrastructure and records which families have proposed JSON Schema branches versus only prose contracts or unresolved design.

## Coverage

| Record family | ID namespace | Source | Current schema status |
|---|---|---|---|
| `source` | `src_` | Tranche 1 | proposed structural schema |
| `source_version` | `srcv_` | Tranche 1 | proposed structural schema |
| `source_observation` | `srcobs_` | Tranche 1 addendum | proposed structural schema |
| `source_relationship` | `srrel_` | Decision 131 | proposed structural schema |
| `source_assessment` | `sasm_` | Decision 132 | proposed structural schema |
| `claim` | `clm_` | Tranche 1 | proposed structural schema |
| `claim_source_link` | `csl_` | Tranche 1 | proposed structural schema |
| `claim_assessment` | `cas_` | Tranche 1 | proposed structural schema |
| `incident_identity_decision` | `iidc_` | Decision 133 | proposed structural schema; nested allocation remains open |
| `fatality_unit` | `funit_` | Tranche 2 / Decision 148 | proposed structural schema; partition membership is semantic validation |
| `count_cohort` | `coh_` | Tranche 2 / Decision 148 | proposed structural schema; overlap/indivisibility are semantic validation |
| `count_partition` | `part_` | Decision 148 | approved partition contract; proposed structural schema added; disjointness remains semantic validation |
| `scope_decision` | `sdec_` | Tranche 2 / Decision 148 | proposed structural schema; partition binding and allocation arithmetic are semantic validation |
| `p_checkpoint` | `pchk_` | Tranche 2 / Decisions 140–143 | proposed structural schema; publication-attempt linkage remains semantic |
| `p_contribution` | `pcon_` | Tranche 2 | proposed structural schema; checkpoint arithmetic and correction linkage are semantic |
| `p_transition` | `ptrans_` | Tranche 2 / Decisions 141–146 | proposed structural schema; ordering, idempotency and arithmetic are semantic |
| `publication_attempt` | `pubatt_` | Decision 147 | proposed structural schema; state/event and authorization-binding semantics require semantic validation |
| `timing_assertion` | `time_` | Tranche 2 / Decision 135 | proposed structural schema; interval/precision consistency is semantic |
| `revision_annotation` | `rann_` | Tranche 3 / Decision 149 | proposed structural schema; revision vocabulary/crosswalk remains provisional |
| `issue` | `iss_` | Tranche 3 | proposed structural schema; event-history projection is semantic |
| `legacy_mapping` | `lmap_` | Tranche 3 / Decision 149 | proposed structural schema; path grammar and multi-target mapping remain open |
| `reassessment` | `reas_` | Tranche 3 | proposed structural schema; separate correction linkage is semantic |
| `p_public_correction` | `pcorr_` | Tranche 3 / Decision 149 | proposed structural schema; linkage to immutable P transitions is semantic |
| `a_certification` | `acert_` | Tranche 3 | proposed structural schema; certification gates and universe completeness are semantic |
| `migration_reconciliation` | `mrec_` | Tranche 3 / Decision 149 | proposed structural schema; report completeness and mismatch reconciliation are semantic |
| `review_signoff` | `review_` | Tranche 3 / Decision 149 | proposed structural schema; independence and finding disposition are semantic |
| `dry_run_manifest` | `dryrun_` | Tranche 3 / Decision 149 | proposed structural schema; deterministic output and rollback proof are semantic |
| `issue_event` | `issev_` | Shared infrastructure proposal | proposed structural schema; sequence, projection and payload-by-kind validation are semantic |
| `vocabulary_entry` | `vocab_` | Shared infrastructure proposal | proposed structural schema; pinned release and immutable definition checks are semantic |

## Current structural-schema artifacts

1. `schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json` — six families: source, source_version, source_observation, claim, claim_source_link, claim_assessment.
2. `schemas/p1-v2-source-relationship-assessment-identity-1.0-proposed.schema.json` — three families: source_relationship, source_assessment, incident_identity_decision.
3. `schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json` — ten migration-report output variants; these are reports, not ledger record families.
4. `schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json` — eight tranche-two ledger families, including count_partition.
5. `schemas/p1-v2-publication-attempt-1.0-proposed.schema.json` — append-only publication-attempt events.
6. `schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json` — nine tranche-three governance/migration families.
7. `schemas/p1-v2-issue-vocabulary-infrastructure-1.0-proposed.schema.json` — issue events, vocabulary entries and vocabulary release manifest shape.
8. `schemas/p1-v2-validation-run-report-1.0-proposed.schema.json` — validator result artifact.

## Status and limits

- All 27 listed ledger record families and both shared infrastructure families (`issue_event`, `vocabulary_entry`) now have proposed structural schema branches. The `vocabulary_release_manifest` is also represented as an artifact-shape branch. None of these proposals is frozen or production-approved.
- The structural schema files are proposed and have been parsed as JSON. They have not been validated against the JSON Schema meta-schema or frozen for production. Bounded structural fixture execution now runs in CI; full semantic coverage and production-dataset resolution remain incomplete.
- Structural schemas do not by themselves enforce reference existence/type across the dataset, append-only storage, graph acyclicity, same-incident/source ownership, cohort disjointness, D/A/P arithmetic, publication transaction semantics, authorization policy or read-only migration execution.
- At the time of this 21 December matrix snapshot, authored fixtures were `NOT_RUN`. See the 22 December execution update below for bounded tests that have since run. Expected outcomes alone are never test passes.
- Proposed structural coverage is not semantic completeness: full cross-record invariants, production canonicalization/pinning, append-only storage proof, complete validator execution, fault-injection evidence and production integration remain open.

## Closure rule

Decision 32 cannot pass until every approved record family has one internally consistent, versioned structural schema; every cross-record invariant has executable semantic validation; stable error codes and deterministic validation behavior are specified; fixtures execute with pinned inputs/runtime and actual results; and all unresolved design blockers are dispositioned. The number of decisions or documents is not a substitute for these conditions.

**Current result: FAIL / NOT YET COMPLETE.** No implementation, canonical-data edit, migration, merge or release is authorized.


## Decision 146 reconciliation

The tranche-2 P-transition identifier is `ptrans_` and its arithmetic field is `signed_total_delta`; the earlier `ptr_` matrix shorthand and non-negative `quantity` draft field are superseded. See Decision 146 in the schema decision log. Publication authorization/attempt state is a separate record contract, not inferred from a transition.


## Decision 147 reconciliation

`publication_attempt` is a separate append-only event family (`pubatt_`). It is the release-attempt and authorization-verification audit trail; `p_transition` remains arithmetic/lineage only. See Decision 147 and tranche-2 §14. Its state sequencing and commit-time authorization binding require semantic validation.


## Tranche-two and publication-attempt additions

The tranche-two schema covers seven families: fatality_unit, count_cohort, scope_decision, p_checkpoint, p_contribution, p_transition and timing_assertion. The publication-attempt schema covers the separate `publication_attempt` event family. Fourteen tranche-two and eight publication-attempt synthetic scenarios are authored; all remain NOT_RUN. The tranche-two count-cohort schema does not prove cohort/unit non-overlap; that remains a semantic validation blocker until the partition model is executable.


## Decision 148 reconciliation

The approved count-partition model uses `part_` IDs and one typed `component_refs` array in each scope allocation. Separate `fatality_unit_refs`/`cohort_refs` are superseded. The schema must require `partition_id` on units/cohorts and `count_partition_id` on scope decisions. Cohort/unit non-overlap, partition membership and allocation arithmetic remain semantic validation requirements.


## Decision 148 implementation in the proposal

The tranche-two structural schema now includes `count_partition`, requires `partition_id` on fatality units/cohorts and `count_partition_id` on scope decisions, and uses one typed `component_refs` array in each allocation. Ten Decision 148 fixtures are authored. The structural schema cannot prove pairwise disjointness, same-incident ownership, active-partition uniqueness or arithmetic; those remain semantic gates. All fixtures remain NOT_RUN.


## Decision 149 artifact locator rule

Tranche-three external artifacts use Decision 130 `evidence_locator` objects. Internal v2 record references remain IDs/typed refs. This distinction is reflected in the tranche-three specification and proposed schemas.


## Tranche-three schema coverage

The tranche-three schema adds nine branches: revision_annotation, issue, legacy_mapping, reassessment, p_public_correction, a_certification, migration_reconciliation, review_signoff and dry_run_manifest. Eighteen synthetic scenarios are authored. This brings the 27 listed ledger record families to proposed structural-schema coverage. The shared infrastructure families `issue_event` and `vocabulary_entry` remain open. All fixtures remain NOT_RUN; schema JSON parsing is not JSON Schema meta-validation or execution.


## Issue-event and vocabulary structural coverage

The shared infrastructure schema adds structural branches for `issue_event`, `vocabulary_entry` and the `vocabulary_release_manifest` artifact shape. The existing 12-scenario fixture pack has been aligned to typed evidence references and now pins each issue event to a vocabulary release ID. Event-chain sequencing, projection replay, payload-by-kind constraints, append-only enforcement, release uniqueness, canonical hash verification and historical code interpretation remain semantic requirements. All fixtures remain NOT_RUN.


## Validation contract and error catalogue

`P1-V2-VALIDATION-CONTRACT-AND-ERROR-CATALOGUE-PROPOSED-2026-12-21.md` defines eight ordered validation phases, deterministic output requirements and 70 proposed stable error codes. Fourteen error-catalogue fixtures are authored. The catalogue is approved as a design catalogue; bounded validators now execute for selected subsets, but no complete eight-phase production validator has been implemented or deployed. A full pass requires all checks for the declared gate to execute, with no errors, blockers or fatal findings.


## Decision 151 — error catalogue freeze

The 70 proposed validation error codes are approved as design catalogue `1.0.0`. Their meanings and severities are stable and cannot be repurposed. New conditions require new codes and a versioned update. The catalogue approval is not validator implementation or execution evidence.


## Validation-run artifact schema

`schemas/p1-v2-validation-run-report-1.0-proposed.schema.json` defines the proposed validation result artifact shape, pinned to error-catalogue version `1.0.0`. Eight synthetic validation-report scenarios are authored. This artifact schema is separate from the ten migration report variants. Its semantic requirements—severity-count accuracy, catalogue membership, deterministic ordering, complete check coverage and read-only proof—are partially exercised by the bounded report builder; full production validation remains open.


## Decision 152 — raw-value presence wrapper

The tranche-three schema now defines `raw_value_capture` and applies it to all legacy old/new/effective and mapping source/proposed raw values. The wrapper distinguishes `present`, `explicit_null` and `absent`; eight Decision 152 scenarios are authored. Exact source-byte recovery and token-digest verification remain semantic requirements.


## Decision 153 — legacy mapping contract

The tranche-three schema and field specification now apply the previously approved Decision 50: one-to-many destinations require individual justification/transformation/evidence/approval; many-to-one collisions require independent reconciliation; ambiguous collisions are rejected; transformations are deterministic, pure and testable; unmapped raw values remain exceptions; mapping cannot change identity, D, A, P or scope. Ten fixtures are authored. Exact path grammar and transformation DSL remain open.


## Decision 154 — reassessment and A certification

The tranche-three schema now encodes Decision 51's five explicit reassessment dispositions and Decision 52's pinned reproducible A-certification inputs, allocation register, excluded/pending visibility, digests and independent reproduction. Ten fixtures are authored; semantic checks for currentness, approval, deduplication and reproduction remain unexecuted.


## Decision 155 — scope decision approval metadata

The tranche-two schema now requires explicit `approval_status`, `approved_at`, `approved_by` and `approval_ref`. An adjudicated decision is not automatically eligible for A. The tranche-three A-certification schema requires all pinned decisions to be adjudicated and approved and all partitions confirmed. Four additional fixtures are authored.


## Current fixture inventory and newly approved mapping/certification rules

The authored synthetic fixture packs now cover report schemas, core evidence, source relationships/assessments/identity, tranche two, publication attempts, count partitions, tranche three, issue/vocabulary, validation error catalogue, validation-run report, raw-value presence, legacy mapping cardinality, reassessment/A certification and scope-decision approval. Expected outcomes remain NOT_RUN. Decisions 153–155 apply previously approved migration Decisions 50–52 and add explicit scope-decision approval metadata; exact path grammar/transformation DSL and semantic execution remain open.


## Decision 156 — source/target path grammar

Legacy mapping source/target paths now use RFC 6901 JSON Pointer, with structural pattern enforcement. Eight fixtures cover escapes and invalid/unresolved paths. Array-index and pinned-schema resolution checks remain semantic.


## Decision 157 — shared infrastructure schema contract frozen at design level

The existing shared infrastructure schema now structurally constrains `issue_event` to five controlled event kinds and five strict payload variants, and defines the `vocabulary_entry` and `vocabulary_release_manifest` shapes. The 12 fixture cases have been aligned, including explicit entries for all five issue event kinds and a structurally valid missing-code negative case. Structural schema does not prove append-only behavior, replay, active-code membership, uniqueness, release immutability or hash validity. Those remain semantic/runtime gates; all fixtures remain NOT_RUN.


## Execution update — 22 December 2026

The 21 December matrix lists **27 ledger record families** with proposed structural branches, plus shared infrastructure branches for `issue_event`, `vocabulary_entry` and the vocabulary release-manifest artifact shape. The machine-readable registry at `fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json` maps all 27 ledger families, two shared families, ten report outputs, two artifact shapes and 43 schema branches. Its CI checker also verifies 29 record-family contracts: matching `record_type`, v2 schema version, required primary ID and closed-object semantics. The ten migration-report variants and validation-run report are separate output contracts.

Bounded execution is now present, but it is not a Decision 32 pass:

- Structural inventory: 37 fixture packs, 367 scenarios discovered and 469 embedded record instances structurally checked; 23 scenarios excluded from structural grading and 14 negative structural cases are not graded.
- Cross-record resolver: 91 fixture scenarios (89 PASS, two expected BLOCKED); this remains per-fixture, not full production-dataset resolution.
- Source relationship/assessment/lineage: 30 scenarios (11 PASS, 19 REJECT).
- Claim/assessment lineage, identity merge/split/allocation, append-only snapshot and D/A/P non-mutation each have bounded executable subsets.
- Legacy dataset source/revision references: 286 incidents, 858 unique sources, 370 unique revisions and 744 local revision-to-source references; zero duplicate or dangling references.
- All eight proposed schema files pass Draft 2020-12 meta-validation; 44 internal references are resolved and there are no external references.
- The machine-readable family registry passes: 27 ledger families, two shared infrastructure families, ten migration-report outputs, two artifact shapes and 43 schema branches mapped. This is not production approval or schema freeze.
- Production v2 graph resolution, complete incident-history registry, storage-layer append-only proof, production D/A/P operation integration, full authorization/release implementation and independent certification remain `NOT_RUN`.

Latest verified CI run #2321 passed all 35 workflow stages; GitLab backup #7819 passed. The validation report remains overall BLOCKED. Decision 32 remains FAIL / NOT YET COMPLETE; no production migration, canonical-data edit, D/A/P change, merge or release is authorized.


## Current verified execution status — 22 December 2026

This section supersedes the earlier 37-pack / 367-scenario / 469-record and 91-cross-record-scenario counts above.

- Structural inventory: 38 packs, 374 scenarios discovered, 541 embedded record instances checked; three packs / 33 scenarios excluded; 15 negative structural observations not graded; 14 explicit negative structural outcomes matched.
- Cross-record resolver: 96 scenarios (94 PASS, two BLOCKED).
- Decision 157 issue/vocabulary checker: 19/19 expected outcomes matched (six PASS, eleven REJECT, two BLOCK), including kind/payload binding, sequence/opening and exact reopening lineage, and materialized issue projection replay.
- Decision 156 JSON Pointer checker: 8/8 expected outcomes matched; production pinned-schema resolution and transformations remain NOT_RUN.
- Decisions 158–159 canonical digest checker: 12/12 expected outcomes matched (ten PASS, two REJECT), including issue_event and vocabulary_release_manifest JCS/SHA-256 vectors.
- Schema meta-validation: eight proposed Draft 2020-12 schema files valid; 44 internal references resolved, no external references. This remains proposal-level structural validation, not production schema freeze.
- Legacy reference check: 286 incidents, 858 unique sources, 370 unique revisions and 744 revision-to-source references; zero duplicates or dangling references.

Latest verified branch snapshot: commit 2526ccd0f9ddfb148f52614cab0a332d0f8cd2a9. GitHub Actions #2410 passed all 42 workflow steps; GitLab backup #7902 passed. Validation artifact ID 17506769134, SHA-256 4a0d5c555d8ba3936a753fa250c049ab9b7b42c53e3837942be4fc57d7356b60.

Production v2 graph resolution, full-history replay, storage-layer append-only proof, production D/A/P operation integration, migration execution/rollback, authorization/release implementation and independent certification remain NOT_RUN/BLOCKED. Decision 32 remains FAIL / NOT YET COMPLETE; no production migration, canonical-data edit, D/A/P change, merge or release is authorized.


## 22 December pinned-current-main lineage preflight

The earlier branch-local 286-incident / 858-source / 370-revision integrity snapshot is superseded for migration-source purposes by the pinned-current-main preflight:

- Source commit: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`.
- D=666 across 291 incidents; 866 unique source IDs; 375 unique revision IDs; 752 revision-to-source links.
- GitHub Actions #3012 passed 87/87; GitLab backup #8243 passed. Read-only preflight artifact `17525041108` passed 25/25 checks across 30 pinned inputs.
- No duplicate incident/source/revision IDs and no unresolved incident-local revision-to-source references.
- Revision IDs reconcile disjointly and exhaustively: 291 initial +75 later non-date +nine separate event-date corrections =375. The corresponding registers are 318 review-status rows +48 residual gap rows +nine event-date corrections.
- The 48-row disposition proposal exactly matches the gap register and does not alter source-register status. Five accepted P609→P616 identities reconcile to +7; the disputed third Sloviansk worker remains excluded. Six later residual revisions carry +7 in their existing historical P checkpoint transitions.
- This remains a read-only source-preservation result, not target v2 graph generation or production migration certification.
