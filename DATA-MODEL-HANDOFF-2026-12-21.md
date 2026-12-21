# Data-model P0 handoff — 21 December 2026

**Purpose:** durable restart point for the approved P0 data-contract/documentation work and the next stages of Claude's data-model plan.

This is the operational breadcrumb. Read it before repeating an audit, re-extracting inventories, editing schemas or regenerating exports.

## P0 status: merged

All three approved P0 pull requests were squash-merged into `main` on 21 December 2026.

| Repository | PR | Merge commit | Result |
|---|---:|---|---|
| `abdymok/40` | [#300](https://github.com/abdymok/40/pull/300) | `c4e3fcc1f8c5a5362e53d9390ee765c665f51ecf` | Merged |
| `abdymok/ukraine-war-register` | [#107](https://github.com/abdymok/ukraine-war-register/pull/107) | `d41b24f0efd139910cabf8cda172262482069529` | Merged |
| `abdymok/the-ladder` | [#25](https://github.com/abdymok/the-ladder/pull/25) | `2c70c17bb585347a561941f8fdaf067e5ee51f30` | Merged |

The merges were performed in dependency order: public contract in `40`, private register documentation, then Ladder publication pointer and CI.

### Post-merge checks

- `40`: chronology validator passed; fatality-ledger validator passed; GitLab backup passed. Pages deployment run [#50767529877](https://github.com/abdymok/40/actions/runs/50767529877) was still running at the time of this handoff. The PR's pre-merge Pages build and agreement check had passed.
- `ukraine-war-register`: observation/place validation passed on merge commit in run [#50767543552](https://github.com/abdymok/ukraine-war-register/actions/runs/50767543552).
- `the-ladder`: the new data-contract job passed on merge commit in run [#50767564047](https://github.com/abdymok/the-ladder/actions/runs/50767564047). The main-branch Pages deploy [#50767564020](https://github.com/abdymok/the-ladder/actions/runs/50767564020) passed. The post-merge browser-smoke job was still running at the time of this handoff; the PR smoke test had passed on the exact pre-merge code plus final workflow edit.

Do not mark the 40 chronology or Ladder public site as deployed until the relevant run is complete and the live URL is checked.

## What P0 changed

### `40`
- Added [`DATA-CONTRACT.md`](DATA-CONTRACT.md): canonical sources, snapshot boundaries, generated publication rules, stable identifiers, and preservation/closure policy.
- Reconciled `DATASETS.md`, `REPO-MAP.md`, root README and `fatality-ledger/README.md`.
- Corrected historical labels on obsolete fatality figures. No incident JSON, schema, fatality CSV or chronology entry was rewritten.

### `ukraine-war-register`
- Updated root/data/observation/inventory/export/script documentation.
- Identified the observation JSONL and source inventory JSONL as canonical working records; Ladder JSON exports are generated.
- Preserved historical v1.5 inventory notes and marked older export copies as superseded.
- No observation JSONL, source inventory JSONL, fatality incident record or observation ID was changed.

### `the-ladder`
- Added `data/exports/ladder/current.json` for release `2026-12-21-r3`.
- Manifest pins SHA-256 hashes for the four served JSON exports and the v1.6 source inventory.
- Added `scripts/check_data_contract.py` and a CI data-contract job.
- Updated README and marked the Dec. 10 reconciliation document historical.
- Existing served JSON paths and the page release pin were preserved. No dataset payload was regenerated.

## Agreed data baseline — do not re-derive without checking source pins

Current Ladder release: **`2026-12-21-r3`**, generated 21 December from the pinned **20 December** source snapshot.

- Chronology source snapshot: `abdymok/40` commit `7354d91b5a8ddfec8a708deba262c3e4d8fba594`.
- Inventory: v1.6, 676 chronology entries; inventory blob `7d3325d556f063710db05522bd63e40863334f12`; snapshot manifest blob `42671378de9922f92a847a9fa2e9a1109a953857`.
- Observation source-data commit: `abdymok/ukraine-war-register` commit `9bad3b342f21a4f9c06a1a2ae65ce051e8bb973b`. Do not substitute a later register branch head containing operational queue updates.
- Observation JSONL blobs:
  - October: `377314fc9b768f26520914b74f5b3e5f850c8345`
  - November: `0ee1cf6e90a572a08f6129c088fb8a67e097614e`
  - December: `43598e896fd3fc5478b6b46e639ea6871491f243`
- Observation totals: October 321 (315 approved, 6 review); November 770 (766 approved, 4 review); December 297 (261 approved, 36 review); total 1,388 (1,342 approved, 46 review).
- Canonical fatality ledger: `40/fatality-ledger/incidents.json`, blob `da015629f6fa6bcf0eef056696ce48c92d430619`; 285 incidents, 658 documented deaths, 857 source records and 369 revision entries.
- Ladder fatality export: 658 accepted incident contribution; public minimum 608 through Dec. 20. These are distinct measures. The arithmetic difference of 50 is not an identified list of deaths.
- The current chronology `40/main` has advanced beyond the pinned v1.6 snapshot. Never call 676 the latest chronology entry count. A new Ladder release requires a fresh inventory extraction and reconciliation.

## Outstanding work — P1, P2 and P3

No schema migration or semantic data-model change has been implemented. P0 is documentation and publication integrity only.

### P1 — fatality ledger schema v2

**Decision record approved and merged:** [PR #301](https://github.com/abdymok/40/pull/301), merge commit `5316d10e28456c0e35944aceb1f68299549ebdb2`.

**Current schema-design review:** [`fatality-ledger/P1-SCHEMA-V2-DESIGN-2026-12-21.md`](fatality-ledger/P1-SCHEMA-V2-DESIGN-2026-12-21.md), branch `p1-schema-v2-design-2026-12-21`. This is a design proposal only; do not treat it as an implemented schema.

Approved rules:
1. D (documented deaths), A (accepted contribution) and P (public minimum at a dated checkpoint) are distinct measures.
2. Izium 5 Dec: D=1, A=0 and P=0 while scope remains unresolved.
3. Historical P checkpoints and incident-level decisions are immutable; corrections/reassessments are appended as new events.
4. Nine partial-inclusion incidents / 19 deaths require quantity-level or death-level allocations, not an incident-wide Boolean.
5. Event, injury, death, first-report, ledger-recorded, A-effective and P-effective dates must not be conflated. Zimin is the worked example.
6. All 318 implicit revisions and 61 null legacy `ledger_effective_at` cases must be mapped before migration.
7. Schema design, read-only audit/reporting, canonical migration and downstream publication are separate approval gates.

The design proposes:
- optional per-incident `scope_adjudication` with accepted/excluded/pending quantity allocations;
- a separate append-only public-minimum checkpoint sidecar and reassessment log;
- `fatality_timing` cohorts for delayed deaths;
- additive normalized revision kinds after manual legacy mapping;
- structural, semantic, historical-P and compatibility validators.

**Arithmetic baseline:** pinned D=658; P=608 through Dec. 20; legacy exported A label=658 is not accepted as v2 A. Because Izium is pending, A is at most 657 before the nine partial cases are revalidated. This is an upper bound, not a certified A. D−P=50 is not a case list.

No canonical records, current schema, exports, dashboard or published totals have been changed. The schema design was approved and merged in PR #302 (merge commit `a3ba0f3749ad06246d0ea3c3dc0e56d28209f8cf`).

**Null effective-date classification:** branch `p1-null-effective-date-classification-2026-12-21`; report and 61-row CSV under [`fatality-ledger/p1-audit/`](fatality-ledger/p1-audit/NULL-EFFECTIVE-DATE-AUDIT-2026-12-21.md). Pinned source `2a8a1b4` / incidents blob `da015629f6fa6bcf0eef056696ce48c92d430619`: 61 null revisions = 53 numeric +8 event-date. Row-level classes: 35 established exclusions (+47), 12 interim/superseded (+50), 2 downward corrections (−4), 3 historical membership indeterminate (+3), 1 zero-count placeholder (0), 8 event-date corrections (0). Numeric net +96 is revision arithmetic, not a public-minimum adjustment. This does not support the preliminary 37/24 split: 26 non-exclusion rows are mostly explained; only three are unresolved membership. No legacy null has been filled.

**Partial-inclusion audit PR:** [PR #309](https://github.com/abdymok/40/pull/309), branch `p1-partial-inclusion-crosswalk-2026-12-21-r2`. It contains the nine-candidate crosswalk and 154-row first-pass P checkpoint inventory covering the Oct. 11 ≈80 subtotal through P=609 on Dec. 20. It records early subtotal overcounts, the 121→123 scope change and later aggregate-only bridges without inventing allocations. Export claim: 9 candidates / 19 remainder deaths. Checkpoint evidence: 8 partial records / 14 deaths outside P; Nova Vodolaha is fully included, and five export "unreconciled" deaths are explicit Stage 106 exclusions. The approved nine/19 decision record remains unchanged pending user review. Current main is D=659 / P=609 through Dec. 20; crosswalk source is pinned to export D=658 / P=608. 421→518 carry-forward remains aggregate/partially reconciled.
**Implicit revision classification:** branch `p1-implicit-revision-classification-2026-12-21-r3`; source-pinned 318-row CSV and review report under `fatality-ledger/p1-audit/`. Candidate counts: 249 initial records, 58 ordinary count increases, 7 delayed-death revision candidates (8 deaths), 3 downward corrections and 1 same-value source/location correction. All remain `UNREVIEWED_CANDIDATE_ONLY`; the delayed-death list was corrected for one false positive and one missed Chornomorsk revision, but requires primary-source timing review. No legacy revision type or canonical data changed.
**Delayed-death timing audit:** source-reviewed nine revisions / ten deaths; see [timing audit](fatality-ledger/p1-audit/DELAYED-DEATH-TIMING-AUDIT-2026-12-21.md) and CSV crosswalk. The first seven-case pass missed Nova Vodolaha REV-004 and Dymer REV-009; both are now included. Dnipro +1, Chernihiv +1, Nova Vodolaha +1 and Dymer +1 entered historical P; Lozova +3 and Chornomorsk +3 are excluded from the relevant historical P checkpoints. Timestamp cautions for Lozova and Chornomorsk remain open. No canonical data changed.
**Initial/event-date/correction audit:** branch `p1-initial-event-and-correction-audit-2026-12-21`; includes 249-row structural initial-record inventory (all first-in-history, 248 positive counts and one explicit zero placeholder), source review of all nine event-date corrections, and source review of three downward count corrections plus one same-value location correction. Structural review of 249 rows is not a full source-content re-audit. Count corrections preserve D separately from P: the Kramatorsk 33→30 allocation remains unresolved at the historical Oct. 11 subtotal; Kharkiv market 3→2 was not subtracted from the published 95→98 checkpoint; Nova Vodolaha 6→5 is followed by a separate delayed death; Kharkiv 1→1 is a location correction only.
**Ordinary increase audit:** branch `p1-ordinary-increase-review-2026-12-21`; 56-row crosswalk and report. After separating nine delayed-death revisions / ten deaths, the remaining 56 numeric increases comprise 42 rows with non-null legacy `ledger_effective_at` (not a certified P allocation) and 14 nulls: 7 interim/superseded reports and 7 established historical exclusions. All rows remain subject to exact P checkpoint reconciliation. Kramatorsk 33-versus-30 bus allocation remains unresolved; no arithmetic reassignment.
**Legacy effective-date reconciliation:** branch `p1-legacy-effective-date-reconciliation-2026-12-21`; first-pass 42-row crosswalk for ordinary count increases with non-null `ledger_effective_at`. Thirty-nine require exact P checkpoint/quantity matching. Three exceptions: Kramatorsk bus 12→30 vs Oct. 11 snapshot 33 (unresolved); Komyshuvakha 18→24 interim (no separate P addition); Komyshuvakha 24→26 (the Nov. 3 P replacement is +8 from 18 to 26, not +2). A legacy effective date is not a certified P allocation.
**Komyshuvakha D/A/P bridge:** branch `p1-komyshuvakha-public-minimum-bridge-2026-12-21`; source- and checkpoint-reconciled initial record plus 14 subsequent revisions. The final documented toll of 72 maps to exactly 72 P additions across Nov. 2–16. Three interim tolls (18→24, 31→33, 43→50) were not separately added; later checkpoints replaced them. Two other checkpoint updates are mixed with separate incidents. Stage 44's Nov. 4 11:38 checkpoint precedes the 11:52 source/revision for toll 37; numerical mapping is consistent but timestamp ordering remains unresolved.
**Oct. 11–28 P bridge audit:** branch `p1-oct11-oct28-public-minimum-bridge-2026-12-21`; 27-transition crosswalk and discrepancy report. Records the Oct. 14 net +1 excess (documented through ≈118, carry-through to ≈148 unresolved), Oct. 16 Kharkiv market +1 overstatement, Chabany inclusion/removal/re-inclusion sequence, and Oct. 22 +2 scope change (not deaths). No historical P correction made.
**Nov. 22 Sloviansk P bridge:** branch `p1-sloviansk-nov22-public-minimum-bridge-2026-12-21`; maps all ten incident deaths to P: initial +2 on Nov. 23, +3 on the Nov. 27 public transition 430→433, and +5 on Dec. 2. REV-002's legacy `ledger_effective_at=2026-11-26` precedes the recovered P update: method-page commit `8aad1f6` records P=435 on Nov. 27 at 13:29 Kyiv. Preserve the legacy date; do not treat source/recovery date as P publication date. Extends P checkpoint inventory by five transitions (427→435).
**P inventory column-alignment repair:** branch `p1-repair-nov27-checkpoint-csv-columns-2026-12-21`; corrected five Nov. 27 transition rows (427→428→430→433→434→435) that had been written against an 11-column header with only nine fields. Structural reparse now confirms 159 rows, 11 fields per row, numeric from/to/increment values in the five repaired rows, and no quote-only placeholder cells. No checkpoint values or public totals changed.
**Dec. 2–4 incident-to-P bridge:** branch `p1-dec2-dec4-incident-public-minimum-bridge-2026-12-21`; crosswalk and report cover Kharkiv bus station, Dnipro office, Nikopol district, Zaporizhia Dniprovsky building, Kyiv Oasis, Holosiivsky district residual, National Opera and Kyiv citywide residuals. Key operations: Kharkiv interim 3 replaced by final 6 (P +6 once); Zaporizhia 2→4 adds +2, 4→5 is a reallocation (P +0); Oasis 3→4 is a four-death total, not 3+4; Dec. 2 Kyiv citywide residual is ledger backfill (P +0); Dec. 3 fifth citywide residual adds +1. Event date and P publication date remain distinct.
**Master P attribution map:** branch `p1-master-42-row-p-attribution-crosswalk-2026-12-21`; 42-row crosswalk for every implicit ordinary count increase with non-null legacy `ledger_effective_at`. Each row now has a source/checkpoint allocation group or explicit zero-P/reallocation treatment. Cumulative P quantities may differ from revision deltas (Pryluky 22; Kramatorsk historical 33 vs final D=30; Sloviansk high-rise 9; Dnipro station 14; Kremenchuk 3; Komyshuvakha 72; Dymer 2→11 cohort; Kharkiv bus station 6; Zaporizhia reallocation; Oasis four). Do not sum rows without grouping by `P_allocation_group`. Two deaths in 148→167 remain unassigned; early Oct. 14 carry-through to 148 remains unresolved.
**421→427 P bridge completed:** branch `p1-421-427-public-minimum-bridge-2026-12-21`; exact public commit sequence now itemizes 421→426 (+5) across Maslii, Bylbasivka, separate Sloviansk, Komyshany and one Kharkiv woman, then 426→427 (+1) for the separate Zaporizhia Dnipro-district death. The Kharkiv university/private-house descriptions are one victim, not two. Stage 227's timestamp sequence establishes the Nov. 25 Horodnia sawmill death as excluded from 435 and its additive carry-forward. P inventory extended by two transitions; combined with 427→435, the Nov. 26–27 bridge 421→435 is itemized.
**Initial-record audit:** branch `p1-initial-record-audit-2026-12-21`; 249-row crosswalk. All 249 are the first revision in their incident history and have `recorded_at` plus source IDs. 248 carry positive death values; one is a zero-count provisional placeholder (`UA-SUM-KRASNOPILLIA-2026-12-10-CIVILIAN-CAR-DRONE-STRIKE`) whose reason explicitly says no death was yet confirmed. There are 217 non-null and 32 null legacy effective dates; neither is proof of P inclusion/exclusion. No canonical changes.
**Initial-record P review inventory:** branch `p1-initial-record-public-minimum-review-2026-12-21`; 217 positive initial records with non-null legacy `ledger_effective_at` inventoried for checkpoint-level P reconciliation. Of 249 implicit initial records, 31 positive records have null effective dates and one is the zero-count placeholder. The 217 dates are candidate metadata, not 217 certified P additions; the CSV preserves source IDs and full reasons.
**435→453 P bridge:** branch `p1-435-453-public-minimum-bridge-2026-12-21`; nine source- and method-page-commit-backed transitions. It itemizes 435→437 (two Kyiv deaths), 437→445 (Nizhyn seven + Chernihiv one), 445→446 (Sumy death retrospectively added to Nov. 28 after Nov. 30 confirmation), then Zaporizhia, Odesa, Dnipro, Vinnytsia, Kramatorsk and Chuhuiv additions through Nov. 30. P inventory extended with these nine transitions. The next unresolved aggregate is 453→484 (+31) through Dec. 2.
**Read-only audit in progress:** branch `p1-readonly-audit-2026-12-21`; artifacts under [`fatality-ledger/p1-audit/`](fatality-ledger/p1-audit/README.md). Source `incidents.json` blob is pinned at `da015629f6fa6bcf0eef056696ce48c92d430619` (285 incidents / D=658 / 369 revisions). The preliminary inventory includes all 318 revisions without explicit `revision_type` and all 61 null `ledger_effective_at` revisions. Candidate buckets are triage only, not final classifications. The exact nine partial-inclusion incident IDs / 19-death allocations have not yet been reconstructed; do not infer them from D−P or invent an allocation. No canonical data, schema, export, dashboard or public total has changed.

**Next:** finish the row-by-row evidence review, exact nine-case partial crosswalk and historical P checkpoint inventory; then submit those read-only reports for review. Schema implementation and canonical migration remain separate later gates. The mandatory migration reports and read-only audit work are specified in the design document.

### P2 — observation schema v2

Before coding:
1. Confirm a separate entry-to-incident link JSONL, with typed relationships and explicit candidate/confirmed/rejected/no-defensible-link states. A rejected candidate is not the same as no defensible link; define multiple-link and conflict handling.
2. Define source roles. `supplementary` means a URL is not among the chronology entry's cited links; it does **not** mean independently corroborating evidence. Preserve exact URL sets and current flat `source_urls` compatibility.
3. Add explicit statuses for intentionally empty sector and asset fields. Do not infer missing taxonomy from context; review the 22 physically damaged rows with null asset.
4. Resolve context-only row treatment in approved totals, roadway-fire role semantics, null attribution and region-code aliases.
5. Preserve existing observation IDs even where ID dates differ from entry dates. Document the convention; do not rename records.

Known audit leads: 382 observation rows across 146 entries have source URLs matching incident sources; 320 rows map to one incident, 62 to multiple, reaching 157 incidents. These are candidate relationships, not automatic confirmed links. Sloviansk is a caution against allocating a citywide residual death to a particular strike.

### P3 — release and export policy

Policy direction is approved; physical reorganisation is deferred until after 31 December 2026.
- Keep current public paths and old snapshots working through project closure and a compatibility period.
- A publication release should have one release ID, immutable release directory, file hashes and a single current pointer; page pin and pointer must agree.
- Register generates; Ladder serves byte-identical copies.
- Do not delete duplicated exports or move URLs before closure.
- Before any post-closure migration, inventory inbound links, verify byte identity, test old paths/redirects and keep historical releases accessible.

## Work sequence when resuming

1. Read this handoff and `DATA-CONTRACT.md`.
2. Fetch current `main` heads and check the post-merge workflows listed above; confirm live deployments independently.
3. Review and approve/amend the P1 schema design PR; do not implement until approved.
4. Build read-only P1 audit reports from pinned canonical data; do not write back to canonical records.
5. After report review, implement schema v2 in a separate PR, then migrate canonical data in another separate PR.
6. Add validators and reconcile every historical P checkpoint before downstream publication.
7. Work P2 as a separate reviewable PR; run observation schema and register validators and verify generated Ladder output remains compatible.
8. Leave P3 physical migration until after Dec. 31; do not break URLs or remove records.
9. After any publication change, regenerate all dependent feeds from one pinned snapshot, update manifest/current pointer/page pin together, validate, deploy and check the live page.

## Explicit non-actions

- P1 schema v2 is designed but not implemented.
- No public-minimum sidecar has been created.
- No canonical fatality data has been migrated.
- No observation source roles or sector/asset status fields have been added.
- No observation or fatality records were rewritten in P0.
- No export directories, repositories, public URLs or historical files were moved or deleted.
- Claude has not been notified automatically; this file is the handoff to provide to Claude if needed.


### P1 public-minimum bridge 453→484 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-453-484-BRIDGE-2026-12-21.md`.
- Incident crosswalk: `fatality-ledger/p1-audit/P-453-484-INCIDENT-CROSSWALK-2026-12-21.csv`.
- P checkpoint inventory extended by 11 transitions; 453→484 = +31 across 12 incident records / quantity allocations.
- **Stage 139 correction applied:** P=484 is Dec. 2 (National Opera fatality, 483→484); Novooleksandrivka at Dec. 3, 00:19 is the next 484→485 increment. The earlier 3a6fd page wording was superseded by the explicit Stage 139 corrected sequence.
- Krasnotorka +3 was already public at 453→456 but absent as a distinct incident in the Dec. 2 ledger snapshot; it was backfilled Dec. 3. Kyiv Dec. 1 is one five-death incident with P increments +4 then +1. Sloviansk adds only five further deaths (D=10, five already in P). Zaporizhia Dniprovsky building contributes only its initial +2 at P=483; later revisions are outside this bridge.
- No canonical incident records, A, D, P totals, schema, exports, dashboard, Ladder or Black Square changed.
- Next: reconstruct 484→493 separately, using Stage 139 and the dated Method-page sequence; retain all later P increments as append-only historical events.


**P=484 sequence correction:** PR #329 draft files were corrected before merge after Stage 139 was re-read. The National Opera fatality is 483→484 on Dec. 2; Novooleksandrivka is 484→485 at Dec. 3 00:19 and belongs in the 484→493 bridge. Do not reuse the earlier erroneous 484 date/incident mapping.


### P1 public-minimum bridge 484→493 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-484-493-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-484-493-INCIDENT-CROSSWALK-2026-12-21.csv`.
- Four P transitions; +9 total: Novooleksandrivka +1; Zaporizhia citywide revision +3 (two Dniprovsky building plus one separate Oleksandrivsky private-sector death); Oasis +4; Zaporizhia citywide +1, later allocated to Dniprovsky building.
- Fifth Kyiv Dec. 3 citywide death remains outside P=493 pending attribution/overlap, per Method page and Stage 139. The apparent wording conflict is resolved by the later 493→495 bridge: fifth Kyiv death excluded at P=493, then included as a citywide residual at P=495. No canonical ledger mutation is indicated.
- No canonical D/A/P totals, incident data, schema, exports, dashboard, Ladder or Black Square changed.


### P1 public-minimum bridge 493→495 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-493-495-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-493-495-INCIDENT-CROSSWALK-2026-12-21.csv`.
- P transitions: 493→494 (+1) Holosiivsky district residual; 494→495 (+1) fifth Kyiv Dec. 3 citywide death.
- Clarifies the prior P=493 exclusion of the fifth Kyiv death and its later P=495 inclusion. The ledger revision reason refers to the later inclusion; no canonical correction needed.
- No canonical D/A/P totals, incident data, schema, exports, dashboard, Ladder or Black Square changed.


### P1 corrected public-minimum bridge 495→500 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-495-500-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-495-500-INCIDENT-CROSSWALK-2026-12-21.csv`.
- Net +5 after Stage 336: Malyn +1; Dec. 4 evening Kyiv +2; Merefa +2. A provisional morning Kyiv +4 was temporarily included then withdrawn (502→498); it is preserved as a withdrawn event and not part of corrected P.
- The original Stage 171 P=500 and Stage 328 P=502 anchors are marked withdrawn. Corrected P=498 after Stage 336 and P=500 through Dec. 4 after Merefa are added as separate anchors.
- No canonical D/A/P totals, incident records, schema, exports, dashboard, Ladder or Black Square changed.
- Next: 500→501 (Khmelnytsky district, Dec. 5), then 501→507 and 507→513.


### P1 public-minimum bridge 500→501 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-500-501-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-500-501-INCIDENT-CROSSWALK-2026-12-21.csv`.
- One death: a woman killed in a Dec. 5 residential strike in Khmelnytsky district. P=500→501; exact settlement remains unspecified.
- Next: 501→507, two distinct Zaporizhia incidents.


### P1 public-minimum bridge 501→507 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-501-507-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-501-507-INCIDENT-CROSSWALK-2026-12-21.csv`.
- +6 across two distinct Zaporizhia incidents: Shevchenkivsky residential strikes +4 (successive updates 2→3→4), Balabyne shelter vicinity +2.
- Next: 507→513; six civilian/non-combatant deaths included, one scope-unresolved Izium death excluded.


### P1 public-minimum bridge 507→513 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-507-513-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-507-513-INCIDENT-CROSSWALK-2026-12-21.csv`.
- P +6 across five incidents: Rivne +1, Kvasyliv +1, Sloviansk +1, Kremenchuk +2, Shalyhyne +1.
- Izium +1 remains D documented but scope unresolved and excluded from P. Stage 339 therefore adds D +7 and P +6; arithmetic difference widens 49→50.
- No canonical scope adjudication or incident record changed.
- Next: 513→517 through Dec. 7, then 517→518 and 518→521 through Dec. 8.


### P1 public-minimum bridge 513→518 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-513-518-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-513-518-INCIDENT-CROSSWALK-2026-12-21.csv`.
- P +5: Kryvyi Rih +1, Izium +2, Naftogaz employee +1, Sloviansk +1.
- The Sloviansk Dec. 7 death is in P=518 per Method/Stage 353 and Interfax-Ukraine, but no distinct matching record exists in current `incidents.json` or `incident-ledger.csv`. Flag as P-only unmatched; do not invent an ID or merge into another incident. D backfill review required.
- No canonical data changed.
- Next: 518→521 (Vinnytsia +3), 521→522 (Zaporizhia +1).


### P1 public-minimum bridge 518→522 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-518-522-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-518-522-INCIDENT-CROSSWALK-2026-12-21.csv`.
- P +4: Vinnytsia +3 (Dec. 8) and Zaporizhia +1 (Dec. 8 event, reported Dec. 9). Both match current incident records.
- Prior 517→518 Sloviansk +1 remains P-only unmatched; this bridge does not resolve it.
- No canonical data changed.


### P1 public-minimum bridge 522→525 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-522-525-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-522-525-INCIDENT-CROSSWALK-2026-12-21.csv`.
- P +3: Kanivske civilian-car strike +1; Sloviansk FAB-250 residential strike +1; additional death in Filashkin's two-person Sloviansk daily toll +1 residual. No duplicate count or unsupported site assignment.
- Next: 525→527, two Bucha-district deaths.


### P1 public-minimum bridge 525→558 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-525-558-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-525-558-INCIDENT-CROSSWALK-2026-12-21.csv`.
- Six transitions, net +33: Bucha +2; Velykooleksandrivska farm +3; Krasnopillia family car +2; Oleksandrivskyi minibus +5 then +1 revision; separate municipal bus +20.
- Bus attacks explicitly kept separate; 557→558 is a minibus toll revision, not a new incident.
- No canonical data changed.
- Next: 558→559 Dnipro electric-locomotive death already public, ledger backfill only; then 559→562 and 562→565.


### P1 public-minimum bridge 558→565 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-558-565-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-558-565-INCIDENT-CROSSWALK-2026-12-21.csv`.
- P +7: Dnipro electric-locomotive fatality +1; Yasnohirka +2 and Kramatorsk +1; Dnipro private enterprise +1, separate railway infrastructure +1, Pokrovske teacher +1.
- The three latter Dec. 14 records were backfilled after already being included in the P=565 public tally. No second P addition for ledger backfills.
- No canonical data changed.
- Next: 565→566 Richky father; later 581→582 daughter; keep death date and public inclusion date distinct.


### P1 Richky delayed-death timing bridge — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-RICHKY-DELAYED-DEATH-TIMING-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-RICHKY-DELAYED-DEATH-CROSSWALK-2026-12-21.csv`.
- The same Dec. 14 incident `UA-SUM-RICHKY-2026-12-14-RESIDENTIAL-DRONE-STRIKE` contributes father +1 at P=565→566 on Dec. 15, and daughter +1 at P=581→582 on Dec. 16 after her death in hospital on Dec. 15.
- Inventory rows now map both transitions to the same incident ID, with distinct evidence and P effective dates. The intervening 566→581 +15 remains separate.
- This is a concrete delayed-death example for schema v2: event date, death date, report/recorded time and public-inclusion date are not interchangeable.
- Next: 566→581 (+15) Dec. 16 itemization.


### P1 public-minimum bridge 566→581 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-566-581-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-566-581-INCIDENT-CROSSWALK-2026-12-21.csv`.
- Replaces the aggregate +15 with eight transitions: Kyiv +7; Dnipro +1; Zaporizhia +1; Kharkiv morning missile strike +1; Kropyvnytsky +2 then +1; Mariivka +1; Kamianske railway +1 after civilian status confirmed.
- Explicitly excludes the 85-year-old Kharkiv residential-drone victim and later enterprise recoveries from this checkpoint; those are later P additions. The one Kharkiv death here is the initial morning missile-strike fatality.
- Kamianske railway death is one documented death; status resolution moves it into P, not a new death. Stage 373's correction must be retained.
- Next: 582→583 and 583→591; keep later Kharkiv additions separate from 566→581.


### P1 public-minimum bridge 582→583 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-582-583-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-582-583-INCIDENT-CROSSWALK-2026-12-21.csv`.
- One woman killed in a Dec. 16 attack on Zaporizhia's Dniprovsky district; P=582→583.

### P1 public-minimum bridge 583→591 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-583-591-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-583-591-INCIDENT-CROSSWALK-2026-12-21.csv`.
- P +8 across six transitions: Lubny +2; Kharkiv +2 (second enterprise death + separate 85-year-old woman); Stepne +1; Kharkiv district-level recovery +1 (later linked to enterprise); Zolochiv +1; Kharkiv enterprise fourth death +1.
- The first Kharkiv enterprise death was already included in 566→581. This bridge adds only the remaining three enterprise deaths plus the separate residential fatality. The 22:11 district-level recovery is not a separate incident; later reporting links it to the enterprise. The fourth man died in hospital Dec. 17.
- Zolochiv event date Dec. 15, death Dec. 16, P inclusion Dec. 17; exact attack village not established.
- No canonical data changed.
- Next: 591→592 (Ploske), then 592→594 (Sloviansk and Troitske).


### P1 public-minimum bridge 591→592 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-591-592-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-591-592-INCIDENT-CROSSWALK-2026-12-21.csv`.
- One 86-year-old man killed in Ploske on Dec. 17, reported by Synehubov Dec. 18 at 08:28; distinct from the Nov. 17 Ploske death.

### P1 public-minimum bridge 592→594 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-592-594-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-592-594-INCIDENT-CROSSWALK-2026-12-21.csv`.
- One death in Sloviansk and one in Troitske on Dec. 17, reported in Filashkin's Dec. 18 09:42 regional summary. Victims and exact fatal strikes are unspecified; separate settlement-level incident records only.
- Next: continue from P=594 through Dec. 17.


### P1 public-minimum bridge 594→598 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-594-598-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-594-598-INCIDENT-CROSSWALK-2026-12-21.csv`.
- P +4: Voznesenivsky district, Zaporizhia +1; Cherkasy +1; two Saturday Dec. 19 deaths in separate Zaporizhia attacks +2.
- The shortly-after-midnight DSNS aggregate of three includes the Friday Dec. 18 fatality already counted separately; only two Saturday deaths enter 596→598. The Saturday victims and districts remain unidentified; do not invent finer attribution.
- Next: 598→608, ten deaths across eight incident records.


### P1 public-minimum bridge 598→608 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-598-608-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-598-608-INCIDENT-CROSSWALK-2026-12-21.csv`.
- Ten deaths across eight records: Veselianka +1 (only new death in the regional four-person toll); Myropillia +2; Kramatorsk +2; Sloviansk +1; Prelesne +1; Adamivka +1; Druzhkivka +1; Kherson Dniprovsky +1 (artillery attribution corrected).
- Kept aggregate because the Method checkpoint does not establish a reliable within-bridge order. Donetsk Dec. 18 is settlement-split; Dec. 17 Sloviansk is separate from Dec. 18 Sloviansk. Kherson weapon attribution corrected to artillery.
- Next: 608→609 Berislav, already mapped to a single incident in the inventory.


### P1 public-minimum bridge 608→609 — completed read-only reconstruction

- Report: `fatality-ledger/p1-audit/P-608-609-BRIDGE-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-608-609-INCIDENT-CROSSWALK-2026-12-21.csv`.
- One 56-year-old man killed in Berislav at approximately 18:00 Dec. 20; Prokudin reported it Dec. 21 at 11:26. Event/death date Dec. 20; public report and P inclusion Dec. 21. P=608→609 through Dec. 20.
- No canonical data changed.


### P1 partial-inclusion carry-forward review, 421→609 — completed read-only negative-match check

- Report: fatality-ledger/p1-audit/PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.md.
- CSV: fatality-ledger/p1-audit/PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.csv.
- Nine candidates / D=53 / legacy export A label=53 (not independently adjudicated or v2-certified). Last incident-specific boundary: P=421 for eight records, P=427 for Oct. 22 Zaporizhia missile strike. Incident-specific P=39 / remainder 14 at those boundaries; eight partial, Nova Vodolaha fully included.
- No later named P increment for these nine IDs appears in the P inventory through 609 or in 518→609 post-snapshot increments. 421→518 aggregate carry-forward composition remains unresolved; absence of named increment does not prove no inclusion inside an unallocated aggregate.
- Do not alter approved nine/19 decision record or infer P=609 allocations. This is a user-review report only; no canonical changes.
- Next: continue row-by-row review of 318 implicit revisions and unresolved historical P composition.


### P1 148→167 historical checkpoint bridge — completed read-only reconciliation

- Report: fatality-ledger/p1-audit/P-148-167-BRIDGE-2026-12-21.md.
- Crosswalk: fatality-ledger/p1-audit/P-148-167-INCIDENT-CROSSWALK-2026-12-21.csv.
- Replaces anchors 161/163/165/167 with transitions: Dnipro initial +13; Chernihiv +2; Kremenchuk initial +2; combined Kremenchuk +1 and Dnipro +1. Total +19 fully assigned.
- The two deaths previously called residual/unassigned are the two 15-year-old girls in the central Chernihiv drone strike, explicitly recorded in Stage 28's 161→163 step and matched to the current incident record. They were absent only from the 42-row revision-only crosswalk, not the public checkpoint.
- Master P attribution report corrected to distinguish revision-only rows from complete checkpoint attribution. No canonical data changed.
- Next unresolved historical issue: Oct. 14 early bridge net +1 discrepancy by ≈92 and exact carry-through to ≈148.


### P1 318-row revision review status register — prepared read-only

- Report: fatality-ledger/p1-audit/IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.md.
- CSV: fatality-ledger/p1-audit/IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv (one row per each of 318 implicit revisions).
- Corrected candidate partition: 249 initial; 56 ordinary numeric increases; 9 delayed-death revisions / 10 deaths; 3 downward corrections; 1 same-value source/location correction. This supersedes the stale 249/58/7 split in earlier handoff notes.
- 249 initial records: structural inventory complete; 217 dated rows in P review inventory, 32 null effective dates; 45 of 217 have explicit named matches in the current P inventory (3 in 148→167 and 42 after 421), but these are not automatically initial quantities when later toll revisions exist.
- 56 ordinary increases: 42 non-null effective dates in master P attribution map (39 exact checkpoint/quantity matches still required; 3 exceptions); 14 null dates provisionally 7 interim/superseded and 7 exclusions.
- Nine delayed-death revisions represent ten deaths: four historical P inclusions and six outside demonstrated P (Lozova three, Chornomorsk three); timing caveats remain.
- No canonical schema/data change; register is a source-audit status tool, not final revision_kind adjudication.


### P1 Oct. 14/16 historical subtotal carry-forward — reconciled, no correction authorized

- Report: fatality-ledger/p1-audit/P-OCT14-OCT16-CARRYFORWARD-TO-427-2026-12-21.md.
- Crosswalk: fatality-ledger/p1-audit/P-OCT14-OCT16-CARRYFORWARD-TO-427-2026-12-21.csv.
- Stage 122: Oct. 14 82→92 published +10 vs nine distinct additions, net +1.
- Stage 124: Oct. 16 95→98 adds +3 against final Kharkiv market toll 2, second +1. Both one-death overstatements are carried into ≈148 and no subtraction is recorded through 421/427.
- Separate history: Chabany +3 temporarily included/removed, then re-included 118→121; 121→123 +2 scope change unallocated; 123→148 +25 itemized.
- Do not reduce P=427 or later totals. Complete incident-level roster of ≈148 and 148→421 remains necessary.


### P1 public-minimum bridge 167→246 — completed read-only reconstruction

- Report: fatality-ledger/p1-audit/P-167-246-BRIDGE-2026-12-21.md.
- Crosswalk: fatality-ledger/p1-audit/P-167-246-INCIDENT-CROSSWALK-2026-12-21.csv.
- Replaces anchors 173/174/192 with transitions and reconciles 15 transitions, P +79, through 246. Maps the 167→173 +6 (Kyiv +1, Dnipro station +1, Izium public-health +4), 173→174 Izium +1, 174→192 Komyshuvakha +18, and 192→246 additions through Stage 45.
- Komyshuvakha interim tolls are replacements, not additive: 18→26 +8, 31→37 +6, 43→53 +10. The 207→211 Dnipro checkpoint includes only one of the final two deaths; the second remains outside that subtotal.
- Late Oct. 30–31 deaths in 230→236 are reported Nov. 5; event dates remain unchanged. Two Nov. 1 police officers are separate from Komyshuvakha's humanitarian-hub toll.
- Next: continue 246→421 using Stages 45–52; preserve all interim/replacement and delayed-death distinctions.


### P1 null-date membership closeout — Chernihiv excluded, two indeterminate remain

- Stage 371 recovered National Police post 84131, Chernihiv City Council post 5052 and Bryzhynskyi post 4483. It closes the Dec. 9 Chernihiv shopping-centre death's historical P membership as **excluded**: P remained 523 through Dec. 9 and rose to 525 on Dec. 10 for two Sloviansk deaths.
- Updated `NULL-EFFECTIVE-DATE-REVIEW-2026-12-21.csv` and the 318-row review status register. Keep the Chernihiv `ledger_effective_at` null; no public addition.
- Two membership cases remain formally indeterminate: Oct. 8 Kyiv morning fatality and Nov. 12 Bilenke fatality. Preserve both null dates.
- No canonical incidents, revisions, schema, D/A/P totals or public outputs changed.




### P1 public-minimum bridges 518→523 — completed read-only documentation

- 518→521 report: `fatality-ledger/p1-audit/P-518-521-BRIDGE-2026-12-21.md`; crosswalk row in `P-518-523-INCIDENT-CROSSWALK-2026-12-21.csv`. Vinnytsia civilian-infrastructure attack +3, Stage 353.
- 521→522 report: `fatality-ledger/p1-audit/P-521-522-BRIDGE-2026-12-21.md`. One Dec. 8 Zaporizhia city death reported Dec. 9.
- 522→523 report: `fatality-ledger/p1-audit/P-522-523-BRIDGE-2026-12-21.md`. Separate Dec. 9 Kanivske civilian-car death.
- All three transitions already existed in the P checkpoint inventory and were independently checked against the canonical incident records and source links; this PR adds explanatory bridge reports and a three-row crosswalk only.
- The preceding 517→518 Sloviansk death remains a P-only unmatched item with no distinct D record located. Do not invent an incident ID or merge it into another record.
- No canonical incidents, scope decisions, D/A/P totals, schema, exports, dashboard, Ladder or Black Square changed.
- Next: follow the status register's row-by-row review, beginning with initial-record source-content and exact P checkpoint matching; do not treat legacy `ledger_effective_at` as proof of P inclusion.




### P1 initial-record P matching — Oct. 11 selected subtotal (five rows completed)

- Report: `fatality-ledger/p1-audit/INITIAL-RECORD-OCT11-P-MATCH-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/INITIAL-RECORD-OCT11-P-MATCH-2026-12-21.csv`.
- Five initial records matched at incident-level P quantities: Darnytsky 2, Desniansky 2, Solomiansky 2, Pokrovske/Nikopol 1, Zaporizhia 20; total 27.
- The Oct. 11 page label is approximate (≈80). Pryluky P=22 and Kramatorsk bus historical P=33 are separately covered in the 42-row ordinary-increase map; seven named incident rows sum to 82. Do not turn the rounded label into an exact 80.
- Solomiansky current D=3 vs Oct. 11 P=2; Zaporizhia current D=23 vs Oct. 11 P=20. Later deaths must not be retroactively assigned to the initial checkpoint.
- Updated the two audit CSVs and status register only; no canonical records or P totals changed.
- Remaining positive dated initial records without completed named P matches: 212 of 217. Continue with the next dated checkpoint cohort; preserve the 172 without named post-421 matches as a broader subset, not an independent total to add to 212.


### P1 public-minimum bridge 246→305 — completed read-only reconstruction

- Report: fatality-ledger/p1-audit/P-246-305-BRIDGE-2026-12-21.md.
- Crosswalk: fatality-ledger/p1-audit/P-246-305-INCIDENT-CROSSWALK-2026-12-21.csv.
- Reconciles 22 transitions, +59, through Nov. 15; 41 incident-level allocations. Fills all previously partial 246→305 inventory rows.
- Preserves Brovary's Nov. 6 event/Nov. 7 hospital-death timing; Chornomorsk's one initial P death versus three later hospital deaths; Saltivsky's second death only; Yahotyn's separate initial/repeat strikes; passenger-bus delayed death; separate Kosmichny industrial victim and Cobra rescuer; and Zolota Balka duplicate-source deduplication.
- Next: continue 305→421 through Stages 47–52, retaining unresolved aggregate clusters and hospital-death distinctions.


### P1 public-minimum bridge 305→421 — completed read-only reconstruction

- Report: fatality-ledger/p1-audit/P-305-421-BRIDGE-2026-12-21.md.
- Crosswalk: fatality-ledger/p1-audit/P-305-421-INCIDENT-CROSSWALK-2026-12-21.csv.
- Reconciles 40 transitions, +116, through Nov. 26; 67 incident-level allocations. Fills all previously partial 305→421 inventory rows.
- Preserves interim toll replacements (Komyshuvakha, Odesa, Kyiv, Dymer), hospital-death timing (Chernihiv, Zimin, Seredyno-Budska), separate same-city incidents, and region-level attribution where no settlement is sourced.
- Next: complete 421→609 residuals and reconcile all 167→609 matches to the 217 initial-record P review; 421→518 aggregate carry-forward remains partially unresolved.


### P1 public-minimum bridge 525→557 — completed read-only reconstruction

- Report: fatality-ledger/p1-audit/P-525-557-BRIDGE-2026-12-21.md.
- Crosswalk: fatality-ledger/p1-audit/P-525-557-INCIDENT-CROSSWALK-2026-12-21.csv.
- Aggregate +32 decomposed into 525→537 +12 (Bucha 2, Velykooleksandrivska 3, Krasnopillia 2, Oleksandrivskyi minibus 5) and 537→557 +20 (separate municipal bus).
- The minibus sixth death is a separate 557→558 +1 on Dec. 12; the 20 municipal-bus deaths are a distinct incident. Aggregate 525→557 is summary only, not additive to components.
- No canonical data changed.
- Next: investigate the unmatched P=517→518 Sloviansk death; no incident ID should be invented.




### P1 Oct. 14 initial-record / revision checkpoint remap — completed read-only correction

- Report: `fatality-ledger/p1-audit/INITIAL-RECORD-OCT14-P-MATCH-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/INITIAL-RECORD-OCT14-P-MATCH-2026-12-21.csv`.
- Reconciles 80→81→82→85→89→90→92 from Stage 122 and six method-page commits. Initial P cohorts: Desniansky first death +1 at 80→81; Holosiivsky first death +1 at 82→85; Lutsk initial three are part of cumulative P=4 cohort at 85→89.
- Corrected two shifted allocations in the 42-row ordinary-increase map: Desniansky REV-002 now 81→82; REV-003 now 85→89. The previous map incorrectly placed them at 80→81 and 81→82, conflicting with the initial-record P inclusion and Stage 122 sequence.
- P inventory rows 80→81, 81→82, 82→85, 85→89, 89→90 and 90→92 now have incident IDs and explicit attribution notes.
- The displayed +3 at 82→85 contains only one new Holosiivsky death; two Desniansky deaths were already in P=82. The displayed +4 at 85→89 describes five distinct additions (third Desniansky + four Lutsk). Net +1 historical discrepancy remains open; no correction to P authorized.
- No canonical records, revisions, effective dates, scope decisions, D/A/P totals or public outputs changed.
- Next: continue initial-record P matching by dated checkpoint cohort; keep the ≈92→≈118→≈148 carry-forward discrepancy unresolved pending direct evidence.


### P1 initial-record P matching — Oct. 15–16 (two rows completed)

- Report: `fatality-ledger/p1-audit/INITIAL-RECORD-OCT15-16-P-MATCH-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/INITIAL-RECORD-OCT15-16-P-MATCH-2026-12-21.csv`.
- Oct. 15 Kropyvnytskyi: P=3 / D=3, transition 92→95.
- Oct. 16 Kharkiv market: historical P=3 / current D=2, transition 95→98. Later official correction did not subtract one from the historical subtotal; preserve both values and do not adjust P retrospectively.
- No canonical data or public totals changed.
- Next initial-record cohort: Oct. 19 onward; keep the Oct. 14 and Oct. 16 one-death historical overstatements distinct.


### P1 Oct. 22 121→123 attribution corrected by Stage 130 — completed read-only reconciliation

- Report: `fatality-ledger/p1-audit/P-121-123-ATTRIBUTION-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/P-121-123-ATTRIBUTION-2026-12-21.csv`.
- Stage 130 supersedes Stage 63/124's preliminary interpretation of 121→123 as an unallocated scope change. The contemporaneous project update at 16:53:38 UTC explicitly attributes +2 to the two people killed in the Zaporizhia private-house strike (OVA post 68556); dashboard commit 93499a33 is timestamped 16:52:18 UTC.
- Initial two-death revision is matched to P=2 at 121→123. The third victim was reported at 18:22 UTC, after the dashboard commit, and is confirmed excluded from historical P. Null `ledger_effective_at` retained for REV-002.
- Updated initial-record P review, 318-row status register, 61-row null-date review, P checkpoint inventory and Oct. 14–16 carry-forward report/CSV. No canonical record or public total changed.
- Next: continue initial-record checkpoint matching from Oct. 19 onward, keeping the two one-death overstatements (Oct. 14 and Oct. 16) separate from the correctly attributed 121→123 Zaporizhia addition.


### P1 initial-record P matching — Oct. 19–21 cohort (five rows completed)

- Report: `fatality-ledger/p1-audit/INITIAL-RECORD-OCT19-21-P-MATCH-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/INITIAL-RECORD-OCT19-21-P-MATCH-2026-12-21.csv`.
- Five initial records matched: Kyiv Oct. 19 +1 (98→99); Holosiivsky Oct. 20 +1 (102→103); Kramatorsk heating workers +3 and Sviatoshynsky +2 (100→105); Korotych +2 (105→116).
- Chabany's three deaths were temporarily included at 99→102 and removed at 103→100; no current canonical record or invented incident ID.
- 105→116 also includes the cumulative Sloviansk high-rise P=9 final-toll cohort; earlier interim tolls 1/6 are not additive.
- Updated the initial-record review, 318-row status register, P checkpoint inventory and handoff only; no canonical data or public total changed.
- Next: initial-record P matching from Oct. 22 onward; 121→123 Zaporizhia +2 is now directly attributed by Stage 130, third victim excluded.


### P1 D backfill review: unmatched Sloviansk death at 517→518

- Report: fatality-ledger/p1-audit/P-517-518-SLOVIANSK-D-BACKFILL-REVIEW-2026-12-21.md.
- Candidate crosswalk: fatality-ledger/p1-audit/P-517-518-SLOVIANSK-D-BACKFILL-REVIEW-2026-12-21.csv (companion CSV is already on main).
- Interfax-Ukraine (Dec. 8, 11:13) and Novosti Donbas (Dec. 8, 08:34), both citing Donetsk OVA head Vadym Filashkin, support one resident killed in Sloviansk on Dec. 7; Novosti identifies a 51-year-old man. Two injuries are excluded.
- P=517→518 +1 is evidence-supported, but no distinct canonical incident exists. Exact site and original Filashkin post URL remain unverified. No incident ID assigned and no canonical data changed.
- Next: verify original Filashkin post and approve city-level D backfill before creating a record.




### P1 initial-record P matching — Oct. 22–25 cohort (eight rows completed)

- Report: `fatality-ledger/p1-audit/INITIAL-RECORD-OCT22-25-P-MATCH-2026-12-21.md`.
- Crosswalk: `fatality-ledger/p1-audit/INITIAL-RECORD-OCT22-25-P-MATCH-2026-12-21.csv`.
- Oct. 22 initial records: Lymanivka +1 at 116→117; Kyiv Dniprovsky ballistic attack +1 at 117→118.
- Chabany +3 re-included historically at 118→121 after corroboration; no current canonical record/ID. The current structured ledger later excludes these deaths.
- Zaporizhia initial two deaths +2 at 121→123 are directly attributed under Stage 130; the third victim remains excluded (separate report).
- Oct. 25 cohort: six initial records and nine deaths at 123→132 (Synelnykove 4; Kharkiv Novobavarsky 1; Chernihiv 1; Dnipro 1; Kramatorsk 1; Sloviansk 1).
- Updated initial-record P review, status register, checkpoint inventory and handoff only; no canonical data or public totals changed.
- Next: continue initial-record P matching from Oct. 26 onward.


### P1 initial-record P matching — Oct. 26–28 cohort (eight records completed)

- Report and crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-OCT26-28-P-MATCH-2026-12-21.{md,csv}.
- Eight initial records matched to historical P transitions: Kramatorsk 137→138; Pavlohrad and Yasnohirka within 138→141; Kyiv 141→142; Sukhanivka and Iverske within 143→146; Novodonetske 146→147; Kharkiv 147→148.
- The 138→141 transition also contains the separate Kherson minibus death; 143→146 also contains the separate Oct. 25 Kramatorsk death.
- Updated the initial-record P review, 318-row status register and checkpoint inventory only. No canonical incidents, schema, revision objects, effective dates, D/A/P totals, exports, dashboard, Ladder or Black Square changed.
- Next: continue initial-record P matching from Oct. 29 onward; preserve the Oct. 14/16 overstatements and 421→518 aggregate carry-forward as unresolved historical questions.


### P1 initial-record P matching — Oct. 29 cohort (five records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-OCT29-P-MATCH-2026-12-21.{md,csv}.
- Five initial records (D=22) match P=22: Dnipro station 13 (148→161); Chernihiv 2 (161→163); Kremenchuk 2 (163→165); Izium public-health institution 4 (167→173); Kyiv 1 (167→173).
- Three subsequent revisions add P=3 separately: Dnipro 13→14 (+1 at 165→167), Dnipro 14→15 (+1 at 167→173), Kremenchuk 2→3 (+1 at 165→167). Total P contribution of the five incidents through Oct. 30 is 25.
- The fifth Izium public-health employee death is excluded from historical P through 421; the separate 59-year-old Izium fatality is not in 148→173, and later P inclusion remains unestablished. Both retain null effective dates.
- Five initial-record rows and ten status-register rows updated. No canonical incident, revision, effective date, D/A/P total or public output changed.
- Next: proceed to Oct. 30–Nov. 3 initial records, carefully separating event date from later P inclusion (including the Nov. 5 +6 transition at 230→236).


### P1 initial-record P matching — Nov. 5 checkpoint cohort (six records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-NOV5-P-MATCH-2026-12-21.{md,csv}.
- Six initial records match P=8: five late-reported Oct. 30–31 incidents contribute six deaths at 230→236; the Nov. 1 Komyshuvakha police-vehicle incident contributes two delayed deaths at 225→229.
- 225→229 (+4) is separated into Komyshuvakha 40→42 (+2) and the two police officers (+2); no conflation with the 72-death humanitarian-hub incident.
- Separate Oct. 31 Sloviansk death is not in 230→236; later P membership remains unresolved and its effective date stays null.
- Six initial-record rows and eight status-register rows updated. No canonical incident, revision, effective date, D/A/P total or public output changed.
- Next: proceed to Nov. 2–3 records and reconstruct the Komyshuvakha cumulative revision chain without double-counting intermediate totals.


### P1 initial-record P matching — Nov. 2–4 cohort (ten records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-NOV2-4-P-MATCH-2026-12-21.{md,csv}.
- Ten initial records matched. Komyshuvakha initial one-death report plus 1→18 revision = P=18 at 174→192; four Donetsk-region deaths = P=4 at 200→207; separate Izium death = P=1 at 173→174; four Nov. 3 records = P=4 across 207→211, 211→212 and 221→222.
- Komyshuvakha cumulative chain contributes P=40 through Nov. 4. Interim 24 and 33 reports are not separate P additions.
- Dnipro morning strike final D=2, but only one death is assigned to 207→211; second death remains unresolved for later P inclusion.
- Current D across these ten incidents is 82; P through Nov. 4 is 49. The 33 difference is not classified as permanent exclusion; A remains unassessed.
- Ten initial-record rows and nineteen revision-status rows updated. No canonical incident, revision, effective date, D/A/P total or public output changed.
- Next: continue Nov. 4–6 and later P checkpoints, including delayed deaths and the Komyshuvakha 42→43, 43→50→53 sequence.


### P1 initial-record P matching — Nov. 5–7 cohort (nine records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-NOV5-7-P-MATCH-2026-12-21.{md,csv}.
- Nine initial records (D=12) match P=12: Bilenke +1 and Vilniansk +2 at 222→225; Serhiivka +2, Yasnohirka +2, Putyvl +1, Antonivka +1, Kramatorsk +1 and Sarny +1 within 246→254; Brovary delayed death +1 at 254→256.
- Komyshuvakha's 43→50→53 source sequence contributes net +10 at 236→246; the 50 report is interim, not an extra +7.
- Nine initial-record rows and eleven status-register rows updated. No canonical incident, revision, effective date, D/A/P total or public output changed.
- Next: continue from Nov. 7 onward, with particular attention to the 254→256 delayed-death bridge and subsequent Komyshuvakha revisions.


### P1 initial-record P matching — Nov. 7–11 cohort (17 records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-NOV7-11-P-MATCH-2026-12-21.{md,csv}.
- Seventeen initial records (D=25) match P=25 across 254→282. Lypova Dolyna is the second death in 254→256 alongside Brovary; the later checkpoints map the listed Bilenke/Druzhkivka/Kramatorsk, Odesa, Bezruky, Dnipro/Nikopol, warehouse, Kramatorsk/Sloviansk, Vyshhorod, Ladyzhyn, Dnipro and Marhanets contributions.
- Komyshuvakha 53→55 adds P=2 at 263→265. Stage 46 leaves Kramatorsk and Dnipro multi-death groups at the supported aggregate level; no individual strike allocation is inferred.
- Seventeen initial-record rows and eighteen status-register rows updated. No canonical incident, revision, effective date, D/A/P total or public output changed.
- Next: continue from Nov. 11 onward, checking later checkpoint records for the two Yahotyn incidents and Chornomorsk market attack rather than assigning them from the Nov. 11 date alone.


### P1 initial-record P matching — Nov. 11–15 cohort (15 records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-NOV11-15-P-MATCH-2026-12-21.{md,csv}.
- Fifteen dated initial records (entry values D=22) match P=22 across 282→305.
- Saltivsky partial inclusion: D=2/P=1 through 421. First death excluded after ≈283 baseline; second death adds 283→284 (Stage 97).
- Chornomorsk partial inclusion: D=4/P=1 through 421. Initial scene death at 282→283; three later hospital deaths excluded through 421 (Stage 47).
- Fifteen dated initial-record rows and nineteen revision-status rows updated. No canonical incident, revision, effective date, D/A/P total or public output changed.
- Next: reconcile Nov. 16's 305→316 cohort and the separate 316→333 Komyshuvakha 55→72 revision; retain later hospital deaths and subsequent incident cohorts as separate questions.


### P1 initial-record P matching — Nov. 16 cohort (eight records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-NOV16-P-MATCH-2026-12-21.{md,csv}.
- Eight initial records (D=11) match P=11 at 305→316 on Nov. 16.
- Komyshuvakha 55→72 contributes P=17 at 316→333; four missing persons are not counted.
- Chernihiv two scene deaths are included at 305→316; the third hospital death is separately matched at 336→337 on Nov. 17.
- Eight initial-record rows and ten revision-status rows updated. No canonical incident, revision, effective date, D/A/P total or public output changed.
- Next: continue with the remaining Nov. 16–18 delayed and later-reported deaths, especially Dnipro, Kramatorsk, Sloviansk, Kherson, Svitlovodsk, Mykolaiv and Zaporizhia records.


### P1 initial-record P matching — Nov. 17–18 cohort (18 records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-NOV17-18-P-MATCH-2026-12-21.{md,csv}.
- Eighteen initial records (entry values D=24) matched across 333→360; initial P=24. Two further revisions add P=2 (Zaporizhia industrial 1→2 at 337→338; Odesa central strikes 3→4 at 357→358). Chernihiv's third hospital death is separately mapped at 336→337. Together these account for the full +27.
- The Dnipro second death, Kherson water-utility operator, doctor Zimin's delayed death and Chervona Khvylia are at 345→350; four Donetsk deaths at 353→357; Ploske and separate Nov. 18 Kushuhum deaths at 358→360.
- Eighteen initial-record rows and twenty status-register rows updated. No canonical incident, revision, effective date, D/A/P total or public output changed.
- Next: continue from Nov. 18 onward, keeping later revisions and event dates separate.


### P1 initial-record P matching — Nov. 19–20 cohort (five records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-NOV19-20-P-MATCH-2026-12-21.{md,csv}.
- Five initial records (entry values D=8) match initial P=8 across 360→368. Chernihiv-region roundup fatality is matched at 362→363 but remains geographically unlocated in the source.
- Kyiv ballistic toll: initial +3 at 363→366; revision +3 at 368→371; seventh death +1 at 371→372. Final P=7, not 3+6+7.
- Five initial-record rows and seven status-register rows updated. Nov. 20 Kryvyi Rih, Nikopol and Zaporizhia regional records are not in 363→372 and are reserved for the next checkpoint review.
- No canonical incident, revision, effective date, D/A/P total or public output changed.


### P1 initial-record P matching — Nov. 20–22 cohort (nine records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-NOV20-22-P-MATCH-2026-12-21.{md,csv}.
- Nine initial records (entry values D=14) match P=14 across 372→391: Kryvyi Rih 2; Dymer initial 2; Nikopol 1; Zaporizhia aggregate 2; Dymer later 5; Vyshneve 3; Bila Tserkva 1; Dnipro 1; Novoslobidska 1; Zaporizhia enterprise 1.
- Dymer later recovery chain adds +4 at 391→395 and +1 at 407→408; final D=12/P=12 by Nov. 24. Do not re-add initial two bodies.
- Stepaniivka, Dnipro and Sloviansk records with Nov. 23 public dates remain for the next checkpoint mapping.
- Nine initial-record rows and seventeen status-register rows updated. No canonical incident, revision, effective date, D/A/P total or public output changed.


### P1 initial-record P matching — Nov. 23–26 cohort (18 records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-NOV23-26-P-MATCH-2026-12-21.{md,csv}.
- Eighteen initial records (entry values D=25) match P=25 across 395→421. Contributions include Sloviansk 2 + Stepaniivka 1; Zaporizhia clinic 3; two separate Nikopol deaths; Zaporizhia residential 2 + Kramatorsk evacuation vehicle 2; Korosten, Bila Tserkva, Odesa district, Podilsk, Fedorivka, Sumy car, Seredyno-Budska delayed death, Malyn, Kharkiv Novobavarsky 2, Sloviansk Nov. 25, and Dovzhyk 2.
- Sloviansk Nov. 22 cumulative toll is 2 at395→398, +3 at430→433, +5 at470→475; final P=10 through Dec. 2.
- Dymer +4 at391→395 and +1 at407→408 complete the 391→421 +30 bridge alongside these 18 initial records.
- Eighteen initial-record rows and twenty status-register rows updated. No canonical incident, revision, effective date, D/A/P total or public output changed.
- Next: review the four remaining dated initial records, the post-421 transitions, and the unresolved partial-inclusion exceptions before closing P1.


### P1 initial-record P matching — Oct. 22–26 bridge (six records completed)

- Report/crosswalk: fatality-ledger/p1-audit/INITIAL-RECORD-OCT22-26-P-MATCH-2026-12-21.{md,csv}.
- Six initial records (entry values D=7) match P=7 across 132→137 (+5), 138→141 (+1), and 143→146 (+1).
- The 132→137 +5 is itemized as Nikopol/Marhanets 1, Lozova market initial 2, Konotop farm 1, Yarova 1.
- Kramatorsk Oct. 25 is P=1 at143→146; Kherson minibus passenger is P=1 at138→141.
- Lozova D=5/P=2 through421; three later hospital deaths remain excluded from 148 and421.
- Six initial rows, six status rows and one checkpoint-inventory row updated. No canonical incident, revision, effective date, D/A/P total or public output changed.
- Next: address the remaining historical subtotal anomalies, especially Oct. 14/16 and the Oct. 20 Chabany temporary inclusion/removal.


### P1 historical subtotal anomalies — Oct. 14 and Oct. 16 (read-only finding)

- Stage 122 reconstructs 82→92: 82→85 adds +3 to the displayed subtotal although only one new death is distinct (two Desniansky deaths are repeated); 85→89 adds +4 although five distinct deaths are described (third Desniansky +1 and Lutsk +4); 89→90 adds the second Holosiivsky death +1; 90→92 adds two Lutsk deaths +2. Distinct additions total nine; displayed P rises ten. Conditional on the ≈82 baseline, P≈92 is one above the ≈91 distinct-death arithmetic.
- Stage 124 separately confirms the Oct. 16 Kharkiv market update added P=3 while current incident D=2; no -1 dashboard correction is recorded.
- Chabany temporary inclusion/removal and the later 118→121 P-only re-inclusion are separate from these two anomalies.
- The 121→123 +2 is a scope/method change with no incident allocation; do not assign it to two deaths.
- The 148→421 bridge is additive and contains no recorded subtraction for either overstatement, but it is not a complete incident roster. No correction to current P=427 is authorized by these findings alone.
- No canonical incident, effective date, D/A/P total or public output changed. Report: P-HISTORICAL-SUBTOTAL-ANOMALIES-OCT14-OCT16-2026-12-21.md.


---

## P1 read-only audit continuation — 21 December 2026

**Working branch:** `p1-initial-record-oct26-28-p-match-2026-12-21`  
**PR:** [#382 — P1 read-only audit](https://github.com/abdymok/40/pull/382)  
**Latest completed work:** initial-record P closeout, revision-level P mapping, and P=609 partial-inclusion carry-forward.

### Closed in this pass

- **All 249 initial records** now have explicit P dispositions. The 217 dated records are 196 MATCHED, 19 MATCHED_TO, one HISTORICAL P=, and one INCLUDED IN CUMULATIVE. The 32 null-effective-date records are 24 confirmed exclusions through P=609, five interim/superseded initial tolls with no separate P addition, two indeterminate historical-membership cases, and one zero placeholder. See `INITIAL-RECORD-P-REVIEW-CLOSEOUT-2026-12-21.md` and `INITIAL-RECORD-NULL-DATE-P-CLOSEOUT-2026-12-21.md`.
- **69/69 non-initial revision rows** in the 318-row status register now have a P disposition or an explicit bounded historical outcome. The 13 remaining master-map rows were matched; 11 interim/superseded/exclusion rows were closed; the three downward-correction cases retain their historical P-vs-current-D distinctions.
- The five previously blank Nov. 27 checkpoint rows (427→435) now carry incident IDs from the completed initial-record crosswalk.
- **Partial inclusion through P=609:** eight partial incidents retain 14 deaths outside P; Nova Vodolaha is fully included (six of six). The 421→609 inventory has 91 transition rows; 88 additive transitions sum exactly +188 (=609−421). Excluded from that sum are the withdrawn 495→499 +4, the 525→537 +12 component subtotal, and the 525→557 +32 aggregate summary. The only additive row without an incident ID is 517→518 +1, described as a new Dec. 7 Sloviansk death, unrelated to the nine candidates. No candidate ID appears in any additive transition. See `PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.md` and its CSV.
- Kramatorsk bus P=33/current D=30 and Kharkiv market P=3/current D=2 are retained as historical discrepancies. No negative P checkpoint is evidenced; do not subtract by arithmetic.

### Still open — do not call P1 globally complete

1. All 249 structurally inventoried initial records now have P dispositions: 217 dated records and 32 null-effective-date records. The 32 null-date dispositions are 24 confirmed exclusions through P=609, five interim/superseded initial tolls with no separate P addition, two indeterminate historical-membership cases (Oct. 8 Kyiv morning and Nov. 12 Bilenke), and one zero placeholder. The source content of all 249 records has not been comprehensively re-audited; preserve both indeterminate null dates.
2. The early Oct. 14–16 subtotal anomalies, 121→123 scope/method change and Chabany temporary inclusion/removal remain separately documented. No public correction is authorized.
3. The nine/19 approved decision record has not been rewritten. The P=609 carry-forward follow-up closes the eight remainder quantities (14 deaths) through the current checkpoint sequence, but any formal decision-record revision requires separate user review.
4. Final `revision_kind` assignment, schema migration, canonical changes and downstream publication remain separate approval gates.

### Safety boundary

All work above is confined to read-only audit artifacts and handoff notes. No canonical `incidents.json`, schema, revision object, `ledger_effective_at`, D/A/P total, export, chronology, dashboard, Ladder or Black Square output was changed. PR #382 remains unmerged. Check the latest workflow runs for the current PR head before describing validation as green. Do not merge or publish without explicit user approval.


---

## P1 evidence-limit closeout and documentation consistency sweep — Dec. 21, 2026

The 318-row P register is closed at the disposition level: 249 initial records and 69 later implicit revisions all have explicit P dispositions or bounded historical outcomes. All 249 initial records have row-level contemporaneous source-content review (248 without an unresolved incident-attribution flag; one Kyiv Sviatoshynsky Dec. 2 attribution unresolved). This is not an exhaustive re-audit of every underlying source document and does not certify A; final semantic revision-kind assignment remains proposed, not approved.

### Two remaining historical-membership cases

The only explicit P membership indeterminacies are:
- Oct. 8 Kyiv morning fatality: distinct from the Solomiansky shop deaths, but inclusion in the rounded ≈80 Oct. 11 selected subtotal cannot be established.
- Nov. 12 Bilenke fatality: incident death established, but no victim-level crosswalk to the 288→292 public increment or unrounded subtotal has been recovered.

Both remain INDETERMINATE with null ledger_effective_at. The evidence review is closed at the current source boundary; reopen only on the specific evidence listed in `fatality-ledger/p1-audit/P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md`.

### Updated decision proposal

Created `fatality-ledger/P1-DECISION-RECORD-ADDENDUM-PROPOSED-2026-12-21.md` for review; the original decision record remains unchanged. It proposes:
- distinguish pinned snapshot D=658/P=608 from current-main D=659/P=609 through Dec. 20;
- replace the candidate nine/19 partial-inclusion allocation with the evidence-supported eight partial / 14 remainder plus one fully included Nova Vodolaha result;
- retain the two indeterminate P memberships;
- keep A uncertified until the approved scope adjudication/migration process.

### Documentation consistency

Refreshed:
- `fatality-ledger/p1-audit/README.md`;
- `INITIAL-RECORD-P-REVIEW-CLOSEOUT-2026-12-21.md`;
- `NULL-EFFECTIVE-DATE-AUDIT-2026-12-21.md`;
- `IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.md` and its CSV.

The two status-register next actions now point to the evidence-limit reopening conditions, not the already-completed post-421 bridge.

### Next action

Maintainer review of the original P1 decision record and proposed addendum. Do not merge PR #382, edit canonical data, assign final revision kinds, migrate schema, or regenerate public outputs without explicit approval. Current PR-head validation must be checked again after the documentation updates.


---

## Proposed semantic revision-kind map — Dec. 21, 2026

Created a proposed row-by-row mapping for all 318 revisions lacking an explicit legacy revision_type:
- 249 initial_record (all 249 now have row-level contemporaneous source-content review; one incident-attribution exception remains);
- 56 fatality_count_increase (32 source-content reviewed; 24 still only row-inventoried with reasons/source IDs);
- nine delayed_death (matched to the existing timing crosswalk);
- three fatality_count_decrease;
- one source_evidence_update.

Artifacts:
- fatality-ledger/p1-audit/PROPOSED-REVISION-KIND-MAP-318-2026-12-21.csv
- fatality-ledger/p1-audit/PROPOSED-REVISION-KIND-MAP-REVIEW-2026-12-21.md

One additional candidate needs explicit timing review: Kherson Korabelny Oct. 17 REV-002, the second death, reported after the attack and not included in the nine-row delayed-death crosswalk. It remains provisionally fatality_count_increase with TIMING_REVIEW_REQUIRED; do not finalize the kind until actual death date is verified. Eight separately explicit event_date revisions in the 61-row null-date inventory are outside the 318 implicit-type map.

All proposed rows are marked PROPOSED_NOT_APPROVED. No canonical revision, schema, effective date, P checkpoint, export or public output was changed. Next: source-review the 24 upward revisions still marked row-inventoried, resolve the Korabelny timing exception, then request approval of the semantic map. Only after approval should a read-only migration report be prepared.


### Semantic-map correction — Korabelny delayed death verified, Dec. 21

The prior proposed 56 ordinary / 9 delayed split is superseded. MOST's Oct. 18 report (20:12) states that the 58-year-old injured in the Oct. 17 Kherson Korabelnyi attack died in hospital on Oct. 18:
https://most.ks.ua/en/news/url/u-likarni-pomer-cholovik-travmovanij-aviaudarom-po-korabelnomu-rajonu/

The timing crosswalk now has ten revisions representing eleven deaths. The proposed 318-row semantic map is now:
- 249 initial_record;
- 55 fatality_count_increase;
- 10 delayed_death;
- 3 fatality_count_decrease;
- 1 source_evidence_update.

The Korabelny death is outside P through P=609: it is absent from the itemized 98→421 historical bridge and the 421→609 additive checkpoint inventory. Four delayed deaths are included in historical P; seven are outside P through 609 (three Lozova, three Chornomorsk, one Korabelny). The 55 ordinary increases comprise 32 source-content-reviewed rows and 23 rows still requiring source-content review. The Korabelny row is now evidence-reviewed, with event date Oct. 17 and death date Oct. 18 separately preserved.

Updated artifacts:
- fatality-ledger/p1-audit/DELAYED-DEATH-TIMING-CROSSWALK-2026-12-21.csv
- fatality-ledger/p1-audit/PROPOSED-REVISION-KIND-MAP-318-2026-12-21.csv
- fatality-ledger/p1-audit/PROPOSED-REVISION-KIND-MAP-REVIEW-2026-12-21.md
- fatality-ledger/p1-audit/IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv and .md
- fatality-ledger/p1-audit/REVISION-LEVEL-P-REVIEW-CLOSEOUT-2026-12-21.md
- fatality-ledger/p1-audit/README.md

All proposed kinds remain PROPOSED_NOT_APPROVED. No canonical revision, effective date, schema, P checkpoint, export or public output was changed.


### Ordinary-increase source review — Dec. 21 update

Nine further ordinary-increase revisions were checked against contemporaneous original reporting and their source URLs were recorded in the row-level status register and proposed semantic map: Pryluky 14→16 and 16→18; Kramatorsk bus 12→30 and 30→33 (preserve the official 30/33 conflict); Solomiansky shop 2→3; Zaporizhia Oct. 10 20→23; Kyiv Holosiivsky 1→2; Kharkiv bus station 3→6; and Nova Vodolaha 3→6. The 55 ordinary increases now comprise 41 source-content-reviewed and 14 still row-inventoried. Their P dispositions are unchanged.


### Ordinary-increase source review batch 2 — Dec. 21

Six further revisions were checked against contemporaneous reports: Darnytsky 1→2, Lutsk 3→4 and 4→6, Sloviansk 1→6 and 6→9, and Komyshuvakha 42→43. The source URLs and notes are preserved row-by-row. Of the 55 ordinary increases, 47 are now source-content reviewed and eight remain row-inventoried. P dispositions remain unchanged.


### Ordinary-increase source-review closeout — Dec. 21

All 55 ordinary numeric increases have now been source-content reviewed against contemporaneous reports. The final eight checks covered Pryluky 18→19, 19→20 and 20→22; Kyiv Desniansky 1→2 and 2→3; Zaporizhia Dec. 2 2→4 and 4→5; and Obolon Oasis mall 3→4. Source URLs and row-level notes are preserved in the proposed map and status register. This closes the source-content review for all 69 non-initial revisions (55 ordinary increases, 10 delayed-death revisions, three decreases and one same-value correction). The 249 initial entries remain structurally classified but not comprehensively source-content re-audited.


### Initial-record source-review batch 1 — Dec. 21

Eight initial entries have now been source-content rechecked: Kramatorsk Oct. 5 ambulance/high-rise death; Pryluky Oct. 7 initial 14-death toll; Kramatorsk Oct. 8 evening FPV car strike; Kramatorsk Oct. 8 initial bus toll; Ivano-Frankivsk Oct. 8 drone-debris death; Synelnykove Oct. 9 death; Zaporizhia Oct. 9 guided-bomb death; and Sloviansk Oct. 10 death. Of 249 initial records, 162 are source-content reviewed and 87 remain. Source URLs are recorded row-by-row. No P dispositions were changed.


### Initial-record source-review batch 2 — Dec. 21

Seven further initial records were source-content checked: Bilenke Oct. 8; Kyiv Oct. 8 morning death; Kharkiv Kholodnohirskyi Oct. 12; Kyiv Darnytsky Oct. 12; Sloviansk Oct. 17 private-sector strike; Sloviansk Oct. 17 residential high-rise strike; and Kherson Korabelny Oct. 17. The Kyiv morning death is verified as a distinct fatality, but the exact site and historical P membership remain indeterminate. Of 249 initial records, 169 now have source-content review and 80 remain. No P disposition changed.


### Initial-record source-review batch 3 — Dec. 21

Three further initial records were source-content rechecked: Uman Oct. 21 private-house attack (86-year-old woman died Oct. 26 after burn injuries); Lozova Oct. 24 warehouse missile strike; and DTEK driver Vitalii Shcherbyna killed Oct. 25. Uman's event date and death date remain separate. Initial-record source review now stands at 172/249, with 77 remaining. No P disposition changed.


## P1 resume breadcrumb — initial source review batch 4, Dec. 21

Branch `p1-initial-record-oct26-28-p-match-2026-12-21`; PR #382 remains open and unmerged. The 318-row semantic proposal remains unapproved. All 69 non-initial revisions have source-content review; initial-record source review is 179/249, leaving 70. Batch 4 checked Kramatorsk Oct. 9, Nova Vodolaha Oct. 19, Druzhkivka Oct. 21, Komyshuvakha–Shchaslyve Oct. 21, Kushuhum Oct. 21, Kramatorsk Oct. 22 and Pavlohrad Oct. 26. Preserve the Kramatorsk Oct. 22 02:20 private-house death as distinct from the Oct. 21 Kramatorsk death in the regional tally. Preserve Nova Vodolaha's five-death interim report and subsequent six-death confirmation after the hospital death. No P dispositions or canonical data changed. Continue chronologically with the next 18 remaining records in `INITIAL-RECORD-INVENTORY-2026-12-21.csv`, filtered by `SOURCE_CONTENT_NOT_REAUDITED` in the status register. Do not merge or publish without explicit approval.


## P1 resume breadcrumb — initial source review batch 5, Dec. 21

PR #382 remains open and unmerged on `p1-initial-record-oct26-28-p-match-2026-12-21`. Initial-record source review is 186/249, leaving 63. All 69 non-initial revisions remain source-reviewed. Batch 5 checked Kramatorsk Oct. 26, Sukhanivka Oct. 26, Yasnohirka Oct. 26, Kyiv Oct. 26, Iverske Oct. 27, Novodonetske Oct. 27 and Kharkiv Osnoviansky Oct. 28. Iverske's Oct. 28 police summary repeats the Oct. 27 death. Kharkiv's victim age is inconsistent (60 vs 38) but describes one death. No P disposition or canonical data changed. Continue from the `SOURCE_CONTENT_NOT_REAUDITED` rows in `INITIAL-RECORD-INVENTORY-2026-12-21.csv`; the next pending initial record is the Nov. 12 Bilenke incident, followed by Nov. 24–Dec. 1 records. Do not merge or publish without explicit approval.


## P1 resume breadcrumb — initial source review batch 6, Dec. 21

PR #382 remains open/unmerged on `p1-initial-record-oct26-28-p-match-2026-12-21`. Initial-record source review is 193/249, leaving 56. Batch 6 checked Bilenke Nov. 12; Horodnia woodworking enterprise Nov. 24; off-duty Kramatorsk rescuer Nov. 24; Horodnia sawmill Nov. 25; Bylbasivka post office Nov. 25; Maslii road attack Nov. 25; and Kryvyi Rih jet-drone attack Nov. 26–27. Bilenke's fatality is verified but historical P membership remains indeterminate. The sawmill fatality is a later hospital death from the Nov. 25 event and remains excluded from P through 609. Maslii's driver death is distinct from the separate Dovzhyk two-death car attack. No P disposition or canonical data changed. Continue from the remaining `SOURCE_CONTENT_NOT_REAUDITED` rows in `INITIAL-RECORD-INVENTORY-2026-12-21.csv`. Do not merge or publish without explicit approval.


## P1 resume breadcrumb — initial source review batch 7, Dec. 21

PR #382 remains open and unmerged on `p1-initial-record-oct26-28-p-match-2026-12-21`. Initial-record source review is 200/249, leaving 49. Batch 7 checked Sloviansk Nov. 26, Kharkiv Kyivskyi private-house strike Nov. 26, Komyshany Nov. 26, Odesa-region fatality Nov. 26, Zaporizhia Dnipro district Nov. 26, Chernihiv enterprise Nov. 27 and Nizhyn enterprise Nov. 27. Preserve the Kharkiv private-house death separately from the university-building incident; retain the Odesa location at regional level; retain Chernihiv's 40/46 age discrepancy as one death; and preserve Nizhyn's final seven-death toll. No P disposition or canonical data changed. Continue from the remaining `SOURCE_CONTENT_NOT_REAUDITED` rows in `INITIAL-RECORD-INVENTORY-2026-12-21.csv`. Do not merge or publish without explicit approval.


## P1 resume breadcrumb — initial source review batch 8, Dec. 21

PR #382 remains open/unmerged on `p1-initial-record-oct26-28-p-match-2026-12-21`. Initial-record source review is 207/249, leaving 42. Batch 8 checked Izium Nov. 27, Krasnopillia Nov. 27, Malyn Nov. 27, Kyiv Solomiansky Nov. 28, Kyiv Sviatoshynsky Nov. 28, Dnipro Polia Avenue Nov. 29 and Kramatorsk shop Nov. 29. Izium's six separately reported acute-stress reactions are not fatalities. Malyn's victim is identified as Andriy Bernatsky. The two Kyiv district deaths are distinct. No P disposition or canonical data changed. Continue from remaining `SOURCE_CONTENT_NOT_REAUDITED` rows in `INITIAL-RECORD-INVENTORY-2026-12-21.csv`. Do not merge or publish without explicit approval.


## P1 resume breadcrumb — initial source review batch 9, Dec. 21

PR #382 remains open/unmerged on `p1-initial-record-oct26-28-p-match-2026-12-21`. Initial-record source review is 214/249, leaving 35. Batch 9 checked Odesa Nov. 29, Vinnytsia region Nov. 29, Zaporizhia Nov. 29, Krasnotorka Nov. 30, Chuhuiv Nov. 30, Dnipro Dec. 1 and Nikopol Dec. 1. Preserve the regional-only Vinnytsia location; the Zaporizhia death is separate from the 14-year-old rescued from rubble; Chuhuiv's early trapped-person report is superseded by the confirmed one-death update; Dnipro's office-building death and Nikopol's garage-cooperative security-guard death are separate. No P disposition or canonical data changed. Continue from remaining `SOURCE_CONTENT_NOT_REAUDITED` rows in `INITIAL-RECORD-INVENTORY-2026-12-21.csv`. Do not merge or publish without explicit approval.


## P1 resume breadcrumb — initial source review batch 10, Dec. 21

PR #382 remains open/unmerged on `p1-initial-record-oct26-28-p-match-2026-12-21`. Initial-record source review is 221/249, leaving 28. Batch 10 checked Kherson Korabelny Dec. 1, Kyiv combined attack Dec. 1, Kharkiv bus station Dec. 2, Kyiv citywide residual Dec. 2, Kyiv Dniprovskyi infrastructure strike Dec. 2, Kyiv Holosiivskyi district residual Dec. 2 and the Holosiivskyi roadway-debris site. Preserve Kyiv's nine-death mayoral total as eight specifically represented incident deaths plus one citywide residual; MIA/SES reports of ten remain unreconciled at victim level, so do not add a tenth. Preserve the Holosiivskyi district three-death subtotal as two roadway-site deaths plus one unattributed district residual; do not invent a location. Dniprovskyi's final three include one later hospital death. No P disposition or canonical data changed. Continue from the remaining `SOURCE_CONTENT_NOT_REAUDITED` rows in `INITIAL-RECORD-INVENTORY-2026-12-21.csv`. Do not merge or publish without explicit approval.


## P1 resume breadcrumb — initial source review batch 11, Dec. 21

PR #382 remains open/unmerged on `p1-initial-record-oct26-28-p-match-2026-12-21`. Initial-record source review is 228/249: 227 source-content reviewed without an unresolved-attribution flag, one source-content-reviewed with unresolved incident attribution, and 21 outstanding. Batch 11 checked Kyiv National Opera Dec. 2, Kyiv Sviatoshynsky residential-debris Dec. 2, Zaporizhia Dniprovsky building Dec. 2, Zaporizhia Oleksandrivsky private house Dec. 2, Kyiv Dec. 3 citywide residual, Oasis mall Dec. 3 and Novooleksandrivka Dec. 3. The Sviatoshynsky death's site attribution is unresolved; KCMA retracted its earlier district-fatality notice, and the later hospital-death update does not identify the site. Do not change P or totals. Zaporizhia primary sources allocate five deaths to the Dniprovsky building and one to the separate Oleksandrivsky house; the Dniprovsky canonical narrative has a stale sentence to correct after P1, not now. The two historical P-membership indeterminacies (Oct. 8 Kyiv morning death and Nov. 12 Bilenke death) remain distinct from this incident-attribution issue. No canonical data changed. Continue from the remaining `SOURCE_CONTENT_NOT_REAUDITED` rows in `INITIAL-RECORD-INVENTORY-2026-12-21.csv`. Do not merge or publish without explicit approval.


## P1 resume breadcrumb — initial source review batch 12, Dec. 21

PR #382 remains open/unmerged on `p1-initial-record-oct26-28-p-match-2026-12-21`. Initial-record source review is 235/249: 234 source-content reviewed without an unresolved-attribution flag, one attribution unresolved (Kyiv Sviatoshynsky Dec. 2), and 14 outstanding. Batch 12 checked Sloviansk Dec. 4, Merefa Dec. 4, Kyiv Dec. 4 evening ballistic attack, Kremenchuk Dec. 4, Shalyhyne Dec. 4, Izium Dec. 5 and Khmelnytsky district Dec. 5. Preserve Kyiv's one site-attributed death plus one citywide residual; Kremenchuk's final toll is two, not one plus two; Shalyhyne's cyclist died in hospital; Izium's 14:45 Lancet fatality is separate from the earlier no-casualty strike; and the Khmelnytsky settlement remains unidentified. No P disposition or canonical data changed. Continue from the remaining `SOURCE_CONTENT_NOT_REAUDITED` rows in `INITIAL-RECORD-INVENTORY-2026-12-21.csv`. Do not merge or publish without explicit approval.


## P1 source-review closeout — Dec. 21

PR #382 remains open and unmerged on `p1-initial-record-oct26-28-p-match-2026-12-21`. All 318 semantic-proposal rows have explicit classifications; all 69 non-initial revisions have source-content review; all 249 initial-record rows now have source-content review. Initial source-review status: 248 source-content reviewed without an unresolved-attribution flag; one with unresolved incident attribution (Kyiv Sviatoshynsky Dec. 2), zero pending. This is row-level contemporaneous source review, not a claim that every underlying source document has been exhaustively re-audited. Two historical P-membership cases remain formally indeterminate: Oct. 8 Kyiv morning death and Nov. 12 Bilenke death. A separate Dec. 2 Sviatoshynsky fatality-site attribution remains unresolved; preserve existing P disposition and totals pending separate adjudication. A post-P1 editorial correction candidate is recorded for the Zaporizhia Dec. 2 Dniprovsky building description, whose stale sentence conflicts with primary sources allocating five deaths to that building and one to the separate Oleksandrivsky house. No canonical incident record, revision object, effective date, schema, D/A/P total or public output was changed. Do not merge or publish without explicit user approval.


## Final inventory synchronization — Dec. 21

`INITIAL-RECORD-INVENTORY-2026-12-21.csv` now has its `review_status` field synchronized from `IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv` for all 249 initial rows. No stale `SOURCE_CONTENT_NOT_REAUDITED` status remains in the inventory. The source-review outcome is 249/249 rows reaudited; 248 have no unresolved incident-attribution flag and one (Kyiv Sviatoshynsky Dec. 2) remains explicitly attribution-unresolved. This is audit metadata only; no canonical incident, revision, effective date, D/A/P total or public output changed.


## Final P1 addendum review breadcrumb — Dec. 21

The proposed addendum was checked against the original decision record and supporting P1 artifacts. Two precision corrections were made: (1) the 53 in the partial-inclusion files is explicitly identified as the legacy export A label, not a certified v2 A result; (2) the nine already-typed `revision_type=event_date` revisions are explicitly reconciled separately from the 318 implicit-revision map—eight are among the 61 null-effective-date entries, while the ninth (Kamianske, Dec. 16→15) retains `ledger_effective_at=2026-12-15`. All nine are source-supported date corrections with no count or P change. The partial-inclusion companion CSV headers now say `legacy_export_A_label` to avoid implying A adjudication. P1 addendum remains proposed and unapproved. No canonical data or public outputs changed.
