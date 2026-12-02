#!/usr/bin/env python3
"""Print a reproducible 10-incident sample for the current ISO week."""
import json
import random
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "fatality-ledger" / "incidents.json"
SAMPLE_SIZE = 10


def main():
    if len(sys.argv) > 2:
        raise SystemExit("Usage: python scripts/sample_for_review.py [YYYY-Www]")
    if len(sys.argv) == 2:
        try:
            year_text, week_text = sys.argv[1].split("-W", 1)
            year, week = int(year_text), int(week_text)
            date.fromisocalendar(year, week, 1)
        except (ValueError, TypeError):
            raise SystemExit("ISO week must be a valid YYYY-Www value")
    else:
        year, week, _ = date.today().isocalendar()

    records = json.loads(LEDGER.read_text(encoding="utf-8"))
    if len(records) < SAMPLE_SIZE:
        raise SystemExit(f"Need at least {SAMPLE_SIZE} incidents; found {len(records)}")

    seed = year * 100 + week
    sample = random.Random(seed).sample(records, SAMPLE_SIZE)
    print(f"Weekly second-review sample: {year}-W{week:02d} (seed {seed})")
    for record in sorted(sample, key=lambda item: (item["incident_date"], item["incident_id"])):
        location = record.get("location", {})
        place = ", ".join(
            value for value in (location.get("settlement"), location.get("district"), location.get("region"))
            if value
        ) or "Place not specified"
        print()
        print(f"{record['incident_id']} | {record['incident_date']} | {place} | deaths: {record['documented_deaths']}")
        for source in record.get("sources", []):
            print(f"  - {source.get('publisher', 'Source')}: {source.get('url', '')}")


if __name__ == "__main__":
    main()
