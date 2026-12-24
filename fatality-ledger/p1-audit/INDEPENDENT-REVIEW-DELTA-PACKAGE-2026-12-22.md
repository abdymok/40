# Independent review delta package — 22 December 2026

**Purpose:** Request a bounded independent review of changes made after Credis's 21 Dec PASS.  
**Prior review:** `INDEPENDENT-REVIEW-CREDIS-2026-12-21.md`  
**Prior outcome:** PASS for the exact A–D package and pins recorded there.  
**This package:** New deltas only. It does not reopen or repeat the original A–D review.  
**Migration authorization:** None. No merge, transformation, canonical edit, publication or D/A/P change is requested or implied.

## 1. What changed after the prior PASS

### 1.1 Proposed revision-kind map — status/note-only change

The current 318-row map is blob `9f8a948780c80b1a0ad7c553f395e0db6c9ff14b`; the reviewed version was `a784709533688d874e4c9120f50d92acef7ea7e4`.

A row-by-row comparison shows:
- Same 318 revision IDs and same 318 incident IDs.
- No change to the other mapped classification, source-review, P-review, old/new value, effective-date, source-ID or reason columns.
- The only changed columns across all 318 rows are `approval_status` and `review_note`.
- The current `approval_status` is `APPROVED_FOR_REPORT_PREPARATION_ONLY`; proposed revision kinds remain unapproved for migration.

Review question: Is this limited status/note update clearly bounded, correctly represented and incapable of being mistaken for approval of semantic kinds or migration?

### 1.2 Schema-completeness review — three later sections added

The current review is blob `1a99183c99543edc27bd92c796ef82f43aed677b`; the reviewed version was `6e2015d46bfde9f14da5ff02b6ee470c829d2848`.

The current document adds:
- §21: proposed partition and allocation-cardinality closure. It defines a proposed incident-specific count partition, terminal non-superseded component-membership boundary, unit/cohort indivisibility, allocation cardinality and validator cases. It remains a proposal; no disjointness or existing partition is certified.
- §22: proposed field/output contracts and structural schema for all ten migration reports. This is not schema approval or production report acceptance.
- §23: Decision 157 digest-verification delta. The bounded issue/vocabulary checker uses the shared RFC8785-JCS-SHA256-v1 implementation; two new synthetic cases cover valid digest PASS and mismatch BLOCK. The updated fixture suite passed 21/21 expected outcomes. Production registry/event digest verification and append-only storage proof remain NOT_RUN. The checker emits V2-ISS-004 and V2-ISS-005, while the frozen v1.0.0 error catalogue currently defines only V2-ISS-001 through V2-ISS-003; catalogue amendment or approved remapping remains required.

Review questions:
- Are the proposed partition/allocation rules coherent and fail-closed, with the stated limitations?
- Are the ten report contracts sufficient for a proposed schema, and are their remaining cross-report/semantic gaps correctly disclosed?
- Is the digest-verification delta safe, and is the V2-ISS-004/005 catalogue mismatch properly treated as a blocker rather than silently accepted?

### 1.3 Complete 375-revision source accounting

Pinned current-main source: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`.

- 375 unique revision-history records.
- 318 rows in the reviewed-status register (249 initial + 69 non-initial).
- 9 event-date corrections are separately preserved in their dedicated crosswalk. The residual 48 revisions across 43 incidents are preserved in a separate gap register.
- The 318 review-status IDs, nine event-date correction IDs and 48 gap IDs are pairwise disjoint and their union equals all 375 source revision IDs (318 + 9 + 48 = 375).
- The 48 residual rows comprise 42 first revision-history rows (`revision_index=0`) and six later revisions (four at index 1, one at index 2 and one at index 3); this is positional accounting only, not a semantic classification.
- All 48 residual gap rows remain `NOT_REVIEWED`, `UNASSIGNED`, `P_review_status=NOT_REVIEWED`, `PRESERVE_WITHOUT_CLASSIFICATION`.
- The register preserves raw old/new values, source IDs, reason text, recorded time and effective-date presence/value. It makes no semantic or P-membership decision.

Review question: Is this fail-closed treatment sufficient for the 48 residual unreviewed revisions, with the nine event-date corrections kept separate, and what minimum review or explicit exception record is required before migration?

### 1.4 P609→P616 bridge — incremental arithmetic only

The proposal branch now contains a six-row P bridge:
- P609 (published 20 Dec; publication 21 Dec).
- P610 (published 20 Dec; publication 22 Dec), +1 for Artur Avagyan.
- P616 (published 21 Dec; publication 22 Dec), +6 from P610.
- Five accepted incident identities contribute +7 in total: Avagyan +1; Zaporizhia Voznesenivsky +2; Zhmerynka +1; Sloviansk municipal utility workers +2; Yashnohirka +1.
- A separate disputed third Sloviansk worker claim contributes zero and remains excluded pending corroboration.
- Cumulative P history remains PARTIAL; earlier indeterminacies, partial-inclusion remainders and unmatched transitions are not resolved by this bridge.

Review questions:
- Do the six rows and pinned evidence support the +1 and +6 transitions without double counting?
- Is the third Sloviansk claim correctly retained as a separate excluded discrepancy?
- Is the bridge appropriately limited to the incremental path, without implying cumulative historical P reconciliation or A?

### 1.5 Ten blocked report candidates and synthetic test results

The ten-report candidate set is generated deterministically from the proposal branch. Its current run and artifact ID are recorded in PR #384 and the execution checkpoint; the artifact itself contains the complete ten-report JSON set and its validation output. The report-set source-pin report identifies all pinned inputs.

- Ten reports, 834 rows, 30 verified source pins, nine proposed-schema pins.
- Structural validation PASS; source-pin verification VERIFIED.
- Every report remains `blocked`; every report-specific acceptance result remains `NOT_RUN`; migration certification remains `NOT_RUN`; no target v2 records were generated.

Synthetic test evidence:
- 24 report-schema fixtures: 12 PASS / 12 REJECT, zero mismatches.
- 70 migration scenarios: 37 PASS / 33 REJECT, zero mismatches.
- These are synthetic results, not acceptance of production migration outputs.

Review questions:
- Does the report set accurately represent the source and all blockers?
- Are structural validation and synthetic fixture outcomes properly distinguished from report acceptance and migration certification?
- Are any claims in the reports unsupported by the pinned artifacts?

## 2. Exact delta artifact pins

| Delta artifact | Current Git blob |
|---|---|
| Updated 318-row proposed revision-kind map | `9f8a948780c80b1a0ad7c553f395e0db6c9ff14b` |
| Updated schema-completeness review | `1a99183c99543edc27bd92c796ef82f43aed677b` |
| 48-row residual revision coverage gap register | `ecb7ef1c4748d940e4a09aa2c9172b8e33b8a28a` |
| Revision coverage gap report | `6d591c7eca1ef438e39b5f75c6f24deb132dc3e8` |
| P609→P616 six-row crosswalk | `b169e4ff3077fd411ce8324791512fb5eed7f7f1` |
| P609→P616 bridge report | `556c5f9bc32b9f6b0206731e64bcf8b480894fee` |
| Ten-report proposed structural schema | `37aab4df6d629ca0d169f2a4b096fb441a536986` |
| Ten-report contract | `acc1ef4873e6b155731b6c63b1af25b3d8415de0` |
| Prior independent-review record | `885d5fea244fc84252ade37e770a7151d9d2f21c` |

The ten-report candidate artifact and synthetic execution results are identified above by immutable GitHub Actions artifact IDs and digests.

## 3. Requested bounded outcome

Please assess only the post-review deltas in sections 1.1–1.5. Do not repeat the original A–D review of the unchanged package.

For each delta, identify PASS, PASS WITH CONDITIONS or FAIL / NEEDS CLARIFICATION, with numbered findings and file/row references. State whether the deltas are fit to proceed to the next specification stage, what remains blocking, and whether any material evidence or assumptions are missing.

This is a review of a proposal and its audit artifacts only. Do not edit the repository, alter canonical data, approve a merge, execute a migration, change exports/public pages, or change D, A or P.

## 4. Current overall boundary

D=666; P=616 published through 21 Dec with cumulative history PARTIAL; A=NOT_COMPUTED. The migration remains BLOCKED. The original Credis PASS is preserved for its exact reviewed pins; only the later deltas require new review.
