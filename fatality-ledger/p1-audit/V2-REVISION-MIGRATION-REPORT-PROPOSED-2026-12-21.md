# v2 revision migration report — proposed, report-only — 21 December 2026

**Status:** Prepared under limited maintainer approval for report preparation only. This is not an approved migration plan and is not authorization to execute a migration.
**Repository branch:** `p1-v2-schema-reconciled-2026-12-21`
**Related PR:** [#384](https://github.com/abdymok/40/pull/384) — open, draft, unmerged at preparation.
**Scope:** Legacy revision inventory and proposed additive semantic mapping only.

## 1. Executive result

The legacy revision inventory contains 318 revision objects that lacked an explicit legacy `revision_type` in the audited set. The current proposed semantic map covers all 318 objects and joins one-to-one with the completed review-status register by exact `incident_id + revision_id`: 318 unique keys in each file, with no duplicate keys or unmatched rows in either direction.

The maintainer approved the semantic map solely to permit preparation of this report. The map's 318 approval markers are now `APPROVED_FOR_REPORT_PREPARATION_ONLY`. That approval does not authorize schema implementation, migration, canonical data edits, validator or export changes, publication, PR merge, or changes to D, A or P.

## 2. Proposed revision-kind inventory

| Proposed `revision_kind` | Rows | Interpretation |
|---|---:|---|
| `initial_record` | 249 | First revision object in incident history |
| `fatality_count_increase` | 55 | Ordinary upward documented-toll revisions, excluding identified delayed-death revisions |
| `delayed_death` | 10 | Source-reviewed delayed-death revisions |
| `fatality_count_decrease` | 3 | Downward corrections |
| `source_evidence_update` | 1 | Same-value source/location correction |
| **Total** | **318** | Complete row coverage |

This is a proposed semantic classification of the legacy revision action. It is not a scope adjudication and does not describe a P contribution.

## 3. Source-review and P-review coverage

- The 318-row map and 318-row status register have a complete one-to-one join on `incident_id + revision_id`.
- All 69 non-initial revisions have row-level source-review and P-review dispositions.
- All 249 initial records have row-level source-content review recorded: 248 without an unresolved incident-attribution flag and one Kyiv Sviatoshynsky Dec. 2 attribution exception.
- This is not an exhaustive re-audit of every source document in the repository.
- The nine separately typed `revision_type=event_date` corrections are outside the 318-row map and remain in their own source-reviewed crosswalk.
- The 318 rows contain 265 non-null and 53 null legacy effective dates. The eight separately typed event-date corrections are also part of the wider 61-row null-effective-date review, but are not added to this 318-row map.

The proposed semantic map preserves the distinction between source review and historical public-minimum review. Neither review status alone authorizes a normalized revision kind to change D, A or P.

## 4. Timing and attribution exceptions that must survive any future migration

1. Four delayed-death timing rows retain unresolved death-date precision. Do not substitute report time, event date, revision timestamp or ledger-effective time for an unknown death date.
2. Kyiv Sviatoshynsky Dec. 2 remains source-reviewed with unresolved incident attribution. Do not silently assign or redistribute the residual death.
3. The Kyiv Oct. 8 and Bilenke Nov. 12 historical P-membership indeterminacies remain unresolved. Source verification does not resolve aggregate checkpoint membership.
4. The nine explicit event-date corrections remain a separate legacy type and separate crosswalk. Do not convert them into numeric revision kinds or fill null `ledger_effective_at` values merely because an event date was corrected.
5. Source conflicts, interim/superseded tolls, and zero/unknown P contributions remain as documented in the review register. Do not infer P additions from numeric increases.

## 5. Required preservation rules for a future, separately approved migration

If and only if a later migration plan is separately approved and executed:

- Preserve every legacy incident ID, revision ID, revision order/index, timestamp, old/new value, reason, source ID, explicit legacy `revision_type`, and `ledger_effective_at` exactly.
- Add any normalized `revision_kind` as additive metadata; never replace or reinterpret the legacy value in place.
- Carry the proposed kind's classification basis, confidence, source-review status, P-review status and exception note into auditable migration provenance.
- Preserve the nine explicit event-date corrections independently and retain null effective dates.
- Keep D, A and P independent. A revision-kind mapping cannot create an accepted allocation, incident attribution, historical P membership, or public correction.
- Do not generate person identities, cohort memberships, event/death dates or source facts to fill gaps.
- Record every unresolved mapping or exception explicitly; do not force an unsupported mapping.

## 6. What this report does not provide

This report is not a field-level target schema, executable migration script, source-to-target write manifest, validator specification, rollback package, reconciliation certificate or release authorization. The current v2 design remains provisional: exact field contracts, nullability, identifiers, enum/state transitions, relationship cardinality, validators and executable fixtures are still outstanding. The completeness review records 35 provisionally specified requirements and Decision 32 remains **FAIL / NOT YET COMPLETE** pending field-level specification and independent sign-off.

The report does not change canonical `incidents.json`, legacy revision objects, effective dates, D/A/P values, validators, exports, chronology, dashboard, Ladder, Black Square or any public output.

## 7. Pinned inputs used for this report

The following are the exact branch artifacts read while preparing this report. Blob SHA values identify the fetched file versions.

| Input | Path | Blob SHA |
|---|---|---|
| Approved-for-report-preparation semantic map | `fatality-ledger/p1-audit/PROPOSED-REVISION-KIND-MAP-318-2026-12-21.csv` | `a784709533688d874e4c9120f50d92acef7ea7e4` |
| Current revision review-status register | `fatality-ledger/p1-audit/IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv` | `62fd329083479bfbc8fbe45ac163352924d86058` |
| Separate explicit event-date crosswalk | `fatality-ledger/p1-audit/EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv` | `c656d36414b8711a42d8f7127876915602570202` |
| Semantic map review and approval record | `fatality-ledger/p1-audit/PROPOSED-REVISION-KIND-MAP-REVIEW-2026-12-21.md` | `9564f2b824993163f41c8ab6b373d155ced88495` |
| Reconciled v2 design proposal | `fatality-ledger/P1-SCHEMA-V2-DESIGN-RECONCILED-PROPOSED-2026-12-21.md` | `25f6c209dc53d04434640edbe3ccadb28ff4c87b` |
| Completeness review | `fatality-ledger/P1-V2-SCHEMA-COMPLETENESS-REVIEW-2026-12-21.md` | `6e2015d46bfde9f14da5ff02b6ee470c829d2848` |

These pins identify report inputs, not a new canonical data snapshot. The report itself is a new review artifact and must be independently reviewed before any later migration planning.

## 8. Next gates

1. Independent review of this report, the row-level map, source/status register, event-date crosswalk and exact pins.
2. Resolve or explicitly carry forward every review finding and exception.
3. Complete field-level v2 contracts and executable acceptance fixtures.
4. Prepare a separate, reversible migration plan and dry-run package only after the preceding gates pass.
5. Obtain explicit maintainer approval for each later gate. No gate is implied by this report.

**Decision:** Report preparation completed within the approved scope. Migration remains unauthorized.
