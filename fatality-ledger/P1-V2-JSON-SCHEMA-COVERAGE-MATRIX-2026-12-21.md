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
| `fatality_unit` | `funit_` | Tranche 2 | no JSON Schema file |
| `count_cohort` | `coh_` | Tranche 2 | no JSON Schema file |
| `count_partition` | `part_` | Decision 148 | approved partition contract; proposed structural schema added; disjointness remains semantic validation |
| `scope_decision` | `sdec_` | Tranche 2 | no JSON Schema file; allocation and partition binding require final contract |
| `p_checkpoint` | `pchk_` | Tranche 2 / Decisions 140–143 | no JSON Schema file; publication/release linkage open |
| `p_contribution` | `pcon_` | Tranche 2 | no JSON Schema file; checkpoint arithmetic and correction linkage open |
| `p_transition` | `ptrans_` | Tranche 2 / Decisions 141–146 | no JSON Schema file; transition identity/authorization/release fields need consolidation |
| `publication_attempt` | `pubatt_` | Decision 147 | proposed structural schema; state/event and authorization-binding semantics require semantic validation |
| `timing_assertion` | `time_` | Tranche 2 / Decision 135 | no JSON Schema file; temporal value object and interval semantics open |
| `revision_annotation` | `rann_` | Tranche 3 | no JSON Schema file; revision vocabulary remains provisional |
| `issue` | `iss_` | Tranche 3 | no JSON Schema file; issue event history/projection needs consolidation |
| `legacy_mapping` | `lmap_` | Tranche 3 | no JSON Schema file; exact raw-value and mapping path schema open |
| `reassessment` | `reas_` | Tranche 3 | no JSON Schema file; must remain distinct from public correction |
| `p_public_correction` | `pcorr_` | Tranche 3 | no JSON Schema file; linkage to immutable P transitions open |
| `a_certification` | `acert_` | Tranche 3 | no JSON Schema file; universe and certification state-machine details open |
| `migration_reconciliation` | `mrec_` | Tranche 3 | no JSON Schema file; report links and mismatch rows open |
| `review_signoff` | `review_` | Tranche 3 | no JSON Schema file; reviewer qualification/findings schema open |
| `dry_run_manifest` | `dryrun_` | Tranche 3 | no JSON Schema file; runtime/config/output/rollback proof schema open |
| `issue_event` | `event ID not frozen` | Shared infrastructure proposal | approved design direction; exact event payload schema open |
| `vocabulary_entry` | `vocab_` | Shared infrastructure proposal | approved design direction; registry and release manifest schemas open |

## Current structural-schema artifacts

1. `schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json` — six families: source, source_version, source_observation, claim, claim_source_link, claim_assessment.
2. `schemas/p1-v2-source-relationship-assessment-identity-1.0-proposed.schema.json` — three families: source_relationship, source_assessment, incident_identity_decision.
3. `schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json` — ten migration-report output variants; these are reports, not ledger record families.
4. `schemas/p1-v2-tranche-two-ledger-records-1.0-proposed.schema.json` — eight tranche-two ledger families, including count_partition.
5. `schemas/p1-v2-publication-attempt-1.0-proposed.schema.json` — append-only publication-attempt events.
6. `schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json` — nine tranche-three governance/migration families.

## Status and limits

- All 27 listed ledger record families now have proposed structural schema branches. The two shared infrastructure families, issue_event and vocabulary_entry, remain without frozen structural schemas. The issue_event and vocabulary_entry infrastructure contracts are additionally tracked as approved design directions, not frozen record schemas.
- The structural schema files are proposed and have been parsed as JSON. They have not been validated against the JSON Schema meta-schema, executed against fixtures, or connected to a semantic validator.
- Structural schemas do not by themselves enforce reference existence/type across the dataset, append-only storage, graph acyclicity, same-incident/source ownership, cohort disjointness, D/A/P arithmetic, publication transaction semantics, authorization policy or read-only migration execution.
- All authored fixtures remain `NOT_RUN`. Expected outcomes are not test passes.
- A family with no schema file remains a specification gap even if its prose design is approved.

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
