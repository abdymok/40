# Stage 138 checkpoint — close seven pre-Oct. 12 historical-inclusion revisions

Date: Dec. 3, 2026

## Finding

Seven of the eight remaining pre-Oct. 12 queue entries are now established exclusions from the Oct. 28 ≈148 baseline and additive 421 carry-forward. The only remaining unresolved entry is the one-death Kyiv citywide report from Oct. 8.

The seven closed revisions total +9:
- Kramatorsk, Oct. 5: +1.
- Ivano-Frankivsk, Oct. 8: +1.
- Solomiansky shop, Oct. 8: third death (+1).
- Synelnykove district, Oct. 9: +1.
- Zaporizhia, Oct. 9: +1.
- Zaporizhia, Oct. 10: later revision 20→23 (+3).
- Kramatorsk, Oct. 9: FPV strike on residential buildings (+1).

The historical-inclusion queue falls from eight entries (+10) to one entry (+1).

## Oct. 11 selected subtotal

The Oct. 11, 17:01 Kyiv snapshot is commit `b9ce46536bc5ecb7af0d9ec28b9f386f769df0fb`. Its dashboard says approximately 80, and its method defines the figure as deaths identified in selected incidents documented in the chronology. The seven selected incident/region rows reconstruct to 82:

- Pryluky: 22.
- Kramatorsk bus strike: 33.
- Zaporizhia residential strike: 20.
- Pokrovske, Dnipropetrovsk region: 1.
- Kyiv, Darnytsky district: 2.
- Kyiv, Desniansky district: 2.
- Kyiv, Solomiansky shop: 2.

The snapshot does not include the seven revisions above. It records two, not three, deaths in the Solomiansky shop and 20, not 23, in Zaporizhia. Its one-death Dnipropetrovsk row is the separate Pokrovske child killed on Oct. 10, not the Oct. 9 Synelnykove death. The Oct. 9 Zaporizhia and Kramatorsk FPV incidents and the Oct. 5 Kramatorsk and Oct. 8 Ivano-Frankivsk deaths are not selected incident rows.

The later source timestamps reinforce the two explicit toll limits: the third Solomiansky shop death was reported at 18:20 on Oct. 8, after the 17:01 Oct. 11 snapshot; the Zaporizhia toll had risen to 23 by 15:23 on Oct. 11, but the 17:01 page still recorded 20. The first two shop deaths and first 20 Zaporizhia deaths remain dated Oct. 11; these later revisions do not.

The 82 is a reconstruction of the selected incident rows, not a replacement for the published approximate label. The method explicitly excludes broad citywide or nationwide aggregates where they may overlap. The separate one-death Kyiv citywide row remains the only unresolved possible inclusion in this baseline; Stage 136 explains why it cannot be assigned without knowing whether it overlapped with another selected incident row.

## Complete carry-forward test

The full Oct. 11→Oct. 28 transition is now itemized:
- 80→92: Stage 122 reconstructs the Oct. 11–14 additions and the conditional Oct. 14 one-death overstatement.
- 92→118: Stage 124 maps the Oct. 15–22 additions.
- 118→121: the three Chabany deaths.
- 121→123: the two Zaporizhia private-house deaths, resolved in Stage 130.
- 123→148: the itemized Oct. 25–28 additions in Stages 100 and 124.
- 148→421: the additive carry-forward reconstructed in Stage 106.

None of these increments adds any of the seven revisions listed above. The 121→123 scope change is already allocated to the two Oct. 22 Zaporizhia private-house deaths; it is not an unallocated reserve for earlier incidents. The later 148→421 sequence is additive and has no retroactive addition for these cases.

## Case adjudications

| Revision | Snapshot evidence | Carry-forward evidence | Result |
|---|---|---|---|
| Kramatorsk Oct. 5 (+1) | No Oct. 5 Kramatorsk fatality row in the selected subtotal. | No addition in the mapped 80→148 bridge. | Excluded from 148/421. |
| Ivano-Frankivsk Oct. 8 (+1) | No Ivano-Frankivsk fatality row in the selected subtotal. | No addition in the mapped 80→148 bridge. | Excluded from 148/421. |
| Solomiansky shop third death (+1) | The Oct. 11 snapshot records two deaths; the third was reported after the snapshot. | No later mapped addition for the third shop death. | Excluded from 148/421. |
| Synelnykove Oct. 9 (+1) | The one-death Dnipropetrovsk row is the separate Pokrovske child. | The later four-death Synelnykove increment is for the Oct. 23 attack; no addition for Oct. 9. | Excluded from 148/421. |
| Zaporizhia Oct. 9 (+1) | The Zaporizhia row is the separate Oct. 10 residential strike. | No later mapped addition for the Oct. 9 death. | Excluded from 148/421. |
| Zaporizhia Oct. 10 revision 20→23 (+3) | The 17:01 snapshot still records 20 after the +3 had been reported. | No later mapped addition for the three revised deaths. | Excluded from 148/421. |
| Kramatorsk Oct. 9 FPV residential strike (+1) | No Oct. 9 Kramatorsk fatality row in the selected subtotal; the 33 row is the separate Oct. 8 bus strike. | No addition in the mapped 80→148 bridge. | Excluded from 148/421. |

The seven incident tolls remain in the ledger. Their null effective dates now mean established historical-subtotal exclusions, not unresolved membership. No incident toll or source record changed.

## Remaining Kyiv citywide question

The one death reported by the mayor at 10:52 on Oct. 8 is distinct from the three later Solomiansky shop deaths: Kyiv Police reported three killed at the shop and four across the day's attack. However, the Oct. 11 snapshot's one-death citywide row does not identify the victim's incident or location. The method warns that citywide totals may overlap with incident-level reports. The 82 selected rows sum to 82, while adding the citywide row would make 83. The surviving page does not reveal whether the citywide row was included in the working subtotal. Keep this one revision unresolved and do not assign an effective date.

## Adjudication and integrity

- Historical-inclusion queue: one unresolved revision, net +1.
- Null revision inventory: 47 entries, net +93.
- Categories: one unresolved (+1), ten interim/superseded (+50), two downward corrections (−4), and 34 established exclusions (+46).
- Public minimum remains 492 through Dec. 3.
- Incident ledger remains 219 records, 550 sources and 538 final documented deaths.
- Current ledger/public difference remains 46.
- No public subtotal, incident toll or CSV row changed.

## References

- Oct. 11 snapshot: chronology commit `b9ce46536bc5ecb7af0d9ec28b9f386f769df0fb`.
- Stage 73: reconstruction of the seven selected rows.
- Stage 114: Kramatorsk Oct. 9 FPV source recovery.
- Stages 119–121 and 136: earlier incident-specific checks and the remaining Kyiv citywide ambiguity.
- Stages 122, 124, 130 and 106: complete 80→148 and 148→421 transition mapping.
- Stage 137: Bilenke and Kramatorsk car exclusions.
- `HISTORICAL-INCLUSION-QUEUE.md`: revised open queue.
