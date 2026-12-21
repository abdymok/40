# Initial-record audit — 21 December 2026

**Source pin:** `40` commit `2a8a1b427df3280851151e0baef2b522c933884c`; `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`.

## Structural findings

All 249 implicit revisions with `old_value=null` are the first revision in their incident's history (revision index 0). All 249 have a revision ID, reason and at least one source ID. All `new_value` fields are numeric. 248 have a positive count; one is an explicit zero-count provisional placeholder.

| Scope classification | Initial records |
|---|---:|
| civilian | 244 |
| non-combatant security personnel | 1 |
| non-combatant emergency personnel | 2 |
| mixed non-combatant | 1 |
| unresolved | 1 |
| **Total** | **249** |

Thirty-two of these initial revisions have null legacy `ledger_effective_at`. That is not itself proof of exclusion: each requires the separate P-membership decision already in the null-date audit. The CSV preserves the exact source IDs, reasons, counts, timestamps and legacy effective dates.

## Zero-count placeholder

`UA-SUM-KRASNOPILLIA-2026-12-10-CIVILIAN-CAR-DRONE-STRIKE` has `new_value=0`. Its reason explicitly says the official preliminary report identified deaths but supplied no number; zero means no death has yet been confirmed and entered, not that nobody was killed. Keep this as an initial provisional incident record, not a death addition.

## Review boundary

This establishes the structural mapping to `initial_record` for all 249 rows. It does **not** claim that every underlying source was re-opened and re-audited for factual accuracy. Every row is marked `STRUCTURE_CONFIRMED; SOURCE_CONTENT_NOT_REAUDITED`. No source, incident, revision or effective-date value was changed.
