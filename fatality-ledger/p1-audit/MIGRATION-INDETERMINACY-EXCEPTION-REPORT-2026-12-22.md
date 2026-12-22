# Migration indeterminacy and exception report — 22 December 2026

Status: prepared, read-only, independent review pending. This report enumerates the unresolved or materially qualified historical cases that must remain explicit in any v2 representation. It distinguishes formal P-membership indeterminacies from incident-attribution, scope, source-count, aggregate-composition and timestamp exceptions. No case is forced into an included/excluded total to make the record appear complete.

## 1. Source pins and boundary

Primary row-level review register:
- Repository: `abdymok/40`
- Source commit: `813c45758ad3189427a41ec732064dcecc67ecba`
- Path: `fatality-ledger/p1-audit/IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv`
- Git blob: `27f39a7eb88656454773fbe82d18644c44d316ed`
- Population: 318 rows = 249 initial-record rows + 69 non-initial revision rows.

Supporting evidence includes:
- `P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md`, blob `3bd0e0325ac5129767697ca6596a4486cbb0eb60`.
- `INITIAL-RECORD-AUDIT-2026-12-21.md), blob `939c579731a7f2711758a037d6935e100dc28d4c`.
- `DELAYED-DEATH-TIMING-AUDIT-2026-12-21.md), blob `908ece976e0cbd6ce0f48f9188ea7e7a02c5fcd0`.
- `P-CHECKPOINT-INVENTORY-2026-12-21.csv`, including the corrected inventory described in the historical-P report.
- Current-main source snapshot: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, 291 incidents, D=666.
- Last separately evidenced P checkpoint: 609 through 20 December 2026. A remains NOT_COMPUTED.

This is an exception inventory at the pinned evidence boundary. A later source or publication may justify a new linked resolution, but it must not overwrite the original status or historical checkpoint.

## 2. Mandatory unresolved cases

These four cases are required explicitly by the migration contract and remain distinct.

| Issue ID | Subject | Category / current status | Materiality and required preservation |
|---|---|---|---|
| P1-EX-001 | `UA-KYI-KYIV-2026-10-08-MORNING-ATTACK-UNALLOCATED` | Historical P membership — INDETERMINATE | The death and separation from the three Solomiansky shop victims are established. Membership in the rounded 11 Oct ≈80 selected-incident subtotal is not. Preserve null legacy effective date; do not infer inclusion or exclusion. |
| P1-EX-002 | `UA-DON-BILENKE-2026-11-12-ATTACK` | Historical P membership — INDETERMINATE | The death is established, but victim-level membership in the 288→292 public increment is not. Preserve null legacy effective date; do not infer inclusion or exclusion. |
| P1-EX-003 | `UA-KYI-KYIV-SVIATOSHYNSKY-2026-12-02-RESIDENTIAL-DEBRIS-STRIKE` | Incident attribution — UNRESOLVED | The death is confirmed and the existing P disposition records one contribution within 475→479. The available source trail does not establish attribution to this specific incident. Preserve the existing disposition; do not transfer, subtract or reassign the death. This is not a third P-membership indeterminacy. |
| P1-EX-004 | `UA-KHA-IZIUM-2026-12-05-LANCET-STRIKE` | Civilian/non-combatant scope — PENDING | D=1; the available sources do not establish civilian or military status. Keep the death in D, assign no accepted contribution while unresolved, and preserve P=0 under the current decision record. Do not turn pending into an exclusion or accepted contribution. |

The first two are historical publication-membership questions. The third is an incident-identity/attribution question. The fourth is a current scope-adjudication question. They must not be merged into one generic unresolved bucket.

## 3. Additional materially qualified cases

| Issue ID | Subject | Current status | Required treatment |
|---|---|---|---|
| P1-EX-005 | `UA-DNE-DNIPRO-2026-11-03-MORNING-STRIKE` | D=2; initial P contribution=1; later P membership of the second death unresolved | Preserve the first contribution at 207→211. Do not assume the second death entered P merely because D later reached two. Do not claim a permanent P=609 exclusion from the aggregate-only later carry-forward. |
| P1-EX-006 | `UA-DON-KRAMATORSK-2026-10-08-TWO-BUSES-STRIKE` | Historical count discrepancy | The Oct. 11 public P cohort records 33; later source reconciliation establishes current D=30. The three-person discrepancy is not reassigned to Bilenke or another incident. Preserve historical P=33 and current D=30 as separate facts; no unsupported −3 public correction. |
| P1-EX-007 | Kharkiv city weekly aggregate, 19–25 Oct 2026 | Two deaths remain unallocated | One city death is matched to the 24 Oct Novobavarsky drone strike. The weekly aggregate's other two deaths have no recovered incident date, district, victim or attack attribution. Do not create two placeholder incidents, add them to D or P, or attribute them to the Epicenter attack. Reopen only on incident-specific or victim-level evidence. |
| P1-EX-008 | Sloviansk public addition, 517→518, as of 7 Dec | Unmatched public addition | The public +1 is described as a distinct Sloviansk death, but no matching canonical incident ID, exact site/strike or original official Telegram URL is available in the pinned evidence. Preserve the P component as unattributed/unallocated; do not invent an incident ID or add a fabricated incident to D. |
| P1-EX-009 | `UA-KHA-KHARKIV-2026-10-16-MARKET-STRIKE` | Historical P/D divergence | The preliminary three-death toll entered the historical public sequence; current D is two. No explicit −1 dashboard subtraction is evidenced. Preserve P=3 as published and D=2 as the later source-reconciled incident toll. |
| P1-EX-010 | Lozova market delayed-death revisions, 23–25 Oct | Source timestamp timezone unresolved | The stored Interfax and Ukrinform offsets appear inconsistent with Kyiv local time on their respective dates; article pages display clock times without explicit timezone. Preserve original source strings and stored values. Do not normalize offsets until the source timezone is established. |
| P1-EX-011 | Chornomorsk market REV-002, 11 Nov | Recorded-time evidence gap | The ledger records 14:06, while the recovered Suspilne chronology shows the three-death status by 14:29. An earlier official post may exist but has not been recovered. Preserve the stored value and source discrepancy; do not silently move the revision timestamp. |
| P1-EX-012 | Zaporizhia, 2 Dec Dniprovsky residential-building description | Editorial correction candidate; not an adjudication change | Primary reporting supports five deaths at the Dniprovsky residential building and one separate Oleksandrivsky death. The current description contains a stale contradictory sentence assigning the sixth citywide death to the building. Preserve the current canonical text during P1; a later separately approved editorial correction should state the five-plus-one split without changing the public total. |

These qualified cases are not all the same kind of uncertainty. In particular, a source-time gap does not make a death or incident uncertain; a historical P/D divergence does not authorize a P correction; and an unmatched public component does not authorize a new canonical incident identity.

## 4. Explicitly closed cases — retain history, do not reopen by default

The following earlier research leads are closed at their evidence boundaries and are not active unresolved migration rows:

- **DTEK driver Vitaliy Shcherbyna, 25 Oct:** distinct documented fatality; confirmed exclusion from the historical 148 baseline and additive 421→609 carry-forward. Keep the incident in D; do not add it to P without new publication evidence.
- **Kramatorsk FPV residential-building death, 9 Oct:** incident and death confirmed; historical-subtotal exclusion established in Stage 138.
- **Nikopol district, 23 Nov:** resolved into two separately sourced Nikopol-city fatal incidents; the regional two-death subtotal remains 401→403, not an extra addition.
- **Chernihiv shopping-centre death, 9 Dec:** resolved as a historical P exclusion in Stage 371; do not conflate with the two formal P-membership indeterminacies.
- **Kharkiv weekly aggregate's identified 24 Oct Novobavarsky death:** already represented once in the canonical ledger. Only the other two deaths remain unallocated in P1-EX-007.

A closed exclusion is not an unresolved inclusion. Preserve the closure record and its evidence; do not re-open it solely because its legacy effective date is null.

## 5. Gate impact and safe migration representation

The report distinguishes whether an issue is unresolved from whether it is impossible to preserve safely.

- The two historical P indeterminacies must be represented as explicit `indeterminate` publication-membership records, with their null legacy effective dates and reopening conditions.
- The Sviatoshynsky death must retain its existing incident record and P disposition while its incident attribution remains unresolved. No transfer or subtraction is permitted.
- Izium must remain a pending scope decision with no A contribution and P=0 under the current decision record.
- Historical P/D divergences must preserve both historical publication facts and current incident facts; neither is overwritten by arithmetic.
- Aggregate-only and unmatched P components must remain aggregate/unallocated/unattributed, with no fabricated incident or fatality-unit identities.
- Timestamp discrepancies must retain raw source expressions and precision; no timezone or date is guessed.
- Editorial correction candidates remain outside the migration and require a separate approval.

These are mandatory preservation constraints. They do not authorize a production migration, schema freeze, canonical scope adjudication or public correction. Where the approved target schema cannot represent one of these states without inference, that specific mapping is blocked and must remain unmigrated pending a reviewed schema solution. Otherwise the unresolved state may be carried explicitly without being resolved.

## 6. Read-only checks and acceptance status

Checks performed:
- Reviewed the 318-row status register as 249 initial-record rows plus 69 non-initial revision rows.
- Cross-checked the two formal P indeterminacies against the dedicated historical-membership evidence-limits note.
- Kept the Sviatoshynsky incident-attribution exception separate from P-membership indeterminacy.
- Kept Izium pending scope separate from historical P membership.
- Cross-checked the Dnipro second-death P limitation, Kramatorsk 33/30 divergence and the two timestamp issues against their row-level audit notes.
- Cross-checked the unmatched 517→518 P component against the historical P inventory.
- Recorded closed exclusions separately so they are not misreported as active unresolved cases.

Acceptance status:
- Narrative exception inventory: prepared; independent review pending.
- Machine-readable RPT-07 envelope acceptance: NOT_RUN; proposed report schema/runner remains a separate gate.
- Any issue whose target representation is not yet proven must remain blocked/unmigrated rather than assigned a default.
- No issue in this report is resolved by arithmetic or by changing an expected test outcome.

No canonical incident, source, revision, scope decision, effective date, P checkpoint, D/A/P value, validator, export, dashboard, chronology, Ladder or Black Square was changed.
