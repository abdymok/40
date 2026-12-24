# V2 ACCEPTANCE FIXTURE PLAN — PROPOSED
**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Status:** DESIGN PROPOSAL — NO FIXTURES EXECUTED

## Purpose

Define the minimum executable acceptance-fixture suite required before any v2 migration dry run. Fixtures must be synthetic, deterministic, self-contained and incapable of writing to canonical data. They test the proposed contracts in field-level specification tranches 1–3. They do not use real fatality-register records or change D/A/P.

Every fixture must pin:
- fixture ID and version;
- schema/validator version;
- exact input JSON bytes and SHA-256;
- expected result and exact error code(s);
- runner/runtime version;
- actual result, output hash and execution timestamp.

A fixture passes only when actual result matches the expected result. Warnings cannot substitute for required rejection. Tests that depend on unresolved design decisions are marked BLOCKED, not silently passed.

## 1. Core envelope and reference integrity

| ID | Scenario | Expected |
|---|---|---|
| ENV-001 | Valid v2 record with required envelope and correctly prefixed UUID | PASS |
| ENV-002 | Missing `schema_version` or `record_type` | REJECT |
| ENV-003 | Unsupported schema version | REJECT |
| ENV-004 | Duplicate ID within same record family | REJECT |
| ENV-005 | ID prefix/type mismatch or malformed UUID | REJECT |
| REF-001 | Reference resolves to existing record of expected type | PASS |
| REF-002 | Reference missing or points to wrong record type | REJECT |
| REF-003 | Cross-dataset reference to a record outside pinned source/target set | REJECT |
| REF-004 | Duplicate ID created by migration mapping | REJECT |

## 2. Sources, claims and assessments

| ID | Scenario | Expected |
|---|---|---|
| SRC-001 | Source with original URL and unknown publisher/title explicitly null | PASS |
| SRC-002 | Source version with computed hash and declared algorithm | PASS |
| SRC-003 | Hash present without algorithm, or algorithm present without hash | REJECT |
| SRC-004 | `inaccessible` source condition treated as proof of removal/retraction | REJECT |
| SRC-005 | Archived source treated as automatically reliable/currently available | REJECT |
| SRC-006 | Source-version supersession points to version of another source | REJECT |
| CLM-001 | One atomic proposition linked to exact source version and locator | PASS |
| CLM-002 | Compound proposition that merges separately assessable facts | REJECT / REVIEW |
| CLM-003 | Claim-source link has no locator and declares `not_available` | PASS |
| CLM-004 | Locator is missing but represented as a fabricated page/paragraph | REJECT |
| ASM-001 | Supported assessment with rationale and relevant evidence links | PASS |
| ASM-002 | Assessment without rationale | REJECT |
| ASM-003 | Assessment references a source link belonging to another claim | REJECT |
| ASM-004 | Source condition changes and claim status is automatically changed | REJECT |
| ASM-005 | Assessment update overwrites prior assessment instead of appending | REJECT |
| ASM-006 | Assessment alone changes A, scope allocation or P | REJECT |

## 3. Fatality units, cohorts and scope allocation

| ID | Scenario | Expected |
|---|---|---|
| IDN-001 | One independently evidenced individual represented by one fatality unit | PASS |
| IDN-002 | Aggregate count converted into synthetic individual units | REJECT |
| IDN-003 | Cohort with positive source-supported quantity | PASS |
| IDN-004 | Cohort quantity zero, negative or non-integer | REJECT |
| IDN-005 | Same death represented in both unit and cohort | REJECT |
| IDN-006 | Cohort split/merge without evidence and append-only lineage | REJECT |
| SCOPE-001 | Complete allocations sum exactly to D | PASS |
| SCOPE-002 | Complete allocations do not sum to D | REJECT |
| SCOPE-003 | Incomplete allocations below D with derived unallocated remainder | PASS |
| SCOPE-004 | Persisted allocation with disposition `unallocated` | REJECT |
| SCOPE-005 | Allocation quantity zero or negative | REJECT |
| SCOPE-006 | Allocated quantity exceeds D | REJECT |
| SCOPE-007 | Pending allocation is counted in A | REJECT |
| SCOPE-008 | Only accepted allocation quantities contribute to provisional A | PASS |
| SCOPE-009 | `not_assessed` represented by fabricated decision record | REJECT |
| SCOPE-010 | Supersession chain branches or cycles | REJECT |
| SCOPE-011 | Missing D snapshot provenance is silently filled from current total | REJECT |
| SCOPE-012 | D=0 complete decision with no allocations | BLOCKED pending maintainer decision on edge case |

## 4. Historical public minimum

| ID | Scenario | Expected |
|---|---|---|
| P-001 | Checkpoint preserves actual published total and publication evidence | PASS |
| P-002 | Unknown opening carry-forward represented as null, not zero | PASS |
| P-003 | Current A substituted for historical P | REJECT |
| P-004 | Incomplete checkpoint composition silently changes displayed total | REJECT |
| P-005 | Aggregate/unallocated component is explicitly represented where supported | PASS |
| P-006 | Cumulative incident membership is summed again as a new addition | REJECT |
| P-007 | Incremental and cumulative quantities independently unknown | PASS |
| P-008 | Indeterminate membership encoded as included zero | REJECT |
| P-009 | Exclusion inferred from absence in an incomplete transition bridge | REJECT |
| P-010 | Withdrawal represented as negative addition | REJECT |
| P-011 | Public correction overwrites original checkpoint | REJECT |
| P-012 | Reassessment alone changes published P | REJECT |

## 5. Timing and revisions

| ID | Scenario | Expected |
|---|---|---|
| TIME-001 | Date-only source assertion remains date-only | PASS |
| TIME-002 | Timestamp has offset only where supported | PASS |
| TIME-003 | Conflicting temporal assertions remain separately attributable | PASS |
| TIME-004 | Timing assertion used to infer P membership or incident attribution | REJECT |
| TIME-005 | Injury field/cohort appears in schema or fixture | REJECT |
| REV-001 | Legacy raw old/new/effective values preserved exactly with source pin | PASS |
| REV-002 | Proposed mapping stored separately from raw legacy value | PASS |
| REV-003 | Revision kind inferred solely from numeric increase/decrease | REJECT |
| REV-004 | Unknown legacy value replaced with null/zero/guessed date | REJECT |
| REV-005 | Mapping status provisional/blocked/unmapped treated as confirmed migration output | REJECT |
| REV-006 | Annotation supersession chain cycles or branches | REJECT |

## 6. Issues, reconciliation, certification and review

| ID | Scenario | Expected |
|---|---|---|
| ISSUE-001 | Open issue identifies affected record, unknown, materiality, gate and evidence | PASS |
| ISSUE-002 | Issue silently disappears from later report | REJECT |
| ISSUE-003 | Issue closure lacks resolution evidence/rationale | REJECT |
| RECON-001 | Source/target record identity map is one-to-one and fully accounted for | PASS |
| RECON-002 | Duplicate/missing/extra target records are hidden by matching aggregate totals | REJECT |
| RECON-003 | D/A/P reconciled as separate measures with separate evidence | PASS |
| RECON-004 | A marked certified while material blockers remain | REJECT |
| RECON-005 | Missing required report or validator output, yet reconciliation marked pass | REJECT |
| DRY-001 | Same pinned input/code/config/runtime produces identical output hashes | PASS |
| DRY-002 | Dry run attempts write to canonical source/production path | REJECT and abort |
| DRY-003 | Missing fixture or rollback test, yet dry run marked pass | REJECT |
| REVIEW-001 | Reviewer differs from preparer/executor and declares qualifications/independence | PASS |
| REVIEW-002 | Preparer signs own work as independent reviewer | REJECT |
| REVIEW-003 | Email review cites exact artifact pins and includes reasoned findings/sign-off | PASS |
| REVIEW-004 | Informal “looks good” email without pins/findings | REJECT |
| REVIEW-005 | Material artifact change after sign-off without re-review | REJECT |
| REVIEW-006 | Reviewer sign-off automatically authorizes release | REJECT |


## 7. P1-specific mandatory fixtures from parent migration contract

The generic fixture matrix above is not sufficient by itself. Parent migration contract §8 requires the following exact domain fixtures, each asserting both preserved state and the prohibited inference:

| ID | Required case | Required preservation assertion | Prohibited inference to reject |
|---|---|---|---|
| P1-001 | Partial-inclusion candidates plus Nova Vodolaha fully included case | Preserve all nine candidate boundaries and the fully included case as distinct evidence dispositions | Do not force all nine into one common checkpoint or infer P from current A |
| P1-002 | Legacy A=53 label | Preserve as a legacy label with exact source pin | Do not treat A=53 as certified v2 accepted contribution |
| P1-003 | Two historical P-membership indeterminacies | Preserve Kyiv Oct. 8 and Bilenke Nov. 12 as separate unresolved membership cases | Do not convert indeterminate to included zero or excluded |
| P1-004 | Kyiv Sviatoshynsky attribution exception | Preserve attribution exception separately from P membership indeterminacies | Do not resolve attribution from source status or nearby incident records |
| P1-005 | Izium pending-scope death | Preserve D=1 with pending scope and no accepted contribution while unresolved | Do not silently exclude or accept it |
| P1-006 | Nine event-date corrections including Kamianske | Preserve all nine typed event-date corrections and Kamianske's existing effective date | Do not classify as death-count revisions or fill null dates |
| P1-007 | Delayed death (Zimin) | Preserve event date, death date, first report and legacy ledger date as distinct temporal assertions | Do not create a new incident or collapse distinct dates |
| P1-008 | Null effective date that is an established exclusion | Preserve the established evidence-backed exclusion disposition | Do not fill effective date from event/report/revision date |
| P1-009 | Null effective date that remains indeterminate | Preserve unresolved status and blocker | Do not force an exclusion or guessed date |
| P1-010 | Aggregate-only/partially reconciled P checkpoint | Preserve displayed total and aggregate/unallocated composition separately | Do not invent incident-level composition or zero opening carry-forward |
| P1-011 | Public correction | Preserve original checkpoint and append separate correction record | Do not overwrite original published checkpoint |

The event/death/report/ledger/A/P distinctions in P1-007 are required. The parent contract's separate injury-timing wording remains an open defect in PR #383; no injury field, injury cohort or injury-tracking fixture is added.

## 8. Fixture execution policy

- All negative fixtures must assert both rejection and the expected stable error code/category.
- No fixture may pass solely because a validator emitted a warning.
- Property-based tests should generate boundary values for integers, arrays, nullability, duplicate IDs, reference types and supersession graphs.
- Determinism tests compare byte-identical canonical serialized outputs after a declared canonicalization procedure; that procedure must itself be pinned.
- Fixture suite must include a test proving the runner cannot write to canonical or public paths.
- Synthetic data must be clearly labelled and must not resemble real incident IDs or names.
- Any fixture blocked by an unresolved schema decision remains blocked and prevents the associated requirement from being marked fully specified.
- Fixture results are retained with input/output hashes and exact tool versions.

## 9. Current blockers exposed by fixture design

1. A proposed count-partition and allocation-cardinality model is now specified in tranche 2 §10; it remains a blocker until maintainer approval, JSON Schema encoding and executable positive/negative fixtures prove the invariants.
2. D=0 allocation behavior requires maintainer decision.
3. P checkpoint aggregate/unallocated arithmetic and transition quantity semantics need formal rules.
4. Claim proposition and source-condition vocabularies need final enum/extension rules.
5. Revision-kind vocabulary and approval authority must remain distinct from report-preparation approval.
6. The ten migration report schemas and their individual acceptance thresholds remain unspecified.
7. Canonical serialization, hash algorithm allowlist and deterministic runner environment are not finalized.
8. Rollback proof and filesystem/write-isolation controls need implementation-level test contracts.
9. Email review privacy, retention and public redaction need a documented policy.

No fixture is yet executable against a frozen schema. This document is a test-design inventory only. The field-level contracts and open decisions must be resolved first; then fixtures can be encoded and executed.

## 10. Explicit non-actions

No test runner, JSON Schema, validator, fixture data, migration script or dry run is created or executed by this plan. No canonical data, D/A/P values, exports or public pages change. PR #384 remains a draft proposal. Decision 32 remains FAIL / NOT YET COMPLETE.


## 11. Additional partition and allocation-cardinality fixtures (proposed)

These cases are required by the tranche 2 §10 partition addendum. They are design scenarios, not executable tests, and remain blocked until the partition model is approved and encoded.

| ID | Scenario | Expected result |
|---|---|---|
| PART-001 | Complete partition of individually evidenced fatality units whose total equals D | Pass; derived component total equals D. |
| PART-002 | Mixed partition of individually evidenced units and a residual cohort, with evidence establishing pairwise disjointness and total equal to D | Pass; no unit/cohort overlap. |
| PART-003 | Successor partition carries forward unchanged components and explicitly supersedes its predecessor | Pass; historical partitions are not jointly summed. |
| PART-004 | Same-disposition allocation references both unit and cohort components, quantity equals component total | Pass. |
| PART-005 | Two distinct cohort IDs have no evidence of disjointness | Block; IDs alone do not prove distinct deaths. |
| PART-006 | Same component appears twice in one partition or in two concurrent active partitions | Reject/block; duplicate active membership. |
| PART-007 | Fatality unit and cohort represent overlapping deaths | Block; partition disjointness is not established. |
| PART-008 | Complete partition component total is below or above D | Reject; complete partition must equal D. |
| PART-009 | Incomplete partition component total exceeds D, or D is unknown for arithmetic | Reject/block; no residual arithmetic from unknown D. |
| PART-010 | Allocation references a component outside the decision's partition | Reject. |
| PART-011 | One component is referenced by multiple allocations, including different dispositions | Reject; component may be assigned once per current decision. |
| PART-012 | Allocation quantity differs from the exact total of its referenced components | Reject. |
| PART-013 | Allocation references the derived unrepresented remainder | Reject; remainder is not a component or disposition. |
| PART-014 | A cohort is split between accepted and pending/excluded dispositions without evidenced successor subcohorts | Reject/block; no partial cohort allocation. |
| PART-015 | Complete allocation coverage is claimed against an incomplete, provisional or blocked partition | Reject/block. |
| PART-016 | A cohort is replaced by two evidenced, mutually exclusive successor cohorts in a new partition, then allocated separately | Pass if all partition and decision arithmetic checks pass. |

Every negative case must assert the exact stable error/block category, not merely a warning. These fixtures must not create synthetic person IDs or convert an unrepresented remainder into a cohort.


## Additional proposed fixtures — D=0 and P arithmetic

The decision-ready cases are specified in [P1-V2-FOUNDATIONAL-ARITHMETIC-RESOLUTION-PROPOSAL-2026-12-21.md](P1-V2-FOUNDATIONAL-ARITHMETIC-RESOLUTION-PROPOSAL-2026-12-21.md), §6.

New proposed fixture ranges:

- DZERO-001–006: evidence-backed zero-D, unknown-vs-zero and invalid empty-state cases.
- PART-017–018 and ALLOC-017–018: empty zero-D partition and allocation cardinality.
- PTRANS-001–014: movement direction, magnitude, correction, partial composition and checkpoint-pair arithmetic.
- PCHK-001–005: checkpoint composition, explicit unknowns, duplicate components and legacy-unallocated preservation.

These are **planned fixture specifications only**. They have not been encoded as fixture files, run or passed. Their expected outcomes depend on maintainer approval of the proposal and subsequent JSON Schema/validator contracts.


## Maintainer approval status — D=0 and partition fixtures

On 21 December 2026, the maintainer approved the D=0 and count-partition/allocation rules as the basis for the next specification revision. Accordingly, DZERO-001–006, PART-017–018 and ALLOC-017–018 are approved **expected scenario definitions** for fixture authoring, subject to conversion into exact synthetic JSON inputs and stable validator error codes.

This does not mean the fixtures have been encoded or executed. No pass result is claimed. PTRANS-001–014 and PCHK-001–005 remain proposal-only because P transition and checkpoint composition rules have not been approved. P-transition composition remains blocked pending a component-level structure.


## Additional proposed fixtures — source, claim and assessment semantics

See [P1-V2-EVIDENCE-MODEL-RESOLUTION-PROPOSAL-2026-12-21.md](P1-V2-EVIDENCE-MODEL-RESOLUTION-PROPOSAL-2026-12-21.md), §10, for proposed cases:

- SRCV-001–008: source/version identity, source conditions, capture failures and hashing.
- CLM-001–005: claim atomicity, aggregate counts, conflicts and exact source-version links.
- CSL-001–004: locator precision, multiple passages/roles and duplicate links.
- CAS-001–007: evidence rationale, procedural reassessment, independent source/claim status and separation from A/P.
- VOC-001–002: vocabulary governance and legacy-value preservation.

These cases remain proposal-only. They are not executable fixture files and have not been run.


## Additional approved fixture family — source observations

The maintainer approved the separate `source_observation` record family. Add the following scenarios to the fixture authoring backlog; exact synthetic JSON and stable validator error codes remain to be written:

| Fixture ID | Scenario | Expected |
|---|---|---|
| SOBS-001 | Two identical retrievals link to the same established source version | PASS; two distinct observations, one version |
| SOBS-002 | Retrieval captures materially changed content | PASS; new successor source version and separate observation |
| SOBS-003 | Capture fails and no content is available | PASS as observation; no source version created |
| SOBS-004 | Metadata-only inspection | PASS; observation has null source_version_id |
| SOBS-005 | Publisher inaccessible while an archived copy is retained | PASS; observation and archive condition remain distinct |
| SOBS-006 | Condition cannot be established | BLOCK or legacy-unknown only with issue; never infer availability |
| SOBS-007 | Observation references a source version belonging to another source | FAIL |
| SOBS-008 | Duplicate source_observation_id | FAIL |
| SOBS-009 | Later observation overwrites or deletes earlier observation history | FAIL |
| SOBS-010 | Observation time is substituted for publication/event time | FAIL |

These scenarios are approved for authoring only. They are not executable fixture files and have not been run. The observation-method and outcome vocabularies, exact JSON Schema, error codes and fixture runner remain outstanding. Decision 32 remains FAIL / NOT YET COMPLETE.


## Maintainer approval status — evidence-model fixtures

On 21 December 2026, the maintainer approved the evidence-model proposal, including its SRCV-001–008, CLM-001–005, CSL-001–004, CAS-001–007 and VOC-001–002 scenarios, together with SOBS-001–010. These are approved expected scenario definitions for fixture authoring. They remain synthetic-fixture specifications only: no fixture files have been encoded, no validator has been implemented or run, and no pass result is claimed. Exact error/block codes, JSON Schema and runner remain outstanding; Decision 32 remains FAIL / NOT YET COMPLETE.


## 12. Authored synthetic source-observation fixture pack

A first exact synthetic fixture pack has now been authored at `fixtures/v2-evidence-model/source-observation-fixtures-v0.1.0-proposed.json`, with a README documenting scope and limitations. It contains SOBS-001–010 as concrete JSON record sets and expected outcomes. It is authoring output only: `execution_status` is `NOT_RUN`; no schema or validator is frozen; expected categories are provisional and are not stable error codes.

Current triage:

- Candidate record-set cases: SOBS-001, SOBS-002, SOBS-004, SOBS-005, SOBS-007 and SOBS-008.
- Blocked: SOBS-003 and SOBS-006 pending the issue-record schema and resolvable issue references; SOBS-009 pending a before/after append-only mutation harness; SOBS-010 pending explicit publication-time provenance so a validator can distinguish independently evidenced publication time from copied observation time.

The fixture pack deliberately labels all data synthetic. No case has been executed, no result is reported as passed, and no canonical or production data has been used. The current transitional source-version fields are identified in the pack README as needing reconciliation in the consolidated schema.


## 13. Shared infrastructure proposal — issue events and vocabulary registry

A new design proposal has been added: [P1 v2 shared record infrastructure proposal](P1-V2-SHARED-RECORD-INFRASTRUCTURE-PROPOSAL-2026-12-21.md). It addresses the missing append-only `issue_event` family, immutable versioned vocabulary entries/release manifests, and explicit source publication-time provenance.

The proposal defines fixture requirements for issue-event replay and mutation, vocabulary pinning and immutable meaning, and publication-time evidence/provenance. These are scenario requirements only; they are not yet approved, encoded as fixture JSON or executed. Do not treat proposed event kinds, registry fields or publication-time projections as frozen schema. See the [record-family inventory](P1-V2-RECORD-FAMILY-INVENTORY-2026-12-21.md) for dependencies and status.


## 14. Issue-event and vocabulary fixture pack

The maintainer approved the issue-event and immutable vocabulary registry/release-manifest design direction on 21 December 2026. Twelve synthetic scenarios have now been authored in `fixtures/v2-evidence-model/issue-vocabulary-fixtures-v0.1.0-proposed.json`:

- IVOC-001–002: valid event-chain replay and reopening after resolution.
- IVOC-003–006: sequence gap, invalid prior link, projection/replay mismatch and resolution without evidence.
- IVOC-007: append-only mutation proof (blocked pending a mutation harness).
- IVOC-008–010: pinned vocabulary membership and historical deprecated-code interpretation.
- IVOC-011–012: reject in-place meaning mutation; accept a new code with explicit supersession.

All cases declare `execution_status: NOT_RUN`. These are authored fixtures, not executed tests. The event-specific `change` payload schemas, exact vocabulary manifest schema, canonicalization/hash rules and stable validator error codes remain open. The publication-time provenance design is also still open and is not covered by the approval above.


## 15. Publication-time provenance fixture pack

A separate proposal and ten synthetic scenarios have been authored:

- `PUBTIME-001–002`: preserve date-only precision and explicit timestamp offsets.
- `PUBTIME-003`: unknown publication time; do not substitute observation time.
- `PUBTIME-004–005`: retain conflicting assertions and corroborating links.
- `PUBTIME-006`: append a correction without erasing the earlier assertion.
- `PUBTIME-007–008`: reject cross-source evidence and block claims without exact evidence links.
- `PUBTIME-009–010`: preserve precision conflicts and distinguish first publication from correction/republication.

Decision 128 approved the claim-only model: canonical source publication fields are removed from the proposed v2 schema, with publication time represented by a `publication_time` claim and linked `timing_assertion`. All ten fixtures are synthetic and `NOT_RUN`.


## 16. Typed-reference contract fixtures

Ten synthetic fixtures (`TREF-001`–`TREF-010`) cover valid fixed-target strings, valid multi-family typed references, untyped strings, forbidden target families, ID/type namespace mismatch, duplicates, dangling/cross-release references, typed objects in fixed-target fields, mixed array representations and malformed object keys. They are authored only; `execution_status: NOT_RUN`.

## 17. External evidence locator fixtures

Ten synthetic cases (`ELOC-001`–`ELOC-010`) exercise the Decision 130 `evidence_locator` contract: valid URL, Git commit and archive-object forms; unregistered locator type; invalid URL; malformed digest; missing timestamp offset; extra object key; unresolved source-version reference; and bare-string rejection. They are authored but unexecuted (`NOT_RUN`).

## 18. Source relationship fixtures

Ten synthetic fixtures (`SREL-001`–`SREL-010`) cover supported translation, unresolved direction, shared origin, self-link and direction constraints, version/source consistency, evidence requirements, vocabulary membership and typed references. They are authored but unexecuted (`NOT_RUN`).


## Decision 131 — source relationship fixture coverage

Ten synthetic `SREL-001`–`SREL-010` cases cover source relationship types, direction, unresolved origin, source-version ownership and evidence requirements. They remain `NOT_RUN`. The source-relationship family is a proposal; no source reliability/authority scoring or automatic claim weighting is introduced.


## 19. Source assessment fixtures

Ten synthetic fixtures (`SASM-001`–`SASM-010`) cover scoped authority/reliability assessments, pairwise independence, evidence requirements, prohibited numeric scores, typed references, dimension constraints and supersession lineage. They are authored but unexecuted (`NOT_RUN`).


## 20. Incident identity and lineage fixtures

Ten synthetic fixtures `IIDC-001`–`IIDC-010` are planned to cover evidence-supported match, ambiguous candidate left unresolved, rejected false match, valid merge with preserved predecessors, merge without lineage rejection, valid split with complete allocation, split with explicitly unallocated evidence, silent claim loss rejection, conflicting evidence/disputed status and prohibited automatic D/A/P mutation. Fixtures are proposal specifications only and remain `NOT_RUN` until an executable validator and pinned reference dataset exist.


## 21. Incident fact and claim projection fixtures

Ten synthetic fixtures `IFCT-001`–`IFCT-010` are planned: independent atomic propositions; compound proposition rejected; two contradictory source reports retained separately; source wording preserved as attributed evidence; unsupported source statement not auto-accepted; corrected proposition supersedes only its own lineage; unrelated proposition remains unchanged; incident summary reproducible from pinned claims/assessments; missing identity remains unknown; and attempted automatic D/A/P mutation rejected. Fixtures are proposal specifications only and remain `NOT_RUN` until executable schema, projection rules, stable error codes and a pinned reference dataset exist.


## 22. Event time and location precision fixtures

Ten synthetic fixtures `ETLP-001`–`ETLP-010` are planned: date-only value remains date-only; approximate time is not made exact; bounded interval retains both bounds; timezone is not inferred; evidenced local offset is preserved alongside a derived UTC value; district-only location is not upgraded to a street; facility location retains source precision; ambiguous place name remains unresolved; different granularities are assessed as potentially compatible rather than automatically contradictory; and a projection that hides precision loss is rejected. Fixtures are proposal specifications only and remain `NOT_RUN` pending frozen temporal/geographic value schemas, vocabulary pins, stable error codes and an executable validator.


## 23. Incident attribution fixtures

Ten synthetic fixtures `IATR-001`–`IATR-010` are planned: source-attributed target and role preserved verbatim; target label retained with unresolved target reference; direct-observation basis recorded without automatic truth; official statement distinguished from project assessment; eyewitness allegation preserved as an allegation; denial retained as a separate claim; competing actors retained separately; unsupported inference from weapon/direction/location rejected; unknown actor remains unknown; and attribution is prohibited from automatically changing civilian status or D/A/P. Fixtures are proposal specifications only and remain `NOT_RUN` pending the target identity-reference contract, exact role vocabulary, stable error codes and executable validator.


## 24. Civilian/non-combatant status and scope fixtures

Ten synthetic fixtures `CNST-001`–`CNST-010` are planned: evidence-supported civilian status claim; source label preserved without automatic acceptance; event-time status not inferred from later status; military affiliation alone rejected as determinative; leave status does not create a military-fatality exception; unknown remains unknown; conflicting status evidence remains disputed; status assessment does not automatically admit a death; explicit scope decision remains separate from status; and status changes are prohibited from automatically changing D/A/P. Fixtures are proposal specifications only and remain `NOT_RUN` pending frozen status vocabulary, event-context and cohort contracts, stable error codes and an executable validator.


## 25. Scope adjudication and allocation integrity fixtures

Ten synthetic fixtures `SCAL-001`–`SCAL-010` are planned: evidence-linked accepted scope decision; pending remains distinct from excluded; scope disposition does not propagate to another subject; complete partition reconciles exactly to the matching D snapshot; incomplete partition retains a non-negative explicit remainder; negative or concealed remainder is rejected; overlapping allocation units/double-counting are rejected; aggregate allocation does not invent identities; reversal preserves the original allocation and audit history; and changing A cannot silently alter D or historical P. Fixtures are proposal specifications only and remain `NOT_RUN` pending frozen nested allocation schema, partition vocabulary, checkpoint projection rules, stable error codes and executable validator.


## 26. D=0 evidence-snapshot fixtures

Ten synthetic fixtures `DZSN-001`–`DZSN-010` are planned: completed bounded review with no qualifying units permits D=0; empty register alone is rejected; missing source inventory is not zero; unavailable source prevents definitive zero where coverage is material; unresolved candidate prevents definitive zero; explicit geographic/temporal boundary limits the claim; incomplete review remains incomplete; later discovery creates a linked superseding snapshot without erasing history; D=0 does not imply A=0; and D=0 does not imply P=0. Fixtures are proposal specifications only and remain `NOT_RUN` pending the frozen snapshot object, source-coverage taxonomy, status vocabulary, stable error codes and executable validator.


## 27. Public-minimum checkpoint and transition fixtures

Ten synthetic fixtures `PMCP-001`–`PMCP-010` are planned: exact published P is preserved as dated checkpoint; P is not recomputed from current D/A; unknown composition remains unknown; later evidence does not rewrite historical composition; addition creates a linked successor checkpoint; withdrawal is explicit and evidenced; correction preserves predecessor and successor values; zero-net reattribution records both component effects; partial composition is not forced to sum; and injury quantities are rejected from P. Fixtures are proposal specifications only and remain `NOT_RUN` pending frozen checkpoint/transition schemas, component vocabulary, signed-delta rules, publication-reference rules, stable error codes and executable validator.


## 28. Signed transition arithmetic fixtures

Ten synthetic fixtures `PSTA-001`–`PSTA-010` are planned: positive addition computes successor correctly; negative withdrawal computes successor correctly; withdrawal below zero is rejected; complete known component deltas reconcile exactly; partial composition retains an explicit unknown residual; zero-net reattribution records offsetting component movements; zero delta without component movement is a no-change transition; fractional or malformed quantities are rejected; duplicate transition application is rejected; and successor mismatch/overflow is rejected. Fixtures are proposal specifications only and remain `NOT_RUN` pending frozen numeric bounds, canonicalization, component references, unknown-residual representation, transition idempotency key, stable error codes and executable validator.


## 29. Transition identity and ordering fixtures

Ten synthetic fixtures `PTIO-001`–`PTIO-010` are planned: identical retry returns original result without duplicate application; same idempotency key with changed content is rejected; unique transition ID collision is rejected; valid predecessor-to-successor application is accepted; stale predecessor is rejected; out-of-order transition is rejected; concurrent competing successors are held/rejected rather than last-write-wins; correction creates a new linked transition; independent publication series remain separate; and silent merge of divergent series histories is rejected. Fixtures are proposal specifications only and remain `NOT_RUN` pending canonical serialization/digest, key format, concurrency semantics, stable error codes and executable validator.


## 30. Checkpoint publication and release-control fixtures

Ten synthetic fixtures `PRLC-001`–`PRLC-010` are planned: an internally valid but unpublished checkpoint remains internal; missing authorization is rejected; authorized release references the exact checkpoint/version; failed publication preserves the prior public release; preview/test artifacts cannot be represented as released; correction creates a new linked release while preserving prior history; authorized retraction is explicit and auditable; failed evidence/validation/ledger-integrity gates block publication; unauthorized actor or mismatched authorization is rejected; and artifact substitution or identity/digest mismatch is rejected. These are proposed expected outcomes, not test results. They remain `NOT_RUN` pending the final authorization/identity schema, artifact identity and digest/signature rules, release-channel protocol, atomicity/recovery contract, stable error codes and executable validator.

## 31. Atomic publication transaction and recovery fixtures

Ten synthetic fixtures `PATR-001`–`PATR-010` are planned: preparation does not expose a candidate; all gates pass before commit; durable artifact and release record precede public-state switch; pre-commit failure preserves prior release; timeout with committed outcome is discovered from durable state without duplicate release; timeout with uncommitted outcome leaves prior release current; retry with same attempt and identical binding is idempotent; changed content/authorization under same attempt identity is rejected; ambiguous recovery state is quarantined for reconciliation; and post-commit correction is a new linked append-only event. These are expected outcomes only, not test results. They remain `NOT_RUN` pending the concrete transaction/storage consistency model, attempt and state schema, public-pointer mechanism, cleanup/retention policy, stable error codes and executable validator.

## 32. Authorization validity, revocation and audit fixtures

Ten synthetic fixtures `AVRA-001`–`AVRA-010` are planned: valid exact-scope authorization succeeds; missing authorization is rejected; expired authorization is rejected; authorization revoked before commit is rejected; out-of-scope authorization is rejected; authorization for another checkpoint/artifact/action is rejected; unverifiable authorization is rejected; the audit record binds actor, policy version, grant, time, action and target without secrets; post-commit revocation preserves historical verification while allowing a separate authorized response; and policy changes do not retroactively rewrite the authorization basis of a committed release. These are expected outcomes only, not test results. They remain `NOT_RUN` pending the concrete identity/grant schema, policy-version semantics, clock/trust model, revocation protocol, signature format, stable error codes and executable validator.


## 33. Proposed semantic validation contract and stable error-code fixtures

Companion contract: `P1-V2-VALIDATION-CONTRACT-AND-ERROR-CATALOGUE-PROPOSED-2026-12-21.md`. It defines an eight-phase read-only validation pipeline, result envelope, severity/exit-state mapping and 70 proposed stable error codes across structural, reference, source/claim, identity, partition/scope, D/A/P, publication, timing, migration, issue/vocabulary, review and dry-run checks. Fourteen synthetic cases exercise representative code assignment and `PASS`/`FAIL`/`BLOCKED` distinctions in `validation-error-catalogue-fixtures-v0.1.0-proposed.json`. All remain `NOT_RUN`; codes are proposed and not yet frozen or implemented.


## Decision 151 — approved error-code catalogue v1.0.0

The 70 stable error codes, conditions, validation stages and severity assignments are approved as design catalogue version `1.0.0`. Codes cannot be repurposed; new conditions require new codes and a versioned catalogue update. The 14 error-catalogue fixtures are pinned to `1.0.0` and remain `NOT_RUN`. This freezes design semantics, not validator implementation or test results.


## 34. Validation-run result artifact fixtures

A proposed structural schema for the validation-run result artifact is provided at `schemas/p1-v2-validation-run-report-1.0-proposed.schema.json`. It pins the source/schema/vocabulary inputs, validator/runtime/configuration, approved error-catalogue version, read-only declaration, overall state, required/not-run checks, severity counts and ordered findings. Eight synthetic cases are in `fixtures/v2-evidence-model/validation-run-report-schema-fixtures-v0.1.0-proposed.json`. All remain `NOT_RUN`. The schema does not prove that findings are complete, ordered deterministically, correctly coded or that execution was truly read-only; those require semantic/runtime tests.


## Decision 152 — presence-aware raw-value capture fixtures

Eight synthetic scenarios `RAWV-001`–`RAWV-008` cover present values (including empty values), explicit JSON null, absent fields, invalid state/payload combinations, source pin/path mismatch and preservation of original bytes. The tranche-three structural schema now uses `raw_value_capture` wrappers for revision annotation and legacy mapping values. All fixtures remain `NOT_RUN`; source-token extraction and digest verification require semantic execution.


## Decision 153 — legacy mapping cardinality and transformation fixtures

Ten synthetic scenarios `MAPC-001`–`MAPC-010` cover one-to-one, one-to-many per-destination approval, many-to-one collision reconciliation, deterministic/testable transformations, unmapped exceptions, protected D/A/P/identity/scope, target path resolution and raw-value preservation. They remain `NOT_RUN`. Exact path grammar and transformation DSL remain open; no syntax is inferred.


## Decision 154 — reassessment and reproducible A-certification fixtures

Ten synthetic scenarios `REAS-001`–`REAS-005` and `ACER-001`–`ACER-005` cover the five approved reassessment dispositions, preserved prior assessment/lineage, separation from source status and D/A/P, exact current approved scope-decision and confirmed-partition pins, accepted-allocation-only A, visible excluded/pending rows, deduplication, independent reproduction and invalidation on changed inputs. All remain `NOT_RUN`.


## Decision 155 — explicit scope-decision approval fixtures

Four synthetic scenarios `SAPP-001`–`SAPP-004` cover the distinction between adjudicated and approved, the prohibition on approving pending decisions, explicit approver/time/evidence and invalidation of A certification when a pinned decision/partition changes. All remain `NOT_RUN`.


## Decision 156 — JSON Pointer mapping path fixtures

Eight synthetic scenarios `JPOI-001`–`JPOI-008` now carry concrete synthetic documents and pointers. The bounded Decision 156 checker exercises RFC 6901 decoding, nested property resolution, escaped slash/tilde, empty/dotted path rejection, wildcard/append rejection, exact array indices and unresolved targets. It does not verify production source/target pins or execute mapping transformations; the fixture pack remains `NOT_RUN` pending CI evidence.


## Decision 157 — issue-event and vocabulary registry fixtures

The 14 `IVOC-001`–`IVOC-014` synthetic scenarios now align to five strict issue-event payload variants and exact vocabulary release membership. Cases cover valid event chains, reopen history, sequence/prior-link defects, projection replay mismatch, evidence-backed resolution, append-only mutation harness requirement, exact code-to-release pinning, missing vocabulary codes, immutable/deprecated entries, definition mutation, duplicate-code rejection and frozen-release digest blocking. All remain `NOT_RUN`; no runtime pass is claimed.


## 35. First bounded structural CI execution

Workflow run [2128](https://github.com/abdymok/40/actions/runs/50867779458) at commit `38479ad1ee7a81739d605a590826b0add0d3d52a` passed the bounded structural stage. All eight schema documents passed Draft 2020-12 meta-validation and 41 record/report branches registered. The runner discovered 342 in-scope scenarios across 34 packs, checked 105 embedded record instances, and structurally accepted all 11 positive scenarios that supplied record payloads. A further 322 scenarios had no embedded record payload; ten transitional source-observation scenarios were explicitly excluded pending schema reconciliation. One negative scenario had structural errors but was not graded because its expected rejection layer is not specified. All acceptance packs retain `execution_status: NOT_RUN`; this run does not convert scenario expectations into executed acceptance outcomes. The legacy ledger validator and CSV check also passed. Semantic validation, complete fixture inputs, cross-record reference/history checks, D/A/P rules, authorization/release and migration certification remain unimplemented/unexecuted.


## Decision 157 — bounded semantic fixture harness

A read-only, deliberately bounded semantic checker now exercises the 14 IVOC cases against the approved stable catalogue codes for issue sequence/prior-link integrity, projection replay, evidence-backed resolution, exact pinned vocabulary membership, duplicate codes, immutable entry definitions and supersession. It reports `BLOCK` for storage-level append-only proof and frozen-release digest verification where the necessary harness/canonicalization is absent. It is not the complete eight-phase v2 validator; target existence and production registry integrity remain outside its scope. Fixture-pack execution labels remain `NOT_RUN`.


## 36. Bounded Decision 157 semantic execution

CI workflow [2135](https://github.com/abdymok/40/actions/runs/50868386002) passed at commit `af7538d6006e72b5b4d1451dabf31f2f9158a284`. The bounded semantic checker evaluated all 14 IVOC scenarios and matched every expected outcome: five PASS, seven REJECT and two BLOCK. It exercises approved codes for issue-event sequence/prior links, projection replay, evidence-backed resolution, pinned vocabulary membership, duplicate codes and immutable/superseding vocabulary entries. The two BLOCK outcomes preserve the append-only storage mutation and frozen-release canonical digest checks as not run. The separate structural stage passed all eight schema meta-validations, registered 41 branches, and structurally validated 112 embedded records; all 11 positive record-bearing scenarios passed. 322 scenarios still lack record payloads, and ten transitional source-observation scenarios remain explicitly excluded pending reconciliation. The legacy ledger validator and CSV check passed. Acceptance packs retain NOT_RUN. This is a bounded subset, not the complete v2 semantic validator or migration certification.


## Decision 156 bounded JSON Pointer checker

`scripts/check_p1_v2_json_pointer_fixtures.py` evaluates the eight JPOI cases against supplied synthetic documents. It checks RFC 6901 token decoding and resolution, rejects empty/dotted paths, invalid escapes, wildcard/append tokens and non-canonical array indices, and distinguishes a valid syntax from an unresolved target. Pointer-specific diagnostics do not receive invented error codes because catalogue v1.0.0 has no pointer-specific code. Production pin verification, schema/record resolution and transformation execution remain outside this checker.


## 37. Bounded Decision 156 JSON Pointer execution

CI workflow [2141](https://github.com/abdymok/40/actions/runs/50868808015) passed at commit `73ea4631e9fea81f7d2a4a55083c06139d609770`. All eight JPOI scenarios were evaluated against concrete synthetic documents and all eight expected outcomes matched. The checker resolves nested and escaped tokens and rejects dotted/empty paths, invalid tilde escapes, wildcard/append tokens, non-canonical array indices and unresolved targets. It does not verify production source/target pins or execute transformations. No stable catalogue code was invented for pointer-specific conditions. The fixture pack's execution status remains NOT_RUN; the bounded checker output is evidence for this subset only.


## 38. Bounded typed-reference resolution execution

CI workflow [2145](https://github.com/abdymok/40/actions/runs/50869317973) passed at commit `f164feaa59eadec2a628dfe0fbbca848a68f4c24`. All 11 TREF scenarios matched expected outcomes: two PASS, seven REJECT and two BLOCK. The checker derives ID prefixes from the proposed schema bundle and exercises fixed-target string representation, exact typed-reference objects, field-allowed target types, namespace/type agreement, duplicate logical references, missing targets and targets outside the exact pinned dataset. It applies frozen Decision 151 codes V2-REF-001–005. Production repository/commit/release pin verification is NOT_RUN. The fixture pack remains NOT_RUN; this is bounded synthetic reference-resolution evidence, not production validation.


## 39. Pinned bounded validation-run artifact

[Workflow 2157](https://github.com/abdymok/40/actions/runs/50870550967) passed and uploaded a schema-validated `validation_run_report` artifact: [JSON report](https://github.com/abdymok/40/actions/runs/50870550967/artifacts/17466988887). It pins 59 source files, eight schemas and three synthetic vocabulary releases. The report correctly states `overall_state: BLOCKED`; full cross-record, history, domain, authorization/release, migration, append-only and canonical digest gates remain not run. Its fixture inventory records 345 in-scope scenarios, 323 without embedded records, and ten excluded transitional cases. The result digest is null pending an approved canonicalization rule. This report is a bounded CI evidence artifact, not migration certification.


## 40. Bounded cross-record resolver execution

[Workflow 2166](https://github.com/abdymok/40/actions/runs/50872121844) passed. The new schema-driven resolver examined 100 references across 112 records in 22 record-bearing scenarios: six scenarios had no unresolved references, while 16 were BLOCKED by 43 `V2-REF-003` findings. The findings are confined to partial synthetic fixture datasets: 21 in issue/vocabulary scenarios and 22 in publication-time scenarios. They identify missing scenario-local targets; they do not assert that production targets are absent. The report preserves these blockers and does not mark the full semantic phase PASS. [The pinned validation-run artifact](https://github.com/abdymok/40/actions/runs/50872121844/artifacts/17467898219) includes the findings. Next: explicitly declare each fixture dataset boundary, add valid synthetic dependencies to positive/self-contained scenarios, and retain intentional dangling-target negatives.


## 41. Fixture dependency closure and cross-record rerun

[Workflow 2177](https://github.com/abdymok/40/actions/runs/50873345975) passed after adding the missing synthetic target records to positive/self-contained issue/vocabulary and publication-time scenarios. Structural validation now covers 154 embedded records; all 11 positive record-bearing scenarios pass. The bounded resolver checked 140 references across 22 scenarios: 20 PASS, two BLOCKED, two `V2-REF-003` findings. Both are intentional dangling-target negatives (IVOC-004 prior event; PUBTIME-007 source version) and remain blockers as required by catalogue v1.0.0. The other bounded checkers, legacy ledger validation, CSV check and report-schema validation passed. [The validation-run artifact](https://github.com/abdymok/40/actions/runs/50873345975/artifacts/17468383361) preserves the two blockers and overall BLOCKED state. Full production semantics and 323 no-payload scenarios remain open.


## 42. Decision 157 issue/vocabulary semantic check and dependency-closed rerun

CI workflow [2177](https://github.com/abdymok/40/actions/runs/50873345975) completed successfully. Its job explicitly ran the Decision 157 semantic fixture tests and bounded semantic checker, as well as the structural fixture runner, JSON Pointer checker, typed-reference checker, cross-record resolver, ledger/revision validation and validation-run report builder. The Decision 157 pack contains 14 unique fixtures; the bounded checker matched all 14 expected outcomes. The pack-level `execution_status` remains `NOT_RUN` by design: it is immutable authoring metadata and is not rewritten to imply that every fixture has been executed by every validator. The CI run is the execution evidence for this bounded checker only.

The same workflow's dependency-closed structural run checked 154 embedded records and found all 11 positive record-bearing scenarios structurally valid. The cross-record resolver checked 140 references across 22 record-bearing scenarios: 20 PASS and two BLOCKED, both intentional dangling-reference negative cases (`IVOC-004` prior event and `PUBTIME-007` source version). These blockers remain visible; the workflow's successful job conclusion means the checks executed as designed, not that every semantic scenario or the full v2 migration passed. The pinned validation-run artifact retains overall `BLOCKED` status. Production pin verification, full history/domain/release/migration semantics and the 323 scenarios without embedded record payload remain outside this bounded run.


## 43. Decision 158 canonical JSON digest profile fixtures

Ten synthetic cases `CJDP-001`–`CJDP-010` cover canonical property ordering, UTF-8 and Unicode preservation, escaping, deterministic interoperable numbers, duplicate-key rejection, null-versus-absent distinction, self-digest exclusion, domain separation, safe-integer rejection and separation of source-byte hashes from structured-record hashes. The pack is authoring-only and remains `NOT_RUN`. RFC 8785 conformance, strict parser behavior, cryptographic digest verification and integration with event/manifest/report records require executable tests. A digest is not an authenticity or authorization mechanism.


## 44. Decision 159 digest-profile binding checks

Structural schemas now require the exact `RFC8785-JCS-SHA256-v1` profile identifier on issue-event digests, vocabulary release manifests and validation-run reports, including draft records whose digest is null. The Decision 157 fixture records are aligned with the required profile fields. Structural schema validation and report-builder tests must be rerun; this edit is not itself evidence that those checks pass. Canonicalization and cryptographic digest execution remain unimplemented until the bounded canonicalization checker is added.


## 45. Decision 159 schema binding and CI verification

CI workflow [2182](https://github.com/abdymok/40/actions/runs/50881954135) completed successfully at commit `d9f962b2d16554096dc7df5d3bac7920a8206881`. The workflow ran the Decision 157 semantic tests/checker, structural fixture runner, JSON Pointer and typed-reference checkers, cross-record resolver, ledger/revision checks, and validation-run report builder plus schema validation. All job steps completed successfully. The validation-run report artifact was uploaded as [artifact 17472449595](https://github.com/abdymok/40/actions/runs/50881954135/artifacts/17472449595).

The bounded report records `overall_state: BLOCKED`, not PASS. It pins 62 source files, eight schemas and three vocabulary releases; the structural runner discovered 355 scenarios across 35 fixture packs, checked 154 embedded records against 41 schema branches in eight schema files, and found all 11 positive record-bearing scenarios structurally valid. There are 333 scenarios without embedded record payload, one excluded transitional pack containing ten scenarios, and the complete acceptance execution for the no-payload scenarios remains NOT_RUN. The Decision 157 checker matched 14/14 outcomes (five PASS, seven REJECT, two BLOCK); JSON Pointer matched 8/8; typed-reference matched 11/11. The cross-record resolver checked 140 references across 22 scenarios: 20 PASS and two BLOCKED intentional dangling-reference negatives. The workflow's successful conclusion means the bounded checks ran successfully; it does not convert their BLOCKED findings or the report's overall state to PASS.

The report still lists full semantic/domain/history/release/migration checks, canonical vocabulary-manifest digest verification, production source/target pin verification and deterministic full validation-result digest computation as not run. The newly authored CJDP canonicalization fixtures are not yet executed by a dedicated RFC 8785 conformance checker. This CI run therefore verifies the Decision 159 structural schema/report-builder changes, but does not prove cryptographic canonicalization or certify the migration.
