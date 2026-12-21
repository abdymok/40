# V2 REVERSIBLE MIGRATION PLAN — PROPOSED
**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Status:** PREPARATORY PLAN ONLY — NOT AUTHORIZED FOR EXECUTION

## 1. Objective and non-negotiable boundaries

Prepare a deterministic, auditable, reversible migration from the exact v1 fatality-ledger source snapshot to a separate v2 candidate dataset. Preserve v1 unchanged and operational throughout preparation and migration. Keep D, A and P separate. Preserve historical P as actually published, with unknown composition left unknown. Preserve all original legacy values and append-only history.

This plan authorizes no migration run, production write, canonical data change, validator change, export change, merge or publication. A separate explicit maintainer authorization is required for each implementation/execution/release gate.

## 2. Required pins before any dry run

The execution manifest must pin all of the following before a run:

1. v1 source repository commit and all source artifact paths/blob hashes.
2. Exact legacy JSON/JSONL/CSV files and source row counts.
3. Revision map, review-status register, nine-row event-date crosswalk and their hashes.
4. Approved v2 field-level specification version and JSON Schema bundle hash.
5. Migration code commit and dependency lockfile hash.
6. Declared configuration bytes/hash; no implicit environment configuration.
7. Runtime, operating system/container image and tool versions.
8. Fixture suite commit and expected-output hashes.
9. v1 validator version and v2 validator version.
10. Report-contract version and exact list of ten required report artifacts.
11. Rollback procedure version and test-fixture version.
12. Operator identity and execution authorization reference.

Missing or mutable pins are a hard stop. No run may use a moving branch name as its only source identifier; resolve it to a commit SHA.

## 3. Staged gates

| Gate | Deliverable | Acceptance condition | Current state |
|---|---|---|---|
| G0 | Decision/requirement traceability | All approved decisions mapped to contracts, constraints, tests or governance controls | Inventory classified; detailed field contracts still provisional |
| G1 | Complete field-level specification | Every record family has exact schema, required/nullability rules, enums, ID/reference/cardinality rules, state transitions and invariants | In progress; tranches 1–3 proposed |
| G2 | JSON Schema bundle | Machine-readable schemas with pinned draft/version and cross-record constraints documented | Not started |
| G3 | Ten report contracts | Each report has exact fields, input pins, outputs, acceptance conditions and exception treatment | Not started |
| G4 | Acceptance fixtures | Complete positive/negative fixture set; all required tests pass; blocked tests resolved | Plan drafted; no executable fixtures |
| G5 | Independent specification review | Reviewer outside preparation/execution inspects exact pinned specification, fixtures and report contracts; findings resolved | Not started |
| G6 | Migration implementation review | Code review, threat/write-isolation review, deterministic behavior and rollback design approved | Not started |
| G7 | Dry-run authorization | Explicit maintainer approval to run only on isolated pinned copy | Not authorized |
| G8 | Dry-run execution | Deterministic output, all reports/fixtures/validators and reconciliation complete | Not run |
| G9 | Independent migration review | Reviewer inspects source/target pins, mappings, all reports, fixture outputs, validators, D/A/P reconciliation and rollback evidence | Not started |
| G10 | Release authorization | Explicit maintainer decision after independent sign-off; separate from PR merge | Not authorized |

Passing one gate does not automatically pass the next. A reviewer pass does not authorize release. A merge does not itself authorize production migration or publication.

## 4. Proposed isolated execution sequence

1. Resolve the approved source commit SHA and verify every source artifact hash.
2. Create a read-only working copy of v1 in an isolated workspace.
3. Run the unchanged v1 validators against that copy; retain complete logs and exit codes.
4. Verify source counts, record IDs and source hashes against the manifest. Stop on mismatch.
5. Run v2 schema/fixture validation against synthetic fixtures only; do not process real records until G7.
6. Once G7 is explicitly granted, transform the pinned v1 copy into a new isolated candidate directory. Never write into the v1 directory or repository working tree.
7. Emit record-level source-to-target identity map and all ten reports to a separate output directory.
8. Preserve unresolved legacy values exactly and create separate mapping/exception records. Any unconfirmed required mapping stops the run or leaves the record explicitly blocked; no forced default.
9. Run v1 validators against the untouched source copy and v2 validators against the candidate output. Keep validator versions and logs.
10. Run record-level and aggregate reconciliations separately for D, A and P. Do not infer or balance unexplained differences.
11. Execute every acceptance fixture, including negative tests proving prohibited inferences are rejected.
12. Run deterministic repeat from identical source/code/config/runtime pins and compare exact output hashes.
13. Execute rollback test against a disposable candidate copy; prove restoration to the exact source snapshot and hashes.
14. Freeze all output artifacts and manifest hashes. Do not promote candidate output.
15. Submit complete package for independent review and record findings/dispositions.
16. Stop. Await explicit maintainer release authorization before any production adoption.

## 5. Ten required migration reports — reconciled to parent contract

The authoritative report list is §8 of the parent migration contract on branch `p1-v2-migration-contract-2026-12-21`, file `fatality-ledger/P1-V2-MIGRATION-CONTRACT-PROPOSED-2026-12-21.md`. The contract has since been corrected to remove the two injury-oriented references; consult the current branch version rather than relying on a stale blob pin. The exact ten required reports are:

1. **Source pin report:** exact source commit, blob IDs, source export and D/A/P checkpoint baseline.
2. **Incident preservation report:** every legacy incident ID accounted for; no silent omissions or duplicates.
3. **Revision map:** all 69 non-initial implicit revision rows classified with evidence/rationale, with 249 initial-record rows accounted for separately in the 318-row status register; nine event-date corrections separately cross-referenced.
4. **Null effective-date report:** all 61 rows individually mapped to an evidence-backed disposition; no blanket date filling.
5. **Partial-inclusion report:** all nine candidate IDs, D=53, eight partial/one full, P=39/14 remainder, checkpoint boundaries and source lineage.
6. **Historical P inventory:** every recoverable checkpoint, actual published total, contribution evidence, carry-forward, reconciliation status and unresolved composition.
7. **Indeterminacy/exception report:** both P-membership indeterminacies, the Kyiv Sviatoshynsky attribution exception, Izium pending scope and any other unresolved items.
8. **Delayed-death timing report:** event, death, report, ledger, A and P timing kept distinct, including the Zimin example. This report distinguishes event, death, report, ledger, A and P timing only; injury fields, injury cohorts and injury tracking are excluded.
9. **Before/after arithmetic report:** D, A and P computed independently, with every difference explained without balancing adjustments.
10. **Compatibility report:** existing public paths, v1 consumers, CSV/JSON exports, Ladder inputs and validators remain compatible until a separately approved release.

The list above supersedes the provisional report-name inventory in earlier drafts of this plan. The report schemas, exact output fields, input pins and individual acceptance criteria are specified in the companion `P1-V2-TEN-MIGRATION-REPORT-CONTRACT-PROPOSED-2026-12-21.md`; those contracts remain proposed until frozen schemas and executable acceptance tests exist.

## 6. Reconciliation requirements

### Record-level
- Every source record is accounted for exactly once or has a documented split/merge rule with explicit lineage.
- Every target record traces to source record(s) or is explicitly identified as a permitted new v2-only governance record.
- Duplicates, omissions, orphan references, collisions and unexpected records are separately listed.
- Aggregate count agreement never excuses record-level mismatch.

### D
- Reconcile documented-death records and totals at exact source pin.
- Preserve provenance and the distinction between incident, unit and cohort representations.
- Do not infer identities or redistribute cohort quantities to make totals match.

### A
- Reconcile current scope-decision allocations independently.
- A includes only accepted quantities in valid current decisions.
- Pending, excluded and unallocated quantities are not counted.
- If A is not certifiable, report the exact provisional/blocked state; do not force a numeric certification.

### P
- Preserve each historical displayed checkpoint total and publication evidence.
- Reconcile incident contributions only where checkpoint-specific evidence supports them.
- Preserve unknown opening composition, aggregate/unallocated components, indeterminate memberships and separate checkpoint boundaries.
- Never derive historical P from current A, D, residual arithmetic or later totals.

## 7. Fail-closed conditions

The run must stop or remain formally failed if any of the following occurs:

- Source pin/hash mismatch or moving/unpinned input.
- Required mapping is provisional, blocked or unmapped where a target value is mandatory.
- Missing or duplicate source/target identity.
- Unresolved identity, incident attribution, scope or historical P membership that would require inference.
- Any D/A/P reconciliation mismatch not explicitly explained and accepted under a documented rule.
- Missing report, fixture, validator output, source evidence, hash or runtime pin.
- Failed prohibited-inference test or unexpected warning in place of rejection.
- Non-deterministic output under identical pins where determinism is required.
- Any attempted write to canonical v1 data, production v2 data, exports or public pages.
- Rollback does not restore exact original artifact identities and hashes.
- Independent reviewer finds unresolved material issue.
- Maintainer has not explicitly authorized the applicable gate.

A failed run is retained as evidence; it is not silently overwritten by a later successful run.

## 8. Rollback model

Rollback means discarding the isolated candidate output and restoring the working environment to the exact pinned source snapshot. It does not mean reverse-engineering a lossy conversion back from v2.

- v1 source is read-only and never mutated by migration.
- v2 output is written to a new isolated location.
- Candidate output is not promoted or substituted for v1 during dry run.
- Rollback test operates on disposable copies and verifies source commit, file list, file bytes and hashes before/after.
- Any failed rollback test blocks the dry-run acceptance gate.
- Preserve failed candidate outputs and logs for audit; mark them failed and never relabel them as accepted.

## 9. Email-based independent review package

An independent review may be conducted by email without GitHub access if the evidence and sign-off are formal and artifact-pinned.

The package should include:
- A read-only archive of the exact review files.
- A manifest listing path, commit SHA, blob SHA and SHA-256 for each artifact.
- The 318-row map, its review-status register and the separate nine-row event-date crosswalk.
- The migration report and its input pins.
- The three field-level specification tranches, fixture plan and ten-report contract.
- A concise review brief listing the required questions and explicit non-actions.
- A response template for findings: ID, severity, artifact/line, evidence, rationale, recommendation, disposition and blocking status.

Reviewer response must identify qualifications, independence/conflicts, exact reviewed package hash, review date, findings and explicit pass/fail/conditional outcome. Preserve the original email and attachments securely; publish only a redacted review record where appropriate. Contact details and private correspondence should not be committed publicly without consent.

An informal approval email without artifact pins and reasoned findings is not sufficient. The reviewer is not asked to authorize migration or release.

## 10. Current status

- Field-level specification: three proposed tranches drafted; open design points remain.
- Acceptance fixtures: 71 positive/negative scenarios in a proposed test plan; none executed.
- Ten report contracts: inventory drafted; exact parent-contract reconciliation and per-report schemas not complete.
- Reversible migration plan: this document is a proposed procedure only.
- Independent review: Credis Dervish reported PASS for the bounded report review items A–D on 21 December 2026; the request identified the report and six supporting artifacts by blob SHA. This is not a review of the subsequently expanded field-level specification, later decisions/fixtures, executable schemas, validators or migration implementation. See `p1-audit/CREDIS-INDEPENDENT-REVIEW-SCOPE-RECONCILIATION-2026-12-21.md`. No repeat request for the same A–D review is required.
- Migration/dry run: not authorized and not run.
- Production data, validators, exports, public pages and D/A/P values: unchanged.

**Decision 32 remains FAIL / NOT YET COMPLETE.** The plan cannot be promoted to executable status until G1–G6 are completed and independently reviewed. Dry-run execution requires a separate explicit maintainer authorization at G7.

## 11. Explicit non-actions

This document does not run a migration or dry run, implement schemas or validators, create production records, alter canonical data, change D/A/P, certify A, reconstruct P, merge PR #384 or publish outputs.


## 12. Companion ten-report output contract

The report names, common envelope, report-specific row fields and report acceptance criteria are defined in `P1-V2-TEN-MIGRATION-REPORT-CONTRACT-PROPOSED-2026-12-21.md`. This resolves the earlier name-only placeholder gap at the proposed logical-contract level. It does not mean the JSON Schemas, runner, error codes or report execution are complete. All ten reports must be generated from one pinned migration run, remain read-only and fail closed when mandatory inputs or acceptance checks are missing. No report has been generated by this specification work.
