# P1 partial-inclusion crosswalk — 21 December 2026

**Status:** Read-only reconstruction from the current Ladder input export and canonical ledger. Review required before migration.  
**No canonical incident record, schema, public total, export, dashboard, Ladder or Black Square file is changed by this audit.**

## Finding

The nine partially included incident records are now identified. Across them:

| Measure | Deaths |
|---|---:|
| D — documented deaths | 53 |
| A — accepted incident contribution | 53 |
| P — demonstrably included in the historical public subtotal at the record's assessed evidence boundary | 34 |
| Explicitly excluded from that public subtotal | 9 |
| Indeterminate public-subtotal membership | 5 |
| Unreconciled remainder | 5 |
| **Total deaths not demonstrably included in P** | **19** |

The nine records contain 53 documented and accepted deaths. The export attributes 34 deaths to a public subtotal and classifies the remaining 19 as 9 excluded, 5 indeterminate and 5 unreconciled. These are historical public-minimum allocations, not reductions to D or A.

**Important:** the 34 included deaths are aggregated across different evidence boundaries (some through 421, one through 427, and some with no checkpoint explicitly recorded). They are not a single independently reconciled nine-incident subtotal at one common date. Do not present 34 as a new P checkpoint.

## The nine records

See [`PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv`](PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv) for exact IDs, revision IDs, quantities, evidence boundaries and source notes.

| Incident | D = A | P included | Excluded | Indeterminate | Unreconciled |
|---|---:|---:|---:|---:|---:|
| Kyiv, Solomiansky shop (Oct. 8) | 3 | 2 | 1 | 0 | 0 |
| Zaporizhia residential glide-bomb strike (Oct. 10) | 23 | 20 | 3 | 0 | 0 |
| Nova Vodolaha central park (Oct. 19) | 6 | 1 | 0 | 5 | 0 |
| Lozova central market (Oct. 22) | 5 | 2 | 3 | 0 | 0 |
| Zaporizhia missile strike (Oct. 22) | 3 | 2 | 1 | 0 | 0 |
| Izium public-health institution (Oct. 29) | 5 | 4 | 0 | 0 | 1 |
| Dnipro morning strike (Nov. 3) | 2 | 1 | 0 | 0 | 1 |
| Kharkiv Saltivsky district drone strike (Nov. 11) | 2 | 1 | 1 | 0 | 0 |
| Chornomorsk market (Nov. 11) | 4 | 1 | 0 | 0 | 3 |
| **Total** | **53** | **34** | **9** | **5** | **5** |

## Semantics correction

The source export currently assigns `historical_dashboard_inclusion.status: "included"` to all nine records, even where only part of the incident toll is included. That label is too coarse. The quantity fields are internally informative and are retained unchanged in the CSV. For schema v2, the record-level status should normalize to **`partial`** whenever `included_amount > 0` and any positive quantity is excluded, indeterminate or unreconciled. The allocation dispositions must remain separate:
- `excluded` is an evidenced non-contribution to the historical public subtotal;
- `indeterminate` is unresolved membership, not an exclusion;
- `unreconciled` is an unallocated remainder, not zero and not an exclusion.

This is a proposed normalization of the status label, not a new adjudication of any death.

## Evidence boundaries and open reconciliation

- Solomiansky shop, Zaporizhia Oct. 10, Lozova market and Saltivsky are marked in the export as evidenced through checkpoint 421, with later checkpoints not rechecked.
- Zaporizhia Oct. 22 is marked through checkpoint 427, with later checkpoints not rechecked.
- Nova Vodolaha, Izium public-health institution, Dnipro Nov. 3 and Chornomorsk have no explicit `evidence_through_checkpoint` value in the export. Their cited stage/step evidence must be checked before assigning a common checkpoint boundary.
- The export's top-level `historical_assessment_scope` says the 241 shared records' old assessments were carried forward from the immutable v1.0.3 snapshot and were not all re-assessed through Dec. 21. Accordingly, this crosswalk does **not** certify that all nine allocations remain final through P=608 on Dec. 20.

The next read-only audit must trace these nine allocations through the 421→518 and 518→608 public-minimum transitions, using the contemporaneous Method snapshots and stage notes. Any newly recovered inclusion must be assigned to a dated checkpoint and recorded as a reassessment; the earlier published P checkpoints must remain immutable.

## Source pins

- Canonical `incidents.json` blob: `da015629f6fa6bcf0eef056696ce48c92d430619` in `abdymok/40`.
- Ladder input export blob: `0fd0352af1a379b076c69ba39d06d317233c2027` in `abdymok/the-ladder`, file `data/exports/ladder/fatality-register-current-2026-12-21-r3.json`.
- The export's source snapshot points to `abdymok/40` main commit `2a8a1b427df3280851151e0baef2b522c933884c`, with the same canonical incidents blob.
- Prior detailed historical work: Stages 100, 102–106, 109, 115, 127–138 and 171, plus `METHOD-TO-LEDGER-RECONCILIATION.md`.

## Hard boundary

This is a read-only audit artifact. Do not alter `incidents.json`, revision histories, `ledger_effective_at`, current exports, public Method totals, dashboard, The Ladder or Black Square. Do not convert the 5 indeterminate or 5 unreconciled deaths into exclusions. Do not treat the 19 as a proposed addition to or subtraction from the current public minimum.
