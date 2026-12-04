# Stage 203 checkpoint — Kherson delayed death and Dnipro district source corroboration

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continue the single-source audit. This stage strengthens the record of a delayed death in Kherson and corroborates the Oct. 31 Dnipro district death. No incident or death is added.

## 1. Kherson, Oct. 6 — doctor Yuriy Zimin died Nov. 16

Incident: `UA-KHE-KHERSON-2026-10-06-DOCTOR-ZIMIN-DRONE-CAR`.

The existing Suspilne Kherson report identifies the doctor and confirms that he died in hospital on Nov. 16 from injuries sustained in the Oct. 6 drone attack on a car. Two reports were added:

- Most, Nov. 17 at 10:06: https://most.ks.ua/news/url/pomer-hersonskij-likar-jurij-zimin-jakogo-poraniv-rosijskij-dron/
- Intent, Nov. 17 at 10:51: https://intent.press/news/war/2026/likar-z-khersona-potrapiv-pid-udar-rf-ta-pomer-vid-tiazhkikh-travm/

Both attribute the death and biographical details to the Kherson Regional Health Department. The reports corroborate the identity, death date and original Oct. 6 incident. The existing Suspilne publication field and revision `recorded_at` were normalized from a false midnight timestamp to date-only because the article page identifies Nov. 17 but does not expose an exact publication time. The death remains assigned to Oct. 6, with the existing public-minimum effective date Nov. 18.

## 2. Dnipro district, Oct. 31 — overnight fatality

Incident: `UA-DNE-DNIPRO-DISTRICT-2026-10-31-OVERNIGHT-ATTACK`.

Three sources were added to the existing Ukrinform report:

- Direct Dnipropetrovsk Regional Military Administration post, Oct. 31, 07:30 update: https://t.me/dnipropetrovskaODA/32971
- Suspilne Dnipro, Oct. 31: https://suspilne.media/amp/dnipro/1441465-rosijski-vijska-atakuvali-pat-rajoniv-dnipropetrovsini-zaginula-ludina-dvoe-poraneni/
- Dnipropetrovsk regional police, Oct. 31 at 12:26: https://dp.npu.gov.ua/news/politsiia-dnipropetrovshchyny-dokumentuie-naslidky-vorozhykh-atak-zahynuly-dvi-liudyny-ie-poraneni

The OVA and Suspilne accounts explicitly state that one person was killed in the Dnipro district during the overnight attacks on Oct. 31. The police report independently confirms one death in the same three communities, but its broader retrospective text also describes attacks on Dnipro on Oct. 29–30 and does not isolate the fatal strike's exact time. The incident date remains Oct. 31 on the basis of the contemporaneous OVA and Suspilne reports. The settlement remains unspecified; do not infer which of Slobozhanske, Petrykivka or Tsarychanka was the fatality location.

## Files changed

- `fatality-ledger/incidents.json`: five sources added across two existing incidents; Zimin source publication and revision timestamps normalized to date-only; verification dates advanced.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-10.html`: expanded the Zimin death source list.
- `articles/changes.html`: Stage 203 entry added.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md` and `method/index.html`: current source inventory updated; resume pointer advanced.

## Inventory after Stage 203

- 228 incident records.
- 626 source records.
- 549 final documented incident deaths.
- 301 revision entries: 246 dated and 55 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 24 one-source incidents remain.

No incident date, death count, revision count, public minimum, daily total or facility total changed.

## Validation

Before editing, the incident CSV regenerated from JSON matched the committed CSV byte for byte. The daily totals CSV is unchanged because no incident dates or death counts changed. Re-run both CSV parity checks, duplicate-ID checks, URL checks and revision-reference checks after the next batch.

## Resume point

Continue the remaining 24 one-source incidents. Prioritize records whose single source is a regional roundup, official social post or relay copy. Recover direct publisher links and independent corroboration without inferring an unnamed settlement. The Sloviansk taxi-driver candidate remains unallocated; see [Stage 201](STAGE-201-CHECKPOINT.md). The two historical-inclusion questions remain Kyiv, Oct. 8, and Horodnia, Nov. 25. The Kramatorsk overnight Oct. 21–22 event-date discrepancy remains open.

Related records: [Stage 201](STAGE-201-CHECKPOINT.md), [Stage 202](STAGE-202-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [reconciliation](RECONCILIATION-2026-12-04.md) and [October chronology archive](../articles/critical-infrastructure-archive-2026-10.html).
