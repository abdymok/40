# Stage 339 — six omitted fatality incidents from Dec. 4–5

Date: Dec. 5, 2026

## Incident additions

A comparison of the current chronology with the incident ledger found six fatality incidents that had not yet been recorded. The events occurred on Dec. 4 and Dec. 5. Each record was checked against the existing incident IDs and source set before addition.

1. **Rivne, Dec. 5:** one 47-year-old man was killed when a Russian jet-powered drone struck the grounds of a service centre. The National Police reported the death and damage to the building and vehicles. Ukrinform had reported the OVA's initial confirmation.
2. **Kvasyliv, Rivne district, Dec. 5:** a separate drone strike on a private household killed an 82-year-old man and injured a 75-year-old woman. The National Police reported the household strike. A later OVA update, reported by Ukrinform, identified Kvasyliv as the location. This is distinct from the fatal strike on the service centre in Rivne city.
3. **Izium, Dec. 5:** a Lancet struck central Izium at 14:45, killing one person and injuring two. The City Military Administration distinguished this from an earlier 13:15 strike that caused property damage but no reported casualties.
4. **Kremenchuk, Dec. 4:** a Russian drone struck a roadway, killing two people. The Poltava Regional Military Administration reported 12 injured, including four children.
5. **Shalyhyne community, Dec. 4:** a drone attacked a 68-year-old man riding a bicycle. He died in hospital from his injuries, according to the Sumy Regional Military Administration.
6. **Sloviansk, Dec. 4:** an FPV drone struck a municipal utility vehicle belonging to Blahoustrii. A 38-year-old employee was killed and another worker injured, according to the Sloviansk City Military Administration.

Six deaths are confirmed civilian or other non-combatant deaths. The Izium City Military Administration's report does not identify the victim's civilian or military status, so that death is recorded in the ledger with `scope_classification: unresolved` and excluded from the public minimum pending clarification. Injuries are excluded. The two Rivne deaths are separate incidents because they occurred at separate locations. The Izium death is assigned only to the 14:45 strike, not to the earlier property-damage strike. The Dec. 4 incidents retain their incident date even where a later report supplied additional confirmation.

## Source records

- Rivne service centre: [National Police of Ukraine, Dec. 5, 17:25](https://npu.gov.ua/news/na-rivnenshchyni-vnaslidok-vorozhoi-ataky-zahynuly-dvoie-liudei-shche-dvoie-travmovani); [Ukrinform, Dec. 5, 17:00](https://www.ukrinform.net/rubric-ato/4192057-civilian-killed-another-injured-in-russian-attack-on-rivne.html).
- Kvasyliv private household: [National Police of Ukraine, Dec. 5, 17:25](https://npu.gov.ua/news/na-rivnenshchyni-vnaslidok-vorozhoi-ataky-zahynuly-dvoie-liudei-shche-dvoie-travmovani); [Ukrinform, Dec. 5, 18:25](https://www.ukrinform.net/rubric-ato/4192075-death-toll-from-russian-attacks-in-rivne-region-rises-to-two.html).
- Izium: [Interfax-Ukraine, Dec. 5, 16:24](https://en.interfax.com.ua/news/general/1247707.html); [Suspilne Kharkiv, Dec. 5](https://suspilne.media/amp/kharkiv/1461678-rosiani-dvici-vdarili-lancetami-po-izumu-5-grudna-odna-ludina-zaginula/).
- Kremenchuk: [Ukrinform, Dec. 4, 19:33](https://www.ukrinform.net/rubric-ato/4191838-russian-strike-on-kremenchuk-kills-two-injures-12.html); [RBC-Ukraine, Dec. 4, 21:08](https://newsukraine.rbc.ua/news/russian-drone-strikes-road-in-ukraine-s-kremenchuk-1796400975.html).
- Shalyhyne: [Interfax-Ukraine, Dec. 4, 20:28](https://interfax.com.ua/news/general/1247484-amp.html); [Ukrinform, Dec. 4, 21:57](https://www.ukrinform.net/rubric-ato/4191865-russian-forces-deliberately-kill-cyclist-with-drone-in-sumy-region.html).
- Sloviansk: [Ukrinform, Dec. 4, 17:50](https://www.ukrinform.net/rubric-ato/4191793-russian-drone-strikes-municipal-workers-vehicle-in-sloviansk-killing-one-injuring-another.html); [Hromadske, Dec. 4, 18:15](https://hromadske.ua/en/rehiony/275525-russian-drone-kills-municipal-worker-heading-to-repair-war-damage-in-sloviansk).

## Reconciled totals

The six confirmed civilian deaths increase the public running minimum from 507 to 513. The seventh recorded death, in Izium, remains scope unresolved and is excluded from the public minimum. The incident ledger rises from 556 to 563. The six new incident records and 12 source records bring the ledger to 238 incidents and 748 sources. Six revisions are added, bringing the revision history to 315 entries: 256 with non-null `ledger_effective_at` and 59 null. The raw public-to-ledger difference is now 50, comprising the pre-existing 49-death arithmetic bridge plus one scope-unresolved death. No historical-inclusion case is opened or closed.

| Measure | Before | After |
|---|---:|---:|
| Public running minimum | 507 | 513 |
| Incident-ledger deaths | 556 | 563 |
| Incident records | 232 | 238 |
| Source records | 736 | 748 |
| Revision entries | 309 | 315 |
| Dated revisions | 250 | 256 |
| Null-effective revisions | 59 | 59 |
| Raw arithmetic difference | 49 | 50 |

Daily incident-ledger totals are now Dec. 4: five records and eight deaths; Dec. 5: six records and ten deaths. The incident CSV and daily totals CSV were regenerated from `incidents.json`.

## Validation

GitHub Actions on PR #182 passed ledger and revision-history validation, exact incident CSV parity, chronology validation and the GitLab backup. The PR remains open and unmerged. GitHub Pages deployment has not run. No force push was used.
