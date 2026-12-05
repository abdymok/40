# Stage 331 checkpoint — historical lead closeout and ISO W49 second review

Date: Dec. 5, 2026  
Base: [Stage 330](STAGE-330-CHECKPOINT.md)  
Review log: [2026-W49 second review](reviews/2026-W49.md)

## Scope

This is a follow-up to the completed Dec. 5 reconciliation. It does not repeat Stages 289–330 or reopen the completed 71-record source-date audit, historical-membership bridge or DTEK facility-overlap review.

## Historical leads

### Kramatorsk, Oct. 9 — resolved

The old unresolved-lead file was stale. Stage 114 had already recovered same-day local reporting from Novosti Donbas and News Donbas, plus Ukraine's Oct. 14 letter to the UN and the October OHCHR report. The incident is already present as `UA-DON-KRAMATORSK-2026-10-09-FPV-RESIDENTIAL-BUILDINGS`, with one death.

Stage 138 established that the death was excluded from the historical 148/421 public-subtotal carry-forward. It remains a valid incident-ledger record, not an additional public-minimum death. The stale lead document is updated to record the resolution. No new incident or death is added.

### Kharkiv, Oct. 19–25 weekly subtotal — research closed at the evidence limit

Kharkiv Mayor Ihor Terekhov's reported weekly aggregate is 36 attacks, three people killed and 28 injured for Oct. 19–25. The Oct. 24 Novobavarsky district drone fatality is already represented by `UA-KHA-KHARKIV-NOVOBAVARSKY-2026-10-24-DRONE`.

A further search of the contemporary local coverage and Suspilne's full Oct. 19–25 Kharkiv-region fatality roundup did not identify two additional city incidents or victims that can safely be matched to the remaining two deaths in the mayor's aggregate. The aggregate does not allocate those deaths by date, district, incident or victim. The Oct. 26 evening attack that killed two people is outside the Oct. 19–25 window and is not used to fill the gap.

Disposition: close the research sweep at the evidence limit; retain the two deaths as an unallocated weekly aggregate, not as two incident records. Do not attribute the aggregate to the Oct. 24 Epicenter fire. Reopen only if a primary source or a victim-level report identifies the two deaths or corrects the reporting window. No ledger or public-minimum adjustment is made.

## ISO week 2026-W49 second review

The deterministic 10-record sample was reproduced for ISO week 2026-W49 using seed 202649. All ten records are documented in the review log, including date, place, death count and overlap checks.

Findings:
- Kramatorsk Oct. 23: corrected a source-assignment error. The Donetsk ODA page published on the morning of Oct. 23 describes the preceding reporting period and belongs with the Oct. 22 02:20 Gerbera fatality. The source was moved to the Oct. 22 record. The Kramatorsk City Council's Oct. 24 incident-by-incident log was added as a separate source record for the Oct. 23 15:44 FAB strike. Ukrinform and the City Council both support one death. Their injury totals differ (six versus seven), but injuries are outside this ledger's scope.
- Komyshuvakha–Shchaslyve: added the supported district-level location, Zaporizhia district. Settlement remains unspecified because the attack occurred on the road between two settlements.
- Kharkiv Novobavarsky: retained the known Syniehubov post-ID mismatch without guessing a replacement. The incident remains supported by Terekhov, Suspilne and Ukrinform.
- The other seven sampled records passed the second review with no incident, date, location, toll or overlap correction.
- Direct Telegram source bodies that were inaccessible through the review interface are explicitly listed in the review log. They are not represented as independently reopened.

The 10 sample records and the two additional Kramatorsk records touched by the source reassignment have `last_verified_date: 2026-12-05`.

## Inventory and effect on totals

- Incident records: 229
- Source records: 727 (one additional source-to-incident record for the Kramatorsk Oct. 23 City Council evidence)
- Final documented deaths in the incident ledger: 551
- Revision entries: 306
- Public running minimum: 502 through Dec. 4
- Net difference: 49

No death toll, revision value or public subtotal changed. The 551 incident-ledger sum remains distinct from the public minimum of 502. The 49 is a net difference, not a list of 49 identified omissions.

The incident-level CSV was regenerated from `incidents.json` using the repository export schema. The pre-change CSV generator was checked against the committed export and matched it byte-for-byte.

## Resume point

Stage 330's reconciliation remains closed. The Kramatorsk Oct. 9 lead is resolved. The Kharkiv weekly aggregate remains documented as two unallocated deaths and is closed at the current evidence limit. The next weekly second-review sample is 2026-W50. Continue daily source-to-incident matching for new reports and revisions; do not reopen completed reconciliation work without new evidence.
