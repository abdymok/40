# P1 v2 Incident-Level Mapping and Identity Gap Analysis — 2026-12-22

Status: ARCHITECTURE DECIDED / FIELD MAPPINGS STILL NOT APPROVED  
Legacy source commit: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`  
Legacy file blob: `d3d14459599ef778f5c869629a47695444918567`  
Schema registry: `fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json`  
Mapping plan: `fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json`

## 1. The unresolved incident identity model

The proposed registry declares 27 ledger record families. It does not declare an `incident` ledger record family. `incident` appears among the ten migration-report output definitions, but that is a report row shape, not a canonical ledger record schema.

At the same time, the proposed model uses typed references with `record_type = incident` in at least:
- `claim.subject_ref`
- `incident_identity_decision.predecessor_incident_refs`
- `incident_identity_decision.successor_incident_refs`
- incident references inside claim/evidence allocation structures where permitted by the schema

The whole-dataset resolver derives primary-ID namespaces from ledger schemas. There is no incident schema from which it can derive an incident namespace. A typed incident reference whose target is not included in the dataset graph is therefore unresolved; an external-reference declaration changes the finding to `V2-REF-005` (BLOCKED) until the external target content is loaded.

This is a design decision, not a reason to silently treat the legacy incident ID as a v2 record ID. Two coherent options need explicit selection:

1. **Self-contained incident entity:** add a proposed `incident` record schema and registry entry, define its primary ID and preserved attributes, and include those records in the whole-dataset graph. Update the resolver and fixtures to validate incident references against actual incident records.
2. **External incident identity anchor:** explicitly define incidents as non-ledger identity anchors, replace or clarify typed `record_type: incident` references so they do not falsely imply a ledger record, and provide a versioned, pinned identity manifest with its own validation and completeness rules.

Maintainer decision on 2026-12-22: approve the self-contained incident entity architecture. The proposal branch now defines a first-class `incident` schema and registry entry, constrains typed incident references to the `inc_` UUID namespace, and teaches the whole-dataset resolver the `incident_entity_id` primary field. The schema and resolver integration still require executable fixture/CI validation. The legacy `incident_id` string must be preserved exactly in a pinned crosswalk; it is not the v2 primary ID. Do not derive a target ID from the legacy string or merge/split identities by inference.

## 2. Exact-snapshot incident census

The pinned source contains 291 incident objects. Their top-level fields are consistent across all 291 records:

- `incident_id`: 291 strings
- `incident_date`: 291 strings
- `location`: 291 objects
- `incident_description`: 291 strings
- `documented_deaths`: 291 numeric values; sum = D 666
- `scope_classification`: 291 strings
- `evidence_classification`: 291 strings
- `sources`: 291 arrays
- `last_verified_date`: 291 strings
- `revision_history`: 291 arrays

The 666 documented deaths comprise 190 one-death incidents and 101 incidents with more than one documented death; the largest incident count is 72. These aggregate counts do not establish person-level identity or justify generating 666 `fatality_unit` records without the required individual evidence.

Scope labels in this snapshot:
- `civilian`: 286
- `non_combatant_emergency_personnel`: 2
- `non_combatant_security_personnel`: 1
- `mixed_non_combatant`: 1
- `unresolved`: 1

Evidence-classification labels:
- `official_and_media`: 169
- `media_reported`: 78
- `official_only`: 44

Location components:
- `country`: 291 strings
- `region`: 291 strings
- `district`: 145 strings, 146 explicit nulls
- `settlement`: 264 strings, 27 explicit nulls

No injury field is present in this source-field inventory. No injury field, cohort, or tracking requirement is to be introduced.

## 3. Candidate mapping analysis — not approved

| Legacy field | Candidate v2 representation | Constraint / unresolved issue |
| --- | --- | --- |
| `/incident_id` | Preserve as the stable incident key on claims, units, cohorts, scope decisions and timing assertions; use in the approved incident identity model | No incident ledger family is registered. Typed incident references cannot be resolved until the identity model is settled. |
| `/incident_date` | `timing_assertion`: subject incident, temporal role `event_time`, value kind `date` | 291 date strings. Requires incident identity resolution and date-correction lineage; do not invent a time. |
| `/incident_description` | Candidate `claim` with proposition type `other` | Preserve exact wording and source links; one-claim-per-incident policy and assessment requirements remain to be approved. |
| `/location` and its components | Candidate `claim` with proposition type `location`; preserve each original component and presence state in the legacy mapping/raw capture | No dedicated structured location record or location component fields exist in the listed target families. Do not flatten away field names, nulls, or distinctions. |
| `/documented_deaths` | `incident.legacy_field_captures`, raw aggregate preservation only | Do not create count_cohort records, allocate counts to partitions, manufacture person-level fatality units, or treat D as A. Any future count-cohort semantic mapping is a separate approval gate. |
| `/scope_classification` | Candidate `claim` with proposition type `civilian_status`, retaining the exact legacy label | `scope_decision.status` means pending/adjudicated workflow state, not the legacy scope category. Do not map one directly to the other. |
| `/evidence_classification` | No direct target field identified | `claim_assessment.status` (supported/disputed/superseded/unresolved) is not an evidence-composition label. Preserve raw value until semantics are approved. |
| `/last_verified_date` | No direct temporal role identified | It is a verification date, not event time, source publication time, retrieval time, or ledger-recording time. Preserve raw value; do not relabel it. |
| `/sources/*/supports` | No direct target field identified | Preserve exact labels and presence states; do not reinterpret as source IDs or claim/evidence references. |

The candidate representations above are not field-level approvals and do not authorize any transformation or target generation.

## 4. Mapping-plan status

The current 50-template plan remains PROPOSED / NOT_RUN:
- Incident templates: 33 total, 13 blocked, 20 provisional.
- Revision templates: 9 total, 1 blocked, 8 provisional.
- Source templates: 8 total, 2 blocked, 6 provisional.
- Overall after the approved incident-entity and source raw-capture proposals: zero blocked, 50 provisional, zero confirmed, zero executed mappings.

The aggregate-death template is now provisional as raw preservation only; it is not a count-cohort or person-level mapping.

The following eleven incident templates are now provisional as raw-preservation-only candidates: `/incident_id` targets `incident.legacy_identity.legacy_incident_id` in the exact pinned crosswalk; `/incident_description`, `/last_verified_date`, `/location`, `/location/country`, `/location/district`, `/location/region`, `/location/settlement`, `/scope_classification`, `/evidence_classification`, `/sources/*/supports`, and `/sources/*/supports/*` target `incident.legacy_field_captures`, one capture per source-field occurrence. The legacy `revision_type` template is also provisional against `revision_annotation.legacy_revision_type_raw`. These are unapproved candidates, not semantic mappings or transformations. They preserve raw values and presence states only.

The source-family support templates (`/supports` and `/supports/*`) are provisional raw-preservation candidates on `source.legacy_field_captures`; no evidence-link interpretation is permitted. There are no blocked templates, but all 50 remain provisional and unexecuted. Semantic count-cohort mapping for `/documented_deaths` remains unapproved. No mapping is confirmed or executed.

## 5. Next decision package

Before any of the blocked incident mappings can be confirmed:
1. Complete schema/registry/resolver integration and validate it with positive and negative whole-dataset fixtures.
2. Pin the incident schema and registry, then define and validate a complete 291/291 legacy-to-v2 identity crosswalk.
3. Define exact lossless preservation of incident description and structured location components, including explicit-null states.
4. Approve the distinction between aggregate documented-death cohorts and individually evidenced fatality units.
5. Define the scope-classification and evidence-classification semantics without conflating them with workflow assessment status.
6. Preserve `last_verified_date` as a distinct verification datum unless a valid target temporal role is added and approved.
7. Add positive/negative synthetic fixtures for each chosen mapping and for unresolved incident references.

No mapping was executed. No v2 target records or incident records were generated. No schema was frozen or approved. No production data, D/A/P measure, canonical register, export, or public output was changed.
