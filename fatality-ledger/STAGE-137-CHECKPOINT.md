> **Stage 138 status update — Dec. 3:** Seven further pre-Oct. 12 revisions have since been closed as established exclusions. The historical-inclusion queue now contains one unresolved Kyiv citywide death (+1), and the null revision inventory is one unresolved (+1), ten interim/superseded (+50), two downward corrections (−4) and 34 established exclusions (+46). See `STAGE-138-CHECKPOINT.md`.

# Stage 137 checkpoint — close the Bilenke and Kramatorsk car inclusion questions

Date: Dec. 3, 2026

## Finding

The three deaths in Bilenke and two deaths in the Oct. 8 evening FPV car strike in central Kramatorsk are established exclusions from the Oct. 28 ≈148 baseline and its additive 421 carry-forward. Their incident tolls remain in the ledger. Their `ledger_effective_at` values remain null, but the reason fields now state that the historical subtotal did not include them.

This closes two entries in the historical-inclusion queue, net +5. The queue falls from 10 entries (+15) to eight entries (+10).

## Why the Oct. 11 figure of 33 does not include Bilenke or the car

The Oct. 11 ≈80 snapshot has one Kramatorsk fatality row: 33 people killed in the 10:00 bus strike. The cited contemporaneous State Emergency Service report, relayed by Interfax-Ukraine at 13:21 on Oct. 8, explicitly reports 33 killed in the bus strike and separately reports three people killed in Bilenke. It does not describe a combined 33-person Kramatorsk toll.

The later Kramatorsk City Council itemization (Oct. 9, 18:53) and the Oct. 26 police response obtained by Suspilne Donbas establish the final incident-level breakdown:
- Bus strike, 10:00: 30 killed.
- Bilenke FAB strike, 10:10: three killed.
- Central Kramatorsk FPV car strike, 18:40: two killed.

The City Council and police evidence establishes the bus toll at 30. The SES's 33-person bus figure is a superseded, overinclusive official report. Its three-person discrepancy must not be reassigned to Bilenke: the same SES report explicitly lists the Bilenke deaths separately. The car strike occurred hours after the 13:21 SES report and is not part of the bus-strike row.

The Oct. 11 page's method describes the ≈80 figure as a selected-incident subtotal for incidents documented in the chronology. That snapshot includes the 33-death bus row, but has no separate Bilenke or evening-car fatality row. The named 33 therefore establishes the historical bus-strike entry only. It does not establish inclusion of either separate incident.

Sources:
- [Interfax-Ukraine, Oct. 8, 13:21, citing the State Emergency Service](https://en.interfax.com.ua/news/general/1216402.html): 33 deaths in the bus strike and three separate deaths in Bilenke.
- [Kramatorsk City Council, Oct. 9, 18:53](https://krm.gov.ua/mynuloyi-doby-8-zhovtnya-kramatorsk-zaznav-18-obstriliv-35-zagyblyh-ta-22-poranenyh/): incident-by-incident breakdown of 30 bus deaths, three Bilenke deaths and two car-strike deaths.
- [Donetsk Regional State Administration, Oct. 9](https://dn.gov.ua/en/news/operatyvna-sytuatsiia-po-oblasti-stanom-na-ranok-9-zhovtnia-09-10-26): 32 deaths in Kramatorsk and three in Bilenke, consistent with 30 bus + two car + three Bilenke.
- [Suspilne Donbas, Oct. 26, citing Kramatorsk District Police](https://suspilne.media/donbas/1438409-sered-zagiblih-e-ne-vstanovleni-v-policii-doneccini-povidomili-dani-sodo-zertv-udaru-po-avtobusah-v-kramatorsku/): confirms 30 deaths in the bus strike.

## Carry-forward test

The subsequent subtotal bridge contains no addition for either incident:
- 80→92: the mapped Oct. 11–14 additions do not name Bilenke or the evening car strike.
- 92→118: the itemized Oct. 15–22 additions do not name either incident.
- 118→121: adds the three Chabany deaths.
- 121→123: the +2 is now identified as the two victims of the Oct. 22 Zaporizhia private-house strike (Stage 130).
- 123→148: the Oct. 25–28 additions are itemized and do not name either incident.
- 148→421: the carry-forward is additive; the mapped later increments contain no retroactive addition for either incident.

The complete transition reviews are documented in Stages 122, 124, 130 and 106. The Oct. 28 ≈148 baseline and the 421 minimum therefore exclude both the Bilenke +3 and Kramatorsk car +2. This is a historical-subtotal exclusion, not a claim that the deaths were unverified.

## Corrected Kramatorsk cluster accounting

The previous Stage 135 comparison correctly calculated a net cluster difference of +2, but left the individual Bilenke and car membership unresolved. The source and carry-forward review now establishes the components:

| Component | Ledger minus public effect |
|---|---:|
| Bilenke deaths excluded from 148/421 | +3 |
| Evening car-strike deaths excluded from 148/421 | +2 |
| SES bus toll of 33 versus final bus toll of 30, retained in public subtotal | −3 |
| **Net Kramatorsk cluster difference** | **+2** |

The public row is not a combined 30+3 tally. It is the superseded 33-death bus figure. The +3 Bilenke and +2 car deaths are distinct ledger incidents absent from the historical carry-forward. The bus overstatement offsets three of those five ledger-only deaths in the aggregate comparison.

## Updated conditional Nov. 27 gap test

The observed Nov. 27 ledger/public gap was 38. With the two Kramatorsk exclusions separated from the bus overstatement, the conditional components are:

| Component | Ledger minus public effect |
|---|---:|
| Previously established exclusions, 25 revisions | +32 |
| Newly established Bilenke and car exclusions | +5 |
| Eight remaining unresolved queue entries | +10 |
| Chabany deaths in public subtotal but absent from structured ledger | −3 |
| Kramatorsk bus overstatement (33 versus final 30) | −3 |
| Oct. 14 subtotal overstatement | −1 |
| Oct. 16 Kharkiv market subtotal overstatement | −1 |
| **Conditional net** | **39** |
| **Observed Nov. 27 gap** | **38** |
| **Unresolved residual** | **−1** |

The conditional net is unchanged from Stage 135. The one-death residual remains. The Kyiv Oct. 8 morning death remains a possible but unproven inclusion candidate in the rounded Oct. 11 baseline; any change to the 82/83 starting-point reconstruction must be tested jointly with the Oct. 14 82→92 bridge. Do not use the candidate as an arithmetic plug.

## Adjudication

- Bilenke +3: established exclusion from the Oct. 28 ≈148 baseline and 421 carry-forward; keep `ledger_effective_at: null`.
- Kramatorsk evening car +2: established exclusion from the Oct. 28 ≈148 baseline and 421 carry-forward; keep `ledger_effective_at: null`.
- Bus 33→30 correction: remains a historical public-subtotal overstatement of three; no public subtraction is made.
- No incident toll, source record, CSV row, public minimum or dashboard figure changes.
- Historical-inclusion queue: eight entries, net +10.
- Null revision inventory: 47 entries, net +93; eight unresolved (+10), ten interim/superseded (+50), two downward corrections (−4), and 27 established exclusions (+37).

## Integrity

- Public minimum remains 492 through Dec. 3.
- Incident ledger remains 219 records, 550 sources and 538 final documented deaths.
- Nov. 27 public/ledger gap remains 38; current Dec. 3 gap remains 46.
- No public figure or incident toll changed.

## References

- Stage 73: Oct. 11 ≈80 snapshot reconstruction.
- Stage 116–118: Kramatorsk incident separation and contemporaneous conflicting bus toll.
- Stage 122: 80→92 and Oct. 14 arithmetic.
- Stage 124: 92→148 transition bridge.
- Stage 130: identification of the 121→123 +2.
- Stage 106: additive 148→421 carry-forward.
- Stage 135: previous cluster comparison, superseded here on individual membership.
- `HISTORICAL-INCLUSION-QUEUE.md`: revised open queue.
