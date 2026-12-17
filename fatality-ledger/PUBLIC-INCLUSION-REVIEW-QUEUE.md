# Public-inclusion review queue

**Position:** 17 December 2026  
**Register:** [public-inclusion-register.csv](public-inclusion-register.csv)  
**Model:** [PUBLIC-INCLUSION-MODEL-v1.md](PUBLIC-INCLUSION-MODEL-v1.md)  
**Base ledger:** `a332ad91082f0aa8fc37f63e8c97d0ff4ae134ba`

## Current decision counts

| Public status | Units | Treatment |
|---|---:|---|
| Included | 6 | Dec. 11–12 Oleksandrivskyi minibus deaths; evidence and dates recorded per unit. |
| Excluded | 47 | Explicit historical public-subtotal exclusions, including the Dec. 9 Chernihiv death. |
| Deferred | 12 | Two closed indeterminate historical-membership cases, one scope-unresolved Izium death, and nine aggregate/settlement-level overlap holds. |
| Unassessed | 572 | No public decision yet. |
| **Total** | **637** | One accounting unit for each documented ledger death. |

These are register decisions, not a new published fatality total. The public minimum remains ≥587. Do not use the 6 included rows as a replacement headline.

## Priority 1 — non-monotonic count histories

Thirty-eight unassessed units sit in three records whose count histories rise and fall:

- Kramatorsk bus strike, Oct. 8 — 30 deaths. The public Oct. 11 snapshot showed 33 for the bus strike; later City Council itemization and police reporting establish 30. Do not reassign the three-person discrepancy to Bilenke.
- Kharkiv market strike, Oct. 16 — final ledger toll two after an initial three-death report. The public 95→98 increment retained the preliminary three; the resuscitated victim is not a death.
- Nova Vodolaha central-park strike, Oct. 19 — final toll six after interim three/six/five reports; the Oct. 26 baseline carried five and the sixth was added on Oct. 27.

These require a source-by-source reconciliation before any of their 38 rows can be marked included. The register retains their candidate dates but the validator blocks inclusion until the manual count history is reconciled.

## Priority 2 — high-contribution incidents

The largest remaining unassessed groups are:

| Incident | Units | Why review matters |
|---|---:|---|
| Komyshuvakha humanitarian hub, Nov. 2 | 72 | Large mixed non-combatant toll; first recheck the 18→24→26→…→72 source sequence and distinguish deaths from missing people. |
| Pryluky residential strike, Oct. 7 | 22 | Interim toll revisions; verify only the final 22 units are represented. |
| Zaporizhia residential strikes, Oct. 10 | 20 | Final local toll 23 versus the Oct. 11 snapshot's 20; three later deaths are separately flagged as excluded. |
| Zaporizhia municipal-bus strike, Dec. 11 | 20 | Confirm the distinct incident and source support for all 20 deaths. |
| Dnipro railway-station strike, Oct. 29 | 15 | Multiple count updates and a delayed hospital death. |
| Dymer residential strike, Nov. 22 | 12 | Multi-day rescue toll and possible overlap review. |
| Sloviansk residential airstrikes, Oct. 17 | 9 | Keep the high-rise and private-sector incidents separate; check the OHCHR citywide aggregate is not added again. |

The table is a triage order, not a ranking of harm.

## Priority 3 — aggregate and settlement-level holds

Twelve units are deferred rather than silently counted: Oct. 8 Kyiv morning; Nov. 12 Bilenke; Dec. 5 Izium; Dec. 2 Kyiv citywide and Holosiivsky district residuals; Dec. 3 Kyiv citywide residual; the second Dec. 4 Kyiv evening-attack death; Dec. 9 Sloviansk residual; Nov. 16 Dnipro second death; and the Dec. 13 Kramatorsk/Yasnohirka settlement-level reports.

The first two historical cases remain formally closed as indeterminate; they are not active investigations. The Izium case is a scope hold. The other nine require distinct-person and overlap review.

## Priority 4 — candidate revision evidence

The 583 dated-revision candidate units point to 288 distinct count revisions. A text scan found 66 revision reasons without explicit public-subtotal/inclusion language. Review these against dated Method snapshots and checkpoint movements rather than treating `ledger_effective_at` as conclusive.

Four known duplicate-review clusters from the independent audit should also be checked before final inclusion decisions: the 48-year-old Sloviansk woman across two records; and the 70-year-old men reported in Kushuhum on Nov. 16 and 18 and in Zaporizhia on Dec. 8.

## Completion rule

A unit is included only after the source establishes the death/count, the scope is in-scope, the historical public membership is supported, and distinctness from other units is cleared. Aggregate residuals require `aggregate_review=resolved_distinct_person`. Exclusions need a reason and source trail. Indeterminate cases remain deferred. The register does not become a public calculation source until every unit and every non-ledger adjustment has an explicit disposition.
