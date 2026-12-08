#!/usr/bin/env python3
"""Extract every historical civilian-fatality dashboard value change from Git.

Run from the repository root:
    python3 scripts/build_fatality_dashboard_history.py

The script compares each October commit that touched the chronology page with
its first parent. It emits only commits where the civilian-deaths lead value
changed. It does not infer incident membership or reconcile the count.
"""
from __future__ import annotations

import argparse
import csv
import html
import re
import subprocess
from datetime import date
from pathlib import Path

PAGE = "articles/critical-infrastructure-damage.html"
DEFAULT_OUTPUT = Path("fatality-reconciliation/dashboard-history.csv")
VALUE_RE = re.compile(
    r'<div\\b[^>]*data-measure=["\\']civilian-deaths["\\'][^>]*>'
    r'.*?<p\\b[^>]*class=["\\'][^"\\']*dashboard-value[^"\\']*["\\'][^>]*>'
    r'(.*?)</p>',
    re.IGNORECASE | re.DOTALL,
)
TAG_RE = re.compile(r"<[^>]+>")
NUMBER_RE = re.compile(r"(?:≈|≥|>|at least)?\\s*([0-9][0-9,]*)")
HISTORY_RE = re.compile(
    r'<details\\b[^>]*class=["\\'][^"\\']*update-history[^"\\']*["\\'][^>]*>'
    r"(.*?)</details>",
    re.IGNORECASE | re.DOTALL,
)


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True, stderr=subprocess.DEVNULL)


def page_at(ref: str) -> str:
    try:
        return git("show", f"{ref}:{PAGE}")
    except subprocess.CalledProcessError:
        return ""


def clean(fragment: str) -> str:
    return " ".join(html.unescape(TAG_RE.sub(" ", fragment)).split())


def dashboard_value(page: str) -> str:
    match = VALUE_RE.search(page)
    return clean(match.group(1)) if match else ""


def numeric(value: str) -> int | None:
    match = NUMBER_RE.search(value.replace(",", ""))
    return int(match.group(1).replace(",", "")) if match else None


def history_excerpt(page: str) -> str:
    match = HISTORY_RE.search(page)
    if not match:
        return ""
    return clean(match.group(1))[:1600]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", default="2026-10-01")
    parser.add_argument("--end", default="2026-11-01", help="exclusive")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    start, end = date.fromisoformat(args.start), date.fromisoformat(args.end)

    log = git(
        "log", "--reverse",
        "--format=%H%x09%P%x09%aI%x09%s",
        "--", PAGE,
    )
    rows = []
    for line in log.splitlines():
        parts = line.split("\\t", 3)
        if len(parts) != 4:
            continue
        sha, parents, authored, message = parts
        commit_day = date.fromisoformat(authored[:10])
        if not (start <= commit_day < end):
            continue
        parent = parents.split()[0] if parents.strip() else ""
        before_page = page_at(parent) if parent else ""
        after_page = page_at(sha)
        before = dashboard_value(before_page)
        after = dashboard_value(after_page)
        if before == after or not after:
            continue
        before_n, after_n = numeric(before), numeric(after)
        delta = after_n - before_n if before_n is not None and after_n is not None else ""
        rows.append({
            "commit_sha": sha,
            "parent_sha": parent,
            "commit_date": authored,
            "public_figure_before": before,
            "public_figure_after": after,
            "numeric_change": delta,
            "commit_message": message,
            "update_history_excerpt": history_excerpt(after_page),
            "verification": "read_in_page_history",
            "audit_status": "unreviewed",
            "matched_incident_ids": "",
            "unmatched_remainder": "",
            "notes": "Generated from parent/current page snapshots. Incident matching remains manual.",
        })

    args.output.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "commit_sha", "parent_sha", "commit_date", "public_figure_before",
        "public_figure_after", "numeric_change", "commit_message",
        "update_history_excerpt", "verification", "audit_status",
        "matched_incident_ids", "unmatched_remainder", "notes",
    ]
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} dashboard changes to {args.output}")


if __name__ == "__main__":
    main()
