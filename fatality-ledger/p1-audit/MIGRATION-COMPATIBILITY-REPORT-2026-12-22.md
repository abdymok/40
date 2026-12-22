# Migration compatibility report — 22 December 2026

Status: prepared, read-only, independent review pending. This inventory covers the declared public paths, v1 consumers, CSV/JSON exports, data contracts, Ladder inputs, validators and scheduled jobs. Existing public interfaces are not changed. A future v2 interface is not treated as compatible until it has a separately versioned implementation and passing consumer tests.

## 1. Pinned boundaries

- Canonical source repository: `abdymok/40`, current-main snapshot `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`.
- Current canonical v1 JSON: `fatality-ledger/incidents.json`, blob `d3d14459599ef778f5c869629a47695444918567`, 291 incidents, D=666.
- Current derived v1 CSV: `fatality-ledger/incident-ledger.csv`, blob `6ae7bc4ba7110af650bd4f1d4d14dd75fb93fec9`, 291 rows, D=666.
- Current v1 schema: `fatality-ledger/incident.schema.json`, blob `3fbf9a46217976f37a31c8fd4745737511746ebe`.
- Current Method page: blob `aaac4a8a8269c93cb730f60e3a2184deff1b7ed4`; it publishes D=666, P=616 through 21 Dec, A not computed.
- Current chronology dashboard: blob `24f60d0031fa1c6bb9b1c5ba8393c8c10def19ec`; it displays ≥616.
- Structured P inventory: blob `be635bd113f33b4ae7e4afb531ae60e9b518e506`, 223 rows, last fully crosswalked P=609 through 20 Dec. The P=616 page claim remains partially reconciled in RPT-09.
- The Ladder: main commit `60f35072a1a9b96bfcfdc5ce786b56a6408bfcaa`, current release `2026-12-21-r3`, pinned to 40 commit `2a8a1b427df3280851151e0baef2b522c933884c`, 285 incidents / 658 documented deaths / P=608 through 20 Dec.
- The Black Square: live source is the `production` branch, commit `0530001f8d730aebd1adfd81a145ce6c6d82f729`; embedded data pins to the same Ladder r3 fatality feed.
- PR #384 remains draft and unmerged. This report changes no public path or consumer.

## 2. Compatibility inventory

Each row is one declared public path, consumer, export, data contract, scheduled job or validator. `not_tested` is not compatible and remains a gate item. `not_applicable` means no fatality-ledger interface is consumed; it is not a test pass.

| Consumer ID | Consumer type | Legacy interface | v1 version / commit | Expected input contract | Observed input contract | Compatibility result | Test ref | Evidence refs | Impact | Required action |
|---|---|---|---|---|---|---|---|---|---|---|
| COMP-001 | public_path | https://abdymok.github.io/40/ | 40 main e2b139 | Static landing page; no fatality-ledger payload required. | Root index.html; no fatality schema dependency. | `not_applicable` | null | 40:index.html a0baa13 | No v1 consumer contract is used. | Preserve public URL; no v2 action. |
| COMP-002 | public_path | /articles/critical-infrastructure-damage.html | 40 main e2b139 | Chronology/dashboard page; public minimum and status summary. | Current page displays ≥616 through 21 Dec; pages workflow verifies page/Method/ledger consistency. P=616 is published but only partially reconciled to structured P inventory. | `compatible` | 50959321448 | 24f60d0031fa1c6bb9b1c5ba8393c8c10def19ec; Pages run 3695 | Page contract is intact; P=616 crosswalk gap is an evidence issue, not a schema break. | Preserve path; reconcile P=609→616 in P inventory before migration gate. |
| COMP-003 | public_path | /articles/critical-infrastructure-archive.html | 40 main e2b139 | Archive landing page; no fatality schema input. | Static archive navigation. | `not_applicable` | null | bd31d3fd4e014dfe1dc58558bd7da6018a37cd47 | No fatality data consumer. | Preserve path. |
| COMP-004 | public_path | /articles/critical-infrastructure-archive-2026-10.html | 40 main e2b139 | Monthly chronology archive; no fatality schema input. | Static October archive page. | `not_applicable` | null | 3a94afa21a03f0554e4a04867028ef8be4a1cc01 | No fatality data consumer. | Preserve path. |
| COMP-005 | public_path | /articles/critical-infrastructure-archive-2026-11.html | 40 main e2b139 | Monthly chronology archive; no fatality schema input. | Static November archive page. | `not_applicable` | null | ccac9da424318e68cd12d3ebb312e38da3da0545 | No fatality data consumer. | Preserve path. |
| COMP-006 | public_path | /articles/critical-infrastructure-archive-2026-12.html | 40 main e2b139 | Monthly chronology archive; no fatality schema input. | Static December archive page. | `not_applicable` | null | 19afcbfb5b9bc977b19906fb02ed7ac41effaeb3 | No fatality data consumer. | Preserve path. |
| COMP-007 | public_path | /articles/critical-infrastructure-archive-index-2026-10.json | 40 main e2b139 | Chronology archive index JSON; not a fatality export. | Static October index. | `not_applicable` | null | 7f999fb0a671f5ad8c750db52b112ba20ae70215 | No fatality data consumer. | Preserve path and JSON shape. |
| COMP-008 | public_path | /articles/critical-infrastructure-archive-index-2026-11.json | 40 main e2b139 | Chronology archive index JSON; not a fatality export. | Static November index. | `not_applicable` | null | dc35b49dd14816a3341a2638e6f565b8feab339b | No fatality data consumer. | Preserve path and JSON shape. |
| COMP-009 | public_path | /articles/critical-infrastructure-archive-index-2026-12.json | 40 main e2b139 | Chronology archive index JSON; not a fatality export. | Static December index. | `not_applicable` | null | 3d2ad85798edd4d01e3fe3ffc298e29de249730a | No fatality data consumer. | Preserve path and JSON shape. |
| COMP-010 | public_path | /method/ | 40 main e2b139 | Method page; D/A/P definitions and current totals. | Publishes D=666, P=616 through 21 Dec, A not computed; the P=616 page claim awaits row-level P crosswalk. | `compatible` | 50959321448 | aaac4a8a8269c93cb730f60e3a2184deff1b7ed4; Pages run 3695; RPT-09 | V1 page interface is intact; P=616 is partially reconciled, not a schema compatibility failure. | Preserve URL; add 609→610 and 610→616 P crosswalk before migration gate. |
| COMP-011 | public_path | /dnipro/ | 40 main e2b139 | Static project page; no fatality schema input. | No fatality ledger payload consumed. | `not_applicable` | null | 444dc53a07c8b0b83082dafc7913ef101781b268 | No v1 fatality consumer. | Preserve path. |
| COMP-012 | public_path | /mural-1-40/ | 40 main e2b139 | Static project page; no fatality schema input. | No fatality ledger payload consumed. | `not_applicable` | null | 6a6e6b82011b96cc20ae8a3413b767072533664a | No v1 fatality consumer. | Preserve path. |
| COMP-013 | public_path | /running.html | 40 main e2b139 | Static running page; no fatality schema input. | No fatality ledger payload consumed. | `not_applicable` | null | 6344757022ee35701c2098b66d4c09509fe0ae5e | No v1 fatality consumer. | Preserve path. |
| COMP-014 | public_path | /running/ | 40 main e2b139 | Static running page; no fatality schema input. | No fatality ledger payload consumed. | `not_applicable` | null | cf802ccab830541ac86e77430d437ec3d4234d05 | No v1 fatality consumer. | Preserve path. |
| COMP-015 | export | /fatality-ledger/incidents.json | v1; 40 main e2b139 | Canonical JSON incident register conforming to incident.schema.json. | 291 incident records; D=666; current schema unchanged. | `compatible` | 50959321595 | d3d14459599ef778f5c869629a47695444918567; validator run 2370 | Current v1 data and shape pass the ledger validator. | Keep v1 path and schema stable; publish v2 only at a new versioned path. |
| COMP-016 | export | /fatality-ledger/incident-ledger.csv | v1 derived CSV; 40 main e2b139 | Deterministic CSV export of incidents.json. | 291 rows; D=666; CSV matches canonical JSON. | `compatible` | 50959321595 | 6ae7bc4ba7110af650bd4f1d4d14dd75fb93fec9; validator run 2370 | Current v1 CSV contract passes comparison. | Keep existing columns/path; add a separately versioned v2 export if needed. |
| COMP-017 | data_contract | /fatality-ledger/incident.schema.json | v1 schema; 40 main e2b139 | Published JSON Schema for v1 incident records. | Current incidents.json remains on this schema; no v2 schema is published. | `compatible` | 50959321595 | 3fbf9a46217976f37a31c8fd4745737511746ebe; validator run 2370 | V1 remains stable; this does not validate a proposed v2 target schema. | Do not mutate v1 schema in place; freeze and publish v2 separately. |
| COMP-018 | export | /fatality-ledger/daily-totals.csv | legacy export; 40 main e2b139 | Legacy aggregate totals CSV; no declared active v1 consumer identified. | File remains present; no active consumer or migration dependency found. | `not_applicable` | null | a5b43feceb2947ed7adb1dc553fd7db6b365aa41 | Not a declared incident-level consumer. | Retain as historical file unless separately approved for deprecation. |
| COMP-019 | export | /fatality-ledger/fatalities-incident-register-2026-12-08.csv | dated legacy export; 40 main e2b139 | Frozen 8 Dec incident-register CSV; no current consumer identified. | File remains present as dated historical export. | `not_applicable` | null | 2d604a28ac00e01d03517c962c65435dedbda508 | Not a declared current consumer. | Retain as historical artifact; do not overwrite with v2. |
| COMP-020 | data_contract | DATA-CONTRACT.md | dated 21 Dec 2026; Ladder r3 | Public Ladder data contract and versioned snapshot boundary. | Describes release 2026-12-21-r3, pinned to 40 commit 2a8a1b; explicitly not a live mirror of later main changes. | `compatible` | 50767769841 | d3203e04df4b5c2753837c63f9d9ec91411348aa; Ladder data-contract run 43 | Contract is valid for the dated r3 snapshot. | Preserve dated snapshot semantics; update only with a new release. |
| COMP-021 | data_contract | DATASETS.md | dated 21 Dec 2026; Ladder r3 | Dataset inventory and publication pins. | Describes the same pinned r3 snapshot and release files. | `compatible` | 50767769841 | 09b7b5ad0fbb48736273237ff0cbbc8f7d542eac; Ladder data-contract run 43 | Valid as a dated dataset note, not current-main status. | Preserve; do not reinterpret as current D/A/P. |
| COMP-022 | public_path | /fatality-ledger/README.md | dated 21 Dec 2026; 40 main | Fatality-ledger status note. | Records 286 incidents/D=659/P=609 as a dated 21 Dec status; current main now has 291/D=666 and public Method P=616. | `compatible` | null | 60638109d2b0fdbef6262f63daea36bd6c8f48dd | Valid only as a dated historical note; stale if presented as current status. | Refresh or explicitly label historical before project closure. |
| COMP-023 | exporter | scripts/export_fatality_ledger.py | v1 exporter; 40 main e2b139 | Generate deterministic incident-ledger.csv from incidents.json. | V1 export path and columns preserved; CSV comparison passes. | `compatible` | 50959321595 | c2dc05b961c62a9288bc30efcc7a407d9e88de8e; validator run 2370 | No v2 export function is present. | Keep v1 exporter stable; add a versioned v2 exporter after schema freeze. |
| COMP-024 | validator | scripts/validate_fatality_ledger.py | v1 validator; 40 main e2b139 | Validate incident records, source/revision links, tolls and revision history. | Current main passes the v1 validator. | `compatible` | 50959321595 | 7a9eb4594b180404ba508836cbe4221b9e730b36; validator run 2370 | Validates v1, not the proposed v2 report envelope or migration sidecars. | Keep v1 validator; add independent v2 schema and acceptance validation. |
| COMP-025 | validator | scripts/check_chronology.py | chronology validator; 40 main e2b139 | Validate chronology HTML and structural constraints. | Current main chronology validation passes. | `compatible` | 50959321471 | 0b9b211c4b92dd376b2deb8c2ec385b7246dcacc; chronology run 2375 | Protects chronology pages; does not certify P or A. | Keep independent of fatality schema. |
| COMP-026 | scheduled_job | validate-fatality-ledger.yml | GitHub Actions workflow; 40 main | Run v1 ledger validation and JSON/CSV consistency check on push/PR. | Latest main run completed successfully; validation and CSV-match steps passed. | `compatible` | 50959321595 | 6fa377d87e9b601de798d929d8d2f12f99fc4d80; run 2370 | Current v1 gate works; does not test v2. | Preserve trigger paths; add a separate v2 validation job when v2 is frozen. |
| COMP-027 | scheduled_job | validate-chronology.yml | GitHub Actions workflow; 40 main | Run chronology validator on push/PR. | Latest main run completed successfully. | `compatible` | 50959321471 | ad1a90616329b574edf428fe0f4e7e48acd781ff; run 2375 | Protects chronology, not fatality migration semantics. | Preserve workflow. |
| COMP-028 | scheduled_job | pages.yml | GitHub Pages workflow; 40 main | Build/deploy site; verify dashboard, Method and fatality ledger agree. | Build and deploy passed; dashboard/Method/ledger consistency step passed with D=666 and P=616. | `compatible` | 50959321448 | e9c56f47d1fe813937e18bf3d3af42a871aaa543; run 3695 | Page consistency check does not validate P=616 against the structured P inventory. | Preserve path filters; add explicit P crosswalk validation before v2 publication. |
| COMP-029 | scheduled_job | gitlab-backup.yml | daily schedule 01:23 UTC; GitHub Actions | Mirror canonical main and tags to GitLab after ancestry check. | Latest main backup run succeeded; side branches are intentionally not mirrored. | `not_applicable` | 50959321484 | 023ae2a71a5bf35f88a17d120dcd6c9946d9bf70; run 7882 | No fatality schema consumer; PR #384 draft branch is not mirrored. | Keep GitHub main canonical; merge only after migration gate passes. |
| COMP-030 | scheduled_job | snapshot-kyiv-city-alerts.yml | daily schedule 04:15 UTC; separate branch | Fetch public Kyiv city alert JSON and archive immutable responses. | Writes to kyiv-city-alert-snapshots; no fatality ledger dependency. | `not_applicable` | null | 43240a8e8fe0c7a413677b18ba41804748f476f3 | Separate alert-data pipeline. | No v2 action. |
| COMP-031 | consumer | https://abdymok.github.io/the-ladder/ | The Ladder release 2026-12-21-r3; main 60f350 | Page loads versioned Ladder exports via current.json, manifest and page pin. | Page pin matches r3; current pointer and manifest hashes/counts pass; browser smoke passes. Data is a dated snapshot from 40 commit 2a8a1b, not current main. | `compatible` | 50767769841 | e487e2fd29f2c9589f70d27b119fb84a3ade75ec; Ladder run 43; deploy run 59 | Compatible with its pinned v1 release, not a live mirror of D=666/P=616. | Preserve existing URL; publish any v2 input as a new versioned release and update page pin. |
| COMP-032 | public_path | the-ladder/data/exports/ladder/current.json | Ladder pointer; r3 | Pointer to the current versioned Ladder release. | current_release=2026-12-21-r3; page_pin matches; source snapshot date 20 Dec. | `compatible` | 50767769841 | a3cd9ba6333d9ee171121b0429b54066a49d34d1; run 43 | Pointer contract passes. | Do not repoint until a new release is fully generated and tested. |
| COMP-033 | data_contract | the-ladder/data/exports/ladder/manifest.json | Manifest v1.2; r3 | Manifest SHA-256, dataset counts, source pins and output hashes. | current.json manifest_sha256 matches manifest; manifest pins 40 commit 2a8a1b and 285/658/857/369. | `compatible` | 50767769841 | 3b5744f9108a5fdac9b5d3db7612845f73a67ddc; manifest SHA256 e1ad9a81de6cbcb14a4f21122f71e4aaf686e56b034745dc192c1dc52c64c03f; run 43 | Pinned release is reproducible and validated. | Preserve manifest; create a new manifest version for v2. |
| COMP-034 | consumer_input | the-ladder/data/exports/ladder/fatality-register-current-2026-12-21-r3.json | Dataset 2026-12-21-r3; legacy v1 | Fatality register input expected by The Ladder. | 285 incidents; D=658; P=608 through 20 Dec; legacy accepted_incident_contribution=658. This legacy field is not certified v2 A. | `compatible` | 50767769841 | 0fd0352af1a379b076c69ba39d06d317233c2027; run 43 | V1 feed passes its own manifest contract but is behind current main by six incident IDs/eight D and eight P. | Keep immutable; do not relabel legacy accepted_incident_contribution as A; version a new feed for v2. |
| COMP-035 | historical_snapshot | 40 release tag v1.0.3-review-2026-12-09 | immutable v1.0.3 release | Historical fatality review snapshot. | Retained as immutable reference in Ladder r3 metadata. | `not_applicable` | null | Ladder r3 fatality feed historical_reference; release tag v1.0.3-review-2026-12-09 | Historical snapshot is not a live consumer. | Preserve tag and bytes. |
| COMP-036 | future_consumer_test | The Ladder v2 feed compatibility | No v2 feed exists | New versioned v2 feed with explicit D/A/P fields and no ambiguous legacy A mapping. | No v2 feed or consumer adapter has been implemented or tested. | `not_tested` | null | Current Ladder r3 manifest and feed; migration contract RPT-10 | Untested; cannot claim v2 compatibility. A=uncomputed must not be mapped to legacy 658. | Block v2 release until versioned feed, consumer mapping and browser/data-contract tests pass. |
| COMP-037 | consumer | https://abdymok.github.io/the_black_square/ (production branch) | Static publication r3; production commit 0530001f8d730aebd1adfd81a145ce6c6d82f729 | Embedded fatality and observation data from pinned Ladder v1 feed. | Production index embeds 285 incident records, D=658, P=608, 1,388 observations; provenance points to Ladder r3 and 40 commit 2a8a1b. It is not a live fetch. | `not_tested` | null | 00bae2c66591216ab19ed2f60beb6d1b84a6ad89; embedded DATA.provenance; Ladder feed blob 0fd0352af1a379b076c69ba39d06d317233c2027 | Current production snapshot is pinned but no current-r3 automated browser/data-contract test was found. Default main is not the live page source. | Test production branch at desktop/mobile, verify embedded feed totals and source links before any new publication. |
| COMP-038 | validator_artifact | the_black_square/validation/validation-report-2026-12-10.json | 10 Dec 2026 validation snapshot | Validate the older Dec 10 Black Square data/prototype. | PASS applies to an older 247-incident/575-unit/P525 snapshot; browser visual/touch testing was not performed. Not the current r3 production page. | `not_applicable` | null | Black Square validation report blob from main; older source pin b255913 | Does not certify current r3 production snapshot or v2. | Retain as historical validation only; do not cite as current production test. |
| COMP-039 | future_consumer_test | The Black Square v2 fatality-feed compatibility | No v2 feed exists | New versioned v2 input and static publication branch update. | No v2 embedded data, source pin or browser test exists. | `not_tested` | null | Black Square production page and Ladder r3 provenance | Untested; cannot claim v2 compatibility. | Block v2 publication until new data snapshot, provenance and browser/touch tests pass. |
| COMP-040 | consumer | https://abdymok.github.io/interrupted/ | Alert-interval dataset; main 4980f71 | Kyiv air-alert intervals and daily score, not fatality ledger. | README and data tree show intervals.json/CSV and daily score; no incidents.json or fatality-register dependency. | `not_applicable` | null | interrupted README; data/intervals.json and data/intervals.csv | Not a fatality v1 consumer. | No v2 action. |
| COMP-041 | data_contract | fatality-ledger/p1-audit/P-CHECKPOINT-INVENTORY-2026-12-21.csv | 223-row historical inventory; main blob be635bd | Published P checkpoint/transition inventory through P=609. | Latest transition remains 608→609 through 20 Dec; no 609→610 or 610→616 rows although Method/Chronology publish P=616. | `not_tested` | null | be635bd113f33b4ae7e4afb531ae60e9b518e506; Method blob aaac4a8a8269c93cb730f60e3a2184deff1b7ed4; dashboard blob 24f60d0031fa1c6bb9b1c5ba8393c8c10def19ec | The current public P claim is not fully reconciled to its structured inventory. | Prepare and validate row-level P crosswalk for 609→610 and 610→616; preserve P609 as last fully crosswalked checkpoint. |
| COMP-042 | future_data_contract | Proposed v2 report/export schemas and acceptance runner | Not frozen / not implemented | Versioned v2 report envelope, row schemas, canonical serialization, digest pins and deterministic acceptance runner. | No frozen schemas, generated v2 outputs or executed acceptance suite exists; all report acceptance states remain NOT_RUN. | `not_tested` | null | P1 V2 ten-report contract; open-dependencies section; PR #384 | Untested; migration gate cannot pass. | Freeze schema/IDs/digests, implement runner, execute all report and synthetic acceptance tests before any migration or public release. |

## 3. Totals

| Measure | Count |
|---|---:|
| Inventory rows | 42 |
| Compatible | 18 |
| Incompatible | 0 |
| Not tested | 5 |
| Not applicable | 19 |
| Blocking incompatibility count | 0 |
| Untested count | 5 |

The inventory has no demonstrated v1 breaking change. It does have 5 untested items, so the compatibility acceptance gate is NOT_PASSED. No untested item is silently treated as compatible.

## 4. Material compatibility findings

### V1 core interfaces remain intact

The current `incidents.json` and `incident-ledger.csv` are still v1 interfaces. The v1 schema is unchanged; the ledger validator passes and the CSV comparison passes. The Pages build and chronology validator also pass. These checks establish current v1 integrity, not v2 schema compatibility or P checkpoint reconciliation.

### The Ladder and Black Square are dated snapshots, not live mirrors

The Ladder release pointer and manifest identify release `2026-12-21-r3`. The current pointer's manifest SHA-256 matches `manifest.json`; the data-contract test verifies the pointer, manifest hashes, counts and page pin. The browser-smoke test passes both views at phone widths. Its fatality feed contains 285 incidents, D=658, P=608 through 20 Dec, and a legacy `accepted_incident_contribution=658` field. That field is not certified v2 A and must not be relabelled as such.

The Black Square's live page is sourced from the `production` branch, not its default `main` branch. Its embedded `DATA` pins to the same Ladder r3 fatality feed and 40 commit `2a8a1b`; it is not a live fetch from current main. No current-r3 automated browser/data-contract test was found. The Dec. 10 validation report applies to an older snapshot and explicitly did not perform browser visual/touch testing.

### P publication and P inventory are not yet synchronized

The current Method page and chronology dashboard publish P=616 through 21 Dec. The structured P inventory remains at P=609 through 20 Dec. The Pages workflow checks page/Method/ledger consistency, but it does not verify the P=616 claim against a 609→616 row-level checkpoint crosswalk. RPT-09 records P=616 as published but partially reconciled. This is an evidence/crosswalk gate, not a v1 schema break.

### Historical documentation is date-bound

`DATA-CONTRACT.md` and `DATASETS.md` describe the pinned Ladder r3 snapshot, not a live mirror of later 40/main changes. `fatality-ledger/README.md` records the 21 Dec D=659/P=609 status; it is a dated historical note and is stale if presented as current on 22 Dec. Refresh it or make its dated boundary explicit before project closure.

### Scheduled jobs are not fatality consumers

The GitLab backup workflow mirrors canonical main and tags after an ancestry check; side branches, including the draft migration branch, are intentionally not mirrored. The Kyiv city-alert snapshot job writes to a separate snapshot branch and consumes public alert JSON, not the fatality ledger. Neither job should be coupled to v2 fatality schema semantics.

## 5. Test evidence

Current-main `40` checks:
- Fatality ledger validation and JSON/CSV comparison: run `50959321595`, success.
- Chronology validation: run `50959321471`, success.
- GitHub Pages build/deploy and dashboard/Method/ledger consistency: run `50959321448`, success.
- GitLab backup: run `50959321484`, success.

The Ladder checks:
- Data-contract pointer/manifest/count/page-pin check: run `50767769841`, success.
- Browser smoke at phone widths: run `50767769841`, success.
- Pages deployment: run `50767769786`, success.

These runs validate the pinned v1 interfaces and dated Ladder release only. They do not validate a v2 feed, Black Square current-r3 browser behavior, or the missing P=609→616 crosswalk.

## 6. Release gate and non-change

- Existing v1 public paths and consumers: preserved.
- Current v1 JSON/CSV/schema: compatible and validated.
- Ladder r3: compatible with its pinned snapshot; not a live mirror of current main.
- Black Square current production: not tested against the current r3 snapshot; v2 compatibility not tested.
- P=616: published in current main, but partially reconciled to the structured P inventory.
- A: NOT_COMPUTED; legacy Ladder `accepted_incident_contribution` is not mapped to A.
- Proposed v2 output and consumer compatibility: not tested; release blocked until schema freeze and tests.
- Independent review: pending.
- Machine-readable RPT-10 acceptance: NOT_RUN; the ten-report JSON envelope/schema and deterministic runner remain unfrozen.

No public path, export, schema, consumer, scheduled job, validator, dashboard, Method page, Ladder release or Black Square production branch was changed by this report.
