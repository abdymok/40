# Incident ledger

This directory contains the working incident-level dataset for the provisional non-combatant fatality count.

## Source of truth and current inventory

- `incidents.json` is the authoritative incident-level dataset.
- Current inventory: **221 incident records**, **552 source records**, **540 final documented deaths** and **287 revision entries**.
- Of the revision entries, **240 have a confirmed `ledger_effective_at` date** and **47 remain null**.
- The current public method-page and chronology subtotal is **494 through Dec. 3, 2026**.
- The raw incident-ledger sum is **540**, exceeding the public subtotal by **46**. This is a net difference between two datasets with different membership, not a set of 46 identifiable cases and not a reason to adjust either figure. The Dec. 3 audit added 16 distinct records for 25 deaths already included in the public minimum but previously missing from the incident ledger. The Dec. 3 corrections also add two individually supported deaths to the public minimum and ledger: National Opera musician Oleksandr Melnyk and one additional death reported by the Holosiivsky district head. The district head's total of three includes the two deaths already assigned to the roadway-debris site, so only the one-person residual is added. The residual's exact site remains unknown. The public minimum is now 494 and the ledger sum 540. The Ministry of Internal Affairs separately reported ten deaths in Kyiv, while the mayor's citywide total was nine. The tenth person's incident attribution and civilian status remain unresolved and the higher aggregate is not added. A corrected comparison shows that the gap was 38 on Nov. 27 (473 ledger / 435 public) and widened by eight as the ledger incorporated five deaths already in the public baseline and three further Sloviansk deaths already reflected in the Nov. 27 public figure. The current 46-death net difference remains partly unresolved. Do not present the 539 ledger sum as the 493 public running minimum.

The public subtotal is a historical running minimum built from dated project updates. It is not obtained by summing every final incident toll in `incidents.json`. The ledger includes documented final tolls and superseded interim revisions, later incident revisions, corrections and cases whose membership in the historical subtotal is not established. The known public-to-ledger matching gap for those 25 deaths is now closed at incident level. Until both directions are reconciled, the two totals are separate measures. The downloadable CSV is a separate export of the incident-level ledger. It does not reproduce or validate the public running minimum.

### Historical reconciliation status

The public 421 subtotal was reconstructed as:

`148 + 19 + 25 + 229 = 421`

The Nov. 26 updates then raised the public minimum from 421 to 433. The detailed dated mappings are retained in the stage checkpoints, including Stages 44–52 and 103–130.

The 47 null `ledger_effective_at` values do **not** represent 47 unresolved incidents or 93 additional deaths:

- **1 entry** remains an unresolved historical-inclusion question, with a net arithmetic change of **+1**: the Oct. 8 Kyiv citywide one-death report. The victim's exact incident and location remain unidentified, and the surviving snapshot does not establish whether the citywide row was included in the selected subtotal or overlapped with another incident-level report.
- The other **46 entries** comprise ten interim or superseded toll revisions (+50), two downward corrections (−4), and 34 established exclusions (+46). In particular, Stage 106 closes all seven post-Oct. 29 null revisions as established exclusions from the 421 subtotal.
- Null is retained where no public-subtotal inclusion date is established. The revision's reason field and the relevant checkpoint state whether the case is unresolved, superseded, corrected or excluded. Stages 109–121 document the Lozova exclusions, the two-death Kherson correction, the separate Sloviansk private-sector incident and the Oct. 8–11 historical-inclusion reviews. Stages 127–130 extend the Oct. 19–22 subtotal bridge and add five newly sourced incidents. Stage 134 uses the fully reconstructed 80→92 and 98→105 bridges, followed by the itemized later transitions, to close seven additional revision entries as established exclusions. Stage 136 rechecks the eight pre-Oct. 12 revisions against the Oct. 11 snapshot; no new inclusion date is established, though the one-death Kyiv citywide row remains a possible, unproven inclusion candidate. Stage 137 closes the Bilenke +3 and Kramatorsk evening-car +2 revisions as established exclusions from the 148 baseline and 421 carry-forward. Stage 138 closes seven further pre-Oct. 12 revisions, net +9, as established exclusions. The only unresolved historical-inclusion entry is the Kyiv Oct. 8 citywide death, net +1. See [HISTORICAL-INCLUSION-QUEUE.md](HISTORICAL-INCLUSION-QUEUE.md) for the item-by-item list.

Do not add the net arithmetic of null revisions to the public subtotal. Do not infer inclusion from incident date, source-publication date, chronology appearance or a later aggregate whose incident membership is incomplete. Do not impose a balancing adjustment.

## Historical public-to-ledger cross-check — Dec. 2, 2026

The Dec. 2 snapshot figures were **483 in the public running minimum** and **504 when the final death tolls in all 201 incident records are summed**, a net difference of 21. This is not yet a one-to-one reconciliation and must not be interpreted as 21 identifiable missing or surplus deaths.

The comparison with the Nov. 27 checkpoint shows why the net figure is potentially misleading:

- Nov. 27 checkpoint: 473 ledger deaths and a public minimum of 427, a difference of 46.
- Dec. 2: 504 ledger deaths and a public minimum of 483, a difference of 21.
- Since Nov. 27, the public minimum rose by 56. The ledger gained ten records and 23 deaths, plus an eight-death final-toll revision for the Nov. 22 Sloviansk strike. The Sloviansk incident's final toll changed from two to ten.

The method-page additions from 427 to 483 contain **25 deaths for which this audit found no distinct incident-level match in the current ledger**. The other 31 additions comprise 21 deaths across nine new ledger records added since Nov. 27 and the eight-death final-toll revision for the Nov. 22 Sloviansk strike. The ten new records cover Dnipro (Nov. 29), Kherson and Kyiv (Dec. 1), Dnipro and Nikopol district, Kharkiv and Kyiv (Dec. 2), and Zaporizhia (Dec. 2), and the separate Holosiivsky district incident (Dec. 2).

The 25 unmatched public additions are itemized in [RECONCILIATION-2026-12-02.md](RECONCILIATION-2026-12-02.md). They may be absent incident records, or some may already be represented inside broader ledger records. The latter possibility must be checked before adding anything, to avoid duplication. Conversely, the ledger contains documented incident tolls whose inclusion in the public subtotal is unresolved or explicitly excluded. These opposing differences can cancel in the headline arithmetic.

**Disposition:** Do not change the public figure, alter existing incident tolls, assign effective dates by inference, or generate a CSV purporting to reproduce the public subtotal. The 21-death net difference is not a sufficient reconciliation. The next audit must match each of the 25 public additions to an incident-level record or document why it is absent, then separately classify ledger-only deaths against the dated public history.

## Current public-to-ledger cross-check — Dec. 3, 2026

The current public running minimum is **494**, while the 221-record incident ledger contains **540 final documented deaths**, a net difference of 46. These are separate measures, not interchangeable totals.

The previously cited 513 ledger figure is a stale earlier snapshot, not the current incident-ledger sum. The current value is 540. Do not compare 513 directly with the current public minimum.


The Ministry of Culture's official statement at 23:10 on Dec. 2 confirms that National Opera double bassist Oleksandr Melnyk, 80, was killed during the attack. The death was absent from the incident ledger and from the six incident-assigned Kyiv deaths in the public reconciliation. It is now recorded once as a separate incident. The Holosiivsky district head later reported three deaths in the district, one more than the two already assigned to the roadway-debris site. The additional death is recorded once as a district-level residual because its exact site is not identified. Together, these two corrections raise the public minimum from 492 to 494 and the ledger from 538 to 540. Eight Kyiv deaths are now assigned to identified incidents or the district-level residual, leaving one death in Klitschko's nine-person citywide total unassigned. The Interior Ministry separately reported ten deaths in Kyiv. The tenth person's incident attribution and civilian status remain unresolved and the higher aggregate is not added. The Dec. 3 mourning announcement's 13 civilian deaths across Dec. 2–3 is consistent with nine in Kyiv on Dec. 2 and four at Oasis on Dec. 3. The separate fifth-death KMVA report for Dec. 3 remains unattributed and is not added.


The Dec. 3 audit added 16 incident records representing 25 deaths that had already been included in the public minimum but were not previously represented by distinct ledger records. This closes the known public-to-ledger matching gap for those deaths and does not change the public total. The Nov. 27 comparison is 473 ledger deaths versus 435 public deaths, a gap of 38. The current gap is 46. From Nov. 27 to Dec. 3, the public minimum rose by 59 and the ledger by 67. The eight-death widening is explained by five deaths already in the 435 public baseline but backfilled as distinct records on Dec. 3, plus three further Sloviansk deaths already counted publicly but not yet in the Nov. 27 ledger snapshot. Stage 134 reduced the unresolved historical-inclusion queue from 17 entries (+27) to 10 (+15). Stage 137 closed the Bilenke and Kramatorsk evening-car revisions, leaving eight entries (+10). Stage 138 closed seven further pre-Oct. 12 revisions, leaving one unresolved Kyiv citywide death (+1). The Kramatorsk Oct. 8 cluster's net +2 is decomposed as five excluded Bilenke/car deaths offset by the three-death bus-row overstatement. No balancing adjustment has been made.

## Public incident-level CSV and licence

[Download the incident-level CSV](incident-ledger.csv). It contains one row for each of the **221 current incident records** and exports their final documented tolls, which sum to **540** as of Dec. 3, 2026. It is a separate incident-level dataset, not a reconstruction of the public running minimum of 494. It includes records whose inclusion in that historical subtotal is unresolved or explicitly excluded, and it must not be used as the dashboard total.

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

This is a source/evidence summary, not a guarantee that every claim has been independently verified. The source-level `source_type`, `supports` and `notes` fields retain the actual evidentiary basis.

## Revision history

Each revision must preserve:

- `old_value`
- `new_value`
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
