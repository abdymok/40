# Stage 170 checkpoint — review of the two open historical-inclusion cases

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## 1. Kyiv, Oct. 8 — one death in the 10:52 citywide update

The underlying chronology snapshot from Oct. 11, commit `b9ce46536bc5ecb7af0d9ec28b9f386f769df0fb`, has been reread directly. Its approximately 80 subtotal is defined as deaths in selected incidents documented in the chronology. The seven selected rows reconstruct to 82: Pryluky 22, Kramatorsk bus strike 33, Zaporizhia 20, Pokrovske 1, Kyiv Darnytsky district 2, Kyiv Desniansky district 2, and the Solomiansky shop 2.

The Oct. 8 10:52 row records one person killed in Kyiv since the start of the day, but does not identify the incident or location. Ukrainska Pravda's Oct. 8 report later distinguishes one person killed in the morning attack from two people killed in the Solomiansky shop strike. Kyiv Police separately confirms three deaths at the shop and four citywide. This establishes that the 10:52 death is not one of the shop victims.

It does not identify whether the citywide row overlaps with one of the earlier selected Kyiv district rows, particularly the Darnytsky and Desniansky entries, whose overnight casualty reporting crossed the Oct. 7–8 boundary. The Oct. 11 snapshot does not show whether that citywide row was counted in the working subtotal.

**Decision:** keep the revision unresolved. Do not add or exclude the death from the public minimum without evidence of subtotal membership.

Sources checked:
- [Ukrainska Pravda, Oct. 8](https://www.pravda.com.ua/eng/news/2026/10/08/8057043/).
- [Kyiv Police, Oct. 8](https://kyiv.npu.gov.ua/news/troie-liudei-zahynuly-unaslidok-rosiiskoho-udaru-po-budivli-mahazynu-u-solomianskomu-raioni).
- [Oct. 11 snapshot](https://github.com/abdymok/40/commit/b9ce46536bc5ecb7af0d9ec28b9f386f769df0fb).

## 2. Horodnia, Nov. 25 — sawmill fatality

The National Police's Nov. 25 report confirms that a 61-year-old man was killed in an attack on a woodworking enterprise in Horodnia on Nov. 24. Suspilne's Nov. 27 report confirms that one of three men injured in a Nov. 25 attack on a sawmill in Chernihiv district later died in hospital. Horodnia community head Andrii Bohdan identified the deceased as a roughly 40-year-old Horodnia resident.

These are separate attack dates and separate victims. However, the available reports do not give an address, business name or site identifier for either facility. The wording "woodworking enterprise" and "sawmill" does not establish that the premises were different, nor does the shared town establish that they were the same.

The Nov. 27 public snapshot and later subtotal records still do not establish whether the Nov. 25 death was included in the public running minimum.

**Decision:** retain the Nov. 25 death in the incident ledger with `ledger_effective_at: null`. Keep its public-subtotal membership unresolved. Do not merge the incidents or add a second physical facility without site-level evidence.

Sources checked:
- [National Police, Nov. 25](https://npu.gov.ua/news/politsiia-dokumentuie-naslidky-vorozhykh-atak-po-myrnomu-naselenniu-chernihivshchyny-ie-zahyblyi).
- [Suspilne Chernihiv, Nov. 27](https://suspilne.media/chernihiv/1457979-u-likarni-pomer-odin-iz-poranenih-vnaslidok-ataki-rf-po-pilorami-u-cernigivskomu-rajoni/).

## Effect on the ledger

No source, incident, death, revision or public subtotal changed. The two open historical-inclusion questions remain the Oct. 8 Kyiv death and Nov. 25 Horodnia sawmill death.

Current totals remain 227 incident records, 578 source records, 548 documented incident deaths and a public provisional minimum of 500. The arithmetic difference remains 48.

## Next work

1. Continue manual retrieval of the three exact URLs listed in Stage 169.
2. Continue source-specificity checks for records supporting revision history.
3. Resume the facility-overlap audit, prioritizing the Horodnia woodworking enterprise/sawmill relationship.
4. Revisit the public-subtotal questions only if a dated snapshot or source-specific subtotal record resolves membership.

## Working rule

Incident identity, incident toll and historical public-subtotal membership are separate questions. Establishing the first two does not prove the third.
