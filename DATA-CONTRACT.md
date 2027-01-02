> **Historical handoff:** The [21 December P0/P1 data-model handoff](DATA-MODEL-HANDOFF-2026-12-21.md) is retained as provenance, not as a current restart instruction. The final published snapshot and post-close rules below supersede its 20 December baseline.

# Data contract: ukraine@war chronology, observations and publications

**Verified:** 1 January 2027  
**Publication covered:** The Ladder release `2026-12-31-r1`, published 31 December from the 30 December source snapshot.

This document defines which records are authoritative, which are derived, and what a published count means. It does not authorize repository moves, record rewrites or changes to evidence rules.

## 1. Canonical records

| Data layer | Canonical source | Meaning |
|---|---|---|
| Chronology and source evidence | Active chronology and monthly archive HTML pages | Historical record of dated, source-attributed entries. |
| Fatality incidents | [`fatality-ledger/incidents.json`](fatality-ledger/incidents.json), with [schema](fatality-ledger/incident.schema.json) | Canonical incident-level records and evidence/revision histories. |
| Infrastructure observations | Monthly observation JSONL files in the private research register | Canonical row-level classifications derived from chronology entries. |
| Chronology source inventory | Versioned inventory JSONL in the private research register | Extracted entry text, links, IDs and source-page provenance. |
| Public Ladder data | Versioned JSON exports in [`the-ladder/data/exports/ladder/`](https://github.com/abdymok/the-ladder/tree/main/data/exports/ladder) | Generated publication inputs, not independently edited canonical records. |
| Fatality CSV | [`fatality-ledger/incident-ledger.csv`](fatality-ledger/incident-ledger.csv) | Generated convenience export; JSON remains authoritative. |
| Public damage CSV | [30 December dated snapshot](datasets/2026-10-01_to_2026-12-30/physical-damage-observations.csv) | Chronology-derived checklist, not a unique-site inventory or the private canonical asset-level register. |

The observation register is private and is not a public data endpoint. The Ladder repository contains generated publication datasets and their provenance.

## 2. Current published snapshot

The current Ladder publication is **`2026-12-31-r1`**, published 31 December from the **30 December 2026** source snapshot. The [current pointer](https://github.com/abdymok/the-ladder/blob/main/data/exports/ladder/current.json) and [manifest](https://github.com/abdymok/the-ladder/blob/main/data/exports/ladder/manifest.json) are authoritative for release ID, pins, hashes and row counts.

| Measure | Published snapshot |
|---|---:|
| Fatality incident records | 353 |
| Documented deaths (D) | 760 |
| Accepted incident contribution (A) | NOT_COMPUTED |
| Provisional public civilian minimum (P) | ≥703 through 30 December |
| Arithmetic difference (D−P) | 57; not an identified list of people |
| Private infrastructure observations | 1,537 |
| Approved private observations | 1,448 |
| Private observations under review | 89 |
| Source inventory | v1.11 immutable: 801 entries; v1.12 candidate: 802 entries, not frozen |

The ledger also records 673 deaths in records classified wholly as civilian. This is a separate subtotal, not A and not a replacement for P. The 760 documented deaths include mixed, non-combatant and unresolved classifications.

The separate public chronology-derived damage CSV contains **998 observations** (943 approved, 55 held for review). It extends the 956-row 23 December historical snapshot with 43 new record IDs from 24–30 December and removes one earlier observation. It is a checklist derived from chronology entries, not the canonical asset-level register. Its row count must not be compared one-for-one with the private register's 1,537 observations.

The 753 individual red marks and one aggregate symbol in The Black Square are a legacy visual display selection, not accepted v2 allocations and not a calculation of A.


## 2A. January reconciliation candidate (branch only; not yet published)

The 31 December release above remains the published baseline. Following source review on 2 January, the draft reconciliation on branch `reconciliation-2027-01` has the following candidate figures for the same closed event window:

| Measure | January reconciliation candidate |
|---|---:|
| Fatality incident records | 356 |
| Documented deaths (D) | 768 |
| Accepted incident contribution (A) | NOT_COMPUTED |
| Provisional public civilian minimum (P) | ≥709 through 30 December |
| Arithmetic difference (D−P) | 59; not an identified list of people |
| Wholly-civilian ledger subtotal | 679 |
| Source records | 1,023 |
| Revisions | 453 |

The change from the published baseline consists of three new incident records (three Chabany deaths already included in P, one Dec. 27 Novomykolaivka death added to P, and two Dec. 27 Sloviansk deaths added to P), a one-death upward revision to the Dec. 11 Zaporizhia municipal-bus incident, and a Jan. 2 scope reclassification of the Dec. 5 Izium death as civilian after the prosecutor identified the victim as a 46-year-old freight forwarder. The Chabany backfill therefore increases D but not P; the Izium reclassification adds one to P and the wholly-civilian subtotal without changing D. The Dec. 22 Zaporizhia aggregate was revised from six to seven deaths on the basis of the 23 Dec Ukrainska Pravda report citing the State Emergency Service; this adds one to D but not P. A separate report identifies a 55-year-old civilian woman in the same evening's casualty set, but her inclusion in the seven-death aggregate is unresolved. She is counted once in P; no eighth death is inferred. The Bohdanivka death is included in P under SOP section 101 because the sources report one death and do not identify the person as military; the victim-level status remains unresolved. The 30 December public damage CSV and private observation-register figures are unchanged. The current HTML chronology has 802 unique article IDs (three project notices, two contextual 30 September entries and 797 in-window event entries). The private v1.11 source inventory remains the immutable 801-entry 31 December snapshot. A v1.12 candidate with 802 entries is prepared on the [inventory-refresh-2027-01-02 branch](https://github.com/abdymok/ukraine-war-register/tree/inventory-refresh-2027-01-02); it preserves all 801 prior IDs/source-order values, adds the Novomykolaivka entry and refreshes three entry payloads. No observation rows changed. It is not frozen; recut from final approved main-branch HTML before 14 January. The Bohdanivka death is included in P under SOP section 101 because no source identifies the person as military; victim-level status remains unresolved. The two Sloviansk deaths are included under SOP section 101 after the 31 December recovery report; individual victim-level status remains unresolved. See [Stage 414](fatality-ledger/STAGE-414-SLOVIANSK-LATE-FATALITY-2027-01-02.md) and [Stage 413](fatality-ledger/STAGE-413-BOHDANIVKA-COUNTING-RULE-2027-01-02.md). These candidate values are not the served Ladder release; publication remains scheduled for 14 January after the final gates.

## 3. Snapshot boundary and provenance

The Ladder release manifest pins:

- Fatality ledger: `abdymok/40`, branch `main`, commit `eb442a6b2a65cb093cdb0a3cb558cc0cc32d9d80`, path `fatality-ledger/incidents.json`.
- Private observation register: `abdymok/ukraine-war-register`, branch `inventory-refresh-2026-12-31`, commit `cb1e1a21c85b2fe12fa8793587bb7dbe4b71085b`.
- Source inventory: `data/inventory/source-inventory-v1.11.jsonl`, 801 entries, blob `cc4b44c804591ebf178ec3ad8ff791cc07fc493e`.
- Chronology snapshot: 30 December 2026; fatality ledger and inventory source pins are recorded separately in the manifest.

The Ladder release is a dated, pinned publication, not a live mirror of every later chronology change. The chronology-derived public damage CSV is a separate 30 December checklist. A newer chronology commit does not silently update either publication.

The manifest records SHA-256 hashes for every served dataset and the inventory file. Use the manifest and current pointer, not a branch head alone, to identify the release actually served.

## 4. Generated publication contract

The Ladder page loads versioned files from `data/exports/ladder/` and the pinned inventory from `data/inventory/`. The authoritative publication pointer is [`current.json`](https://github.com/abdymok/the-ladder/blob/main/data/exports/ladder/current.json); the release manifest records source pins, dataset versions, row counts and SHA-256 hashes.

Generated files must be reproducible from pinned canonical inputs and must not be edited independently. A new publication receives a new release identifier; previous files and URLs remain available as audit snapshots.

The Ladder CI data-contract check verifies the pointer, manifest hash, file hashes, dataset counts, inventory count and page release pin. The browser smoke test separately checks the rendered page.

## 5. Stable identifiers and evidence

- Chronology `entry_id`, observation `observation_id`, fatality `incident_id`, source IDs and revision IDs are stable. Corrections do not silently rename or reuse them.
- Observation evidence text remains traceable to the pinned chronology entry. Supplementary sources are distinguished from links cited directly in that entry.
- An observation and a fatality incident are separate records. A relationship must be supported; absence of a link does not prove either record is missing.
- Event date, report date, death date and ledger-effective date are different concepts and must not be conflated.
- Classification uncertainty is retained for review; fields are not guessed merely to eliminate blanks.

## 6. Post-close change control

The event window closed on 31 December 2026 at 23:59:59 Kyiv time. Bounded reconciliation runs from 1–13 January 2027; the first post-close publication snapshot is scheduled for 14 January. The January pass may correct or reconcile information about events already within scope. It does not reopen daily reporting or add post-cutoff events.

After the 14 January freeze, follow the correction policy in [SOP.md](SOP.md): factual corrections must be evidence-backed, dated and logged; they do not silently rewrite the frozen release. Preserve prior snapshots, public paths, IDs and source history. Do not delete or move duplicate files as a cleanup shortcut.

A remains NOT_COMPUTED unless a separately reviewed and validated calculation is published. Do not substitute the wholly-civilian ledger subtotal or visual mark count for A.