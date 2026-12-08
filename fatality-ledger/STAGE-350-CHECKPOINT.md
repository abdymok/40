# Stage 350 — settlement-centre coordinate lookup

Date: 2026-12-08

The v1 map register contains 218 included canonical incident records with named-settlement attribution, representing 542 documented deaths. These have been consolidated into 90 settlement/region lookup groups so repeated incidents in the same locality reuse one geographic reference.

The new [location lookup CSV](fatalities-location-lookup-2026-12-08.csv) records each group's incident count, map-display deaths, source district context, coordinate pair where checked, coordinate source and verification status.

## Coordinate coverage

| Status | Location groups | Documented deaths |
|---|---:|---:|
| Settlement-centre coordinates sourced | 44 | 492 |
| Coordinates still pending | 46 | 50 |
| Total named-settlement attribution groups | 90 | 542 |

The 44 sourced coordinates cover the highest-fatality localities and the next tier of settlements, including Komyshuvakha, Kramatorsk, Kyiv, Zaporizhia, Sloviansk, Dnipro, Pryluky, Kharkiv, Dymer, Odesa, Izium, Chernihiv, Nizhyn, Kherson, Bilenke (both Donetsk and Zaporizhia regions), Lutsk, Nova Vodolaha, Druzhkivka, Lozova, Kremenchuk, Yasnohirka, Chornomorsk, Kryvyi Rih, Synelnykove, Krasnotorka, Kropyvnytskyi, Kushuhum, Vyshneve, Yahotyn, Balabyne, Horodnia, Korotych, Ladyzhyn, Lviv, Malyn, Mena, Merefa, Mykolaiv, Nikopol, Pavlohrad, Serhiivka, Vilniansk and Zolota Balka. The 492 figure is the sum of the map-display deaths attached to these locality groups.

## Precision and limitations

Every coordinate is a settlement-centre reference, not an attack location. It must be displayed as a locality marker, never as the point of impact. District labels remain in the lookup as source context and do not move the settlement marker.

Coordinates are sourced from Visicom, GeoNames, Mapcarta/OpenStreetMap, the NGA GEOnet Names Server, Tools by Maxim Maeder's Ukraine gazetteer, Wikipedia settlement references, or the geocoded locality list published in Nightwatch daily report 882. The source URL is recorded on each populated row. This is a first-pass, source-attributed lookup, not a replacement for a full official gazetteer cross-check.

The lookup retains labels that need more careful treatment. Entries beginning with "Near", administrative community labels and compound labels are not silently converted into settlement points. They remain un-geocoded until a specific locality is established. Duplicate Kyiv region labels were normalized to Kyiv city for lookup aggregation. Bilenke in Donetsk region and Bilenke in Zaporizhia region remain separate.

The remaining 50 deaths in 46 groups have no coordinates assigned yet. No coordinates are inferred for the 18 district/community-only deaths or six region-only deaths. The three unresolved-scope canonical records and ten Oct. 1–4 external supplement rows remain outside the 566-death v1 map count.

This stage does not change incident totals, scope classifications, public-minimum values or chronology links. It adds a reusable geographic lookup only.
