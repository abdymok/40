#!/usr/bin/env python3
"""Extract every fatality-dashboard value change on the first-parent file history.

Run from a checkout of the repository:
  python3 scripts/extract_fatality_dashboard_history.py \
    --since 2026-10-01 --until 2026-12-09 \
    --output fatality-reconciliation/dashboard-history-raw.csv

The script reads historical file snapshots with git, rather than inferring changes
from revision notes. It emits one row per commit where the displayed fatality
value changes. It does not decide which deaths belong in the public minimum.
"""
from __future__ import annotations

import argparse
import csv
import re
import subprocess
from datetime import datetime
from pathlib import Path

DEFAULT_PATH = "articles/critical-infrastructure-damage.html"
VALUE_RE = re.compile(
    r"class\s*=\s*[\"']?dashboard-value[\"']?[^>]*>\s*"
    r"([≈≥~]?\s*[0-9][0-9,]*)",
    re.IGNORECASE | re.DOTALL,
)
MEASURE_RE = re.compile(
    r"data-measure\s*=\s*[\"']?civilian-deaths[\"']?",
    re.IGNORECASE,
)


def git(*args: str) -> str:
    return subprocess.check_output(["git", *args], text=True, stderr=subprocess.DEVNULL)


def snapshot_value(commit: str, path: str) -> tuple[str, int] | None:
    try:
        html = git("show", f"{commit}:{path}")
    except subprocess.CalledProcessError:
        return None
    marker = MEASURE_RE.search(html)
    if not marker:
        return None
    # Restrict the search to the dashboard item containing the measure.
    tail = html[marker.start():]
    end = tail.find("</div>")
    block = tail if end < 0 else tail[:end + 6]
    match = VALUE_RE.search(block)
    if not match:
        return None
    raw = re.sub(r"\s+", "", match.group(1))
    qualifier = raw[0] if raw and raw[0] in "≈≥~" else ""
    digits = re.sub(r"[^0-9]", "", raw)
    return qualifier, int(digits)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--since", default="2026-10-01")
    parser.add_argument("--until", default="2026-12-09")
    parser.add_argument("--path", default=DEFAULT_PATH)
    parser.add_argument("--repo", default="abdymok/40")
    parser.add_argument("--output", default="fatality-reconciliation/dashboard-history-raw.csv")
    args = parser.parse_args()

    commits = git(
        "log", "--first-parent", "--follow", "--format=%H",
        "--reverse", "--", args.path
    ).splitlines()

    previous: tuple[str, int] | None = None
    output = []
    for sha in commits:
        value = snapshot_value(sha, args.path)
        if value is None:
            continue
        date = git("show", "-s", "--format=%cI", sha).strip()
        day = date[:10]
        if previous is not None and value[1] != previous[1]:
            if args.since <= day <= args.until:
                change = value[1] - previous[1]
                output.append({
                    "step_date": day,
                    "commit_sha": sha,
                    "commit_url": f"https://github.com/{args.repo}/commit/{sha}",
                    "displayed_before": f"{previous[0]}{previous[1]}",
                    "displayed_after": f"{value[0]}{value[1]}",
                    "dashboard_change": change,
                    "verification": "git_first_parent_snapshot_diff",
                })
        previous = value

    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "step_date", "commit_sha", "commit_url", "displayed_before",
        "displayed_after", "dashboard_change", "verification",
    ]
    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output)
    print(f"Wrote {len(output)} dashboard changes to {destination}")


if __name__ == "__main__":
    main()
