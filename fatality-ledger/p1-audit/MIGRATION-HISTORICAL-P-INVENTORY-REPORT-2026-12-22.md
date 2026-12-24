# Migration historical P-inventory report — 22 December 2026

Status: prepared, read-only, independent review pending. This report inventories the recoverable public-minimum (P) checkpoints and transitions, distinguishes additive contributions from overlapping/withdrawn summaries, and records the unresolved composition. It does not change P or authorize migration.

## 1. Pinned inventory and verification

Source commit: `813c45758ad3189427a41ec732064dcecc67ecba`.

- P checkpoint inventory before the status correction: Git blob `55565b5b35a4bff512d81cf16f630ebf3394e7d6`.
- Refreshed P checkpoint inventory after the status correction: Git blob `ac63fdd3c33f2c423ca7ae81443459f2c70b29b9`.
- Inventory rows: 223 — 21 checkpoint anchors, 201 transition rows and one correction row.
- The inventory records checkpoint dates, as-of dates, from/to totals, increments, incident IDs, source status, reconciliation status, evidence references and notes.
- The P=609 endpoint is represented by the 608→609 transition and the separate 608→609 bridge; it is the provisional public minimum through 20 December 2026 and the latest checkpoint in this pinned historical inventory.

## 2. Recoverable checkpoint anchors

| Date | Published P checkpoint | Reconciliation status |
|---|---:|---|
| 11 Oct | ≈80 | Partially reconciled; selected-incident subtotal, not a national total |
| 28 Oct | 148 | Partially reconciled; historical working subtotal |
| 30 Oct | 168 | Partially reconciled; intermediate aggregate snapshot |
| 30 Oct | 169 | Partially reconciled; intermediate aggregate snapshot |
| 26 Nov | 421 | Partially reconciled |
| 26 Nov | 427 | Partially reconciled |
| 27 Nov | 435 | Partially reconciled |
| 28 Nov | 446 | Partially reconciled |
| 30 Nov | 453 | Reconciled anchor |
| 2 Dec | 484 | Partially reconciled; Stage 139 corrected the sequence |
| 3 Dec | 493 | Partially reconciled |
| 3 Dec | 495 | Partially reconciled |
| 4 Dec | 500 | Withdrawn; unsupported four-death morning Kyiv claim |
| 4 Dec | 502 | Withdrawn; pre-correction total |
| 5 Dec | 498 | Re-established after withdrawing the unsupported +4 |
| 5 Dec | 500 | Re-established after two Merefa deaths were reported and included |
| 5 Dec | 501 | Partially reconciled |
| 5 Dec | 507 | Partially reconciled |
| 5 Dec | 513 | Reconciled increment |
| 7 Dec | 517 | Partially reconciled |
| 8 Dec | 518 | Partially reconciled; opening baseline for the Ladder v1.0.3 review snapshot |

The two P=500 entries are not duplicates: the Dec. 4 provisional checkpoint was withdrawn; the Dec. 5 P=500 checkpoint was re-established after the two Merefa deaths were added to corrected P=498. P=502 is also withdrawn and must not be used as a valid baseline. P=609 is the latest checkpoint in this pinned historical inventory, represented by the 608→609 transition rather than a separate checkpoint_anchor row.

## 3. Inventory status after arithmetic reconciliation

The two overlapping summary rows have been corrected from `reconciled_increment` to `itemized_increment`:

- 525→537 (+12): component subtotal for Bucha +2, Velykooleksandrivska +3, Krasnopillia +2 and the initial minibus toll +5.
- 525→557 (+32): aggregate summary of the 525→537 component (+12) plus the separate 537→557 municipal-bus increment (+20).

Neither summary row is an additional increment to be summed on top of its component transitions. The 495→499 (+4) provisional checkpoint remains withdrawn.

The refreshed inventory's reconciliation-status counts are:

| Status | Rows |
|---|---:|
| partially_reconciled | 22 |
| withdrawn | 3 |
| reconciled_increment | 182 |
| itemized_increment | 9 |
| reconciled_temporary_inclusion_or_removal | 2 |
| reconciled_historical_inclusion | 1 |
| retrospective_increment | 1 |
| reconciled_anchor | 1 |
| reconciled_correction | 1 |
| unmatched_public_addition | 1 |
| **Total** | **223** |

## 4. The 421→609 carry-forward

There are 91 transition rows in the inventory from P=421 through P=609. After classifying the non-additive rows correctly:

- 88 additive transitions sum exactly +188 (=609−421).
- The 88 comprise 86 ordinary `reconciled_increment` rows, one `retrospective_increment`, and one `unmatched_public_addition`.
- 87 of the 88 additive rows have incident IDs.
- The sole unmatched row is 517→518 (+1), described as a separate 7 December Sloviansk death. It remains without a canonical incident ID; no ID is inferred.
- The three non-additive/invalid rows are 495→499 (+4) withdrawn, 525→537 (+12) itemized component subtotal, and 525→557 (+32) itemized aggregate summary.

The 608→609 transition is one additional Berislav death: event/death date 20 December, official report on 21 December at 11:26 Kyiv time. The separate bridge maps it to `UA-KHE-BERISLAV-2026-12-20-DRONE-MAN-KILLED`. The public minimum in this historical inventory is therefore ≥609 through 20 December.

The 598→608 transition is an aggregate +10 across eight incident records through 19 December. The source supports the aggregate total and incident set, but not a reliable sequence within the ten; no intra-checkpoint order is inferred.

## 5. Unresolved composition and historical corrections

- Twenty-two inventory rows remain partially reconciled. These include approximate/aggregate historical anchors and checkpoints whose full composition cannot be recovered from the available public evidence.
- Three historical rows are withdrawn; they remain visible as historical audit artifacts but are not valid additive baselines.
- Two temporary inclusion/removal rows and one retrospective increment are retained with their specific status; they are not silently converted into ordinary additive increments.
- One unmatched public addition remains at 517→518 (+1), described as a distinct Sloviansk death but without a canonical incident ID.
- The two P-membership indeterminacies remain unresolved: the 8 October Kyiv morning death and the 12 November Bilenke death. Neither is forced into included or excluded.
- The Oct. 14–16 historical subtotal anomalies and the correction from provisional P=502 to corrected P=498 remain documented; no balancing adjustment is applied.

## 6. Reproducibility check and limits

A new unit test, `tests/test_p1_v2_migration_p_checkpoint_inventory.py`, asserts:
- the 223-row inventory shape and status counts;
- 91 transitions in the 421→609 interval;
- exactly 88 additive rows summing to +188;
- explicit non-additive treatment of 495→499, 525→537 and 525→557;
- the unmatched 517→518 row;
- no overlap between the nine partial-inclusion candidates and the additive 421→609 incident IDs;
- the 598→608 and 608→609 late bridges.

No sum is taken across overlapping summaries, withdrawn checkpoints, temporary inclusion/removal or retrospective rows. The inventory is not a complete composition of all historical public-minimum deaths; the partially reconciled rows and two P indeterminacies remain explicit. D and A are not inferred from P. This report does not change any public checkpoint or canonical record, complete the remaining migration reports, execute a migration dry-run or certify production readiness.


## 9. Later current-main publication beyond this inventory cutoff

The 223-row P inventory in this report ends at the 608→609 transition through 20 December. It is the last fully crosswalked structured checkpoint in the pinned migration audit; it is not the current published page total.

At current-main commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`:
- `method/index.html` (blob `aaac4a8a8269c93cb730f60e3a2184deff1b7ed4`) publishes P=610 through 20 Dec and P=616 through 21 Dec.
- `articles/critical-infrastructure-damage.html` (blob `24f60d0031fa1c6bb9b1c5ba8393c8c10def19ec`) displays ≥616.
- The current-main P inventory (blob `be635bd113f33b4ae7e4afb531ae60e9b518e506`) remains 223 rows and still ends at 608→609; it contains no 609→610 or 610→616 transition rows.

The later page publication describes seven additions: Artur Avagyan (+1), whose incident is dated 20 Dec and death was reported on 21 Dec, plus six deaths in four separate incidents on 21 Dec. The disputed third Sloviansk utility-worker death is expressly excluded. The page claim is now supported by a separate six-row migration-audit crosswalk: five accepted incident components totaling +7 deaths, plus one explicit excluded disputed Sloviansk third-death claim. The separate 22 Dec extension inventory contains 227 rows (23 anchors, 203 transitions and one correction) and adds P610 and P616. The original 223-row predecessor inventory remains frozen and unchanged. RPT-09 can reconcile the 609→610→616 increment; the cumulative historical P composition remains partially reconciled for earlier reasons.


## 10. Proposal-branch extension references

- Extended inventory: `P-CHECKPOINT-INVENTORY-2026-12-22.csv`, blob `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`.
- Incremental crosswalk: `P-609-616-CROSSWALK-2026-12-22.csv`, blob `b169e4ff3077fd411ce8324791512fb5eed7f7f1` (Yashnohirka event time is kept out of the death_time field).
- The predecessor 21 Dec inventory and all of its historical row dispositions remain intact. The new extension adds two published checkpoint anchors (≥610 through 20 Dec and ≥616 through 21 Dec) and two transitions (+1, +6).


## 24 December current-main P extension

The 22 December report's P=616 endpoint is superseded by the later public minimum ≥640 through Dec. 23. The following four transitions extend the already reconciled P609→P616 bridge:

| Transition | Increment | Evidence |
|---|---:|---|
| 616→624 through Dec. 22 | +8 | Stage 394 |
| 624→626 through Dec. 22 | +2 | Stage 395 |
| 626→634 through Dec. 23 | +8 | Stage 396 |
| 634→640 through Dec. 23 | +6 | Stage 398 |

Stage 396's four-death preliminary Podilsky toll is revised to five in Stage 398, accounting for one of the +6. The four new transitions are itemized in `P1-P-CHECKPOINT-SUPPLEMENT-616-640-2026-12-24.csv`; the exact source snapshot and current D/P are in `MIGRATION-SOURCE-REFRESH-REPORT-2026-12-24.md`. Publication timestamps not stated in the source stages remain unknown. The cumulative P composition remains partially reconciled; P=640 is the actual published minimum, not a total inferred from D.
