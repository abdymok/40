# Komyshuvakha D/A/P reconciliation — 21 December 2026

**Source pin:** `40` commit `2a8a1b427df3280851151e0baef2b522c933884c`; `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`. The audit covers the initial record plus all 14 subsequent revisions (15 rows) against Stage 25 and Stages 44–47.

## Result

The incident's final documented toll is 72. The historical public minimum added exactly 72 deaths from this incident between Nov. 2 and Nov. 16, but it did **not** add every interim toll revision as a separate batch.

| P checkpoint | Public change | Komyshuvakha treatment |
|---|---:|---|
| Nov. 2: 174→192 | +18 | Initial record +1 and REV-002 +17 |
| Nov. 3: 192→200 | +8 | Replaces 18 with 26; the intermediate 24 is not separately counted |
| Nov. 3: 200→207 | +7 | +3 Komyshuvakha (26→29) +4 other Donetsk-region deaths |
| Nov. 3: 207→211 | +4 | +2 Komyshuvakha (29→31) +1 Dnipro +1 Hotiv |
| Nov. 4: 212→218 | +6 | Replaces 31 with 37; the intermediate 33 is not separately counted |
| Nov. 4: 218→221 | +3 | 37→40 |
| Nov. 5: 225→229 | +4 | +2 Komyshuvakha (40→42) +2 police officers from a separate Nov. 1 attack |
| Nov. 5: 229→230 | +1 | 42→43 |
| Nov. 6: 236→246 | +10 | Replaces 43→50 with 43→53; the intermediate 50 is not separately counted |
| Nov. 8: 263→265 | +2 | 53→55 |
| Nov. 16: 316→333 | +17 | 55→72 |

The Komyshuvakha contribution allocations sum to **72**: 1 + 17 + 8 + 3 + 2 + 6 + 3 + 2 + 1 + 10 + 2 + 17. The remaining increments in the mixed checkpoints belong to separate incidents and are not assigned to Komyshuvakha.

## Three interim tolls

- **18→24 (Nov. 2):** no separate P addition; the Nov. 3 checkpoint replaced 18 with 26 (+8).
- **31→33 (Nov. 3):** no separate P addition; the next P checkpoint grouped 31→37 (+6).
- **43→50 (Nov. 6):** no separate P addition; the next P checkpoint used 53, replacing 50 (+10).

These interim revisions remain in source history and D's incident-toll timeline, but are not independent P cohorts.

## Timestamp caveat

Stage 44 timestamps the 212→218 checkpoint at **Nov. 4, 11:38**, while the incident revision 33→37 is recorded at **11:52** and Ukrainska Pravda's archive lists its 37-death report at **11:52**. The checkpoint's numerical/date mapping (31→37, +6) is consistent with the incident chain, but the checkpoint timestamp precedes the recovered report by 14 minutes. A separate earlier official post may exist; until found, preserve this as an unresolved source-time ordering anomaly. Do not rewrite the checkpoint or revision timestamp.

## Legacy effective-date lesson

The legacy field assigns Nov. 3 to 18→24, Nov. 4 to 31→33, and Nov. 6 to 43→50 even though those are not separate P additions. It also assigns Nov. 3 to 24→26, where the actual P addition is +8 from the prior published 18 baseline, not the revision's +2. This demonstrates why v2 must store P checkpoints and per-incident quantity allocations separately from a single revision `ledger_effective_at`.

## Safety

Read-only reconciliation. No canonical incident/revision, legacy effective date, public-minimum checkpoint, dashboard, schema, export, Ladder or Black Square changed.
