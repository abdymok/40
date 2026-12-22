# Migration before/after arithmetic report — 22 December 2026

Status: prepared, read-only, independent review pending. D, A and P are reported as separate measure domains. Unknown or uncertified values remain null; no measure is substituted for another and no balancing adjustment is made.

## 1. Pinned snapshots

| Snapshot ID | Commit | Incident rows | D | P evidence | A |
|---|---|---:|---:|---|---|
| Historical export baseline | `54171041605f9c8273268714664a86a89139b30e` | 285 | 658 | P=608 through 20 Dec 2026 | NOT_COMPUTED |
| Migration-contract source snapshot | `813c45758ad3189427a41ec732064dcecc67ecba` | 286 | 659 | P=609 through 20 Dec 2026 | NOT_COMPUTED |
| Later current-main snapshot | `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` | 291 | 666 | Current Method page and chronology dashboard publish P=616 through 21 Dec; the pinned structured P inventory still ends at 609 through 20 Dec | NOT_COMPUTED |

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
| AR-06 | P | Migration-contract P checkpoint | Current-main published page | 609 | 616 | +7 | published public-minimum checkpoint method | Method page and chronology dashboard at current main; structured P inventory has no 610→616 rows | P=616 published; row-level crosswalk pending | partially_reconciled |
| AR-07 | D | Historical export baseline | Current main | 658 | 666 | +8 | legacy documented_deaths field | 285→291 canonical incident rows; both JSON/CSV sums | dual-export-sum-verified | reconciled |
| AR-08 | A | Historical export baseline | Current main | null | null | null | P1 accepted_contribution definition | P1 scope decisions and death-level adjudication | NOT_COMPUTED / not certified | not_comparable |
| AR-09 | P | Historical P checkpoint | Current-main published page | 608 | 616 | +8 | published public-minimum checkpoint method | Method page and chronology dashboard at current main; structured P inventory has no 610→616 rows | P=616 published; row-level crosswalk pending | partially_reconciled |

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
| Migration-contract P checkpoint → current-main published page | 609 | 616 | +7 | Partially reconciled; published through 21 Dec, detailed P crosswalk pending |
| Historical P checkpoint → current-main published page | 608 | 616 | +8 | Partially reconciled; published through 21 Dec, detailed P crosswalk pending |

The supported +1 from P=608 to P=609 is the Berislav death: event/death date 20 December, first reported by Kherson Regional Military Administration head Oleksandr Prokudin on 21 December at 11:26 Kyiv time. P=609 is the last fully crosswalked checkpoint through 20 December.

The current main Method page and chronology dashboard subsequently publish P=610 through 20 December and P=616 through 21 December. The published +7 from P=609 to P=616 comprises: +1 Artur Avagyan, whose incident is dated 20 December and whose hospital death was reported on 21 December; and six deaths in four separate incidents on 21 December. The Method page explicitly excludes the disputed third Sloviansk utility-worker death. These seven published additions correspond to the five new incident identities and +7 D documented in the preservation comparison.

However, the pinned 223-row P checkpoint inventory still ends at the 608→609 transition. It contains no 609→610 or 610→616 rows and no dedicated crosswalk for these seven additions. Accordingly, P=616 is a real published page claim and is included as the current-main P value in this arithmetic report, but its migration reconciliation status is PARTIALLY_RECONCILED until a row-level P crosswalk and refreshed inventory are prepared. Do not call P=609 the current published total; retain it as the last fully crosswalked checkpoint. Do not infer P=616 solely from D: its basis is the separately published Method-page source narrative, with the missing structured crosswalk explicitly flagged.

## 4. Raw differences are not case allocations

For orientation only, the raw arithmetic differences are:
- Historical export snapshot: D−P = 50.
- Migration-contract snapshot: D−P = 50.
- Current-main published D/P comparison: 666−616 = 50. The P=616 publication is only partially reconciled to the migration inventory.

These are non-operative reconciliation signals only. They are not counts of identifiable missing, excluded, unresolved or accepted deaths; they are not A; and they cannot be allocated to incidents, people or cohorts. The current-main D/P difference of 50 uses the Method page's published P=616, while the migration P inventory remains crosswalked only through P=609. That distinction must remain visible until the 609→616 evidence is reconciled.

No balancing adjustment is permitted. The two P-membership indeterminacies, the Sviatoshynsky attribution exception, Izium pending scope, partial-inclusion remainders and unmatched public components remain represented separately.

## 5. Evidence and reproducibility

Primary report inputs:
- `MIGRATION-SOURCE-PIN-REPORT-2026-12-22.md`.
- `MIGRATION-INCIDENT-PRESERVATION-REPORT-2026-12-22.md`.
- `MIGRATION-HISTORICAL-P-INVENTORY-REPORT-2026-12-22.md`.
- `MIGRATION-PARTIAL-INCLUSION-REPORT-2026-12-22.md).
- `MIGRATION-EXCEPTION-AND-INDETERMINACY-REPORT-2026-12-22.md).
- `MIGRATION-DELAYED-DEATH-TIMING-REPORT-2026-12-22.md).
- `P-608-609-BRIDGE-2026-12-21.md) and its incident crosswalk.

Read-only checks:
- D independently summed from JSON and CSV at all three source snapshots; both formats agree.
- Incident preservation comparison confirms 286/286 baseline IDs retained and zero shared-record field changes.
- Five new current-main incident IDs account for +7 D.
- P=608→609 is supported by a separately pinned bridge and one incident crosswalk.
- Current main's Method page and chronology dashboard publish P=616 through 21 Dec, citing the seven later deaths.
- The 22 Dec extension now supplies the missing 609→610 (+1) and 610→616 (+6) transitions. Five accepted incident components total +7 deaths; one disputed third Sloviansk claim is explicitly excluded. The incremental 609→616 path is reconciled; the older cumulative P composition remains partial.
- A remains null in every comparison row.

## 6. Acceptance status and non-change

- Nine arithmetic rows: present (three measures across three snapshot pairs).
- D, A and P: separate definitions, scopes, values and certification states.
- Unknown/uncomputed values: null; no coercion to zero.
- Reconciliation: D and the historical 608→609 P bridge reconciled; P=608→609 and 609→616 increments are reconciled; cumulative historic composition remains partial; A remains not_comparable.
- Independent review: pending.
- Machine-readable RPT-09 acceptance: NOT_RUN; proposed schema/runner remains a separate gate.

No canonical incident, source, revision, scope decision, public checkpoint, D/A/P value, validator, export, dashboard, chronology, Ladder or Black Square was changed by preparing this report. The report records the P=616 publication already present in current main; it does not create that publication or certify its missing row-level crosswalk.
