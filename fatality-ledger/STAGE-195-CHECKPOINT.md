# Stage 195 checkpoint — Sloviansk victim correction and Donetsk source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continue the one-source audit and verify source details against the actual reports. This stage uncovered and corrected a victim-description error in the Oct. 11 Sloviansk record, recovered multiple sources for the Oct. 20 Kramatorsk heating-workers fatality, and normalized the timestamp of an official Kharkiv regional report.

## 1. Sloviansk, Oct. 11 — victim description corrected

Incident: `UA-DON-SLOVIANSK-2026-10-11-ATTACK`.

The incident description previously said one woman was killed. That sex attribution was not supported by the cited Filashkin source as represented in the record and conflicts with two direct sources:

- Donetsk regional police, published Oct. 12 at 09:33, explicitly identifies the person killed in Sloviansk on Oct. 11 as a 71-year-old man and reports 10 injured: https://dn.npu.gov.ua/news/unaslidok-masovanykh-obstriliv-donechchyny-ie-zahyblyi-shche-18-liudei-zaznaly-poranen
- Suspilne Donbas reports one person killed and 10 injured. Its companion report quotes Donetsk Regional Prosecutor's Office spokeswoman Olena Rudenko identifying the victim as a 71-year-old man: https://suspilne.media/donbas/1425033-kilkist-poranenih-u-slovansku-zrostae-do-desati-odna-ludina-zaginula/

The incident description and October chronology now say a 71-year-old man was killed. The original incident date and one-death count are unchanged. Two source records were added.

## 2. Kramatorsk, Oct. 20 — three heating-network workers

Incident: `UA-DON-KRAMATORSK-2026-10-20-HEATING-WORKERS`.

Three corroborating sources were added:

- Kramatorsk City Council official website, published Oct. 20 at 12:15: https://krm.gov.ua/u-kramatorsku-vid-rosijskogo-aviaudaru-zagynuly-teplovyky/
- Donetsk regional police, published Oct. 20 at 14:52, confirming the 10:04 guided-bomb attack killed three men: https://dn.npu.gov.ua/news/troie-zahyblykh-ta-piatero-poranenykh-politsiia-dokumentuie-naslidky-udaru-po-kramatorsku
- Suspilne Donbas, Oct. 20, confirming the three heating-utility workers were killed: https://suspilne.media/amp/donbas/1432095-u-kramatorsku-vnaslidok-rosijskogo-aviaudaru-zaginuli-troe-pracivnikiv-teplopostachalnogo-pidpriemstva/

The existing Telegram source remains. The three deaths are the same event and are not additional records.

## 3. Lymanivka, Oct. 22 — exact publication time

Incident: `UA-KHA-LYMANIVKA-2026-10-22-ATTACK`.

The existing Kharkiv Regional Military Administration URL is direct and authoritative. Its page identifies publication at 09:03 on Oct. 22. The ledger's `published_at` and source notes now record that timestamp. No new source record was added.

## 4. Holosiivsky, Oct. 20 — chronology consistency

The October chronology now distinguishes the mayor's initial report of four injured at 10:18 from later reporting that the injured total in the same incident rose to seven. The fatality remains one.

## Files changed

- `fatality-ledger/incidents.json`: five corroborating sources added; Sloviansk victim description corrected; Lymanivka timestamp and verification date updated.
- `fatality-ledger/incident-ledger.csv`: regenerated from the JSON source of truth.
- `articles/critical-infrastructure-archive-2026-10.html`: Sloviansk victim description and sources corrected; Kramatorsk source links expanded; Holosiivsky casualty progression clarified.
- `articles/changes.html`: Stage 195 entry added.
- `fatality-ledger/README.md`: resume pointer advanced.

## Inventory after Stage 195

- 227 incident records.
- 591 source records.
- 548 final documented incident deaths.
- 296 revision entries: 246 dated effective dates and 50 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48.
- Facility inventory: 157 grouped entries.
- 43 one-source incidents remain.

No incident count, death total, revision count, public minimum or daily total changed.

## Validation

Before editing, the incident CSV was regenerated from the JSON and matched the committed CSV byte for byte. After changes, the CSV was regenerated with the same deterministic sorting, field order and quoting rules. Run the full duplicate-ID, URL, revision-reference and CSV-parity validation after the next batch.

## Resume point

Continue the remaining 43 one-source incidents. Prioritize Donetsk regional official reports and Telegram-only records, and verify victim identity, event date and the exact source wording before updating descriptions. Keep separate deaths from the same city and date as separate incidents only where the reports identify distinct attacks. The Oct. 11 Sloviansk fatality is one 71-year-old man, not a woman.

The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 192](STAGE-192-CHECKPOINT.md), [Stage 193](STAGE-193-CHECKPOINT.md), [Stage 194](STAGE-194-CHECKPOINT.md), [incident ledger](incidents.json), [reconciliation](RECONCILIATION-2026-12-04.md) and [October chronology archive](../articles/critical-infrastructure-archive-2026-10.html).
