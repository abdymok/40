# P1 fatality-ledger v2 — decision record

**Status:** Draft for maintainer decision; no schema or canonical data changes  
**Prepared:** 21 December 2026  
**Scope:** P1 only — fatality-ledger semantics and historical public-minimum attribution  
**Restart point:** This document is the decision gate before schema design, migration or validator changes.

## 1. Purpose and non-negotiable rule

The ledger must distinguish three quantities that answer different questions. They must never be presented as interchangeable or reconciled by silently forcing one to equal another.

- **D — documented deaths:** the sum of final death tolls recorded in the incident evidence ledger. It answers what the sources and incident records document.
- **A — accepted contribution:** the number of deaths accepted under the register's civilian/non-combatant scope rules, after incident-level and, where necessary, death-level adjudication. It answers what the register accepts within scope.
- **P — public minimum:** the number of deaths actually included in the published running minimum at a specified historical checkpoint. It answers what the project had publicly counted by that date.

Every displayed value must carry its measure and an as-of date where applicable. A difference such as A−P is a reconciliation signal, not a list of identifiable missing or surplus people. No balancing adjustment is permitted.

## 2. Working arithmetic at the 20 December 2026 checkpoint

The latest P0 handoff records the following pinned baseline:

| Measure | Working value | Meaning |
|---|---:|---|
| D | 658 | 285 incident records; 658 final documented deaths |
| A | 658 currently exported | Existing Ladder export's accepted-contribution label; not yet safe to treat as a fully adjudicated v2 value |
| P | 608 | Public minimum through 20 December 2026 |
| D − P | 50 | Raw difference only; not a list of 50 cases |

**Scope warning:** The canonical ledger contains one Izium incident with one documented death and `scope_classification: unresolved`. Under the proposed rule in section 3, that death remains in D but is excluded from A and P until adjudicated. This gives a provisional A ceiling of **657**, before the nine partial-inclusion cases are revalidated against the death-level rules below. The current exported 658 must therefore be treated as a legacy aggregate pending reconciliation, not silently relabelled as v2 A.

If the nine partial-inclusion cases mean that fewer than all 19 disputed deaths are accepted, A may be lower still. The exact v2 A must be computed from explicit incident/death-level dispositions; it must not be guessed from the current aggregate or from D−P.

The arithmetic after the Izium scope exclusion, before the partial-case audit, is:

`D = 658; A ≤ 657; P = 608.`

The raw D−P difference remains 50. The provisional A−P difference is at most 49. Neither difference identifies particular people.

## 3. Pending-scope case: Izium, 5 December

**Canonical incident:** `UA-KHA-IZIUM-2026-12-05-LANCET-STRIKE`

- Incident date: 5 December 2026.
- Documented deaths: 1.
- Current scope classification: `unresolved`.
- The cited reports establish one death in the incident but do not establish whether the victim was a civilian or military.
- The current incident record says the death is excluded from the public civilian minimum pending clarification. Its `ledger_effective_at` is 5 December because the incident entered the ledger on that date; this is not evidence that it entered P.

**Proposed decision:** retain the one death in D; assign no accepted contribution to A while scope remains unresolved; assign no contribution to P. Keep the incident visible in a pending-scope queue with its evidence and review history. If later evidence establishes civilian/non-combatant status, record a dated adjudication and apply the accepted contribution prospectively to the current A and, only if contemporaneous historical evidence warrants it, to a separately documented historical P correction. Do not rewrite old published checkpoints.

This is a scope decision, not a historical-public-membership question. Do not conflate it with the 61 null `ledger_effective_at` revisions discussed in section 7.

## 4. P is a historical record, not a recalculated sum

Create an append-only public-minimum attribution sidecar. Its purpose is to preserve, for every published checkpoint:

- checkpoint identifier and exact publication timestamp/date;
- the public total actually displayed;
- incident-level decision: included, partially included, excluded, or unresolved;
- accepted death quantity for that incident at that checkpoint (zero, an integer from one to the documented toll, or a clearly defined range only if the published number itself was approximate);
- supporting evidence and the contemporaneous source/publication reference;
- the date the contribution became effective in the public minimum;
- the decision's author/reviewer and rationale;
- later reassessment as a new event linked to the original decision, never an overwrite.

A later correction may change the current adjudication and current A. It must not mutate the old P checkpoint. If the project publicly issues a correction to a past subtotal, preserve both the original published checkpoint and the correction as separate, timestamped records.

**Checkpoint arithmetic:** each P checkpoint must be reproducible from its recorded incident-level contributions and any explicitly documented opening carry-forward. The sum must equal the total actually published. If the surviving evidence cannot establish the composition of a historical aggregate, mark the checkpoint or component as unresolved/legacy-unallocated; do not manufacture incident attribution to make the arithmetic balance.

The first migration must preserve the extant public checkpoints as published, including the 608 minimum through 20 December. Do not infer all earlier incident memberships merely from incident dates, report dates, chronology appearance, or later totals.

## 5. Partial inclusion: nine incidents / 19 deaths

The audit identified nine incidents containing 19 deaths for which the public-minimum treatment is partial. An incident-level Boolean `included` flag cannot represent this.

**Proposed rule:** store the decision at the smallest defensible unit — death-level where identities/counts are separable, otherwise a documented incident-level quantity with explicit rationale. For each of the nine cases preserve:

- total documented toll (D);
- accepted contribution (A);
- public contribution at each P checkpoint;
- excluded or unresolved remainder;
- evidence for the split and any limitations.

Do not infer that all 19 are excluded, included, or unresolved as a group. The migration must carry forward the nine existing adjudications from their source audit trail and expose any case where the current evidence does not support a defensible split. The list of nine incident IDs and their 19-death allocation is a required migration input; it must be extracted and checked against the canonical audit material before implementation. This decision record intentionally does not invent that list.

## 6. Delayed deaths: five distinct dates

The schema and validator must not collapse these dates:

1. **event date** — when the attack/incident occurred;
2. **injury date** — when the person sustained the fatal injury, if different and known;
3. **death date** — when the person died;
4. **report date/time** — when a source first reported the death or update;
5. **ledger-entry/effective date** — when the project recorded the death in its evidence ledger and, separately, when it entered A or P.

A death in hospital is a revision to the original incident, not a new incident. Unknown dates remain null with an explicit reason; do not substitute the report date for the death date.

**Worked example — Zimin:** incident/event 6 October; death 16 November; reported 17 November; entered/effective in the ledger 18 November. The v2 model must represent all known dates without changing the immutable incident ID or treating the 16 November death as a new 16 November attack. The precise injury date should remain unknown unless the source establishes it.

## 7. Revision-history migration: 318 implicit revisions and 61 null effective dates

The audit identified 318 legacy revisions without an explicit revision type and 61 revisions with `ledger_effective_at: null` in the audited baseline. These are two different classification problems and must be handled independently.

### 7.1 Revision types

Before assigning types, produce a row-by-row mapping of all 318 implicit revisions. The proposed controlled vocabulary should distinguish at least:

- initial_record;
- fatality_count_increase;
- fatality_count_decrease/correction;
- delayed_death;
- event_date_correction;
- source/evidence_update with no count change;
- scope_adjudication;
- public_minimum_attribution decision;
- other, with mandatory explanation.

Do not automatically infer a type solely from whether `old_value` and `new_value` are numeric. Review all nine event-date changes explicitly. Preserve the original revision object and sequence; add type metadata without rewriting historical facts.

### 7.2 Null `ledger_effective_at`

The audited 61 nulls comprise 37 established historical exclusions and 24 cases whose explanation is not yet sufficient. Verify this split against the current canonical ledger before migration; the count is a pinned audit lead, not permission to assume the present file is unchanged.

- An established exclusion remains null for public-minimum contribution and receives an explicit exclusion disposition with evidence.
- An unresolved historical-membership case remains unresolved; do not invent an effective date.
- A null effective date is not itself a scope status, a reason, or proof that the death was excluded.
- Do not conflate these historical P questions with the pending-scope Izium case, whose current incident record has a dated ledger entry but unresolved scope.

No blanket replacement of nulls is permitted.

## 8. Proposed v2 architecture

Subject to approval of this decision record:

1. Keep the incident ledger as the canonical evidence record and preserve immutable incident IDs.
2. Add explicit accepted-contribution semantics to incident records, with death-level quantities or adjudication where partial inclusion is required.
3. Add a separate append-only public-minimum attribution sidecar, keyed by checkpoint and incident, with immutable decision events and reassessments.
4. Keep D, A and P as separate calculated/displayed measures. Document the exact aggregation rules and prohibit use of P as a proxy for A or D.
5. Keep source evidence and revision history traceable. No destructive conversion of legacy history.

The exact JSON schema, sidecar file layout, identifiers, nullability and migration mechanics belong in the next design PR, after this decision record is approved.

## 9. Approval questions

Please approve or amend these decisions before schema work begins:

1. **Three measures:** adopt D / A / P as distinct measures, with explicit labels and dates.
2. **Izium:** retain its one death in D; exclude it from A and P while scope is unresolved.
3. **Historical P:** preserve every published checkpoint and its incident-level attribution; later reassessment never overwrites the historical record.
4. **Partial inclusion:** represent the nine incidents / 19 deaths at death-level or explicit quantity-level, not with an incident-wide Boolean.
5. **Delayed deaths:** represent event, injury, death, report, ledger-entry, A-effective and P-effective dates separately where known.
6. **Revision history:** map all 318 implicit revisions and classify all 61 null effective dates before migration; preserve unresolved cases as unresolved.
7. **Migration discipline:** schema and data migration are separate PRs; no canonical record changes until the schema and migration plan are reviewed.

## 10. Execution boundary and next steps

Until approval:
- do not edit `incidents.json`, `incident.schema.json`, the CSV export, the Ladder export or public totals;
- do not add the attribution sidecar;
- do not recalculate or publish A;
- do not change `ledger_effective_at` values.

After approval:
1. write the v2 schema/sidecar design and examples;
2. obtain approval of that design;
3. implement schema v2 in a separate PR;
4. prepare a migration report mapping all existing records, revisions, partial cases, pending-scope cases and public checkpoints;
5. migrate canonical data in a separate PR;
6. add validators and reconcile every historical P checkpoint against the preserved published total;
7. regenerate downstream exports only after all checks pass.

**No canonical ledger, schema, export, dashboard or published total was changed in preparing this decision record.**
