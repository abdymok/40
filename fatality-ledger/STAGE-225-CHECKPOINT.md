# Stage 225 checkpoint — validator repair after main-branch reconciliation

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Repair the two CI failures exposed after reconciling PR #145 with the current `main` branch. Preserve all incident facts, source assignments, date corrections and public totals. Do not reopen completed source-recovery work.

## 1. Chronology size

The merged main chronology was 165,744 UTF-8 bytes, exceeding the validator's 165,000-byte ceiling by 744 bytes. Redundant summary wording was tightened in five entries while retaining their source links, casualty figures, event dates and material details.

- Before: 165,744 bytes.
- After: 164,882 bytes.
- Reduction: 862 bytes.
- Result: below the 165,000-byte limit.

## 2. Event-date revisions

The ledger contains eight event-date corrections whose `old_value` and `new_value` are ISO dates rather than fatality counts. The validator had treated every revision as a count revision, producing 24 false continuity/type errors.

Added optional `revision_type`:
- `fatality_count` is the default for existing records and retains the integer count chain.
- `event_date` identifies a date correction and validates an ISO-date chain whose final value matches the incident's current `incident_date`.

All eight existing date corrections are now explicitly typed `event_date`. Their `ledger_effective_at` values remain null. No death count or public-minimum effective date changed.

## 3. Source-support vocabulary

Twenty-six source records use `location` as a supported evidence dimension. Added `location` to the allowed `supports` values in both the JSON schema and Python validator. The label describes the source's support for the incident location and does not create a new incident or change an incident's location.

## Files changed

- `fatality-ledger/incidents.json`: typed the eight date-correction revisions.
- `fatality-ledger/incident.schema.json`: documented revision types, date values and the location support label.
- `scripts/validate_fatality_ledger.py`: validates separate count and event-date revision chains and accepts location support.
- `fatality-ledger/README.md`: documented the revision types and advanced the resume pointer.
- `articles/critical-infrastructure-damage.html`: condensed redundant summaries without removing entries or sources.
- `articles/changes.html`: logged this validation repair.

## Inventory

- 228 incident records.
- 687 source records.
- 549 final documented incident deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One-source incident queue: closed, zero remaining.
- Historical-inclusion questions still unresolved: Kyiv, Oct. 8, and Horodnia, Nov. 25.

No incident, source, death, public-minimum value, revision effective date, daily total or facility group was added or removed in this validation repair.

## Validation and resume point

The first post-reconciliation CI run failed on the chronology size limit and the two validator assumptions described above. This checkpoint records the repairs before the next CI run. Do not merge PR #145 until chronology validation, fatality-ledger validation and backup checks complete successfully.

The remaining substantive fatality-ledger questions are the two historical-inclusion cases. The separate Sloviansk taxi-driver candidate and held facility-overlap cases remain unallocated pending date/site evidence; do not infer or add records from the existing reports alone.

Related records: [Stage 170](STAGE-170-CHECKPOINT.md), [Stage 171](STAGE-171-GAP-BRIDGE.md), [Stage 188](STAGE-188-CHECKPOINT.md), [Stage 201](STAGE-201-CHECKPOINT.md), [Stage 224](STAGE-224-CHECKPOINT.md), [incident ledger](incidents.json), [facility audit](FACILITY-AUDIT-2026-12-04.md) and [PR #145](https://github.com/abdymok/40/pull/145).
