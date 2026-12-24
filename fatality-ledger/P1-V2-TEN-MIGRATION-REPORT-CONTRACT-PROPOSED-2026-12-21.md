# P1 v2 — ten migration-report contracts (proposed)

**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Status:** Proposed field/output contracts; not frozen JSON Schemas, not executed, and not migration authorization.

## 1. Purpose and authority

This document defines the ten report outputs required by §8 of the parent migration contract. It converts the named reports into a common envelope, report-specific row contracts and fail-closed acceptance criteria. It does not create or adjudicate source facts, change D/A/P, approve revision-kind mappings, authorize a dry run, or permit migration.

All report values must be derived from pinned source artifacts and explicitly identified v2 outputs. Unknown values remain unknown; missing source material is reported as missing, not inferred. Reports must never use arithmetic residuals to invent incidents, people, cohorts, dates, attributions, allocations or P membership.

## 2. Common report envelope

Each report is one UTF-8 JSON document with exactly these top-level fields unless a later versioned amendment explicitly extends the contract:

| Field | Type | Required | Contract |
|---|---|---:|---|
| `report_schema_version` | string | yes | Literal `1.0-proposed` for this proposal; not a production schema version. |
| `report_type` | string | yes | One of the ten exact report type codes in §3. |
| `report_id` | string | yes | Stable opaque report-run ID; unique within one migration run. |
| `migration_run_id` | string | yes | Stable ID shared by all ten reports in one run. |
| `generated_at` | string | yes | RFC 3339 timestamp with explicit offset; actual generation time only. |
| `status` | enum | yes | `complete`, `incomplete`, `blocked`, `failed`. |
| `source_pins` | array[object] | yes | Non-empty list of exact source artifacts; fields: `repository`, `commit`, `path`, `blob_sha`, `byte_sha256`. |
| `target_pins` | array[object] | yes | Exact v2 schema/validator/config/target snapshot pins where used; may be empty only for a report that has no target artifact. |
| `methodology_ref` | string or null | yes | Exact methodology/version reference; null only if no approved methodology applies, with explanation in `limitations`. |
| `row_count` | integer | yes | Number of entries in `rows`; non-negative. |
| `rows` | array[object] | yes | Report-specific records defined in §3; empty is valid only with a documented reason and `status` not falsely marked complete. |
| `totals` | object | yes | Report-specific aggregate summary; every aggregate must be reproducible from rows or explicitly marked unknown. |
| `limitations` | array[string] | yes | Explicit gaps, unavailable evidence, unresolved scope and non-comparable populations; empty only when none. |
| `issues` | array[object] | yes | Each issue has `issue_code`, `severity`, `row_refs`, `description`, `blocking`; empty only when none. |
| `acceptance` | object | yes | `criteria_version`, `checks`, `result`; each check has `check_id`, `expected`, `actual`, `result`, `evidence_refs`. Actual results are null and overall result `not_run` until execution. |

Every row has a stable `row_id`, `source_refs` (possibly empty only with explanation), `target_refs` (possibly empty only when no target exists), and `row_status`. `row_status` is one of `matched`, `preserved`, `mapped`, `unmapped`, `exception`, `missing`, `duplicate`, `conflict`, `not_applicable`. A report may add only its own fields listed below. Duplicate logical rows are rejected.

Source pin `blob_sha` identifies the Git blob; `byte_sha256` identifies the exact downloaded bytes. Both must be obtained and recorded, never guessed. If a pin cannot be obtained, the report is `incomplete` or `blocked`. No placeholder hash is acceptable.

## 3. Report-specific contracts

### RPT-01 — source pin report (`source_pin_report`)

**Rows:** one per required input artifact or baseline.

Required row fields: `artifact_role`, `repository`, `commit`, `path`, `blob_sha`, `byte_sha256`, `byte_length`, `retrieved_at`, `retrieval_status` (`retrieved`, `unavailable`, `not_required`), `recorded_source_scope`, `notes`.

`totals`: `required_artifact_count`, `retrieved_count`, `unavailable_count`, `not_required_count`. Baseline fields separately identify pinned D, A and P values, their as-of dates, definitions and evidence references; A certification state is explicit and may be `uncertified`.

**Acceptance:** every required source artifact is pinned to an exact commit/path/blob and byte digest; source export and D/A/P baselines are separately evidenced; unavailable artifacts are visible and block any gate that depends on them. No current-main value may silently replace a historical pinned baseline.

### RPT-02 — incident preservation report (`incident_preservation_report`)

**Rows:** one per legacy incident identity in the pinned source.

Required row fields: `legacy_incident_id`, `target_incident_id` or null, `identity_disposition` (`same_identity`, `explicit_successor`, `unmapped`, `ambiguous`, `not_migrated`), `legacy_record_digest`, `target_record_digest` or null, `related_source_refs`, `related_claim_refs`, `related_issue_refs`, `reason`.

`totals`: `legacy_incident_count`, `target_incident_count`, `matched_count`, `successor_count`, `unmapped_count`, `ambiguous_count`, `not_migrated_count`, `duplicate_target_count`, `orphan_target_count`.

**Acceptance:** every legacy ID appears exactly once; every target incident is accounted for; no duplicate target assignment or unexplained orphan/omission; explicit successor/merge/split lineage preserves predecessor identity and history. Similar descriptions or dates do not establish identity.

### RPT-03 — revision map (`revision_map_report`)

**Rows:** one per non-initial legacy revision row. The complete source population is 291 initial rows, 75 later revisions and nine separately crosswalked event-date corrections. The 75 later-revision rows comprise 69 rows in the 318-row review-status register plus six later rows in the 48-row residual gap register. The 42 remaining residual rows are initial-history rows and are accounted for in totals, not represented as later-revision rows.

Required row fields: `legacy_revision_id`, `legacy_incident_id`, `source_row_pin`, `raw_old_value`, `raw_new_value`, `raw_effective_value`, `proposed_revision_kind` or null, `mapping_status` (`confirmed`, `provisional`, `blocked`, `unmapped`), `evidence_refs`, `rationale`, `review_ref` or null, `event_date_crosswalk_ref` or null.

`totals`: `initial_rows_accounted`, `initial_rows_in_review_status_register`, `initial_rows_in_residual_gap_register`, `non_initial_rows_total`, `non_initial_rows_in_review_status_register`, `non_initial_rows_in_residual_gap_register`, `review_status_register_total`, `residual_gap_register_total`, `non_initial_rows_by_mapping_status` (all four mapping statuses present, including zero counts), `mapping_status`, `event_date_corrections_separate_total`, `source_revision_history_total`, `coverage_reconciled`. Expected population accounting is 291 initial (249 + 42), 75 later (69 + 6), and nine event-date corrections, totaling 375 source revision IDs. The six residual later rows may carry an explicitly unapproved proposed kind, but their `mapping_status` remains `blocked`; the 42 residual initial rows remain unreviewed and are counted separately. The nine event-date corrections must not be folded into the 75 later revisions.

**Acceptance:** all 75 non-initial rows are represented exactly once and raw values remain exactly recoverable; all 291 initial rows are separately accounted for, with the 42 residual initial rows visibly unreviewed; nine date corrections are separately cross-referenced. The 318 review-status rows plus nine event-date corrections plus 48 residual rows are disjoint and cover all 375 source revision IDs. Numeric direction alone never determines revision kind. Proposed kinds do not become migration mappings without the required approval.

### RPT-04 — null effective-date report (`null_effective_date_report`)

**Rows:** one per each of the 61 legacy rows whose effective date is null in the pinned source.

Required row fields: `legacy_row_id`, `legacy_incident_id`, `raw_effective_value` (must preserve null), `evidence_refs`, `disposition` (`established_exclusion`, `interim_or_superseded`, `downward_correction`, `p_membership_indeterminate`, `zero_count_placeholder`, `event_date_correction`, `other_supported`, `unresolved`), `mapping_status`, `rationale`, `issue_ref` or null, `event_date_crosswalk_ref` or null.

`totals`: counts by disposition and mapping status; counts must sum to 61.

**Acceptance:** all 61 rows appear exactly once; no blanket date filling; each disposition has row-specific evidence and rationale; unresolved rows remain unresolved; event-date corrections remain distinct from count revisions. Disposition labels must match the reviewed row-level evidence, not merely the proposed enum.

### RPT-05 — partial-inclusion report (`partial_inclusion_report`)

**Rows:** one per each of the nine audited candidate boundaries.

Required row fields: `candidate_id`, `incident_ref`, `d_snapshot_ref`, `documented_deaths_quantity`, `included_public_minimum_quantity` or null, `outside_public_minimum_quantity` or null, `membership_status` (`partial`, `full`, `indeterminate`, `pending`), `evidence_boundary_ref`, `source_refs`, `rationale`.

`totals`: candidate count, D quantity, evidenced P-included quantity, evidenced outside-P quantity, unresolved quantity. Totals are computed only where the underlying values are supported; unknown portions remain null/unresolved.

**Acceptance:** preserve nine separate boundaries, D=53, eight partial and one full, P-included portions 39 and remainder 14 only to the extent confirmed by the pinned evidence set; preserve checkpoint boundaries and source lineage. No common checkpoint or P membership is inferred from current A or aggregate arithmetic.

### RPT-06 — historical P inventory (`historical_p_inventory_report`)

**Rows:** one per actual published checkpoint, plus separately typed composition-component rows.

Required checkpoint fields: `checkpoint_id`, `publication_series_id`, `published_at`, `published_at_precision` (`datetime`, `date`, `interval`, `unknown`), `published_at_original_expression` or null, `as_of_date`, `as_of_date_precision` (`date`, `interval`, `unknown`), `published_total` (numeric projection), `published_total_raw` (exact source expression, including approximation/minimum markers), `published_total_qualifier` (`exact`, `approximate`, `at_least`, `range`, `unknown`), `publication_status` (`published`, `withdrawn`, `superseded`, `corrected`, `unknown`), `publication_evidence_refs`, `methodology_ref`, `composition_status` (`complete`, `partial`, `unknown`, `unreconciled`), `predecessor_checkpoint_ref` or null, `transition_ref` or null.

Required component fields: `transition_id`, `component_id`, `component_kind` (`incident_contribution`, `aggregate`, `unallocated`, `unattributed`, `unknown`), `component_event_kind` (`incident_contribution`, `aggregate_summary`, `publication_addition`, `publication_removal`, `correction`, `retrospective`, `unknown`), `incident_ref` or null, `from_total` and `to_total` or null, `signed_delta` or null, `direction` (`addition`, `removal`, `neutral`, `unknown`), `raw_increment` or null, absolute non-negative `quantity` or null, `quantity_status` (`known`, `unknown`, `not_applicable`), `evidence_refs`, `lineage_refs`.

`totals`: checkpoint count, known published totals as a list keyed by checkpoint (including raw expression, qualifier and publication status), composition counts by status, component quantities by kind and direction only where known. Do not sum cumulative checkpoint totals as additions.

**Acceptance:** every recoverable actual published total is preserved with publication evidence; approximate totals retain their raw marker and qualifier; date-only publication precision is not upgraded to a timestamp; withdrawn, superseded and corrected checkpoints remain visible; removals use a positive absolute quantity plus `direction=removal` and a negative `signed_delta`, never a negative `quantity`; from/to/delta arithmetic reconciles where exact; composition uncertainty is independent of total certainty; unknown carry-forward is null, not zero; cumulative membership is not summed as an addition; aggregate/unallocated components remain explicit; no incident composition is invented to balance a total.

### RPT-07 — indeterminacy/exception report (`indeterminacy_exception_report`)

**Rows:** one per unresolved or materially qualified case/exception at the pinned cutoff.

Required row fields: `issue_id`, `subject_refs`, `issue_category`, `unknown_or_conflict`, `materiality`, `gate_impact`, `current_status`, `evidence_refs`, `action_required`, `owner_ref` or null, `resolution_ref` or null, `blocks_migration`.

`totals`: issue count by status, category, materiality and gate impact; blocking issue count.

**Acceptance:** both P-membership indeterminacies (Kyiv 8 October and Bilenke 12 November), the Kyiv Sviatoshynsky attribution exception and Izium pending scope are represented as distinct records; all other unresolved issues are included; none is silently excluded, accepted or merged. A resolved issue retains its history and evidence.

### RPT-08 — delayed-death timing report (`delayed_death_timing_report`)

**Rows:** one per evidenced temporal assertion for each delayed-death case in scope; assertions are not collapsed into one date.

Required row fields: `case_ref`, `incident_ref`, `timing_assertion_ref`, `temporal_role` (`event_occurrence`, `death_occurrence`, `source_publication`, `first_report`, `ledger_recording`, `A_checkpoint`, `P_checkpoint`), `value_kind` (`date`, `datetime`, `interval`, `unknown`), `date_value` or null, `datetime_value` or null, `interval_start` or null, `interval_end` or null, `original_expression` or null, `source_refs`, `precision`, `timezone_status`, `supersedes_ref` or null.

`totals`: cases, assertions by temporal role and precision, unresolved/conflicting assertion count.

**Acceptance:** Zimin remains attached to the existing incident; event, death, report, ledger, A and P timing remain distinct; source precision and timezone are not invented; conflicting assertions remain visible; no new incident or injury record is created.

### RPT-09 — before/after arithmetic report (`before_after_arithmetic_report`)

**Rows:** one per measure and comparable snapshot pair; D, A and P are separate row domains.

Required row fields: `measure` (`D`, `A`, `P`), `before_snapshot_ref`, `after_snapshot_ref`, `before_value` or null, `after_value` or null, `delta` or null, `definition_version`, `scope_ref`, `certification_status` or null, `evidence_refs`, `explanation`, `reconciliation_status` (`reconciled`, `partially_reconciled`, `unreconciled`, `not_comparable`).

`totals`: separate before/after/delta objects for D, A and P; no combined total.

**Acceptance:** each measure uses its own definition, scope and snapshot; no D/A/P substitution; differences are explained with evidence; unknown values remain null; A certification is shown separately from numeric A; no balancing adjustments or residual allocations.

### RPT-10 — compatibility report (`compatibility_report`)

**Rows:** one per legacy consumer, public path, export format, data contract, scheduled job or validator in the declared compatibility inventory.

Required row fields: `consumer_id`, `consumer_type`, `legacy_interface`, `v1_version_or_commit`, `expected_input_contract`, `observed_input_contract`, `compatibility_result` (`compatible`, `incompatible`, `not_tested`, `not_applicable`), `test_ref` or null, `evidence_refs`, `impact`, `required_action`.

`totals`: inventory count, counts by compatibility result, blocking incompatibility count, untested count.

**Acceptance:** all declared public paths, v1 consumers, CSV/JSON exports, Ladder inputs and validators are inventoried and tested against pinned interfaces; untested is not compatible; any breaking change blocks release until separately approved and versioned. No public output or consumer is changed by this report.

## 4. Cross-report integrity and gate rules

1. All ten reports share one `migration_run_id` and compatible source/target pins. A report from another run cannot silently satisfy a missing report.
2. `row_count` equals the exact number of `rows`; report totals reconcile to rows where the quantity is known. Unknown is not coerced to zero.
3. Every cross-report reference resolves to the exact pinned artifact/record or is explicitly unresolved with an issue. Reference type and namespace must match.
4. The 318-row population is not conflated: 249 initial rows, 69 non-initial revisions and nine event-date corrections are separately accounted for.
5. The 61 null-effective-date rows are a separate report population. No row is duplicated or omitted to make totals reconcile.
6. The nine partial-inclusion candidates and the named exceptions retain their own evidence boundaries; aggregate arithmetic does not establish individual membership.
7. Any missing report, failed acceptance check, blocking issue, unpinned input or unresolved mandatory mapping prevents the migration gate from passing.
8. Report generation is read-only. It must not write to canonical source files, public paths or production databases.
9. Reports are deterministic for identical pinned inputs, schemas, validator, configuration and runtime. Canonical JSON serialization and byte-hash procedure must be separately pinned before execution.
10. A report's `acceptance.result` may be `not_run`, `pass`, `fail` or `blocked`. Proposed contracts authored here have `not_run`; no expected result is represented as an actual test.

## 5. Open dependencies (explicit; not silently defaulted)

- Freeze JSON Schema dialect/version and exact schemas for this envelope and all ten row types.
- Freeze ID formats and uniqueness scopes for report, run and row identifiers.
- Freeze exact source/target pin structures, digest algorithms and canonical serialization.
- Freeze temporal string syntax and precision/offset representation consistently with the timing sidecar.
- Freeze controlled vocabulary releases for report statuses, row statuses, issue categories, timing roles and compatibility results.
- Define stable machine-readable error codes and severity for each acceptance criterion.
- Define the exact declared consumer inventory for report 10 and the authoritative row-level evidence pins for the nine-candidate and 61-row reports.
- Implement a read-only runner, deterministic output comparison, fixture runner, runtime pinning and rollback/immutability proof.

Until these dependencies are frozen and executable tests pass, all ten report contracts remain proposed and Decision 32 remains FAIL / NOT YET COMPLETE.


## 6. Structural schema and acceptance scenarios

A proposed JSON Schema is provided at `schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json`. It defines ten report variants and the proposed common envelope/row shapes. The current proposed fixture file `fixtures/v2-evidence-model/ten-migration-report-schema-fixtures-v0.2.0-proposed.json` contains 24 synthetic scenarios (`MRPT-001`–`MRPT-024`): the original 20 baseline cases plus four additional historical-P boundary cases (approximate/withdrawn checkpoints, positive-quantity removal components, missing qualifiers and negative-quantity rejection). The pack filename and metadata now both identify `0.2.0-proposed`. The four additions expand historical-P coverage; they do not imply that any fixture has been executed. The fixture pack's declared `execution_status` remains `NOT_RUN` and is not mutated by the runner. A separate proposal-branch runner generates bounded synthetic candidate report payloads from the 24 scenario descriptions and validates them against the proposed Draft 2020-12 schema plus a limited set of explicit semantic checks. Workflow #2571 (commit `8f4713e`) executed all 24 generated cases with 24/24 expected outcomes matched (12 PASS, 12 REJECT); its artifact records schema/fixture SHA-256 pins. This is bounded synthetic schema/semantic evidence, not execution of production report payloads or the full report acceptance contract. Cross-report arithmetic, source-pin existence, global uniqueness, complete temporal semantics, actual read-only I/O enforcement, production report generation and migration certification remain outside this runner.


## 7. v0.3.0 synthetic semantic coverage extension — 22 December

The v0.3.0 fixture pack at `fixtures/v2-evidence-model/ten-migration-report-schema-fixtures-v0.3.0-proposed.json` preserves the v0.2.0 pack unchanged and adds four synthetic scenarios (MRPT-025–MRPT-028). The report-schema fixture runner now checks RPT-08 temporal value-kind consistency (date, offset-aware datetime, interval endpoints and explicit unknown values) and RPT-09 exact arithmetic (delta equals after minus before; unknown before/after values retain a null delta; exactly one D, A and P row is required). The new pack remains `execution_status=NOT_RUN`; the runner's output is separate evidence and does not mutate the pack. These checks are bounded synthetic tests, not production report acceptance or migration certification.
