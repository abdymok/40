# Stage 397 — 23 December source and damage catch-up

Status: damage/source pass completed; fatality totals not changed.

Cutoff: reports published through 15:19 Kyiv time on 23 December 2026. Times mentioned in the chronology are publication or update times, not attack times.

## What changed

- Corrected the event date on five existing Kyiv-city damage observations from 23 December to 22 December. Their record IDs are retained for reference stability; the source/report date remains 23 December.
- Added 23 source-backed physical-damage observations: 16 approved and 7 held for review.
- Physical-damage register now contains 956 observations: 906 approved and 50 held for review.
- Kyiv-city damage observations now total 158: 152 approved and 6 held.
- The chronology now contains a consolidated 23 December source-and-damage review entry.
- The canonical fatality JSON, public fatality CSV, daily totals, public minimum and Method-page fatality figures were not changed. The derived incident-ledger.csv was regenerated from the unchanged JSON to match its latest wording; no incident records or totals changed.

## Damage observations added

Approved:
- `obs-2026-12-21-zhmerynka-residential-commercial-damage` — Zhmerynka residential, administrative and commercial damage; report published after the 21 December incident.
- `obs-2026-12-23-kyiv-podilsky-roadway` and `obs-2026-12-23-kyiv-podilsky-vehicles` — roadway and vehicle damage in Podilsky district.
- `obs-2026-12-23-kyiv-region-private-homes` — private homes damaged across Kyiv region.
- `obs-2026-12-23-odesa-city-residential-building` — residential building and outbuilding damage in Odesa city.
- `obs-2026-12-23-odesa-region-private-homes` and `obs-2026-12-23-odesa-region-gas-pipeline` — homes and gas-pipeline damage in Odesa region.
- `obs-2026-12-22-donetsk-multi-settlement-damage` — regional damage to residential and civilian infrastructure in Donetsk region.
- `obs-2026-12-23-tomakivka-residential-buildings`, `obs-2026-12-23-tomakivka-vehicles`, `obs-2026-12-23-sursko-lytovske-residential-buildings`, and `obs-2026-12-23-sursko-lytovske-vehicles` — property damage in Tomakivka and Sursko-Lytovske.
- `obs-2026-12-23-zap-dniprovskyi-private-homes`, `obs-2026-12-23-zap-dniprovskyi-apartment-building`, `obs-2026-12-23-zap-dniprovskyi-medical-facility`, and `obs-2026-12-23-zap-petrol-station-fuel-tank` — residential, medical-facility and fuel-facility damage in Zaporizhia.

Held for review:
- `obs-2026-12-22-kyiv-multidistrict-damage` — aggregate citywide damage report may overlap with existing district-level observations.
- `obs-2026-12-22-kyiv-north-bridge-impact` — impact reported, but physical damage not established.
- `obs-2026-12-22-kyiv-obolon-road-debris` — debris on roadway; road-surface damage not established.
- `obs-2026-12-23-odesa-city-infrastructure-unspecified` — infrastructure damage reported, asset not identified.
- `obs-2026-12-23-sumy-multi-settlement-damage` — reporting period spans 22–23 December; individual event dates not separated.
- `obs-2026-12-22-kharkiv-multi-settlement-damage` — regional 24-hour summary requires incident-date and location allocation.
- `obs-2026-12-23-zap-kosmichnyi-library-damage-lead` — library identified as the incident location, but physical damage to the building is not specified.

## Fatality-source leads requiring separate reconciliation

No death or injury totals are reproduced or changed in this stage. The following reports need incident-level reconciliation before the ledger or public minimum is revised:

- Zhmerynka, incident date 21 December: a later report says a woman injured in the attack died in hospital. The age of the earlier teenage victim is inconsistent across sources; retain the discrepancy for review.
  - [Suspilne follow-up](https://suspilne.media/vinnytsia/1468962-u-likarni-pomerla-52-ricna-zinka-aka-otrimala-travmi-pid-cas-ataki-na-zmerinku-21-grudna/)
  - [Ukrinform report on the original incident](https://www.ukrinform.ua/rubric-regions/4197768-u-zmerinci-kilkist-poranenih-vid-rosijskogo-udaru-zrosla-do-19-e-zagiblij.html)
- Izium, incident date 22 December: the Kharkiv regional daily report contains a new fatality lead.
  - [Ukrinform Kharkiv-region report](https://www.ukrinform.ua/rubric-regions/4198102-rosiani-atakuvali-harkiv-i-15-naselenih-punktiv-oblasti-minuloi-dobi-odna-ludina-zaginula-se-19-postrazdali.html)
- Raihorodok, incident date 22 December: the Donetsk regional report contains a fatality lead separate from the existing Sloviansk record.
  - [Ukrinform Donetsk-region report](https://www.ukrinform.ua/rubric-regions/4198081-armia-rf-minuloi-dobi-vbila-dvoh-ziteliv-doneccini-devatero-poraneni.html)
- Tomakivka, incident date 23 December: the Dnipropetrovsk regional report contains a new fatality lead.
  - [Ukrinform Dnipropetrovsk-region report](https://www.ukrinform.net/rubric-ato/4198094-russian-night-attack-on-dnipropetrovsk-region-kills-one-and-injures-another.html)
- Zaporizhia, Kosmichnyi district, incident date 23 December: a municipal report identifies a library as the incident location.
  - [Zaporizhia City Council Telegram post](https://t.me/zp_city_council/21621)
- Zaporizhia, incident date 22 December: a later regional aggregate update revises the previously reported citywide toll. Its relationship to the separately reported family, petrol-station and library incidents is not yet reconciled. Do not add the aggregate on top of incident-level records.
- Kyiv, Podilsky district, incident date 23 December: a later Kyiv City Military Administration update revises the mayor's preliminary report.
  - [Ukrinform report citing the Kyiv City Military Administration](https://www.ukrinform.ua/rubric-regions/4198244-masovana-ataka-na-kiiv-u-podilskomu-rajoni-zaginuli-patero-ludej.html)

The existing 23 December Zaporizhia residential-strike and petrol-station chronology entries are retained. No injuries are entered in the fatality register.

## Reports held without an approved damage row

- Vinnytsia: civilian infrastructure damage was reported, but the asset-level source URL was not pinned in this pass.
- Zaporizhia high-rise: a later report of damage was located in the news feed, but its direct source URL was not pinned; no observation row added.
- The President's later public update still described an active missile threat. The direct post URL was not pinned in this pass; no post-attack all-clear was added.
- No asset-level Cherkasy damage report was located. This is a source gap, not evidence that no damage occurred.
- Kherson's regional update did not provide a specific physical-damage asset for this observation register.

## Date and counting discipline

- `entry_date` is the incident date, not the publication date.
- Aggregate regional reports spanning more than one calendar date remain held until event-level dates can be allocated.
- An aggregate report is not added on top of incident-level reports until overlap is resolved.
- Injuries are excluded from the fatality register.
- No fatality figures, public-minimum values or daily totals were changed in Stage397.
