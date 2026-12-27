#!/usr/bin/env python3
"""Publication gate for required pages and consistent current public minimums.

Every current copy must carry data-figure="public-minimum". Dated historical
figures and explanatory references are intentionally not marked.
"""
import re
import sys
from pathlib import Path

PAGES = (
    "index.html",
    "articles/critical-infrastructure-damage.html",
    "articles/overview.html",
    "method/index.html",
    "articles/open-items-2026-12-31.html",
)
MUST_MARK = ("articles/critical-infrastructure-damage.html", "articles/overview.html")
MARKER = re.compile(r'data-figure\s*=\s*["\']?public-minimum["\']?', re.I)
VALUE = re.compile(
    r'data-figure\s*=\s*["\']?public-minimum["\']?[^>]*>'
    r'\s*(?:≥|&ge;|at least\s+)?\s*([\d,]+)',
    re.I,
)


def extract_marked_values(page):
    markers = MARKER.findall(page)
    values = VALUE.findall(page)
    if len(values) != len(markers):
        return None
    return [int(value.replace(",", "")) for value in values]


def check_pages(pages):
    errors, found = [], {}
    for name in PAGES:
        page = pages.get(name, "")
        if len(page) < 500:
            errors.append(f"missing or empty page: {name}")
        values = extract_marked_values(page)
        if values is None:
            errors.append(f"a marked public minimum has no readable number in {name}")
            continue
        if values:
            found[name] = sorted(set(values))

    for name in MUST_MARK:
        if name not in found:
            errors.append(f"no marked public minimum in {name}")

    all_values = {value for values in found.values() for value in values}
    if len(all_values) > 1:
        errors.append(f"public minimum disagrees: {found}")
    return errors, found


def regression_test():
    # Reproduce the exact failure mode: headline says 655, explanatory table
    # says 652. Both copies are marked, so publication must be blocked.
    fixture = (
        '<p><span data-figure="public-minimum">at least 655</span></p>'
        '<td data-figure="public-minimum">At least 652 civilian deaths</td>'
    )
    values = extract_marked_values(fixture)
    assert values == [655, 652], f"regression fixture was not fully read: {values}"
    assert len(set(values)) > 1, "stale duplicate figure was not detected"

    corrected = fixture.replace("652", "655")
    values = extract_marked_values(corrected)
    assert values == [655, 655] and len(set(values)) == 1, (
        f"matching duplicate figures were rejected: {values}"
    )


regression_test()

pages = {}
for name in PAGES:
    path = Path(name)
    pages[name] = path.read_text(encoding="utf-8") if path.is_file() else ""

errors, found = check_pages(pages)
for error in errors:
    print(f"::error::{error}")
if not errors:
    print(f"Publication gate passed: {found}; stale-figure regression test passed")
sys.exit(1 if errors else 0)
