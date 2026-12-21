# Initial-record public-minimum review closeout — Dec. 21, 2026

## Result

The initial-record P review is complete for all **249 initial records** in the pinned review inventory: 217 with dated legacy effective dates and 32 with null legacy effective dates.

- 158 records had resolved dispositions before this pass.
- The remaining 59 have now been assigned explicit P dispositions in the review CSV.
- Final status count: 196 `MATCHED:`, 19 `MATCHED_TO`, one `HISTORICAL P=`, and one `INCLUDED IN CUMULATIVE`; **217/217 have a disposition**.
- The revision status register's 249 initial-record rows now carry explicit P dispositions.
- The 32 null-effective-date records are: 24 confirmed exclusions through P=609; five interim/superseded initial tolls with no separate P addition; two historical-membership cases that remain indeterminate; and one zero-count placeholder. No null effective date was filled. See `INITIAL-RECORD-NULL-DATE-P-CLOSEOUT-2026-12-21.md`.

The 59 newly closed rows included both records with named transitions requiring quantity checks and records without a separately named increment. The latter were resolved where the contemporaneous crosswalk and checkpoint chain show that the death was already included in a public aggregate, was backfilled into the incident ledger without a new P addition, or was outside the civilian public minimum because scope remained unresolved. A zero incremental contribution is not automatically a historical exclusion: it may mean the death was already counted in a citywide or cumulative subtotal before its distinct ledger record was added.

## Specific safeguards applied

- Nov. 26 bridge: the five-death 421→426 transition remains allocated to five distinct incidents; the separate Zaporizhia death is 426→427.
- Nov. 27 bridge: 427→435 is decomposed into Odesa (+1), Horodnia/Kramatorsk (+2), Sloviansk recoveries (+3), Izium (+1) and Kryvyi Rih (+1).
- Nov. 28–30 bridge: 435→453 is allocated across the two Kyiv deaths, Nizhyn/Chernihiv, the retrospective Sumy addition and the separate Nov. 29–30 incidents.
- 453→484 is itemized as +31; the 484→493 sequence is separately itemized as +9. Subsequent P transitions are matched through the Dec. 9 and Dec. 11 entries in the checkpoint inventory.
- Interim tolls are not added on top of final tolls. Reallocations are not counted twice. The Dec. 2 Kyiv citywide residual is P=0 incremental because it was already represented in the citywide public total before its ledger backfill.
- The Dec. 5 Izium Lancet death remains P=0 because civilian/military status is unresolved; this is a scope disposition, not a claim that the death did not occur.
- The Dec. 11 municipal-bus incident contributes 20 at 537→557 and remains distinct from the five-death Oleksandrivskyi minibus incident.

## Files updated

- `INITIAL-RECORD-P-REVIEW-2026-12-21.csv`: all 217 initial records now have explicit P dispositions.
- `IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv`: P dispositions copied to the 217 initial-record rows; later revisions remain separately classified.

## What this does not close

This closes the **initial-record P disposition pass**, not all of P1. It does not certify A or comprehensively re-audit the source content of all 249 entries. The eight partial-inclusion cases' 14 remainder deaths have been checked through P=609 and remain outside the public minimum; Nova Vodolaha is fully included. The 421→609 bridge arithmetic is reconciled, but earlier aggregate-only checkpoints remain partially unallocated. Two initial-record memberships (Kyiv morning, Oct. 8; Bilenke, Nov. 12) remain explicitly indeterminate. See `P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md`. Source-content review flags remain separate from P membership. No canonical incident, revision object, `ledger_effective_at`, schema, D/A/P total, export, public chronology, dashboard, Ladder or Black Square was changed.

## Resume point

Next: review the evidence-limit report and proposed decision-record addendum; then, only after approval, prepare a separate semantic revision-kind mapping and migration proposal. Do not reopen initial-record P dispositions without new contradictory source or checkpoint evidence.
