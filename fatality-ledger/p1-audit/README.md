# P1 read-only migration audit — 21 December 2026

**Status:** Preliminary audit artifacts; review required. No canonical data, schema, export or public total has been changed.  
**Source:** `fatality-ledger/incidents.json`, blob SHA `da015629f6fa6bcf0eef056696ce48c92d430619`, read from `main` at the start of this audit.  
**Audit branch:** `p1-readonly-audit-2026-12-21`.  
**Approved design:** [P1 schema-v2 design](../P1-SCHEMA-V2-DESIGN-2026-12-21.md), approved and merged in PR #302.

## 1. Snapshot integrity

| Item | Result |
|---|---:|
| Incident records | 285 |
| D — documented deaths | 658 |
| Revision entries | 369 |
| Revisions without explicit `revision_type` | 318 |
| Null `ledger_effective_at` revisions | 61 |
| Event-date revision entries | 9 |

The source hash is pinned above so later changes to `main` cannot silently alter the audit basis. The canonical JSON remains the source of record. These artifacts are inventories and candidate classifications, not approved semantic decisions.

## 2. Implicit revision map

`IMPLICIT-REVISION-MAP-2026-12-21.csv` lists every one of the 318 revisions without a legacy `revision_type`. It retains the original values, date, effective date, rationale and source IDs. The `candidate_revision_kind` column is a mechanical triage hint based on the old/new values and limited reason-text patterns. It is **not a final classification**.

All 318 rows remain `UNREVIEWED_CANDIDATE_ONLY`. In particular:
- A numeric increase is not automatically a newly published public addition.
- A delayed-death candidate must be checked against the source chronology and original incident.
- Initial record, toll increase, interim toll, superseded toll, and delayed death must be distinguished by human review.
- The nine explicit event-date revisions are not in this 318-row map; they remain a separate manual review set.

## 3. Null effective-date inventory

`NULL-EFFECTIVE-DATE-REVIEW-2026-12-21.csv` lists all 61 null-effective revisions, including non-count event-date revisions if any. The preliminary text classifier produced:

- candidate_exclusion: 35
- candidate_interim_or_correction: 15
- candidate_membership_unresolved: 3
- manual_review: 8

These are **candidate buckets only**. The prior audit handoff described a 37/24 split (37 established historical exclusions, 24 unexplained). The simple text classifier does not reproduce that split: it separates interim/superseded toll stages and membership language as distinct review candidates. This is not a contradiction in the source data by itself; it demonstrates that the prior two-bucket summary and the schema's null-date field cover different semantic questions. Each row must be reconciled against the dated public checkpoints before its disposition is approved. Do not fill any null date.

## 4. Partial inclusion — nine incidents / 19 deaths

The approved design requires exact incident IDs and per-incident quantities for the nine partially included incidents / 19 deaths. The canonical ledger's current incident records and the summary-level handoff do not, by themselves, encode that allocation. This audit therefore does **not** invent the nine IDs or split the 19 deaths using the raw D−P difference.

Required next action: reconstruct each candidate from contemporaneous Method/dashboard snapshots and the detailed Stage 44–171 public-to-ledger bridge, then produce a separate crosswalk with:
- incident ID and D;
- accepted quantity for current A;
- public quantity at each recoverable P checkpoint;
- excluded/pending remainder;
- evidence and checkpoint reference;
- confidence/disposition and unresolved ambiguity.

Known cautions in the existing audit trail include the Kramatorsk bus-strike conflict (reported 33 vs later local/police toll 30), the 3-death Chabany public-only backfill, and partial change lists that do not prove full membership of carried-forward aggregates. These examples are not asserted to be the complete nine-case list.

## 5. Izium and Zimin

- **Izium, 5 Dec 2026:** the canonical incident remains one documented death with `scope_classification: unresolved`. Under the approved decision, D=1, A=0 and P=0 while scope is unresolved. This is a current-scope adjudication, not a historical-membership inference.
- **Zimin:** the incident remains dated 6 October. The known death date is 16 November; first report is 17 November; the legacy ledger-effective date is 18 November. Injury date remains unknown unless established by source. Do not map the legacy field to a new v2 date until the revision/audit meaning is verified.

## 6. Audit limitations and next reports

This preliminary pass has not yet:
1. completed a human row-by-row classification of all 318 implicit revisions;
2. reconciled all 61 null-effective revisions to their evidence and historical P checkpoints;
3. extracted and reconciled the exact nine partial-inclusion incidents / 19 deaths;
4. inventoried every dated public P checkpoint and its recoverable publication artifact;
5. certified a current A total.

Next deliverable is a reviewed crosswalk and checkpoint inventory, still read-only. Only after those reports are reviewed should schema implementation or canonical migration begin.

**Hard boundary:** No changes to `incidents.json`, `incident.schema.json`, legacy revision objects, `ledger_effective_at`, CSV/JSON exports, dashboard totals, Ladder or Black Square.


## Consolidated revision review status

- [318-row implicit revision review status register](IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.md) and [CSV](IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv). This is a read-only consolidation of the existing subaudits, not final legacy revision_type adjudication.
- Corrected candidate split: 249 initial records, 56 ordinary numeric increases, 9 delayed-death revisions (10 deaths), 3 downward corrections, 1 same-value correction.
- [Partial-inclusion carry-forward review through P=609](PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.md) documents the nine candidate cases without assigning any deaths to unallocated aggregates.
- [Historical 148→167 checkpoint bridge](P-148-167-BRIDGE-2026-12-21.md) identifies the two Chernihiv deaths previously absent from the revision-only crosswalk.


## Historical P carry-forward findings

- [Oct. 14/16 subtotal discrepancies through P=427](P-OCT14-OCT16-CARRYFORWARD-TO-427-2026-12-21.md) documents two separate +1 historical overstatements, their carry-forward, and the reasons no public-minimum correction is authorized.


## Null-date membership closeout — Dec. 21

- Chernihiv Dec. 9 shopping-centre fatality: historical P membership confirmed **excluded** by Stage 371. P=523 through Dec. 9; P=525 on Dec. 10 consists of two Sloviansk deaths. The Chernihiv death is not in either subtotal. Its ledger-effective date remains null because it made no P contribution.
- Two cases remain formally indeterminate: Oct. 8 Kyiv morning fatality and Nov. 12 Bilenke fatality. Do not turn either into an exclusion or inclusion without new evidence.
- Updated the 61-row null-date review and 318-row status register; no canonical data changed.


## Unmatched public additions requiring D backfill

- [Sloviansk Dec. 7 death, P=517→518](P-517-518-SLOVIANSK-D-BACKFILL-REVIEW-2026-12-21.md): two sources support one death; no canonical incident ID assigned pending original-source verification.


## Early public-minimum baseline

- [P=80→148 historical checkpoint bridge](P-80-148-BRIDGE-2026-12-21.md) itemizes the Oct. 14 and Oct. 16 subtotal discrepancies, Chabany P history, corrected Zaporizhia 121→123 attribution, and the 123→148 additions.
