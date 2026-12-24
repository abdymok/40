# P1 v2 field-mapping disposition register — 22 December 2026

Status: APPROVED MAPPING REGISTER. Incident IDs allocated; no mapping has been executed and no target records generated.
Branch: `p1-v2-schema-reconciled-2026-12-21`
Plan: `fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json`
Source pin: commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, path `fatality-ledger/incidents.json`, blob `d3d14459599ef778f5c869629a47695444918567`, SHA-256 `64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba`.

## 1. Current disposition

- 29 canonical field-writing mappings: MAINTAINER_APPROVED; 21 no-write assertion/expansion/grouping rows remain non-writers; 0 mappings executed.
- Roles: 44 field captures, 2 collection expansions, 2 expanded-record field captures, 2 parent-array grouping assertions.
- Cardinalities: 46 one-to-one, 2 variable one-to-many, 2 many-to-one raw-array groupings.
- All 50 source templates are accounted for; 29 canonical writer targets are structurally resolved and now explicitly maintainer-approved. The 21 no-write rows remain no-write.
- The mapping plan remains PROPOSED; target schemas remain PROPOSED; transformation DSL remains NOT_FROZEN; target generation is authorized in principle but remains blocked by technical acceptance gates.
- 291 v2 incident entity IDs have been allocated in the separate immutable crosswalk manifest; no source/revision/annotation IDs or target records have been generated.

## 2. Row-by-row disposition

| Mapping | Exact source template | Candidate destination | Role / cardinality | Transformation family | Semantic boundary | Remaining acceptance gate |
|---|---|---|---|---|---|---|
| LMAP-001 | `incident:/documented_deaths` | `incident:/legacy_field_captures` | field_capture / one_to_one | incident raw capture | Exact presence-aware capture; no death-count semantics. | Exact token capture for all 291 incident rows; target incident ID; field approval. |
| LMAP-002 | `incident:/evidence_classification` | `incident:/legacy_field_captures` | field_capture / one_to_one | incident raw capture | Preserve label; do not infer source reliability. | Exact token capture; target incident ID; field approval. |
| LMAP-003 | `incident:/incident_date` | `timing_assertion:/date_value` | field_capture / one_to_one | event-date assertion | Date-only event_time candidate; no time/timezone. | Incident ID; source-version/claim evidence; reconcile nine corrections and supersession chain. |
| LMAP-004 | `incident:/incident_description` | `incident:/legacy_field_captures` | field_capture / one_to_one | incident raw capture | Preserve narrative verbatim; no automatic claim splitting. | Exact token capture; target incident ID; field approval. |
| LMAP-005 | `incident:/incident_id` | `incident:/legacy_identity/legacy_incident_id` | field_capture / one_to_one | incident identity crosswalk | Exact legacy ID in incident identity; target ID is separate UUIDv4. | 291-row crosswalk; separately authorized atomic allocation; mapping approval. |
| LMAP-006 | `incident:/last_verified_date` | `incident:/legacy_field_captures` | field_capture / one_to_one | incident raw capture | Verification datum only; not event/publication/recording time. | Exact token capture; target incident ID; field approval. |
| LMAP-007 | `incident:/location` | `incident:/legacy_field_captures` | field_capture / one_to_one | incident raw capture | Preserve full location object; no flattening. | Exact token capture; target incident ID; field approval. |
| LMAP-008 | `incident:/location/country` | `incident:/legacy_field_captures` | field_capture / one_to_one | incident raw capture | Preserve country component and presence. | Exact token capture; target incident ID; field approval. |
| LMAP-009 | `incident:/location/district` | `incident:/legacy_field_captures` | field_capture / one_to_one | incident raw capture | Preserve district including explicit null. | Exact token capture; target incident ID; field approval. |
| LMAP-010 | `incident:/location/region` | `incident:/legacy_field_captures` | field_capture / one_to_one | incident raw capture | Preserve region component and presence. | Exact token capture; target incident ID; field approval. |
| LMAP-011 | `incident:/location/settlement` | `incident:/legacy_field_captures` | field_capture / one_to_one | incident raw capture | Preserve settlement including explicit null. | Exact token capture; target incident ID; field approval. |
| LMAP-012 | `incident:/revision_history` | `revision_annotation:/legacy_revision_id` | collection_expansion / one_to_many_variable | revision collection expansion | One annotation candidate per original array element, source order. | Approved expansion rule; source pin; incident IDs; annotation ID construction; transaction provenance. |
| LMAP-013 | `incident:/revision_history/*` | — (ASSERT_ONLY; canonical LMAP-039) | source_projection_assertion / one_to_one | revision identity projection assertion | Preserve the original nested revision object as provenance; do not emit another annotation or write `legacy_revision_id` here. LMAP-039 is the sole writer. | Exact 375-row crosswalk; source order/index; canonical annotation identity; field approval. |
| LMAP-014 | `incident:/revision_history/*/ledger_effective_at` | `revision_annotation:/legacy_effective_at_raw` | field_capture / one_to_one | revision raw capture | Preserve legacy effective time; not event or P time. | Exact raw token capture (375-row batch exists); annotation ID/incident ID; field approval. |
| LMAP-015 | `incident:/revision_history/*/new_value` | `revision_annotation:/legacy_new_value_raw` | field_capture / one_to_one | revision raw capture | Preserve exact new-value token/presence. | Exact raw token capture (375-row batch exists); annotation ID/incident ID; field approval. |
| LMAP-016 | `incident:/revision_history/*/old_value` | `revision_annotation:/legacy_old_value_raw` | field_capture / one_to_one | revision raw capture | Preserve exact old-value token/presence. | Exact raw token capture (375-row batch exists); annotation ID/incident ID; field approval. |
| LMAP-017 | `incident:/revision_history/*/reason` | `revision_annotation:/legacy_reason_raw` | field_capture / one_to_one | revision raw capture | Preserve reason; do not promote to v2 rationale. | Exact raw token capture (375-row batch exists); annotation ID/incident ID; field approval. |
| LMAP-018 | `incident:/revision_history/*/recorded_at` | `revision_annotation:/legacy_recorded_at_raw` | field_capture / one_to_one | revision raw capture | Preserve legacy recorded_at separately from v2 transaction time. | Exact raw token capture (375-row batch exists); annotation ID/incident ID; field approval. |
| LMAP-019 | `incident:/revision_history/*/revision_id` | `revision_annotation:/legacy_revision_id` | field_capture / one_to_one | revision identity capture | Exact legacy revision ID; not a new v2 ID. | 375-row unique identity crosswalk; deterministic annotation ID; field approval. |
| LMAP-020 | `incident:/revision_history/*/revision_type` | `revision_annotation:/legacy_revision_type_raw` | field_capture / one_to_one | revision raw capture | Preserve revision_type; do not infer proposed_revision_kind. | Exact raw token capture (375-row batch exists); no semantic classification; field approval. |
| LMAP-021 | `incident:/revision_history/*/source_ids` | `revision_annotation:/legacy_source_ids_raw` | field_capture / one_to_one | revision array capture | Preserve complete source_ids array; not v2 evidence refs. | Exact raw token capture; retain item order/duplicates; field approval. |
| LMAP-022 | `incident:/revision_history/*/source_ids/*` | `revision_annotation:/legacy_source_ids_raw` | parent_array_grouping_assertion / many_to_one | revision child grouping assertion | Child source_ids values reconcile to parent array by original ordinal; no separate evidence links. | Approved grouping contract; original ordinals; parent capture; field approval. |
| LMAP-023 | `incident:/scope_classification` | `incident:/legacy_field_captures` | field_capture / one_to_one | incident raw capture | Preserve scope label; no adjudicated scope decision or P effect. | Exact token capture; target incident ID; field approval. |
| LMAP-024 | `incident:/sources` | `source:/source_id` | collection_expansion / one_to_many_variable | source collection expansion | One source candidate per embedded object; no URL deduplication. | Approved expansion rule; 866-row source crosswalk; source ID policy; atomic allocation authorization. |
| LMAP-025 | `incident:/sources/*` | `source:/source_id` | expanded_record_field_capture / one_to_one | expanded source identity capture | Expanded source row; derive src_ ID from exact legacy source_id, not copy it. | Approved UUIDv5 rule; 866-row crosswalk; collision/replay validation; separate allocation authorization. |
| LMAP-026 | `incident:/sources/*/notes` | `legacy_mapping:/legacy_value_raw` | field_capture / one_to_one | source notes audit capture | Keep notes raw in legacy_mapping; no title/wording/rationale reinterpretation. | Exact token capture; complete legacy_mapping record contract; test/evidence/approval refs. |
| LMAP-027 | `incident:/sources/*/published_at` | — (ASSERT_ONLY; canonical LMAP-044) | source_projection_assertion / one_to_one | nested publication-time projection assertion | Retain nested pointer and exact provenance only; LMAP-044 is the sole writer to source `legacy_field_captures`. No source version or timing assertion is created. | Exact token capture; canonical source-object linkage; field approval. |
| LMAP-028 | `incident:/sources/*/publisher` | `source:/publisher` | field_capture / one_to_one | source metadata direct capture | Preserve publisher wording exactly; no entity normalization. | Presence/null policy; target source ID; field approval. |
| LMAP-029 | `incident:/sources/*/source_id` | `legacy_mapping:/legacy_value_raw` | field_capture / one_to_one | source identity audit capture | Retain exact legacy source_id in crosswalk; not as v2 src_ ID. | Exact token capture; 866-row crosswalk; mapping-record test/evidence/approval refs. |
| LMAP-030 | `incident:/sources/*/source_type` | `source:/source_type` | field_capture / one_to_one | source metadata direct capture | Preserve exact source_type string; schema field is nullable string, not enum. | Presence/null policy; target source ID; field approval. |
| LMAP-031 | `incident:/sources/*/supports` | — (ASSERT_ONLY; canonical LMAP-048) | source_projection_assertion / one_to_one | nested support-array projection assertion | Preserve the original nested pointer as provenance only. The sole writer is LMAP-048 on the expanded source record. | Exact token capture; source-object crosswalk; field approval. |
| LMAP-032 | `incident:/sources/*/supports/*` | — (ASSERT_ONLY; canonical LMAP-049) | source_projection_assertion / one_to_one | nested support-label projection assertion | Preserve each original nested ordinal/path as provenance only. The sole writer is LMAP-049 on the expanded source record; no claim/evidence link is inferred. | Exact token capture; source-object crosswalk; field approval. |
| LMAP-033 | `incident:/sources/*/url` | `source:/original_url` | field_capture / one_to_one | source metadata direct capture | Preserve exact URL; no canonicalization/deduplication. | Presence/null policy; target source ID; field approval. |
| LMAP-034 | `revision:/ledger_effective_at` | `revision_annotation:/legacy_effective_at_raw` | field_capture / one_to_one | revision raw capture | Preserve flattened revision effective-time token. | Exact token capture; row-to-incident linkage; annotation ID; field approval. |
| LMAP-035 | `revision:/new_value` | `revision_annotation:/legacy_new_value_raw` | field_capture / one_to_one | revision raw capture | Preserve flattened revision new-value token. | Exact token capture; row-to-incident linkage; annotation ID; field approval. |
| LMAP-036 | `revision:/old_value` | `revision_annotation:/legacy_old_value_raw` | field_capture / one_to_one | revision raw capture | Preserve flattened revision old-value token. | Exact token capture; row-to-incident linkage; annotation ID; field approval. |
| LMAP-037 | `revision:/reason` | `revision_annotation:/legacy_reason_raw` | field_capture / one_to_one | revision raw capture | Preserve flattened revision reason. | Exact token capture; row-to-incident linkage; annotation ID; field approval. |
| LMAP-038 | `revision:/recorded_at` | `revision_annotation:/legacy_recorded_at_raw` | field_capture / one_to_one | revision raw capture | Preserve flattened legacy recorded_at separately from v2 recorded_at. | Exact token capture; row-to-incident linkage; annotation ID; field approval. |
| LMAP-039 | `revision:/revision_id` | `revision_annotation:/legacy_revision_id` | field_capture / one_to_one | revision identity capture | Preserve exact flattened legacy revision ID. | Exact identity crosswalk; deterministic annotation ID; field approval. |
| LMAP-040 | `revision:/revision_type` | `revision_annotation:/legacy_revision_type_raw` | field_capture / one_to_one | revision raw capture | Preserve flattened revision_type; no kind inference. | Exact token capture; no semantic classification; field approval. |
| LMAP-041 | `revision:/source_ids` | `revision_annotation:/legacy_source_ids_raw` | field_capture / one_to_one | revision array capture | Preserve flattened source_ids array as raw provenance. | Exact token capture; retain order/duplicates; field approval. |
| LMAP-042 | `revision:/source_ids/*` | `revision_annotation:/legacy_source_ids_raw` | parent_array_grouping_assertion / many_to_one | revision child grouping assertion | Flattened child items reconcile to parent source_ids array; no separate evidence links. | Approved grouping contract; original ordinals; parent capture; field approval. |
| LMAP-043 | `source:/notes` | `legacy_mapping:/legacy_value_raw` | field_capture / one_to_one | source notes audit capture | Keep top-level source notes raw in legacy_mapping. | Exact token capture; complete legacy_mapping record contract; test/evidence/approval refs. |
| LMAP-044 | `source:/published_at` | `source:/legacy_field_captures` | field_capture / one_to_one | source publication raw capture | Preserve date/datetime/null lexical kind; create no timing assertion. | Exact token capture; Decision 128 claim/source-version lineage; field approval. |
| LMAP-045 | `source:/publisher` | `source:/publisher` | field_capture / one_to_one | source metadata direct capture | Preserve publisher wording exactly. | Presence/null policy; target source ID; field approval. |
| LMAP-046 | `source:/source_id` | `legacy_mapping:/legacy_value_raw` | field_capture / one_to_one | source identity audit capture | Retain exact legacy source_id; do not copy into v2 src_ ID. | Exact token capture; source ID crosswalk; mapping-record test/evidence/approval refs. |
| LMAP-047 | `source:/source_type` | `source:/source_type` | field_capture / one_to_one | source metadata direct capture | Preserve exact source_type string; no vocabulary substitution. | Presence/null policy; target source ID; field approval. |
| LMAP-048 | `source:/supports` | `source:/legacy_field_captures` | field_capture / one_to_one | source support raw capture | Preserve source-family `/supports` array; no evidence-link interpretation. | Exact token capture; source ID; field approval. |
| LMAP-049 | `source:/supports/*` | `source:/legacy_field_captures` | field_capture / one_to_one | source support raw capture | Preserve source-family `/supports/*` items at original ordinals. | Exact token capture; source ID; field approval. |
| LMAP-050 | `source:/url` | `source:/original_url` | field_capture / one_to_one | source metadata direct capture | Preserve exact URL; no canonicalization or URL-based identity merge. | Presence/null policy; target source ID; field approval. |

## 3. Cross-cutting construction rules

1. Presence is tri-state: present, explicit null and absent are never collapsed. Raw capture must use exact source-token bytes and SHA-256, not reserialized JSON.
2. The raw-token helper `scripts/p1_v2_raw_token_capture.py` is tested synthetically. The exact pinned 375-row revision-history capture is complete. Equivalent exact-token capture for all incident/source templates remains to be completed before target construction.
3. Incident IDs use the separately approved UUIDv4 all-or-nothing allocation policy; the 291-row manifest remains a skeleton with zero target IDs. Actual allocation is separately unauthorized.
4. Source IDs use the separately approved UUIDv5 design from the exact legacy `source_id` UTF-8 string; the 866-row crosswalk remains unallocated. URLs are not identity keys and duplicates must remain distinct.
5. Revision annotation IDs use the separately approved UUIDv5 design from the ordered exact pair [legacy incident_id, legacy revision_id]. All 375 raw revision rows remain candidates; preserve original zero-based source-array ordinal.
6. Legacy `published_at` is raw source metadata only. Do not create a timing assertion without the Decision 128 publication_time claim, source-version evidence and linked timing assertion. Date-only values remain date-only; no midnight or timezone is inferred.
7. Legacy `source_ids` and `supports` arrays remain raw provenance. They are not v2 evidence references, claim-source links or source identities.
8. Source metadata-only rows do not prove that external source content was captured. The source mapping analysis proposes `current_version_id=null` and no `source_version` until a verified copy/content snapshot exists. This remains a policy proposal, not a frozen production rule.
9. A conforming `legacy_mapping` target record needs a target-specific deterministic/pure transformation specification, at least one test reference, at least one evidence reference and an approval reference. The 50-row mapping plan does not yet contain those complete records.
10. V2 `created_at`/`recorded_at` values must come from the actual authorized migration transaction and authenticated principal, not legacy publication or revision timestamps.

## 4. Ownership note: embedded support labels

The maintainer approved source-record ownership for embedded support labels. LMAP-031/032 are now no-write provenance assertions retaining the original nested incident paths; LMAP-048/049 are the sole canonical writers to the expanded source records. This avoids dual-writing and does not reinterpret labels as claim/evidence links.

## 5. What can be closed without inventing evidence

- Exact raw-token capture for all 291 incidents and 866 embedded sources is complete and pinned (16,357 token digests); do not repeat absent a source-pin or extractor change.
- The canonical-writer and support-label ownership decisions are approved and implemented; the source-version evidence rule is approved and enforced by schema/validator.
- Remaining G1 work is the target-specific transformation specification and test/evidence reference package for the 29 field-writing rows, followed by independent semantic delta review and explicit per-field approval.
- Do not populate confirmed `legacy_mapping` records until each target has its transformation specification, pinned test/evidence references and explicit approval.

## 6. Explicit non-actions

No schema freeze, mapping approval, production ID allocation, source-version creation, timing assertion creation, target-record generation, canonical data mutation, D/A/P change, PR merge or release is performed by this register.


## 7. Exact incident/source token capture — PASS, 22 December 2026

The new read-only runner `scripts/capture_p1_v2_incident_source_raw_values.py` captured the remaining incident and source field values from the exact pinned source bytes and checked both identity crosswalk skeletons.

- GitHub Actions full push #3442: PASS, 108 completed steps, zero failures, at `d02e757c79f264b4c0cde59517cc6135e62b4684`.
- PR validation #3443: PASS. GitLab backup #8508: SUCCESS.
- Artifact: `p1-v2-incident-source-raw-token-capture`, artifact ID `17536424999`.
- Artifact JSON SHA-256: `923835fe51624e53ad2f78fc186cf16bf81b9df6a6546d860568884a23108638`.
- Source pin: commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, blob `d3d14459599ef778f5c869629a47695444918567`, byte SHA-256 `64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba`; both source digests verified.
- Captures: 291 incidents, 866 source objects, 7,472 incident-context captures and 8,885 source-context captures; 16,357 total exact token digests.
- Presence checks: district 145 present / 146 explicit null; settlement 264 present / 27 explicit null; published_at 858 present / 8 explicit null. All other inventoried fields matched the pinned expected counts; zero absent fields were collapsed into null.
- Both crosswalks remained PROPOSED_NOT_ALLOCATED / NOT_RUN, with zero target IDs. No v2 records or canonical data were changed.

The capture artifact is preservation evidence, not field-level mapping approval, evidence that external source content was archived, or authorization to construct target records.

## 8. Source-family projection overlap — semantic gate, not yet resolved

The pinned field inventory contains both incident-relative nested source fields (for example `incident:/sources/*/publisher`) and a flattened logical source-family view (for example `source:/publisher`). The source-family rows are projections of the same 866 embedded source objects in the same pinned JSON file; they are not a separate source file. Their exact values are captured from the same underlying JSON tokens.

The following plan pairs therefore refer to the same physical value for each source object:

| Incident-nested mapping | Source-family mapping | Shared field |
|---|---|---|
| LMAP-026 | LMAP-043 | notes |
| LMAP-027 | LMAP-044 | published_at |
| LMAP-028 | LMAP-045 | publisher |
| LMAP-029 | LMAP-046 | source_id |
| LMAP-030 | LMAP-047 | source_type |
| LMAP-033 | LMAP-050 | url |

This does not mean the two source record contexts are identical: the nested form is located within an incident, while the source-family form has the legacy source ID as its record identity. It does mean the transformation contract must state whether the pair is (a) one canonical mapping with two provenance paths, or (b) two separately retained mapping records with explicit non-duplicating target-write semantics. Do not execute both as duplicate writes to the same v2 source field without that rule. The 50 mappings remain PROVISIONAL.

The supports pairs are separately treated: LMAP-031/032 preserve the original nested path on the incident raw-capture collection; LMAP-048/049 preserve source-relative support labels on the expanded source record. Both are raw only, with no evidence-link interpretation. Whether both capture contexts are required remains open; no semantic ownership is inferred from schema permissiveness alone.

This source-family overlap and support ownership question is now a named G1 decision. Do not repeat the census or token extraction; use artifact `17536424999` and the exact source pin above unless a source pin or mapping plan changes.


## 9. Transformation-family candidates and existing test coverage

The following are proposed transformation families for the future DSL. They are not frozen definitions and are not embedded in the 50-row plan because the current plan validator deliberately rejects transformation definitions before the schema/DSL freeze decision.

| Candidate family | Mapping rows | Proposed deterministic behavior | Existing test/evidence coverage | Remaining gap |
|---|---|---|---|---|
| `presence_aware_raw_capture_v1` | LMAP-001/002/004/006–011/014–018/020–021/023/027/031–032/034–038/040–041/044/048–049 | Preserve exact token bytes, parsed value, source pin/path, source record ID and present/null/absent state. | Exact raw-token helper tests; pinned 375-row revision capture; pinned 16,357 incident/source capture. | Per-target capture construction fixtures and approval refs. |
| `exact_nullable_string_copy_v1` | LMAP-028/030/033/045/047/050 | Copy exact string; preserve explicit null/absence distinctly where allowed; no normalization or vocabulary substitution. | Pinned exact-token capture covers all 866 values. | Target-record construction and schema-aware null/absent policy tests. |
| `incident_legacy_identity_capture_v1` | LMAP-005 | Preserve exact legacy incident key and source provenance in the incident crosswalk. | 291-row pinned crosswalk and fail-closed allocator tests. | Actual UUIDv4 allocation remains separately unauthorized; target record construction remains gated. |
| `source_id_uuid5_v1` | LMAP-025 | Derive `src_` UUIDv5 from exact legacy `source_id` UTF-8 bytes; no normalization or URL deduplication. | Approved identity helper tests; 866-row crosswalk and exact-token capture. | Actual source ID allocation/manifest commitment remains separately unauthorized. |
| `revision_annotation_id_uuid5_v1` | LMAP-012/013/019/039 | Derive `rann_` UUIDv5 from the exact ordered pair [legacy incident ID, legacy revision ID]; preserve source ordinal separately. | Approved identity helper tests; 375-row revision capture and cardinality checks. | Annotation target construction and per-target mapping approvals. |
| `array_expand_source_order_v1` | LMAP-012/024 | One candidate record per original array element, in source order; empty array yields zero; no URL deduplication. | 70 synthetic migration scenarios and mapping cardinality tests. | Full source-to-target fixture with approved IDs and complete target records. |
| `parent_array_grouping_v1` | LMAP-022/042 | Child elements reconcile to the parent raw array at original ordinals; no independent evidence links. | Cardinality tests preserve order, duplicates and ordinals. | Per-mapping reconciliation sign-off and target construction fixture. |
| `legacy_mapping_raw_value_v1` | LMAP-026/029/043/046 | Preserve exact legacy value and source locator in a governance mapping record, not as a semantic source field. | Exact token capture covers underlying source values. | Legacy-mapping ID policy, duplicate source-view resolution, full required record construction, test/evidence/approval refs. |
| `event_date_assertion_v1` | LMAP-003 | Date-only event_time assertion; no time/timezone inference; correction chains supersede originals. | Nine-correction 18-assertion proposal checker/tests. | Claim/source-version evidence lineage and incident ID allocation. |

### Test coverage status

- Exact token capture: now complete for the 375 revision rows and all 291 incident / 866 source objects at the pinned source. The latest run's capture artifact is documented in §7.
- Source/revision identity derivation: helper and focused tests exist; the UUIDv4 incident allocator completed its authorized all-or-nothing run; 291/291 IDs are committed in the immutable allocation manifest.
- Collection cardinality and raw-array grouping: synthetic tests exist and passed; they do not execute production mapping.
- Date-correction supersession: nine-pair checker/tests exist; no timing IDs or target assertions were generated.
- Direct target-record transformations: not yet acceptance-tested end-to-end.
- `legacy_mapping` record construction: still incomplete. Each proposed target needs its own deterministic/pure transformation spec, at least one pinned test reference, at least one evidence reference and an explicit approval reference. No such production mapping records exist.

The next implementation should be a proposal-only transformation fixture runner over the pinned capture artifact and synthetic target schemas. It must reject incomplete target construction, duplicate target writes, missing evidence/test refs, absent approval refs, any D/A/P mutation, and any attempt to infer a source version from URL or publication time. No production target generation is implied.


## Latest source-capture verification — 22 December 2026

The incident/source capture runner was rerun after adding crosswalk source-pin and metadata guards. Full push #3452, PR validation #3453 and GitLab backup #8514 all passed at `9a7e3b7407a1d6880935904bc21d26120febfe7d`.

Latest artifact `p1-v2-incident-source-raw-token-capture` (ID `17538832295`) has SHA-256 `923835fe51624e53ad2f78fc186cf16bf81b9df6a6546d860568884a23108638`. It confirms 291 incidents, 866 source objects, 16,357 exact raw-token digests, source blob and byte-digest matches, exact crosswalk pins/order/identity, and zero allocated IDs. This supersedes the earlier capture artifact reference in §7; the earlier result remains valid but the latest artifact is the preferred evidence pointer.

The raw-token task is closed. The remaining G1 work is semantic and governance-related, not further source extraction: resolve the paired nested/source-family mappings, finalize transformation fixtures and per-target references, and decide the source-version/claim lineage rules.


## 10. Target-write collision audit and projection decision

The complete 17-pair audit and recommended canonical writer policy are recorded in `P1-V2-MAPPING-TARGET-WRITE-COLLISION-AUDIT-2026-12-22.md`. The key finding: the `revision` and `source` families are flattened views of the same pinned `incidents.json` nested arrays, not independent source files. Fifteen same-value pairs currently propose the same target field; two support-label pairs propose separate incident/source capture collections. The identity anchors LMAP-012/013/019/039 and LMAP-024/025 also need a single-writer contract.

Recommended policy: keep incident nested arrays as the expansion and byte-provenance source; use flattened `revision` and `source` child families as the canonical target writers; convert the paired nested child mappings into no-write provenance assertions. Preserve support labels only on expanded source records. This is a recommendation, not an approval. The current plan/schema cannot express no-write projection assertions; add an explicit assertion role, canonical mapping reference and zero-target-write validation before confirming any of the 17 pairs. All 50 remain PROVISIONAL.


## 11. Approved projection policy applied — 22 December 2026

The maintainer approved the canonical-writer recommendation. The plan now has 16 projection groups, 16 canonical writers and 19 no-write assertion members. LMAP-013/014–021 and LMAP-026–033 are source-projection assertions; LMAP-022/042 are parent-array ordinal assertions against LMAP-041. LMAP-012/024 are expansion-only. Embedded support labels are written only on the expanded source record (LMAP-048/049); LMAP-031/032 retain incident-nested provenance without target writes. Nested publication-time LMAP-027 asserts against canonical LMAP-044.

The new projection contract validator checks exact group membership, canonical references, no-write roles and support-label ownership. The path verifier resolves 29 actual target-field writes; 21 rows have no target-field write. All 50 source templates remain accounted for. No row is approved or executed: all 50 remain PROVISIONAL.


## Target transformation specification coverage — 22 December 2026

Candidate transformation specs and pinned test/evidence references for all 29 canonical field writers are indexed in `config/p1-v2-target-transformation-specification-catalog-0.1.0-proposed.json`. The catalog deliberately excludes the 21 no-write assertion/expansion/grouping rows. The catalog is PROPOSED_NOT_APPROVED; every row remains NOT_APPROVED / NOT_RUN. This does not convert any mapping into a confirmed mapping.


## Maintainer approval — 22 December 2026

The maintainer explicitly approved all 29 canonical field-writing mappings individually as a set. The approval is recorded in PR #384 comment [7949913111](https://github.com/abdymok/40/pull/384#issuecomment-7949913111) and applied row-by-row in the transformation catalog with `approval_status=MAINTAINER_APPROVED` and `approval_ref=PR-384-comment-7949913111`.

Approved canonical writers (29): LMAP-001–011, LMAP-023, LMAP-025, LMAP-034–041, LMAP-043–050.

This closes the semantic field-approval decision for the exact reviewed transformation definitions. It does not approve the 21 no-write assertion/expansion/grouping rows as writers. It does not authorize ID allocation, source-version or claim-source-link creation, target-record generation, production persistence, canonical-ledger mutation, schema freeze, migration, merge or release. Those remain separate gates. All 29 rows remain `execution_status=NOT_RUN`; no target record has been generated.


## Allocation status update — 22 December 2026

The 291-row incident identity crosswalk has been allocated under explicit maintainer authorization. Workflow run 51052462057 passed. Immutable replay manifest: `fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json` (291 unique valid `inc_` UUIDv4 IDs; source order and legacy IDs preserved; source skeleton unchanged). The separate source identity crosswalk and revision-annotation IDs are not allocated. The 29 approved canonical field mappings remain unexecuted. No source versions, claim-source links, target records or production ledger writes exist. Schema/DSL freeze, target-specific construction/evidence acceptance and production storage/operational gates remain open. See execution checkpoint and PR #384 comments 7950011818 and 7950137081.


## Identity allocation update — 22 December 2026

The following ID crosswalks are now allocated and committed under the maintainer's explicit execution authorization:

- 291 incident entity IDs (`inc_` UUIDv4).
- 866 source IDs (`src_` UUIDv5 from exact legacy source_id strings).
- 375 revision-annotation IDs (`rann_` UUIDv5 from exact ordered incident/revision identity pairs).
- 1,732 legacy-mapping IDs (`lmap_` UUIDv4) for the 866 LMAP-043 notes and LMAP-046 source_id occurrences.

The approved 29 canonical field writers remain approved but unexecuted; the 21 no-write rows remain no-write. No target records, source versions or claim-source links have been generated. No timing_assertion is generated from LMAP-003. All identity manifests must be reused exactly and never regenerated. Technical construction, evidence-lineage, schema/DSL, report, compatibility, production persistence and operational-safety gates remain open.


## Candidate generation status — 22 December 2026

All 29 approved canonical field mappings have been applied to a staging-only candidate record set where evidence and mapping rules permit. Candidate set counts: 291 incidents, 866 sources, 375 revision annotations and 1,732 legacy_mapping records (3,264 total). Proposed-schema validation PASS and 8/8 candidate acceptance tests PASS. Artifact ID 17546091536, SHA-256 `d8f3d09eb57cd1f13d64709d124ae478a4e55215115af1c7b44408108144021b`.

No timing_assertion was generated from LMAP-003. No source versions or claim-source links were generated; all source current_version_id values remain null. Candidate records are not production writes. The 29 field mappings are approved and candidate-generated, but production mapping execution, schema/DSL freeze, report acceptance, consumer compatibility and operational safety remain open.


## Latest execution and validation status — 22 December 2026

The 29 canonical field writers are maintainer-approved and represented in 3,264 staging candidate records (291 incidents, 866 sources, 375 revision annotations, 1,732 legacy_mapping records). Candidate schema and cross-record validation PASS; candidate tests 8/8 PASS. Ten blocked migration reports (844 rows) were generated and structurally validated. Bundle artifact ID 17546641175, SHA-256 `0128e5e019735b18d58fde4d1d6a5e0867308a0314f3ea9100e984b70a0f18e8`.

Full push validation #3598, PR validation #3597 and GitLab backup #8605 all PASS at `31b082e6ed157c2df707b0df452302cd003c07e5`. Candidate output remains staging-only; report-specific acceptance is NOT_RUN. No source versions, claim-source links, timing assertions, production records or public exports were created. Schema/DSL freeze, v2 consumer compatibility, production persistence/operational safeguards and final independent certification remain open.


## Staging transaction and final CI update — 22 December 2026

Candidate bundle staging transaction test passed in a temporary SQLite database with synthetic gates; full push validation #3609, PR validation #3608 and GitLab backup #8612 all passed at `8e10bbc93df850f627d1ee9a336291df8d2d576b`. Candidate/report artifact ID 17547750707, SHA-256 `ca73fd7cb6245653c0716fbdd7f36675d065b196bc13343d6b3f5162bca0524e`.

This remains staging-only. It does not close production persistence, real authorization/revocation, rollback/replay/restore/recovery, report acceptance, schema/DSL freeze, consumer compatibility or final certification. The internal delta record was updated to identify genuinely new implementation material. No second Credis review is requested; the prior post-PASS PASS remains accepted.


## Shared infrastructure schema validation update — 22 December 2026

The three shared infrastructure schemas now have a dedicated executable JSON Schema validator and tests. It checked 136 records across 21 fixtures; all 44 records in expected-PASS fixtures were schema-valid and two schema-invalid negative records were rejected. Main CI and backup passed (#3636, #3635, #8629). Schema status remains proposed/not frozen. Storage-level append-only proof for issue_event/vocabulary tables remains open; no production registry or ledger writes occurred.


## Issue-event/vocabulary append-only prototype update — 22 December 2026

A temporary SQLite prototype now passes for issue_event, vocabulary_entry and vocabulary_release_manifest, including digest/sequence checks, immutable supersession, UPDATE/DELETE rejection, invalid-reference rejection and reopen recovery. Push validation #3657, PR validation #3658 and GitLab backup #8644 passed. This closes prototype-level storage behavior only; production persistence and operational authorization/recovery remain open. Schemas remain proposed and unfrozen.


## Transformation catalog freeze status

All 29 canonical writers remain maintainer-approved. The exact catalog blob is pinned in `P1-V2-SCHEMA-DSL-FREEZE-DECISION-2026-12-22.md`; catalog status remains MAINTAINER_APPROVED_NOT_EXECUTED. The proposed no-rename schema/DSL freeze is awaiting separate maintainer approval; no freeze has been applied.
