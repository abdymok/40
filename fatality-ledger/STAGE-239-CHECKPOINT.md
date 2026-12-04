# Stage 239 checkpoint — Pryluky Oct. 7 revision-sequence and source audit

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 238](STAGE-238-CHECKPOINT.md)

## Finding

The incident description for `UA-CHN-PRYLUKY-2026-10-07-RESIDENTIAL-MISSILE-STRIKE` listed a reported toll progression of 14, 16, 18, 19, 20 and 22. Its revision history, however, jumped from 16 directly to 20. This was a documentation gap, not a death-count error.

## Reconstructed sequence

| Reported toll | Source and time | Finding |
|---:|---|---|
| 14 | Chernihiv Regional Military Administration head Viacheslav Chaus, Oct. 7 | Existing official post |
| 16 | Hromadske, 16:47, Oct. 7 | Existing source |
| 18 | State Emergency Service, via Interfax, 17:23, Oct. 7 | Newly added source and revision |
| 19 | Chernihiv Regional Police, via Interfax, 19:38, Oct. 7 (figure as of 18:30) | Newly added source and revision |
| 20 | Ukrainska Pravda, 21:55, Oct. 7, reporting the Interior Minister's update | Existing source |
| 22 | State Emergency Service, morning of Oct. 8 | Existing Ukrainska Pravda source, now corroborated by additional sources |

The 18-death Interfax report says the State Emergency Service raised the toll from 16 to 18, including four children. The 19-death Interfax report says regional police reported 19 deaths as of 18:30, including five children. The 20-death report follows later that evening.

## Final-toll corroboration added

- [Suspilne Chernihiv](https://suspilne.media/chernihiv/1422061-u-prilukah-zrosla-kilkist-zagiblih-vnaslidok-rosijskoi-raketnoi-ataki/) reports 22 killed by the morning of Oct. 8, citing the State Emergency Service, regional prosecutor's office and police.
- [Official website of the President of Ukraine](https://president.gov.ua/en/news/u-prilukah-prezident-razom-iz-ministrom-zakordonnih-sprav-ve-106789), Oct. 8 at 17:39, independently confirms 22 deaths, including five children.
- [UN Human Rights Monitoring Mission in Ukraine, October 2026 update](https://ukraine.ohchr.org/sites/default/files/2026-11/Ukraine%20-%20protection%20of%20civilians%20in%20armed%20conflict%20%28October%29_ENG.pdf) independently verifies 22 civilian deaths and provides an age/sex breakdown. The report records 45 verified injuries. This is the UN's verification count and is not substituted for the local authorities' reported 54 injuries.

## Corrections made

- Added the missing 16→18 and 18→19 interim revision records.
- Corrected the existing 16→20 revision to 19→20.
- Preserved the existing final 20→22 revision ID, which is referenced by the Oct. 11 historical subtotal bridge.
- Added five source records: two Interfax reports for the interim updates, plus Suspilne, the Presidential Office and OHCHR final-toll corroboration.
- Updated the incident's `last_verified_date` to Dec. 4.
- Updated the Oct. 7 chronology text and source links.
- Regenerated `incident-ledger.csv` deterministically.
- Updated the README, reconciliation and dated change log.

The revision sequence is now 14→16→18→19→20→22. The 18- and 19-death interim revisions have null `ledger_effective_at` values and are not separate additions to the public minimum. The final 22-death revision retains the established Oct. 11, 2026 selected-subtotal inclusion date, as documented in the earlier historical bridge and Stage 76.

No incident count, final death toll, public minimum, daily total or facility count changed.

## Inventory after Stage 239

- 228 incident records.
- 693 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

The two added interim revisions are classified as superseded toll revisions. The +95 arithmetic sum across null revision changes is unchanged.

## Validation

The CSV was regenerated using the repository exporter's exact field order, sort order, quoting rules and line endings. Re-run the ledger schema validator, duplicate-ID and revision-reference checks, CSV parity, daily-total parity and chronology checks on the new main-branch head.

## Resume point

Continue the high-impact revision-bearing source audit. Prioritize records with count changes whose intermediate reports are missing from revision history, then verify the exact source-to-incident match and the historical inclusion decision separately. Do not revisit the Pryluky sequence unless new contradictory evidence appears. Do not infer inclusion or apply a balancing adjustment from the aggregate difference.
