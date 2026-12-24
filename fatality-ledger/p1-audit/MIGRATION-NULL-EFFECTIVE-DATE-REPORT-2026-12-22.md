# Migration null-effective-date report — 22 December 2026

Status: prepared, read-only, independent review pending. This report reconciles the 61-row null-effective-date classification and the separate nine-row event-date correction crosswalk. It does not fill any null date, change D/A/P, or authorize migration.

## 1. Pinned inputs

All audit inputs are pinned at migration-contract source commit `813c45758ad3189427a41ec732064dcecc67ecba`.

| Input | Rows | Git blob ID |
|---|---:|---|
| `NULL-EFFECTIVE-DATE-REVIEW-2026-12-21.csv` | 61 | `f6e717b85626f2ceff3bc34203fc10b413bc9c67` |
| `NULL-EFFECTIVE-DATE-CLASSIFICATION-2026-12-21.csv` | 61 | `ed2f1c2de5e64a1679d8b2eb535437b850d9174d` |
| `EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv` | 9 | `c656d36414b8711a42d8f7127876915602570202` |
| `EVENT-DATE-CORRECTION-AUDIT-2026-12-21.md` | review note | `111410769f9cb3dfb065dc3715eabd5e9751bb79` |
| `P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md` | evidence limits | `3bd0e0325ac5129767697ca6596a4486cbb0eb60` |

## 2. The 61 null-effective-date rows

All 61 rows are marked `RECONCILED_TO_PINNED_LEDGER_AND_EXISTING_STAGE_AUDIT`. The set comprises 53 numeric/no-explicit-type revisions and eight explicitly typed `event_date` corrections.

| Classification | Rows | Treatment |
|---|---:|---|
| Established historical exclusion | 36 | Keep effective date null; do not infer a P addition |
| Interim or superseded toll | 12 | Preserve the revision; do not count interim tolls as separate P cohorts |
| Downward correction | 2 | Preserve current D correction; no automatic subtraction from historical P |
| Historical P-membership indeterminate | 2 | Keep null; do not force inclusion or exclusion |
| Provisional zero placeholder | 1 | Not a confirmed fatality; preserve as placeholder |
| Event-date correction | 8 | Corrected event date is separately evidenced; no count or P rewrite |
| **Total** | **61** | No null effective date is backfilled |

The two historical-membership indeterminacies remain:
- the 8 October Kyiv morning death, whose incident identity is established but whose membership in the rounded/aggregate historical P subtotal is not;
- the 12 November Bilenke death, whose historical P membership cannot be established from the aggregate checkpoint evidence.

The detailed evidence boundaries and reopening conditions are in the pinned P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS note. Both values remain indeterminate; neither is converted to included or excluded.

## 3. Separate nine-row event-date correction crosswalk

The event-date correction crosswalk contains nine source-reviewed rows. All nine are marked `SOURCE REVIEWED; NO COUNT OR P REWRITE`.

Eight of the nine have null `ledger_effective_at` and therefore appear in the 61-row classification above. The ninth is the Kamianske railway-infrastructure strike REV-002 correction, which has a non-null effective date and is deliberately outside the 61-row null-effective-date set. It remains in the separate event-date correction crosswalk.

These corrections change the event-date field only where source evidence supports it. They do not authorize a change to death count, D, A or P. Report date, revision recorded_at, event date and death date remain distinct; unknown death/injury dates are not inferred from a report timestamp.

## 4. Read-only checks and limits

- The 61-row review and classification files have matching row counts.
- Every classification row has a reconciled status; no null effective date was backfilled.
- The nine event-date correction IDs are distinct crosswalk entries; eight intersect the 61-row null-effective-date set and the Kamianske REV-002 row does not.
- All nine event-date corrections have no count or P rewrite disposition.
- The two P-membership indeterminacies remain explicit and unresolved.

This report is a row-level disposition inventory, not proof that every underlying source document has been independently re-audited. It does not resolve the two P indeterminacies, approve any proposed revision_kind, change any canonical record, complete the remaining migration reports or authorize migration.


## 24 December current-main delta

The 61 null-effective-date revision IDs remain unchanged and match the current source exactly. All 21 revisions added since the prior candidate snapshot have explicit legacy revision types and non-null `ledger_effective_at`; no new null date was introduced. The current main source pin is `1f923e6e9075feaae265ec09a99124bdf2578ceb`. No null date has been backfilled and no date has been substituted from event or report time.
