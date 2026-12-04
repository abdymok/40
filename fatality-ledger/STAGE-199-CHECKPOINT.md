# Stage 199 checkpoint — Nov. 26–30 corroborating-source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Completed source work

### Nov. 26 — Sloviansk FAB-250 fatality

Incident: `UA-DON-SLOVIANSK-2026-11-26-FAB-250-STRIKE`.

Added Suspilne Donbas reporting:
https://suspilne.media/donbas/1457740-vijska-rf-skinuli-aviabombi-na-slovansk-zaginuv-colovik/

The report confirms that two FAB-250 bombs struck Sloviansk at about 07:00 on Nov. 26, killing a 37-year-old man and injuring another. It also records a repeat strike about 10 minutes later that injured a 47-year-old woman. The existing one-death incident count is unchanged.

### Nov. 27 — Krasnopillia community fatality

Incident: `UA-SUM-KRASNOPILLIA-2026-11-27-GUIDED-BOMB-RESIDENTIAL`.

Added Suspilne Sumy reporting published Nov. 30:
https://suspilne.media/sumy/1459125-zaginula-zinka-dvoe-ludej-travmovani-naslidki-rosijskih-obstriliv-sumsini/

It confirms that a 62-year-old woman was killed by an airstrike on a residential area in Krasnopillia community on Nov. 27.

### Nov. 29 — Kramatorsk shop FPV fatality

Incident: `UA-DON-KRAMATORSK-2026-11-29-SHOP-FPV-STRIKE`.

Added Interfax-Ukraine, published Nov. 30 at 10:34:
https://interfax.com.ua/news/general/1244299.html

The report cites the National Police press service and confirms that an FPV drone struck a shop in Kramatorsk on Nov. 29, killing a woman.

## Files changed

- `fatality-ledger/incidents.json`: three corroborating source records added; verification dates advanced.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: added Suspilne link to the Nov. 26 Sloviansk entry.
- `fatality-ledger/README.md`: inventory and resume pointer advanced.
- `fatality-ledger/RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md` and `method/index.html`: current source inventory updated.
- `articles/changes.html`: Stage 199 entry added.

## Inventory after Stage 199

- 227 incident records.
- 609 source records.
- 548 final documented incident deaths.
- 300 revision entries: 246 dated effective dates and 54 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48.
- Facility inventory: 157 grouped entries.
- 30 one-source incidents remain.

No incident date, death count, public minimum, revision count or daily total changed.

## Open candidate carried forward

The Donetsk regional police's Nov. 26 evacuation report says three Russian UAVs struck a taxi in Sloviansk during a series of evacuation trips and the driver was killed. The report does not specify the event date. This appears distinct from the Nov. 26 morning FAB-250 attack already recorded, but the taxi incident must not be assigned a date or counted until its event date and overlap with the public casualty totals are established. See [Stage 198](STAGE-198-CHECKPOINT.md) and the open-candidate section in [reconciliation](RECONCILIATION-2026-12-04.md).

## Validation and resume point

The incident CSV was regenerated from the JSON source of truth. Re-run byte-for-byte CSV parity, daily-total parity, duplicate ID checks, URL checks and revision-reference checks after the next batch.

Continue the remaining 30 one-source incidents. Prioritize direct official sources and independent corroboration. First resolve the Sloviansk taxi-driver candidate, then continue the remaining regional records. Keep report date, event date and reporting-window date distinct.

Other open questions remain Kyiv, Oct. 8, and Horodnia, Nov. 25 historical inclusion, plus the Kramatorsk overnight Oct. 21–22 date discrepancy from Stage 196.

Related records: [Stage 196](STAGE-196-CHECKPOINT.md), [Stage 197](STAGE-197-CHECKPOINT.md), [Stage 198](STAGE-198-CHECKPOINT.md), [incident ledger](incidents.json), [reconciliation](RECONCILIATION-2026-12-04.md), [daily totals](DAILY-TOTALS.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
