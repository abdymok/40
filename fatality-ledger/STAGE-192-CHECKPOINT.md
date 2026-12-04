# Stage 192 checkpoint — Dnipropetrovsk Dec. 1 event-date correction

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Finding

The two Dnipropetrovsk fatalities entered from the regional administration's Dec. 2, 07:30 report were initially assigned the report date, Dec. 2. The event sequence began on the evening of Dec. 1.

Three sources establish the correct event date and identify the two deaths:

- The Dnipropetrovsk Regional Military Administration's Dec. 2, 07:30 post reports one person killed in Dnipro and one in Nikopol district.
- Ukrinform's Dec. 2, 08:00 report explicitly says the nearly 20 drone attacks began on the evening of Dec. 1 and confirms one death in Dnipro and one in Nikopol district: https://www.ukrinform.ua/rubric-regions/4190703-vorog-z-vecora-majze-20-raziv-atakuvav-dnipropetrovsinu-dvoe-zagiblih.html
- The National Police's Dec. 2, 12:10 report explicitly dates the Dnipro attack to Dec. 1 and says that after 21:00 an FPV drone hit a garage cooperative in Nikopol, killing a 26-year-old security guard: https://npu.gov.ua/news/dvoie-liudei-zahynuly-ie-poraneni-sered-nykh-dytyna-na-dnipropetrovshchyni-politseiski-zafiksuvaly-naslidky-voiennykh-zlochyniv-okupantiv

These are the same two deaths already recorded, not two additional fatalities.

## Corrections made

- Changed the event date on the Dnipro office-building fatality and Nikopol district fatality from Dec. 2 to Dec. 1.
- Retained the existing incident IDs as stable keys. Their Hanzha source IDs also remain unchanged because that post was published Dec. 2.
- Added the National Police and Ukrinform sources to each incident, four source records in total.
- Changed both evidence classifications from `official_only` to `official_and_media`.
- Added a date-correction revision to each incident.
- Kept each `ledger_effective_at` at Dec. 2. The public-minimum addition happened on Dec. 2 even though the attacks began on Dec. 1.
- Updated the Dec. 2 chronology report to state that the attacks began on the evening of Dec. 1 and to identify the Nikopol victim and garage-cooperative location.
- Regenerated `incident-ledger.csv`, `daily-totals.csv` and `DAILY-TOTALS.md`.

## Daily incident-ledger totals

| Incident date | Before | After |
|---|---:|---:|
| Dec. 1 | 2 records / 6 deaths | 4 records / 8 deaths |
| Dec. 2 | 11 records / 23 deaths | 9 records / 21 deaths |

The two deaths move between incident dates only. The ledger total remains 548. The public minimum remains 500. The raw difference remains 48. The public-minimum effective date for both records remains Dec. 2.

## Current inventory

- 227 incident records.
- 582 source records.
- 548 final documented deaths.
- 296 revision entries: 246 dated and 50 null. The two new null effective dates are date corrections, not new uncounted fatalities.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48.
- Facility inventory: 157 grouped entries.
- Historical-inclusion questions remain open for Kyiv, Oct. 8, and Horodnia, Nov. 25.

## Validation and resume point

The incident CSV exporter was checked for byte-for-byte parity before modification and regenerated with the same field order and quoting rules. The daily totals CSV and Markdown table were recalculated from the updated incident dates. Structural checks and the new PR head still need their final validation before merge.

Continue the individual-record source audit. Keep report date, event date and public-minimum effective date distinct. Do not add the same two Dnipropetrovsk fatalities again. The next priority remains the outstanding source-reachability review and the two historical-inclusion questions.

Related records: [Stage 189](STAGE-189-CHECKPOINT.md), [Stage 190](STAGE-190-CHECKPOINT.md), [Stage 191](STAGE-191-CHECKPOINT.md), [reconciliation](RECONCILIATION-2026-12-04.md), [daily totals](DAILY-TOTALS.md), [incident ledger](incidents.json) and [December chronology](../articles/critical-infrastructure-damage.html#2026-12-02-dnipropetrovsk-two-killed-drones).
