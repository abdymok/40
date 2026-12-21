# Initial-record candidate audit — 21 December 2026

**Source pin:** `40` commit `2a8a1b427df3280851151e0baef2b522c933884c`; `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`.

## Structural result

All 249 implicit revisions with `old_value=null` and no legacy `revision_type` were inventoried.

| Check | Result |
|---|---:|
| Initial-record candidates | 249 |
| Positive documented-death values | 248 |
| Zero-count placeholder | 1 |
| Missing `recorded_at` | 0 |
| Missing source IDs | 0 |
| Not the first revision in the incident history | 0 |
| Non-null legacy `ledger_effective_at` | 217 |
| Null legacy `ledger_effective_at` | 32 |

Every row has a source reference and recorded timestamp, and every row is the first revision in its incident's history. The CSV preserves the complete original reason and source IDs.

## Special zero placeholder

`UA-SUM-KRASNOPILLIA-2026-12-10-CIVILIAN-CAR-DRONE-STRIKE` opens with `new_value=0`, a null effective date and a reason that explicitly says the zero is a provisional placeholder: no death had yet been confirmed and entered. It is **not** a finding that nobody was killed. This row should not be silently normalized as an ordinary positive `initial_record`; v2 should preserve the distinction between an incident placeholder and a confirmed death count. Later revisions, if any, must be audited separately.

## Important boundary

This audit validates the structural role of the 249 rows. It does not certify that every initial toll was the final toll, that its full quantity entered the public minimum, or that a non-null legacy effective date proves P membership. P attribution must remain checkpoint-based. The 32 null effective dates are not automatically exclusions or unresolved cases; their dispositions are covered by the separate 61-row null-date audit.

## Safety

Read-only inventory. No incident, death count, source record, revision, effective date, schema, public minimum, dashboard, Ladder or Black Square data changed.
