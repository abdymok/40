# P1 v2 legacy-field mapping readiness — 22 December 2026

**Status:** Read-only mapping analysis. No target mappings are approved or executed.  
**Legacy source pin:** e2b1390884c56db3f3708ede7a8ff8482d1af8f6  
**Audit/schema proposal pin:** 9fda4a911fc28f6ff78c151dfb8ff3fcf32c33b2; proposed schemas remain unfrozen.  
**Purpose:** Define what can and cannot be mapped from the pinned v1 record structure without inventing evidence, adjudication, identities or historical publication membership.

## 1. Evidence available at the source pin

The pinned source contains 291 incident records, D=666, 866 source records and 375 revision-history records, with 752 revision-to-source links. JSON and CSV incident identities and D totals reconcile exactly. The preflight field census records record-relative RFC 6901 pointers, types and explicit-null states. Exact original bytes remain available through the source artifact pins.

The v2 registry names 28 ledger record families and two shared infrastructure families. Its nine Draft 2020-12 schemas are structurally meta-valid, but the registry and field specifications remain proposals, not frozen production contracts.

## 1.1 Machine-counted mapping-plan state

The 50-template proposed plan was checked read-only against its own inventory:

- Zero `blocked`; 50 `provisional`; zero confirmed; zero explicit unmapped exceptions.
- All 50 provisional rows name a candidate target record family and target field.
- No cardinalities remain `undetermined`: 46 are proposed `one_to_one`, two use explicit variable `one_to_many_variable` expansion rules, and two use constrained `many_to_one` raw-array grouping rules.
- All 50 candidate destination fields now have explicit candidate RFC 6901 JSON Pointers. The new read-only verifier resolves 50/50 pointers against the exact schema-file blob pins in the proposal plan; this checks structural path existence only.
- Zero approvals, zero transformations, zero executed mappings.
- Plan metadata validator: PASS means the proposal is internally well-formed and fail-closed; it does not mean the mappings are complete, approved or executable.
- Target schema registry remains PROPOSED; transformation DSL remains NOT_FROZEN; target generation remains explicitly unauthorized.

This is the current proposal state, not a completed mapping result. The raw-preservation candidates remain provisional. The remaining work is to acceptance-test the two collection-expansion rules and two raw-array grouping rules, close the semantic prerequisites for each candidate, and obtain explicit field-level mapping approvals. All mappings remain proposals.

## 2. Legacy-to-v2 mapping readiness matrix

The statuses below describe readiness, not completed mappings. A BLOCKED item must remain a preserved legacy value or explicit migration exception until the named dependency is resolved.

| Legacy field / record | Candidate v2 destination or treatment | Status | Prohibited shortcut / reason |
|---|---|---|---|
| incident_id | `incident.legacy_identity.legacy_incident_id` in the pinned crosswalk; v2 ID is a separate opaque `inc_` UUID | PROVISIONAL | Preserve the legacy key exactly; do not copy it into the v2 primary ID or infer merge/split relationships. The 291-row crosswalk skeleton has no target IDs. |
| incident_date | `timing_assertion.date_value`, temporal role `event_time`, one candidate per incident | PROVISIONAL | Keep date precision; do not invent time, timezone, death time, report time or P-effective time. |
| location object and components | `incident.legacy_field_captures`, presence-aware raw preservation | PROVISIONAL | No flattening, normalization, inferred settlement/district or atomic location claims are authorized. |
| incident_description | `incident.legacy_field_captures`, presence-aware raw preservation | PROVISIONAL | Do not auto-split narrative into claims or treat each clause as independently verified. |
| documented_deaths | `incident.legacy_field_captures`, raw aggregate preservation only | PROVISIONAL | Do not create count_cohort records, allocate counts to partitions, create one `fatality_unit` per numeric death or treat D as A. A future count-cohort semantic mapping remains a separate decision. |
| scope_classification | `incident.legacy_field_captures`, raw label only | PROVISIONAL | Preserve the exact label and presence state; do not map it to adjudicated scope or accepted quantities. |
| evidence_classification | `incident.legacy_field_captures`, raw label only | PROVISIONAL | Preserve the exact label and presence state; do not treat it as a reviewed source assessment or reliability score. |
| last_verified_date | `incident.legacy_field_captures`, distinct verification datum | PROVISIONAL | Do not reinterpret as event, publication, retrieval or v2 recording time. |
| embedded `sources/*/url`, `publisher`, `source_type` | Candidate `source.original_url`, `source.publisher`, `source.source_type` | PROVISIONAL | Preserve exact wording; no URL canonicalization, publisher normalization or silent vocabulary substitution. |
| embedded `sources/*/source_id` | `legacy_mapping.legacy_value_raw` crosswalk candidate | PROVISIONAL | Legacy IDs are descriptive strings, not `src_<UUID>`; UUIDv5 namespace `d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc` is APPROVED as a deterministic design rule (Decision 7); exact legacy `source_id` UTF-8 input, with no trimming, normalization or URL deduplication; no IDs generated. |
| embedded `sources/*/published_at` | `source.legacy_field_captures`, raw publication value and date/datetime kind only | PROVISIONAL | Preserve 668 datetime, 190 date-only, eight explicit-null values; do not create timing assertions until Decision 128 claim/evidence lineage is established; do not invent midnight or timezone. |
| embedded `sources/*/notes` | `legacy_mapping.legacy_value_raw` raw-preservation candidate | PROVISIONAL | Do not force notes into title, preserved wording or assessment rationale. |
| embedded `sources/*/supports` and nested labels | `incident.legacy_field_captures`, raw-preservation only | PROVISIONAL | Do not reinterpret labels as source IDs, claim links or evidence references. |
| source-family `/supports` and `/supports/*` | `source.legacy_field_captures`, raw-preservation only | PROVISIONAL | Preserve the exact array and each label; do not convert support labels into v2 evidence references or claim/source links. |
| revision_history collection | Candidate expansion to one `revision_annotation` per legacy revision object | PROVISIONAL | Variable collection expansion is proposed as one-to-many in source order; deterministic annotation ID policy is APPROVED as a design rule (Decision 8): `rann_` plus UUIDv5 over the compact ordered UTF-8 JSON pair `[legacy incident_id, legacy revision_id]`; no IDs generated. |
| revision_history raw fields | Dedicated raw fields on `revision_annotation`: old/new values, effective time, recorded time, reason, revision type, source IDs and legacy revision ID | PROVISIONAL | Preserve present/null/absent and exact token provenance; do not infer `proposed_revision_kind` or evidence references. |
| Proposed revision kind / review status | Separate adjudication and mapping decision, not inferred from legacy type | BLOCKED | Raw legacy `revision_type` remains provenance only; no numeric-direction or text-based semantic classification. |
| Nine event-date corrections | Separate timing crosswalk; preserve event-date role and source evidence | PROVISIONAL | Do not fold the nine corrections into the 69 non-initial count-revision rows. |
| 61 null-effective-date rows | Separate exception/disposition inventory, preserving the eight date-correction cases and two P indeterminacies | PROVISIONAL | Do not blanket-fill dates or convert indeterminate membership to included/excluded. |
| Nine partial-inclusion candidates | Preserve the reviewed 39/14 incident-level crosswalk and its distinct checkpoint boundaries | PROVISIONAL | Do not treat 39 as one common checkpoint subtotal, infer A, or use the legacy A=53 label as certified A. |
| Historical P checkpoints | Append-only p_checkpoint records preserving actual displayed total, date precision, publication evidence and reconciliation status | PROVISIONAL | Do not recompute old P from current A, sum cumulative checkpoints, or upgrade unknown composition. |
| Historical P contributions/transitions | p_contribution / p_transition only for evidenced components; preserve aggregate/unallocated/unknown components | BLOCKED | Do not invent incident attribution to balance a checkpoint. |
| Current scope / A | scope_decision, partitions and A certification only after the P1 decision record/addendum and approval authority are resolved | BLOCKED | No numeric A is computed; the legacy export label 658 and partial-candidate label 53 are not v2 A. |
| D/A/P reconciliation | Separate measure-specific before/after rows with independent definitions and evidence | BLOCKED | Never use D−P, D−A or A−P as a case list, allocation or balancing adjustment. |


## 2.2 Maintainer-approved identity and provenance defaults — 22 Dec 2026

The four design decisions below are approved and recorded as Decisions 7–10 in the migration decision log. They close the design questions only; individual field mappings, transformations, schema freeze and execution remain separate gates.

- **Source identity:** namespace `d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc`; `src_` + UUIDv5 of the exact legacy `source_id` UTF-8 string. No trimming, Unicode normalization, case folding, URL canonicalization or URL-based deduplication.
- **Revision annotation identity:** namespace `6c400ff2-2e7d-4883-ada4-d7b78e7b95bb`; `rann_` + UUIDv5 of the exact ordered pair `[legacy incident_id, legacy revision_id]`, serialized as compact UTF-8 JSON with no whitespace or Unicode normalization. The array index is not part of the identity.
- **Revision preservation:** one raw-preservation annotation candidate for each of the 375 source revision-history elements, including initial rows and nine separately crosswalked event-date corrections. Preserve original zero-based array position as `legacy_revision_index`. This does not classify revisions or alter P.
- **Creation provenance:** v2 creation time is the actual UTC migration-transaction commit time; creator is the authenticated migration principal. Legacy revision timestamps remain raw captures only and are never copied into v2 creation timestamps.

The approved helper and focused tests are `scripts/p1_v2_identity_derivation.py` and `tests/test_p1_v2_approved_identity_derivation.py`. CI includes the focused test. No IDs have been allocated, no target records generated and no production or canonical data changed.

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


## Approved provisional cardinality and publication-time rules — 22 Dec 2026

The maintainer approved these proposal-only rules:
- `incident:/revision_history` expands to zero or more revision-annotation candidates in original array order.
- `incident:/sources` expands to zero or more source candidates in original array order, with no URL-based deduplication.
- Nested legacy source-ID array items in `incident:/revision_history/*/source_ids/*` and `revision:/source_ids/*` are grouped many-to-one into the parent `legacy_source_ids_raw` array capture at original ordinals. This is raw preservation only; no evidence references or source relationships are created.
- Publication values are preserved as raw, presence-aware captures in `source.legacy_field_captures`, retaining exact date-versus-datetime lexical kind. Under Decision 128, a normalized timing assertion requires a `publication_time` claim, linked timing assertion and exact source-version evidence lineage; the raw mapping does not create one. Explicit null remains explicit null. No midnight, timezone or precision is inferred.

The mapping plan remains 50 PROVISIONAL, zero BLOCKED, zero CONFIRMED and zero EXECUTED. The validator permits only these exact raw-array grouping and publication-time rules; semantic many-to-one aggregation remains rejected. The update is under full CI validation. No target IDs, target records, canonical writes or production migration have been made.


## Publication-time reconciliation — Decision 128 (22 Dec 2026)

The maintainer-approved date-versus-datetime preservation rule is implemented at the legacy-capture layer, not as direct creation of a `timing_assertion`. The legacy `published_at` values are preserved with exact presence state and raw token provenance in `source.legacy_field_captures`, with date-versus-datetime kind retained from the exact source value. This is required by the earlier approved Decision 128: normalized publication time is claim-only and requires a `publication_time` claim, a linked `timing_assertion`, and exact source-version evidence links/locators. A legacy timestamp alone cannot manufacture that evidence chain. No midnight, timezone or precision is inferred; no timing assertion is created by this mapping row.


## 2.3 Exact target-path audit — 22 Dec 2026

The proposal plan now records `candidate_target_field_path` as an RFC 6901 JSON Pointer for each of its 50 rows. The path verifier checks the exact pinned registry family, the exact pinned schema-file Git blob SHA, the dotted candidate-field/path-token correspondence, and property resolution within the family schema.

**Current structural result:** 50/50 candidate target paths resolve; zero unresolved paths. The check is read-only and does not approve a mapping, prove source semantics, validate runtime collection expansion, freeze a schema, or authorize target generation.

Cardinality inventory and explicit mapping roles, reconciled from the actual plan:

| Cardinality | Rows | Treatment |
|---|---:|---|
| `one_to_one` | 46 | Candidate field capture or raw-preservation field |
| `one_to_many_variable` | 2 | Revision-history and embedded-source collection expansion in source order |
| `many_to_one` | 2 | Nested source-ID items grouped into the parent raw array at original ordinals |
| **Total** | **50** | All remain provisional and unexecuted |

The parent collection rows (`/revision_history`, `/sources`) define record expansion. The child/member rows (`/revision_history/*`, `/sources/*`) describe fields on those same expanded records; they must not independently emit duplicate target records. Likewise, the two nested `source_ids/*` many-to-one rows preserve the items within the parent raw array; they must not emit separate evidence links or duplicate array captures. This execution distinction requires explicit synthetic acceptance tests before any mapping is executable.

The current path check confirms that proposed destinations exist in the pinned proposed schemas. The plan now labels the two collection rows as `collection_expansion`, the corresponding member rows as `expanded_record_field_capture`, and the two nested source-ID rows as `parent_array_grouping_assertion`. The latter are ordinal-preservation checks against the parent array capture, not independent output records. A read-only cardinality-contract checker and synthetic tests now enforce source order, zero-length expansion, duplicate-URL preservation, parent-array ordinals and the no-duplicate-emission roles. These tests validate the proposal contract only; they are not a production mapping engine. The audit does not settle whether mappings are semantically complete or safe, whether every required target field can be populated, or whether the transformation DSL is adequate. No mapping is approved or executed; no target IDs or records are generated.


## 2.4 Required target-record fields not supplied by the 50 legacy-field rows

The 50-row inventory is a source-field mapping plan, not a complete target-record construction specification. The pinned proposed schemas require additional fields that must be supplied by approved identity, provenance, or explicit unknown/null rules. They must not be silently filled by a mapping engine.

| Target family | Required-field dependencies beyond the mapped legacy field | Current safe treatment / gate |
|---|---|---|
| `incident` | `incident_entity_id`, `recorded_at`, `recorded_by` | UUIDv4-plus-committed-manifest allocation policy approved by maintainer 22 Dec; actual 291-ID allocation still requires separate explicit execution authorization. Creation time/principal follow Decision 10 only in an authorized migration transaction. |
| `timing_assertion` | `timing_assertion_id`, `subject_type`, `subject_id`, `temporal_role`, `value_kind`, null states for other value forms, `evidence_refs`, recording provenance | The nine-correction two-assertion supersession design is maintainer-approved. Incident subject IDs still depend on separately authorized incident-ID allocation. The schema permits an empty `evidence_refs` array, but semantic acceptance requires source-version/claim lineage; no timing IDs or records are generated yet. |
| `revision_annotation` | `revision_annotation_id`, `legacy_source_pin`, `legacy_file_path`, `incident_id`, `legacy_revision_index`, `proposed_revision_kind`, `mapping_status`, `evidence_refs`, `rationale`, supersession and recording provenance | The schema allows `proposed_revision_kind=null` and an empty `evidence_refs` array, so raw-preservation-only annotations can remain explicitly provisional without semantic classification. Decision 8 supplies deterministic annotation IDs; Decision 9 supplies the original array index; Decision 10 supplies creation provenance. Incident IDs still depend on separately authorized allocation. |
| `source` | `source_id`, `title`, `language`, `current_version_id`, `created_at`, `created_by`, plus nullable metadata | Decision 7 approves deterministic source-ID derivation. The schema permits null title, language, current_version_id and created_by; missing values remain null. `source_type` is a nullable string, not an enum, so exact legacy values can be preserved without vocabulary substitution. `created_at` follows Decision 10 in an authorized transaction. Source-version retention/content digest policy remains open. |
| `legacy_mapping` | Mapping-record identity, source and target schema refs, source record/field identity, raw value capture, mapping status, evidence/rationale, cardinality/group metadata and recording provenance | This is a separate governance/audit record family. The 50-row plan is not itself an executed set of `legacy_mapping` records. Its record-generation contract remains gated on field-level mapping approval and schema/DSL decisions. |

The incident identity architecture decision does not by itself allocate or derive the 291 target incident IDs. The current 291-row crosswalk remains a skeleton with target IDs absent and allocation pending separate authorization. No candidate timing assertion or revision annotation may refer to an invented or legacy-string-as-v2 ID.

The nine event-date corrections remain separately crosswalked. The maintainer approved the design for 18 timing assertions: one initial date assertion and one corrected assertion per incident, with the corrected assertion explicitly superseding the initial one and remaining the only active event-time assertion. The original revision payload and source lineage remain in the revision annotation and correction crosswalk. The read-only checker validates all nine exact date pairs, no count changes, unchanged P treatment, and the absence of allocated IDs or generated target records. This approves the representation only, not target-record generation or execution.

**Result:** 50/50 candidate destination paths resolve structurally, but full target-record completeness is not yet demonstrated. G1 remains open; no mapping is confirmed or executable.


## 2.5 Incident target-ID allocation policy — design approved, execution separately gated

The maintainer approved one-time opaque UUIDv4 allocation for all 291 incident entities in a separately authorized all-or-nothing transaction, with the exact allocation manifest committed to the crosswalk and reused for every replay. No target IDs are currently allocated. Actual allocation remains separately gated on explicit execution authorization and completion of schema/field-mapping approval. See `P1-V2-INCIDENT-TARGET-ID-ALLOCATION-POLICY-2026-12-22.md`.

## 2.6 Nine event-date correction chains — design approved, target construction gated

The maintainer approved the two-assertion supersession representation. The checker and tests validate the nine audited corrections as 18 planned event-time assertions with nine active corrected values. Public-minimum effective dates remain separate from event dates. Timing IDs and target records remain ungenerated pending evidence-reference and construction gates. No D/A/P values or canonical source records are changed.

## 2.7 Schema-aware construction findings — 22 Dec 2026

The exact proposed schema definitions resolve several apparent blockers without inventing values:

- `source.source_type` is a nullable string, not an enum; preserve the exact legacy value or null. `title`, `language`, `current_version_id` and `created_by` are nullable; do not fabricate them.
- `revision_annotation.proposed_revision_kind` is nullable and `evidence_refs` may be an empty array. Raw-only annotations can therefore remain explicitly provisional; they still require valid IDs, exact source pin/path, incident reference, legacy revision index, rationale and transaction provenance.
- `timing_assertion.evidence_refs` is a required array but has no `minItems`; an empty array is structurally valid. It is not sufficient for semantic acceptance where source-version/claim lineage is required. The incident subject ID must be a valid allocated `inc_` ID.
- `legacy_mapping` is the harder construction gate: each proposed target requires a deterministic/pure transformation specification, at least one test reference, at least one evidence reference and an approval reference. The 50-row plan is not a complete set of executable mapping records. Individual field approval and a frozen transformation contract remain necessary.

The 50 candidate destination pointers resolve structurally, but these schema rules confirm that structural resolution is not record completeness or mapping approval. No target records are generated.


## 7. Embedded-source support ownership check — 22 December 2026

A deeper schema cross-check found that both the `incident` and `source` schemas permit raw capture of support labels: the incident schema allows the original nested paths `/sources/*/supports` and `/sources/*/supports/*`, while the source schema allows source-relative `/supports` and `/supports/*`. The existing LMAP-031/032 target is therefore structurally valid and preserves the exact incident-level nested source path. The attempted target-family change to `source` was reverted rather than treating structural permission as semantic ownership approval. No dual-write is proposed: duplicate capture of the same labels on both records would add no evidence. The remaining decision is whether these embedded labels are to remain incident-path raw provenance or be re-homed to the expanded source record; this must be resolved with an explicit ownership rationale before either mapping can be confirmed. Current proposal remains incident-level, PROVISIONAL, and unexecuted.


## 8. Row-level disposition register and latest checks — 22 December 2026

The 50-row working disposition is consolidated in `P1-V2-FIELD-MAPPING-DISPOSITION-REGISTER-2026-12-22.md`. It records the exact source/target pointers, mapping role/cardinality, transformation family, semantic boundary and remaining acceptance gate for every row. It is a working analysis register, not an approval or execution record.

The embedded support-label ownership check is recorded in §7: LMAP-031/032 remain incident-level raw captures for now because the original nested pointers are explicitly permitted by the incident schema. The source schema's separate `/supports` captures apply to source-family records. No dual-write is proposed; the semantic owner remains open pending a bounded decision.

Latest code-level checks: allocator hardening push #3422 PASS; PR #3423 PASS; GitLab backup #8493 SUCCESS. Support-ownership regression tests and the complete PR validation #3430 PASS at `934a0419e4199d9e8694d38a4d7f2039e1fd3720`; GitLab backup #8499 SUCCESS. The disposition register added afterward is documentation only. No target IDs or records were generated.


## Projection ownership decision — approved and implemented, 22 December 2026

Maintainer approved one canonical writer per overlapping nested/flattened source-value group. Flattened revision/source child-family rows are canonical writers; nested incident views are `ASSERT_ONLY` source-projection assertions. LMAP-013 is an identity projection assertion against LMAP-039. LMAP-022/042 are ordinal grouping assertions against parent capture LMAP-041. LMAP-012/024 are expansion-only and do not write a field. Embedded support labels are written only to source legacy captures, never incident captures. Nested publication-time LMAP-027 is ASSERT_ONLY against LMAP-044 and creates no timing assertion.

The proposal-only implementation defines 16 projection groups, 16 canonical writers, 19 assertion members, 2 expansions, 21 no-field-write rows and 29 field-writing rows. The projection validator rejects a second writer or a target pointer on any no-write row. The governance schema can represent these records with zero proposed target writes. The target-path verifier checks the 29 actual target-field writes; the remaining 21 rows are explicitly non-field-write operations.

This closes the projection collision decision and implementation gate only. The 50 mappings remain PROVISIONAL. Per-field approvals, target-specific transformation specs/test/evidence references, and source-version/claim lineage remain open. No IDs or target records were generated.
