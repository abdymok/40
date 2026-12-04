# Stage 193 checkpoint — regional police source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continue the individual-record audit of one-source incidents. Recover canonical regional police pages where the national NPU URL was reader-limited, and record the exact publication timestamps from the regional portals.

## Four official source URLs recovered

1. **Marhanets community, Nov. 10** — the Dnipropetrovsk regional police page is now:
   https://dp.npu.gov.ua/news/chotyry-liudyny-zahynuly-vnaslidok-vorozhykh-udariv-poshkodzheno-infrastrukturu-politsiia-fiksuie-naslidky-rosiiskykh-atak-po-dnipropetrovshchyni
   Published Nov. 11 at 10:23. It confirms a 43-year-old man died in hospital after a drone-dropped munition struck a private home in a village in Marhanets community on Nov. 10.

2. **Stepaniivka, Nov. 21** — the Donetsk regional police page is now:
   https://dn.npu.gov.ua/news/shchonaimenshe-dvi-liudyny-zahynuly-shche-piatero-zaznaly-poranen-unaslidok-obstriliv-donechchyny
   Published Nov. 23 at 09:47. It explicitly attributes one civilian death to Stepaniivka on Nov. 21.

3. **Krasnopillia community, Nov. 27** — the Sumy regional police page is now:
   https://su.npu.gov.ua/news/odna-liudyna-zahynula-shche-odna-poranena-politsiia-dokumentuie-naslidky-vorozhykh-obstriliv-sumshchyny
   Published Nov. 30 at 06:48. It confirms a 62-year-old woman was killed in an airstrike on a residential area in Krasnopillia community on Nov. 27.

4. **Kramatorsk, Nov. 29** — the Donetsk regional police page is now:
   https://dn.npu.gov.ua/news/zahynula-zhinka-dvoie-liudei-zaznaly-poranen-na-donechchyni-vnaslidok-rosiiskoi-ahresii
   Published Nov. 30 at 09:53. It confirms an FPV drone struck a shop in Kramatorsk on Nov. 29, killing a woman.

The four ledger source records now use these regional URLs, exact publication timestamps and Dec. 4 verification dates. The Nov. 11 Marhanets and Nov. 23 Stepaniivka chronology source links were updated to the regional police portals. No source record was added or removed.

## Additional verification: Chernihiv region, Nov. 19

The Interfax-Ukraine report was opened directly:
https://en.interfax.com.ua/news/general/1239083-amp.html

At 11:46 on Nov. 19, it explicitly reports one person killed in Chernihiv region, while identifying attacks on substations in Zhytomyr, Chernihiv and Mykolaiv regions. It does not identify the victim's settlement or facility. The ledger's region-level record is supported; no more specific location is assigned. Its verification date and notes were updated.

## Inventory and integrity

- 227 incident records.
- 582 source records.
- 548 final documented incident deaths.
- 296 revision entries: 246 dated effective dates and 50 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48.
- Facility inventory: 157 grouped entries.
- No incident count, fatality total, public minimum, daily total or source-record count changed.

The incident CSV was regenerated deterministically from `incidents.json`. Source URLs remain unique within each incident and all revision source references remain valid.

## Resume point

Continue the individual-record audit of the remaining one-source incidents, prioritizing Telegram-only records and reports whose content may not identify the settlement or exact event. Keep direct publisher retrieval distinct from indexed confirmation and reader limitation. The two historical-inclusion questions (Kyiv, Oct. 8, and Horodnia, Nov. 25) remain separate.

Related records: [Stage 190](STAGE-190-CHECKPOINT.md), [Stage 191](STAGE-191-CHECKPOINT.md), [Stage 192](STAGE-192-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [reconciliation](RECONCILIATION-2026-12-04.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
