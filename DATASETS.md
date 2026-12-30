# Dataset map

**Updated:** 30 December 2026  
**Latest combined public CSV snapshot:** 1 October–23 December 2026. The fatality ledger has since been reconciled through 29 December; its current canonical files are `fatality-ledger/incidents.json` and `fatality-ledger/incident-ledger.csv` (349 records, 755 documented deaths, 999 source records, 442 revisions; 668 deaths in wholly civilian records).

For a newcomer choosing the right files, start with the [dataset guide](datasets/README.md). It identifies the two current CSVs, defines every column, and labels older loose and duplicate-named files without deleting them.

## Latest combined public CSVs — 23 December snapshot

Use these two files from the dated 23 December release directory:

- [reported-fatalities.csv](datasets/2026-10-01_to_2026-12-23/reported-fatalities.csv) — 307 fatality incident/residual records.
- [physical-damage-observations.csv](datasets/2026-10-01_to_2026-12-23/physical-damage-observations.csv) — 956 damage observations.

The 23 December release README records that snapshot's counts, status breakdowns, decisions and limitations: [23 December 2026 release](datasets/2026-10-01_to_2026-12-23/README.md).

## Canonical records and derived exports

| Layer | Canonical file or location | Notes |
|---|---|---|
| Chronology | Active and monthly archive HTML pages | Source-linked chronology; main branch may be newer than a dated dataset snapshot. |
| Fatality ledger | [fatality-ledger/incidents.json](fatality-ledger/incidents.json) | Canonical incident-level JSON master; reconciled through Dec. 29 to 349 records and 755 documented deaths. |
| Current ledger CSV | [fatality-ledger/incident-ledger.csv](fatality-ledger/incident-ledger.csv) | Deterministic export of the current JSON master; 349 incident rows. |
| Historical release fatality CSV | [23 December reported-fatalities.csv](datasets/2026-10-01_to_2026-12-23/reported-fatalities.csv) | 307-row snapshot through Dec. 23; it does not include the Dec. 24 reconciliation. |
| Damage CSV | [23 December physical-damage-observations.csv](datasets/2026-10-01_to_2026-12-23/physical-damage-observations.csv) | Dated publication observations; not a unique-site inventory. |
| Infrastructure observations | Monthly observation JSONL files in the private research register | Private canonical row-level register; not a public data endpoint. |
| Source inventory | Versioned inventory JSONL in the private research register | Pins chronology text, source links, IDs and ordering for observation validation. |
| Ladder publication | [abdymok/the-ladder](https://github.com/abdymok/the-ladder) | Separate generated, versioned publication and manifest. |

## Dated additions

### 23 December 2026 — publication snapshot and status vocabulary

This dated addition records the 23 December publication state without replacing or deleting the earlier map. The public pair is `reported-fatalities.csv` (307 records) and `physical-damage-observations.csv` (956 observations). The damage status value is exactly `held for review` (43 rows), not `held`. The release README is the controlling snapshot note for counts, limitations and decisions.

## Preservation and status

Older loose CSVs, the “(1)” duplicate-named files, and the 20 December dated snapshot remain in place as historical working artifacts. They are not the current publication pair. Do not rename, move or delete them before or at the 31 December close; preserve existing public paths.

The 23 December release contains 43 damage observations held for review. Their held status is retained; they are not promoted to approved merely to simplify publication. See the [open-items list for the 31 December close](articles/open-items-2026-12-31.html).
