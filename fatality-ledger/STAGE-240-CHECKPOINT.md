# Stage 240 checkpoint — Dnipro railway-station casualty-source correction

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 239](STAGE-239-CHECKPOINT.md)

## Finding

The Interfax URL attached to the Oct. 29 13→14 death revision was not the exact casualty-update report. It opened a separate Oct. 30 day-of-mourning article, which quoted the figure of 14 deaths but did not carry the original update.

The correct Interfax article is [“Death toll from strike on Dnipro rises to 14 – official”](https://en.interfax.com.ua/news/general/1228066.html), published Oct. 29 at 13:55. It directly quotes Dnipropetrovsk Regional Military Administration head Oleksandr Hanzha. Ukrinform independently reported the same update at 14:16.

## The 15th death

The original official source was recovered through the link in Ukrainska Pravda's Oct. 30 report:
- [Oleksandr Hanzha, official Telegram post 32950](https://t.me/dnipropetrovskaODA/32950), 05:17 Oct. 30: a 40-year-old man wounded in the Oct. 29 station attack died in hospital, raising the toll to 15.
- [Ukrinform](https://www.ukrinform.ua/rubric-regions/4179589-u-dnipri-kilkist-zagiblih-cerez-udar-rf-po-zaliznicnomu-vokzalu-zrosla-do-15.html), 07:34, confirms the increase to 15.
- [Ukrainska Pravda](https://www.pravda.com.ua/eng/news/2026/10/30/8060394/), 09:35, independently reports the same hospital death.

## Corrections made

- Replaced the mismatched Interfax URL with the exact 13:55 Oct. 29 casualty-update article.
- Corrected its publication timestamp from an erroneous midnight placeholder to 13:55 Kyiv time.
- Added Ukrinform's 14:16 report as corroboration of the 14-death update.
- Added Hanzha's original Telegram post for the 15th death.
- Corrected the existing Ukrinform 15-death source timestamp to 07:34.
- Added Ukrainska Pravda's 09:35 corroboration.
- Updated revision timestamps and source references without changing historical effective dates.
- Updated the Oct. 29 and Oct. 30 chronology entries and source links.
- Regenerated `incident-ledger.csv`.
- Updated the README, reconciliation and dated change log.

The revision sequence remains 13→14→15. The Oct. 29 and Oct. 30 historical inclusion dates remain unchanged. No incident toll, public minimum, daily total or facility count changed.

## Inventory after Stage 240

- 228 incident records.
- 696 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Validation

The CSV was regenerated using the repository exporter's exact field order, sort order, quoting rules and line endings. Re-run the ledger schema validator, duplicate-ID and revision-reference checks, CSV parity, daily-total parity and chronology checks on the new main-branch head.

## Resume point

Continue the high-impact revision-bearing source audit. Prioritize records with count changes whose exact original updates are not yet linked, then verify the source-to-incident match and historical inclusion decision separately. Do not revisit the Dnipro station source correction unless new contradictory evidence appears.
