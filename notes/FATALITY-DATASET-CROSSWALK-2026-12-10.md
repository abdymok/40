# Fatality dataset crosswalk — 10 December 2026

## Executive result

There are three distinct fatality data states in `40`. Do not merge their totals or use their files interchangeably.

1. The v1.0.3 derived public-inclusion dataset is an immutable Dec. 9 review snapshot, pinned to a Dec. 8 ledger snapshot: 241 incidents / 567 documented deaths / 751 sources / 318 revisions.
2. The current `main` incident ledger now includes the Dec. 9 Chernihiv and Sloviansk fatality additions: 247 incidents / 575 documented deaths / 761 sources / 324 revisions. The Method page records a provisional public minimum of 525 through Dec. 10. The Chernihiv death's historical public-minimum contribution remains indeterminate.
3. PR #196 is a separate draft crosswalk branch, not merged and currently conflicting with `main`: 243 incidents / 572 documented deaths / 759 sources / 320 revisions through Dec. 7.

The current main ledger has six records / eight deaths absent from PR #196, while PR #196 has two records / five deaths absent from main. Their 241 common incident IDs retain matching documented-death values. The main-only records are Vinnytsia (three deaths), Zaporizhia (one), Kanivske (one), Chernihiv (one), and two separate Sloviansk accounting records (one identified FAB-250-strike death and one citywide residual). Do not net these differences or merge the PR blindly.

## 1. Immutable v1.0.3 snapshot

- Release: [v1.0.3 review snapshot](https://github.com/abdymok/40/releases/tag/v1.0.3-review-2026-12-09)
- Tag commit: `37bde8bb5bed04c2d8e2c5d703846dde92797150`
- Tracked JSON: `fatality-reconciliation/derived-public-inclusion-v1.0.3-2026-12-09.json`
- Tracked JSON blob: `5e75ecce729f692813331039ec5657da121ab2c5`
- Release asset: `derived-public-inclusion-v1.0.3-2026-12-09.json`, 2,157,757 bytes.
- Dataset version / generated date: `1.0.3` / 2026-12-09.
- Embedded pinned source ledger: commit `68855837c35f465ff0401ca0467486eb43a3c81a`, blob `715e1f35f0242189d96cd1e224a5d551231237ab`.
- Pinned ledger: 241 incidents, 567 documented deaths, 751 source records, 318 revision records.
- Source snapshot date: Dec. 8, 09:32 UTC; public minimum at that pinned snapshot: at least 518.

The v1.0.3 derived layer preserves separate measures for final ledger toll, accepted incident contribution and historical dashboard inclusion. It has 216 included, 23 excluded and two indeterminate incident assessments. Its component totals are 512 included (500 demonstrably included and 12 inferred), 43 explicitly excluded, seven indeterminate and five unreconciled deaths.

Do not use the inherited 471 and 46 historical bridge fields as operational headline or visualization totals. The JSON explicitly marks them as legacy audit material. Do not present the 512 proposed inclusion component as the dashboard public minimum. The dataset also keeps the post-snapshot Vinnytsia update separate from the 241-record / 567-death pinned ledger.

### Validation

The v1.0.3 GitHub Actions validation run completed successfully:
- [Validate derived public inclusion v1.0.3 — run 48215221611](https://github.com/abdymok/40/actions/runs/48215221611)
- [GitLab backup — run 48215221784](https://github.com/abdymok/40/actions/runs/48215221784)

The embedded JSON validation summary reports structural pass with documented semantic exceptions. The release snapshot remains a historical reference, not the live Dec. 10 ledger.

## 2. Current main working ledger

- File: `fatality-ledger/incidents.json`
- Blob on `main`: `2befa1fca79c71587ea0bdd158d04c52bca4f345`
- Pre-Stage-364 comparison baseline: 244 records, 572 final documented deaths, 757 source records and 321 revisions. This is historical context, not the current inventory.
- Current inventory after Stage 365: 247 records / 575 documented deaths / 761 source records / 324 revisions.
- Latest incident date: Dec. 9, 2026.
- Current Method page: provisional public minimum 525 through Dec. 10.

The six records present in current `main` but absent from PR #196 are:

| Incident | Date | Deaths | Classification |
|---|---|---:|---|
| Vinnytsia civilian infrastructure attack | Dec. 8 | 3 | Civilian |
| Zaporizhia city fatality | Dec. 8 | 1 | Civilian |
| Kanivske civilian car strike | Dec. 9 | 1 | Civilian |
| Sloviansk FAB-250 residential airstrikes | Dec. 9 | 1 | Civilian |
| Sloviansk citywide residual | Dec. 9 | 1 | Civilian |
| **Total** | | **8** | |

The two records present in PR #196 but absent from current `main` are:

| Incident | Date | Deaths | Classification |
|---|---|---:|---|
| Kyiv morning attack, four confirmed | Dec. 1 | 4 | Unresolved |
| Fastiv district apartment-building strike | Dec. 3 | 1 | Unresolved |
| **Total** | | **5** | |

The PR-only set totals five deaths; the main-only set totals eight. Their scope classifications and evidentiary treatment differ. The 241 shared incident IDs have no documented-death toll differences in the comparison performed. This check did not assert that every other field in the shared records is byte-identical.

## 3. PR #196 — do not merge blindly

- [PR #196: Add chronology-to-fatality-ledger crosswalk](https://github.com/abdymok/40/pull/196)
- Branch: `fatality-chronology-crosswalk-2026-12-08`
- Head: `dead33bf18403e91a4bf7c0d4377dfdc7cf54524`
- State: open, draft, conflicting with current `main`.
- Branch inventory: 243 records / 572 deaths / 759 sources / 320 revisions; latest incident date Dec. 7.
- PR body reports a public minimum of 517 through Dec. 7 and a 45-death aggregate residual. The residual is an accounting remainder, not 45 identified incidents or people.

The crosswalk branch contains a different two-record set from current `main`. Preserve the branch and PR history. Reconcile the two unresolved PR-only records against the current source-of-record treatment before considering any merge. Do not force-push or merge as part of this repository cleanup.

## 4. Handover documents refreshed

The previous current-main `fatality-ledger/README.md` and `RESUME-HERE.md` described Stage 339 and the Dec. 5 inventory of 238 records / 563 deaths / 748 sources / 315 revisions. Those figures are superseded by the Dec. 8–10 main-branch additions.

The cleanup now:
- refreshed [`fatality-ledger/RESUME-HERE.md`](../fatality-ledger/RESUME-HERE.md) with the Dec. 10 main-branch inventory, current public minimum, latest data commits, validator runs and the PR #196 divergence;
- preserved the previous resume marker as [`RESUME-2026-12-05-ARCHIVE.md`](../fatality-ledger/RESUME-2026-12-05-ARCHIVE.md);
- added a current-status banner to [`fatality-ledger/README.md`](../fatality-ledger/README.md) and clearly labelled the older detailed inventory and reconciliation narrative as historical.

The old counts remain in the historical log for audit continuity. They are not current.

## 5. Ladder v1.0.4 crosswalk

The current `the-ladder` main-branch candidate, [`the-ladder-v1.0.4.html`](https://github.com/abdymok/the-ladder/blob/main/the-ladder-v1.0.4.html), embeds its own data array. It contains 245 incidents and 573 accepted contributions through Dec. 9. It is not consuming the three infrastructure archive-pointer JSON files.

A fresh record-level comparison after Stage 364 shows exact parity:
- All 245 current-main ledger incident IDs are present in the Ladder.
- All 245 Ladder IDs match the ledger's `documented_deaths` values exactly.
- Both datasets contain 245 records and 573 deaths/contributions.
- The Chernihiv record is now present in the canonical `40/main:fatality-ledger/incidents.json` with Reuters and National Police source URLs. Its historical public-minimum membership remains indeterminate and it is not added to the public minimum.

The v1.0.4 record description originally called the victim a girl. Reuters reports that a woman's body was recovered from the rubble. The main HTML and the working-branch copy have been corrected to say woman. See [Reuters, Dec. 9](https://www.reuters.com/world/russian-strike-shopping-centre-northern-ukraine-injures-16-local-official-says-2026-12-09/).

The Ladder now publishes a BETA JSON-connected root index at https://abdymok.github.io/the-ladder/?v=20261210f. It loads the three monthly infrastructure observation feeds, the current fatality-register JSON and supporting source inventory v1.3 from same-origin local copies. The canonical files are in ukraine-war-register main commit ed8a595586cc46d343fd9218d5d492873ef8dd0b; the source chronology and fatality ledger are from 40/main commit 853fe5f471ab36603bc0fd50f1ba59f5db91e178. The root page's synchronized toggle, BETA label and GA4 tag are preserved. The older embedded v1.0.4 HTML and v1.0.3 crimson preview remain historical experiments.

The v1.0.4 embedded snapshot now has exact incident-ID and count parity with the current ledger, but remains an inline HTML data array rather than a reproducible, pinned JSON release. Reuters directly reports the death and attributes recovery of the woman's body to Chernihiv City Military Administration head Dmytro Bryzhynskyi. The National Police's Dec. 9 official update confirms the shopping-centre strike and 16 injuries but predates confirmation of the death. The exact Bryzhynskyi Telegram post containing the final death update has not yet been recovered. The incident is classified `media_reported`: Reuters supports the death, while the earlier National Police item supports the attack, date, location, injuries and damage but not the fatality. The validator now classifies evidence using source records that explicitly support the death count, not merely the presence of an official source. Only historical public-minimum membership remains indeterminate.

## 6. Illustration rules

- The current Ladder fatality view uses the current working-register JSON, with 247 incidents and 575 accepted contributions through Dec. 10.
- The historical public minimum is 525 through Dec. 10. Keep it separate from the 575 current accepted contributions.
- The immutable v1.0.3 review snapshot remains 241 incidents / 567 deaths / 751 sources / 318 revisions. It is not the current Ladder input.
- Do not use the v1.0.3 legacy 471 / 46 bridge fields as visualization totals.
- The raw arithmetic difference 575 − 525 = 50 is not a list of 50 individually identified deaths.
- The current Ladder bundle contains four primary JSON feeds and source inventory v1.3. The combined infrastructure export is not loaded alongside the monthly files.

## Next steps

1. Reconcile the two unresolved PR #196-only records against current `main` and preserve the evidence-based disposition. Do not merge or force-push.
2. Continue the Dec. 10–31 chronology and daily source reconciliation.
3. Keep the v1.0.3 release immutable and issue a new dated snapshot only when a deliberate review checkpoint is needed.


## Stage 365 addendum — Dec. 10 Sloviansk reconciliation

The current main ledger is 247 incidents / 575 documented deaths / 761 sources / 324 revisions. The public minimum is 525 through Dec. 10. Two Dec. 9 Sloviansk deaths were added: one woman killed in the FAB-250 strikes on residential areas, reported by Ukrinform citing Sloviansk City Military Administration head Vadym Liakh; and one additional death retained as a citywide residual from the Donetsk Regional Military Administration's Dec. 10 two-death total. The residual is not assigned to the known strike or a damaged asset because the regional post does not identify its site or attack. The Chernihiv death remains a separate indeterminate historical-membership question. The immutable v1.0.3 release remains 241 / 567 / 751 / 318.

The raw arithmetic difference is 575 − 525 = 50. It remains an arithmetic difference, not an identified list of missing deaths.

The current fatality dataset consumed by The Ladder is the working-register snapshot, not v1.0.3. The Ladder bundle was refreshed from ukraine-war-register main commit ed8a595586cc46d343fd9218d5d492873ef8dd0b; all four primary JSON feeds and source inventory v1.3 were copied byte-for-byte. The current public URL remains https://abdymok.github.io/the-ladder/?v=20261210f.
