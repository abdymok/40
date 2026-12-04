# Stage 217 checkpoint — Horodnia woodworking-enterprise fatality, Nov. 24 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident
Record: `UA-CHE-HORODNIA-2026-11-24-WOODWORKING-ENTERPRISE`.

A Russian drone attack on a woodworking enterprise in Horodnia on Nov. 24 caused a large fire and killed a 61-year-old man. The Nov. 25 Chernihiv regional police statement is now paired with CHE.CN.UA's report, which cites regional administration head Viacheslav Chaus and independently confirms the date, location and one fatality.

## Source recovered
**CHE.CN.UA, Nov. 25:** https://che.cn.ua/index.php/viyna/item/rosiiany-vdaryly-po-derevoobrobnomu-pidpryiemstvu-v-horodni-zahynuv-cholovik/. The report states that Russian forces struck the woodworking enterprise on Nov. 24, causing a fire and killing one man. It quotes Chaus: the attack occurred in the afternoon and there was one fatality.

The existing National Police report identifies the victim as a 61-year-old man. The two sources refer to the same incident.

## Files changed
- `fatality-ledger/incidents.json`: added CHE.CN.UA as a second source and changed evidence classification to official-and-media.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/changes.html`: added this checkpoint. The chronology archive already cited CHE.CN.UA, so no archive edit was necessary.
- `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized the source inventory.

## Inventory after Stage 217
- 228 incident records.
- 671 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 7 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Resume point
Continue the remaining 7 one-source incidents. The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia sawmill, Nov. 25.

Related records: [Stage 216](STAGE-216-CHECKPOINT.md), [incident ledger](incidents.json), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
