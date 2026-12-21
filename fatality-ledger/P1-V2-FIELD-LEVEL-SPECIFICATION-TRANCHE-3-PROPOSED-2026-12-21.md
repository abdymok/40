# V2 FIELD-LEVEL SPECIFICATION — TRANCHE 3 (PROPOSED)
**Date:** 21 December 2026  
**Status:** PROPOSAL ONLY — NOT IMPLEMENTED OR APPROVED FOR PRODUCTION  
**Companions:** Field-level specification tranches 1 and 2.

This tranche specifies proposed fields for revision annotations, unresolved issues, legacy mappings, reassessments/public corrections, A certification, migration reconciliation, dry-run manifests and independent review/sign-off. It does not approve any migration execution.

## 1. Revision annotation — `record_type: revision_annotation`

ID: `revision_annotation_id`, prefix `rann_`. Append-only annotation linked to the immutable legacy revision; it never replaces the legacy row.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `revision_annotation`. |
| `revision_annotation_id` | string | yes | Stable opaque `rann_` UUID. |
| `legacy_source_pin` | string | yes | Exact source commit/snapshot identifier. |
| `legacy_file_path` | string | yes | Exact source path. |
| `incident_id` | string | yes | Existing incident ID. |
| `legacy_revision_id` | string | yes | Exact legacy revision ID. |
| `legacy_revision_index` | integer or null | yes | Original index, unchanged; null only if absent in source. |
| `legacy_old_value_raw` | `raw_value_capture` | yes | Presence-aware raw capture under Decision 152. |
| `legacy_new_value_raw` | `raw_value_capture` | yes | Presence-aware raw capture under Decision 152. |
| `legacy_effective_at_raw` | `raw_value_capture` | yes | Presence-aware raw capture; explicit null and absent remain distinct. |
| `proposed_revision_kind` | string or null | yes | Proposed normalized kind; null when unmapped. Vocabulary remains subject to approved crosswalk and later specification. |
| `mapping_status` | enum | yes | `confirmed`, `provisional`, `blocked`, `unmapped`. |
| `evidence_refs` | array[string] | yes | Exact claim/source-version/review artifact references supporting classification. |
| `rationale` | string | yes | Explicit reasoned mapping. |
| `supersedes_annotation_id` | string or null | yes | Prior annotation for same exact legacy revision; null for first. |
| `recorded_at` | string | yes | Ledger recording timestamp. |
| `recorded_by` | string or null | yes | Actor identifier if known. |

Original legacy fields are copied as raw JSON values, not normalized strings. The source pin/path/record ID must resolve. The annotation's mapping status and proposed kind are separate: an annotation may be provisional, blocked or unmapped. Only `confirmed` may be considered for a migration mapping, and only after independent approval and report-level acceptance. No automatic classification from numeric direction. Supersession is append-only and acyclic.

## 2. Unresolved issue / blocker — `record_type: issue`

ID: `issue_id`, prefix `iss_`.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `issue`. |
| `issue_id` | string | yes | Stable opaque `iss_` UUID. |
| `issue_category` | enum | yes | `evidence`, `identity`, `attribution`, `scope`, `D`, `A`, `P`, `revision_mapping`, `migration`, `validation`, `governance`, `other`. |
| `affected_record_refs` | array[object] | yes | One or more typed `{record_type, record_id}` references; must be non-empty. |
| `unknown_or_conflict` | string | yes | Exact unresolved question/fact. |
| `materiality` | enum | yes | `blocking`, `potentially_material`, `non_blocking`. |
| `affected_gates` | array[string] | yes | Applicable gates, e.g. `A_certification`, `migration`, `validation`, `release`; empty only if explicitly informational. |
| `why_it_matters` | string | yes | Consequence if unresolved. |
| `evidence_refs` | array[string] | yes | Available supporting/contradicting evidence. |
| `next_action` | string or null | yes | Evidence/action needed, if known. |
| `status` | enum | yes | `open`, `under_review`, `resolved`, `superseded`. |
| `resolution_refs` | array[string] | yes | Evidence/decision references for resolution; empty unless resolved/superseded. |
| `resolution_rationale` | string or null | yes | Required for resolved/superseded. |
| `supersedes_issue_id` | string or null | yes | Prior issue if this is a distinct replacement. |
| `created_at` | string | yes | Creation timestamp. |
| `created_by` | string or null | yes | Actor identifier if known. |
| `updated_by_event_id` | string or null | yes | Append-only event/history reference for latest state; null only for initial open state. |

Issues are not edited in place after publication: each state change is an appended issue event or superseding issue record, preserving actor/time/evidence. A blocker is not an adjudication and cannot change D/A/P. Clearing an issue does not itself authorize migration or release.

## 3. Legacy mapping / exception — `record_type: legacy_mapping`

ID: `legacy_mapping_id`, prefix `lmap_`. This contract implements the previously approved migration Decision 50 and Decisions 152–153.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `legacy_mapping`. |
| `legacy_mapping_id` | string | yes | Stable opaque `lmap_` UUID. |
| `source_pin` | string | yes | Exact source commit/snapshot. |
| `source_file_path` | string | yes | Exact source file. |
| `source_record_type` | string | yes | Legacy record family. |
| `source_record_id` | string | yes | Exact legacy record identifier. |
| `source_field_path` | string | yes | Exact source field path in the pinned source schema; must resolve. |
| `source_schema_ref` | string | yes | Exact source schema/version pin used to validate the source path. |
| `legacy_value_raw` | `raw_value_capture` | yes | Presence-aware raw source value under Decision 152. |
| `target_schema_ref` | string | yes | Exact target schema/version pin used to validate every destination path. |
| `mapping_cardinality` | enum | yes | `one_to_one`, `one_to_many`, `many_to_one`, `unmapped`. |
| `mapping_group_id` | string or null | yes | Shared group ID for related multi-source/multi-target mapping; required where needed to reconcile collisions. |
| `proposed_targets` | array[object] | yes | Zero for `unmapped`; otherwise one or more destination objects, each with its own path, justification, transformation, evidence and approval. |
| `many_to_one_reconciliation_ref` | string or null | yes | Independent `review_signoff` record ID; required for a many-to-one collision group. |
| `mapping_status` | enum | yes | `confirmed`, `provisional`, `blocked`, `unmapped`. |
| `exception_issue_id` | string or null | yes | Linked issue where blocked/unmapped or material uncertainty exists. |
| `supersedes_mapping_id` | string or null | yes | Prior mapping record; null for first. |
| `recorded_at` | string | yes | Ledger recording timestamp. |
| `recorded_by` | string or null | yes | Actor identifier if known. |

### Destination object

Each `proposed_targets` item contains `target_record_type`, `target_field_path`, `justification`, `transformation`, `evidence_refs` and `approval_ref`. `transformation` contains a stable `transformation_id`, version, operation/specification, `deterministic=true`, `pure=true` and one or more pinned test/fixture artifact locators. Every destination is independently justified and approved; one-to-many does not inherit approval from the first destination.

### Mapping invariants

- Source and target paths must resolve against the exact pinned schemas. Exact path-string grammar and transformation DSL remain open; do not assume dotted paths, JSON Pointer or another syntax until separately frozen.
- `one_to_one` has exactly one destination; `one_to_many` has at least two, each separately justified/transformed/evidenced/approved; `unmapped` has no destinations and preserves the raw source value as an exception.
- `many_to_one` groups distinct source mappings that target the same destination. The collision is rejected unless an independent review/reconciliation record explicitly accounts for every source value and approves the result. Ambiguous many-to-one is blocked.
- Transformations are deterministic, pure, separately versioned and testable. They cannot silently discard or manufacture source information.
- No mapping may alter incident identity, D, A, P or scope. Such changes require separate evidence, adjudication and approval paths.
- A mapping cannot be `confirmed` without evidence, reasoned review and explicit approval for every destination. Provisional/blocked/unmapped mappings are exceptions, not successful target values.
- Legacy raw values and source pins/paths remain exactly recoverable. Supersession is append-only; prior mappings remain auditable.

## 4. Reassessment event — `record_type: reassessment`

ID: `reassessment_id`, prefix `reas_`.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `reassessment`. |
| `reassessment_id` | string | yes | Stable opaque `reas_` UUID. |
| `affected_record_refs` | array[object] | yes | Exact typed references to incident/decision/checkpoint/contribution/claim as applicable. |
| `prior_state_summary` | string | yes | Explicit prior finding/state, not a mutable pointer alone. |
| `new_finding` | string | yes | What has changed or been newly established. |
| `evidence_refs` | array[string] | yes | New/relevant evidence. |
| `rationale` | string | yes | Reasoned assessment. |
| `disposition` | enum | yes | `no_change`, `scope_redecision_required`, `P_correction_considered`, `other_action_required`. |
| `new_scope_decision_id` | string or null | yes | Separate new decision if one has been made; never inferred from reassessment. |
| `public_correction_id` | string or null | yes | Separate public correction if actually issued. |
| `recorded_at` | string | yes | Timestamp. |
| `recorded_by` | string or null | yes | Actor if known. |

A reassessment preserves prior state and does not itself alter D, A or P. It cannot contain a replacement checkpoint total. Any new scope allocation is a separate scope-decision record; any public correction is a separate P record.

## 5. Public correction — `record_type: p_public_correction`

ID: `pcorr_` + UUID.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `p_public_correction`. |
| `public_correction_id` | string | yes | Stable opaque `pcorr_` UUID. |
| `original_checkpoint_id` | string | yes | Published checkpoint being corrected. |
| `corrected_displayed_total` | integer | yes | Actual corrected figure published; non-negative. |
| `corrected_published_at` | string or null | yes | Actual publication time, precision preserved. |
| `correction_evidence_refs` | array[string] | yes | Evidence of correction and corrected value. |
| `correction_rationale` | string | yes | Explicit explanation. |
| `corrected_publication_ref` | evidence_locator | yes | Exact external locator for the actual published correction; follows Decision 130. |
| `supersedes_public_correction_id` | string or null | yes | Prior correction if corrected again. |
| `recorded_at` | string | yes | Ledger recording timestamp. |

Original checkpoint remains unchanged. A correction is recorded only if actually published; a proposed correction is not a public-correction record.

## 6. A certification record — `record_type: a_certification`

ID: `acert_` + UUID.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `a_certification`. |
| `certification_id` | string | yes | Stable opaque `acert_` UUID. |
| `state` | enum | yes | `not_calculated`, `provisional`, `blocked`, `certified`. |
| `dataset_commit` | string | yes | Exact dataset/source commit. |
| `scope_universe_ref` | string | yes | Exact definition/version of in-scope incident universe. |
| `calculated_A` | integer or null | yes | Non-negative integer only when calculated; null otherwise. |
| `calculation_method_ref` | string or null | yes | Exact calculation code/version. |
| `blocking_issue_refs` | array[string] | yes | Open material blockers. |
| `independent_review_ref` | string or null | yes | Independent review sign-off; required for certified. |
| `reconciliation_report_ref` | string or null | yes | Exact independent D/A/P reconciliation report. |
| `validation_report_refs` | array[string] | yes | Exact validator outputs. |
| `certified_at` | string or null | yes | Required only when certified. |
| `approved_by` | string or null | yes | Authorized approver; required only when certified. |
| `rationale` | string | yes | State and limitations. |

Certification requires complete current adjudication of the defined in-scope universe; no unresolved scope/identity/attribution issue capable of changing A; required source reviews and material conflict dispositions; passing allocation arithmetic and integrity checks; independent D/A reconciliation; and pinned evidence/validation/sign-off. A numeric A may exist while certification remains blocked or provisional. Certification status never changes P and does not follow automatically from successful validation.

## 7. Migration reconciliation report — `record_type: migration_reconciliation`

ID: `mrec_` + UUID. This record describes one pinned source-to-target migration attempt or dry run.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `migration_reconciliation`. |
| `reconciliation_id` | string | yes | Stable opaque `mrec_` UUID. |
| `migration_id` | string | yes | Unique migration/run identifier. |
| `source_commit` | string | yes | Exact v1 source commit. |
| `target_commit` | string or null | yes | Exact proposed target artifact commit; null for pre-write planning only. |
| `migration_code_ref` | string | yes | Exact migration implementation/version. |
| `configuration_hash` | string | yes | Hash of exact declared config bytes and algorithm. |
| `record_identity_map_ref` | string | yes | Exact record-level source/target crosswalk. |
| `report_refs` | array[evidence_locator] | yes | All ten required report artifacts, each exact locator under Decision 130. |
| `fixture_result_refs` | array[evidence_locator] | yes | Exact fixture-output artifacts. |
| `v1_validation_ref` | evidence_locator | yes | Unchanged v1 validator result artifact. |
| `v2_validation_ref` | evidence_locator | yes | Proposed v2 validator result artifact. |
| `D_reconciliation_ref` | evidence_locator | yes | Separate D reconciliation artifact. |
| `A_reconciliation_ref` | evidence_locator | yes | Separate A reconciliation artifact; may be explicitly uncertifiable. |
| `P_reconciliation_ref` | evidence_locator | yes | Separate historical P reconciliation artifact; no inferred composition. |
| `mismatch_register_ref` | evidence_locator | yes | Complete mismatch/exception register artifact, including zero-row result if proven. |
| `reconciliation_state` | enum | yes | `pass`, `fail`, `conditional`, `not_run`. |
| `findings_summary` | string | yes | Clear explanation and limitations. |
| `review_signoff_ref` | string or null | yes | Independent review record, null until completed. |
| `created_at` | string | yes | Run/report creation time. |
| `created_by` | string or null | yes | Preparer/executor identity. |

The record must not claim pass if any required report/fixture/validator/reconciliation is absent or failed. Aggregate totals do not replace record-level matching. Mismatches are explicit records, not silently balanced. D, A and P remain separate; an uncertified A is labelled as such, and P composition uncertainty is retained.

## 8. Independent review/sign-off — `record_type: review_signoff`

ID: `review_` + UUID.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `review_signoff`. |
| `review_id` | string | yes | Stable opaque `review_` UUID. |
| `reviewer_identity` | string | yes | Reviewer identity; private contact data belongs outside public repo where appropriate. |
| `reviewer_qualifications` | string | yes | Relevant expertise and basis for review competence. |
| `independence_declaration` | string | yes | Explicit statement of no material role in preparation/execution and any conflicts disclosed. |
| `review_channel` | enum | yes | `email`, `github`, `other`. |
| `reviewed_artifact_pins` | array[object] | yes | Exact path, commit/blob SHA and hash algorithm/value for each artifact reviewed. |
| `review_scope` | array[string] | yes | Areas actually examined; must not imply review of unexamined areas. |
| `findings` | array[object] | yes | Finding ID, severity, artifact/line, evidence, rationale, recommendation and disposition. |
| `overall_outcome` | enum | yes | `pass`, `pass_with_conditions`, `fail`. |
| `conditions_or_open_findings` | array[string] | yes | Must be explicit; empty only if none. |
| `reviewed_at` | string | yes | Date/time of review, precision preserved. |
| `reviewer_signoff_ref` | evidence_locator | yes | Exact email/PDF/signature review artifact locator under Decision 130. |
| `maintainer_release_authorization_ref` | string or null | yes | Separate maintainer authorization; null until separately granted. |
| `invalidated_by_change_refs` | array[string] | yes | Later material changes that invalidate or reopen review. |

Reviewer must not be the preparer or executor and must disclose conflicts. A review via email is valid if the review package is artifact-pinned, reviewer identity/qualifications/independence are recorded, findings are reasoned and dispositioned, and explicit sign-off is retained. An informal “looks good” is insufficient. Review sign-off is not release authorization. Any material change to reviewed pins invalidates the affected sign-off until re-review.

## 9. Dry-run manifest and acceptance record — `record_type: dry_run_manifest`

ID: `dryrun_` + UUID.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | `dry_run_manifest`. |
| `dry_run_id` | string | yes | Stable opaque `dryrun_` UUID. |
| `source_commit` | string | yes | Exact immutable source pin. |
| `migration_code_ref` | string | yes | Exact code/version. |
| `configuration_hash` | string | yes | Exact config hash. |
| `runtime_environment` | string | yes | Runtime/tool versions sufficient to reproduce. |
| `fixture_refs` | array[evidence_locator] | yes | Complete approved fixture artifacts. |
| `expected_output_hashes` | array[object] | yes | Exact expected artifact locators/digests where deterministic. |
| `actual_output_hashes` | array[object] | yes | Exact actual output artifact locators/digests. |
| `report_refs` | array[evidence_locator] | yes | All ten required report artifacts. |
| `v1_validation_ref` | evidence_locator | yes | v1 validator output artifact. |
| `v2_validation_ref` | evidence_locator | yes | v2 validator output artifact. |
| `rollback_test_ref` | evidence_locator | yes | Rollback test evidence artifact. |
| `acceptance_state` | enum | yes | `pass`, `fail`, `not_run`. |
| `failure_reasons` | array[string] | yes | Required on fail; empty only if pass. |
| `executed_at` | string | yes | Execution timestamp. |
| `executed_by` | string | yes | Executor identity. |

A dry run fails closed on missing outputs, failed fixtures, missing provenance, non-deterministic outputs where determinism is required, failed validators, unreconciled material mismatches or failed rollback. It must run against a pinned copy and cannot write canonical data.

## 10. State transitions and validation constraints

- All IDs unique, stable, prefixed and UUID-formatted.
- All cross-record references resolve to exact type and pinned dataset.
- Legacy raw values remain byte/value recoverable from source pin.
- Revision annotations and mappings are append-only, supersession chains acyclic/unbranched.
- Issue history is retained; no issue disappears because a later report omits it.
- Reassessment, scope decision, public correction, A certification, reconciliation, dry run and review are distinct records and cannot be collapsed into one event.
- A certification cannot be `certified` without required independent review, reconciliation, validation and absence of material blockers.
- A reconciliation cannot pass with missing required reports or unresolved material mismatches.
- A dry run cannot pass with a missing fixture, validator, report or rollback test.
- Review outcome `pass_with_conditions` must list conditions; `fail` cannot authorize downstream gate.
- No record in this tranche can itself authorize merge, publication or release.

## 11. Open design decisions before implementation

- Raw JSON preservation mechanics for missing-vs-null-vs-explicit-empty legacy fields.
- Revision-kind vocabulary and exact confirmation authority after row-level independent review.
- Issue event-history representation versus immutable issue-version records.
- Allowed target field path grammar and multiple-target mappings.
- Reassessment disposition taxonomy and when a public correction is actually required.
- A certification universe representation and exact independent calculation procedure.
- The ten report schemas and per-report acceptance criteria are not yet defined by this tranche; references are placeholders pending a separate report-contract specification.
- Exact record-level identity map structure and matching exceptions need a separate contract.
- Hash algorithm allowlist, canonical serialization, runtime environment pin format and deterministic comparison rules need resolution.
- Reviewer qualification thresholds and conflict/independence policy need explicit maintainer approval.
- Email retention, privacy and redaction policy for reviewer identity/contact details needs a documented procedure.
- Rollback test protocol and proof of source snapshot restoration remain to be specified.

These are open design questions, not inferred defaults. Affected requirements remain provisional until resolved and validated.

## 12. Explicit non-actions

No migration, dry run, schema implementation, production record creation, canonical data edit, validator change, D/A/P recalculation, A certification, P reconstruction, merge or publication is performed or authorized. Decision 32 remains FAIL / NOT YET COMPLETE.


## Decision 149 — external artifact locator consistency

Decision 149 applies Decision 130 to all external artifacts referenced by tranche-three records. The public-correction publication reference, migration report/fixture/validator/reconciliation/mismatch outputs, reviewer sign-off and dry-run fixture/output/report/validator/rollback artifacts use `evidence_locator` objects. Internal v2 record IDs remain record references. Bare strings are not permitted for external artifacts.


## Decision 152 — raw-value capture wrapper

All tranche-three raw legacy/proposed values use this wrapper:

| Field | Type | Required | Contract |
|---|---|---:|---|
| `presence_state` | enum | yes | `present`, `explicit_null`, `absent`. |
| `parsed_value` | any JSON value | conditional | Required for `present` and `explicit_null`; must be JSON null for `explicit_null`; omitted for `absent`. Empty string/array/object are valid present values. |
| `source_commit` | string | yes | Exact immutable source commit/snapshot. |
| `source_file_path` | string | yes | Exact source file. |
| `source_record_id` | string | yes | Exact source record. |
| `source_field_path` | string | yes | Exact field path/JSON Pointer, including the path whose field is absent. |
| `raw_token_sha256` | lowercase SHA-256 or null | yes | Hash of exact original JSON token bytes where the token exists and can be extracted; null when absent or unavailable. |

The immutable pinned source bytes remain authoritative for exact lexical token spelling. Parsed values do not replace the original bytes. No missing field is represented as null, and no null default is allowed.
