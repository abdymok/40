# Stage 353 recovery addendum — November 2–9 dashboard transitions

Date: 8 December 2026  
Repository: `abdymok/40`  
Working branch: `fatality-chronology-crosswalk-2026-12-08`  
Pull request: #196 (draft, not deployed)

## Recovery result

The missing early transition block has been reconstructed from the chronology commit history, the dashboard values at each commit, the canonical `incidents.json` revision history, and the subsequent Stage 354 Vyshhorod resolution.

The original Stage 353 checkpoint reported 24 positive dashboard updates, a cumulative increase of 98, and 43 incident-allocation references. Those 24 positive updates are now identified, including the three previously missing commits:

| Commit | UTC date | Dashboard change | Recovered allocation |
|---|---|---:|---|
| `22dfd0cd7666e58cbc4b99ca945471454e5cbf35` | 4 Nov. 22:25:05 | 221→222 (+1) | Kramatorsk, Nov. 3 FPV-strike death |
| `d8402f839c3ab024db8f7c292d03352b6c36b1a6` | 7 Nov. 08:00:14 | 254→255 (+1) | Brovary district, Nov. 6 overnight attack |
| `6980855e0cbabf574ad8e0333961f374c510962c` | 8 Nov. 23:00:33 | 263→267 (+4) | Dnipro suburb (+1), Nikopol district (+1), Komyshuvakha recovery update (+2) |

The three changes total +6 and close the previously reported arithmetic gap. The November 5 +6 transition is allocated to five October 30–31 incidents, not treated as six deaths from one event.

## Vyshhorod correction and revised row count

The full commit history contains one additional dashboard change that the earlier 139-row count omitted:

1. Commit `f4549c3de7dcbb044610be7b9a97b3c694628f36` temporarily changed 270→271 on Nov. 9.
2. Commit `757ced8799221a747b0d1fece73ae7d384bbb6ca` reversed that change later on Nov. 9, returning 271→270.
3. The canonical Vyshhorod revision has `ledger_effective_at: 2026-11-10`. Its valid +1 contribution is recorded in Stage 354 on Nov. 10, not as a Nov. 9 addition.

Both Nov. 9 dashboard events are retained as separate historical rows. The temporary +1 is marked superseded, and the -1 withdrawal is included. This preserves continuity into Stage 354, whose first transition starts at 270.

Consequently, the complete early block contains 25 actual dashboard changes: 24 positive updates totalling +98 and one reversal of -1. Its net change is +97, from 173 to 270. The earlier 139-row count is superseded because it omitted the reversal.

## Reconciliation totals

- Early block: 25 rows, 24 positive changes, one reversal, net +97.
- Historical positive updates: +98 across 43 incident-allocation references. The Vyshhorod reference is superseded in the Nov. 9 snapshot and validly included on Nov. 10 in Stage 354.
- Canonical incident revisions effective Nov. 2–9: 47 revision records, net +97.
- Later preserved blocks: 115 rows, net +251. Original Stage 354–357 and Stage 359–363 files are unchanged.
- Consolidated crosswalk: 140 rows, 6 downward corrections totalling -10, net +348, from 173 to 521.
- Dashboard-value continuity: every row's old value equals the preceding row's new value.
- Each row's signed change equals new value minus old value.

The consolidated file normalizes the legacy Stage 354 schema. Rows 1–11 in that source file have no `ledger_effective_date` column and inherit the snapshot date. Rows 12–15 already contain the effective-date field despite the older header. The original stage files are not modified.

## Files created

- `STAGE-353-NOV02-09-TRANSITIONS.csv` — 25 recovered early dashboard changes.
- `fatality-dashboard-transition-crosswalk-2026-12-08.csv` — consolidated 140-row crosswalk.

No changes were made to `main`, the public chronology, the live map, or the original incident history. No merge, rebase, force-push, or deployment was performed.
