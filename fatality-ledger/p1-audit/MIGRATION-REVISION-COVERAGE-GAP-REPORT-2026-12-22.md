# Revision coverage gap report — 22 December 2026

**Status:** Inventory only. The 57 rows below are not semantically reviewed or classified.  
**Legacy source pin:** `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`  
**Review-register pin:** proposal branch predecessor `0e7b1b2cc88fbb56298bf8f4e003ead8d917656e`  
**Register:** `REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv`

## Coverage arithmetic

The pinned source contains 375 revision-history records. The existing review-status register contains 318 unique revision IDs. The new gap register contains the remaining 57 unique revision IDs:

- 249 initial-record rows are present in the initial-record crosswalk.
- 69 non-initial rows are present in the reviewed revision register.
- 57 additional source revisions are not covered by either reviewed group.
- 249 + 69 + 57 = 375; the reviewed and gap ID sets are disjoint and their union equals the complete source revision-ID set.

The gap register covers 57 revisions across 51 incidents. Its recorded-at date distribution is:

| Recorded date | Rows |
|---|---:|
| 4 Dec | 8 |
| 11 Dec | 3 |
| 12 Dec | 1 |
| 14 Dec | 3 |
| 15 Dec | 2 |
| 16 Dec | 13 |
| 17 Dec | 7 |
| 18 Dec | 3 |
| 19 Dec | 2 |
| 20 Dec | 9 |
| 21 Dec | 1 |
| 22 Dec | 5 |

Of the 57 rows, 49 have a populated legacy `ledger_effective_at` value and eight have an explicit null. No absent values were observed in this set.

## Treatment

Every gap row is recorded as:

- `review_status=NOT_REVIEWED`
- `candidate_kind=UNASSIGNED`
- `P_review_status=NOT_REVIEWED`
- `disposition=PRESERVE_WITHOUT_CLASSIFICATION`

The register preserves the original incident and revision IDs, revision index, recorded time, old/new values, effective-date presence state and raw value, source IDs, and reason text. It does not assign a semantic revision kind, alter a P disposition, infer a death/event date, or modify any canonical record.

The CSV is a coverage guard and a queue for later review, not a replacement for the 318-row status register and not an expansion of the approved 69-row non-initial semantic map.

## Required next step

Review the 57 records against their pinned source evidence and the existing classification rules. Until that review is complete, RPT-03 must retain an explicit coverage blocker; the 57 rows must not be silently counted as reviewed or classified.
