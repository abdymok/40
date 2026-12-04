# Stage 161 checkpoint — Dec. 4, 2026

## Scope of this pass

Continued from Stage 160 without reopening completed reconciliation stages. The 47-death aggregate gap, the Oct. 8 Kyiv historical-inclusion question and the outstanding facility-overlap queue remain separate workstreams.

## Newly recovered Malyn fatality

A source-to-record check found that the Nov. 27 death of Andriy Bernatsky, 40, in Malyn was absent from both the Nov. 27 public subtotal of 435 and the structured incident ledger.

- Zhytomyr Regional Military Administration reported a strike on a civilian enterprise in Malyn community and one person killed on Nov. 27 at 14:31.
- Zhytomyr Regional Police confirmed at 17:17 that a 40-year-old man had been killed in the daytime strike.
- Malyn City Council, in a statement carried by Malyn Media, identified the victim as Andriy Bernatsky and said he had worked at the National Bank of Ukraine's Banknote Paper Factory for six months and died there.
- The new incident record is `UA-ZHY-MALYN-2026-11-27-BANKNOTE-FACTORY-STRIKE`.
- The incident date is Nov. 27. The project inclusion date is Dec. 4 (`ledger_effective_at: 2026-12-04)).
- The death is added once to both current totals. The historical Nov. 27 snapshot remains 435 public deaths and 473 ledger deaths, gap 38.

Sources:
- https://oda.zht.gov.ua/news/vorog-ne-prypynyaye-atakuvaty-zhytomyrshhynu-sogodni-pid-udarom-znovu-opynylasya-malynska-gromada-vitalij-bunechko/
- https://zt.npu.gov.ua/news/cherez-vorozhu-ataku-na-zhytomyrshchyni-zahynuv-cholovik-shche-12-liudei-poraneni-politsiia-dokumentuie-voiennyi-zlochyn-rf
- https://malyn.media/novyny/viyna/u-malyni-oholosyly-den-zhaloby-zavtra-proshchatymutsia-iz-zahyblym-pid-chas-sohodnishnoi-ataky-andriiem-bernatskym/

## Facility reconciliation

The Nov. 27 strike site is identified as the NBU Banknote Paper Factory in Malyn. Add one grouped site. The Nov. 25 Malyn report names an unnamed civilian enterprise that may be the same factory. It remains a possible repeat and does not create a second group. LB.ua confirms that the separate Nov. 25 fatality occurred at a vehicle parking area while a different strike on a civilian enterprise injured one person. The parking area's exact site remains unidentified, so no second group is added. The working facility list rises from 155 to 156 grouped entries. See `FACILITY-AUDIT-2026-12-04.md`.

## Updated totals

| Measure | Before this pass | Current |
|---|---:|---:|
| Public fatality minimum through Dec. 4 | 499 | 500 |
| Incident records | 226 | 227 |
| Source records | 575 | 579 |
| Final documented deaths in ledger | 546 | 547 |
| Net public-to-ledger difference | 47 | 47 |
| Revision entries | 291 | 292 |
| Revisions with confirmed effective dates | 244 | 245 |
| Null effective-date revisions | 47 | 47 |
| Grouped facility entries | 155 | 156 |

The Malyn addition raises the current public minimum and ledger by one each. The Dec. 4 Kyiv citywide residual remains four deaths. No balancing adjustment is made.

The Nov. 27 public checkpoint remains 435 and the ledger checkpoint remains 473. The new Malyn death is a Dec. 4 inclusion of a previously omitted Nov. 27 incident, not a rewrite of the historical checkpoint.

## Files updated

- `fatality-ledger/incidents.json`
- `fatality-ledger/incident-ledger.csv`
- `fatality-ledger/daily-totals.csv`
- `fatality-ledger/DAILY-TOTALS.md`
- `fatality-ledger/README.md`
- `fatality-ledger/RECONCILIATION-2026-12-04.md`
- `fatality-ledger/HISTORICAL-INCLUSION-QUEUE.md`
- `fatality-ledger/FACILITY-AUDIT-2026-12-04.md`
- `articles/critical-infrastructure-damage.html` (dashboard)
- `articles/critical-infrastructure-archive-2026-11.html` (Nov. 27 entry)
- `method/index.html`
- `articles/changes.html`

## Resume point

Do not repeat the completed Nov. 27 baseline reconstruction, the 27 matched additions, Stages 154–160, the bridge count, or the Dec. 4 Kyiv four-death residual.

Continue with:
1. Continue the remaining facility-overlap candidates. The DTEK Odesa Power Grids review is already complete and remains unresolved because the Nov. 3, Nov. 17, Nov. 20 and Nov. 24 reports lack asset identifiers. Do not repeat it. The Nov. 25 Malyn enterprise may be the NBU factory identified on Nov. 27. The Nov. 25 parking-area fatality is separately corroborated by LB.ua, but the parking site's exact identity remains unknown. Do not add a second Malyn group without new site evidence.
2. The one unresolved Oct. 8 Kyiv historical-inclusion question remains open. This pass found no new primary or corroborating evidence establishing whether the citywide row entered the historical subtotal.
3. The 47-death aggregate gap, without balancing adjustments.
4. Source-link verification and the post-merge site/CSV validators.

Keep unresolved identities unresolved. Do not add a second Malyn group unless the Nov. 25 site is independently identified as a distinct facility.
