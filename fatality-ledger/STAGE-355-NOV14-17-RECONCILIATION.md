# Stage 355 — November 14–17 dashboard transition reconciliation

Date: 8 December 2026
Repository: `abdymok/40`
Working branch: `fatality-chronology-crosswalk-2026-12-08`
Pull request: #196 (draft, not deployed)

## Result

The Nov. 14–17 block is reconciled. Sixteen dashboard-value transitions move the displayed minimum from 297 to at least 345, a net increase of 48. The pinned ledger's dated revision increments for 14–17 Nov. also total 48:

- 14 Nov.: +5
- 15 Nov.: +3
- 16 Nov.: +28
- 17 Nov.: +12

The transition-by-transition allocation is in `STAGE-355-NOV14-17-TRANSITIONS.csv`.

## Crosswalk

| Commit (UTC) | Display change | Allocation |
|---|---:|---|
| `eed76cafd1a253019dbf7009dbf804a5d82139a1` · 14 Nov. 11:34 | 297→301 (+4) | Yasna Polyana (+1), Zolota Balka (+2), Zaporizhia Kosmichny rescuers (+1) |
| `17b340062a89a4b630dc979255dd53148af7b431` · 14 Nov. 22:24 | 301→302 (+1) | Pavlohrad missile strike (+1) |
| `69cd5b7b30d61d0a320e66603497af65634ec495` · 15 Nov. 22:55 | 302→305 (+3) | Mena critical-infrastructure strike (+2), Borova strike (+1) |
| `af4e4dc46bb37b8b2067b605450347092c72d93a` · 16 Nov. 06:19 | 305→306 (+1) | Bilenke FPV strike (+1) |
| `a26085167836e43957b2a690d29af667cb1f0893` · 16 Nov. 06:22 | 306→307 (+1) | Dnipro morning road strike (+1) |
| `d4bc3c7b0ce5ed436bde893376a0c723bb73d50e` · 16 Nov. 09:06 | 307→308 (+1) | Khortytsky district drone strike (+1) |
| `0de939a21321ae5c59585e944b1730b9265b3263` · 16 Nov. 09:35 | 308→309 (+1) | Sadove moped strike (+1) |
| `01f82f44c87fd3a05a101e73e117220401032b89` · 16 Nov. 11:23 | 309→313 (+4) | Druzhkivka (+3), Lvivka (+1) |
| `0ab5e0ae99d74cc40e361885d4e9d9459a5fa04a` · 16 Nov. 11:36 | 313→at least 316 (+3) | Chernihiv enterprise strike (+2), Balakliia strike (+1) |
| `7ce0dc3649af81437c9ffc7d9eb0fa1bd5834ab2` · 17 Nov. 03:35 | at least 316→at least 333 (+17) | Komyshuvakha final toll revision 55→72 (+17) |
| `755c9e205d74a6d35a146c54a46179407d658f0c` · 17 Nov. 07:11 | at least 333→at least 334 (+1) | First death in the 17 Nov. Zaporizhia industrial-strike cluster |
| `b0ce58244471aa9b7f0ae2950aba7aad8d04da83` · 17 Nov. 07:41 | at least 334→at least 336 (+2) | Kushuhum FPV strike (+1), Kosmichny district FPV car strike (+1) |
| `4c807d2a049119821d6d15d15f1e8164e73bd35b` · 17 Nov. 08:03 | at least 336→at least 337 (+1) | Third Chernihiv enterprise victim, who died in hospital |
| `980231fdafc1ac8380e209a3a833ac07a40641be` · 17 Nov. 08:07 | at least 337→at least 338 (+1) | Second death in the 17 Nov. Zaporizhia industrial-strike cluster |
| `0342ce1655991f399f0860b7c95cf56483572cbf` · 17 Nov. 08:16 | at least 338→at least 340 (+2) | Two Obolon district deaths, provisionally included and later confirmed |
| `467273bc7343951cfebc371c946991a5ce034059` · 17 Nov. 12:44 | at least 340→at least 345 (+5) | Vinnytsia parking-area death (+1), Mykolaiv port/industrial strike (+2), Kramatorsk (+1), Svitlovodsk community (+1) |

## Accounting details and non-value commits

- The Nov. 14 +4 consists of four separate ledger revisions: Yasna Polyana +1, Zolota Balka +2 and the Zaporizhia Kosmichny residential-strike rescuer +1. Pavlohrad is the separate +1 transition later on 14 Nov.
- The Nov. 15 +3 is the Mena infrastructure strike (+2) and Borova (+1). The dashboard commit is dated 16 Nov. and retains a cutoff through 14 Nov.; the ledger effective date is 15 Nov.
- The Khortytsky +1 is directly supported by the chronology article added in the Nov. 16 reconciliation: a 64-year-old woman killed in the district. The dashboard update is commit `d4bc3c7`.
- The four Donetsk deaths are explicitly reported in the Nov. 16 reconciliation: three in Druzhkivka and one in Lvivka.
- Commit `808021b` changed the page's fatality-method note to at least approximately 316 while the visible dashboard still showed approximately 313. Commit `0ab5e0a` then corrected the visible dashboard to at least 316 (+3). The matching dated revisions are two men killed in the Chernihiv enterprise strike and one person killed in Balakliia. Treat this as a delayed visible-dashboard correction, not as an extra three deaths beyond the ledger increments.
- The 17-death Komyshuvakha increment is one revision, `KOMYSH-REV-015`, from 55 to 72. Four people still missing are not included.
- The Nov. 17 Zaporizhia industrial cluster is one incident with two revisions: first death +1, then second death +1. Do not treat it as two separate attacks.
- Commit `5581c020` added the Vinnytsia death to the update history and stated a minimum of at least 341, but did not change the visible dashboard-value. The later `467273bc` update changed the visible value from at least 340 to at least 345. Its +5 allocation includes that Vinnytsia death (+1) plus four previously uncounted deaths in Mykolaiv (+2), Kramatorsk (+1) and Svitlovodsk community (+1). Do not create a separate dashboard transition for `5581c020`.
- The two Obolon deaths were provisionally added by `0342ce1` and then confirmed against the official State Emergency Service report by `ac0deb8`. The confirmation is not a further death-count transition.
- Commit `9678e2d` is a line-break correction, not a dashboard transition.

## Ledger revision IDs

- Yasna Polyana: `UA-DON-YASNA-POLYANA-2026-11-13-ATTACK-REV-001` (+1)
- Zolota Balka: `UA-KHE-ZOLOTA-BALKA-2026-11-13-DRONE-ATTACK-REV-001` (+2)
- Zaporizhia Kosmichny rescuer: `UA-ZAP-ZAPORIZHIA-KOSMICHNY-2026-11-13-RESIDENTIAL-RESCUER-REV-001` (+1)
- Pavlohrad: `UA-DNE-PAVLOHRAD-2026-11-14-MISSILE-STRIKE-REV-001` (+1)
- Mena: `UA-CHN-MENA-2026-11-14-CRITICAL-INFRASTRUCTURE-REV-001` (+2)
- Borova: `UA-KHA-BOROVA-2026-11-14-STRIKE-REV-001` (+1)
- Bilenke: `UA-ZAP-BILENKE-2026-11-16-FPV-REV-001` (+1)
- Dnipro: `UA-DNE-DNIPRO-2026-11-16-MORNING-ROAD-STRIKE-REV-001` (+1)
- Khortytsky: `UA-ZAP-ZAPORIZHIA-KHORTYTSKY-2026-11-16-DRONE-REV-001` (+1)
- Sadove: `UA-KHE-SADOVE-2026-11-16-MOPED-DRONE-REV-001` (+1)
- Druzhkivka: `UA-DON-DRUZHKIVKA-2026-11-15-ATTACKS-REV-001` (+3)
- Lvivka: `UA-DON-LVIVKA-2026-11-15-ATTACK-REV-001` (+1)
- Chernihiv enterprise, first two deaths: `UA-CHN-CHERNIHIV-2026-11-16-ENTERPRISE-STRIKE-REV-001` (+2)
- Balakliia: `UA-KHA-BALAKLIIA-2026-11-16-CITY-CENTRE-STRIKE-REV-001` (+1)
- Komyshuvakha: `KOMYSH-REV-015` (+17)
- Zaporizhia industrial cluster, first death: `UA-ZAP-ZAPORIZHIA-2026-11-17-INDUSTRIAL-STRIKE-CLUSTER-REV-001` (+1)
- Kushuhum: `UA-ZAP-KUSHUHUM-2026-11-16-FPV-70YO-REV-001` (+1)
- Kosmichny district car strike: `UA-ZAP-ZAPORIZHIA-KOSMICHNY-2026-11-16-FPV-CAR-REV-001` (+1)
- Chernihiv enterprise, third death: `UA-CHN-CHERNIHIV-2026-11-16-ENTERPRISE-STRIKE-REV-002` (+1)
- Zaporizhia industrial cluster, second death: `UA-ZAP-ZAPORIZHIA-2026-11-17-INDUSTRIAL-STRIKE-CLUSTER-REV-002` (+1)
- Obolon: `UA-KYI-KYIV-OBOLONSKY-2026-11-17-NONRESIDENTIAL-STRIKE-REV-001` (+2)
- Vinnytsia parking area: `UA-VIN-VINNYTSIA-2026-11-17-PARKING-LOT-REV-001` (+1)
- Kramatorsk: `UA-DON-KRAMATORSK-2026-11-16-ATTACK-REV-001` (+1)
- Svitlovodsk community: `UA-KIR-SVITLOVODSK-2026-11-16-FOOD-PROCESSING-STRIKE-REV-001` (+1)
- Mykolaiv port/industrial strike: `UA-MYK-MYKOLAIV-2026-11-16-PORT-INDUSTRIAL-STRIKE-REV-001` (+2)

## Resume point

Continue from 18 Nov. The next known dashboard change is commit `cd0a2f93` (17 Nov. 22:41:54Z), which moves at least 345→at least 350 (+5) and records five previously uncounted deaths. Treat those five as the next allocation block. Do not assume the five were already present in the 243-record Stage 352 ledger without checking the exact records and revision IDs.

No changes were made to `main`, the live chronology, or the original October history. PR #196 remains a draft.
