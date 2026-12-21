# Initial-record P review inventory — 21 December 2026

**Source pin:** `40` commit `2a8a1b427df3280851151e0baef2b522c933884c`; `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`.

## Inventory

Of the 249 implicit initial-record candidates:
- 217 are positive initial records with a non-null legacy `ledger_effective_at`;
- 31 are positive initial records with null legacy `ledger_effective_at`;
- one is the zero-count provisional placeholder (also null effective date).

This file inventories the 217 positive, legacy-dated initial records for the next P checkpoint review. It does **not** certify that 217 independent additions were made to the public minimum.

## Why the legacy date is not enough

The later revision audits show that a dated initial toll may:
- be a cumulative final toll that replaces several interim reports (Pryluky, Sloviansk high-rise);
- be included in a mixed checkpoint with other incidents (Dnipro railway station, Kremenchuk);
- be a backfill for a death already counted in a citywide public aggregate;
- have a date that reflects source reporting or incident adjudication rather than the actual public-page update;
- be part of a public total whose incident-level membership remains unresolved.

The CSV preserves each initial record's source IDs and full reason text. The next pass must match it to a dated P checkpoint and quantity allocation, or explicitly mark it as excluded, backfilled, superseded, or unresolved. Do not infer P membership from the date alone.

## Row count by legacy effective date

| Legacy date | Initial records |
|---|---:|
| 2026-10-11 | 5 |
| 2026-10-14 | 3 |
| 2026-10-15 | 1 |
| 2026-10-16 | 1 |
| 2026-10-21 | 5 |
| 2026-10-22 | 3 |
| 2026-10-25 | 6 |
| 2026-10-26 | 8 |
| 2026-10-27 | 4 |
| 2026-10-28 | 2 |
| 2026-10-29 | 3 |
| 2026-10-30 | 2 |
| 2026-11-02 | 2 |
| 2026-11-03 | 7 |
| 2026-11-04 | 1 |
| 2026-11-05 | 8 |
| 2026-11-06 | 6 |
| 2026-11-07 | 2 |
| 2026-11-08 | 7 |
| 2026-11-09 | 1 |
| 2026-11-10 | 4 |
| 2026-11-11 | 7 |
| 2026-11-12 | 2 |
| 2026-11-13 | 4 |
| 2026-11-14 | 4 |
| 2026-11-15 | 2 |
| 2026-11-16 | 8 |
| 2026-11-17 | 8 |
| 2026-11-18 | 10 |
| 2026-11-19 | 3 |
| 2026-11-20 | 2 |
| 2026-11-21 | 1 |
| 2026-11-22 | 8 |
| 2026-11-23 | 5 |
| 2026-11-24 | 3 |
| 2026-11-25 | 7 |
| 2026-11-26 | 12 |
| 2026-11-27 | 2 |
| 2026-11-28 | 5 |
| 2026-11-29 | 4 |
| 2026-11-30 | 3 |
| 2026-12-01 | 2 |
| 2026-12-02 | 6 |
| 2026-12-03 | 7 |
| 2026-12-04 | 6 |
| 2026-12-05 | 6 |
| 2026-12-07 | 3 |
| 2026-12-08 | 2 |
| 2026-12-09 | 1 |
| 2026-12-10 | 2 |
| 2026-12-11 | 1 |

## Safety

Read-only candidate inventory. No incident, death count, source record, revision, effective date, schema, public minimum, dashboard, Ladder or Black Square data changed.
