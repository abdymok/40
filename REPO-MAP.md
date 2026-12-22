# Repository map and data handover

**Last verified:** 22 December 2026.

This map records the current roles of the principal repositories. It is not authorization to move, rename, delete or archive anything.

For the canonical-versus-generated data rules and publication snapshot boundaries, see [DATA-CONTRACT.md](DATA-CONTRACT.md).

## Current repository roles

| Repository | Role | Current rule |
|---|---|---|
| [`40`](https://github.com/abdymok/40) | Public chronology, evidence pages and canonical fatality incident ledger | Chronology HTML and `fatality-ledger/incidents.json` are authoritative for those records. Preserve all public paths. |
| `ukraine-war-register` | Private observation and source-inventory working register | Monthly observation JSONL and versioned source inventory are canonical for the observation layer. The repository is private and is not a public data endpoint. |
| [`the-ladder`](https://github.com/abdymok/the-ladder) | Public Ladder illustration and generated publication data | All files under `data/exports/ladder/` are generated from pinned canonical inputs. Current publication: `2026-12-21-r3`, based on the 20 December snapshot. |
| [`ukraine-war-roll`](https://github.com/abdymok/ukraine-war-roll) | Canonical Roll illustration | Keep separate from the chronology and source records. |
| [`mural`](https://github.com/abdymok/mural) | The Wall — visual archive | Separate archive/navigation view; not a consumer of the Ladder observation feeds. |
| [`ukraine_war_atlas`](https://github.com/abdymok/ukraine_war_atlas) | Geographic atlas | Keep its geographic data and publication workflow separate from the chronology and fatality ledger. |
| `abdymok-master-context` | Private cross-project context repository | Keep private; do not publish a public link. |

## Snapshot boundary

The Ladder's current r3 publication uses source inventory v1.6 (676 entries), captured 20 December and pinned to chronology commit `2a8a1b427df3280851151e0baef2b522c933884c`. The chronology's `main` head has since advanced to `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` (22 December verification). Current main contains 291 fatality incidents, D=666 and published P=616 through 21 December. The Ladder and Black Square r3 publications remain pinned to the earlier 285-incident, D=658, P=608 snapshot; neither is a live mirror of later chronology or fatality-ledger changes.

The private register's current branch head may include operational updates beyond the source commit used to generate a publication. Use the manifest's exact source pins, not the branch head alone, to identify a dataset's provenance.

## Operating rules through 31 December 2026

1. Preserve current public URLs, file paths, archive pages, identifiers and historical releases.
2. Do not rename or move repositories or datasets, consolidate repositories, or delete duplicate views before 31 December.
3. Update canonical sources first; regenerate publication exports from pinned sources; update the manifest and current pointer together.
4. Every public view must identify its exact release, source snapshot and date. Do not silently fetch mutable `main`.
5. Keep working records, approved records, review records and public releases distinct.
6. Do not infer missing evidence, casualty attribution, asset identity or geographic precision.

## Closure

From 1 January 2027, daily publication work stops. The chronology, Ladder, Black Square, Kyiv, Interrupted and other project pages remain available as closed historical resources. Closure does not authorize deletion, blanking or breaking existing URLs.
