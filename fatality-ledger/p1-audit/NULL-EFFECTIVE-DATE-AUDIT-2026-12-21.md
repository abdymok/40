# Null ledger-effective-date classification — 21 December 2026

**Status:** Read-only classification of every null `ledger_effective_at` revision in the pinned source snapshot. No data, effective date, schema or public figure changed.

## Source pin

- `abdymok/40` commit: `2a8a1b427df3280851151e0baef2b522c933884c`
- `fatality-ledger/incidents.json` blob: `da015629f6fa6bcf0eef056696ce48c92d430619`
- Snapshot: 285 incidents, 658 documented deaths, 369 revision entries.
- Null `ledger_effective_at` revisions: 61; numeric fatality revisions: 53; date-only revisions: 8.

## Classification

| Classification | Entries | Net numeric revision arithmetic |
|---|---:|---:|
| `established_historical_exclusion` | 36 | 48 |
| `interim_or_superseded_toll` | 12 | 50 |
| `downward_correction` | 2 | -4 |
| `historical_membership_indeterminate` | 2 | 2 |
| `event_date_correction` | 8 | 0 |
| `provisional_zero_placeholder` | 1 | 0 |
| **Total** | **61** | **96** |

The 53 numeric revisions have a net arithmetic sum of +96. This is not an additional-deaths figure and must not be added to the public minimum. It combines interim/superseded toll stages, established exclusions, corrections and unresolved membership.

## Important correction to the preliminary 37/24 description

The pinned 61-row snapshot does **not** support a 37 established-exclusion / 24 unexplained split. The row-level classification is now 36 established historical-exclusion revisions and 25 other null entries. Those 25 are not all unexplained:

- 12 are interim or superseded toll revisions;
- 2 are downward corrections;
- 2 are unresolved historical public-subtotal membership questions (Kyiv Oct. 8 morning death and Bilenke Nov. 12);
- 1 is a provisional zero-count placeholder (Krasnopillia, Dec. 10);
- 8 are event-date corrections, which do not alter a death count.

Stage 328's Dec. 5 review classified the then-current 59 null entries as 35 exclusions (+47), 12 interim/superseded (+50), two downward corrections (−4), and two indeterminate membership entries (+2), plus eight event-date revisions. The two additional null entries in the Dec. 21 snapshot were the Chernihiv death (+1) and the Sumy zero-count placeholder (0). Stage 371 subsequently established that the Chernihiv death was not included in P=523 through Dec. 9 or P=525 on Dec. 10; it is now a confirmed historical exclusion. Thus the final counts are 36 exclusions and two indeterminate membership entries.

## Interpretation

- A null effective date is not a single semantic status.
- Established exclusion means the revision is evidenced outside the relevant historical public subtotal.
- Interim/superseded revisions are not independent batches of deaths.
- Downward corrections reduce a prior toll and must not be treated as public additions.
- Indeterminate means the incident death is documented but historical P membership cannot be established. Two such cases remain: the Oct. 8 Kyiv morning death and the Nov. 12 Bilenke death. The Dec. 9 Chernihiv shopping-centre death is no longer indeterminate; Stage 371 confirms exclusion.
- A zero-count placeholder is not a death and has no public contribution.
- Event-date corrections change the incident date, not D, A or P.

The CSV retains each original revision ID, values, reason and source IDs. The classification is tied to the pinned snapshot and existing stage audit; no date has been filled and no record has been rewritten.

## Next

All 61 null-date rows now have reviewed dispositions, and the full 318-row P status register contains no unreviewed or unmapped placeholders. The two historical-membership cases remain indeterminate for the specific reasons recorded in `P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md`. The 421→609 bridge is reconciled arithmetically (+188); this does not resolve earlier aggregate-only membership. Before schema implementation, obtain maintainer approval of the decision record and the separate schema-v2 design/migration plan. Keep `ledger_effective_at` null in legacy data until a separate, approved migration assigns v2 semantics.

**Hard boundary:** read-only audit only. No edits to `incidents.json`, `ledger_effective_at`, schema, exports, dashboard, The Ladder or Black Square.
