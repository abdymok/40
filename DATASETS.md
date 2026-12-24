# Dataset map

**Last verified:** 22 December 2026  
**Publication snapshot:** The Ladder `2026-12-21-r3`, built from the 20 December source snapshot.

For the authoritative division between canonical records and generated publication files, see [DATA-CONTRACT.md](DATA-CONTRACT.md).

## Canonical sources

| Layer | Canonical file or repository location | Notes |
|---|---|---|
| Chronology | Active and monthly archive HTML pages in this repository | Dated, source-checked chronology. The live `main` branch may be newer than a downstream publication snapshot. |
| Fatality ledger | [`fatality-ledger/incidents.json`](fatality-ledger/incidents.json) | Canonical incident-level JSON; schema and validator are alongside it. |
| Infrastructure observations | Monthly observation JSONL files in the private research register | Canonical row-level observation records; the private register is not a public data endpoint. |
| Source inventory | Versioned inventory JSONL in the private research register | Pins chronology entry text, source links, IDs and ordering for observation validation. |
| Ladder publication | [`abdymok/the-ladder`](https://github.com/abdymok/the-ladder) | Generated, versioned publication files and their manifest. |
| Fatality CSV | [`fatality-ledger/incident-ledger.csv`](fatality-ledger/incident-ledger.csv) | Derived convenience export; not a replacement for the JSON master. |

## Current published snapshot

The Ladder release `2026-12-21-r3` contains:

- 285 fatality incidents and 658 documented deaths in the working ledger;
- accepted incident contribution of 658 in the current Ladder export;
- public minimum of 608 through 20 December 2026;
- 1,388 infrastructure observations: 1,342 approved and 46 held for review;
- 297 December observations: 261 approved and 36 held for review;
- source inventory v1.6: 676 entries, captured 20 December.

These are snapshot figures, not live totals. The 50-death difference between 658 and 608 is arithmetic only, not an identified list of deaths.

## Chronology archive indexes

The files `articles/critical-infrastructure-archive-index-2026-10.json`, `...-11.json` and `...-12.json` are lazy-loading pointer indexes for the monthly HTML archives. They are not normalized damage datasets, unique-site inventories or inputs to The Ladder.

## Snapshot boundary

Inventory v1.6 and the Ladder r3 publication pin chronology commit `2a8a1b427df3280851151e0baef2b522c933884c`. The current `40/main` head at this verification is `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, which includes subsequent chronology changes. Current main contains 291 fatality incident records and 666 documented deaths; the Method page publishes P610 through 20 December and P616 through 21 December. The Ladder r3 release remains a frozen 285-incident, D=658, P=608 snapshot. Its legacy `accepted_incident_contribution` field is not a certified v2 A value. Therefore v1.6's 676 entries must not be described as the latest chronology count. Refresh the inventory and reconcile new observations before the next publication.

## Preservation

Keep monthly observation streams separate. Preserve historical releases and existing public paths. Do not rename, move or delete data before the 31 December project close. Closure preserves the pages and records as historical resources.
