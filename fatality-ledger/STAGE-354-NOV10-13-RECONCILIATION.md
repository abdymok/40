# Stage 354 — November 10–13 dashboard transition reconciliation

Date: 8 December 2026
Repository: `abdymok/40`
Working branch: `fatality-chronology-crosswalk-2026-12-08`
Pull request: #196 (draft, not deployed)

## Result

The next block after the completed Nov. 2–9 reconciliation is now matched through the dashboard update published early on 13 Nov. Eleven dashboard-value transitions are linked to 22 dated incident-revision increments. The ledger date-group sum for 10–12 Nov. is also 22.

This block is reconciled. No change was made to incident counts or to `incidents.json`.

See the companion file `STAGE-354-NOV10-13-TRANSITIONS.csv` for the machine-readable transition rows.

## Transition-to-incident crosswalk

| Dashboard commit (UTC) | Display change | Allocation |
|---|---:|---|
| `6690fb36` · 10 Nov 06:07 | 270→273 (+3) | Kramatorsk, 9 Nov. (+2) and Sloviansk, 9 Nov. (+1) |
| `1ad34cdf` · 10 Nov 07:40 | 273→274 (+1) | Vyshhorod district, 9 Nov. (+1). See date resolution below |
| `9aa80888` · 10 Nov 09:22 | 274→276 (+2) | Ladyzhyn, 9–10 Nov. (+2) |
| `ee224ade` · 11 Nov 07:58 | 276→278 (+2) | Kramatorsk, 10 Nov. (+1) and Sloviansk, 10 Nov. (+1) |
| `93208583` · 11 Nov 08:47 | 278→282 (+4) | Dnipro attack cluster (+3) and Marganets community (+1) |
| `9a8a5b44` · 11 Nov 11:17 | 282→283 (+1) | Chornomorsk market: first death only, one of four |
| `26a44c42` · 11 Nov 13:58 | 283→284 (+1) | Second Kharkiv Saltivsky death, revision 1→2 |
| `e62a6481` · 11 Nov 15:55 | 284→285 (+1) | Initial Yahotyn strike, one civilian |
| `d8a60bba` · 12 Nov 08:07 | 285→286 (+1) | Solomiansky district residential strike, Kyiv |
| `429df0ca` · 12 Nov 09:48 | 286→288 (+2) | Two rescuers killed in the repeat Yahotyn strike |
| `b5db2fb1` · 13 Nov 00:37 | 288→292 (+4) | Kramatorsk attacks of 12 Nov. (+4). Dashboard commit is on 13 Nov.; displayed cutoff is through 12 Nov. |

The signed dashboard changes total +22. The matching dated revision increments are:

- 10 Nov.: +6 (three Donetsk deaths, one Vyshhorod death, two Ladyzhyn deaths).
- 11 Nov.: +11 (two Donetsk deaths, four Dnipropetrovsk-region deaths, one Chornomorsk death, one second Kharkiv death, one initial Yahotyn death and two Yahotyn rescuers).
- 12 Nov.: +5 (one Solomiansky death and four Kramatorsk deaths).

The four-death Kramatorsk update was published in the dashboard on 13 Nov. at 00:37:54Z, with the public cutoff stated as through 12 Nov. The ledger's 12 Nov. effective date is therefore consistent with the snapshot date, not the Git commit's calendar date.

## Vyshhorod date discrepancy — resolved

The incident is `UA-KYI-VYSHHOROD-DISTRICT-2026-11-09-RESIDENTIAL`, revision `UA-KYI-VYSHHOROD-DISTRICT-2026-11-09-RESIDENTIAL-REV-001`, with `ledger_effective_at: 2026-11-10`.

The full commit sequence explains the apparent 9/10 Nov. conflict:

1. `f4549c3de7dcbb044610be7b9a97b3c694628f36` (9 Nov. 12:32:34Z) temporarily changes 270→271 and labels the minimum through 9 Nov.
2. `757ced8799221a747b0d1fece73ae7d384bbb6ca` (9 Nov. 22:54:57Z) resets the displayed minimum 271→270 while preparing the 10 Nov. handoff. This supersedes the earlier one-death display change.
3. `6690fb36a01362bc854e699f330b5bec0f7d3ff8` (10 Nov. 06:07:09Z) changes 270→273 for the three Donetsk-region deaths.
4. `1ad34cdf25906ea6cc1c99c2d6720e55fcf69adc` (10 Nov. 07:40:31Z) changes 273→274 and explicitly adds the one death in Vyshhorod district.

Disposition: the Nov. 9 dashboard increment was provisional and reversed before the Nov. 10 handoff. The final public-minimum inclusion is Nov. 10. The ledger effective date is supported. Do not count the superseded Nov. 9 +1 a second time.

## Partial and non-additive cases retained

- Chornomorsk market: only the first death (+1) is included. The later 1→3 and 3→4 revisions have null effective dates and remain outside the public contribution. This is the known partial case, not a full four-death allocation.
- Kharkiv Saltivsky: the dashboard increment is the second death (1→2). The initial death was already in the preceding subtotal.
- Yahotyn: the initial civilian death (+1) and the two rescuers killed in the later repeat strike (+2) are separate incidents and separate allocations. The two rescuers were reflected in the Nov. 12 update, which states 287 through Nov. 11 and 288 through Nov. 12.
- Kramatorsk, 12 Nov.: four deaths are allocated once to the 288→292 update. Do not also count the Bilenke death from the same regional daily reporting window. The Bilenke record remains indeterminate with null effective date under Stage 328.

## Validation and limits

The exact incident and revision IDs were checked against the 243-record `incidents.json` in the working branch. The dated revision increments for 10–12 Nov. sum to 22, matching the 11 dashboard transitions in this block.

This is a block-level reconciliation only. It does not validate the remaining Nov. 14–Dec. 8 transitions, nor does it replace the full 139-row generated transition candidate file reported in the interrupted session.

No change was made to `main`, the live chronology, or the original October history. PR #196 remains a draft.
