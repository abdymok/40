# Stage 404 — Dec. 28 morning reconciliation and alert close

Date: 28 December 2026

## Regional fatality pass

The Dec. 27 regional morning summaries for the Dec. 26 reporting period were checked against the canonical ledger and chronology.

- Kharkiv region: Syniehubov's four-death summary is represented by three locality-level records: one in Kharkiv, two in Novopavlivka and one in Mykolaivka Druha. No duplicate regional aggregate was added.
- Donetsk region: Filashkin's four-death summary is reconciled as two in the morning Sloviansk airstrike, one in a separate evening Sloviansk residential-building strike and one in Druzhkivka.
- Dec. 27 additions in the ledger remain one each in Kyiv, Kremenchuk, Ivano-Frankivsk region and Kovel, plus two in Mykolaiv. The Dec. 28 Zaporizhia fatality remains one additional death.
- The Kropyvnytsky source audit now has a direct OVA Telegram post for the initial two deaths and a direct Ukrinform report for the third death. The Dec. 27 Kyiv source points to the direct Kyiv City Military Administration post forwarding Klitschko. The Dec. 19 Zaporizhia aggregate points to the DSNS official report; the Telegram permalink itself remains unrecovered.

No additional death was added in this pass. The public civilian minimum remains ≥668 through Dec. 28.

## Kyiv alert update

Kyiv Digital's public history retrieved at 05:29:04 Kyiv time shows the Dec. 28, 03:52 alert ending at 05:14, with a source-reported duration of 1 hour, 21 minutes. The displayed endpoints span 1 hour, 22 minutes; the municipal duration is retained.

- Completed intervals: 525
- Cumulative duration: 17 days, 5 hours, 3 minutes, 10 seconds
- Ten Dec. 27–28 source-reported durations: 7 hours, 23 minutes
- Latest completed all-clear: Dec. 28, 05:14
- No open Kyiv interval appeared at the 05:29:04 retrieval.

The new source extract is [2026-12-28-0529.md](../data/kyiv-digital-history-snapshots/2026-12-28-0529.md). The earlier 05:10 capture remains unchanged.

## Current canonical ledger totals

- Incident records: 330
- Documented deaths (D): 725
- Deaths in wholly civilian records: 640
- Source records: 955
- Revisions: 421
- Provisional public civilian minimum (P): ≥668 through Dec. 28

No changes were made to the public damage dataset; it remains the historical Dec. 23 snapshot.

## Validation required

```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```
Then verify GitHub Actions, Pages deployment and the live page content. Do not claim publication until deployment succeeds.
