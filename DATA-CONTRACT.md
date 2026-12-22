> **Operational handoff:** [P0 merge record, exact source pins, CI runs, and P1–P3 restart instructions](https://github.com/abdymok/40/blob/main/DATA-MODEL-HANDOFF-2026-12-21.md). Read this before continuing data-model work.

# Data contract: ukraine@war chronology, observations and publications

**Verified:** 22 December 2026  
**Publication covered:** The Ladder release `2026-12-21-r3`, generated from the pinned 20 December source snapshot.

This document defines which records are authoritative, which are derived, and what a published count means. It does not authorize repository moves, record rewrites or changes to the project's evidence rules.

## 1. Canonical records

| Data layer | Canonical source | Meaning |
|---|---|---|
| Chronology and source evidence | This repository's active chronology and monthly archive HTML pages | Historical record of dated, source-checked entries. |
| Fatality incidents | [`fatality-ledger/incidents.json`](fatality-ledger/incidents.json), with [schema](fatality-ledger/incident.schema.json) | Canonical incident-level fatality records and their evidence/revision histories. |
| Infrastructure observations | Monthly observation JSONL files in the private research register | Canonical row-level classifications derived from chronology entries. |
| Chronology source inventory | Versioned inventory JSONL in the private research register | Extracted entry text, links, IDs and source-page provenance used to validate observation rows. |
| Public Ladder data | Versioned JSON exports in [`the-ladder/data/exports/ladder/`](https://github.com/abdymok/the-ladder/tree/main/data/exports/ladder) | Generated publication inputs. They are not independently edited canonical records. |
| Fatality CSV | [`fatality-ledger/incident-ledger.csv`](fatality-ledger/incident-ledger.csv) | Generated convenience export; the JSON ledger remains authoritative. |

The observation register is a private working repository. Its existence and role do not make it a public data endpoint. The Ladder repository contains the published generated datasets and their provenance.

## 2. Current published snapshot

The current Ladder publication is **2026-12-21-r3**, generated on 21 December from the pinned **20 December** source snapshot.

| Measure | Published snapshot |
|---|---:|
| Fatality incident records | 285 |
| Documented deaths in the working ledger | 658 |
| Accepted incident contribution in the Ladder export | 658 |
| Public minimum | 608 through 20 December |
| Arithmetic difference | 50 |
| October–December infrastructure observations | 1,388 |
| Approved infrastructure observations | 1,342 |
| Infrastructure observations held for review | 46 |
| December observations | 297 (261 approved; 36 review) |
| Source inventory | 676 entries, v1.6 |

Observation rows are not unique-site counts. Review rows remain in the data for audit but are excluded from approved-only totals. Injuries are outside the project's observation and fatality counts.

The 50-death arithmetic difference is not an identified list of deaths and must not be presented as one. Documented deaths, accepted ledger contribution and the historical public minimum are separate measures.

## 3. Snapshot boundary and freshness

The Ladder release's inventory v1.6 was captured on 20 December 2026 and pins chronology commit `2a8a1b427df3280851151e0baef2b522c933884c`. The Ladder release manifest records the corresponding observation JSONL blob hashes and the fatality-ledger source blob.

The chronology in `40/main` has since changed; its 22 December head at the time of this verification is `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`. The 20 December inventory and Ladder release must therefore be treated as a dated snapshot, not as a live mirror of every later change to `40/main`. Current main contains 291 fatality incident records and 666 documented deaths; its Method page publishes P610 through 20 December and P616 through 21 December. The Ladder r3 snapshot remains 285 incidents, D=658 and P=608. Its legacy `accepted_incident_contribution` field is not a certified v2 A value. Do not quote the v1.6 entry count as the current chronology count.

Before a later publication, refresh and validate the source inventory against the current chronology, reconcile eligible new observation rows, regenerate the exports and update the publication pointer and manifest together. A newer chronology commit alone does not silently update an older publication.

## 4. Generated publication contract

The Ladder page loads versioned files from `data/exports/ladder/` and the pinned inventory from `data/inventory/`. The authoritative publication pointer is [`current.json`](https://github.com/abdymok/the-ladder/blob/main/data/exports/ladder/current.json); the release manifest records source pins, dataset versions, row counts and SHA-256 hashes for served files.

Generated files must be reproducible from their pinned canonical inputs. They must not be edited independently. A new publication receives a new release identifier; previously published files and URLs remain available as audit snapshots.

The Ladder CI data-contract check verifies the pointer, manifest hash, file hashes, dataset counts, inventory count and page release pin. The browser smoke test separately checks the rendered page.

## 5. Stable identifiers and evidence

- Chronology `entry_id`, observation `observation_id`, fatality `incident_id`, source IDs and revision IDs are stable identifiers. Corrections do not silently rename or reuse them.
- Observation evidence text must remain traceable to the pinned chronology entry. Supplementary source material must be distinguishable from links cited directly in that entry.
- An observation and a fatality incident are separate records. A relationship must be supported; absence of a link is not evidence that either record is missing.
- Event date, report date, death date and ledger-effective date are different concepts and must not be conflated.
- Classification uncertainty is retained for review; fields are not guessed merely to eliminate blanks.

## 6. Change control through closure

The daily project runs through 31 December 2026 inclusive. Until then, preserve existing repository paths, public URLs, archive pages, IDs and historical releases. Do not move or delete duplicate files as a cleanup shortcut. Any schema migration must be additive, validated, reviewable and separately approved.

From 1 January 2027, the project becomes a closed historical resource. Closure does not mean deletion, blanking, or breaking the chronology, Ladder, Black Square, Kyiv, Interrupted or their published data.
