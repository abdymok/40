# P checkpoint: delayed deaths in the Richky incident — 21 December 2026

**Status:** read-only reconstruction of two separate public-minimum additions for one incident.

## One incident, two deaths, two P inclusion dates

A Russian drone struck a private house in Richky community, Sumy district, on **Dec. 14**. Sumy Regional Military Administration head Oleh Hryhorov reported at 23:29 that a 51-year-old man had been found dead during the response and his 13-year-old daughter had suffered severe burns and was hospitalized.

The father and daughter belong to one incident record:

`UA-SUM-RICHKY-2026-12-14-RESIDENTIAL-DRONE-STRIKE`

The daughter's death was reported by Interfax-Ukraine on Dec. 15 at 21:06, citing Hryhorov. She died in hospital. The incident record therefore documents two deaths, both attached to the original Dec. 14 event date.

## Public-minimum sequence

| Public inclusion date | P transition | Increment | What entered P |
|---|---:|---:|---|
| Dec. 15 | 565→566 | +1 | Father's death |
| Dec. 16 | 581→582 | +1 | Daughter's death after the hospital death was confirmed |
| | **Net Richky contribution** | **+2** | Two deaths in one Dec. 14 incident |

The 566→581 increase includes 15 other deaths and is a separate bridge. The daughter's death must not be moved into the Dec. 15 checkpoint merely because the incident itself occurred on Dec. 14, nor should it be represented as a new Dec. 15 incident.

## Timing fields to preserve for schema v2

- **Event date:** Dec. 14, the drone strike.
- **Father's death / initial report:** Dec. 14; public inclusion date Dec. 15.
- **Daughter's death:** Dec. 15 in hospital; report published Dec. 15 at 21:06; public inclusion date Dec. 16.
- **Incident identity:** one stable incident ID, documented-death count two.
- **P history:** two append-only contributions on different public-inclusion dates.

This is a worked example for the approved delayed-death timing model. It illustrates why event date, death date, report/recorded time and public-minimum effective date must remain distinct.

## Evidence

- [Hryhorov, original official report, Dec. 14, 23:29](https://t.me/hryhorov_oleg/3790).
- [Interfax-Ukraine, daughter dies in hospital, Dec. 15, 21:06](https://en.interfax.com.ua/news/general/1252747.html).
- [Stage 374 checkpoint — Richky second fatality](../STAGE-374-CHECKPOINT.md).
- [Method-page reconciliation](https://github.com/abdymok/40/blob/main/method/index.html).

The P inventory's 565→566 and 581→582 rows now point to the same incident ID and their distinct source/effective dates. The 566→581 aggregate remains untouched for its own incident-level reconstruction. No canonical incident data, revision history, schema, public total, export, dashboard, Ladder or Black Square changed.

## Resume point

Next: reconstruct the 566→581 Dec. 16 increase (+15), including seven Kyiv deaths, Dnipro, Zaporizhia, Kharkiv, Kropyvnytsky, Mariivka and the Kamianske railway employee. Then continue with the 582→583 Zaporizhia Dniprovsky-district death and later additions.
