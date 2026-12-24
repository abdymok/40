# Migration partial-inclusion and P-allocation report — 22 December 2026

Status: prepared, read-only, independent review pending. This report records the nine-candidate P1 partial-inclusion allocation and its 421→609 carry-forward review. It does not change public-minimum membership or authorize migration.

## 1. Pinned inputs

All source/audit inputs are pinned at migration-contract source commit `813c45758ad3189427a41ec732064dcecc67ecba`.

| Input | Git blob ID |
|---|---|
| `PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv` | `0288defa4a46813052cd09ed23fa3895ce096d03` |
| `PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.csv` | `b33d61d63605ac97493eb2709c009177d267e82a` |
| `P-CHECKPOINT-INVENTORY-2026-12-21.csv` | `55565b5b35a4bff512d81cf16f630ebf3394e7d6` |
| `P-608-609-BRIDGE-2026-12-21.md` | `ed7f14401d3dec52fcad8a94b174b105190c17b5` |
| `P-608-609-INCIDENT-CROSSWALK-2026-12-21.csv` | `5ba303ec2994129b6a4e2e43b5c4dbe626e398ce` |

## 2. Nine-candidate allocation

The nine candidates contain 53 documented deaths (D). At the last incident-specific boundaries and after the 421→609 carry-forward review, 39 are included in P and 14 remain outside P. Eight incidents are partial-inclusion cases; Nova Vodolaha is fully included.

| Incident | Date | D | P included | Remainder outside P |
|---|---|---:|---:|---:|
| Kyiv, Solomiansky district shop strike | 8 Oct | 3 | 2 | 1 |
| Zaporizhia residential glide bombs | 10 Oct | 23 | 20 | 3 |
| Nova Vodolaha Central Park drone strike | 19 Oct | 6 | 6 | 0 |
| Lozova central market | 22 Oct | 5 | 2 | 3 |
| Zaporizhia missile strike | 22 Oct | 3 | 2 | 1 |
| Izium public-health institution | 29 Oct | 5 | 4 | 1 |
| Dnipro morning strike | 3 Nov | 2 | 1 | 1 |
| Kharkiv Saltivsky drone strike | 11 Nov | 2 | 1 | 1 |
| Chornomorsk market | 11 Nov | 4 | 1 | 3 |
| **Total** | | **53** | **39** | **14** |

The 14 outside-P deaths remain documented in D; they are not deleted, discounted or treated as absent from the incident ledger. Their exclusion is only from the public-minimum P allocation through the pinned P=609 checkpoint.

## 3. Nova Vodolaha full-inclusion correction

The older export allocation recorded one of six deaths as included and five as indeterminate. The later checkpoint review, using stages 38, 39, 98 and 100, establishes that all six deaths were represented by P=421: the corrected five-death toll was in the 141 subtotal and the sixth death was the explicit 142→143 increment. The current disposition is six included, zero remainder. The five earlier indeterminacies are not treated as exclusions.

This is a historical membership correction supported by the checkpoint bridge, not a new D addition.

## 4. 421→609 carry-forward test

The carry-forward audit re-reviewed all 88 additive transitions from P=421 through P=609:

- 88 additive rows sum exactly +188 (=609−421).
- Withdrawn 495→499 (+4), the 525→537 component subtotal (+12), and the 525→557 aggregate summary (+32) are excluded from the additive sum.
- The sole unmatched +1 at 517→518 is a separately described 7 December Sloviansk death, not one of the nine candidates.
- No candidate incident ID appears in any of the 88 additive transitions.
- Therefore no later named P increment is identified for the eight partial-inclusion remainders; the 14 deaths remain outside P through the P=609 checkpoint.

The Zaporizhia 22 October missile-strike candidate has a last incident-specific boundary of P=427 rather than 421; it is still absent from all later additive 421→609 transitions.

## 5. D/A/P boundary and limits

- D=53 across the nine candidate incidents; all 53 remain documented.
- P=39 included and 14 outside P through the pinned P=609 checkpoint.
- A is not calculated or inferred here.
- No candidate remainder is added to P because it appears in D or in a later source report.
- No public-minimum checkpoint is rewritten by this report.

This report is a bounded candidate allocation and carry-forward reconciliation. It does not resolve the separate two historical P-membership indeterminacies, approve the proposed v2 revision_kind map, authorize a new P checkpoint, complete the remaining migration reports, run a migration dry-run or certify production readiness. Independent review remains pending.


## 6. Later current-main P publication boundary

This report's nine-candidate allocation and carry-forward test are pinned through P=609 as of 20 Dec. Current main subsequently publishes P=610 through 20 Dec and P=616 through 21 Dec on the Method page (blob `aaac4a8a8269c93cb730f60e3a2184deff1b7ed4`) and chronology dashboard (blob `24f60d0031fa1c6bb9b1c5ba8393c8c10def19ec`).

The seven later published additions are Artur Avagyan (+1) and six deaths in four separate incidents on 21 Dec. The six-row P609→P616 crosswalk names five accepted incident identities; none is one of the nine candidate incident IDs in this report. The disputed third Sloviansk utility-worker death is explicitly excluded. Accordingly, the nine-candidate D=53 / P=39 / remainder=14 allocation is unchanged by the itemized additions.

The 21 Dec main-branch P inventory (blob `be635bd113f33b4ae7e4afb531ae60e9b518e506`) remains the 223-row predecessor through 608→609. The proposal branch's 22 Dec inventory (blob `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`) has 227 rows and adds 609→610 and 610→616 as `itemized_increment`; the six-row crosswalk blob is `b169e4ff3077fd411ce8324791512fb5eed7f7f1`. P609 remains the last fully crosswalked checkpoint before this extension. The P610/P616 cumulative anchors remain partially reconciled due earlier historical exceptions, and independent review is pending. A remains NOT_COMPUTED.


## 24 December current P boundary

The nine-case incident-specific crosswalk remains bounded by its evidence through P=609: D=53, P=39 and 14 outside the last supported incident-specific boundaries. Current P has since advanced to ≥640 through Dec. 23. The named additions from P609 to P640 do not include any of the nine candidate incident IDs. This does not resolve the earlier aggregate carry-forward composition or justify allocating the 14 deaths by arithmetic. The P=640 current checkpoint and four later transitions are documented in the 24 December source refresh report and the updated historical P report. A remains NOT_COMPUTED; the legacy A=53 is provenance only.
