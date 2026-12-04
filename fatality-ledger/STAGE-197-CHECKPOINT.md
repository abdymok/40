# Stage 197 checkpoint — Donetsk Oct. 25–28 event-date reconciliation

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Finding

A comparison of the Donetsk regional police's dated daily reports with Filashkin's morning regional summaries exposed four records assigned to the date of the report rather than the date of the attacks. The same reports also clarify that the Iverske fatality belongs to Oct. 27 and was repeated in the Oct. 28 summary, not a second death.

### Four date corrections

1. **Kramatorsk:** Oct. 26 → Oct. 25. Filashkin's Oct. 26 morning update and the Donetsk regional police report published Oct. 26 at 09:48 describe the Kramatorsk death as part of the preceding day's attacks. LB.ua's Oct. 26, 12:00 report independently says the death occurred during the previous day. The event date is Oct. 25.
2. **Kramatorsk:** Oct. 27 → Oct. 26. The police report published Oct. 27 at 08:56 explicitly says that on Oct. 26 an FPV drone killed one person and injured another in Kramatorsk.
3. **Sukhanivka:** Oct. 27 → Oct. 26. The same Oct. 27 police report explicitly dates the FPV attack that killed the driver of a civilian car to Oct. 26.
4. **Novodonetske:** Oct. 28 → Oct. 27. The police report published Oct. 28 at 09:35 is a previous-day summary and records one person killed in Novodonetske on Oct. 27.

### Iverske remains Oct. 27

The Oct. 27 police report published at 08:56 says that at 02:30 that morning Russian forces struck Iverske, killing one person and injuring another. The Oct. 28 police daily report repeats one death in Iverske in its previous-day summary. It is the same Oct. 27 fatality, not an additional death. The incident date remains Oct. 27.

## Sources added

- Kramatorsk, Oct. 25: Donetsk regional police, Oct. 26 at 09:48: https://dn.npu.gov.ua/news/zahynuv-cholovik-shche-10-liudei-zaznaly-poranen-politsiia-donechchyny-dokumentuie-naslidky-rosiiskykh-atak
- Kramatorsk, Oct. 25: LB.ua, Oct. 26 at 12:00: https://lb.ua/society/2026/10/26/776148_rosiyani_vbili_poranili_10.html
- Kramatorsk, Oct. 26: Donetsk regional police, Oct. 27 at 08:56: https://dn.npu.gov.ua/news/troie-zahyblykh-i-22-poraneni-zokrema-dytyna-naslidky-rosiiskykh-obstriliv-donechchyny-za-dobu
- Sukhanivka, Oct. 26: same Donetsk regional police report, Oct. 27 at 08:56.
- Iverske, Oct. 27: same Donetsk regional police report, Oct. 27 at 08:56.
- Iverske and Novodonetske, Oct. 27: Donetsk regional police, Oct. 28 at 09:35: https://dn.npu.gov.ua/news/vnaslidok-obstriliv-donechchyny-zahynulo-dvoie-liudei-shche-troie-zaznaly-poranen

## Daily incident-ledger totals

| Date | Before | After |
|---|---:|---:|
| Oct. 25 | 2 records / 2 deaths | 3 records / 3 deaths |
| Oct. 26 | 4 records / 4 deaths | 5 records / 5 deaths |
| Oct. 27 | 3 records / 3 deaths | 2 records / 2 deaths |
| Oct. 28 | 2 records / 2 deaths | 1 record / 1 death |

These are date reallocations only. The ledger death sum remains 548.

## Files changed

- `fatality-ledger/incidents.json`: four event dates corrected, seven source records added, four revision entries added, Iverske description clarified.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md`: recalculated from corrected event dates.
- `articles/critical-infrastructure-archive-2026-10.html`: Oct. 26–28 entries clarified and linked to the police reports.
- `articles/changes.html`: Stage 197 entry added.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md` and `method/index.html`: current inventory and reconciliation notes updated.

## Inventory after Stage 197

- 227 incident records.
- 603 source records.
- 548 final documented incident deaths.
- 300 revision entries: 246 dated effective dates and 54 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48.
- Facility inventory: 157 grouped entries.
- 36 one-source incidents remain.

No incident count, fatality total, public minimum or raw arithmetic difference changed. The four event-date revisions have null `ledger_effective_at` because no public-minimum addition was made or changed by these corrections.

## Validation and resume point

The incident CSV regenerated from JSON matches the committed CSV byte for byte. The daily totals CSV also matches a fresh aggregation from the corrected JSON. Incident IDs, source IDs and revision IDs are unique; all source URLs are HTTP(S); every revision source reference resolves. Re-run the full validation after the next batch.

Continue the remaining 36 one-source incidents. Prioritize direct regional police pages and source recovery for Telegram-only entries. Keep event date, report date and reporting-window date distinct. The Kramatorsk overnight Oct. 21–22 discrepancy from Stage 196 remains open. The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 194](STAGE-194-CHECKPOINT.md), [Stage 195](STAGE-195-CHECKPOINT.md), [Stage 196](STAGE-196-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [reconciliation](RECONCILIATION-2026-12-04.md) and [October chronology archive](../articles/critical-infrastructure-archive-2026-10.html).
