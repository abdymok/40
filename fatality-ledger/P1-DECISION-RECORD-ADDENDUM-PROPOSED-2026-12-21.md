# Proposed addendum to P1 fatality-ledger v2 decision record — Dec. 21, 2026

**Status:** Proposal for maintainer review only. This addendum does not amend or supersede P1-DECISION-RECORD-2026-12-21.md. No decision-record approval, schema change, migration, canonical edit or publication is implied.

## 1. Update the working checkpoint baseline

The original decision record used the Dec. 20 baseline D=658 / P=608. Subsequent current-main changes add the Dec. 20 Berislav death, so the current public checkpoint is now:

| Measure | Current working value | Qualification |
|---|---:|---|
| D | 659 | Current main's documented-death total |
| A | Not certified | The legacy Ladder/export label is not a v2 adjudicated A total |
| P | 609 | Public minimum through Dec. 20, 2026 |

The original pinned audit snapshot remains D=658 / P=608. Do not rewrite that source pin or mix its contents with current main without an explicit snapshot bridge. The one-death Berislav addition is a separate current-main change and does not alter the older P1 cohort allocations.

The proposed decision record should therefore distinguish:
- the original pinned snapshot (D=658, P=608);
- the later current-main checkpoint (D=659, P=609);
- A, which remains uncertified pending explicit scope adjudication and migration rules.

## 2. Replace the provisional nine/19 statement with the reviewed allocation

The original decision record correctly warned that the export's nine-record / 19-death allocation was a candidate inventory, not a validated conclusion. The read-only crosswalk now provides a checkpoint-supported result:

| Measure across nine original export candidates | Reviewed result |
|---|---:|
| D — documented deaths | 53 |
| Legacy export A label / current audit candidate accepted contribution | 53 |
| P included portions, summed across their respective evidence boundaries | 39 |
| Remainder outside P through Dec. 20 (P=609) | 14 |
| Records genuinely partial | 8 |
| Records fully included at reviewed boundary | 1 |

The 39 and 14 quantities are not a single common-date checkpoint total; they are the sum of incident-level allocations at their last defensible boundaries (P=421 for eight records; P=427 for the Oct. 22 Zaporizhia missile strike), checked against the 421→609 bridge. Do not describe them as a separate public checkpoint.

Eight incidents remain partial, with 14 documented deaths outside P through Dec. 20. Nova Vodolaha is fully included: five deaths are carried in the 141 baseline and the sixth enters at 142→143. The three export remainder labels previously called unreconciled (Izium public-health institution, Dnipro Nov. 3 morning strike, Chornomorsk market) are explicitly excluded from P at the audited boundary, not unresolved.

The 421→609 carry-forward contains 91 transition rows; 88 additive transitions total exactly +188. The withdrawn 495→499 +4 and overlapping 525→537 +12 / 525→557 +32 summary rows are excluded from the sum. The sole unmatched additive +1 at 517→518 is a separately described Dec. 7 Sloviansk death. None of the nine candidate IDs appears in an additive 421→609 transition. The 14 remainder deaths therefore remain outside P through Dec. 20.

**Proposed amendment:** replace the decision record's unverified nine/19 migration-input language with the reviewed 8-partial/14-remainder plus 1-fully-included/0-remainder allocation, while retaining the original export's nine/19 statement as provenance.

Evidence:
- p1-audit/PARTIAL-INCLUSION-AUDIT-2026-12-21.md
- p1-audit/PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.md
- p1-audit/PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv
- p1-audit/PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.csv

## 3. Historical P membership: preserve two indeterminate cases

The 318-row P review register now has exactly two explicit historical-membership indeterminacies:
- Kyiv morning fatality, Oct. 8: event identity and separation from the three Solomiansky shop victims are established; inclusion in the rounded Oct. 11 ≈80 selected-incident subtotal cannot be established.
- Bilenke fatality, Nov. 12: the death is established; official Kramatorsk/Bilenke reporting windows cannot be reconciled to a victim-level contribution in the 288→292 public increment.

Both retain null legacy ledger_effective_at. Neither is a confirmed exclusion or inclusion. Reopen only if the exact evidence conditions in P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md are met.

The separate Dec. 9 Chernihiv shopping-centre death was resolved as a historical exclusion by Stage 371. Do not conflate it with the two remaining cases.

## 4. Null effective-date review result

The 61 null-effective-date rows are now classified:
- 36 established historical exclusions;
- 12 interim or superseded toll revisions;
- two downward corrections;
- two historical-membership indeterminacies;
- one zero-count placeholder;
- eight event-date corrections.

No null effective date was populated. The 53 numeric revisions' +96 net arithmetic is a mixed classification sum, not a casualty total or public addition.

## 5. Completion status and remaining gates

The 318-row status register contains 249 initial records and 69 non-initial revisions. Every row now has a P disposition or bounded historical outcome; there are no unreviewed/unmapped placeholders. This is a P-disposition closeout, not comprehensive source-content certification of every initial entry, not certification of A, and not final semantic assignment of every legacy revision type.

The following remain separate approval gates:
1. maintainer acceptance of the original decision record and this proposed addendum;
2. approval of the exact v2 schema/sidecar design;
3. a separate migration mapping, including explicit preservation of the two indeterminate memberships and all source/evidence lineage;
4. separate implementation PRs for schema, migration and validators;
5. no downstream regeneration until approved and validated.

## 6. Non-change statement

This addendum is an audit proposal only. No canonical incidents.json, revision object, legacy ledger_effective_at, schema, export, D/A/P total, historical checkpoint, public chronology, dashboard, Ladder or Black Square was changed. PR #382 remains unmerged. Do not merge it or publish any v2 result without explicit user approval.
