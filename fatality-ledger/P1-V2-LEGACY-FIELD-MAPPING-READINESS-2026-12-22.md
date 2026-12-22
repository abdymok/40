# P1 v2 legacy-field mapping readiness — 22 December 2026

**Status:** Read-only mapping analysis. No target mappings are approved or executed.  
**Legacy source pin:** e2b1390884c56db3f3708ede7a8ff8482d1af8f6  
**Audit/schema proposal pin:** 9fda4a911fc28f6ff78c151dfb8ff3fcf32c33b2; proposed schemas remain unfrozen.  
**Purpose:** Define what can and cannot be mapped from the pinned v1 record structure without inventing evidence, adjudication, identities or historical publication membership.

## 1. Evidence available at the source pin

The pinned source contains 291 incident records, D=666, 866 source records and 375 revision-history records, with 752 revision-to-source links. JSON and CSV incident identities and D totals reconcile exactly. The preflight field census records record-relative RFC 6901 pointers, types and explicit-null states. Exact original bytes remain available through the source artifact pins.

The v2 registry names 27 ledger record families and two shared infrastructure families. Its eight Draft 2020-12 schemas are structurally meta-valid, but the registry and field specifications remain proposals, not frozen production contracts.

## 1.1 Machine-counted mapping-plan state

The 50-template proposed plan was checked read-only against its own inventory:

- 16 `blocked`; 34 `provisional`; zero confirmed; zero explicit unmapped exceptions.
- 37 rows name a candidate target record family; **zero rows name a candidate target field pointer**.
- All 50 cardinalities remain `undetermined`.
- Zero approvals, zero transformations, zero executed mappings.
- Plan metadata validator: PASS means the proposal is internally well-formed and fail-closed; it does not mean the mappings are complete, approved or executable.
- Target schema registry remains PROPOSED; transformation DSL remains NOT_FROZEN; target generation remains explicitly unauthorized.

This is the actual blocker state, not a partial mapping result. The next step is to resolve destination field pointers and cardinalities with evidence and schema review, while retaining all mappings as proposals.

## 2. Legacy-to-v2 mapping readiness matrix

The statuses below describe readiness, not completed mappings. A BLOCKED item must remain a preserved legacy value or explicit migration exception until the named dependency is resolved.

| Legacy field / record | Candidate v2 destination or treatment | Status | Prohibited shortcut / reason |
|---|---|---|---|
| incident_id | Preserve as immutable legacy identity; use typed incident references only after identity-decision rules are approved | BLOCKED | Do not mint a replacement incident identity or infer merge/split relationships from similar dates/descriptions. |
| incident_date | Evidence-backed timing_assertion with temporal_role=event_occurrence where source precision supports it | PROVISIONAL | Do not copy the date into death, report, ledger, A-effective or P-effective time. |
| location | Atomic location claims with source-specific support and typed references | BLOCKED | Do not infer missing settlement/district or combine nearby events into one incident. |
| incident_description | Preserve exact legacy narrative through source pin and legacy mapping; separately authored atomic claims only after evidence review | BLOCKED | Do not split narrative automatically into factual claims or treat every clause as independently verified. |
| documented_deaths | D snapshot / evidence-backed count representation; count_cohort only where evidence supports an aggregate cohort | BLOCKED | Do not create one fatality_unit per numeric death, invent victim identities, or treat D as A. |
| scope_classification | Preserve as legacy provenance; current scope requires explicit, versioned scope_decision and allocation components | BLOCKED | Do not map labels such as civilian or mixed directly to accepted quantities or certified A. |
| evidence_classification | Preserve as legacy provenance; source authority, reliability and independence require scoped source_assessment records | BLOCKED | Do not treat a legacy classification string as a reviewed assessment or source-weight score. |
| sources[] metadata | Candidate source identity records, one per stable legacy source identity | PROVISIONAL | Do not assume that source metadata proves a retained content version exists. |
| sources[].url, publisher, type, publication expression | Preserve raw values; map only to matching source metadata fields after source-schema approval | PROVISIONAL | Do not normalize date-only publication expressions into timestamps or invent missing titles/languages. |
| Source content/version | Candidate source_version only when an exact retained/evidenced content snapshot, byte digest and hash profile exist | BLOCKED | A URL is not a content snapshot; no content digest or archived page body may be invented. |
| Source supports[] | Candidate claim/source relationship only after the corresponding atomic claim and exact source-version locator exist | BLOCKED | A support label is not itself a claim, source locator or proof of a specific proposition. |
| last_verified_date | Preserve as legacy verification metadata; assess separately whether a supported source_observation exists | BLOCKED | Do not reinterpret it as a retrieval timestamp, content-version timestamp or system action. |
| revision_history[] | Append-only revision_annotation retaining revision ID, order, recorded time, old/new raw values, effective-date raw state and source references | PROVISIONAL | Do not assign proposed revision kinds as approved types or overwrite legacy revision history. |
| revision_history[].ledger_effective_at | Presence-aware raw capture: present, explicit null or absent | PROVISIONAL | Do not fill nulls, convert absence to null, or reinterpret this field as event/death/A/P time. |
| Proposed revision kind / review status | Retain in a separate proposed mapping annotation with evidence and status | BLOCKED | All proposed kinds remain PROPOSED_NOT_APPROVED; numeric direction does not determine semantic kind. |
| Nine event-date corrections | Separate timing crosswalk; preserve event-date role and source evidence | PROVISIONAL | Do not fold the nine corrections into the 69 non-initial count-revision rows. |
| 61 null-effective-date rows | Separate exception/disposition inventory, preserving the eight date-correction cases and two P indeterminacies | PROVISIONAL | Do not blanket-fill dates or convert indeterminate membership to included/excluded. |
| Nine partial-inclusion candidates | Preserve the reviewed 39/14 incident-level crosswalk and its distinct checkpoint boundaries | PROVISIONAL | Do not treat 39 as one common checkpoint subtotal, infer A, or use the legacy A=53 label as certified A. |
| Historical P checkpoints | Append-only p_checkpoint records preserving actual displayed total, date precision, publication evidence and reconciliation status | PROVISIONAL | Do not recompute old P from current A, sum cumulative checkpoints, or upgrade unknown composition. |
| Historical P contributions/transitions | p_contribution / p_transition only for evidenced components; preserve aggregate/unallocated/unknown components | BLOCKED | Do not invent incident attribution to balance a checkpoint. |
| Current scope / A | scope_decision, partitions and A certification only after the P1 decision record/addendum and approval authority are resolved | BLOCKED | No numeric A is computed; the legacy export label 658 and partial-candidate label 53 are not v2 A. |
| D/A/P reconciliation | Separate measure-specific before/after rows with independent definitions and evidence | BLOCKED | Never use D−P, D−A or A−P as a case list, allocation or balancing adjustment. |

## 2.1 Revision-annotation raw metadata preservation — structural gap closed, mapping remains open

The proposed `revision_annotation` definition now includes four distinct, required, presence-aware raw captures, each referencing the shared `raw_value_capture` definition:

| Legacy source field | Proposed target capture | Preserved meaning |
|---|---|---|
| `revision_history/*/recorded_at` | `legacy_recorded_at_raw` | Original legacy recording time; distinct from the new v2 annotation's `recorded_at` |
| `revision_history/*/reason` | `legacy_reason_raw` | Original legacy reason; not reinterpreted as v2 assessment rationale |
| `revision_history/*/revision_type` | `legacy_revision_type_raw` | Original legacy type; distinct from `proposed_revision_kind` |
| `revision_history/*/source_ids` | `legacy_source_ids_raw` | Original source-ID array; not promoted to typed v2 evidence references |

The schema change is recorded at commit `a06635e4bbddae55c1e4116ee912ecb28119780`; the required-field and semantic-separation assertions are in `tests/test_p1_v2_schema_family_coverage.py`. GitHub Actions #3034 passed 87/87, including this schema-family coverage test. A follow-on schema-validation test has been added to exercise `present`, `explicit_null`, `absent`, and a present-but-empty source-ID array, plus invalid state/value combinations; its CI run is pending.

This closes the identified structural omission in the proposed schema. It does not approve a mapping, resolve any target field pointer or cardinality, freeze the schema, or authorize target generation. The corresponding mapping-plan rows remain provisional/blocked and unexecuted until those separate gates are satisfied.

## 3. Mapping-engine rules

A future mapping engine must enforce the following before it emits any v2 record:

1. Read only exact commit/path/blob pins; never use a moving branch name as a source identity.
2. Resolve every source JSON Pointer against the pinned record. Preserve present, explicit_null and absent as distinct states.
3. Resolve every destination pointer against the exact frozen target schema. A proposed schema reference is not a production target.
4. Require explicit cardinality: one_to_one, one_to_many, many_to_one or unmapped.
5. For one_to_many, require separate justification, transformation, evidence and approval for every destination.
6. Reject many_to_one collisions unless an independent review/sign-off accounts for every source value.
7. Require deterministic, pure, versioned transformations with pinned tests. The transformation DSL is not yet frozen.
8. Keep unconfirmed values as raw legacy captures and explicit exceptions; never silently discard or manufacture source information.
9. Forbid mappings from changing incident identity, D, A, P or scope.
10. Preserve the legacy record and every prior mapping/revision; corrections append new records rather than overwrite.

## 4. Mandatory blockers before target generation

- Final consolidated review and explicit approval/freeze of all record-family schemas and field-level nullability/cardinality rules.
- Approval or explicit disposition of the P1 decision record and proposed addendum; the migration contract itself does not approve them.
- Frozen source/target JSON Pointer grammar and transformation DSL.
- Complete source-to-target mapping inventory with evidence, per-destination approval and explicit unmapped exceptions.
- Exact source-version retention policy and content-digest profile; URL-only sources cannot be upgraded to content versions.
- Full production reference/lineage validation, scope-partition arithmetic and independent D/A/P reconciliation.
- Append-only persistence, authorization/revocation, atomic publication, rollback and recovery implementation/review.

## 5. Current disposition

The read-only source preflight has passed against the pinned 291-incident source and separate proposal-branch audit artifacts. It produced a record-preservation manifest and field census. This closes a source-integrity preflight only.

**No target v2 records have been generated. No source-to-target mapping is marked confirmed. No production ledger, public page, D/A/P value or canonical source was changed.** The next safe implementation task is a mapping-plan validator that rejects unapproved, unresolved or lossy mappings; target generation remains gated on the approvals and contracts above.
