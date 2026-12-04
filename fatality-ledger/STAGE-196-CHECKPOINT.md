# Stage 196 checkpoint — Donetsk Oct. 21–22 source recovery and date discrepancy

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continue the one-source audit of Donetsk incidents and preserve a newly identified date-framing conflict without forcing a correction.

## 1. Druzhkivka, Oct. 21 — FPV fatality

Incident: `UA-DON-DRUZHKIVKA-2026-10-21-FPV-STRIKE`.

The event-specific Donetsk regional police report published Oct. 22 at 09:40 says a Russian FPV drone killed one person in Druzhkivka. The canonical regional police URL is now used:
https://dn.npu.gov.ua/news/dvi-liudyny-zahynuly-sered-9-poranenykh-dity-politsiia-donechchyny-dokumentuie-naslidky-rosiiskykh-atak

Three corroborating sources were added:

- ZMINA, Oct. 22, says at least one civilian was killed in Druzhkivka on Oct. 21 by an FPV drone attack on a man: https://zmina.info/news/rosijski-obstrily-21-zhovtnya-shhonajmenshe-12-zagyblyh-i-ponad-40-postrazhdalyh-v-ukrayini-sered-nyh-dity/
- Interfax-Ukraine, Oct. 22 at 11:00, reports Filashkin's Oct. 21 regional toll of two deaths, one in Druzhkivka and one in Kramatorsk: https://interfax.com.ua/news/general/1224340-amp.html
- Donetsk Regional Military Administration, Oct. 22 at 10:10, records one death in Druzhkivka in its morning operational summary: https://dn.gov.ua/news/operatyvna-sytuatsiia-po-oblasti-stanom-na-ranok-22-zhovtnia

The one-death count and Oct. 21 incident date remain unchanged.

## 2. Kramatorsk, overnight into Oct. 22 — date discrepancy retained

Incident: `UA-DON-KRAMATORSK-2026-10-22-PRIVATE-SECTOR-STRIKE`.

The event-specific Donetsk regional police report published Oct. 22 at 09:40 says one person was killed "tonight" in the private sector of Kramatorsk. Its canonical regional URL is now used:
https://dn.npu.gov.ua/news/dvi-liudyny-zahynuly-sered-9-poranenykh-dity-politsiia-donechchyny-dokumentuie-naslidky-rosiiskykh-atak

Two corroborating regional summaries were added:

- Donetsk Regional Military Administration, Oct. 22 at 10:10, records one person killed in Kramatorsk in the preceding reporting period: https://dn.gov.ua/news/operatyvna-sytuatsiia-po-oblasti-stanom-na-ranok-22-zhovtnia
- Interfax-Ukraine, Oct. 22 at 11:00, reports one Kramatorsk death in Filashkin's Oct. 21 daily toll: https://interfax.com.ua/news/general/1224340-amp.html

**Do not change the incident date yet.** The event-specific police report's "tonight" wording in its Oct. 22 morning publication points to the night into Oct. 22. The regional daily tally and Interfax group the Kramatorsk death under Oct. 21. These may be different reporting cutoffs for the same fatality, but the sources do not resolve the exact event time. Keep the incident as Oct. 22 provisionally and preserve the discrepancy in source notes until a time-specific primary source or additional evidence resolves it. Do not create a second death or duplicate the fatality.

## Files changed

- `fatality-ledger/incidents.json`: five corroborating source records added; two NPU URLs changed to the canonical Donetsk regional portal; both records verified Dec. 4.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/changes.html`: Stage 196 entry added.
- `fatality-ledger/README.md`: resume pointer advanced.
- `fatality-ledger/STAGE-195-CHECKPOINT.md`: corrected a typo in the Suspilne URL.

## Inventory after Stage 196

- 227 incident records.
- 596 source records.
- 548 final documented incident deaths.
- 296 revision entries: 246 dated effective dates and 50 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48.
- Facility inventory: 157 grouped entries.
- 41 one-source incidents remain.

No incident count, death total, revision count, public minimum or daily total changed.

## Validation

Before editing, the incident CSV was regenerated from JSON and matched the committed CSV byte for byte. After editing, it was regenerated with deterministic sorting, field order and quoting. Re-run full ID uniqueness, URL, revision-reference and CSV-parity checks after the next batch.

## Resume point

Continue the remaining 42 one-source incidents, prioritizing official regional pages and direct primary reports. Keep event date, report date and reporting-window date separate. The Kramatorsk Oct. 21–22 date discrepancy remains open and must not be resolved by assumption. The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 193](STAGE-193-CHECKPOINT.md), [Stage 194](STAGE-194-CHECKPOINT.md), [Stage 195](STAGE-195-CHECKPOINT.md), [incident ledger](incidents.json), [reconciliation](RECONCILIATION-2026-12-04.md) and [October chronology archive](../articles/critical-infrastructure-archive-2026-10.html).
