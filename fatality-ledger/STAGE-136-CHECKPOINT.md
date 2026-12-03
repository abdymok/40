> **Stage 138 status update — Dec. 3:** Seven of the eight revisions reviewed below are now established exclusions from the Oct. 28 ≈148 baseline and additive 421 carry-forward. The only unresolved case is the Kyiv Oct. 8 citywide one-death row. See `STAGE-138-CHECKPOINT.md`.

# Stage 136 checkpoint — Oct. 11 baseline review of eight open revisions

Date: Dec. 3, 2026

## Scope

Recheck the eight remaining pre-Oct. 12 historical-inclusion revisions in the open queue, net +10:

1. Kramatorsk, Oct. 5 — one death.
2. Ivano-Frankivsk, Oct. 8 — one death.
3. Kyiv, Oct. 8 morning — one unallocated death.
4. Kyiv, Solomiansky shop, Oct. 8 — third death (2→3).
5. Synelnykove district, Oct. 9 — one death.
6. Zaporizhia, Oct. 9 — one death.
7. Zaporizhia, Oct. 10 — three-death revision (20→23).
8. Kramatorsk, Oct. 9 — one death in FPV strikes on two residential buildings.

This review checks the Oct. 11 ≈80 snapshot and the mapped 80→92 bridge. It does not infer inclusion from a later aggregate or from the fact that an incident had already occurred.

## Snapshot reconstruction

The Oct. 11 snapshot at commit `733a9b45892d232c5e0e2f2ac120f659ef58002b` displays approximately 80 deaths. The seven selected incident/region rows sum to 82:

- Pryluky: 22.
- Kramatorsk bus strike: 33.
- Zaporizhia residential strike: 20.
- Pokrovske, Dnipropetrovsk region: 1.
- Kyiv, Darnytsky district: 2.
- Kyiv, Desniansky district: 2.
- Kyiv, Solomiansky shop: 2.

A separate Kyiv citywide row reports one death, bringing the gross visible-row sum to 83. The method says broader citywide or nationwide aggregates are not added separately where they may overlap with incident-level reports. The snapshot does not disclose a precise arithmetic calculation behind the rounded ≈80 label.

## Case-by-case findings

| Open revision | What the Oct. 11 snapshot establishes | Finding |
|---|---|---|
| Kramatorsk, Oct. 5 (+1) | No Oct. 5 row. The 33-death row is explicitly the separate Oct. 8 bus strike. | No direct inclusion evidence. |
| Ivano-Frankivsk, Oct. 8 (+1) | No Ivano-Frankivsk row and no named addition in the 80→92 bridge. | No direct inclusion evidence. |
| Kyiv, Oct. 8 morning (+1) | A one-death Kyiv citywide row is visible. Later Kyiv Police reporting establishes three deaths at the Solomiansky shop and four across the day's attack, so the morning death was distinct from the shop victims. | Plausible inclusion candidate, but not proven. The row is citywide, and the method warns against adding such totals where they may overlap. The ≈80 label cannot distinguish an 82-death subtotal from a gross 83-row sum. |
| Solomiansky shop, third death (+1) | The snapshot explicitly records two deaths, not three. | The first two are included; no direct evidence that the third was included. |
| Synelnykove district, Oct. 9 (+1) | The one-death Dnipropetrovsk row is matched to the separate Pokrovske child killed on Oct. 10. | Not the Synelnykove death. No direct inclusion evidence. |
| Zaporizhia, Oct. 9 (+1) | The visible Zaporizhia row is the separate Oct. 10 residential strike. | No direct inclusion evidence. |
| Zaporizhia, Oct. 10 revision (+3) | The snapshot records 20 deaths. The later 20→23 revision was reported at 15:23 on Oct. 11; the 17:01 page update still showed 20 and ≈80. | Initial 20 are included; the additional three are not shown and have no later named inclusion date. |
| Kramatorsk, Oct. 9 FPV residential strikes (+1) | No Oct. 9 Kramatorsk row. The visible Kramatorsk row is the Oct. 8 bus strike. | No direct inclusion evidence. |

## The Kyiv citywide candidate and the Oct. 14 bridge

The Kyiv morning death is the only one of these eight revisions with a visible corresponding row in the Oct. 11 snapshot. The official police update later that day says three people were killed at the Solomiansky shop and four across the day's attack, confirming that the morning death was separate from the shop victims: https://kyiv.npu.gov.ua/news/troie-liudei-zahynuly-unaslidok-rosiiskoho-udaru-po-budivli-mahazynu-u-solomianskomu-raioni.

That does not establish that the one-death citywide row was included in the selected ≈80 subtotal. The methodology's overlap warning points against automatically adding it. The rounded total also cannot tell whether the working figure was based on the seven selected rows (82) or all eight visible rows (83).

The candidate cannot simply be used to eliminate Stage 135's one-death residual. Stage 122's finding that the 82→92 sequence contains a one-death excess is conditional on accepting 82 as the baseline. If the baseline were 83, the starting point and the 82→92 bridge would have to be reconstructed together. The baseline candidate and the later +1 arithmetic discrepancy are therefore linked, not independent offsets.

## Adjudication

- No new `ledger_effective_at` date is established.
- The Kyiv morning death remains null, with a possible but unproven Oct. 11 inclusion.
- The initial two Solomiansky shop deaths and initial 20 Zaporizhia deaths remain dated Oct. 11.
- The Solomiansky third death and Zaporizhia +3 remain null.
- Kramatorsk Oct. 5, Ivano-Frankivsk Oct. 8, Synelnykove Oct. 9, Zaporizhia Oct. 9 and Kramatorsk Oct. 9 remain unresolved.
- No incident toll, source record, public subtotal or dashboard figure changed.
- The eight revisions remain in the open queue, net +10. The overall queue remains 10 entries, net +15.

## Integrity

- Public minimum remains 492 through Dec. 3.
- Incident ledger remains 219 records, 550 sources and 538 final documented deaths.
- The Nov. 27 gap remains 38; the current Dec. 3 gap remains 46.
- No balancing adjustment is made.

## References

- Oct. 11 snapshot: chronology commit `733a9b45892d232c5e0e2f2ac120f659ef58002b`.
- Oct. 11 later page update: commit `b9ce46536b`.
- Stage 73: reconstruction of the ≈80 snapshot.
- Stage 74: Oct. 10 broad estimate versus Oct. 11 selected subtotal.
- Stages 119–121: earlier incident-specific reviews.
- Stage 122: 80→92 transition arithmetic.
- Stage 135: conditional Kramatorsk cluster and Nov. 27 gap test.
- `HISTORICAL-INCLUSION-QUEUE.md`: complete open queue.
