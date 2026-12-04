# Stage 191 checkpoint — Horodnia official source recovery and attack separation

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continue the one-source incident audit and verify the Horodnia records without reopening the unresolved facility-identity question or changing the public fatality subtotal.

## Nov. 24 Horodnia woodworking-enterprise attack

The official National Police record `HORODNIA-2026-11-25-NPU` previously used the national-domain URL, which the reader could not retrieve. The directly accessible official Chernihiv regional police page is:

https://cn.npu.gov.ua/news/politsiia-dokumentuie-naslidky-vorozhykh-atak-po-myrnomu-naselenniu-chernihivshchyny-ie-zahyblyi

It was published Nov. 25, 2026 at 09:47. The report says a drone attack on a woodworking enterprise in Horodnia killed a 61-year-old man. The source URL and timestamp were corrected in `incidents.json`; the chronology source link now points to the regional police page and carries the 09:47 time. The incident remains one death, with its existing ledger effective date unchanged.

## Nov. 25 Horodnia sawmill attack

The separate Suspilne Chernihiv report opened directly:
https://suspilne.media/chernihiv/1457979-u-likarni-pomer-odin-iz-poranih-vnaslidok-ataki-rf-po-pilorami-u-cernigivskomu-rajoni/

It confirms that three men were injured in the Nov. 25 sawmill attack and that one of them, a Horodnia resident aged about 40, later died in hospital. This is a different attack date and a different victim from the 61-year-old man killed in the Nov. 24 woodworking-enterprise attack. The ledger correctly retains two incident records and two deaths.

The exact facility/site relationship remains unresolved. The two reports do not provide a street address or sufficiently specific site identifier to establish whether the Nov. 24 woodworking enterprise and Nov. 25 sawmill were the same facility. Keep the facility overlap candidate unresolved and do not merge facility groups on inference. This does not affect the two separate fatality records.

## Additional one-source checks

- Dovzhyk, Nov. 25 — Kharkiv Regional Military Administration's Nov. 26 report directly confirms two people killed on the road near Dovzhyk.
- Sloviansk, Nov. 26 — the one-source Ukrinform article is identified in search-indexed text as reporting a 37-year-old man killed and another injured in a two-bomb strike. The direct reader did not open.
- Krasnopillia community, Nov. 27 — the exact National Police URL is confirmed, but the reader did not open it.
- Kramatorsk, Nov. 29 — the exact National Police page opened; it reports a woman killed by an FPV drone at a shop. The source supports the incident record.
- The Nov. 25 sawmill report and Nov. 24 woodworking-enterprise report are distinct events and victims. Their potential site overlap is a facility-inventory question, not a casualty deduplication question.

## Inventory and integrity

- 227 incident records.
- 578 source records.
- 548 final documented incident deaths.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48, not a list of 48 identified omissions.
- 294 revision entries: 246 dated and 48 null.
- Facility inventory: 157 grouped entries.
- No incident count, fatality total, public minimum, revision count or source-record count changed.

The CSV was regenerated deterministically from `incidents.json`. The direct source correction did not change the source inventory.

## Resume point

Continue the remaining individual-record source audit, with priority on the 49 one-source incidents and any source URLs that have not yet been checked at the individual-record level. Preserve the distinction between direct page retrieval, search-indexed confirmation and reader limitation. Keep the Oct. 8 Kyiv and Nov. 25 Horodnia historical-inclusion questions separate from source reachability. Do not merge the two Horodnia fatality incidents or facility groups without evidence.

Related records: [Stage 188](STAGE-188-CHECKPOINT.md), [Stage 189](STAGE-189-CHECKPOINT.md), [Stage 190](STAGE-190-CHECKPOINT.md), [Stage 185](STAGE-185-CHECKPOINT.md), [Stage 186](STAGE-186-CHECKPOINT.md), [Stage 187](STAGE-187-CHECKPOINT.md), [incident ledger](incidents.json), [reconciliation](RECONCILIATION-2026-12-04.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html#2026-11-24-horodnia-woodworking-plant-kills-man).
