# Migration legacy-consumer compatibility preflight — 22 December 2026

Status: prepared as a read-only preflight; full compatibility certification is NOT_RUN. This report identifies the current legacy export contract and the downstream publication snapshots that must be preserved or deliberately refreshed after a separately approved migration release.

## 1. Canonical source and proposal-branch pins

| Snapshot | Commit | incidents.json blob | incident-ledger.csv blob | Incidents | D | P |
|---|---|---|---|---:|---:|---:|
| Migration-contract branch snapshot | `813c45758ad3189427a41ec732064dcecc67ecba` | `f3a17c958a1265c94e7848706a2428b5197d1ac7` | `392fb40e260955c85e3c509472a0ee72895cdafd` | 286 | 659 | 609 through 20 Dec |
| Current `main` snapshot | `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` | `d3d14459599ef778f5c869629a47695444918567` | `6ae7bc4ba7110af650bd4f1d4d14dd75fb93fec9` | 291 | 666 | Last separately pinned checkpoint 609 through 20 Dec |

The proposal branch deliberately retains the 286-row migration-contract snapshot. It is not the current source snapshot: current main has five additional incident IDs and seven additional documented deaths. Before any migration dry-run, the source pin must be refreshed to the exact then-current main commit. The later D total does not imply a P increase; no post-20-Dec P checkpoint is pinned here. A is not computed in the P1 v2 proposal.

## 2. The 40 public-site outputs

| Consumer/output | Proposal-branch Git blob | Compatibility observation |
|---|---|---|
| `index.html` | `a0baa13b6ff43a0626aa0e10585329ec7af49c6b` | Static landing page; no direct incidents.json or CSV reference |
| `articles/critical-infrastructure-damage.html` | `440d22c719ecee69ad4e7be74840677d4c5e07cf` | Static chronology page; no direct incidents.json or CSV reference |
| `articles/critical-infrastructure-archive.html` | `bd31d3fd4e014dfe1dc58558bd7da6018a37cd47` | Static archive page |
| `method/index.html` | `aaff31049923104d0550030ee1cbf4bb678ad3aa` | Contains the public `incident-ledger.csv` link |
| `fatality-ledger/incidents.json` | `f3a17c958a1265c94e7848706a2428b5197d1ac7` | Legacy incident JSON export |
| `fatality-ledger/incident-ledger.csv` | `392fb40e260955c85e3c509472a0ee72895cdafd` | Legacy CSV export |

The six blob IDs above are identical on the schema proposal branch and its migration-contract base. No public HTML, JSON or CSV output was modified by the schema/report work. The method page's CSV link is a compatibility requirement: retain the path, header/column meanings, data types, null/empty handling and row semantics until a separately approved consumer migration. The chronology and archive are static HTML snapshots, not live JSON consumers.

## 3. Downstream visualization snapshots

### The Ladder

- Current main release pointer: `data/exports/ladder/current.json`, blob `a3cd9ba6333d9ee171121b0429b54066a49d34d1`.
- Manifest: blob `3b5744f9108a5fdac9b5d3db7612845f73a67ddc`; manifest SHA-256 `e1ad9a81de6cbcb14a4f21122f71e4aaf686e56b034745dc192c1dc52c64c03f`.
- Fatality feed: `fatality-register-current-2026-12-21-r3.json`, blob `0fd0352af1a379b076c69ba39d06d317233c2027`.
- Release: `2026-12-21-r3`; source snapshot date 20 December; source `abdymok/40` commit `9bad3b342f21a4f9c06a1a2ae65ce051e8bb973b`, `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`.
- Snapshot measures: 285 incidents, D=658, legacy `accepted_incident_contribution=658`, P=608 through 20 December.

This feed is older than current main (291 incidents, D=666, P=609 through 20 December). The legacy `accepted_incident_contribution` field equals D in this snapshot; it must not be assumed to have exactly the same semantics as the proposed v2 A measure without an explicit mapping decision.

### The Black Square

- Production branch and `repin-black-square-r3-2026-12-21` branch point to the same prototype HTML blob: `c4c637f7f8ddf5888216ca740a5c6dbd34fa4386`.
- Embedded fatality dataset ID/version: `fatality-register-current-2026-12-10` / `current-2026-12-10-r2`.
- Source snapshot: `abdymok/40` commit `853fe5f471ab36603bc0fd50f1ba59f5db91e178`, `incidents.json` blob `2befa1fca79c71587ea0bdd158d04c52bca4f345`.
- Snapshot measures: 247 incidents, D=575, legacy `accepted_incident_contribution=575`, P=525 through 10 December.

The branch named `repin-black-square-r3-2026-12-21` still contains the Dec. 10 r2 embedded fatality dataset; its prototype blob is identical to production. It is not a completed r3 data refresh. The embedded dataset must be refreshed and its source pin/version changed together after an approved release. Its legacy accepted-contribution field also requires an explicit mapping to v2 A.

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
