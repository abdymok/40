# Event-date correction audit — 21 December 2026

**Source pin:** `40` commit `2a8a1b427df3280851151e0baef2b522c933884c`; `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`.

## Finding

There are exactly nine revisions with legacy `revision_type=event_date`. Each was reviewed against the source records and accessible primary or contemporaneous reporting. All nine are supported as date corrections, not fatality-count changes.

| Incident | Old event date | Corrected event date | P treatment |
|---|---|---|---|
| Kramatorsk, Oct. 26 record | Oct. 26 | Oct. 25 | No count change; P unchanged |
| Kramatorsk, Oct. 27 record | Oct. 27 | Oct. 26 | No count change; P unchanged |
| Sukhanivka | Oct. 27 | Oct. 26 | No count change; P unchanged |
| Novodonetske | Oct. 28 | Oct. 27 | No count change; P unchanged |
| Shabelkivka | Nov. 16 | Nov. 17 | P addition remains effective Nov. 18 |
| Yasnohirka | Nov. 16 | Nov. 17 | P addition remains effective Nov. 18 |
| Dnipro office strike | Dec. 2 | Dec. 1 | P addition remains effective Dec. 2 |
| Nikopol district | Dec. 2 | Dec. 1 | P addition remains effective Dec. 2 |
| Kamianske railway infrastructure | Dec. 16 | Dec. 15 | Existing P effective date remains Dec. 15 |

The Nov. 17 Kramatorsk-community dates are independently explicit in Ukrinform's 18 Nov report: one death in Shabelkivka and one in Yasnohirka. The Dec. 1 Dnipro/Nikopol dates are explicit in the National Police's 2 Dec report; the Nikopol victim was killed after 21:00 on Dec. 1. The Kamianske correction is supported by the official 15 Dec initial post and 16 Dec morning follow-up; the second death in the latter is a separate Dnipro incident.

## Important distinction

`incident_date` is the event date. It is not the date a death entered the public minimum. These nine corrections do not change documented-death counts or historical P checkpoints. In particular, do not move the Nov. 17 Shabelkivka/Yasnohirka additions from Nov. 18, or the Dec. 1 Dnipro/Nikopol additions from Dec. 2, merely because their event dates were corrected.

The four older corrections have null legacy `ledger_effective_at`; do not interpret that as exclusion. The Kamianske revision has `ledger_effective_at=2026-12-15`, which remains unchanged.

## Review boundary

All nine event-date revisions are source-supported for their corrected event dates. The audit preserves the old and new dates, source IDs and URLs. No event date, revision, count, effective date, export, public minimum, dashboard, Ladder or Black Square file was modified.
