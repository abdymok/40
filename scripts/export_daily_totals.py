#!/usr/bin/env python3
"""Export deterministic incident-date totals from fatality-ledger/incidents.json."""
import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date
from io import StringIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "fatality-ledger" / "incidents.json"
OUTPUT = ROOT / "fatality-ledger" / "daily-totals.csv"
FIELDS = ["incident_date", "incident_records", "documented_deaths"]


def build_csv(records):
    totals = defaultdict(lambda: {"incident_records": 0, "documented_deaths": 0})
    for record in records:
        incident_date = record["incident_date"]
        try:
            parsed = date.fromisoformat(incident_date)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"invalid incident_date: {incident_date!r}") from exc
        if parsed.isoformat() != incident_date:
            raise ValueError(f"incident_date must be canonical YYYY-MM-DD: {incident_date!r}")
        deaths = record["documented_deaths"]
        if type(deaths) is not int or deaths < 0:
            raise ValueError(f"documented_deaths must be a non-negative integer: {deaths!r}")
        totals[incident_date]["incident_records"] += 1
        totals[incident_date]["documented_deaths"] += deaths

    stream = StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\\n")
    writer.writeheader()
    for incident_date in sorted(totals):
        writer.writerow({
            "incident_date": incident_date,
            **totals[incident_date],
        })
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if daily-totals.csv is not up to date")
    args = parser.parse_args()
    records = json.loads(SOURCE.read_text(encoding="utf-8"))
    generated = build_csv(records)
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != generated:
            print("ERROR: daily-totals.csv is stale; regenerate it with python scripts/export_daily_totals.py", file=sys.stderr)
            return 1
        print(
            f"OK: {len(generated.splitlines()) - 1} incident dates; "
            f"{len(records)} incidents; "
            f"{sum(row['documented_deaths'] for row in records)} final documented deaths"
        )
        return 0
    OUTPUT.write_text(generated, encoding="utf-8", newline="")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}: {len(records)} incidents")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
