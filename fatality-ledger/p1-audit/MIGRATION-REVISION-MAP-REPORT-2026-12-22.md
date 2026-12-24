# Migration revision-map report — 22 December 2026

Status: prepared, read-only, independent review pending. This report consolidates the 318-row implicit-revision inventory, the row-level source/P status register, the proposed semantic kind map, the initial-record crosswalk, the null-effective-date classification and the separate event-date correction crosswalk. It does not assign final legacy revision types or authorize migration.

## 1. Pinned inputs

All audit files below are pinned at migration-contract source commit `813c45758ad3189427a41ec732064dcecc67ecba`, except the proposed semantic map, which has been refreshed in the current report commit to match the authoritative review-status register.

| Input | Rows | Git blob ID |
|---|---:|---|
| `IMPLICIT-REVISION-MAP-2026-12-21.csv` (original candidate inventory) | 318 | `8d2ec3455a7983ac8e50ca69a4db47a1eafc94a8` |
| `IMPLICIT-REVISION-CLASSIFICATION-2026-12-21.csv` (original classification inventory) | 318 | `d4fcea558bdd6c4d34d36662f8ab81e5e031263c` |
| `IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv` | 318 | `27f39a7eb88656454773fbe82d18644c44d316ed` |
| `INITIAL-RECORD-CROSSWALK-2026-12-21.csv` | 249 | `5aafebea5f9df1047b46b7c59736753132f05e53` |
| `NULL-EFFECTIVE-DATE-CLASSIFICATION-2026-12-21.csv` | 61 | `ed2f1c2de5e64a1679d8b2eb535437b850d9174d` |
| `EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv` | 9 | `c656d36414b8711a42d8f7127876915602570202` |
| `PROPOSED-REVISION-KIND-MAP-318-2026-12-21.csv` (refreshed source/P status fields) | 318 | `9f8a948780c80b1a0ad7c553f395e0db6c9ff14b` |
| `PROPOSED-REVISION-KIND-MAP-REVIEW-2026-12-21.md` | review notes | `22be21a43a3774542b21d03713ce3600e7c4499d` |

The original candidate inventory remains labelled UNREVIEWED_CANDIDATE_ONLY. It is not the final semantic classification. The proposed kind map remains explicitly PROPOSED_NOT_APPROVED on all 318 rows.

## 2. Row partition and proposed semantic kinds

The 318 implicit-revision rows partition into 249 initial records and 69 non-initial revisions.

| Proposed v2 revision_kind | Rows | Basis |
|---|---:|---|
| `initial_record` | 249 | First revision object in each incident history |
| `fatality_count_increase` | 55 | Non-initial numeric increases not classified as delayed deaths |
| `delayed_death` | 10 | Exact incident/revision match to delayed-death timing evidence |
| `fatality_count_decrease` | 3 | Three source-reviewed downward corrections |
| `source_evidence_update` | 1 | Same-value source/location correction |
| **Total** | **318** | Full row coverage |

The 69 non-initial rows are therefore 55 ordinary increases, ten delayed-death revisions, three downward corrections and one same-value source/location correction. The delayed-death proposal is ten, not nine: the Korabelny hospital death is included as a separate event/death/report timing case. This is a proposed semantic mapping, not an approved canonical revision_kind assignment.

## 3. Source-review status and reconciliation

The authoritative 318-row review-status register has a non-empty source_review_status and P_review_status for every row. Its source-review status distribution is:

| Source-review status | Rows |
|---|---:|
| Structure confirmed; source content re-audited; contemporaneous report verified | 94 |
| Structure confirmed; source content re-audited | 191 |
| Source content re-audited; primary original report verified | 9 |
| Source content re-audited; contemporaneous report verified | 14 |
| Source reviewed in downward-correction subaudit | 3 |
| Source content re-audited; delayed-death timing verified | 1 |
| Source/timing reviewed; some death or injury dates not recovered | 4 |
| Source reviewed; location/source detail only | 1 |
| Structure confirmed; source content re-audited; incident attribution unresolved | 1 |
| **Total** | **318** |

A cross-file comparison found 24 stale source_review_status cells and one stale P_review_status cell in the proposed kind map. Those 25 cells have now been synchronized from the authoritative review-status register. No proposed_revision_kind or approval_status value was changed. The refreshed map now matches the register on all 318 revision IDs for source-review and P-review status. All 318 rows retain PROPOSED_NOT_APPROVED.

## 4. Initial-record and null-effective-date handling

The initial-record crosswalk contains 249 rows: 248 structurally valid initial-record entries and one special placeholder that is not a confirmed fatality. The review-status register records source-content review for all 249; 248 have no unresolved-attribution flag and one (Kyiv Sviatoshynsky, 2 December) remains source-reviewed with incident attribution unresolved. Zero initial rows remain pending. This is not a claim that every underlying source document has been exhaustively re-audited.

The 61-row null-effective-date classification contains 53 numeric/no-explicit-type revisions and eight explicitly typed event_date revisions. All 61 are reconciled to the pinned ledger and existing stage audit; no null effective date is backfilled. The separate nine-row event-date correction crosswalk contains one additional Kamianske REV-002 correction with a non-null effective date, so it is not part of the 61-row null-effective-date set. All nine event-date corrections are source-reviewed with no count or P rewrite.

## 5. Public-minimum disposition boundary

Every one of the 318 rows has a row-level P_review_status. The P review records matched contributions, zero contributions, confirmed exclusions, cumulative cohorts, historical discrepancies and two formally indeterminate historical-membership cases. The two indeterminacies remain the 8 October Kyiv morning death and 12 November Bilenke death. They are not converted to included or excluded by this report.

P disposition is separate from proposed revision_kind. A fatality_count_increase or delayed_death classification does not imply a P addition; a downward D correction does not authorize a historical P subtraction. The existing P checkpoints and source evidence remain unchanged.

## 6. Read-only checks and limits

- 318 unique revision IDs are present in the candidate map, status register and proposed kind map; no duplicate revision IDs were found.
- The 249 initial-record rows and 69 non-initial rows are accounted for separately.
- The nine event-date corrections remain separately cross-referenced; eight are in the 61-row null-effective-date set and the Kamianske correction has a non-null effective date.
- The proposed map's source_review_status and P_review_status now match the authoritative status register for all 318 rows.
- All 318 proposed revision kinds remain PROPOSED_NOT_APPROVED. No canonical revision_type or revision_kind was changed.

This report does not approve the proposed kind map, change P membership, close the two historical indeterminacies, authorize any canonical edit, complete the other seven migration reports, run a migration dry-run or certify production readiness. Independent review and the separate P1 decision-record/addendum approval remain required.


## 24 December current-main revision delta

All 375 revision IDs in the prior candidate source remain present in current main. Current main has 396 revisions, adding 21 rows. All 21 new rows have explicit legacy `revision_type` and non-null `ledger_effective_at`: 19 `fatality_count`, two `scope_classification`. The existing 318 implicit-revision map, 249 initial/69 non-initial partition, 48 residual proposal and nine separately crosswalked event-date corrections are unchanged. The new rows comprise 16 initial entries and five subsequent revisions. The Zhmerynka 1→2 update is a delayed-death case; the two Kyiv scope revisions record legacy classification changes, not automatic v2 A approvals. Exact new revision rows are in `P1-V2-REVISION-DELTA-2026-12-24.csv`; the source refresh report is `MIGRATION-SOURCE-REFRESH-REPORT-2026-12-24.md`. No normalized v2 revision annotations have been written.
