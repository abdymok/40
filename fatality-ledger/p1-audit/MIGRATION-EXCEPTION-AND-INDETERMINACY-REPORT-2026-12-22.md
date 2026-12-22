# Migration exception and indeterminacy report — 22 December 2026

Status: prepared, read-only, independent review pending. This report preserves bounded unresolved cases and historical anomalies without converting uncertainty into inclusion, exclusion, a new incident ID or an arithmetic correction.

## 1. Pinned evidence

All source/audit inputs are pinned at migration-contract source commit `813c45758ad3189427a41ec732064dcecc67ecba`, except the P checkpoint inventory, whose refreshed blob is pinned below.

| Evidence | Git blob ID |
|---|---|
| `P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md` | `3bd0e0325ac5129767697ca6596a4486cbb0eb60` |
| `IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv` | `27f39a7eb88656454773fbe82d18644c44d316ed` |
| `INITIAL-RECORD-CROSSWALK-2026-12-21.csv` | `5aafebea5f9df1047b46b7c59736753132f05e53` |
| `P-CHECKPOINT-INVENTORY-2026-12-21.csv` (refreshed) | `ac63fdd3c33f2c423ca7ae81443459f2c70b29b9` |
| `P-HISTORICAL-SUBTOTAL-ANOMALIES-OCT14-OCT16-2026-12-21.md` | `10d21a3b538f36ee681f063c37837de6473e43b1` |
| `P-OCT14-OCT16-CARRYFORWARD-TO-427-2026-12-21.md` | `99ca78be94798712f7fcc0c3008a564e97c5c1d3` |
| `P-OCT14-OCT16-CARRYFORWARD-TO-427-2026-12-21.csv` | `1743932f890d707653f15c72ef2fe64a512f03b7` |

## 2. Two P-membership indeterminacies

The 318-row review register contains exactly two `INDETERMINATE` P dispositions. Both deaths are documented in D; only their membership in a contemporaneous aggregate public subtotal is unknown. Both retain null `ledger_effective_at`.

| Incident | D | What is unresolved | Reopening evidence |
|---|---:|---|---|
| `UA-KYI-KYIV-2026-10-08-MORNING-ATTACK-UNALLOCATED` | 1 | Whether the distinct morning death was included in the rounded Oct. 11 ≈80 selected subtotal; no unrounded composition or victim-level attribution recovered | Unrounded Oct. 11 subtotal composition, original itemized snapshot, or contemporaneous victim-level attribution |
| `UA-DON-BILENKE-2026-11-12-ATTACK` | 1 | Whether Bilenke was separately included, subsumed or absent from the public 288→292 Kramatorsk increment | Victim-level identification, explicit official reconciliation of Kramatorsk/Bilenke totals, or unrounded Nov. 12 subtotal |

Neither case is treated as excluded. Neither is added to P by arithmetic. The 421→609 carry-forward does not resolve either earlier membership question.

## 3. Separate incident-attribution exception

`UA-KYI-KYIV-SVIATOSHYNSKY-2026-12-02-RESIDENTIAL-DEBRIS-STRIKE` records one confirmed death, but source review cannot establish that the hospital death belongs to this specific incident. Kyiv authorities initially reported and retracted a district fatality; the later hospital death is confirmed, but contemporaneous reports do not unambiguously assign its site. The row's P disposition remains as recorded within 475→479; do not transfer or subtract the death during P1. This is an incident-attribution uncertainty, not one of the two P-membership indeterminacies.

## 4. Unmatched public addition

The P inventory retains one `unmatched_public_addition`: 517→518 (+1), as of 7 December. Interfax-Ukraine and Novosti Donbas report one resident killed in Sloviansk. The source supports a city-level D=1 candidate, but no exact strike/site or canonical incident identity has been established. The inventory's `incident_ids` field remains empty. Do not invent an `incident_id` or attach the death to an existing incident.

## 5. Zero-count placeholder

The initial-record crosswalk contains one special placeholder:
- `UA-SUM-KRASNOPILLIA-2026-12-10-CIVILIAN-CAR-DRONE-STRIKE`
- Initial `documented_deaths=0`; no confirmed death count was reported in the source.
- Status: `SPECIAL_PLACEHOLDER; NOT A CONFIRMED FATALITY`.
- `ledger_effective_at` remains null.

The zero is not a finding that nobody was killed; it records that no death had yet been confirmed and entered. It is not a fatality and must not be included in D or P unless qualifying evidence confirms a toll.

## 6. Historical P subtotal anomalies and withdrawn checkpoints

Two separate one-death historical overstatements entered the published P lineage before the Oct. 28 ≈148 baseline:

- **Oct. 14, 82→92:** published subtotal +10 versus nine distinct incident-supported additions; net +1 discrepancy at ≈92.
- **Oct. 16, 95→98:** published subtotal +3 for the Kharkiv market strike, while the final incident record documents D=2; no -1 subtraction appears.

The two discrepancies were carried into the ≈148 baseline and through the surviving 148→421 and 421→427 bridges without a recorded subtraction. They remain historical P-versus-D differences, not permission to reduce current P by two. The 121→123 +2 scope change is separately attributed to the first two Zaporizhia private-house deaths; the third is excluded. Chabany temporary inclusion/removal and later historical re-inclusion remain separate P-only events.

The checkpoint inventory also preserves the withdrawn Dec. 4 P=500 (+4 unsupported morning Kyiv claim) and P=502 pre-correction checkpoint. The corrected P=498 and Dec. 5 re-established P=500 remain distinct. Withdrawn entries remain visible as audit history, not valid additive baselines.

## 7. Bounded unresolved composition

The refreshed P checkpoint inventory has 22 `partially_reconciled` rows, two formal P-membership indeterminacies, one unmatched public addition, and the separate Sviatoshynsky incident-attribution exception. Historical aggregate/rounded anchors are not converted into a fabricated incident roster. The P=609 checkpoint is supported through 20 December; no later P inclusion is inferred from the current D total.

## 8. Decision boundary

- Preserve both P indeterminacies as indeterminate; keep null effective dates.
- Preserve the Sviatoshynsky attribution exception without transferring the death.
- Preserve the unmatched 517→518 public addition without inventing an incident ID.
- Preserve the Krasnopillia zero placeholder as not a confirmed fatality.
- Preserve historical P overstatements, withdrawals, scope changes and corrections as separate history.
- Do not balance D, A and P or change a public checkpoint by arithmetic.
- No canonical incident, revision, P checkpoint, D/A/P value or public output was changed.

This report does not complete the remaining migration reports, approve proposed revision kinds, authorize migration, or certify production readiness. Independent review remains pending.
