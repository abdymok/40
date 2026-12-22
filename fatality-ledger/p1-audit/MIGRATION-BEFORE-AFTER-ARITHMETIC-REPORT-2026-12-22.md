# Migration before/after arithmetic report — 22 December 2026

Status: prepared, read-only, independent review pending. D, A and P are reported as separate measure domains. Unknown or uncertified values remain null; no measure is substituted for another and no balancing adjustment is made.

## 1. Pinned snapshots

| Snapshot ID | Commit | Incident rows | D | P evidence | A |
|---|---|---:|---:|---|---|
| Historical export baseline | `54171041605f9c8273268714664a86a89139b30e` | 285 | 658 | P=608 through 20 Dec 2026 | NOT_COMPUTED |
| Migration-contract source snapshot | `813c45758ad3189427a41ec732064dcecc67ecba` | 286 | 659 | P=609 through 20 Dec 2026 | NOT_COMPUTED |
| Later current-main snapshot | `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` | 291 | 666 | Last separately evidenced P remains 609 through 20 Dec; no later P checkpoint is pinned | NOT_COMPUTED |

Canonical export pins:

| Snapshot | incidents.json blob | incident-ledger.csv blob |
|---|---|---|
| Historical export baseline | `da015629f6fa6bcf0eef056696ce48c92d430619` | `67969f2cdee6202a91faec0badad3044af75233e` |
| Migration-contract source | `f3a17c958a1265c94e7848706a2428b5197d1ac7` | `392fb40e260955c85e3c509472a0ee72895cdafd` |
| Current main | `d3d14459599ef778f5c869629a47695444918567` | `6ae7bc4ba7110af650bd4f1d4d14dd75fb93fec9` |

D is independently summed from `documented_deaths` in JSON and CSV; both representations agree at all three snapshots. P is taken only from the separate public-checkpoint inventory/bridge. A is not computed or inferred.

## 2. Required arithmetic rows

Each row below is one measure for one snapshot pair. The same pair is not used to smuggle one measure's definition into another.

| Row | Measure | Before snapshot | After snapshot | Before value | After value | Delta | Definition version | Scope reference | Certification status | Reconciliation status |
|---|---|---|---|---:|---:|---:|---|---|---|---|
| AR-01 | D | Historical export baseline | Migration-contract source | 658 | 659 | +1 | legacy documented_deaths field | 285→286 canonical incident rows; both JSON/CSV sums | dual-export-sum-verified | reconciled |
| AR-02 | A | Historical export baseline | Migration-contract source | null | null | null | P1 accepted_contribution definition | P1 scope decisions and death-level adjudication | NOT_COMPUTED / not certified | not_comparable |
| AR-03 | P | Historical P checkpoint | Migration-contract P checkpoint | 608 | 609 | +1 | published public-minimum checkpoint method | P checkpoint inventory and 608→609 bridge | separately evidenced | reconciled |
| AR-04 | D | Migration-contract source | Current main | 659 | 666 | +7 | legacy documented_deaths field | 286→291 canonical incident rows; both JSON/CSV sums | dual-export-sum-verified | reconciled |
| AR-05 | A | Migration-contract source | Current main | null | null | null | P1 accepted_contribution definition | P1 scope decisions and death-level adjudication | NOT_COMPUTED / not certified | not_comparable |
| AR-06 | P | Migration-contract P checkpoint | Current-main comparison boundary | 609 | null | null | published public-minimum checkpoint method | Last P checkpoint is as of 20 Dec; current main includes later incident records but no later P checkpoint | 609 separately evidenced; no current-main P checkpoint | not_comparable |
| AR-07 | D | Historical export baseline | Current main | 658 | 666 | +8 | legacy documented_deaths field | 285→291 canonical incident rows; both JSON/CSV sums | dual-export-sum-verified | reconciled |
| AR-08 | A | Historical export baseline | Current main | null | null | null | P1 accepted_contribution definition | P1 scope decisions and death-level adjudication | NOT_COMPUTED / not certified | not_comparable |
| AR-09 | P | Historical P checkpoint | Current-main comparison boundary | 608 | null | null | published public-minimum checkpoint method | P=608 historical checkpoint; no later current-main P checkpoint beyond 609 through 20 Dec is pinned | 609 remains last separately evidenced, but no comparable after snapshot | not_comparable |

## 3. Measure-specific totals

These totals are separate objects; there is no combined D/A/P total.

### D — documented deaths

| Pair | Before | After | Delta | Result |
|---|---:|---:|---:|---|
| Historical export → migration-contract source | 658 | 659 | +1 | Reconciled |
| Migration-contract source → current main | 659 | 666 | +7 | Reconciled |
| Historical export → current main | 658 | 666 | +8 | Reconciled |

The first +1 is the Berislav death added between the historical export and the migration-contract source snapshot. The later +7 is carried by five new incident identities added after the migration-contract source snapshot. All 286 baseline incident IDs remain in current main; zero baseline incidents were removed or field-mutated. Five incident IDs were added.

The five later additions are:

| Incident ID | Event date | D |
|---|---|---:|
| `UA-ZAP-ZAPORIZHIA-2026-12-20-AIRSTRIKE-ARTUR-AVAGYAN` | 20 Dec | 1 |
| `UA-ZAP-ZAPORIZHIA-2026-12-21-VOZNESENIVSKY-TWO-KILLED` | 21 Dec | 2 |
| `UA-VIN-ZHMERYNKA-2026-12-21-DRONE-BOY-KILLED` | 21 Dec | 1 |
| `UA-DON-SLOVIANSK-2026-12-21-UTILITY-WORKERS-ATTACK` | 21 Dec | 2 |
| `UA-DON-YASHNOHIRKA-2026-12-21-FPV-WOMAN-KILLED` | 21 Dec | 1 |
| **Total** | | **7** |

The five added identities account for the entire 659→666 D change. The comparison found no field changes to the 286 shared incident records, no duplicate incident/source/revision IDs and no dangling revision-to-source references.

### A — accepted contribution

| Pair | Before | After | Delta | Result |
|---|---:|---:|---:|---|
| Historical export → migration-contract source | null | null | null | NOT_COMPUTED |
| Migration-contract source → current main | null | null | null | NOT_COMPUTED |
| Historical export → current main | null | null | null | NOT_COMPUTED |

A remains uncomputed and uncertified at all three snapshots. A must be calculated only from explicit scope and death-level adjudication under the approved A definition. Neither the legacy export's numeric field nor D−P is an accepted A result.

The nine partial-inclusion candidates illustrate the distinction: D=53, legacy export candidate A field=53 (not v2-certified), P-included portions=39 and remainder outside P=14 at their respective last defensible evidence boundaries. Eight are partial and one (Nova Vodolaha) is fully included. These are P allocations, not an A total and not a single common-date P checkpoint. Izium remains pending scope; the two historical P-membership indeterminacies and the separate Sviatoshynsky attribution exception remain distinct.

### P — public minimum

| Pair | Before | After | Delta | Result |
|---|---:|---:|---:|---|
| Historical P checkpoint → migration-contract P checkpoint | 608 | 609 | +1 | Reconciled |
| Migration-contract P checkpoint → current-main comparison boundary | 609 | null | null | Not comparable; no later P checkpoint pinned |
| Historical P checkpoint → current-main comparison boundary | 608 | null | null | Not comparable; no later P checkpoint pinned |

The supported +1 is the Berislav death: event/death date 20 December, first reported by Kherson Regional Military Administration head Oleksandr Prokudin on 21 December at 11:26 Kyiv time. It is the 608→609 bridge. The P=609 checkpoint is through 20 December.

The five later current-main incident additions do not automatically enter P. No public-minimum checkpoint after 609 is asserted here. In particular, the +7 D increase after the migration-contract source snapshot is not a +7 P increase.

## 4. Raw differences are not case allocations

For orientation only, the raw arithmetic differences are:
- Historical export snapshot: D−P = 50.
- Migration-contract snapshot: D−P = 50.
- Current-main D compared with last separately evidenced P: 666−609 = 57.

These are non-operative reconciliation signals only. They are not counts of identifiable missing, excluded, unresolved or accepted deaths; they are not A; and they cannot be allocated to incidents, people or cohorts. The current-main comparison is additionally not contemporaneous on the P axis because the last P checkpoint is as of 20 December.

No balancing adjustment is permitted. The two P-membership indeterminacies, the Sviatoshynsky attribution exception, Izium pending scope, partial-inclusion remainders and unmatched public components remain represented separately.

## 5. Evidence and reproducibility

Primary report inputs:
- `MIGRATION-SOURCE-PIN-REPORT-2026-12-22.md`.
- `MIGRATION-INCIDENT-PRESERVATION-REPORT-2026-12-22.md`.
- `MIGRATION-HISTORICAL-P-INVENTORY-REPORT-2026-12-22.md`.
- `MIGRATION-PARTIAL-INCLUSION-REPORT-2026-12-22.md).
- `MIGRATION-INDETERMINACY-EXCEPTION-REPORT-2026-12-22.md).
- `MIGRATION-DELAYED-DEATH-TIMING-REPORT-2026-12-22.md).
- `P-608-609-BRIDGE-2026-12-21.md) and its incident crosswalk.

Read-only checks:
- D independently summed from JSON and CSV at all three source snapshots; both formats agree.
- Incident preservation comparison confirms 286/286 baseline IDs retained and zero shared-record field changes.
- Five new current-main incident IDs account for +7 D.
- P=608→609 is supported by a separately pinned bridge and one incident crosswalk.
- No current-main P checkpoint is inferred from the five later incident additions.
- A remains null in every comparison row.

## 6. Acceptance status and non-change

- Nine arithmetic rows: present (three measures across three snapshot pairs).
- D, A and P: separate definitions, scopes, values and certification states.
- Unknown/uncomputed values: null; no coercion to zero.
- Reconciliation: D and the historical 608→609 P bridge reconciled; P comparisons without a comparable current-main checkpoint are marked not_comparable; A remains not_comparable.
- Independent review: pending.
- Machine-readable RPT-09 acceptance: NOT_RUN; proposed schema/runner remains a separate gate.

No canonical incident, source, revision, scope decision, public checkpoint, D/A/P value, validator, export, dashboard, chronology, Ladder or Black Square was changed.
