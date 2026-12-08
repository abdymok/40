# Stage 356 — November 18 dashboard transition reconciliation

Date: 8 December 2026
Repository: `abdymok/40`
Working branch: `fatality-chronology-crosswalk-2026-12-08`
Pull request: #196 (draft, not deployed)

## Result

The 18 Nov. block is reconciled. Seven dashboard-value transitions move the displayed minimum from at least 345 to at least 360, a net increase of 15. The dated revision increments in the pinned ledger for 18 Nov. also total 15.

The seven transition rows are in `STAGE-356-NOV18-TRANSITIONS.csv`.

## Transition crosswalk

| Commit (UTC) | Display change | Allocation |
|---|---:|---|
| `cd0a2f93` · 17 Nov. 22:41:54Z | ≥345→≥350 (+5) | Five previously uncounted deaths: Dnipro (+1), Kherson water utility worker (+1), delayed death of doctor Yuriy Zimin (+1), Chervona Khvylia (+2) |
| `b7614f67` · 18 Nov. 09:10:42Z | ≥350→≥351 (+1) | First incremental Odesa central-strikes death |
| `18f165cd` · 18 Nov. 10:02:28Z | ≥351→≥352 (+1) | Second Odesa central-strikes death |
| `1a5a5798` · 18 Nov. 10:03:42Z | ≥352→≥353 (+1) | Third Odesa central-strikes death |
| `ed36956b` · 18 Nov. 10:05:27Z | ≥353→≥357 (+4) | Sloviansk (+2), Yasnohirka (+1), Shabelkivka (+1) |
| `64f52224` · 18 Nov. 11:46:11Z | ≥357→≥358 (+1) | Fourth Odesa central-strikes death |
| `a3748d35` · 18 Nov. 22:46:52Z | ≥358→≥360 (+2) | Ploske (+1), Kushuhum (+1) |

## Ledger allocation details

The +5 in `cd0a2f93` is exactly:

1. Dnipro's unidentified second death, separate from the morning road-strike victim already counted.
2. Kherson water-utility pump-station operator Oleksandr Soroka, killed on 16 Nov.
3. Doctor Yuriy Zimin, who died in hospital on 16 Nov. from injuries sustained in the 6 Oct. drone attack. This death is assigned to the 6 Oct. incident, but entered the running minimum on 18 Nov. It was not part of the 28 Oct. historical subtotal.
4. Two people killed in the 17 Nov. drone strike on Chervona Khvylia.

The Odesa central-strikes incident is one incident with a four-death final toll. Revision `REV-001` records the first three deaths (+3), while `REV-002` records the fourth (+1). The public dashboard history split the first three into three separate +1 transitions. Do not count the cumulative first revision as an additional +3 on top of those dashboard steps.

The Donetsk regional roundup is four deaths, not five: two in Sloviansk, one in Yasnohirka and one in Shabelkivka. The separate Ploske death is a Kharkiv-region incident and was added in the later +2 update alongside the 18 Nov. Kushuhum death.

## Exact revision IDs

- Dnipro unidentified second death: `UA-DNE-DNIPRO-2026-11-16-UNIDENTIFIED-SECOND-DEATH-REV-001` (+1)
- Kherson water utility: `UA-KHE-KHERSON-2026-11-16-WATER-UTILITY-DRONE-REV-001` (+1)
- Doctor Yuriy Zimin: `UA-KHE-KHERSON-2026-10-06-DOCTOR-ZIMIN-DRONE-CAR-REV-001` (+1)
- Chervona Khvylia: `UA-KHA-CHERVONA-KHVYLIA-2026-11-17-DRONE-REV-001` (+2)
- Odesa central strikes: `UA-ODE-ODESA-2026-11-18-CENTRAL-STRIKES-REV-001` (+3), `UA-ODE-ODESA-2026-11-18-CENTRAL-STRIKES-REV-002` (+1)
- Sloviansk: `UA-DON-SLOVIANSK-2026-11-16-ATTACKS-REV-001` (+2)
- Yasnohirka: `UA-DON-YASNOHIRKA-2026-11-16-ATTACK-REV-001` (+1)
- Shabelkivka: `UA-DON-SHABELKIVKA-2026-11-16-ATTACK-REV-001` (+1)
- Ploske: `UA-KHA-PLOSKE-2026-11-17-DRONE-REV-001` (+1)
- Kushuhum: `UA-ZAP-KUSHUHUM-2026-11-18-FPV-ATTACK-REV-001` (+1)

## Validation and resume point

The dated ledger increments sum to 15 and the seven dashboard transitions also sum to 15, moving 345→360. The 10 deaths with 18 Nov. effective dates are all accounted for in this block: five in the delayed-death/previously-uncounted update, four in the Odesa and Donetsk updates, and one each in Ploske and Kushuhum.

Continue from 19 Nov. The next dashboard changes are the 19 Nov. Horenychi and Kyiv Podilsky fatalities, followed by the Nov. 20 Kyiv ballistic attack and Lviv railway-station strike. Do not confuse the Nov. 20 Kyiv attack's successive 3→6→7 tolls with three separate incidents.

No changes were made to `main`, the live chronology, or the original October history. PR #196 remains a draft.
