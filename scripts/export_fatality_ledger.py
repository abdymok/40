#!/usr/bin/env python3
"""Export a deterministic, incident-level CSV from fatality-ledger/incidents.json."""
import argparse
import csv
import json
import sys
from io import StringIO
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "fatality-ledger" / "incidents.json"
OUTPUT = ROOT / "fatality-ledger" / "incident-ledger.csv"
FIELDS = [
    "incident_id", "incident_date", "settlement", "district", "region", "country",
    "incident_description", "documented_deaths", "scope_classification",
    "evidence_classification", "last_verified_date", "source_count", "source_ids",
    "source_publishers", "source_types", "source_urls",
]


def build_csv(records):
    rows = []
    for record in sorted(records, key=lambda item: (item["incident_date"], item["incident_id"])):
        location = record["location"]
        sources = record["sources"]
        rows.append({
            "incident_id": record["incident_id"],
            "incident_date": record["incident_date"],
            "settlement": location.get("settlement") or "",
            "district": location.get("district") or "",
            "region": location["region"],
            "country": location.get("country", "Ukraine"),
            "incident_description": record["incident_description"],
            "documented_deaths": record["documented_deaths"],
            "scope_classification": record["scope_classification"],
            "evidence_classification": record["evidence_classification"],
            "last_verified_date": record["last_verified_date"],
            "source_count": len(sources),
            "source_ids": " | ".join(source["source_id"] for source in sources),
            "source_publishers": " | ".join(source["publisher"] for source in sources),
            "source_types": " | ".join(source["source_type"] for source in sources),
            "source_urls": " | ".join(source["url"] for source in sources),
        })
    stream = StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if the committed CSV is not up to date")
    args = parser.parse_args()
    records = json.loads(SOURCE.read_text(encoding="utf-8"))
    generated = build_csv(records)
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != generated:
            print("ERROR: incident-ledger.csv is stale; regenerate it with python scripts/export_fatality_ledger.py", file=sys.stderr)
            return 1
        print(f"OK: {len(records)} incident rows; {sum(r['documented_deaths'] for r in records)} final documented deaths")
        return 0
    OUTPUT.write_text(generated, encoding="utf-8", newline="")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}: {len(records)} incidents; {sum(r['documented_deaths'] for r in records)} final documented deaths")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
