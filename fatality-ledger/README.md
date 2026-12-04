# Incident ledger

This directory contains the working incident-level dataset for the provisional non-combatant fatality count.

## Source of truth and current inventory

[Stage 152](STAGE-152-CHECKPOINT.md) records the Dec. 3 structural-integrity audit. It confirmed unique incident, source and revision IDs; complete source metadata and HTTP(S) links; and valid revision-to-source references. This was a structural check, not a fresh factual verification of every linked report. No ledger values changed. The Nov. 27–Dec. 3 aggregate widening is recorded in [Stage 156](STAGE-156-CHECKPOINT.md), and the historical 47-death gap bridge in [Stage 159](STAGE-159-GAP-BRIDGE.md). The Dec. 4 Horodnia sawmill fatality was added in [Stage 165](STAGE-165-CHECKPOINT.md) and its exclusion from the public minimum was established in [Stage 227](STAGE-227-CHECKPOINT.md). The sole remaining historical-inclusion question is the Oct. 8 Kyiv morning death, reviewed in [Stage 229](STAGE-229-CHECKPOINT.md). The source-specificity and Kharkiv location audit is in [Stage 166](STAGE-166-CHECKPOINT.md). The two omitted Nov. 25 Sloviansk facility groups are documented in [Stage 157](STAGE-157-CHECKPOINT.md). The Dec. 3 handover is preserved in [Stage 158](STAGE-158-HANDOVER.md). The Dec. 4 conditional gap bridge is [Stage 171](STAGE-171-GAP-BRIDGE.md), which carries a 49-death reconstruction; Stage 200 now brings the observed gap to 49. The latest three-URL retrieval follow-up is [Stage 188](STAGE-188-CHECKPOINT.md). The latest individual-record source-audit checkpoint is [Stage 189](STAGE-189-CHECKPOINT.md). The latest source-recovery checkpoint is [Stage 190](STAGE-190-CHECKPOINT.md). The latest source-recovery checkpoint is [Stage 191](STAGE-191-CHECKPOINT.md). The latest event-date correction is [Stage 192](STAGE-192-CHECKPOINT.md). The latest regional police source recovery is [Stage 193](STAGE-193-CHECKPOINT.md). The latest Kyiv casualty-source audit is [Stage 194](STAGE-194-CHECKPOINT.md). The latest Donetsk source audit is [Stage 195](STAGE-195-CHECKPOINT.md). The latest incident addition is [Stage 200](STAGE-200-CHECKPOINT.md). The latest candidate-source investigation is [Stage 201](STAGE-201-CHECKPOINT.md). The current resume point is [Stage 273](STAGE-273-CHECKPOINT.md). Stage 273 corrects the Oct. 20 Klitschko source time to 07:18 Kyiv time, matching the direct Telegram channel preview; an earlier 10:18 note was incorrect. The one-death toll and Oct. 21 inclusion date are unchanged. The source-date audit had 114 null publication dates after Stage 272 and has 113 remaining. Stage 272 records Klitschko's direct Oct. 19 Kyiv post at 21:15 Kyiv time; the channel preview confirms the time, and the one-death incident and Oct. 21 inclusion date are unchanged. The source-date audit found 115 null publication dates before Stage 272 and has 114 remaining for evidence-led review. Stage 271 dates Suspilne Donbas's Nov. 5 report on the Kramatorsk FPV car attack; no exact publication time is exposed. Stage 270 dates the Suspilne Kharkiv report on the Oct. 21 Korotych attack; its 11:00 update is not treated as the original publication time. Stage 269 adds date-only publication metadata to DTEK Group's and DTEK Energo's official Oct. 26 reports on the Pavlohrad miner fatality. Stage 268 records Ukrainska Pravda's explicit 08:50 Oct. 17 and 12:34 Oct. 18 byline times for the Sloviansk high-rise strike's one- and six-death interim updates. Stage 267 dates the initial DSNS Telegram rescue update for the Oct. 7 Desniansky residential strike; no exact post time is inferred. Stage 266 records the explicit 18:06 Kyiv publication time on Oct. 7 for Ukrainska Pravda's Darnytsky attack report. Stage 265 records Ukrainska Pravda's archive-visible 11:44 Kyiv update time for the Oct. 8 Solomiansky shop-strike report, without treating it as the original publication time. Stage 264 clarifies that the 59 null revision values are null `ledger_effective_at` dates; all 305 revisions have `recorded_at` values. Stage 263 adds date-only publication metadata to the original Chaus and Suspilne sources for the 22-death Pryluky strike; exact times remain unclaimed. Stage 262 dates the Oct. 11 DSNS source for the 20-death initial Zaporizhia toll while preserving the later 23-death local total and the three-death historical-subtotal exclusion. Stage 261 fills the Nov. 3–4 publication dates and times for the 29-, 31-, 33-, 37- and 40-death Komyshuvakha updates. Stage 260 completes the Nov. 5–8 Komyshuvakha source-time sequence for the 42-, 43- and 55-death updates. Stage 259 records the exact publication times of the two Nov. 16 reports confirming Komyshuvakha's final 72-death toll. Stage 258 records the exact Oct. 27 publication time of Suspilne's police-response report confirming 30 deaths in the Oct. 8 Kramatorsk bus strike. Stage 257 adds the verified 11:29 Kyiv publication time to the original Hanzha Telegram source for the Oct. 29 Dnipro railway-station strike. Stage 256 corrects 29 source-derived evidence classifications and makes the validator enforce the README's classification rules. Stage 255 reconstructs the Nov. 2 Komyshuvakha 18→24→26 update sequence, corrects the Associated Press source-to-revision mapping, and links the original official posts and presidential address. Stage 238 corrects a mismatched Ukrinform source URL and timestamp in the Oct. 7 Kyiv Darnytsky fatality record. Stage 239 completes the Pryluky Oct. 7 toll sequence, adding the missing 18- and 19-death revisions and independent final-toll corroboration. Stage 240 corrects the Dnipro railway-station 14-death Interfax link and timestamp, recovers Hanzha's original 15-death post, and adds independent corroboration. Stage 241 attaches OHCHR's 21-death verification of the Oct. 10 Zaporizhia strike to the incident record alongside the local official toll of 23; neither figure is substituted for the other. Stage 224 closed the one-source incident queue. The previous source audit is [Stage 199](STAGE-199-CHECKPOINT.md). [Stage 170](STAGE-170-CHECKPOINT.md) rechecks the two open historical-inclusion cases without changing either decision. Stage 185 reviews the Nov. 11/18/22 Naftogaz and Gazmerezh reports in Dnipropetrovsk region. The Nov. 22 statement explicitly references an earlier FPV attack, likely the Nov. 18 Gazmerezh incident. The three reports may concern one, two or three sites, but no town or address is disclosed; retain one unresolved site cluster, not three facility groups. Stage 184 clarifies the Nov. 27 Vinnytsia and Kirovohrad substation attacks. Stage 183 corrects the Nov. 17 Obolon source comparison. Stage 182 separates DTEK Dnipro distribution facilities from the transmission-grid attack. Stage 181 refines the Sarny repeat-site candidate. Stage 187 flags a possible overlap between the unnamed Kirovohrad substations reported on Nov. 27 and the high-voltage-substation attacks reported in the same region on Nov. 30. No site names permit a match, so neither report is counted twice. Stage 186 corrects the master facility inventory to 157 grouped entries after adding Puri Chveni, which was absent from the earlier 76-entry baseline and 97 linked additions. The 154 figure in Stages 178–185 was a stale subsection total and is superseded. Stage 230 completes a second public-source check of the Brovary, Bila Tserkva, Kirovohrad, Sloviansk and DTEK thermal-plant candidates. Stage 231 strengthens the Nov. 18/22 Gazmerezh same-site link and keeps the Nov. 11 Naftogaz site separate but unlocated. Stage 232 expands the Horodnia enterprise cluster to five town-level attack reports across Nov. 20–25, plus an earlier community-level report on Nov. 8. Stage 233 extends the DTEK Dnipro Grids repeat-attack review to Nov. 6, 9, 11, 16 and 23. Stage 234 records three DTEK thermal-generation attack episodes in November, including three plants hit on Nov. 3 and unnamed plant attacks on Nov. 20 and 25. Stage 235 records an unconfirmed Chumka substation lead for the Nov. 20 Odesa DTEK outage. Stage 236 consolidates the held-candidate dispositions from Stages 230–235. No further physical-site identity or proven duplicate match was established. The inventory remains 157 grouped entries. Stage 237 corrects a mismatched Ukrinform URL and publication time in the Oct. 7 Kyiv Darnytsky fatality record; the death count and source inventory are unchanged. Continue with remaining held candidates without inferring sites from district-only reports. Stages 184–175 preserve the preceding facility and source-audit checkpoints. Stage 169 records a representative URL check across all 64 non-Telegram source domains. Stage 167 normalized six Telegram preview URLs, removed two redundant source records and regenerated the CSV. No fatality or revision total changed. Stage 161, Stage 162 and Stage 163 preserve the preceding source recovery, Zaporizhia allocation correction and consistency cleanup. The newly recovered Nov. 27 Malyn fatality and its facility identification are documented in [the Dec. 4 reconciliation](RECONCILIATION-2026-12-04.md) and [the Dec. 4 facility audit](FACILITY-AUDIT-2026-12-04.md). The current facility-count correction is [Stage 186](STAGE-186-CHECKPOINT.md), with the latest overlap note in [Stage 187](STAGE-187-CHECKPOINT.md).

- `incidents.json` is the authoritative incident-level dataset.
- Current inventory: **228 incident records**, **722 source records**, **549 final documented deaths** and **305 revision entries**.
- Current facility inventory: **157 grouped entries**. See [Stage 186](STAGE-186-CHECKPOINT.md) and [the facility audit](FACILITY-AUDIT-2026-12-04.md).
- Of the revision entries, **246 have a non-null `ledger_effective_at`** and **59 have `ledger_effective_at: null`**. All 305 revision entries have a `recorded_at` value; the 59 nulls describe public-subtotal inclusion dates, not missing source or revision timestamps. Those 59 comprise 36 established historical exclusions, 12 interim or superseded toll revisions, two downward corrections, eight event-date corrections with no separate public-minimum addition, and one genuinely unresolved historical-inclusion question. The numerical revision changes sum to +95 across these null entries, but that is revision arithmetic, not 95 additional deaths to add to the public minimum. A null date alone does not mean an unresolved case.
- The current public method-page and chronology subtotal is **500 through Dec. 4, 2026**.
- The raw incident-ledger sum is **549**, exceeding the public subtotal of **500** by **49**. This is a net difference between two datasets with different membership, not a set of 49 identifiable cases and not a reason to adjust either figure. The Dec. 3 audit added 16 distinct records for 25 deaths already included in the public minimum but previously missing from the incident ledger. The public minimum and ledger were then each increased by one for the Dec. 2 National Opera fatality and by one for the distinct Holosiivsky district residual, bringing the totals at that stage to 494 and 540 respectively. Klitschko's 12:14 Dec. 3 update then confirmed five deaths in the Dec. 3 attack, four already assigned to Oasis. The fifth Dec. 3 death is recorded once as a citywide residual, raising the public minimum to 495 and the ledger to 541. The Dec. 2 citywide total of nine is now also fully represented: eight deaths in site or district-residual records and one additional citywide residual without site attribution. This adds one to the ledger only, bringing it to 542 without changing the public minimum. On Dec. 4, a previously uncounted Nov. 27 death in Malyn was added to both current totals. Zhytomyr police reported a 40-year-old man killed in a strike on a civilian enterprise. Malyn City Council identified him as Andriy Bernatsky and said he died at the NBU Banknote Paper Factory. LB.ua was also added as corroboration to the existing Nov. 25 Malyn parking-area record, distinguishing that fatality from the separate enterprise injury. This source-only addition did not change the death count. The Nov. 27 addition raised the public carry-forward to 496 and the ledger to 543. KMVA then reported four people killed in the overnight Kyiv attack. The four are recorded once as a citywide residual, taking the public minimum to 500 and the ledger to 547 while preserving the 47-death net difference. A corrected comparison shows that the gap was 38 on Nov. 27 (473 ledger / 435 public) and widened by eight as the ledger incorporated five deaths already in the public baseline and three further Sloviansk deaths already reflected in the Nov. 27 public figure. The Nov. 25 Horodnia sawmill fatality was added to the incident ledger after Suspilne reported that one of three injured men had died in hospital. Stage 227 established that it was excluded from the Nov. 27 public minimum and its later carry-forward. Its `ledger_effective_at` remains null as an established exclusion, and the public minimum is not adjusted. The current 49-death arithmetic difference includes one unresolved historical-inclusion question, the Oct. 8 Kyiv morning death, the established Nov. 12 Bilenke fatality outside the historical public subtotal, and other previously classified scope/revision differences. It is not 49 identified missing deaths. Do not present the 549 ledger sum as the 500 public running minimum.


The earlier **513** figure was an intermediate incident-ledger sum before the Dec. 3 backfill of 16 source-backed records representing 25 deaths already present in the public minimum. It is superseded. The current comparison is **549 ledger deaths versus 500 public deaths**, a net difference of **49**.

The date-by-date incident-ledger table is available in [DAILY-TOTALS.md](DAILY-TOTALS.md) and [daily-totals.csv](daily-totals.csv). It sums to 549 and is not a reconstruction of the public minimum of 500.

The public subtotal is a historical running minimum built from dated project updates. It is not obtained by summing every final incident toll in `incidents.json`. The ledger includes documented final tolls and superseded interim revisions, later incident revisions, corrections and cases whose membership in the historical subtotal is not established. The known public-to-ledger matching gap for those 25 deaths is now closed at incident level. Until both directions are reconciled, the two totals are separate measures. The downloadable CSV is a separate export of the incident-level ledger. It does not reproduce or validate the public running minimum.

### Historical reconciliation status

The public 421 subtotal was reconstructed as:

`148 + 19 + 25 + 229 = 421`

The Nov. 26 updates then raised the public minimum from 421 to 433. The detailed dated mappings are retained in the stage checkpoints, including Stages 44–52 and 103–130.

The 57 null `ledger_effective_at` values do **not** represent 57 unresolved cases or 95 additional deaths to add to the public minimum:

- **1 entry** remains an unresolved historical-inclusion question, with a net arithmetic change of **+1**: the Oct. 8 Kyiv morning death. Its identity and separation from the three Solomiansky shop victims are established, but the surviving rounded Oct. 11 snapshot does not establish whether it entered the selected subtotal.
- The other **56 entries** comprise 36 established exclusions (+48), ten interim or superseded toll revisions (+50), two downward corrections (−4), and eight event-date corrections (0). The Nov. 25 Horodnia sawmill death is now among the established exclusions, as shown in Stage 227. Stage 106 closes all seven post-Oct. 29 null revisions as established exclusions from the 421 subtotal.
- Null is retained where no public-subtotal inclusion date is established. The revision's reason field and the relevant checkpoint state whether the case is unresolved, superseded, corrected or excluded. Stages 109–121 document the Lozova exclusions, the two-death Kherson correction, the separate Sloviansk private-sector incident and the Oct. 8–11 historical-inclusion reviews. Stages 127–130 extend the Oct. 19–22 subtotal bridge and add five newly sourced incidents. Stage 134 uses the fully reconstructed 80→92 and 98→105 bridges, followed by the itemized later transitions, to close seven additional revision entries as established exclusions. Stage 136 rechecks the eight pre-Oct. 12 revisions against the Oct. 11 snapshot; no new inclusion date is established, though the one-death Kyiv citywide row remains a possible, unproven inclusion candidate. Stage 137 closes the Bilenke +3 and Kramatorsk evening-car +2 revisions as established exclusions from the 148 baseline and 421 carry-forward. Stage 138 closes seven further pre-Oct. 12 revisions, net +9, as established exclusions. Stage 227 then resolves the Nov. 25 Horodnia sawmill death as an established exclusion from the Nov. 27 public minimum and its later carry-forward. The sole unresolved historical-inclusion entry is the Kyiv Oct. 8 morning death, net +1. See [HISTORICAL-INCLUSION-QUEUE.md](HISTORICAL-INCLUSION-QUEUE.md) for the item-by-item list.

Do not add the net arithmetic of null revisions to the public subtotal. Do not infer inclusion from incident date, source-publication date, chronology appearance or a later aggregate whose incident membership is incomplete. Do not impose a balancing adjustment.

## Historical public-to-ledger cross-check — Dec. 2, 2026

The Dec. 2 snapshot figures were **484 in the public running minimum** and **505 when the final death tolls in all 202 incident records are summed**, a net difference of 21. This is not yet a one-to-one reconciliation and must not be interpreted as 21 identifiable missing or surplus deaths.

The comparison with the Nov. 27 checkpoint shows why the net figure is potentially misleading:

- Nov. 27 checkpoint: 473 ledger deaths and a public minimum of 435, a difference of 38. The 427 figure is the earlier Nov. 26 public checkpoint.
- Dec. 2: 505 ledger deaths and a public minimum of 484, a difference of 21.
- Since Nov. 27, the public minimum rose by 49. The ledger gained 32 deaths: 23 across ten incident records, eight from the final-toll revision for the Nov. 22 Sloviansk strike, and one National Opera employee fatality. The Sloviansk incident's final toll changed from two to ten.

The method-page additions from 427 to 484 contain **25 deaths for which this audit found no distinct incident-level match in the Dec. 2 ledger snapshot**. The other 32 additions comprise 23 deaths across ten new ledger records, the eight-death final-toll revision for the Nov. 22 Sloviansk strike, and the National Opera employee fatality. The ten new records cover Dnipro (Nov. 29), Kherson and Kyiv (Dec. 1), Dnipro and Nikopol district, Kharkiv and Kyiv (Dec. 2), and Zaporizhia (Dec. 2), and the separate Holosiivsky district incident (Dec. 2).

The 25 unmatched public additions are itemized in [RECONCILIATION-2026-12-02.md](RECONCILIATION-2026-12-02.md). They may be absent incident records, or some may already be represented inside broader ledger records. The latter possibility must be checked before adding anything, to avoid duplication. Conversely, the ledger contains documented incident tolls whose inclusion in the public subtotal is unresolved or explicitly excluded. These opposing differences can cancel in the headline arithmetic.

**Disposition:** Do not change the public figure, alter existing incident tolls, assign effective dates by inference, or generate a CSV purporting to reproduce the public subtotal. The 21-death net difference is not a sufficient reconciliation. The next audit must match each of the 25 public additions to an incident-level record or document why it is absent, then separately classify ledger-only deaths against the dated public history.

## Current public-to-ledger cross-check — Dec. 3, 2026

The current public running minimum is **495**, while the 225-record incident ledger contains **542 final documented deaths**, a net difference of **47**. These are separate measures, not interchangeable totals.

The earlier **492/513** comparison is superseded. The 513 figure was the ledger sum before the Dec. 3 source-to-record backfill. That audit added 16 incident records representing 25 deaths already present in the public minimum but not previously represented by distinct incident-level records. It raised the ledger from 513 to 538 without changing the public minimum of 492. Two subsequent, separately supported deaths — the Dec. 2 National Opera employee and one additional Holosiivsky district death — raised both totals by one each, to 494 and 540. The Holosiivsky residual is recorded at district level because the exact site is unknown. Eight of Klitschko's nine Dec. 2 deaths are assigned to identified incidents or this residual; one remains unassigned. The Ministry of Internal Affairs' separate tenth death remains excluded pending incident attribution and civilian status.

The Nov. 27 comparison was 473 ledger deaths versus 435 public deaths, a gap of 38. The backfill widened that gap by eight: five deaths already in the public baseline were added as distinct records, plus three further Sloviansk deaths already counted publicly but not yet in the Nov. 27 ledger snapshot. The current 49 remains a net aggregate difference, not a list of 49 identified cases. The Nov. 25 Horodnia sawmill death, reported by Suspilne on Nov. 26, is recorded as a separate incident. Stage 227 established its exclusion from the Nov. 27 public subtotal and later additive carry-forward. Stage 200 added the distinct Nov. 12 Bilenke fatality, confirmed by Suspilne, Free Radio and Interfax. The Nov. 12 public increment of four is assigned to the four Kramatorsk citywide deaths, and no subsequent increment identifies Bilenke. The Bilenke death is therefore an established ledger-only exclusion with `ledger_effective_at: null`; it raises the incident ledger to 549 and the raw difference to 49 without changing the public minimum of 500. The historical-inclusion queue has one unresolved revision entry: the Oct. 8 Kyiv morning death, with a net arithmetic change of one death. The Bilenke and Kramatorsk evening-car deaths and seven further pre-Oct. 12 revisions have been established as exclusions from the historical 148 baseline and 421 carry-forward. No balancing adjustment has been made.

## Public incident-level CSV and licence

[Download the incident-level CSV](incident-ledger.csv). It contains one row for each of the **225 current incident records** and exports their final documented tolls, which sum to **542** as of Dec. 3, 2026. It is a separate incident-level dataset, not a reconstruction of the public running minimum of 495. It includes records whose inclusion in that historical subtotal is unresolved or explicitly excluded, and it must not be used as the dashboard total.

The export contains incident identifiers and dates, settlement/district/region, descriptions, final documented deaths, scope and evidence classifications, verification dates, and flattened source identifiers, publishers, source types and URLs. Multiple sources are separated by ` | ` within a cell. Blank location fields mean the ledger does not specify that level of detail. The CSV contains no coordinates or separate victim-level table. However, its free-text incident descriptions and source references can identify victims and may contain personal details.

Regenerate the export after changing the ledger:

```bash
python scripts/export_fatality_ledger.py
python scripts/export_fatality_ledger.py --check
```

The CI check fails if the committed CSV is not an exact deterministic export of `incidents.json`.

**Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0). Attribute the dataset to **Stefaniia Byrne, compiler and maintainer of ukraine@war**, link to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and indicate any changes. The licence applies to this compilation and its original arrangement. Third-party source material and linked reporting remain subject to their respective rights and terms.

## Scope rules

- The ledger records the documented final death toll for each incident, not injuries or people merely listed as missing.
- Military personnel are excluded.
- Police, rescuers and other non-combatant emergency personnel are included.
- A later death in hospital is a revision to the original incident, not a new incident.
- A corrected preliminary estimate is a revision, not an additional death batch.
- Regional or citywide month-to-date subtotals are not separate incidents and must not be added alongside the incidents they summarize.
- Potential overlaps and unsupported leads remain documented for review and are not silently added.

## Incident record fields

| Field | Meaning |
|---|---|
| `incident_id` | Permanent, unique incident identifier. Never recycle an ID. |
| `incident_date` | Date the attack or incident occurred, not the date the report was published. |
| `location` | Settlement, district, region and country. Use null where the source does not establish a more precise location. |
| `incident_description` | Concise description distinguishing the incident from nearby or same-day attacks. |
| `documented_deaths` | Current final number of deaths supported by the record's sources. |
| `scope_classification` | Civilian/non-combatant scope. |
| `evidence_classification` | Summary classification derived from the source types. |
| `sources` | Source records with unique IDs, publisher, type, publication time, URL, claims supported and notes. |
| `last_verified_date` | Date the incident record was last checked against its sources. |
| `revision_history` | Append-only history of every count change. |

## Evidence classification

- `official_and_media`: at least one official source and at least one media report.
- `official_only`: one or more official sources, without a media report.
- `media_reported`: media reports only.
- `monitoring_or_case_file`: monitoring report or case file, without official or media source types.
- `project_record_only`: project record only.
- `unverified`: no qualifying source type.

This is a source/evidence summary, not a guarantee that every claim has been independently verified. The source-level `source_type`, `supports` and `notes` fields retain the actual evidentiary basis. The ledger validator checks that `evidence_classification` matches the source types under the rules above.

## Revision history

Each revision must preserve:

- `revision_type`: `fatality_count` (the default for existing entries) or `event_date`
- `old_value` and `new_value`: non-negative counts for `fatality_count` revisions, ISO dates for `event_date` corrections
- `recorded_at`: the report/update time associated with the revised information, where known
- `ledger_effective_at`: the date the project incorporated the change into its historical running subtotal; null when that inclusion date is not established or the revision was not counted separately
- `reason`
- `source_ids`

Never overwrite a prior count silently. Preserve the distinction between the incident's final documented toll and the date, if known, on which a revision entered the public subtotal.

## Validation

`incident.schema.json` defines the machine-readable record contract. Keep its field definitions and enumerations aligned with `scripts/validate_fatality_ledger.py` whenever the ledger structure changes.

Run:

```bash
python scripts/validate_fatality_ledger.py fatality-ledger/incidents.json
```

The validator checks unique incident and source IDs, required fields, location structure, evidence and scope classifications, source types and support labels, URL and date formats, revision continuity, effective-date formats, final count consistency and source references. It prints the calculated incident-level total.


## Branch protection

For the `main` branch, enable a branch protection rule in GitHub settings. Require pull requests before merging and require the chronology validation and fatality-ledger validation status checks to pass before merging. The fatality-ledger workflow runs on every pull request, so its required check is reported even when a PR changes files outside the ledger. Its concurrency group is scoped to the pull request (or ref for non-PR runs), so a new PR does not cancel another PR's validation. Confirm the exact check names in GitHub before requiring them. Do not allow bypassing these requirements for routine changes. Keep the final merge decision with the repository maintainer.


Current audit checkpoints: [Stage 156](STAGE-156-CHECKPOINT.md) for the nine-death widening, [Stage 159](STAGE-159-GAP-BRIDGE.md) for the current conditional gap bridge, [Stage 157](STAGE-157-CHECKPOINT.md) for the earlier facility-inventory correction, [Stage 158](STAGE-158-HANDOVER.md) for the remaining-work handover and [Stage 186](STAGE-186-CHECKPOINT.md) for the current 157-group facility inventory and [Stage 187](STAGE-187-CHECKPOINT.md) for the Kirovohrad overlap check.
