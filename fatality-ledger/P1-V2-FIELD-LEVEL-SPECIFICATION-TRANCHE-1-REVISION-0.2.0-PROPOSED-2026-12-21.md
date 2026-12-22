# V2 FIELD-LEVEL SPECIFICATION — TRANCHE 1 (REVISION 0.2.0, PROPOSED)
**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Status:** PROPOSED FIELD-LEVEL REVISION — APPROVED DESIGN DIRECTIONS INCORPORATED; NOT IMPLEMENTED OR APPROVED FOR PRODUCTION

## Purpose and boundary

This document consolidates proposed field-level contracts for the source, source-version, source-observation, claim, claim-source-link and claim-assessment record families. It incorporates approved evidence-model and publication-time design directions, including Decision 128. It is the first tranche of the field-level specification, not a claim that the full v2 schema is complete.

No canonical records, source records, claims, assessments, sidecars, validators, exports or public pages are changed. No migration, merge or release is authorized. Existing D/A/P values and adjudications remain untouched.

The contract is deliberately conservative: unknown values remain null or are represented by an explicit unresolved issue; no source snapshot, hash, locator, timestamp, actor or identity may be invented.

## 1. Shared record envelope

Every persisted v2 record in these families MUST contain:

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | Literal `2.0` for this proposed schema release. |
| `record_type` | string | yes | One of `source`, `source_version`, `source_observation`, `claim`, `claim_source_link`, `claim_assessment`. |
| type-specific ID | string | yes | Stable opaque UUID with the prefix specified below. |

IDs are generated once, never derived from names, dates, row order, counts, URLs or other mutable content, and never reused. UUID text is lowercase canonical hyphenated form after the prefix. Records are append-only once referenced; corrections create new records/versions or explicit superseding records.

Timestamps use RFC 3339 date-time with an explicit UTC offset only where the underlying evidence supports that precision and offset. Date-only source dates remain date-only strings. Unknown timestamps are null, not guessed. A timestamp describing a system action must not be substituted for a source publication or event time.

All reference arrays MUST contain unique IDs. Every reference MUST resolve to the correct record type in the same pinned dataset, unless it is explicitly represented as an unresolved migration exception. No dangling reference may be silently ignored.

## 2. Source record — `record_type: source`

**Identifier:** `source_id`, prefix `src_`.

| Field | Type | Required | Rules |
|---|---|---:|---|
| `source_id` | string | yes | `src_` + canonical UUID. |
| `original_url` | string or null | yes | Original URL as captured; null only if unavailable in legacy evidence. Do not normalize away the original value. |
| `publisher` | string or null | yes | Publisher as recorded; unknown is null. |
| `title` | string or null | yes | Available source title; no inferred title. |
| `source_type` | string or null | yes | Descriptive type where known; null if not established. |
| `language` | string or null | yes | BCP 47 language tag where known; otherwise null. |
| `current_version_id` | string or null | yes | `srcv_` reference to the designated current observed version; null if no version is established. |
| `created_at` | string | yes | Ledger record-creation timestamp, distinct from publication/retrieval time. |
| `created_by` | string or null | yes | Actor identifier if known; otherwise null with a linked governance issue where material. |

Source records preserve stable source identity and original metadata. Changes to metadata or source representation MUST NOT overwrite a referenced source record; create a new source version and preserve lineage.

## 3. Source-version record — `record_type: source_version`

**Identifier:** `source_version_id`, prefix `srcv_`.

| Field | Type | Required | Rules |
|---|---|---:|---|
| `source_version_id` | string | yes | `srcv_` + canonical UUID. |
| `source_id` | string | yes | Existing `src_` reference. |
| `observed_at` | string or null | yes | Retrieval/observation timestamp; null if not recorded. Never substitute migration time. |
| `source_condition` | array of strings | yes | Unique values from `available`, `inaccessible`, `removed`, `corrected`, `retracted`, `archived`. Empty only when condition genuinely unrecorded; explain material unknown through issue record. Multiple conditions may coexist. |
| `preserved_wording` | string or null | yes | Exact wording only where preserved; null if not captured. |
| `preserved_copy_ref` | evidence_locator or null | yes | Exact external locator for a retained immutable copy; null only when no retained copy reference is established. The object follows §13.4 of tranche 2. |
| `content_hash` | string or null | yes | Hash plus algorithm in `content_hash_algorithm`; only if computed from the retained bytes. |
| `content_hash_algorithm` | string or null | yes | Algorithm name only when hash exists; both fields null together otherwise. |
| `supersedes_source_version_id` | string or null | yes | Prior version of the same source, if this is a correction/new observation. |
| `recorded_at` | string | yes | Ledger recording timestamp, distinct from `observed_at`. |
| `recorded_by` | string or null | yes | Actor identifier if known. |

A source version is immutable. A later correction, retraction or observation creates another version. `archived` records existence of a preserved copy and does not imply publisher availability or reliability. `inaccessible` does not imply `removed`; neither implies `retracted`.

## 4. Claim record — `record_type: claim`

**Identifier:** `claim_id`, prefix `clm_`.

| Field | Type | Required | Rules |
|---|---|---:|---|
| `claim_id` | string | yes | `clm_` + canonical UUID. |
| `incident_id` | string or null | yes | Existing incident ID when claim is incident-specific; null only for a genuinely non-incident proposition. |
| `proposition_type` | string | yes | Controlled vocabulary: `death`, `quantity`, `identity`, `event_date`, `incident_attribution`, `location`, `civilian_status`, `publication_time`, `other`. |
| `proposition` | string | yes | One atomic, clearly worded proposition. Do not combine independently assessable claims. |
| `subject_ref` | string or null | yes | Existing fatality-unit/cohort/incident reference when applicable; null when not established. |
| `created_at` | string | yes | Ledger creation timestamp. |
| `created_by` | string or null | yes | Actor identifier if known. |
| `supersedes_claim_id` | string or null | yes | Explicit prior claim replaced for current use; must be same proposition lineage and acyclic. |

Claim records state propositions, not whether they are accepted. Do not place an assessment status on the immutable claim record. Contradictory propositions remain separate claims and may be linked through assessments/issues; do not average or silently select them.

## 5. Claim-source-link record — `record_type: claim_source_link`

**Identifier:** `claim_source_link_id`, prefix `csl_`.

| Field | Type | Required | Rules |
|---|---|---:|---|
| `claim_source_link_id` | string | yes | `csl_` + canonical UUID. |
| `claim_id` | string | yes | Existing `clm_` reference. |
| `source_version_id` | string | yes | Exact `srcv_` version relied upon. |
| `locator_type` | string | yes | `url_fragment`, `page`, `paragraph`, `timestamp`, `quotation`, `other`, or `not_available`. |
| `locator_value` | string or null | yes | Exact locator when available; null only for `not_available`. |
| `source_wording` | string or null | yes | Exact relevant wording when preserved; otherwise null. |
| `link_role` | string | yes | `supports`, `contradicts`, or `contextualizes`. |
| `created_at` | string | yes | Ledger creation timestamp. |
| `created_by` | string or null | yes | Actor identifier if known. |

A claim may have multiple links; a source version may support multiple claims. A link identifies what the source is being used to say about the proposition; it does not itself determine claim status or scope allocation. Missing locator precision is explicit, never fabricated.

## 6. Claim-assessment record — `record_type: claim_assessment`

**Identifier:** `claim_assessment_id`, prefix `cas_`.

| Field | Type | Required | Rules |
|---|---|---:|---|
| `claim_assessment_id` | string | yes | `cas_` + canonical UUID. |
| `claim_id` | string | yes | Existing `clm_` reference. |
| `status` | string | yes | `supported`, `disputed`, `superseded`, `unresolved`. |
| `rationale` | string | yes | Explicit reasoning; not a bare status label. |
| `evidence_link_ids` | array of strings | yes | One or more exact `csl_` references relevant to the assessment. Empty only for a documented procedural reassessment with no new evidence; such cases require an issue explaining why. |
| `assessed_at` | string | yes | Assessment timestamp with supported precision/offset. |
| `assessed_by` | string or null | yes | Reviewer/actor identifier; null only where legacy provenance is absent and explicitly flagged. |
| `supersedes_assessment_id` | string or null | yes | Prior assessment for the same claim; null for first assessment. |
| `supersedes_claim_id` | string or null | yes | Claim supersession is separate from assessment supersession; normally null and populated only when this assessment records the explicit relationship. |

Assessment history is append-only. A new assessment supersedes the prior assessment record but does not delete it. Claim supersession and assessment supersession are separate relationships. The current assessment is the unique terminal assessment in a valid chain; branching or cycles are invalid. Source condition never mechanically sets claim assessment status.

An assessment MUST NOT allocate deaths, alter incident attribution, change D, accepted allocations, A or historical/public P. Any scope change requires a separate explicit scope decision; any public correction requires its own evidenced P transition.

## 7. Cross-record constraints and validation

1. IDs are unique within the dataset and have the correct prefix and UUID syntax.
2. `schema_version` and `record_type` are present and agree with the record schema.
3. All references resolve to the expected record type; no cross-type substitution.
4. `source.current_version_id`, when non-null, resolves to a version belonging to that source.
5. A source version's `supersedes_source_version_id`, when non-null, resolves to a version of the same source; no cycles or branching current-version lineage.
6. A claim-source link resolves to one claim and one exact source version.
7. A claim assessment resolves to one claim and only links belonging to that claim.
8. Claim and assessment supersession chains are acyclic and have no ambiguous current terminal.
9. No source condition implies claim status; no claim status implies scope disposition.
10. No assessment operation changes D, A or P.
11. All timestamps pass RFC 3339 validation where timestamp precision is asserted; date-only fields pass ISO date validation.
12. Nulls are permitted only where specified above. An empty string is not a substitute for unknown/null.
13. Immutable referenced records are not updated in place; changes append a version/assessment or an explicit superseding record.
14. Every unresolved material reference, missing actor, missing locator or unsupported historical value is represented in the issue/exception register rather than silently repaired.

## 8. Open decisions before this tranche can be marked fully specified

The following require explicit maintainer resolution before a JSON Schema file or validator is frozen:

- Whether `source_type` is a controlled enum or extensible string and its vocabulary.
- Whether `source_condition` empty array is permitted for legacy rows, and how multi-condition combinations are constrained.
- Whether `preserved_wording` is stored inline or only as a pointer for size/privacy reasons.
- Exact supported hash algorithms and whether hashes are computed only at ingestion or also on later verification.
- The approved claim proposition vocabulary beyond the initial categories listed here.
- Whether a claim may have multiple subjects or must be split into atomic claims with one subject.
- Locator vocabulary extension rules and treatment of unstable URLs.
- Whether assessments may cite an issue record as well as claim-source links.
- Actor identifier namespace and handling of historical unattributed assessments.
- Whether a source may have multiple concurrent observed versions without a single current pointer.
- Exact current-projection derivation and concurrency/write-order controls.

These are real design decisions, not permission to invent defaults. Until resolved, the affected fields remain provisional and Decision 32 remains FAIL / NOT YET COMPLETE.

## 9. Explicit non-actions

This tranche does not implement JSON Schema, create production JSONL sidecars, assign production IDs, populate records, reclassify sources/claims, adjudicate scope, calculate or certify A, reconstruct P, change D/A/P, modify validators, migrate legacy data, merge PR #384 or publish outputs.


## 10. Evidence-model resolution proposal

The remaining source, source-version, claim, claim-source-link and claim-assessment design questions have been consolidated into a decision-ready proposal:

- [P1 v2 evidence-model resolution proposal](P1-V2-EVIDENCE-MODEL-RESOLUTION-PROPOSAL-2026-12-21.md)

It addresses source/content-version versus observation identity, condition history, preservation and hashing, controlled vocabularies, claim atomicity, exact locators, assessment sufficiency and proposed fixtures. This is not yet approved as a field-level contract. The separate source-observation record family is explicitly flagged as a structural choice requiring approval; it has not been added to the schema.


## 11. Approved source-observation record family — next-revision contract

The maintainer approved a distinct `source_observation` record family on 21 December 2026. This section is the normative design direction for the next proposed field-level revision; it is not a production schema or implementation authorization.

### 11.1 Shared envelope amendment

Add `source_observation` to the shared `record_type` vocabulary. Its stable identifier is `source_observation_id` with prefix `srcobs_`, followed by a canonical lowercase UUID. It is append-only and never reused.

### 11.2 Source-observation record — `record_type: source_observation`

| Field | Type | Required | Contract |
|---|---|---:|---|
| `source_observation_id` | string | yes | `srcobs_` + canonical UUID. |
| `source_id` | string | yes | Existing `src_` reference. |
| `observed_at` | string or null | yes | RFC 3339 timestamp with supported offset/precision; null only when historical time is unavailable. Never substitute migration or ledger-entry time. |
| `observation_method` | string or null | yes | Controlled, versioned method code where known; null for unknown legacy method. Do not infer a browser, API or capture method. |
| `outcome` | string | yes | One of `content_observed`, `metadata_only`, `inaccessible`, `removed_observed`, `capture_failed`, `condition_unresolved`. The code describes this observation, not a permanent source status. |
| `source_condition` | array of strings | yes | Unique evidenced conditions from `available`, `inaccessible`, `removed`, `corrected`, `retracted`, `archived`; empty only for a legacy observation whose condition was not recorded. Material unknown requires an issue. |
| `source_version_id` | string or null | yes | Existing `srcv_` reference when content identity is established; null for metadata-only, failed or unresolved observations. |
| `attempt_reference` | string or null | yes | Existing log/capture reference where retained; never fabricate. |
| `result_note` | string or null | yes | Factual short note about the observed result or failure; no unsupported explanation. |
| `issue_refs` | array of strings | yes | Unique issue references for material failure, uncertainty or missing evidence; empty only when no material issue exists. |
| `recorded_at` | string | yes | Ledger record-creation timestamp, distinct from `observed_at`. |
| `recorded_by` | string or null | yes | Actor identifier where known; otherwise null with a governance issue where material. |

### 11.3 Integrity and lifecycle rules

1. Each observation belongs to exactly one source.
2. One observation may link to zero or one source version. It MUST NOT link to a version belonging to another source.
3. Multiple observations may link to the same source version when the content identity is established; each observation remains separately preserved.
4. A new source version is created only when a distinct content/evidence state is established, not merely because another retrieval occurred.
5. A failed or inaccessible capture is preserved as an observation; it does not create a source version or prove that the source was removed, retracted or corrected.
6. `source_condition` is observation-scoped history. Do not overwrite earlier observations when conditions change. A version-level copy of condition data, if retained for compatibility, is non-authoritative and must be traceable to one or more observations.
7. `source_version.observed_at` is deprecated as an authoritative field and MUST be omitted from the canonical v2 source-version schema; capture-event time is authoritative only on `source_observation.observed_at`.
8. A source's `current_version_id` remains a convenience projection, not proof of current publisher availability. It may be null where no unique current version is established.
9. Observation-method and outcome vocabularies require registry definitions, versioning and approval before JSON Schema is frozen.
10. All observation and version references must resolve within the same pinned dataset; no dangling or cross-source reference is permitted.

### 11.4 Required fixture additions

Author synthetic fixtures for: repeated identical retrievals linked to one content version; changed content creating a successor version; failed capture with no version; metadata-only observation; inaccessible publisher with a retained archive; unresolved condition; cross-source version reference rejection; duplicate observation ID rejection; and observation chronology preserved without overwriting prior history. These are fixture requirements, not executed tests.

No production observations or versions are created by this specification change.


## 12. Approved evidence-model contracts — next-revision requirements

The maintainer approved the evidence-model proposal in full on 21 December 2026. The following requirements are approved for incorporation into the next proposed tranche-1 revision. They supersede the corresponding open-design questions in §8, but do not remove the need for exact JSON Schema, vocabulary registry entries, synthetic fixtures and executable validation.

### 12.1 Controlled vocabularies

`source_type`, `proposition_type`, `locator_type`, source-observation method and source-observation outcome MUST use extensible, versioned controlled vocabularies. Each registry entry MUST include a stable code, definition, scope, examples or inclusion/exclusion notes, version, and approval/change reference. Validators MUST NOT silently accept an unregistered new code or silently rewrite an unknown legacy value. Unknown legacy values remain preserved verbatim in the migration exception/issue record until explicitly mapped.

Initial proposition codes are `death`, `quantity`, `identity`, `event_date`, `incident_attribution`, `location`, `civilian_status`, and `other`. `other` requires an explanatory subtype or issue reference. The vocabulary classifies the proposition; it does not establish truth, civilian scope, or an A/P allocation.

### 12.2 Source conditions and preservation

Source conditions are observation-scoped, may coexist only where independently evidenced, and are append-only across observations. An empty condition array is allowed only for unobserved legacy condition data and means unknown, never available; a material unknown requires an issue. A new observation must carry at least one evidenced condition or an explicit unresolved-condition outcome with an issue.

Preserve exact original wording where lawful and proportionate. Where inline preservation is unsuitable, retain an immutable access-controlled copy reference and a precise locator. Neither a normalized paraphrase nor a later reconstruction may be represented as original wording. `preserved_wording` and `preserved_copy_ref` may coexist.

SHA-256 (`sha-256`) is the required baseline for new retained byte objects. Hash the exact retained bytes, record the algorithm, and keep both fields null when no retained bytes were hashed. A hash establishes byte identity only. Verification recomputes from retained bytes and records its own result/time without overwriting the original hash. Do not derive historical hashes from reconstructed text or hash a URL as if it were content.

### 12.3 Claims, links and assessments

Each claim contains one independently assessable proposition. Split independently disputable propositions into separate claims. Aggregate quantity claims must not be expanded into invented person identities. One claim-source link contains exactly one locator target and one evidentiary role (`supports`, `contradicts`, or `contextualizes`); distinct passages or roles require distinct link records. Locator types are controlled and versioned; `not_available` requires a null locator value and a reason/issue where material.

A substantive claim assessment requires a reasoned rationale and one or more evidence-link references. The rationale addresses directness, specificity, provenance, independence, consistency and limitations as applicable. This is a qualitative reasoning checklist, not a numeric score or fixed source-count threshold. Issue references may supplement process context but do not replace evidence links. An empty evidence-link list is permitted only for a procedural reassessment adding no new evidence, with a linked issue and explanation.

Assessment history is append-only. A current assessment may be projected only when the supersession chain is unambiguous. Competing current assessments are retained and flagged; timestamp order alone MUST NOT resolve them. Source condition or source status never mechanically changes claim assessment, and claim assessment never mechanically changes D, A or P.

### 12.4 Fixture status

The SRCV, CLM, CSL, CAS and VOC scenarios in the evidence-model proposal are approved expected scenarios for fixture authoring. SOBS scenarios are also approved. This approval does not mean fixture files exist or tests have run. Decision 32 remains FAIL / NOT YET COMPLETE until the complete field-level specification, JSON Schema, stable error catalogue, executable fixtures and test evidence are independently reviewed.


## Decision 128 — approved next-revision contract (21 December 2026)

The maintainer approved claim-only publication-time authority. The `published_at` and `published_date` fields shown in §2 above are retained here solely as historical proposal text and are **superseded for the next proposed tranche-1 revision**; they must not be carried into the canonical v2 `source` schema. Publication time is represented by a `publication_time` claim and a linked `timing_assertion`, supported by exact source-version claim-source links. Source-level display values, if needed, are read-only projections and never independent evidence. Conflicts remain unresolved/disputed rather than automatically selected. See `P1-V2-PUBLICATION-TIME-PROVENANCE-RESOLUTION-PROPOSAL-2026-12-21.md` for the full contract. This approval does not authorize production data changes, migration, validators, exports, public outputs, D/A/P changes, merge or release. Exact reference typing and projection schema remain to be specified before schema freeze.


## 13. Decision 128 — approved publication-time contract

The maintainer approved Decision 128 on 21 December 2026. This revision therefore removes independently writable `published_at` and `published_date` fields from the canonical `source` record. Publication time is represented by an evidence-linked `claim` with `proposition_type: publication_time`, plus a `timing_assertion` whose `subject_type` is `claim`, `subject_id` is the claim ID, and `temporal_role` is `source_publication_time`. The claim's `subject_ref` identifies the source (`src_`); the claim-source links identify exact source versions and locators. The claim's machine-readable temporal value is not duplicated in free-text `proposition`.

Any source-level publication-time display is a read-only projection, never evidence or an independently writable source field. It may be asserted only when one unambiguous current supported value exists; competing values remain disputed/unresolved and do not yield an arbitrarily selected scalar. Date-only precision remains date-only; explicit offsets remain explicit. Retrieval/observation/recording timestamps are never publication-time fallbacks. First publication and correction/republication are separate propositions where independently relevant. Publication-time claims do not change incident timing, D, A, P, scope or attribution.

### 13.1 Timing evidence reference typing — provisional constraint

For publication-time assertions, `timing_assertion.evidence_refs` MUST resolve to exact `claim_source_link_id` values belonging to the referenced publication-time claim. The current shared timing-assertion contract's broader reference description must be narrowed or replaced with a typed evidence-reference design during cross-tranche consolidation. A timing assertion without exact evidence links is blocked from producing a normalized publication-time projection. The general timing-assertion schema is not frozen by this addendum.

### 13.2 Source-subject typing

For `proposition_type: publication_time`, `claim.subject_ref` MUST resolve to exactly one `source_id` in the same pinned dataset. Each linked `source_version` MUST belong to that same source. This proposition-specific target rule is mandatory even if the serialized reference remains a string in the final schema.

### 13.3 Projection states

The deterministic projection vocabulary is `asserted`, `unknown`, `disputed`, `unresolved`. A scalar date/datetime is emitted only for `asserted`. No value is emitted for the other states. The projection must preserve the precision and offset of its underlying assertion and must be reproducible from the same pinned dataset and assessment state. Exact serialized projection schema and tie/conflict conditions remain to be finalized in the consolidated specification.

### 13.4 Approval boundary

Decision 128 approves this design direction for specification, vocabulary and fixture work. It does not authorize production field changes, legacy-field deletion, migration, validator/export changes, public output changes, D/A/P changes, merge or release. The historical tranche-1 document remains available for audit; this revision is the proposed successor, not a production schema.

## 14. Consolidation blockers carried forward

1. Define the exact typed reference representation for `claim.subject_ref` and `timing_assertion.evidence_refs` across all proposition types.
2. Define the complete deterministic source publication-time projection object and its current-assessment resolution rules.
3. Reconcile all record-family names in the shared envelope, including `issue_event`, `vocabulary_entry` and vocabulary release manifest.
4. Freeze all source-observation, issue-event and vocabulary registry field contracts and their cross-record invariants.
5. Generate JSON Schema and stable error codes only after the consolidated field catalogue and reference graph are stable.

No schema validation or fixture execution is claimed by this proposed revision.


## 15. Decision 129 — approved typed-reference contract

**Maintainer approval: 21 December 2026.**

1. A reference field whose target record family is fixed by its field definition MUST use a simple ID string with the required namespace and target-family validation.
2. A reference field that can target more than one record family MUST use a typed object with exactly `record_type` and `record_id`; the pair must identify one allowed family and a valid ID in that family.
3. Arrays containing references to multiple possible families MUST use typed objects consistently. A validator MUST reject untyped strings, unknown/forbidden record types, namespace/type mismatch, dangling references, duplicate logical references and references outside the same pinned dataset/release.
4. A field MUST NOT accept both typed objects and strings as interchangeable representations merely for convenience. No heuristic inference of target type from ID prefixes is permitted for a multi-family field.
5. Fixed-target fields may use strings even when other fields in the same record use typed objects. This keeps the representation minimal without sacrificing determinism.
6. For publication-time assertions, `timing_assertion.evidence_refs` is fixed to `claim_source_link_id` and therefore uses strings; every link must belong to the referenced `publication_time` claim. The claim's `subject_ref` for `publication_time` is fixed to `source_id` and therefore uses a string, with the proposition-specific same-source constraint.
7. For tranche-2 evidence arrays that may contain either claim IDs or claim-source-link IDs, use typed objects. Where the target is narrowed to a single family, use strings and state that family in the field contract.

This decision governs the next proposed schema revision, field catalogue, reference graph, fixtures and JSON Schema. It does not authorize production changes, migration, validator deployment, D/A/P changes, merge or release.

## 14. Decision 130 — external evidence locator representation

The maintainer approved Decision 130 on 21 December 2026. The `source.preserved_copy_ref` field is an `evidence_locator` object or null, not a bare URL/archive string. The object contract is defined in tranche 2 §13.4 and is shared across the v2 model. The `claim_source_link`'s `locator_type` and `locator_value` remain a distinct precise locator *within* a source version (for example, page, paragraph, timestamp or quotation); they are not the external locator object and must not be conflated with it. A preserved-copy external locator identifies the retained artifact; the claim-source locator identifies the relevant passage or position inside the source version.

Digest, capture-time and source-version semantics are governed by tranche 2 §13.4. A digest establishes byte identity only, not authenticity or claim support. This is approval for specification and fixture work only; no production data change, migration, validator deployment, merge or release is authorized.
## 15. Decision 131 — source relationship record family (approved design)

The maintainer approved a `source_relationship` record family on 21 December 2026. This is a proposed field-level contract for the next revision, not a production schema.

### 15.1 Source-relationship record — `record_type: source_relationship`

Identifier: `source_relationship_id`, prefix `srrel_`, followed by a canonical lowercase UUID. Records are append-only.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `source_relationship_id` | string | yes | `srrel_` + canonical UUID. |
| `source_a_id` | string | yes | Stable `source` record A. |
| `source_b_id` | string | yes | Stable `source` record B; must differ from A. |
| `source_a_version_id` | string or null | yes | Exact A version where the relationship is version-specific; must belong to A. Null for source-level relationship or unknown version. |
| `source_b_version_id` | string or null | yes | Exact B version where relationship is version-specific; must belong to B. Null for source-level relationship or unknown version. |
| `relationship_type` | enum | yes | `mirrors`, `republication_of`, `syndicated_from`, `translated_from`, `quotes`, `derived_from`, `shares_origin_with`, `related_unspecified`. |
| `direction` | enum | yes | `a_to_b`, `b_to_a`, `undirected`, `unknown`. Meaning is origin/source A to derivative/target B for directed relationship types. |
| `relationship_status` | enum | yes | `supported`, `disputed`, `unresolved`. This is the assessment of the relationship, not a source reliability or claim status. |
| `evidence_refs` | array[typed_reference] | yes | References to `source_version`, `source_observation` or `claim_source_link`; every item has exactly `record_type` and `record_id`. Empty only when status is `unresolved`, with an explicit rationale explaining the evidence gap. |
| `evidence_locators` | array[evidence_locator] | yes | External artifacts documenting the relationship; empty when none are retained/available. |
| `rationale` | string | yes | Explain the observed relationship, evidence, limitations and why direction/status were assigned; never infer derivation from textual similarity alone. |
| `supersedes_relationship_id` | string or null | yes | Prior record for the same source pair and relationship proposition; null for first record. |
| `recorded_at` | timestamp | yes | Ledger recording time with explicit UTC offset. |
| `recorded_by` | string or null | yes | Actor identifier where known; null only for legacy provenance explicitly flagged. |

### 15.2 Direction and type constraints

1. `mirrors`, `republication_of`, `syndicated_from`, `translated_from`, `quotes` and `derived_from` require `a_to_b` or `b_to_a` when direction is known. `unknown` is permitted where evidence cannot establish direction. `undirected` is invalid for these types.
2. `shares_origin_with` is undirected; it requires `undirected`. If only a possible shared origin is suspected and not established, use `relationship_status: unresolved` and `direction: undirected` with rationale. Do not state a shared origin as supported without evidence.
3. `related_unspecified` permits `undirected` or `unknown`; it MUST NOT be used to imply derivation or dependence.
4. `source_a_id` and `source_b_id` must be distinct. Version IDs, when present, must resolve to the corresponding source. A relationship cannot point a source to itself.
5. A relationship between sources does not mean every version of either source shares that relationship. Version-specific claims must name the exact versions; otherwise the relationship is explicitly source-level.
6. Duplicate active assertions for the same pair/type/version scope are prohibited unless they represent distinct evidence/assessment history through a valid supersession chain. Supersession chains must be acyclic and have one unambiguous terminal record.
7. No numeric independence score, authority score or reliability score is introduced by this record. Those are separate assessment dimensions and require separate design.

### 15.3 Evidentiary and analytical safeguards

1. Similar wording, common topic, identical facts or publication proximity alone do not establish copying, syndication or derivation.
2. A translation, quotation or republication remains a distinct source record and may be cited for its own wording, timing, corrections, omissions or publisher actions; it is not independent corroboration of the same underlying assertion merely because it is another outlet.
3. Do not count a mirror/repost/translation/syndicated copy as an independent origin for the same proposition when the relationship is established. Preserve all source links and explain dependence in the relevant claim assessment.
4. `unresolved` does not mean independent and does not mean dependent. Do not silently classify it either way.
5. Relationship status never mechanically changes a claim assessment, source condition, source authority, reliability, scope decision, D, A or P.
6. The record is an evidence-based relationship assertion, not a universal publisher ranking or a claim that all content from the two sources is dependent.

### 15.4 Controlled vocabulary and future assessment model

Relationship types and direction/status codes must be pinned to a versioned controlled vocabulary before executable schema freeze. Source authority, reliability and independence must remain separate. This decision defines the relationship record and its safeguards only; it does not approve a numeric score, universal trust ranking or automatic weighting algorithm.
## 16. Decision 132 — source authority and reliability assessment contract (approved design)

The maintainer approved separate, reasoned assessments of source authority, source reliability and source independence. This is a proposed field-level contract for the next revision, not a frozen executable schema.

### 16.1 Source-assessment record — `record_type: source_assessment`

Identifier: `source_assessment_id`, prefix `sasm_`, followed by a canonical lowercase UUID. Records are append-only.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `source_assessment_id` | string | yes | `sasm_` + canonical UUID. |
| `assessment_dimension` | enum | yes | `authority`, `reliability` or `independence`; dimensions are never collapsed into one trust score. |
| `subject_refs` | array[typed_reference] | yes | Authority/reliability: exactly one `source` or `source_version`; independence: exactly two distinct `source` records or two `source_version` records. |
| `assessment_scope` | string | yes | Explicit subject-matter/proposition scope and, where relevant, geographic, temporal or operational bounds. Must not be an unqualified universal judgment. |
| `assessment_conclusion` | string | yes | Reasoned qualitative conclusion, including what the assessment does and does not establish. No numeric score, star rating, ordinal grade or automatic ranking. |
| `assessment_status` | enum | yes | `current`, `disputed`, `unresolved`, `superseded`. |
| `evidence_refs` | array[typed_reference] | yes | References to `source_version`, `source_observation`, `source_relationship` or `claim_source_link`; empty only for `unresolved`, with explicit explanation of the evidence gap. |
| `evidence_locators` | array[evidence_locator] | yes | External retained artifacts supporting the assessment; empty when none exist. |
| `rationale` | string | yes | Explain the evidence, method, limitations, contrary evidence and relevance to the stated scope. |
| `assessed_at` | timestamp | yes | Assessment time with explicit UTC offset. |
| `assessed_by` | string or null | yes | Reviewer/actor identifier; null only for legacy provenance explicitly flagged. |
| `supersedes_assessment_id` | string or null | yes | Prior assessment in the same dimension, subject and scope lineage; null for first assessment. |

### 16.2 Dimension-specific constraints

1. **Authority** is contextual competence or standing for a particular subject. It is not general trustworthiness, accuracy or independence.
2. **Reliability** concerns demonstrated dependability for the information and scope assessed. It must identify the relevant evidence base and time/context limitations; a publisher's reputation alone is insufficient.
3. **Independence** concerns separate evidentiary origin for the exact source pair and scope. It must cite the relevant `source_relationship` records where known. An unresolved relationship remains unresolved; absence of a recorded relationship is not proof of independence.
4. Independence is pair- and proposition-sensitive. A source pair may be independent for one item and derivative for another; do not generalize a single relationship to all content.
5. The `source_relationship` record remains the primary structured assertion of a specific relationship. A source assessment may summarize its significance but must not contradict or silently replace it.
6. No numeric, ordinal or star-based score, universal source ranking, fixed source-count threshold or automatic trusted-source list is permitted.
7. A source assessment does not automatically determine a claim assessment. The claim assessment must explain how authority, reliability and independence affect the specific proposition and evidence links.
8. Source assessments never automatically change scope, attribution, D, A or P. No automatic arithmetic or acceptance rule may be derived from them.
9. Supersession is append-only and must preserve prior conclusions, evidence and rationale. A changed scope is a distinct assessment lineage unless the prior record is explicitly superseded with the scope change explained.
10. Competing current assessments are preserved as `disputed`; they must not be silently resolved by selecting the newest record or a preferred assessor.

### 16.3 Separation rule

`authority`, `reliability` and `independence` are distinct dimensions. A source may be authoritative but unreliable on a particular claim, reliable but not authoritative, or independent but weakly evidenced. None implies either of the others. These assessments are aids to transparent reasoning, not automatic claim adjudication.

## 17. Decision 133 — incident identity decisions and lineage

### 17.1 Record family

Add `incident_identity_decision` (`iidc_` / `incident_identity_decision_id`) as a proposed append-only record family. Incident records retain stable identifiers; descriptive corrections and assessment changes do not create a new incident identity.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `incident_identity_decision_id` | string | yes | Stable ID in the `iidc_` namespace. |
| `operation` | enum | yes | `match`, `merge`, `split`, `reject_match`, `reopen_identity_review`. |
| `predecessor_incident_refs` | array[typed_reference] | yes | Incident records considered or superseded by the decision; cardinality constrained by operation. |
| `successor_incident_refs` | array[typed_reference] | yes | Resulting/current incident records; cardinality constrained by operation. |
| `decision_status` | enum | yes | `proposed`, `accepted`, `rejected`, `disputed`, `unresolved`, `superseded`. |
| `qualitative_confidence` | enum | yes | `high`, `moderate`, `low`, `indeterminate`; not a probability or numeric score. |
| `evidence_refs` | array[typed_reference] | yes | Evidence supporting and contradicting the identity decision. |
| `rationale` | string | yes | Explain matching features, contradictions, limitations and rejected alternatives. |
| `claim_evidence_allocation` | array[object] | yes | Explicit mapping of claim/evidence references to successor incident IDs; unresolved items must be marked unallocated with a reason. |
| `decided_at` | timestamp | yes | Decision time with explicit UTC offset. |
| `decided_by` | string or null | yes | Actor/reviewer identifier; null only for explicitly flagged legacy provenance. |
| `supersedes_decision_id` | string or null | yes | Prior decision in the same identity lineage; append-only supersession. |

### 17.2 Identity and lineage constraints

1. Similar dates, locations, descriptions, source wording or event categories are candidate-generation signals only; none independently proves incident identity.
2. A `match` decision links evidence about the same incident without collapsing or deleting incident records. A rejected candidate remains auditable.
3. A `merge` requires at least two predecessor incidents and one successor incident. Every predecessor remains addressable, with its history preserved and a resolvable successor link.
4. A `split` requires one predecessor and at least two successor incidents. Each claim/evidence item must be allocated to a successor or explicitly left unallocated with a reason; no silent duplication or loss.
5. `reopen_identity_review` preserves the prior decision and opens a new review lineage when material contradictory evidence appears.
6. Conflicting or insufficient evidence produces `disputed` or `unresolved`; no forced match, merge or split is permitted to make counts reconcile.
7. Qualitative confidence is reasoned and non-numeric. `indeterminate` is valid and must not be coerced to low or high.
8. All incident references must resolve within the pinned dataset/release. Duplicate, dangling, cross-release or wrong-family references are rejected.
9. Claim/evidence allocation is explicit and auditable. A claim must not be silently assigned to multiple successor incidents unless the underlying proposition genuinely applies to each and the rationale says so.
10. No identity operation automatically changes D, A, P, scope classification, attribution or publication. Any count consequence requires a separate explicit, evidence-linked adjudication.
11. Identity decisions and their supersession are append-only. No predecessor record, prior decision or allocation history may be deleted or overwritten.
12. The exact nested allocation-object schema, stable error codes, operation-specific cardinality rules and canonicalization remain to be frozen in the executable schema contract.

### 17.3 Proposed executable allocation-object contract (0.1.0-proposed)

The nested `claim_evidence_allocation` item is proposed as:

- `item_ref`: typed reference to exactly one `claim`, `claim_source_link`, `source_version` or `source_observation`.
- `allocation_status`: `allocated` or `unallocated`.
- `successor_incident_ref`: one typed `incident` reference when allocated; null when unallocated.
- `unallocated_reason`: required non-empty text only when unallocated; null when allocated.
- `shared_application_rationale`: null unless the same item is intentionally applicable to more than one successor, in which case each allocation carries a non-empty rationale.
- `rationale`: required explanation for the mapping or non-allocation.

Every item in the decision's `evidence_refs` must appear in the allocation list; unlisted items are silent loss and are rejected. An item may not be duplicated across successors unless each allocation explicitly explains the shared application. Every allocated target must be one of the decision's successor incidents. A merge requires at least two distinct predecessor incidents and exactly one successor; a split requires exactly one predecessor and at least two distinct successors. These cardinality rules do not collapse or delete predecessor records. The executable schema enforces local object shape and merge/split cardinality; semantic validation enforces evidence coverage and allocation consistency.

This is a proposed schema-level interpretation of approved Decision 133 and the existing §17.2 rules. It remains `0.1.0-proposed` pending full schema review; it does not establish external incident-history resolution, append-only storage proof, supersession acyclicity or D/A/P non-mutation integration. No production identity record is created or changed.


## 18. Decision 134 — incident facts and event descriptions

The existing `claim`, `claim_source_link` and `claim_assessment` families are the sole proposed model for incident facts; no separate mutable `incident_fact` family is introduced.

1. An incident-specific claim MUST reference its stable `incident_id`. `subject_ref` identifies a fatality unit, cohort or incident only where the subject is established; it remains null where identity is not established.
2. Each independently assessable proposition MUST be a separate atomic claim. Event date, location, damage type, incident attribution, identity, quantity and civilian status are distinct propositions when independently assessable. Existing controlled proposition types are used where available; the exact damage-type vocabulary remains a separate vocabulary-governance dependency.
3. A source's statement is preserved through its exact source version, claim-source link, locator and wording where available. A source report does not become an accepted incident fact merely because it is recorded.
4. Contradictory accounts are separate claims with separate source links and assessments. Do not average quantities, silently choose a narrative, or overwrite a competing proposition.
5. Claim content is immutable after creation. A changed or corrected proposition is represented by a new claim with explicit supersession only when it is the same proposition lineage; otherwise it is a distinct claim. Assessment changes append a new assessment and preserve the prior one.
6. A correction to one proposition must not overwrite unrelated claims. A derived incident summary must identify its projection rules and source claim/assessment set; it is not independent evidence and must be reproducible.
7. No claim, assessment or summary automatically changes scope disposition, incident attribution, D, A or P. Those effects require the separate explicit, evidence-linked decision appropriate to that ledger.
8. Unknown facts remain unknown. A null subject, unresolved assessment or missing locator must not be replaced with inferred identity, invented precision or fabricated source detail.
9. Exact damage-type vocabulary, projection schema, projection versioning and stable error codes remain open for later vocabulary and projection contracts.


## 19. Decision 135 — event time and location precision

1. Event occurrence time MUST be represented as a claim of proposition type `event_date` or another approved time proposition type; it MUST NOT be conflated with publication time, capture/retrieval time or assessment time.
2. Preserve the precision actually supported: date-only, approximate date/time, bounded interval or exact timestamp. Do not manufacture time components or narrower bounds.
3. Preserve the source's original temporal expression in the claim proposition and its exact source wording/locator in the claim-source link where available. A normalized temporal value is a derived representation and must retain a traceable link to the original claim.
4. A timezone or UTC offset may be attached only when evidenced. Do not assume Kyiv time, the publisher's locale or the machine's local timezone for an undated/offset-free statement. Any UTC conversion is derived and must not replace the original expression.
5. An interval remains an interval; approximate or uncertain bounds must not be converted into exact endpoints. Conflicting event-time claims remain separate, attributed and assessed.
6. Location claims use proposition type `location` and preserve the evidenced geographic granularity: settlement, administrative area/district, street, facility, address or coordinate. More precise forms are permitted only where the source evidence supports them.
7. Do not infer a street, facility, coordinate or exact point from a district or settlement name. Do not silently broaden a precise location if that would remove material evidentiary information.
8. If a location is ambiguous, disputed or only partially specified, preserve the ambiguity in the claim and assessment. Unknown location is not a license to infer from a headline, nearby landmark or unrelated incident.
9. Multiple sources may describe different levels of precision without being contradictory; retain each source's own claim and assess whether the statements are compatible, nested or genuinely conflicting.
10. Derived incident timelines and maps must identify their input claims, transformation rules and precision loss. They are reproducible projections, not independent evidence.
11. Event-time and location claims do not automatically establish incident identity, attribution, civilian status, death quantity, D, A or P. Each requires its own evidence and applicable adjudication.
12. Exact structured temporal/location value objects, coordinate reference-system policy, geographic vocabulary release, interval syntax and stable error codes remain open for the consolidated schema contract.


## 20. Decision 136 — incident attribution claim contract

### 20.1 Claim representation

1. Incident attribution MUST use an atomic claim with `proposition_type: incident_attribution`; it is not a mutable incident label or an automatic property of the incident record.
2. Each claim MUST describe one attributable proposition and one target. If a source attributes an event to multiple distinct actors, create separate claims unless the source explicitly identifies a single joint actor/entity.
3. Add the following proposed fields to the `claim` record for attribution propositions; they are null/not applicable for other proposition types:

| Field | Type | Required | Contract |
|---|---|---:|---|
| `attribution_target_type` | enum or null | yes | `person`, `organization`, `state`, `armed_group`, `unknown`, `other`; null for non-attribution claims. |
| `attribution_target_label` | string or null | yes | Exact target wording from the source or explicit project formulation; null only when the target is genuinely unidentified. |
| `attribution_target_ref` | string or null | yes | Existing verified identity reference if one exists; otherwise null. No inferred or fabricated target IDs. |
| `attribution_role` | string or null | yes | Exact role/action attributed (for example, launched, carried out, ordered, supported); preserve source wording and do not collapse distinct roles. |
| `attribution_basis` | enum or null | yes | `direct_observation`, `official_statement`, `eyewitness_statement`, `analytical_assessment`, `unverified_allegation`, `denial`, `other`; descriptive provenance only. |

### 20.2 Attribution safeguards

1. The source's exact wording, source version, locator and claim-source-link role remain the evidence record. Structured attribution fields do not replace that provenance.
2. `attribution_basis` describes how the attribution is presented or sourced; it is not a reliability rating, truth value or automatic assessment status.
3. A denial is recorded as a separate, attributable claim with its own source links; it does not erase the allegation it disputes.
4. Competing attributions remain separate claims. A claim assessment must explain the evidence, directness, limitations, contradictions and source relationships relevant to that particular proposition.
5. A stable `attribution_target_ref` is permitted only when it resolves to an existing, appropriate identity record in the pinned dataset. Otherwise preserve the exact label and null reference.
6. Do not infer an actor from weapon type, trajectory, direction, geographic proximity, political context or other circumstantial indicators alone. Such material may be preserved as contextual evidence but does not become attribution without an explicit, reasoned assessment.
7. Unknown target, unknown role or unresolved attribution remains explicitly unknown; never invent a person, unit, organization or command relationship.
8. Attribution does not automatically establish civilian/combatant status, non-combatant status, scope eligibility, incident identity, death count, D, A or P. Each is a separate proposition and, where applicable, a separate adjudication.
9. A source's assertion, an official assertion, an eyewitness assertion and a project assessment must remain distinguishable. None is automatically promoted to a project conclusion.
10. The target identity-reference family, exact role vocabulary, multi-target joint-attribution syntax and stable error codes remain open for later schema/vocabulary governance.


## 21. Decision 137 — civilian/non-combatant status and scope separation

1. Status evidence MUST be represented as an atomic claim using `proposition_type: civilian_status` and linked to the relevant person/fatality unit or cohort only where that subject is established.
2. Status is event-relevant and time-bounded. A status claim must identify the event/time context it addresses; status at another date or in another context must not be silently carried forward.
3. Preserve the source's exact status wording and attribution through its source version, locator and claim-source link. A source's use of terms such as civilian, soldier, volunteer, reservist, police, security personnel or veteran is not itself a project adjudication.
4. Distinguish descriptive status conclusions `civilian`, `combatant`, `other_non_combatant`, `unknown` and `disputed`. These labels do not create an automatic scope decision. `unknown` and `disputed` remain valid terminal/current assessment outcomes where evidence is insufficient or conflicting.
5. Do not infer event-time status solely from military affiliation, employment, reserve status, leave status, uniform, location, occupation, prior service or another single contextual attribute. The evidence and rationale must address the person's relevant role and circumstances at the event.
6. Civilian/non-combatant status and project inclusion are distinct questions. A status assessment does not automatically accept or exclude a death; scope eligibility requires its own explicit, evidence-linked `scope_decision` under the existing allocation contract.
7. A scope decision must not silently rewrite the underlying status claim. New status evidence creates a new claim or assessment as appropriate; any scope consequence is separately adjudicated and preserves its history.
8. Military fatalities remain outside the project's civilian/non-combatant register scope even where leave status or other contextual facts are recorded; no leave-status exception is inferred. Any disputed status is retained as disputed pending explicit adjudication rather than silently accepted.
9. Status claims and assessments do not automatically change documented deaths D, accepted allocations A, or historical/public minimum P. Those values change only through their separately specified evidence-linked processes.
10. Exact controlled status vocabulary release, event-context object, cohort application rules, status-assessment disposition mapping and stable error codes remain open for the consolidated schema contract.


## 22. Decision 138 — scope adjudication and allocation integrity contract

### 22.1 Scope decision

1. Scope eligibility MUST be recorded as an explicit `scope_decision`, not inferred from a source label, source authority, attribution claim, status assessment or incident summary.
2. Each scope decision MUST identify: the subject being adjudicated; the applicable scope-policy identifier and version; disposition; decision status; evidence/claim references considered; rationale; decision time; and assessor/decision provenance.
3. Dispositions MUST distinguish `accepted`, `excluded`, `pending` and `indeterminate`. Pending and indeterminate are not aliases for excluded, and neither may be silently counted as accepted.
4. A scope decision applies only to its identified subject and stated scope. It must not silently propagate to other people, deaths, incidents or periods.
5. A later reassessment creates a new append-only decision linked to the decision it supersedes or revises. The previous decision, evidence basis and effective allocation remain auditable.

### 22.2 Quantity allocation

1. Each allocation MUST identify its source documented-death unit or aggregate unit, target accepted contribution/ledger unit, quantity and evidence-backed decision basis. Quantity MUST be a positive integer; zero allocations are represented by absence of an allocation plus an explicit decision outcome, not a zero-quantity row.
2. Allocation units within a declared partition MUST be mutually exclusive. Overlapping allocation units or double-counting the same death are invalid unless the partition contract explicitly models a non-additive relationship.
3. A complete allocation partition MUST reconcile exactly: sum(accepted allocations) + sum(other explicitly classified partition quantities) = D for the same snapshot, scope and unit of measure. The partition must declare its completeness and the exact D snapshot it reconciles against.
4. An incomplete partition MUST retain an explicit `unallocated_remainder` with a non-negative quantity and a reason/status. The remainder is not an accepted contribution and is not silently discarded. Do not label a partition complete while a positive remainder or unresolved overlap remains.
5. Allocation quantities must be supported by evidence and explicit adjudication. Aggregate quantities may remain aggregate; do not manufacture person-level identities to satisfy a quantity or partition.
6. If D itself is unknown, provisional, conflicted or tied to a different snapshot/scope, the allocation partition cannot claim exact complete reconciliation against it. Preserve the unresolved state and identify the blocking dependency.
7. Pending, excluded and indeterminate scope outcomes do not enter accepted allocations. Any separately recorded non-accepted quantities must not be conflated with accepted A.

### 22.3 History and metric separation

1. Scope decisions, allocation decisions, reversals and corrections are append-only. A correction references the prior decision/allocation, states the reason and evidence, and records its own effective time and decision provenance.
2. Reversal does not delete the original allocation; it creates a traceable compensating decision/event and preserves the historical state before and after the reversal.
3. A is a projection of valid accepted allocations at a specified checkpoint and schema/policy version. It is not independently typed in by an operator or calculated from source statements without adjudication.
4. Changes to accepted allocations may change A, but MUST NOT silently alter D. D changes only through its own documented-death evidence and correction process.
5. Changes to D or A MUST NOT silently rewrite a historical/public P checkpoint. P changes only through the separately governed public-minimum checkpoint transition process.
6. No automatic balancing, forced attribution, invented identity, negative remainder, hidden overlap or implicit scope inheritance is permitted.
7. Exact nested allocation object schema, partition-key vocabulary, treatment of split/merged aggregate units, checkpoint projection formula, stable error codes and executable validation remain open for the consolidated contract.


## 23. Decision 139 — documented-death zero snapshot contract

### 23.1 Required snapshot boundary

1. A `documented_death_snapshot` with `documented_death_total: 0` MUST be supported by an explicit, completed evidence-review snapshot. Zero is not the default value of an empty collection.
2. The snapshot MUST identify: `snapshot_id`; exact scope and scope-policy/version; as-of/cutoff time and timezone/precision; documented-death definition/version; source inventory and source-version/snapshot references; review/search coverage; inclusion and exclusion rules; unresolved candidate items; known gaps/limitations; review completion status; assessor and provenance; and a reproducible reference to the reviewed evidence set.
3. The evidence boundary MUST be explicit enough for another reviewer to understand what was searched, what was not searched, which periods/locations/populations were covered, and what a zero result does and does not assert.
4. A zero total is valid only when the defined review is complete for the declared boundary, no qualifying documented-death unit remains identified within that boundary, and no unresolved candidate could change the total.

### 23.2 Incomplete and unresolved states

1. Missing register rows, an empty file, missing source inventory, failed ingestion, unavailable source, incomplete review, unresolved candidate, or unbounded scope MUST NOT be represented as a verified D=0.
2. Where review is incomplete or coverage is materially limited, the snapshot MUST use an explicit non-final state such as `incomplete`, `unknown` or `provisional`, with the reason and outstanding work. Exact enum values remain subject to the shared status vocabulary contract.
3. An unresolved candidate death that may qualify prevents a definitive zero. It must be retained with its evidence and unresolved disposition rather than silently excluded.
4. A zero finding applies only to its declared scope, time boundary, definition and evidence coverage. It does not establish that no deaths occurred outside those limits or in populations/territories not reviewed.
5. A later-discovered qualifying unit creates a new snapshot/revision with explicit lineage and reason; it must not overwrite the historical zero snapshot.

### 23.3 Metric separation

1. D=0 does not imply A=0. Accepted-allocation state must be independently established against the relevant D snapshot and allocation contract.
2. D=0 does not imply P=0. A public-minimum checkpoint requires its own dated, evidence-linked composition and transition history.
3. No automated default, empty-array reduction, import fallback or serializer behavior may create a zero snapshot without the required review evidence.
4. Exact source-coverage taxonomy, review completion evidence, zero-snapshot object schema, status enum release, stable error codes and executable validator remain open for the consolidated contract.


## 24. Decision 140 — public-minimum checkpoint and transition contract

### 24.1 Checkpoint identity and contents

1. Each P checkpoint MUST be an immutable, uniquely identified record representing a specific public statement at a specific point in time.
2. Required checkpoint attributes: `public_minimum_checkpoint_id`; exact integer `published_minimum`; as-of time and precision; publication time; publication artifact/reference or explicit reason unavailable; scope and definition/version; evidence-set references; checkpoint status; composition state; and creation/provenance metadata.
3. The recorded `published_minimum` is the exact public minimum stated at that checkpoint. It is not recalculated from current D, current A, current ledger composition or later evidence.
4. Composition state MUST distinguish known, partially known and unknown composition. Unknown components must remain explicitly unknown; do not fabricate a breakdown to make the total appear complete.
5. The checkpoint records what was publicly stated and supported at that time. Later-discovered evidence belongs to a later checkpoint/transition and must not be silently backfilled into the historical checkpoint.

### 24.2 Append-only transitions

1. Any change from a prior P checkpoint MUST be represented by an explicit `public_minimum_transition` linked to the predecessor and successor checkpoint.
2. A transition MUST identify type (`addition`, `withdrawal`, `correction`, `reattribution` or other governed type), reason, evidence references, effective/as-of time, decision/publication provenance, and signed quantity/component effects.
3. A correction or reattribution MUST preserve the prior component attribution and the revised component attribution where known. If a component is unknown, retain that uncertainty rather than assigning it by inference.
4. A zero-net transition is valid only when its component-level additions and withdrawals/reassignments are both recorded and evidenced. A zero total delta must not conceal material component changes.
5. Transitions are append-only. A prior checkpoint and its transition history are never overwritten or deleted; corrections create a new linked state.
6. A checkpoint may explicitly state that its composition is unavailable or only partially reconciled. Do not force its component values to sum to the total when the underlying breakdown is unknown; record the reconciliation state and limitation.

### 24.3 Separation from D and A

1. P MUST NOT be inferred or populated by arithmetic from D or A. D, A and P have distinct definitions, evidence boundaries and update processes.
2. A change in D or A does not automatically change an existing P checkpoint. Any public change requires an explicit P transition and a new checkpoint where the public statement changes.
3. A P correction does not automatically alter D or A. Any corresponding ledger change must be separately evidenced and adjudicated under those contracts.
4. Injury quantities and injury-derived totals are prohibited from P and all fatality-register projections.
5. Exact checkpoint and transition object schemas, signed-delta encoding, component identity vocabulary, partial-composition reconciliation semantics, publication-artifact reference rules and stable error codes remain open for the consolidated contract.


## 25. Decision 141 — signed transition and arithmetic contract

### 25.1 Sign and numeric representation

1. All public-minimum quantities and transition deltas MUST be integers in the checkpoint's declared unit. Fractional quantities are invalid.
2. The sign convention is fixed: positive signed delta means an addition to P; negative signed delta means a withdrawal from P; zero means no total change.
3. A transition MUST record the exact predecessor checkpoint reference and value, signed total delta, computed successor value, and successor checkpoint reference. Values are not free-standing operator-entered totals.
4. The arithmetic invariant is `successor_P = predecessor_P + total_delta`. The successor value MUST be a non-negative integer. A transition producing a negative successor is invalid.
5. The implementation MUST use checked integer arithmetic and reject overflow, non-integer input, malformed numeric strings, ambiguous signs and values outside the declared numeric bounds. The exact integer-width/maximum remains to be pinned in the consolidated contract.

### 25.2 Component movements

1. Each known component movement MUST carry a signed integer delta using the same sign convention and a stable component reference or explicit unresolved component label.
2. When the predecessor/successor composition is declared complete and fully known, the sum of component signed deltas MUST equal the total signed delta exactly.
3. When composition is partial or unknown, preserve known component movements and explicitly represent the remaining component effect as unknown/unallocated. Do not fabricate component quantities, force known components to sum to the total, or claim full component reconciliation.
4. A reattribution between components records both the negative movement from the predecessor component and the positive movement to the successor component. If total P is unchanged, the total signed delta is zero and the component movements sum to zero when all affected components are known.
5. A zero total delta with no component movements is a no-change transition, not a reattribution. A zero total delta with non-zero offsetting component movements must identify and evidence each movement.
6. A component movement cannot be counted twice, silently netted away, or assigned to an invented component to make arithmetic balance.

### 25.3 Transition integrity

1. The successor checkpoint value MUST equal the predecessor checkpoint value plus the transition's signed total delta. A mismatch rejects the transition.
2. Each transition is applied once to its identified predecessor. Duplicate application, out-of-order application, forked successors without explicit branching governance, or a transition referencing a non-predecessor checkpoint is invalid.
3. A withdrawal cannot exceed the predecessor total. A negative successor is prohibited even when a source or operator supplies that value.
4. Component reconciliation status MUST be explicit: `complete`, `partial` or `unknown`; only `complete` permits an exact component-sum assertion.
5. Transition arithmetic does not create evidence. Every delta and component movement still requires the evidence and decision provenance defined in Decision 140.
6. P arithmetic is isolated from D and A. No transition may derive its quantity from D/A or silently mutate those metrics.
7. Exact numeric bounds, decimal/serialization canonicalization, component-reference rules, unknown-residual representation, duplicate-application key and stable error codes remain open for the consolidated contract.


## 26. Decision 142 — transition identity, ordering and idempotency contract

1. Every transition MUST have an immutable globally unique `public_minimum_transition_id` and an `idempotency_key` scoped to its `publication_series_id` and `predecessor_checkpoint_id`.
2. The transition identity, idempotency key, predecessor, successor, signed delta, component effects, evidence references and canonical content digest are immutable after acceptance.
3. Repeated submission with the same series, predecessor and idempotency key and identical canonical content MUST return/reference the original accepted transition result and MUST NOT apply the delta again.
4. Reuse of the same idempotency key with different canonical content MUST be rejected as an idempotency conflict. It must not overwrite, amend or replace the earlier transition.
5. Each transition MUST reference exactly one predecessor checkpoint and one successor checkpoint in the same publication series. A successor checkpoint MUST identify the transition that created it.
6. A transition may be applied only when its predecessor is the current valid tip of that series, unless a separately governed historical reconstruction/reconciliation operation explicitly authorizes another state path.
7. Missing predecessor, stale predecessor, out-of-order transition, duplicate application, invalid series reference or concurrent competing successor MUST be rejected or placed in an explicit unresolved conflict state. Last-write-wins is prohibited.
8. A corrected or reversed transition is a new transition with a new transition ID and idempotency key, explicit reference to the prior transition, reason, evidence and compensating arithmetic. The prior transition remains immutable and auditable.
9. Multiple publication series may exist only where each has an explicit identity and scope/definition boundary. Branches from one series cannot be silently merged or treated as a single linear public history; any consolidation requires an explicit, evidence-linked reconciliation decision and resulting checkpoint lineage.
10. The idempotency key must be stable across retries and independent of transport attempt identifiers. Exact canonical serialization, digest algorithm, key length/character set, concurrency lock semantics, conflict status codes and series-branch reconciliation schema remain open for the consolidated contract.


## 27. Checkpoint publication and release controls (Decision 143)

1. Internal checkpoint validity MUST be represented separately from public-release authorization and publication state. A valid checkpoint is not, by itself, a published checkpoint.
2. A public release MUST require an explicit, attributable authorization bound to the exact publication series, checkpoint/version and release action. Authorization for one checkpoint/version MUST NOT authorize a different artifact or successor implicitly.
3. A release record MUST identify at minimum the publication series, exact checkpoint/version, released artifact identity, release time and authorization reference. The final field-level representation and identity/digest/signature mechanism remain open.
4. Draft, preview, test and staging artifacts MUST remain distinguishable from released artifacts and MUST NOT be presented as public releases.
5. A failed, interrupted or partially completed publication MUST NOT replace, corrupt or make unavailable the previous valid public release. The successor becomes public only after the complete release operation succeeds and its result is recorded.
6. A correction or retraction MUST be an explicit, authorized, append-only release event linked to the affected release, with reason, evidence where applicable, actor/authority and resulting public state. Earlier release records MUST remain auditable; a correction MUST NOT silently rewrite history.
7. Publication MUST be blocked when any required evidence, validation, authorization or ledger-integrity gate fails or remains unresolved. Operational availability or retry success MUST NOT override these gates.
8. This contract does not prescribe a particular hosting provider, deployment mechanism, signature algorithm, identity provider, authorization role model, artifact digest, transaction protocol, stable error-code catalogue or rollback implementation. Those require a consolidated technical contract and tests.

## 28. Atomic publication transaction and recovery (Decision 144)

1. Publication MUST have a preparation phase and one externally visible commit point. No preparation or staging action may change the current public-release pointer or make the candidate release appear public.
2. Before commit, the system MUST verify the exact checkpoint/version, artifact identity, authorization binding, and all required evidence, validation and ledger-integrity gates. A missing, failed or unresolved required gate blocks commit.
3. The candidate artifact and its release record MUST be durably available before the public state changes. The public pointer/state change and durable release record MUST behave as one logical atomic commit from the perspective of readers.
4. A failure before commit MUST leave the prior public release current and intact. Temporary candidate artifacts may be retained or cleaned up under an auditable policy, but MUST NOT be exposed as released.
5. A failure or timeout with an uncertain commit outcome MUST be resolved by inspecting durable authoritative release state. The system MUST NOT infer success or failure from a timeout alone, blindly retry a non-idempotent operation, or roll back a release that was already committed.
6. Each publication attempt MUST have a stable attempt identity. Retries MUST be idempotently bound to that attempt and to the same publication series, checkpoint/version, artifact identity and authorization. Reuse of an attempt identity with changed content or authorization MUST be rejected.
7. Recovery MUST distinguish at least `not_started`, `prepared`, `committed` and `failed_or_aborted` states. An ambiguous or inconsistent state MUST be held for explicit reconciliation; it MUST NOT be silently promoted, discarded or resolved by last-write-wins.
8. A committed release MUST NOT be erased or rewritten to compensate for later failure or error. A correction or retraction is a new authorized, append-only event linked to the committed release, preserving the prior record.
9. This contract does not yet select a transaction coordinator, storage consistency model, deployment platform, public-pointer implementation, retention policy, cleanup policy, timeout/retry schedule, or stable error-code catalogue. These remain implementation decisions subject to fixtures and review.

## 29. Authorization validity, revocation and audit (Decision 145)

1. Authorization MUST be evaluated for the exact release action, publication series, checkpoint/version and artifact identity. Authorization for one action or artifact MUST NOT imply permission for another.
2. The applicable authorization policy and its version MUST be identifiable at the publication commit point. The verification decision MUST use the policy effective at that point, not a later policy retroactively.
3. Before commit, authorization MUST be rejected if absent, expired, revoked, outside its declared scope, bound to different release details, or unverifiable. A failed authorization check blocks publication regardless of operational availability or prior approval.
4. The release audit record MUST preserve, at minimum, the authorizing actor or authority reference, applicable policy/version reference, grant/authorization reference, verification time, exact action and target binding, and verification outcome. It MUST NOT store credentials, private keys, bearer tokens or other authentication secrets.
5. The authorization verification record MUST be linked to the release attempt and resulting release event so that an auditor can determine which authorization was checked for which artifact and action.
6. Revocation or policy change after a successful commit MUST NOT rewrite or erase the historical authorization verification record or make the system misstate the policy applied at commit. Any subsequent restriction, correction or retraction MUST be a separate explicit, authorized and auditable event.
7. Permission MUST NOT be inferred solely from a role label, repository access, operational capability, previous authorization, or approval of a different checkpoint, version, artifact or action.
8. This contract does not choose the identity provider, role hierarchy, delegation model, quorum, separation-of-duties policy, cryptographic signature format, revocation distribution protocol or stable error codes. Those require explicit policy and implementation decisions.


## 30. Canonical JSON digest profile (Decision 158)

1. Structured v2 JSON records, manifests and reports covered by this profile MUST use `RFC8785-JCS-SHA256-v1`: RFC 8785 JSON Canonicalization Scheme, UTF-8 encoding and SHA-256.
2. The digest input MUST be domain-separated by the exact UTF-8 prefix `P1V2:<record_type>:RFC8785-JCS-SHA256-v1:\n`, followed by the RFC 8785 canonical JSON bytes.
3. The artifact's own digest property MUST be omitted from its preimage: `event_hash`, `content_hash` or `result_digest`, as applicable. No other property may be silently omitted. Explicit null is retained; an absent property remains absent.
4. Strict JSON parsing MUST reject duplicate object member names before canonicalization. Implementations MUST reject invalid/non-I-JSON inputs rather than normalize them into a digestible form.
5. Integer-semantic values MUST remain within the interoperable safe-integer range; values outside that range MUST be rejected rather than rounded. RFC 8785 does not imply Unicode normalization; strings are preserved as supplied.
6. The profile identifier and digest algorithm MUST be pinned in the applicable schema/release/report contract. A different profile requires an explicit versioned change and new fixtures; silent substitution is prohibited.
7. Exact source-file and source-token hashes remain SHA-256 over the retained original bytes, with their own declared algorithm/byte scope. They MUST NOT be replaced by canonicalized JSON digests.
8. A matching digest establishes byte identity under this profile only. It does not prove authorship, authenticity, authorization, source independence, factual truth or semantic validity. Digital signatures and key custody are separate controls.


## 31. Digest-profile binding (Decision 159)

1. Every `issue_event` MUST carry `event_hash_profile: RFC8785-JCS-SHA256-v1`, including synthetic/pre-persistence records where `event_hash` is null.
2. Every `vocabulary_release_manifest` MUST carry `content_hash_profile: RFC8785-JCS-SHA256-v1`, including an unfrozen draft with `content_hash: null`.
3. Every `validation_run_report` MUST carry `result_digest_profile: RFC8785-JCS-SHA256-v1`, including a report whose `result_digest` is null pending computation.
4. A digest-bearing record with a missing or different profile identifier is invalid. A null digest does not permit omission of the profile identifier.
5. Exact-source-byte digests remain separate and MUST retain their exact-byte scope and algorithm metadata; they MUST NOT be relabelled as structured canonical JSON digests.
