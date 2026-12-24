# Revision coverage gap report — 22 December 2026

**Status:** Residual inventory only. The 48 rows below are not semantically reviewed or classified.  
**Legacy source pin:** `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`  
**Review-register pin:** proposal branch predecessor `0e7b1b2cc88fbb56298bf8f4e003ead8d917656e`  
**Separate event-date crosswalk:** `EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv`  
**Register:** `REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv`

## Coverage arithmetic

The pinned source contains 375 unique revision-history records. They partition into three disjoint populations:

- 318 rows in the review-status register: 249 initial-record rows plus 69 non-initial rows.
- 9 event-date corrections in the separate event-date crosswalk. These are not in the 318-row review-status register and must remain a distinct population.
- 48 residual source revisions in this gap register, across 43 incidents.

The sets are pairwise disjoint and reconcile exactly: 318 + 9 + 48 = 375. Every source revision ID appears exactly once across the three populations.

The prior 57-row version of this gap register included the nine event-date corrections. Those nine were already represented in the separate crosswalk and are excluded from this corrected residual register. This correction prevents double counting and does not alter any incident value, death count or P membership.

The 48 residual rows comprise 42 first revision-history rows (`revision_index=0`) and six later revisions (four at index 1, one at index 2 and one at index 3). This is a positional inventory only; all 48 remain semantically unclassified.

The 48 residual rows have the following recorded-at date distribution:

| Recorded date | Rows |
|---|---:|
| 11 Dec | 3 |
| 12 Dec | 1 |
| 14 Dec | 3 |
| 15 Dec | 2 |
| 16 Dec | 12 |
| 17 Dec | 7 |
| 18 Dec | 3 |
| 19 Dec | 2 |
| 20 Dec | 9 |
| 21 Dec | 1 |
| 22 Dec | 5 |

All 48 residual rows have a populated legacy `ledger_effective_at` value. The eight explicit-null rows in the prior 57-row register belonged to the separately crosswalked event-date population and are not part of this residual gap.

## Treatment

Every residual gap row is recorded as:

- `review_status=NOT_REVIEWED`
- `candidate_kind=UNASSIGNED`
- `P_review_status=NOT_REVIEWED`
- `disposition=PRESERVE_WITHOUT_CLASSIFICATION`

The register preserves the original incident and revision IDs, revision index, recorded time, old/new values, effective-date presence state and raw value, source IDs, and reason text. It does not assign a semantic revision kind, alter a P disposition, infer a death/event date, or modify a canonical record.

The nine event-date corrections remain separately preserved in their own crosswalk; they are not being sent back for review as part of this residual queue.

## Required next step

Review the 48 residual records against their pinned source evidence and the existing classification rules. Until that review is complete, preserve each as NOT_REVIEWED/UNASSIGNED with no P disposition. The nine separately crosswalked event-date corrections remain outside this queue.
