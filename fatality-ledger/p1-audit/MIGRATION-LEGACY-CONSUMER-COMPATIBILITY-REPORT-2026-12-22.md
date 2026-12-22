# Migration legacy-consumer compatibility preflight — 22 December 2026

Status: prepared as a read-only preflight; full compatibility certification is NOT_RUN. This report identifies the current legacy export contract and the downstream publication snapshots that must be preserved or deliberately refreshed after a separately approved migration release.

## 1. Canonical source and proposal-branch pins

| Snapshot | Commit | incidents.json blob | incident-ledger.csv blob | Incidents | D | P |
|---|---|---|---|---:|---:|---:|
| Migration-contract branch snapshot | `813c45758ad3189427a41ec732064dcecc67ecba` | `f3a17c958a1265c94e7848706a2428b5197d1ac7` | `392fb40e260955c85e3c509472a0ee72895cdafd` | 286 | 659 | 609 through 20 Dec |
| Current `main` snapshot | `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` | `d3d14459599ef778f5c869629a47695444918567` | `6ae7bc4ba7110af650bd4f1d4d14dd75fb93fec9` | 291 | 666 | P610 through 20 Dec; P616 through 21 Dec |

The proposal branch deliberately retains the 286-row migration-contract snapshot. It is not the current source snapshot: current main has five additional incident IDs and seven additional documented deaths. Before any migration dry-run, the source pin must be refreshed to the exact then-current main commit. Current main's Method page publishes P610 through 20 Dec and P616 through 21 Dec. The separate P-609-616 crosswalk on the proposal branch itemizes the +7 increment; it does not change current-main records or pages. A is not computed in the P1 v2 proposal.

## 2. The 40 public-site outputs

| Consumer/output | Proposal-branch Git blob | Compatibility observation |
|---|---|---|
| `index.html` | `a0baa13b6ff43a0626aa0e10585329ec7af49c6b` | Static landing page; no direct incidents.json or CSV reference |
| `articles/critical-infrastructure-damage.html` | `440d22c719ecee69ad4e7be74840677d4c5e07cf` | Static chronology page; no direct incidents.json or CSV reference |
| `articles/critical-infrastructure-archive.html` | `bd31d3fd4e014dfe1dc58558bd7da6018a37cd47` | Static archive page |
| `method/index.html` | `aaff31049923104d0550030ee1cbf4bb678ad3aa` | Contains the public `incident-ledger.csv` link |
| `fatality-ledger/incidents.json` | `f3a17c958a1265c94e7848706a2428b5197d1ac7` | Legacy incident JSON export |
| `fatality-ledger/incident-ledger.csv` | `392fb40e260955c85e3c509472a0ee72895cdafd` | Legacy CSV export |
| `fatality-ledger/daily-totals.csv` | `491c5ed2ff9d9665185157f286b9ef6cfac3f77a` (proposal branch) / `a5b43feceb2947ed7adb1dc553fd7db6b365aa41` (main) | Derived daily totals; both snapshots reproduce from their own incident JSON |

The six original public-site/export blob IDs above are identical on the schema proposal branch and its migration-contract base. The proposal-branch daily-totals export was separately corrected to match its pinned 286-record JSON; production main and its 291-record export were not modified. The method page's CSV link is a compatibility requirement: retain the path, header/column meanings, data types, null/empty handling and row semantics until a separately approved consumer migration. The chronology and archive are static HTML snapshots, not live JSON consumers.

### Daily totals export and v1 tooling

- Current-main `fatality-ledger/daily-totals.csv` blob `a5b43feceb2947ed7adb1dc553fd7db6b365aa41` reproduces exactly from current-main `incidents.json` blob `d3d14459599ef778f5c869629a47695444918567`: 291 incident records, 666 deaths across 74 incident dates.
- The migration-contract proposal branch intentionally pins the older 286-record / 659-death source. Its predecessor daily-totals file was stale (71 rows and incorrect Dec. 16/18/19/20 totals). The corrected proposal-branch export is blob `491c5ed2ff9d9665185157f286b9ef6cfac3f77a`, with 73 incident dates and exact parity against that branch's 286-record JSON. Production `main` was not modified.
- `scripts/export_daily_totals.py` and `tests/test_export_daily_totals.py` provide deterministic aggregation and parity checks; the fatality-ledger workflow checks the export against the checked-out snapshot.
- Existing `scripts/validate_fatality_ledger.py` and `scripts/export_fatality_ledger.py` remain v1 consumers of the legacy incident JSON/CSV contract. The daily-total exporter is also a v1 projection; none is a v2 compatibility adapter.
- `scripts/check_chronology.py`, `validate-chronology.yml` and `pages.yml` preserve the static chronology, archive and Method-page interfaces. These workflows do not certify a v2 migration.


## 3. Downstream visualization snapshots

### The Ladder

- Current main release pointer: `data/exports/ladder/current.json`, blob `a3cd9ba6333d9ee171121b0429b54066a49d34d1`.
- Manifest: blob `3b5744f9108a5fdac9b5d3db7612845f73a67ddc`; manifest SHA-256 `e1ad9a81de6cbcb14a4f21122f71e4aaf686e56b034745dc192c1dc52c64c03f`.
- Fatality feed: `fatality-register-current-2026-12-21-r3.json`, blob `0fd0352af1a379b076c69ba39d06d317233c2027`.
- Release: `2026-12-21-r3`; source snapshot date 20 December; source `abdymok/40` chronology commit `2a8a1b427df3280851151e0baef2b522c933884c`, `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`. The distinct Ladder register-generation commit is `9bad3b342f21a4f9c06a1a2ae65ce051e8bb973b`.
- Snapshot measures: 285 incidents, D=658, legacy `accepted_incident_contribution=658`, P=608 through 20 December.
- The Ladder repository main head at verification is `60f35072`; smoke test run #43 passed. The r3 pointer remains a frozen snapshot and is not a live mirror of current 40/main.

The legacy `accepted_incident_contribution` field equals D in this snapshot; it must not be assumed to have exactly the same semantics as the proposed v2 A measure without an explicit mapping decision. The r3 snapshot is older than current main (291 incidents, D=666, P=616 through 21 Dec); a refresh requires a separately approved publication and new versioned release.

### The Black Square

- Live production branch head: `0530001f8d730aebd1adfd81a145ce6c6d82f729`; production `index.html` blob `00bae2c66591216ab19ed2f60beb6d1b84a6ad89`.
- Production `data-source-manifest.json` blob `b937a24841291b25729e14cffda8c9fc47568bbb`; snapshot ID `ukraine-at-war-2026-12-21-r3`.
- Manifest pins Ladder commit `8c88b0533f957f1542499f826650d5e249bc3df7` and canonical `abdymok/40` commit `2a8a1b427df3280851151e0baef2b522c933884c`, `fatality-ledger/incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`.
- The live production page describes 2,046 marks: 1,388 source observations and 658 documented deaths. Its fatality input is the same Dec. 20 r3 source snapshot used by The Ladder.
- Production data-build check run #89 passed at commit `56edbfa455d632d98188d2aba3df59bcb328c61a`; Pages deployment run #21 passed at production head `0530001f8d730aebd1adfd81a145ce6c6d82f729`.
- The separate `repin-black-square-r3-2026-12-21` branch head is `618911f72b669e1026120d4c2d68ba57cfe6c52d`; its `index.html` blob is `02fb19bae3d485da73b84651cf681b741621295c`, and it shares the r3 manifest blob above. No production data-build run is claimed for that non-production branch.

The production Black Square is already on the Dec. 20 r3 snapshot, not the Dec. 10 r2 snapshot. It is nevertheless older than current `40/main` (291 incidents, D=666, P=616 through Dec. 21). It must remain pinned to its released r3 snapshot until a separately approved refresh; v2 compatibility has not been tested.

### Kyiv, Interrupted

- Main data feed: `data/intervals.json`, blob `45d84d12008040855223bc319a3c619f27fe18c4`.
- Snapshot: 72 days, cutoff 20 December 2026 at 09:39:13 Kyiv local time.
- The main `index.html` blob is `8e451f32f43abe7c37421471aca14488f7899a6a`; no fatality-register, `incidents.json` or `incident-ledger.csv` reference was found.

This is an alert-duration/city-history dataset, not a direct consumer of the fatality ledger. It is out of scope for the P1 v2 migration and must not be modified as part of it.

## 4. Required compatibility rules before release

1. Keep legacy paths `fatality-ledger/incidents.json` and `fatality-ledger/incident-ledger.csv` stable until an approved migration release.
2. Preserve all existing export fields and meanings, especially `documented_deaths`, legacy `accepted_incident_contribution`, public-minimum values and dates, source/revision arrays, null/empty behavior and incident IDs.
3. Do not equate legacy `accepted_incident_contribution` with v2 A without an approved field-level mapping and D/A/P arithmetic proof.
4. Refresh the Ladder release pointer, manifest, fatality feed and page pin atomically from the same exact source commit.
5. Refresh the Black Square embedded fatality dataset, source commit/blob pin, version and presentation branch together; its current production and repin branch are still on the Dec. 10 snapshot.
6. Keep Kyiv, Interrupted's alert-history feed untouched; it is not a fatality-ledger consumer.
7. Preserve the static chronology/archive pages and the Method page's CSV link unless a separately approved consumer migration replaces them.
8. Run consumer-specific regression tests against the exact post-migration exports before publication.

## 5. Verification status and limits

- The proposal branch's six public-site/export blobs match its migration-contract base exactly.
- A regression test pins those six Git blob IDs and the Method page's CSV link.
- The Ladder and Black Square are known downstream fatality-data consumers, but their current public snapshots are stale relative to current main. This report identifies the refresh work; it does not perform it.
- Kyiv, Interrupted is confirmed as a separate alert-duration feed.
- No external consumer repository, public page, feed, manifest or release was modified.

This is a compatibility preflight, not full compatibility certification. Actual post-migration feed generation, field mapping, browser/runtime consumer tests, release-pointer synchronization and independent review remain NOT_RUN. No migration or public release is authorized.
