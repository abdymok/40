# Stage 391 — Dec. 20–21 fatality reconciliation

Date: Dec. 22, 2026  
Base: `main` at `96df9bfebdf842ee529edb59c2922cc31053f4cf`

## Decision

Use the conservative event-date allocation. Add one delayed death confirmation to the Dec. 20 incident set and six deaths across four separate incidents on Dec. 21. The later claim of a third Sloviansk utility worker killed remains disputed and is not included.

## Accepted additions

- Dec. 20, Zaporizhia: Artur Avagyan, 20, Proliska rapid-response humanitarian mission worker, died in hospital at 01:45 on Dec. 21 after being wounded in the Dec. 20 airstrike. Count one death under the Dec. 20 attack date.
- Dec. 21, Zaporizhia: two deaths in Voznesenivsky district, a 51-year-old man and a 24-year-old woman.
- Dec. 21, Zhmerynka: one 16-year-old boy died in hospital after a drone strike.
- Dec. 21, Sloviansk: two municipal utility workers, aged 33 and 42, killed. The prosecutor's spokeswoman account supports two; a later Filashkin statement says three. The third is not counted.
- Dec. 21, Yashnohirka: one 67-year-old woman killed by an FPV drone. This is separate from the Sloviansk incident.

## Reconciliation

- Provisional public minimum through Dec. 20: ≥609 → ≥610 after the delayed Avagyan confirmation.
- Provisional public minimum through Dec. 21: ≥616.
- Ledger: 291 incident records / 666 documented deaths / 866 source records / 375 revisions.
- Raw arithmetic difference: 50 (666 − 616). This remains an aggregate comparison between datasets with different membership, not an identified list of 50 missing people.
- Injuries excluded.
- The Berislav fatality remains a Dec. 20 event, although Prokudin reported it on Dec. 21.

## Sources

- [Suspilne Zaporizhzhia — Artur Avagyan](https://suspilne.media/zaporizhzhia/1468363-aviaudar-rf-vbiv-20-ricnogo-pracivnika-misii-proliska-u-zaporizzi-artura-avagana/)
- [Racurs — Artur Avagyan](https://racurs.ua/ua/n218626-u-zaporijji-vid-udaru-aviabomby-zagynuv-20-richnyy-volonter-foto.html)
- [Ukrainska Pravda — Zaporizhia](https://www.pravda.com.ua/eng/news/2026/12/21/8068733/)
- [RBC-Ukraine — Zhmerynka](https://newsukraine.rbc.ua/news/russia-strikes-center-of-ukraine-s-zhmerynka-1797869048.html)
- [Ukrinform — Zhmerynka](https://www.ukrinform.net/rubric-ato/4197573-teenager-killed-eight-injured-as-russian-drone-hits-zhmerynka.html)
- [NV — Sloviansk prosecutor account](https://nv.ua/ukr/ukraine/events/obstril-slov-yanska-21-grudnya-zaginuli-dvoye-komunalnikiv-ta-civilna-50669994.html)
- [Ukrinform — later Filashkin report](https://www.ukrinform.ua/rubric-regions/4197647-na-doneccini-rosijskij-dron-ubiv-troh-komunalnikiv-se-dvoe-civilnih-poraneni.html)
- [LB.ua — Yashnohirka](https://lb.ua/society/2026/12/21/790068_rosiyani_atakuvali_komunalnikiv.html)

## Files updated in this change

- `articles/critical-infrastructure-damage.html`: five fatality entries added; Berislav entry moved to Dec. 20; dashboard minimum updated to ≥616 through Dec. 21.
- `method/index.html`: latest event-date reconciliation and source trail added.
- `fatality-ledger/incidents.json`: five incident records added, with the disputed Sloviansk third-death report retained as a source discrepancy rather than an accepted death.
- `fatality-ledger/README.md`, `DAILY-TOTALS.md`, `daily-totals.csv` and `incident-ledger.csv`: inventory, daily totals and deterministic incident export brought into line.

No injury counts were added. No prior chronology entries were removed.
