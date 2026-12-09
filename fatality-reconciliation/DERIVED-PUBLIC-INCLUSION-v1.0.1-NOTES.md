# Derived public-inclusion dataset v1.0.1

## Version and inputs

- Output: `derived-public-inclusion-v1.0.1-2026-12-09.json`
- Previous version: `derived-public-inclusion-v1-2026-12-09.json` (v1.0.0, retained unchanged)
- Pinned ledger: commit `68855837c35f465ff0401ca0467486eb43a3c81a`
- Pinned inventory: 241 incidents and 567 documented deaths
- Licence: CC BY 4.0
- Attribution: Stefaniia Byrne, compiler and maintainer of ukraine@war

## Corrections

### Kharkiv market, Oct. 16

The historical dashboard increment remains +3 because no later -1 subtraction was found in the published sequence. The pinned incident record's final toll is two after the third person was resuscitated. The corrected incident-supported contribution is therefore two, while the historical display remains three. The one-death overstatement is retained explicitly rather than silently rewriting history.

### Izium freight forwarder, Dec. 5

The pinned ledger's original scope field remains `unresolved`. A separate derived-layer adjudication records the later Kharkiv Regional Prosecutor's Office identification of the deceased as a 46-year-old freight forwarder and the project's accepted decision to include the person as a civilian fatality.

The contemporaneous Dec. 5 dashboard step remains unchanged at zero for this incident. The later scope decision does not rewrite what the dashboard showed at the time, nor does it alter the pinned ledger.

### Reconciled totals

- Raw dated revision delta: 472
- Corrected incident-supported civilian and other non-combatant contribution: 471
- Historical incident-linked dashboard contribution after excluding Izium from the contemporaneous sequence: 471
- Historical dashboard total through Dec. 7: 517
- Corrected arithmetic remainder: 46, unallocated
- Previously reported raw arithmetic remainder: 45, retained as historical reporting

The two 471 figures have different compositions and must not be conflated. The corrected eligible contribution includes Izium and corrects Kharkiv to two. The historical dashboard contribution excludes Izium but retains Kharkiv's preliminary three.

### Revision typing

All 318 revisions now have `revision_type`:
- 241 `initial_death_count`
- 69 `death_count`
- 8 `event_date`

The eight event-date revisions already carried `revision_type: "event_date"` in v1.0.0. The other 310 revisions are now typed. Event-date corrections are not part of the death-count rollup.

### Licence and attribution

The JSON now embeds CC BY 4.0 and the compiler attribution. Third-party source material and linked reporting remain subject to their respective rights and terms.

## Reproducibility

From a full Git clone containing the pinned commit:

```bash
python3 scripts/build_derived_public_inclusion_v1_0_1.py
python3 scripts/validate_derived_public_inclusion.py
```

The builder reads v1.0.0 and writes a new v1.0.1 file. It does not edit v1.0.0, the pinned ledger or the source CSVs.

The validator independently recalculates the key totals, checks all revision types, verifies the Kharkiv and Izium distinctions, and compares all 241 incident IDs and final tolls against the immutable pinned ledger, including its Git blob SHA.

The validator is a structural and arithmetic check. It does not re-verify every linked news report or resolve the remaining documented historical-membership and allocation exceptions.
