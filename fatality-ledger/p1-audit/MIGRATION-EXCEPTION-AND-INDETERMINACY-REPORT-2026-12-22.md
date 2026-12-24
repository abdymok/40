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

The refreshed P checkpoint inventory has 22 `partially_reconciled` rows, two formal P-membership indeterminacies, one unmatched public addition, and the separate Sviatoshynsky incident-attribution exception. Historical aggregate/rounded anchors are not converted into a fabricated incident roster. P=609 through 20 December remains the last fully crosswalked structured checkpoint. The current-main Method page and chronology dashboard subsequently publish P=610 through 20 December and P=616 through 21 December; the +7 consists of Artur Avagyan and six deaths in four incidents, with the disputed third Sloviansk utility worker excluded. The current P inventory has no 609→610 or 610→616 rows, so the published P=616 claim is partially reconciled pending a row-level crosswalk. It is not inferred from D alone.

## 8. Decision boundary

- Preserve both P indeterminacies as indeterminate; keep null effective dates.
- Preserve the Sviatoshynsky attribution exception without transferring the death.
- Preserve the unmatched 517→518 public addition without inventing an incident ID.
- Preserve the Krasnopillia zero placeholder as not a confirmed fatality.
- Preserve historical P overstatements, withdrawals, scope changes and corrections as separate history.
- Do not balance D, A and P or change a public checkpoint by arithmetic.
- No canonical incident, revision, P checkpoint, D/A/P value or public output was changed.

This report does not complete the remaining migration reports, approve proposed revision kinds, authorize migration, or certify production readiness. Independent review remains pending.


## 9. Complete exception index for migration mapping

The following index consolidates the mandatory cases in sections 2–3, the unmatched addition in section 4, the historical discrepancies in section 6 and the additional qualified cases found in the row-level review. The issue IDs are report-local references, not new canonical incident IDs.

| Issue ID | Subject | Category | Current disposition and required treatment |
|---|---|---|---|
| P1-EX-001 | `UA-KYI-KYIV-2026-10-08-MORNING-ATTACK-UNALLOCATED` | Historical P membership | INDETERMINATE. Preserve null legacy effective date; do not infer inclusion or exclusion. |
| P1-EX-002 | `UA-DON-BILENKE-2026-11-12-ATTACK` | Historical P membership | INDETERMINATE. Preserve null legacy effective date; do not infer inclusion or exclusion. |
| P1-EX-003 | `UA-KYI-KYIV-SVIATOSHYNSKY-2026-12-02-RESIDENTIAL-DEBRIS-STRIKE` | Incident attribution | Death confirmed; incident attribution unresolved. Preserve current P disposition; do not transfer or subtract. Not a third P-membership indeterminacy. |
| P1-EX-004 | `UA-KHA-IZIUM-2026-12-05-LANCET-STRIKE` | Civilian/non-combatant scope | D=1; civilian/military status unresolved. Keep in D; current A and P contributions remain zero/pending. Do not convert pending to accepted or excluded. |
| P1-EX-005 | `UA-DNE-DNIPRO-2026-11-03-MORNING-STRIKE` | Partial P attribution | D=2; one death is matched at 207→211. Later P inclusion of the second death is unresolved. Preserve the first contribution; do not assume the second entered P or claim a permanent exclusion through 609 from aggregate-only carry-forward. |
| P1-EX-006 | `UA-DON-KRAMATORSK-2026-10-08-TWO-BUSES-STRIKE` | Historical count discrepancy | Historical P=33; current D=30. Preserve both values; the three-person discrepancy is not reassigned to Bilenke or another incident and no unsupported −3 P correction is made. |
| P1-EX-007 | Kharkiv city weekly aggregate, 19–25 Oct | Unallocated source aggregate | One death is matched to the 24 Oct Novobavarsky strike; two others remain unallocated. Do not create placeholder incidents, add them to D/P or attribute them to the Epicenter attack. |
| P1-EX-008 | Sloviansk 517→518 public addition | Unmatched public component | Preserve the +1 public component as unattributed/unallocated. No canonical incident ID, exact strike/site or original official Telegram URL is established; do not invent an incident ID. This historical 517→518 addition is distinct from the two newly published Sloviansk utility-worker deaths included in the later P=616 page claim. |
| P1-EX-009 | `UA-KHA-KHARKIV-2026-10-16-MARKET-STRIKE` | Historical P/D divergence | Preliminary three-death toll entered P; current D=2; no −1 dashboard subtraction is evidenced. Preserve P=3 and D=2 separately. |
| P1-EX-010 | Lozova market REV-002 and REV-004 | Source timestamp timezone | Stored +02 (23 Oct) and +03 (25 Oct) offsets appear inconsistent with Kyiv's 2026 daylight-saving transition. Preserve raw source strings and stored values; do not normalize until source timezone is established. |
| P1-EX-011 | Chornomorsk market REV-002 | Ledger/source timestamp conflict | Ledger recorded_at 14:06; Suspilne page published 14:12 and chronology shows the three-death state by 14:29. Earlier official post not recovered. Preserve all three values; do not move recorded_at. |
| P1-EX-012 | Zaporizhia Dniprovsky residential description, 2 Dec | Editorial correction candidate | Primary reporting supports five deaths at the residential building and one separate Oleksandrivsky death. Preserve the current canonical text during P1; any later five-plus-one editorial correction requires separate approval and must not change the public total. |

P1-EX-001 through P1-EX-003 are the three mandatory historical/attribution exceptions; P1-EX-004 is the separate pending-scope case. P1-EX-005 is an additional partial P attribution question, not a third formal historical-membership indeterminacy. P1-EX-006 and P1-EX-009 are historical P/D divergences, not current count corrections. P1-EX-010 and P1-EX-011 are timestamp integrity exceptions, not count changes. P1-EX-007 is an external aggregate that remains outside the canonical incident ledger. P1-EX-008 is a public-minimum component without a canonical incident identity.

## 10. Closed research leads retained as history

These are not active unresolved issues at the pinned cutoff. Their closure evidence remains part of the audit trail:

- **DTEK driver Vitaliy Shcherbyna, 25 Oct:** distinct documented fatality; confirmed exclusion from the historical 148 baseline and additive 421→609 carry-forward. Keep in D; do not add to P without new publication evidence.
- **Kramatorsk FPV residential-building death, 9 Oct:** incident and death confirmed; historical-subtotal exclusion established in Stage 138.
- **Nikopol district, 23 Nov:** resolved into two separately sourced Nikopol-city incidents; the regional subtotal remains 401→403, not an extra addition.
- **Chernihiv shopping-centre death, 9 Dec:** resolved as a historical P exclusion in Stage 371; not a third P-membership indeterminacy.
- **Kharkiv weekly aggregate, 19–25 Oct:** the identified 24 Oct Novobavarsky death is already represented once in the canonical ledger. Only the other two deaths remain unallocated in P1-EX-007.

A closed exclusion is not an unresolved inclusion. A null legacy effective date can be an established historical exclusion, a superseded toll, a date correction, a placeholder, or a genuine indeterminacy. Preserve the row-level disposition; do not infer status from null alone.

## 11. Migration gate interpretation

Every issue above has an explicit preservation rule. The issue is not silently resolved by arithmetic or by changing an expected test outcome. A case may be carried as unresolved only if the target representation can preserve its exact subject, status, evidence and limitation. If the proposed target schema cannot represent one of these states without inference, that specific mapping remains blocked/unmigrated pending a reviewed schema solution.

The 318-row review register has 249 initial-record rows and 69 non-initial revision rows. Its 249 initial rows have source-content review recorded; one Sviatoshynsky attribution flag remains unresolved. This does not mean all underlying source documents have been exhaustively re-authenticated, and it does not certify A. The ten delayed-death revision rows and the Zimin initial-record example are handled separately in RPT-08. The nine pre-existing typed event-date revisions remain a separate crosswalk, not part of the 318 implicit-revision population.

No canonical incident, revision, source, effective date, scope decision, public checkpoint, D/A/P value, validator, export, dashboard, chronology, Ladder or Black Square was changed by this report.


## 12. Current-main P publication boundary

The current Method page (blob `aaac4a8a8269c93cb730f60e3a2184deff1b7ed4`) and chronology dashboard (blob `24f60d0031fa1c6bb9b1c5ba8393c8c10def19ec`) publish P=616 through 21 Dec. The 21 Dec main-branch P inventory (blob `be635bd113f33b4ae7e4afb531ae60e9b518e506`) remains the 223-row predecessor through 608→609. The proposal branch adds a 227-row 22 Dec inventory (blob `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`) and a six-row 609→616 crosswalk (blob `b169e4ff3077fd411ce8324791512fb5eed7f7f1`): the 609→610 and 610→616 increments are itemized and sum +7. P=609 remains the last fully crosswalked checkpoint before this extension; P610/P616 cumulative anchors remain partially reconciled because earlier historical P-membership issues persist, and independent review is pending. The six Dec. 21 deaths and Artur Avagyan are separate from the historical unmatched Sloviansk 517→518 component and do not resolve the older P-membership indeterminacies or the Dnipro second-death question.


## 24 December current-main exception delta

Current scope-unresolved records total D=8 across three incidents: Dec. 5 Izium (1), Dec. 22 Bohdanivka (1), and the Dec. 22 Zaporizhia evening aggregate (6). One identified civilian woman is counted once within the casualty set; five remaining aggregate deaths are unresolved at victim level. The two historical P-membership indeterminacies (Kyiv morning, 8 Oct; Bilenke, 12 Nov) remain separate. The Dec. 22 Kyiv ballistic records were revised from unresolved to civilian under SOP §101 and are included in Stage 395's P=624→626 change; they are not the October Kyiv P indeterminacy. The Dec. 7 Sloviansk check record is retained in D but its original official post was not recovered; its two media sources cite the same regional-administration source, and it is not added to P. Do not treat legacy scope labels as approved v2 A allocations.
