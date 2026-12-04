# Stage 198 checkpoint — regional police corroboration and open Sloviansk candidate

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Completed source work

### Nov. 13 — Yasna Polyana

Incident: `UA-DON-YASNA-POLYANA-2026-11-13-ATTACK`.

Added the Donetsk regional police's official report published Nov. 14 at 09:43. It says an FPV drone killed one person in Yasna Polyana during the previous day, Nov. 13:
https://dn.npu.gov.ua/news/zahynula-liudyna-politsiia-donechchyny-zadokumentuvala-naslidky-rosiiskykh-obstriliv

### Nov. 16 — Dnipro road strike

Incident: `UA-DNE-DNIPRO-2026-11-16-MORNING-ROAD-STRIKE`.

Added the Dnipropetrovsk regional police report published Nov. 16 at 11:12. It confirms that a 32-year-old woman was killed when a drone struck a road in Dnipro that morning and set cars on fire:
https://dp.npu.gov.ua/news/vnaslidok-vluchannia-udarnoho-bezpilotnyka-po-avtodorozi-u-dnipri-zahynula-zhinka-ie-postrazhdali-politsiia-dokumentuie-naslidky-vorozhoi-ataky

The ledger already contains the separate, unidentified second death in the regional administration's Nov. 16 citywide total. The new police report corroborates the known road-strike fatality; it does not add another death.

### Nov. 5 — Kramatorsk civilian car

Incident: `UA-DON-KRAMATORSK-2026-11-05-FPV-CIVILIAN-CAR`.

Added Free Radio's report published Nov. 5 at 19:02. It independently confirms that an FPV drone struck a civilian car at 11:45, killing a man and damaging the car and an apartment building. It cites the Donetsk Regional Prosecutor's Office spokeswoman:
https://freeradio.com.ua/rosiiany-atakuvaly-tsyvilnu-avtivku-v-kramatorsku-5-lystopada-ie-zahyblyi/

### Nov. 2 — Donetsk regional police URLs

Replaced four national NPU URLs with the canonical Donetsk regional police page for the same Nov. 2 incident roundup. The four records remain separate incident records: Bilenke, Druzhkivka, Kramatorsk and Sloviansk. This is URL canonicalization, not four new source records.

## Open candidate — Sloviansk taxi driver

The Donetsk regional police published an evacuation report on Nov. 26 at 15:22:
https://dn.npu.gov.ua/news/dytyna-sama-poprosyla-pro-poriatunok-bili-ianholy-evakuiuvaly-zi-slovianska-divchynu-ta-malomobilnykh-liudei

At the end of the report, police say three Russian UAVs struck a taxi in Sloviansk during a series of evacuation trips and the driver was killed. The same text appears on the Interior Ministry and Donetsk Regional Military Administration portals. The report does not specify when the taxi strike occurred.

This appears distinct from the already recorded Nov. 26 morning FAB-250 attack in Sloviansk, which killed a 37-year-old man. The police report describes a taxi hit by three UAVs, not the two aerial bombs. However, without the taxi strike's event date and a check against the Sloviansk community's daily casualty totals, it must remain an unallocated candidate. **Do not add a second Nov. 26 incident or change the death total yet.** Determine whether the taxi fatality occurred on Nov. 24, 25 or 26 and whether it was already included in a public daily total.

## Horodnia distinction preserved

The Chernihiv regional police report published Nov. 25 at 09:47 records the 61-year-old man killed in the Nov. 24 attack on a woodworking enterprise. It is not the separate Nov. 25 sawmill attack in which one of three injured men later died in hospital. The two incident records remain separate.

## Files changed

- `fatality-ledger/incidents.json`: three corroborating source records added; four Nov. 2 NPU URLs canonicalized; verification dates advanced.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: Nov. 5 and Nov. 16 source lists expanded.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md` and `method/index.html`: current source inventory updated.
- `articles/changes.html`: Stage 198 entry added.

## Inventory after Stage 198

- 227 incident records.
- 606 source records.
- 548 final documented incident deaths.
- 300 revision entries: 246 dated effective dates and 54 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48.
- Facility inventory: 157 grouped entries.
- 33 one-source incidents remain.

No incident date, death count, public minimum, revision count or daily total changed. The taxi-driver report remains an unallocated candidate and is not included in the 548 ledger deaths.

## Validation and resume point

The incident CSV was regenerated from the JSON source of truth. Re-run byte-for-byte CSV parity, daily-total parity, duplicate ID checks, URL checks and revision-reference checks after the next batch.

Continue the remaining 33 one-source incidents. First priority: resolve the Sloviansk taxi-driver fatality's event date and determine whether it is already represented in the public minimum. Then continue recovering direct regional police and prosecutor sources for the remaining one-source records. Keep report date, event date and reporting-window date distinct.

Open historical-inclusion questions remain Kyiv, Oct. 8, and Horodnia, Nov. 25. The Kramatorsk overnight Oct. 21–22 date discrepancy from Stage 196 also remains open.

Related records: [Stage 195](STAGE-195-CHECKPOINT.md), [Stage 196](STAGE-196-CHECKPOINT.md), [Stage 197](STAGE-197-CHECKPOINT.md), [incident ledger](incidents.json), [reconciliation](RECONCILIATION-2026-12-04.md), [daily totals](DAILY-TOTALS.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
