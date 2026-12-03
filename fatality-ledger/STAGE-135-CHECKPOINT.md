# Stage 135 checkpoint — Kramatorsk cluster net comparison

Date: Dec. 3, 2026

## Finding

The Oct. 11 public snapshot contains one Kramatorsk fatality row: 33 killed in the bus strike. The current incident ledger separates the final documented toll into three incidents:

- Kramatorsk bus strike: 30 deaths.
- Bilenke FAB strike: 3 deaths.
- Kramatorsk evening FPV car strike: 2 deaths.

The distinct incident-level final toll is therefore 35. Against the single 33-death Kramatorsk row in the Oct. 11 public snapshot, the cluster has a two-death net ledger excess.

This does not establish the individual historical membership of the Bilenke or car-strike deaths. The earlier SES report gave 33 deaths in the bus strike and separately reported three deaths in Bilenke. Later City Council and police itemization establishes 30 bus deaths, three in Bilenke and two in the evening car strike. The public snapshot may have used the overinclusive 33 bus figure or may have conflated the Bilenke deaths with that row. Either interpretation leaves the public snapshot with one Kramatorsk cluster figure of 33 against 35 distinct final deaths in the current ledger, provided no other Kramatorsk row was included.

## Accounting treatment

The Bilenke +3 and Kramatorsk car +2 entries remain in the ten-entry historical-inclusion queue. Their individual effective dates remain null. The bus correction from 33 to 30 also remains null because the historical public subtotal did not record a subtraction.

For aggregate gap analysis, however, the cluster should not be treated as five additional ledger-only deaths. The best-supported row-level comparison is a net difference of +2 for the full Kramatorsk cluster. The three-death discrepancy between the early SES bus figure and later 30-death bus itemization offsets the Bilenke +3 at the aggregate level; the two car deaths account for the net two-death difference. This is an aggregate comparison, not an assignment of individual victims to the historical bus row.

## Conditional test of the Nov. 27 gap

The corrected Nov. 27 public/ledger difference is 38. The current documented components can be tested as follows:

| Component | Ledger minus public effect |
|---|---:|
| Established exclusions, 25 revisions | +32 |
| Eight other unresolved queue entries | +10 |
| Kramatorsk Oct. 8 cluster, aggregate comparison | +2 |
| Chabany deaths in public subtotal but absent from structured ledger | −3 |
| Oct. 14 subtotal overstatement | −1 |
| Oct. 16 Kharkiv market subtotal overstatement | −1 |
| **Conditional net** | **39** |
| **Observed Nov. 27 gap** | **38** |
| **Unresolved residual** | **−1** |

This is not a completed reconciliation. It assumes that the 25 established exclusions are all outside the 435 public baseline, that the eight other queue entries are outside it, and that the three public-only/overstatement items were carried forward. The Oct. 11 snapshot contains a one-death Kyiv citywide row. Later Kyiv Police reporting establishes that the morning death was distinct from the three Solomiansky shop deaths: police reported three killed at the shop and four across the day's attack. This makes the morning death a plausible candidate for the one-death residual if the citywide row was included in the ≈80 subtotal. However, the Oct. 11 method says broader citywide aggregates are not added separately where they may overlap, and the published subtotal is approximate. The visible rows sum to 82 without the citywide line and 83 with it. The surviving snapshot does not disclose which calculation was used. Keep the revision unresolved; do not assign inclusion on this arithmetic alone. The official police update is https://kyiv.npu.gov.ua/news/troie-liudei-zahynuly-unaslidok-rosiiskoho-udaru-po-budivli-mahazynu-u-solomianskomu-raioni.

The initial Oct. 11 dashboard baseline is itself displayed as approximately 80, not as an exact integer. The death-bearing incident rows used for the selected subtotal sum to 82: one in Dnipropetrovsk region, 20 in Zaporizhia, 33 in the Kramatorsk bus strike, two in the Solomiansky shop strike, two in the Desniansky residential strike, two in the Oct. 7 Darnytsky attacks and 22 in Pryluky. The separate one-death Kyiv citywide aggregate is not added under the stated methodology because it may overlap with incident-level rows. This rounded starting point limits the precision of any reconstruction of the original 38-death difference. The one-death residual cannot be assigned to a particular queue entry from the approximate baseline alone.

## Next target

Continue testing the eight non-Kramatorsk unresolved entries against the original Oct. 11 selected-incident snapshot and the subsequent 80→92 bridge. The exact one-death residual is a useful target, not permission to mark a case included without direct evidence.

## Integrity

- Public minimum remains 492 through Dec. 3.
- Incident ledger remains 219 records, 550 sources and 538 final documented deaths.
- The historical-inclusion queue remains 10 entries, net +15.
- No incident toll, source record, effective date or public figure changed in this stage.

## References

- Oct. 11 snapshot: chronology commit `1b09f0d430a820ecfa5057569dae8a8f3e4d7ea9`.
- Stage 116–118: Kramatorsk bus, Bilenke and evening car incident separation.
- Stage 124: historical subtotal overstatements and Chabany inclusion.
- Stage 127: Chabany temporary inclusion and correction.
- Stage 134: current established-exclusion inventory.
- `HISTORICAL-INCLUSION-QUEUE.md`: remaining ten entries.
