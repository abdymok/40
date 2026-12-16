# Stage 374 checkpoint — Richky second fatality

Date: Dec. 16, 2026  
Branch: `sumy-richky-fatality-correction-2026-12-16`  
Base: `main` at `de100c771f2a48015c0d2cd398b68cf026258f0f`

## Evidence and incident treatment

- Hryhorov's Dec. 14, 23:29 post reported that a Russian drone struck a private house in Richky community, Sumy district. A 51-year-old man was found dead during the response. [Original official post](https://t.me/hryhorov_oleg/3790).
- Interfax-Ukraine reported on Dec. 15 at 21:06, citing Sumy Regional Military Administration head Oleh Hryhorov, that the man's daughter had died in hospital. [Interfax-Ukraine report](https://en.interfax.com.ua/news/general/1252747.html).
- This is a later death from the same Dec. 14 incident. The existing record is revised from one death to two. The incident date and chronology placement remain Dec. 14. No separate Dec. 15 incident is created.
- Injury information is not added to the chronology or fatality count.

## Accounting after revision

- Incident records: **266** (unchanged)
- Documented deaths: **632** (from 631)
- Source records: **805** (from 804)
- Revisions: **347** (from 346)
- Provisional public civilian minimum: **≥582** (from ≥581 through Dec. 16)
- Raw ledger-minus-public difference: **50 (632 − 582)**

The additional death is counted once. The incident-date distribution changes on Dec. 14 from **5 records / 5 deaths** to **5 records / 6 deaths**. Dec. 15 is unchanged.

## Files updated

- `fatality-ledger/incidents.json`: revised the Richky incident to two deaths, added the Interfax-Ukraine confirmation as a source and appended revision 002.
- `fatality-ledger/incident-ledger.csv`: regenerated from canonical JSON.
- `fatality-ledger/DAILY-TOTALS.md`: Dec. 14 and grand totals updated.
- `fatality-ledger/README.md` and `RESUME-HERE.md`: current inventory and handover updated.
- `articles/critical-infrastructure-damage.html`: existing Richky chronology entry updated, public minimum raised to ≥582, and update note amended.
- `method/index.html`: fatality reconciliation, ledger totals and audit trail updated.
- `articles/changes.html`: correction recorded in the current reconciliation list and full dated change log.

## Validation

- Canonical JSON structure, source identifiers, allowed source types/support fields, revision sequence and totals checked before commit.
- CSV regenerated with the repository export schema and compared against the unchanged baseline before applying the revision.
- Chronology anchor retained to preserve existing fragment links.
- Repository validators and GitHub Actions remain the final automated checks after the branch is pushed.

