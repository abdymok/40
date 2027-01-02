# Stage 413 — Bohdanivka public-minimum rule correction

**Date:** 2 January 2027  
**Branch:** `reconciliation-2027-01`  
**Scope:** January reconciliation of the closed 1 October–31 December 2026 record. This is a counting-rule correction, not a new incident or a change to the documented-deaths total.

## Finding

The 22 December regional update from Dnipropetrovsk Regional Military Administration head Oleksandr Hanzha reports one person killed in Bohdanivska community, Pavlohrad district, and the destruction of a private house and another structure. Ukrinform's same-day report repeats the regional administration's account. Neither source identifies the person as military.

- [Hanzha, Dnipropetrovsk Regional Military Administration, 22 December 2026](https://t.me/dnipropetrovskaODA/34189)
- [Ukrinform, 22 December 2026](https://www.ukrinform.net/rubric-ato/4197721-russian-forces-attack-dnipropetrovsk-region-more-than-10-times-since-evening-killing-one-and-injuring-one.html)

The published Method, section 101, states: a reported death is included in the public minimum unless the person is specifically identified as military. It also explains that this is a project inclusion rule, not a finding about legal status. The earlier Stage 394/395 treatment excluded the Bohdanivka death because civilian status had not been affirmatively established. That applied a stricter test than the published rule and was inconsistent with the later Stage 395 correction of the two Kyiv deaths.

## Decision

**Include the one reported Bohdanivka death in the current public minimum under SOP section 101.**

Do not change the incident's `scope_classification`: it remains `unresolved`. The evidence does not establish the victim's individual civilian or military status. The decision is only that no source specifically identifies the victim as military, which is the exclusion condition in the published public-minimum rule.

This is a January reconciliation correction to the current cumulative minimum. It does not rewrite the historical daily checkpoint series or infer that the death was individually identified as civilian. The existing incident record and its documented-deaths value remain unchanged. The legacy `ledger_effective_at` field is not treated as proof of historical public-minimum membership; the v2 P sidecar remains a separate, unimplemented approval gate.

## Figure effect

| Measure | Before | After |
|---|---:|---:|
| Incident records | 355 | 355 |
| Documented deaths (D) | 766 | 766 |
| Public civilian minimum (P) | ≥706 | **≥707** |
| Wholly-civilian record subtotal | 679 | 679 |
| D−P arithmetic difference | 60 | 59 |
| Accepted contribution (A) | NOT_COMPUTED | NOT_COMPUTED |

D−P remains an arithmetic comparison between different datasets, not an identified list of people. The public minimum remains provisional and selected; the 1–10 October opening period is incomplete.

## Other unresolved records retained

- Kramatorsk bus strike, 8 October: 30 deaths in later city/police reporting versus 33 in the earlier SES report. Retain 30 as the local working toll and preserve the conflict; do not allocate three deaths elsewhere.
- Lozova central market, 22 October: five locally reported deaths versus four verified by OHCHR. Retain the local five and disclose the verification difference.
- Kyiv 2 December citywide residual: retain one unattributed residual; do not add the separate ten-death MIA/SES reports to the mayor's later nine-death toll.
- Kyiv 3 December citywide residual: retain the fifth death outside the four Oasis deaths without inventing a site.
- Dnipro 16 November: retain the additional regional death as a citywide/site-unidentified residual.
- Zaporizhia 22 December evening aggregate: retain seven documented deaths, with one separately identified civilian woman counted once in P; six other victim-level identities/statuses and overlap remain unresolved. Do not infer an eighth death.
- Bohdanivka: the public-minimum counting question is closed; victim-level status remains unresolved.

No other record, death toll, source count, revision count, wholly-civilian subtotal, infrastructure observation or alert interval changes in this stage.

## Validation and publication boundary

This stage is a documentation and public-minimum reconciliation update on the existing PR branch. Re-run the fatality ledger/CSV, headline-minimum, chronology-anchor and Jekyll checks after all dependent pages are updated. The 31 December published baseline remains served until the January reconciliation is approved and published. The v1.11 snapshot remains immutable; the v1.12 source-inventory candidate remains unfrozen. No Ladder release, tag, freeze or Zenodo publication is created by this stage.
