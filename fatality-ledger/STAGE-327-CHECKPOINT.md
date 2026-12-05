# Stage 327 checkpoint — independent test of the 49-death bridge

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Previous checkpoint:** [Stage 326](STAGE-326-CHECKPOINT.md)  
**Workstream:** Independent public-to-ledger bridge test

## Current totals

- Public provisional minimum: **502** through Dec. 4.
- Incident ledger: **229 records, 726 sources, 551 final documented deaths**.
- Observed raw difference: **49**.
- No incident toll, public minimum or ledger total changed in this stage.

## Finding: the Nov. 12 Bilenke membership assumption is not established

Stage 200 added `UA-DON-BILENKE-2026-11-12-ATTACK` as a one-death ledger record and classified it as an established exclusion from the historical public minimum. The independent bridge test found that this classification was too certain.

The available records conflict:

1. The Kramatorsk City Military Administration reported four people killed in Kramatorsk on Nov. 12. Ukrinform's Nov. 12 report carries the city administration's four-death figure.
2. Suspilne's Nov. 12 report separately reports one woman killed in Bilenke and the later city-administration update of four deaths in Kramatorsk.
3. The regional police tally published Nov. 13 reports three deaths in Kramatorsk and one in Bilenke, four across the two settlements. Free Radio reproduces the settlement-level breakdown, and Interfax-Ukraine reports the same police figures.

The public running-minimum transition 288→292 is assigned in Stage 47 to the four-death Kramatorsk city report. The surviving records do not establish whether the Bilenke woman is already represented within that four-person public increment or is an additional fifth death. A source-specific four-person public addition exists, but the city administration and regional police disagree about its geographic allocation.

**Disposition:** reclassify the Bilenke revision from established exclusion to unresolved historical-subtotal membership. Keep the incident in the ledger and keep `ledger_effective_at: null`. The Oct. 8 Kyiv morning-death case remains formally closed as indeterminate under Stages 229 and 325. The historical-inclusion register now has one active investigation and one closed indeterminate case.

## Effect on the conditional bridge

The Stage 171 components total 49 and matched the observed 49 after Stage 200. However, those components do not include the Nov. 12 Bilenke record. The current comparison must therefore retain two conditional outcomes:

| Bilenke treatment | Conditional bridge | Observed gap | Residual |
|---|---:|---:|---:|
| Bilenke death already included in public 288→292 increment | 49 | 49 | 0 |
| Bilenke death is additional to the four public Kramatorsk deaths | 50 | 49 | −1 |

The Stage 171 component list includes the Oct. 8 Bilenke +3 and Kramatorsk evening-car +2 in its +5 cluster component. That is a separate incident group and does not resolve the Nov. 12 Bilenke question.

The raw arithmetic difference remains 551−502=49. It is not a list of 49 individually identified omissions. Do not add or subtract a death, alter the public minimum, or apply a balancing adjustment to force the conditional bridge to match.

## Files updated

- `incidents.json`: revised the Nov. 12 Bilenke revision reason and advanced its verification date to Dec. 5. Its final toll remains one and `ledger_effective_at` remains null.
- `incident-ledger.csv`: refreshed the Bilenke row's verification date.
- `HISTORICAL-INCLUSION-QUEUE.md`: added the Bilenke membership review as one active +1 case and retained the Oct. 8 Kyiv case as closed indeterminate.
- `METHOD-TO-LEDGER-RECONCILIATION.md` and `RECONCILIATION-2026-12-05.md`: documented the two conditional bridge outcomes and superseded the Stage 200 exclusion assumption.
- `method/index.html`: corrected the current 229-record / 551-death inventory and disclosed the unresolved Bilenke membership.
- `articles/changes.html`: recorded the correction and linked the checkpoint.

## Sources

- [Ukrinform, Nov. 12, citing Kramatorsk City Military Administration](https://www.ukrinform.net/rubric-ato/4184107-four-killed-six-injured-in-russian-strikes-on-kramatorsk.html).
- [Suspilne Donbas, Nov. 12, citing the regional prosecutor and Kramatorsk city administration](https://suspilne.media/donbas/1451609-cetvero-zagiblih-ta-sestero-poranenih-vnaslidok-obstriliv-kramatorska-12-listopada/).
- [Free Radio, Nov. 13, reproducing the regional police settlement-level tally](https://freeradio.com.ua/u-kramatorskii-hromadi-zahynuly-chetvero-tsyvilnykh-poraneni-shche-semero-iak-mynulo-12-lystopada-na-donechchyni-zvedennyu/).
- [Interfax-Ukraine, Nov. 13, citing National Police](https://en.interfax.com.ua/news/general/1235912-amp.html).

## Resume point

Continue the independent test of the remaining 49-death bridge components against their underlying incident and source records. Do not repeat the completed Oct. 8 review, the DTEK Odesa overlap review, or the 71-record source-date audit. Do not treat the bridge as fully reconciled until all components have been tested and any unresolved membership assumptions are explicitly retained.
