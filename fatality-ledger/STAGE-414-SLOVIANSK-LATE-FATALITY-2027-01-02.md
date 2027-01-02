# Stage 414 — Sloviansk late fatality reconciliation

**Date:** 2 January 2027  
**Branch:** `reconciliation-2027-01`  
**Scope:** A late report of deaths from the 27 December Sloviansk airstrikes, separate from the three deaths already recorded for 26 December.

## Source sequence

1. On 27 December, the Donetsk Regional Military Administration reported three people killed and six injured in Sloviansk during the previous day's attacks. Those three deaths are already represented by two records: two in the 26 December morning airstrike and one in the separate 26 December evening residential strike. No further death is added to that 26 December total.
2. On 28 December, Sloviansk City Military Administration head Vadym Liakh reported one man killed and eight injured in the attacks on 27 December. The same update said searches continued at three damaged apartment-building sites and that one body had been recovered. The regional administration and National Police also reported one killed and eight injured.
3. On 31 December, Liakh reported that the body of another local resident had been recovered from the rubble at one of the three sites. Interfax-Ukraine reported the recovery as another person killed in the 27 December airstrike.
4. Ukrainska Pravda's 31 December report explicitly distinguishes the man killed in the 27 December strikes from the body of another person recovered from one of the destroyed buildings. It therefore supports two deaths in the 27 December incident, not a duplicate of the 26 December woman or the two people killed in the 26 December morning strike.

Sources:
- [Donetsk Regional Military Administration, 27 December operational update](https://t.me/VadymFilashkin/20368)
- [Sloviansk City Military Administration, 28 December update](https://t.me/slv_vca/42098)
- [National Police of Ukraine, 28 December regional report](https://t.me/UA_National_Police/85366)
- [Interfax-Ukraine, 31 December](https://en.interfax.com.ua/news/general/1260647.html)
- [Ukrainska Pravda, 31 December](https://www.pravda.com.ua/eng/news/2026/12/31/8070278/)

## Decision

Add a separate 27 December Sloviansk incident with **two documented deaths**. This is distinct from the three deaths in the 26 December morning and evening records.

The incident's `scope_classification` remains `unresolved`: the sources do not establish the two victims' individual civilian or military status. Under SOP section 101, both reported deaths are included in the current public minimum because no source identifies either person as military. This is a public-minimum inclusion, not an affirmative finding that either victim was individually verified as civilian.

The 31 December body recovery is the late confirmation of the second death in the 27 December incident. It is not a third death. No death is assigned to the 27 December morning residential-building damage entry without this later source sequence.

## Figure effect

| Measure | Before | After |
|---|---:|---:|
| Incident records | 355 | **356** |
| Documented deaths (D) | 766 | **768** |
| Public civilian minimum (P) | ≥707 | **≥709** |
| Wholly-civilian record subtotal | 679 | 679 |
| Source records | 1,018 | **1,023** |
| Revisions | 452 | **453** |
| D−P arithmetic difference | 59 | 59 |
| Accepted contribution (A) | NOT_COMPUTED | NOT_COMPUTED |

D−P remains an arithmetic comparison, not an identified list of people. The public minimum remains provisional and selected; the 1–10 October opening period is incomplete.

The new incident is recorded as unresolved at victim level. It contributes two to D and two to P, but does not increase the wholly-civilian record subtotal. The legacy `ledger_effective_at` is null; Stage 414 records the current P correction separately, and the v2 P sidecar remains a separate, unimplemented approval gate.

## Other unresolved records retained

- Kramatorsk bus strike, 8 October: 30 deaths in later city/police reporting versus 33 in the earlier SES report. Retain 30 as the local working toll and preserve the conflict; do not allocate three deaths elsewhere.
- Lozova central market, 22 October: five locally reported deaths versus four verified by OHCHR. Retain the local five and disclose the verification difference.
- Kyiv 2 December citywide residual: retain one unattributed residual; do not add the separate ten-death MIA/SES reports to the mayor's later nine-death toll.
- Kyiv 3 December citywide residual: retain the fifth death outside the four Oasis deaths without inventing a site.
- Dnipro 16 November: retain the additional regional death as a citywide/site-unidentified residual.
- Bohdanivka, 22 December: its reported death is included under SOP section 101; victim-level status remains unresolved.
- Zaporizhia, 22 December evening aggregate: retain seven documented deaths, with one separately identified civilian woman counted once in P; six other victim-level identities/statuses and overlap remain unresolved. Do not infer an eighth death.
- Sloviansk, 27 December: two deaths are now recorded; the late second-body recovery is reconciled. Individual victim-level status remains unresolved.

## Validation and publication boundary

The canonical incident JSON, flat incident CSV and daily totals CSV have been updated together. The Dec. 27 daily D total is eight across ten incident records. Re-run the fatality ledger/CSV, headline-minimum, chronology-anchor, archive-pointer and Jekyll checks after dependent pages and the private v1.12 source inventory are updated. The 31 December published baseline remains served until the January reconciliation is approved and published. The v1.11 snapshot remains immutable; the v1.12 source-inventory candidate must be refreshed from the now-803-entry chronology before the 14 January release. No tag, freeze or Zenodo publication is created by this stage.
