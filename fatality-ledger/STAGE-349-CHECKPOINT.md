# Stage 349 — geographic attribution coverage

Date: 2026-12-08

The 240 canonical records included in the v1 map register account for 566 documented deaths. Geographic attribution has been classified by the most precise location explicitly present in the register:

| Attribution level | Incident records | Documented deaths |
|---|---:|---:|
| Named settlement | 218 | 542 |
| Named district or community, no settlement specified | 17 | 18 |
| Region only | 5 | 6 |
| Total | 240 | 566 |

This exceeds the initial target of 400 deaths with a named settlement: 542 deaths are attributed to a named settlement. The remaining 24 deaths are still geographically accounted for at district/community or regional level.

The CSV's `geographic_precision` field now records `named_settlement`, `named_district_or_community`, or `region_only`. This describes the precision of the source location text. It does not mean coordinates have been verified. Latitude and longitude remain blank pending geocoding and validation. Do not plot district- or region-level records as settlement points.

These totals apply only to the 240 canonical records with a populated v1 map count. Three unresolved-scope canonical records and ten external Oct. 1–4 supplement rows remain visible with blank map counts and are not included in the 566.

