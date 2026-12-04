# Stage 204 checkpoint — Donetsk event-date correction: Shabelkivka and Yasnohirka

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Finding

Two incident records were incorrectly dated Nov. 16. The available official and contemporaneous sources establish Nov. 17 as the event date.

### Shabelkivka

Record: `UA-DON-SHABELKIVKA-2026-11-16-ATTACK`.

The Donetsk regional police report, published Nov. 18 at 09:32, says an FPV drone killed a man on the doorstep of a private house in Shabelkivka. The report is explicitly a summary of the previous day. Ukrinform's Nov. 18 report at 08:20 identifies the event date as Nov. 17 and says the death occurred in Shabelkivka, in Kramatorsk community.

### Yasnohirka

Record: `UA-DON-YASNOHIRKA-2026-11-16-ATTACK`.

The same Donetsk regional police report says Russian forces dropped two FAB-250 bombs on Yasnohirka, killing one person and destroying six private houses. Ukrinform explicitly dates the death to Nov. 17 and identifies the settlement as Yasnohirka, in Kramatorsk community.

### Source chain recovered

- Donetsk regional police, Nov. 18 at 09:32: https://dn.npu.gov.ua/news/obstrily-zabraly-zhyttia-chotyrokh-liudei-na-donechchyni
- Ukrinform, Nov. 18 at 08:20, explicitly dates the deaths to Nov. 17 and identifies both settlements: https://www.ukrinform.ua/rubric-regions/4185846-rosiani-minuloi-dobi-vbili-cotiroh-ziteliv-doneccini.html
- Direct Facebook post by Donetsk Regional Military Administration head Vadym Filashkin, linked by Ukrinform: https://www.facebook.com/vadym.filashkin/posts/pfbid0irdYDdTro1gS3CD81GeNe7G29Nk6AgSzpiiyhsycb3sFui5mTfHAR3LAUgveyc6Ql

The previous Censor.NET URL was a relay of the National Police report. Both records now point to the canonical Donetsk regional police page. Ukrinform and Filashkin's direct post were added as corroboration.

## Corrections made

For each incident:
- `incident_date` changed from `2026-11-16` to `2026-11-17`.
- Incident description updated to the corrected date and specific attack.
- The canonical NPU URL and exact publication time were added to the existing official source record.
- Ukrinform and Filashkin Facebook source records were added.
- Evidence classification changed from `official_only` to `official_and_media`.
- A date-correction revision was added with `ledger_effective_at: null`. The public-minimum addition remains effective Nov. 18.

The incident IDs retain their original stable identifiers. No death was added or removed. The public running minimum remains 500.

## Daily totals

Two incident records and two deaths move from Nov. 16 to Nov. 17. The overall ledger remains 228 incident records and 549 documented deaths. The date-specific rows in `daily-totals.csv` and `DAILY-TOTALS.md` were regenerated.

## Files changed

- `fatality-ledger/incidents.json`: two event dates corrected, four source records added (Ukrinform and Filashkin post for each record), two date-correction revisions added.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md`: Nov. 16/17 daily rows corrected.
- `articles/critical-infrastructure-archive-2026-11.html`: source line updated to canonical regional police, Ukrinform and Filashkin.
- `articles/changes.html`: Stage 204 entry added.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md` and `method/index.html`: current totals and resume pointer updated.

## Inventory after Stage 204

- 228 incident records.
- 630 source records.
- 549 final documented incident deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 22 one-source incidents remain.

No incident count, death count, public minimum or facility count changed.

## Validation

The incident CSV was regenerated from JSON. The daily totals CSV and Markdown table were regenerated from the corrected incident dates. Run full CSV parity, duplicate-ID, URL and revision-reference validation after the next batch.

## Resume point

Continue the remaining 22 one-source incidents. Prioritize direct official links, independent reporting and exact event dates. Keep the Sloviansk taxi-driver candidate unallocated pending date and overlap resolution; see [Stage 201](STAGE-201-CHECKPOINT.md). The two historical-inclusion questions remain Kyiv, Oct. 8, and Horodnia, Nov. 25. The Kramatorsk overnight Oct. 21–22 event-date discrepancy remains open.

Related records: [Stage 201](STAGE-201-CHECKPOINT.md), [Stage 202](STAGE-202-CHECKPOINT.md), [Stage 203](STAGE-203-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [reconciliation](RECONCILIATION-2026-12-04.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
