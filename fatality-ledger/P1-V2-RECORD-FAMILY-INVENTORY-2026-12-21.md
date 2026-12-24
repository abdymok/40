# V2 RECORD-FAMILY INVENTORY AND DEPENDENCY MAP
**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Status:** AUDIT / PROPOSAL INVENTORY — NOT A FROZEN SCHEMA

## Purpose

This inventory consolidates the record families currently named across the three field-level tranches and identifies shared infrastructure dependencies. It is a navigation and completeness aid, not a claim that all fields, schemas, references or validators are complete.

## A. Families already named in the three tranches

| Family | ID prefix / identifier | Tranche | Main responsibility | Key unresolved dependencies |
|---|---|---:|---|---|
| `source` | `src_` / `source_id` | 1 | Stable publisher/source identity and metadata projection | Publication-time provenance; source metadata history; current-version projection |
| `source_version` | `srcv_` / `source_version_id` | 1 | Immutable retained/evidenced content state | Remove/deprecate `observed_at` and version-level condition as authoritative; canonical byte hashing |
| `source_observation` | `srcobs_` / `source_observation_id` | 1 addendum | Retrieval/inspection/attempt event | Controlled method/outcome registry; issue refs; exact outcome/condition semantics |
| `source_relationship` | `srrel_` / `source_relationship_id` | 1 addendum | Evidence-linked relationship between two source identities and optional exact versions | Pinned relationship vocabulary; terminal/supersession validation; separate authority/reliability/independence assessments |
| `source_assessment` | `sasm_` / `source_assessment_id` | 1 addendum | Scoped, qualitative assessment of authority, reliability or independence | Vocabulary pins; scope grammar; subject cardinality; supersession and conflict validation |
| `claim` | `clm_` / `claim_id` | 1 | Atomic evidence-assessable proposition | Contradiction links; full proposition vocabulary; incident attribution relationship |
| `claim_source_link` | `csl_` / `claim_source_link_id` | 1 | Exact source-version locator and evidentiary role | Locator registry; source independence/relationship; authority/weight separation |
| `claim_assessment` | `cas_` / `claim_assessment_id` | 1 | Reasoned, append-only assessment history | Assessment supersession projection; sufficiency and conflict handling |
| `incident_identity_decision` | `iidc_` / `incident_identity_decision_id` | 1 addendum / Decision 133 | Evidence-linked identity match, merge and split decision | Full incident-history registry; global merge/split graph; production D/A/P non-mutation integration |
| `fatality_unit` | `funit_` / `fatality_unit_id` | 2 | One evidence-supported individual death | Exact evidence-reference namespace; partition membership/cardinality |
| `count_cohort` | `coh_` / `cohort_id` | 2 | Evidence-supported aggregate count without invented identities | Cohort lineage and disjointness; membership in successor partitions |
| `count_partition` | `part_` / `partition_id` | 2 addendum / Decision 148 | Disjoint partition for count components | Pairwise disjointness, complete allocation and same-incident ownership |
| `scope_decision` | `sdec_` / `decision_id` | 2 | Explicit disposition/allocation against D snapshot | Exact evidence snapshot pin; typed refs; D=0 schema details; authority |
| `p_checkpoint` | `pchk_` / `checkpoint_id` | 2 | Historical public minimum at a dated checkpoint | Composition, unallocated/unknown components and immutable checkpoint arithmetic |
| `p_contribution` | `pcon_` / `contribution_id` | 2 | Contribution represented at a public checkpoint | Distinct additions/reclassifications/withdrawals; attribution lineage |
| `p_transition` | `ptrans_` / `transition_id` | 2 | Explicit change between P checkpoints | Component-level signed quantities, offsetting corrections, reason and evidence |
| `publication_attempt` | `pubatt_` / `publication_attempt_id` | 2 addendum / Decision 147 | Append-only publication attempt and authorization audit event | State sequencing, commit-time authorization binding and atomic pointer commit |
| `timing_assertion` | `time_` / `timing_assertion_id` | 2 | Date/time/interval/unknown temporal assertion | Inclusivity, open intervals, timezone ambiguity, source provenance |
| `revision_annotation` | `rann_` / `revision_annotation_id` | 3 | Annotation of immutable legacy revision | Revision-kind vocabulary; source pins; review authority |
| `issue` | `iss_` / `issue_id` | 3 | Stable identity/current projection of unresolved issue | Current-state projection must derive from event history |
| `legacy_mapping` | `lmap_` / `legacy_mapping_id` | 3 | Lossless source-to-target mapping/exception | Path grammar; multiple destinations; identity map; raw absence/null/empty |
| `reassessment` | `reas_` / `reassessment_id` | 3 | Explicit reassessment of prior disposition | Complete disposition taxonomy and public-correction trigger |
| `p_public_correction` | `pcorr_` / `correction_id` | 3 | Public correction distinct from internal reassessment | Link to exact P transition/checkpoint and correction notice evidence |
| `a_certification` | `acert_` / `certification_id` | 3 | Independent A-universe certification | Universe pin, reproducible calculation, independent review gates |
| `migration_reconciliation` | `mrec_` / `reconciliation_id` | 3 | Reconcile legacy and v2 representations | Ten report contracts, exact matching and exception rules |
| `review_signoff` | `review_` / `review_id` | 3 | Pinned independent review and outcome | Qualification/independence, privacy, findings and invalidation |
| `dry_run_manifest` | `dryrun_` / `dry_run_id` | 3 | Pinned dry-run execution and acceptance evidence | Runtime/config pins, reports, actual result hashes and rollback proof |

**Count:** 27 ledger record families are named in the current tranches/addenda and mapped in `fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json`. The shared infrastructure families `issue_event` and `vocabulary_entry` are tracked separately; the `vocabulary_release_manifest` is an artifact-shape contract, not an additional ledger record family. This is an inventory of documented families, not a claim that the model is frozen or complete.

## B. Shared infrastructure proposed but not yet approved as normative

| Proposed family / artifact | Purpose | Status |
|---|---|---|
| `issue_event` | Append-only issue lifecycle events; current issue state derived by replay | Proposed structural schema and bounded fixtures exist; event-chain sequence, projection replay and payload-by-kind semantic validation remain open |
| `vocabulary_entry` | Immutable definitions for versioned controlled vocabulary codes | Proposed structural schema and bounded fixtures exist; release uniqueness, canonical hash verification and historical-code interpretation remain open |
| vocabulary release manifest | Pins namespace versions, entry IDs and content hashes to a dataset/schema release | Proposed artifact-shape branch exists; release immutability, canonical digest and consumer pin enforcement remain open |
| source publication-time claim/provenance | Prevents observation time being mistaken for publisher time | Approved design uses the existing `claim` and `timing_assertion` families; bounded fixtures exist, while projection/semantic validation remains open |
| source relationship / independence record | Distinguishes mirrors, reposts, syndication and independent reporting | `source_relationship` and `source_assessment` now have proposed schemas and bounded lineage fixtures; global reference resolution and complete independence adjudication remain open |
| incident identity/lineage records | Matching, merge/split and unresolved identity outcomes | `incident_identity_decision` has a proposed schema and merge/split/allocation/lineage fixtures; the complete incident-history registry and production operation integration remain NOT_RUN |
| actor/authorization and audit records | Authenticated accountability, RBAC and protected actions | Separate security/operations specification required |

## C. Global invariants every family must satisfy

1. Every persisted record has a pinned schema version, record type and stable unique ID.
2. References are typed, resolve within the pinned dataset, and cannot silently cross record families.
3. Immutable evidence and decision history is append-only; projections are reproducible from authoritative history.
4. Event time, source publication time, event/death time and ledger recording time are distinct concepts.
5. Unknown, absent, null, empty, zero and false remain distinct where source semantics distinguish them.
6. No arithmetic residual becomes a synthetic person, cohort, allocation or disposition.
7. Source status, claim assessment, scope disposition and public publication are separate decisions.
8. D, A and P remain distinct and are never silently derived from one another.
9. No injury record family or injury metric is introduced.
10. Operational/security/API/release controls belong in separate policy and architecture artifacts, not as improvised fatality fields.

## D. Completeness findings

- Tranche 1's shared `record_type` list and the historical `source_version.observed_at` / version-level `source_condition` treatment still require a consolidated editorial reconciliation; the current schemas and fixtures should not be mistaken for a frozen field-level bundle.
- Tranche 2's D=0 and partition direction has proposed structural schemas and bounded semantic fixtures; cohort/unit non-overlap, same-incident ownership and allocation arithmetic remain open semantic gates.
- P checkpoint composition and P-transition component arithmetic remain unresolved and unapproved.
- Tranche 3 defines an `issue` record but not the complete issue-event payload contract; the maintainer has approved the `issue_event` design direction, while event-specific payload schemas and integrity implementation remain open.
- The maintainer has approved the immutable vocabulary registry/release-manifest design direction; exact entry and manifest schemas remain to be specified.
- There is no frozen consolidated JSON Schema bundle or complete eight-phase production validator. Stable error codes are approved as a design catalogue, and bounded CI execution evidence exists, but full semantic coverage and production integration remain open.

## E. Next closure sequence

1. Freeze exact payload-by-kind semantics for `issue_event`, vocabulary release/consumer pins and publication-time provenance.
2. Consolidate all 27 ledger families plus the two shared infrastructure families into one authoritative field catalogue and global reference graph.
3. Extend source relationship and incident identity lineage from bounded fixtures to the complete pinned dataset.
4. Close P checkpoint composition and component-level P transition semantics.
5. Freeze exact JSON Schemas, stable error codes and requirement-to-fixture mapping.
6. Execute all remaining fixtures and production-level integration checks in isolated test infrastructure; retain run evidence.
7. Independent review against exact artifact pins; only then reconsider Decision 32 and the separate implementation gate.

No production data, validators, migration, D/A/P values, public outputs, merge or release are changed or authorized.


## F. Publication-time provenance status

The approved publication-time model uses the existing `claim` and `timing_assertion` families together, adds `publication_time` to the proposition vocabulary, and removes independently writable `published_at` / `published_date` fields from canonical `source`. Ten synthetic fixtures are in `fixtures/v2-evidence-model/publication-time-fixtures-v0.1.0-proposed.json`; they remain unexecuted. The `timing_assertion` family is already counted among the 27 named ledger families.


## Decision 128 — publication-time representation approved

The maintainer approved the claim-only publication-time model on 21 December 2026. `published_at` and `published_date` are not canonical v2 source fields. Publication time is represented by a `publication_time` claim and linked `timing_assertion`; any source-level display is a read-only projection. Conflicting assertions remain visible and are not auto-resolved. Exact reference typing and projection schema remain open for consolidation. This is approved design direction, not production/migration/merge/release authorization.


## Decision 129 — reference typing approved

The maintainer approved Decision 129 on 21 December 2026. Fixed-target references use simple IDs with strict type/namespace checks; multi-target references and multi-family arrays use typed objects containing exactly `record_type` and `record_id`. No mixed representation or prefix-based type inference is permitted for multi-family fields. Publication-time source and claim-source-link references are fixed-target strings. This rule is to be applied across the field catalogue and global reference graph. It remains a design/specification approval, not production or migration authorization.

## Decision 130 — external locator contract approved

The maintainer approved a shared `evidence_locator` object for external URLs, Git commits, archive objects and artifacts. It has exactly five fields: `locator_type`, `locator_value`, `content_digest`, `captured_at` and `source_version_id`. External locators are distinct from typed ledger-record references and from precise passage locators inside a source version. The tranche-1 `source.preserved_copy_ref` uses this object or null; tranche-2 P publication evidence fields use arrays of these objects. The publication-time design remains approved, not pending. No production or migration authorization follows.
## Decision 131 — source relationship and independence record

**Maintainer approval: 21 December 2026.** Add a proposed `source_relationship` record family to document evidenced relationships between two stable source records. It distinguishes direct mirrors, republications, syndication, translations, quotations, derivative reporting and shared/unknown origins. Relationship assertions preserve direction where evidenced and explicitly preserve unknown direction. The record is append-only and does not create independent corroboration by itself. It must not mechanically alter claim assessment, source authority or reliability. The family is a proposal for the next field-level revision; exact schema and fixtures are in the tranche-1 successor proposal. No production or migration authorization is implied.

## Decision 131 — source relationship inventory update

`source_relationship` is added as the 23rd named family. It is a proposed append-only, evidence-linked assertion with explicit direction and status. It does not implement a source-independence score or authority/reliability ranking.

## Decision 132 — source assessment family inventory update

Add `source_assessment` (`sasm_` / `source_assessment_id`) as a proposed append-only record family for scoped, qualitative authority, reliability and independence assessments. The family keeps these dimensions separate, evidence-linked and reasoned. It introduces no numeric score or automatic claim weighting. Exact field contract is in tranche-1 successor §16; fixtures and executable schema remain outstanding.

## Decision 132 — source assessment inventory update

`source_assessment` is added as the 24th named family. It records separate, scoped and qualitative authority, reliability and independence assessments. No numeric or ordinal score or automatic claim weighting is introduced.


## Decision 133 — incident identity decision family inventory update

Add `incident_identity_decision` (`iidc_` / `incident_identity_decision_id`) as the 25th named record family. It records explicit evidence-linked match, merge and split decisions with stable predecessor/successor incident references, rationale, qualitative confidence, status and claim/evidence allocation. It is append-only; predecessor incident records and histories remain resolvable. No automatic D/A/P effects are permitted.


## Execution update — 22 December 2026

The 21 December inventory remains the design catalogue. Its proposed family count and unresolved infrastructure dependencies are not replaced by the following bounded execution results:

- PR #384 remains open, draft and unmerged; no production migration is authorized.
- 37 fixture packs, 367 scenarios and 469 embedded record instances are in the current structural inventory. 23 scenarios are excluded from structural grading and 14 negative structural cases are not graded.
- Proposed structural/semantic coverage now includes bounded source-version, source-relationship, source-assessment, claim/claim-assessment and incident-identity lineage checks.
- The source relationship/assessment/lineage subset executes 30 scenarios (11 PASS, 19 REJECT); the claim-lineage subset executes six scenarios; identity merge/split and allocation have dedicated semantic tests.
- Append-only snapshot comparison covers claims, claim assessments, source versions, source assessments, source relationships and source observations (13 scenarios, six PASS, seven REJECT). This is synthetic snapshot comparison, not proof of storage-layer immutability.
- The canonical legacy dataset graph is checked read-only: 286 incidents, 858 unique source IDs, 370 unique revision IDs and 744 revision-to-source references, with no duplicate or dangling references.
- D/A/P non-mutation has a ten-scenario synthetic contract subset (four PASS, five REJECT, one BLOCKED); production operation integration remains NOT_RUN.
- The bounded cross-record resolver covers 91 fixture scenarios (89 PASS, two expected BLOCKED). Full v2 production graph resolution and the complete incident-history registry remain NOT_RUN.
- All eight proposed JSON Schemas pass Draft 2020-12 meta-validation (44 internal references checked, no broken or external references). The schemas remain proposed and are not production-frozen.
- The machine-readable family registry maps 27 ledger families, two shared infrastructure families, ten migration-report outputs, two artifact shapes and 43 schema branches. CI verifies 29 family contracts for matching record type, schema version 2.0, required primary ID and `additionalProperties=false`; field-level completeness and semantic completeness remain separate gates.
- Decision 32 remains FAIL / NOT YET COMPLETE. The full 27-family model, approved shared infrastructure, global reference graph, production append-only proof, migration, authorization/release controls and independent certification remain open gates.


## Execution update — 22 December 2026

The 21 December inventory has been reconciled to **27 ledger record families**, plus two shared infrastructure record families. The ten migration-report outputs and validation-run report remain separate artifact contracts.

The current bounded execution evidence is recorded in `P1-V2-EXECUTION-CHECKPOINT-2026-12-22.md`: 37 fixture packs, 367 scenarios discovered, 469 embedded record instances structurally checked; 91 fixture-level cross-record scenarios; 30 source relationship/assessment/lineage scenarios; 13 append-only snapshot scenarios; ten synthetic D/A/P non-mutation scenarios; and the read-only legacy dataset source/revision graph.

These results do not certify the full 27-family model, full production v2 graph, production storage immutability, D/A/P operation integration or migration readiness. Decision 32 remains FAIL / NOT YET COMPLETE. PR #384 remains draft and unmerged.
