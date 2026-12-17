# Public fatality inclusion register — proposed v1

## Purpose and boundary

This is a per-death accounting register that makes the public minimum reproducible from the canonical incident ledger. A row is an **accounting unit**, not an assertion that a named or individually identified person is known. Unknown victims remain unknown; do not manufacture identities to fill rows.

The current ledger contains 269 incident records and 637 documented deaths. This template expands those counts into 637 units so every eventual inclusion or exclusion decision can be explicit. It deliberately initializes every public decision as `unassessed`. It therefore does **not** calculate or replace the current public minimum of ≥587. That number remains a legacy editorial figure until the migration is adjudicated.

## Register columns

| Field | Meaning |
|---|---|
| `fatality_unit_id` | Stable accounting key: incident ID plus zero-padded ordinal. |
| `incident_id`, `unit_ordinal` | Parent incident and ordinal within its current documented count. |
| `ledger_revision_id` | Revision that first introduced this ordinal where the count history is monotonic; for non-monotonic histories, the last count revision is only a review pointer. |
| `ledger_revision_source_ids` | Source IDs attached to that count revision. These are candidate lineage, **not automatically accepted proof**. |
| `lineage_status` | `revision_derived_pending_source_review` or `manual_reconciliation_required`. |
| `scope_status` | `unassessed`, `in_scope`, `out_of_scope`, or `unresolved`. In-scope means civilian/non-combatant death in Ukrainian government-controlled territory within project scope. |
| `death_support_review` | `pending`, `confirmed`, or `insufficient`; tests whether the cited sources actually establish the death/count increment. |
| `inferred_death_status` | `unassessed`, `directly_reported`, `aggregate_residual`, or `mixed`. |
| `aggregate_review` | `pending`, `not_applicable`, or `resolved_distinct_person`. Residuals cannot be included until a human resolves overlap risk. |
| `identity_linkage_status` | `unassessed`, `unique_or_distinct`, `possible_duplicate`, or `duplicate_of_other_unit`. Names are not required; duplicate review may use incident/person descriptors. |
| `public_status` | `unassessed`, `included`, `excluded`, or `deferred`. Only `included` contributes to the public minimum. |
| `public_inclusion_date` | Date the unit entered the public minimum; required for `included`. |
| `public_decision_basis` | Short rationale and the specific public-minimum rule applied. |
| `public_decision_source_ids` | Source IDs actually reviewed for the public decision, not merely inherited from the ledger. |
| `public_exclusion_reason` | Required when `public_status=excluded`; distinguish military, occupied territory, Russian Federation, unresolved status, duplicate, historical cutoff, etc. |
| `reviewer`, `reviewed_at`, `notes` | Human audit provenance and qualification. |

## Inclusion gate

A unit may be marked `included` only when all of these are true:

1. `scope_status=in_scope`.
2. `death_support_review=confirmed`.
3. `identity_linkage_status=unique_or_distinct`.
4. `inferred_death_status` is no longer `unassessed`.
5. If `inferred_death_status=aggregate_residual`, `aggregate_review=resolved_distinct_person`.
6. `public_inclusion_date`, `public_decision_basis`, `public_decision_source_ids`, `reviewer`, and `reviewed_at` are populated.
7. No other unit is known to represent the same death.

The inclusion decision is not inherited automatically from the incident-level `scope_classification` or `evidence_classification`. Those remain useful record-level summaries but cannot substitute for per-unit adjudication.

A unit may be `excluded` only with an explicit reason and source trail. `deferred` means the question remains open and must appear in the discrepancy register. Neither contributes to the public minimum.

## Migration rules

- Do not infer that all 637 ledger deaths are public-minimum deaths.
- Do not infer that 637 minus 587 identifies 50 specific exclusions.
- Do not assign public inclusion from `ledger_effective_at` alone. That field's historical meaning is ambiguous and its values are not a per-person adjudication.
- Do not count an aggregate residual as an additional death until the aggregation tier and overlap with other records are resolved.
- Do not silently split or merge an incident to make totals agree.
- For a multi-death incident, ordinal slots are placeholders until source evidence and any available victim details are reviewed. They do not assert a particular person-to-source mapping.
- A non-monotonic count history requires manual reconciliation before any unit in that record can be included, even where a dated revision provides a useful candidate signal.
- A history whose first recorded count revision starts above zero (rather than from null/zero) leaves earlier ordinals without an explicit count-creation event; those units require manual lineage review.
- Preserve prior public-minimum snapshots and their supporting evidence. Backfills should be recorded as already included where proven, not counted again.

## Prototype test against current main

Base commit: `a332ad91082f0aa8fc37f63e8c97d0ff4ae134ba`.

- Incident records: 269
- Documented deaths: 637
- Generated accounting units: 637
- Unique unit IDs: 637
- Duplicate unit IDs: 0
- Records with non-monotonic count histories requiring manual lineage review: 3 (UA-DON-KRAMATORSK-2026-10-08-TWO-BUSES-STRIKE, UA-KHA-KHARKIV-2026-10-16-MARKET-STRIKE, UA-KHA-NOVA-VODOLAHA-2026-10-19-CENTRAL-PARK-DRONE)
- Public decisions initialized as unassessed: 637
- Public minimum produced by this unadjudicated template: **not calculable**.

The prototype passes only the structural expansion test (one unique unit per current documented death). It intentionally does not claim to reproduce ≥587. Human migration and source review are still required. The register must not be used as a publication source until that work is complete.


## Legacy signal pass — 17 December 2026

A first non-decisional pass added revision-history triage fields to the 637 rows. It produced 545 dated-revision candidates with monotonic histories, 38 dated-revision candidates in three records with non-monotonic histories, five initial Oleksandrivskyi minibus deaths supported by the Dec. 11 public subtotal but requiring manual count-lineage reconstruction, 47 null-effective exclusion signals, two null-effective indeterminate signals and no unclassified cases after applying the Stage 371 Chernihiv exclusion decision. These are **not** inclusion/exclusion totals. At the time of the initial signal pass, all 637 `public_status` values were `unassessed`; the candidate date and source pointers required review. The first adjudication batch below subsequently resolved 56 rows; a separate aggregate-review pass then deferred nine additional units. In particular, the 38 dated candidates in non-monotonic records cannot pass the inclusion gate until their count histories are reconciled.


The 583 dated-revision candidates include one scope-unresolved Izium death, which must not enter the public civilian minimum. Excluding that unit leaves 582 dated candidates with in-scope record classifications. The five initial Oleksandrivskyi minibus deaths were separately reported in the Dec. 11 Method subtotal; adding those five produces a **587-unit candidate reconciliation**. This is a useful cross-check, not a completed public-minimum reproduction. The candidate total is not an adjudicated inclusion count; the historical bridge also contains public-only and subtotal-overstatement components, and the Bilenke membership caveat remains unresolved. The 545 monotonic candidates still need source/decision review, the 38 units in three non-monotonic records need manual reconciliation, and 572 register rows remain unassessed after the first batch and subsequent aggregate holds. The current public figure must not be declared independently reproduced until every row and any public-only/aggregate adjustment is adjudicated.


### Candidate-revision text audit

The 583 dated candidate units point to 288 distinct dated count revisions. A simple text scan found that 222 of those revision reasons mention at least one of `public`, `subtotal`, `included`, `minimum` or `snapshot`; 66 do not. This is only a triage statistic: mention of those words is not proof of public inclusion, and absence is not proof of exclusion. The 66 need targeted checkpoint/source review before any inclusion decision. Even the other 222 remain candidates until their stated count, scope, and distinctness are checked.


## First adjudication batch — 17 December 2026

The register now contains an evidence-led first batch of 56 explicit decisions:

- 6 included: the six Oleksandrivskyi minibus deaths. The first five are manually reconciled to the Dec. 11 official post and the dated Method subtotal; the sixth is tied to the Dec. 12 toll revision and subtotal update.
- 47 excluded: units whose count-revision rationale explicitly establishes that they were absent from the historical public subtotal, plus the Chernihiv death formally closed as excluded in Stage 371.
- 2 deferred: the Oct. 8 Kyiv morning death and Nov. 12 Bilenke death; incident death is established, public-subtotal membership is indeterminate.
- 1 deferred: the Dec. 5 Izium death; death is documented but civilian/non-combatant status is unresolved.
- 581 remained unassessed after this first batch; a subsequent aggregate-review pass deferred nine more units, leaving 572 unassessed and 12 deferred in the current register.

The validator enforces the evidence and provenance fields for included/excluded/deferred rows. These decisions are a first batch, not a complete reconstruction of ≥587. No headline or published total is changed.


### Aggregate and settlement-level review holds — 17 December 2026

A further nine accounting units are marked `deferred` rather than automatically included because the current evidence is an aggregate or settlement-level residual and does not yet complete the distinct-person/overlap test: the Dec. 2 Kyiv citywide residual, the Dec. 2 Holosiivsky district residual, the Dec. 3 Kyiv citywide residual, the second death in the Dec. 4 Kyiv evening attack, the Dec. 9 Sloviansk citywide residual, the Nov. 16 Dnipro second-death record, both Dec. 13 Yasnohirka deaths, and the Dec. 13 Kramatorsk death. Each remains documented; deferral is not deletion or a claim that the death did not occur. The validator requires `aggregate_review=resolved_distinct_person` before an aggregate residual can be included.


The prioritized next steps are tracked in [PUBLIC-INCLUSION-REVIEW-QUEUE.md](PUBLIC-INCLUSION-REVIEW-QUEUE.md). The queue is an editorial worklist, not a decision source.


## Manual count-history reconciliation — 17 December 2026

The 38 units in the three non-monotonic records have now been manually reconciled and marked included, with source IDs and inclusion dates recorded per unit:

- Kramatorsk bus strike: 30 final deaths included from Oct. 11. The Oct. 11 public snapshot's 33 is retained as a three-count historical overstatement; the excess is not reassigned to Bilenke.
- Kharkiv market strike: two final deaths included from Oct. 16. The preliminary public increment of three is retained as a one-count overstatement; the resuscitated victim is not counted as a death.
- Nova Vodolaha: five deaths included from Oct. 26; the sixth, who died in hospital, included from Oct. 27.

Current decision counts after this batch: 44 included, 47 excluded, 12 deferred and 534 unassessed (637 total). The 534 remaining units are still not a computed public minimum.


## Komyshuvakha 72-death reconciliation — 17 December 2026

All 72 accounting units for the Nov. 2 humanitarian-hub strike have been source-reviewed and marked included. The cumulative public-subtotal sequence is preserved per ordinal: 18 on Nov. 2; 26, 29 and 31 on Nov. 3; 37 and 40 on Nov. 4; 42 and 43 on Nov. 5; 50 and 53 on Nov. 6; 55 on Nov. 8; and the final 72 on Nov. 16. The 18→24→26 updates are cumulative, not additive; the Nov. 3 checkpoint records the 18-death baseline being replaced by 26. The final 72 is independently reported by Ukrinform and Ukrainska Pravda. Four people still missing are not counted. Two police officers who died in hospital from a separate Nov. 1 attack near Komyshuvakha are not part of this 72-death incident.

Current register decisions after this review: 116 included, 47 excluded, 12 deferred and 462 unassessed (637 total). No public page or headline has been changed.


## Pryluky and Zaporizhia public-inclusion batch — 17 December 2026

A further 62 units have been source-reviewed and marked included:

- Pryluky, Oct. 7: all 22 final deaths, included in the Oct. 11 ≈80 selected-incident snapshot. The 14/16/18/19/20 reports are cumulative interim tolls, not additional batches.
- Zaporizhia residential strikes, Oct. 10: the first 20 deaths are included from Oct. 11. The later three-death increase to the local final toll of 23 is an established exclusion from the historical 148/421 carry-forward. OHCHR's separate verified count of 21 remains visible as a two-death discrepancy; it does not silently replace the local official toll.
- Zaporizhia municipal-bus strike, Dec. 11: all 20 deaths are included from Dec. 11. This is distinct from the separate six-death Oleksandrivskyi minibus attack.

Current register decisions: 178 included, 47 excluded, 12 deferred and 400 unassessed (637 total). No published figure has changed.


## Dnipro railway station and Dymer batch — 17 December 2026

A further 27 units have been source-reviewed and marked included:

- Dnipro railway station, Oct. 29: 13 deaths in the initial regional update, a fourteenth later on Oct. 29, and a fifteenth on Oct. 30 after a 40-year-old man wounded in the strike died in hospital. The historical 148→167 and 167→173 transitions respectively carry the same updates.
- Dymer, Nov. 22: the first two deaths were already in the 379 subtotal; recoveries raised the toll through 7 on Nov. 22 and 11 on Nov. 23. A 79-year-old woman rescued alive on Nov. 23 died in hospital on Nov. 24, becoming the twelfth victim. The register dates that final unit Nov. 24; the survivor is not counted before her death.

Current register decisions: 205 included, 47 excluded, 12 deferred and 373 unassessed (637 total). No published figure has changed.


## Sloviansk high-rise strike — 17 December 2026

All nine deaths in the Oct. 17 high-rise strike have been marked included from Oct. 21. The Oct. 21 dashboard 107→116 update explicitly added the final nine-death high-rise toll together with two Korotych deaths; the Oct. 22 Method snapshot names all nine. OHCHR's 12 deaths in Sloviansk on Oct. 17 are reconciled as nine in this high-rise strike plus three in a separate private-sector strike. The citywide figure is a cross-check, not a second addition to this incident. The separate three-death private-sector record remains outside this batch pending its own historical-membership review.

Current register decisions: 214 included, 47 excluded, 12 deferred and 364 unassessed (637 total). No published figure has changed.


## Further multi-incident inclusion batch — 17 December 2026

A further 54 units have been source-reviewed and marked included:

- Sloviansk, Nov. 22 residential airstrike: 10 deaths; two included Nov. 23, three more Nov. 26, and five additional recoveries included Dec. 2.
- Kyiv, Nov. 20 ballistic attack: seven deaths included Nov. 20 through the cumulative 3→6→7 updates.
- Nizhyn enterprise strike: seven deaths were already in the public running minimum on Nov. 28; the Dec. 3 ledger entry is a backfill.
- Kyiv, Dec. 15 ballistic attack: seven deaths included Dec. 15, including one person who later died in hospital.
- Lutsk, Oct. 14 drone strike: six deaths included in the 85→89 and 90→92 selected-subtotal updates.
- Kharkiv bus-station strike, Dec. 2: six final deaths included once on Dec. 2; the interim three is not an extra batch.
- Kyiv, Dec. 1 combined attack: five deaths already included in the Dec. 1 public reconciliation.
- Zaporizhia, Dec. 2: five deaths in the Dniprovsky building and one in the separate Oleksandrivsky private-sector strike. The fifth building death was already part of the citywide toll and was reattributed later; it is not counted twice.

Current register decisions: 268 included, 47 excluded, 12 deferred and 310 unassessed (637 total). No published figure has changed.


## Izium, Odesa, Kyiv and Zaporizhia follow-up batch — 17 December 2026

A further 16 units have been source-reviewed and marked included:

- Izium public-health institution, Oct. 29: the first four employee deaths were included in the Oct. 30 dashboard update (≈169→173). The fifth employee death is an established exclusion from the later historical 421 subtotal and remains excluded.
- Central Odesa, Nov. 18: the first three deaths raised the running minimum 350→353; the fourth later raised it 357→358.
- Kyiv Obolon Oasis, Dec. 3: the mayor's three-to-four cumulative update was included once.
- Zaporizhia Shevchenkivsky district, Dec. 5: successive official two/three/four updates resulted in four deaths included once; possible-under-rubble reports were not separately counted.

Current register decisions: 284 included, 47 excluded, 12 deferred and 294 unassessed (637 total). No published figure has changed.


## Kyiv, Kharkiv, Sumy and Poltava reconciliation batch — 17 December 2026

A further 32 units have been adjudicated and marked included:

- Kyiv, Oct. 13–14: three Desniansky deaths and two Holosiivsky deaths, with the two district/building counts kept distinct and the Oct. 14 subtotal's one-count overstatement retained in the historical bridge.
- Dovzhyk and Kharkiv Novobavarsky, Nov. 25–26: four deaths included in the 419→421 public-minimum update and Nov. 26 running subtotal.
- Vinnytsia region, Nov. 29: two deaths already present in the public minimum before the Dec. 3 ledger backfill.
- Kyiv Holosiivsky roadway, Dec. 2: two deaths added after the mayor's 17:09 report, distinct from the earlier four-death Kyiv citywide total.
- Merefa and Kremenchuk roadway, Dec. 4: four deaths included in the Dec. 5 reconciliation; injuries remain excluded.
- Balabyne shelter, Dec. 5: two deaths included once; the shelter had been closed and evacuated.
- Lozova market, Oct. 22: only the first two market deaths were in the earlier public carry-forward. The third, fourth and fifth local deaths remain excluded from the 421 subtotal.
- Krasnopillia and Bucha, Dec. 10–11: four deaths included on Dec. 11.
- Richky, Dec. 14: the father was included Dec. 15 and the daughter after her hospital death on Dec. 16.
- Kharkiv, Dec. 16: the first industrial-site death was included Dec. 16; the second and the separate 85-year-old residential-strike victim were included Dec. 17.
- Lubny district, Dec. 16: two deaths included in the Dec. 17 increase from ≥583 to ≥585.

Current register decisions: 427 included, 47 excluded, 12 deferred and 151 unassessed (637 total). No published figure has changed.


## First-pass per-death disposition complete — 17 December 2026

All 637 ledger accounting units now have an explicit first-pass disposition. Current register totals:

- **577 included** in the dated public-minimum sequence, with a source trail and inclusion date per unit.
- **47 excluded** from the historical public subtotal, with an explicit exclusion basis.
- **13 deferred** pending one of three kinds of reconciliation: nine aggregate/settlement-level residual units; two closed historical-membership questions (Kyiv Oct. 8 morning and Bilenke Nov. 12); one scope-unresolved Izium death; and one possible duplicate in the Nov. 26 Kharkiv private-house/university-building reports.
- **0 unassessed**.

The current public headline remains ≥587. The 577 per-death inclusions are not a replacement headline, and the difference of ten is not a ten-person missing-death list. The deferred units require a separate public-snapshot-membership crosswalk: some aggregate residuals may already be represented in the historical subtotal even though their distinct-person linkage is not resolved. The next version must separate public membership from identity/distinctness and group overlapping aggregate records before computing a public total.


## Second adjudication batch — 17 December 2026

Ten units previously deferred for aggregate/settlement-level distinctness or a possible Kharkiv duplicate have been resolved. The nine residual units are now included because their official aggregate counts can be reconciled against separately represented deaths: Dnipro Nov. 16 (one); Kyiv Dec. 2 (Holosiivsky district one and citywide ninth one); Kyiv Dec. 3 (citywide fifth one); Kyiv Dec. 4 (second evening-attack death); Sloviansk Dec. 9 (one additional death); and Dec. 13 Kramatorsk/Yasnohirka (one plus two). Their sites or names are not invented; the aggregate-residual basis and source IDs remain explicit.

The possible Nov. 26 Kharkiv duplicate is resolved as one 86-year-old woman killed at a private house. Early reports attributed the death to the university-building strike; later OVA updates corrected the location, and subsequent Suspilne reporting corroborated the private-house location. The one death is counted once, not once per early attribution.

**Current register:** 587 included, 47 excluded, three deferred, zero unassessed (637 total). The included-unit count now matches the current public headline ≥587. This is a strong ledger-backed cross-check, not yet a fully closed independent reconstruction of the historic public minimum: the two formally closed indeterminate cases remain unresolved; the Izium scope case remains deferred; and the historical bridge still contains public-only, subtotal-overstatement and period-widening components that must not be silently netted or assigned to people.

The remaining three deferred units are:
- Kyiv Oct. 8 morning fatality — historical public-subtotal membership indeterminate.
- Bilenke Nov. 12 fatality — historical public-subtotal membership indeterminate.
- Izium Dec. 5 fatality — civilian/non-combatant status unresolved.

See [the dated adjudication note](PUBLIC-INCLUSION-ADJUDICATION-2026-12-17.md) and [the review queue](PUBLIC-INCLUSION-REVIEW-QUEUE.md). No public page or headline has been changed.


## Complete raw-gap movement and Chabany source review — 17 December 2026

The Stage 366 snapshot (610 ledger / ≥560 public, gap 50) is now carried forward line by line. Stage 367 and the approach to the Stage 370 615/574 snapshot reduced the gap by nine (three public-only deaths, seven Kyiv deaths entered publicly before ledger backfill, offset by the one Kamianske ledger-only death; matched additions have zero effect). The Stage 370→current movement then increased the gap by nine (seven Kyiv backfills, three Dec. 14 backfills, offset by the later public inclusion of Kamianske; all other additions were matched). The raw gap therefore remained 50 from Stage 366 to the current 637/587 snapshot. This arithmetic bridge is not a person-level membership proof.

The three Chabany deaths are a significant public-only case. The earlier Stage 63 rationale said their source basis was insufficiently verified. A fresh review has recovered direct posts from the Kyiv Regional Prosecutor's Office and National Police, both reporting three killed and four injured (preliminary), with independent Reuters, Suspilne, Ukrainska Pravda and Ukraine Evidence Hub corroboration. The sources are linked in [PUBLIC-MINIMUM-BRIDGE-v1.md](PUBLIC-MINIMUM-BRIDGE-v1.md). The current SOP says to count reported deaths unless a person is specifically identified as military. This source-quality decision is reopened for editorial review; no canonical ledger backfill or public total change has been made.

The Oct. 22 121→123 dashboard transition is separately recorded as a scope/method reclassification from selected incidents to a nationwide documented minimum. No two incident-level deaths were identified; do not treat +2 as two people or create placeholders.
