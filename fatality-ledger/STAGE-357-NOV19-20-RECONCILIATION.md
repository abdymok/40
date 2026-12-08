# Stage 357 — November 19–20 dashboard transition reconciliation

Date: 8 December 2026
Repository: `abdymok/40`
Working branch: `fatality-chronology-crosswalk-2026-12-08`
Pull request: #196 (draft, not deployed)

## Result

The 19–20 Nov. block is reconciled. Seven dashboard-value transitions move the minimum from at least 360 to at least 372, a net increase of 12. The ledger increments are +3 on 19 Nov. and +9 on 20 Nov., also totalling 12.

See `STAGE-357-NOV19-20-TRANSITIONS.csv`.

## Transition crosswalk

| Commit (UTC) | Display change | Allocation |
|---|---:|---|
| `76a73080` · 19 Nov. 11:36:17Z | ≥360→≥361 (+1) | Horenychi private-house drone strike (+1) |
| `10f31d30` · 19 Nov. 14:43:34Z | ≥361→≥362 (+1) | Kyiv Podilsky district drone attack (+1) |
| `eac91c87` · 19 Nov. 22:48:55Z | ≥362→≥363 (+1) | One unidentified death in Chernihiv region from the overnight 18–19 Nov. attacks |
| `639e4d52` · 20 Nov. 05:34:06Z | ≥363→≥366 (+3) | Initial toll in the 20 Nov. Kyiv ballistic attack |
| `ecfc144c` · 20 Nov. 07:33:39Z | ≥366→≥368 (+2) | Lviv Sknyliv railway-station strike (+2) |
| `0354068b` · 20 Nov. 08:41:45Z | ≥368→≥371 (+3) | Kyiv ballistic attack revised from three to six deaths |
| `0b0dd5ae` · 20 Nov. 22:49:04Z | ≥371→≥372 (+1) | Seventh death in the same Kyiv ballistic attack; published in the Nov. 21 update, cutoff through Nov. 20 |

## Exact revision allocation

- Horenychi: `UA-KYI-HORENYCHI-2026-11-19-DRONE-HOUSE-REV-001` (+1)
- Kyiv Podilsky: `UA-KYI-KYIV-PODILSKY-2026-11-19-DRONE-REV-001` (+1)
- Chernihiv region overnight attack: `UA-CHN-CHERNIHIV-REGION-2026-11-19-ENERGY-ATTACK-REV-001` (+1)
- Kyiv ballistic attack:
  - `UA-KYI-KYIV-2026-11-20-BALLISTIC-ATTACK-REV-001`: null→3 (+3)
  - `UA-KYI-KYIV-2026-11-20-BALLISTIC-ATTACK-REV-002`: 3→6 (+3)
  - `UA-KYI-KYIV-2026-11-20-BALLISTIC-ATTACK-REV-003`: 6→7 (+1)
- Lviv Sknyliv railway station: `UA-LVI-LVIV-SKNYLIV-2026-11-20-RAILWAY-STATION-REV-001` (+2)

## Important accounting treatment

The Kyiv ballistic attack is one incident with a final toll of seven. The first report recorded three deaths. Prime Minister Serhiy Koretsky's 10:32 update raised the toll from three to six, and Mayor Vitali Klitschko's 14:44 update raised it from six to seven. These are sequential revisions of the same incident. The dashboard increments +3, +3 and +1 correspond to the revision increments, not three separate incidents.

The Lviv railway-station strike is a separate +2 incident. The final dashboard sequence is 363→366→368→371→372.

The 19 Nov. Chernihiv-region death is not the same as the later Nov. 20 Kyiv attack. It was reported in the prime minister's overnight-attack briefing and is not tied to a specific settlement or facility. The report was added on 19 Nov. and entered the running minimum in the 20 Nov. preparation update.

Several commits in this period only revised update-history wording or brought the fatality note into line with the current total. They are not extra transitions:
- `ac3f1959` added the prime minister's overnight report but did not change the dashboard value.
- `a69f1a37` reconciled the Nov. 18–20 chronology without changing the fatality value.
- `8db75c0d`, `fbaaf7a4` and `054b247c` corrected the fatality note/update history, not the displayed total.

## Resume point

The reviewed dashboard transition count is now 69 of the 139 Nov.–Dec. candidates: 24 through 9 Nov., 15 in Stage 354, 16 in Stage 355, seven in Stage 356 and seven in Stage 357.

Continue from 21 Nov. Preserve the distinction between incident date, ledger effective date, dashboard snapshot date and Git commit date. Do not merge successive toll revisions into separate incidents.

No changes were made to `main`, the live chronology, or the original October history. PR #196 remains a draft.
