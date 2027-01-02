# Dataset map

**Verified:** 2 January 2027  
**Current public CSV snapshot:** 1 October–30 December 2026  
**Current Ladder publication:** `2026-12-31-r1`
**Kyiv alert cutoff:** 31 December 2026, 23:59:59 Kyiv time — 552 completed intervals; 18 days, 0 hours, 28 minutes, 52 seconds. Later January intervals are excluded.

For file selection and column definitions, start with the [dataset guide](datasets/README.md).

## Current combined public CSVs — 30 December snapshot

- [reported-fatalities.csv](datasets/2026-10-01_to_2026-12-30/reported-fatalities.csv) — 356 incident or residual records, containing 768 documented deaths.
- [physical-damage-observations.csv](datasets/2026-10-01_to_2026-12-30/physical-damage-observations.csv) — 998 chronology-derived observations: 943 approved and 55 held for review.

The [30 December release README](datasets/2026-10-01_to_2026-12-30/README.md) records the cutoff, source basis, counts and limitations. The fatality CSV is exported from the canonical incident ledger. The damage CSV is a chronology-derived reconciliation checklist, not a unique-site count or the canonical asset-level register.

The 31 December published baseline contained 353 records, 760 documented deaths, 1,007 source records and 446 revisions, including 673 deaths in records classified wholly as civilian, with a provisional public minimum of at least 703 through 30 December. The 2 January reconciliation draft on branch `reconciliation-2027-01` now contains 356 records, 768 documented deaths, 1,023 source records and 453 revisions, including 679 deaths in records classified wholly as civilian; the public minimum is at least 709 through 30 December. The Dec. 5 Izium freight-forwarder death was reclassified as civilian on 2 January and added to P without changing D. The Dec. 22 Zaporizhia aggregate was revised from six to seven deaths on the basis of the 23 December SES update reported by Ukrainska Pravda; D increases by one and P is unchanged. The 22 December Bohdanivka death is included in P under SOP section 101 because no source identifies the person as military; the victim-level status remains unresolved. Two deaths from the 27 December Sloviansk airstrikes are also included after the late recovery of another resident's body; individual victim-level status remains unresolved. See [Stage 414](fatality-ledger/STAGE-414-SLOVIANSK-LATE-FATALITY-2027-01-02.md). A separate report identifies a 55-year-old civilian woman in the same evening's casualty set, but her inclusion in the aggregate is unresolved; she is counted once in P and no eighth death is inferred. The 30 December CSV is a draft reconciliation export until the 14 January publication. Accepted incident contribution A remains NOT_COMPUTED; do not infer it from the visual mark count or the wholly-civilian subtotal.

## Canonical records and derived exports

| Layer | Canonical file or location | Notes |
|---|---|---|
| Chronology | Active and monthly archive HTML pages | Source-linked historical record; a dated dataset snapshot may have an earlier cutoff. |
| Fatality ledger | [fatality-ledger/incidents.json](fatality-ledger/incidents.json) | Canonical incident-level JSON master and revision history. |
| Current ledger CSV | [fatality-ledger/incident-ledger.csv](fatality-ledger/incident-ledger.csv) | Deterministic convenience export of the canonical JSON master. |
| Public fatality CSV | [30 December reported-fatalities.csv](datasets/2026-10-01_to_2026-12-30/reported-fatalities.csv) | 355-row reconciled draft export; not a replacement for the JSON ledger. |
| Public damage CSV | [30 December physical-damage-observations.csv](datasets/2026-10-01_to_2026-12-30/physical-damage-observations.csv) | 998-row chronology-derived checklist; not a unique-site inventory or the canonical asset-level register. |
| Infrastructure observations | Monthly observation JSONL files in the private research register | Private canonical row-level register. The 31 December v1.11 observation snapshot contains 1,537 observations (1,448 approved, 89 review) and remains immutable on the [inventory-refresh-2026-12-31 branch](https://github.com/abdymok/ukraine-war-register/tree/inventory-refresh-2026-12-31). The v1.12 source-inventory candidate adds no observation rows. Repository main still has older v1.6 documentation/data. Not a public endpoint. |
| Source inventory | Versioned inventory JSONL in the private research register | Pins chronology text, source links, IDs and ordering. The immutable 31 December v1.11 inventory contains 801 entries. A v1.12 candidate with 802 entries is prepared on the [inventory-refresh-2027-01-02 branch](https://github.com/abdymok/ukraine-war-register/tree/inventory-refresh-2027-01-02); it preserves all prior IDs and source-order values, adds the Novomykolaivka entry and refreshes three entry payloads. The candidate is not frozen; recut from final approved main-branch HTML before the 14 January release. |
| Ladder publication | [abdymok/the-ladder](https://github.com/abdymok/the-ladder) | Generated, versioned publication; see its [current pointer](https://github.com/abdymok/the-ladder/blob/main/data/exports/ladder/current.json) and [manifest](https://github.com/abdymok/the-ladder/blob/main/data/exports/ladder/manifest.json). |

The public damage CSV and private observation register have different structures and purposes. Their row counts are not interchangeable. The 30 December public damage CSV extends the 956-observation 23 December snapshot with 43 new record IDs from 24–30 December and removes one earlier observation.

## Historical snapshots

The 23 December release remains available unchanged:

- [23 December reported-fatalities.csv](datasets/2026-10-01_to_2026-12-23/reported-fatalities.csv) — 307 incident or residual records.
- [23 December physical-damage-observations.csv](datasets/2026-10-01_to_2026-12-23/physical-damage-observations.csv) — 956 observations, 50 held for review.

The [23 December release README](datasets/2026-10-01_to_2026-12-23/README.md) controls that historical snapshot. Earlier 20 December and loose root-level files are retained for provenance; they are not the current public pair.

## Interpretation rules

- One fatality row is an incident or separately reported residual toll, not necessarily one person. Sum `documented_deaths` only after checking status, overlap notes and the canonical ledger.
- A damage row is an observation, not a unique site, facility or attack. Grouped chronology entries may describe multiple assets or locations.
- The 30 December damage CSV is a chronology-derived checklist. Its `approved` and `held for review` labels do not replace asset-level review in the private canonical register.
- The Ladder's D (documented deaths), A (accepted incident contribution) and P (public minimum) are distinct. A remains NOT_COMPUTED in release `2026-12-31-r1`.
- The release is not a complete national census or independent verification of every claim. Injuries are excluded from the fatality CSV. Blank or `not stated` fields must not be filled by inference.

For geography, see the [overview](articles/overview.html#geography). For unresolved cases and declared limits retained at close, see the [31 December closeout list](articles/open-items-2026-12-31.html).