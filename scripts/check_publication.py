#!/usr/bin/env python3
"""Publication gate: fail only if a key page is unusable or the headline minimum disagrees.

Mark each current headline copy with data-figure=public-minimum.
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
MARKER = re.compile(r'data-figure="?public-minimum"?')
VALUE = re.compile(r'data-figure="?public-minimum"?[^>]*>\s*(?:≥|&ge;|at least )?\s*([\d,]+)', re.I)

errors, found = [], {}
for name in PAGES:
    path = Path(name)
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    if len(text) < 500:
        errors.append(f"missing or empty page: {name}")
    values = VALUE.findall(text)
    if len(values) != len(MARKER.findall(text)):
        errors.append(f"a marked public minimum has no readable number in {name}")
    if values:
        found[name] = sorted({value.replace(",", "") for value in values})

for name in MUST_MARK:
    if name not in found:
        errors.append(f"no marked public minimum in {name}")
if len({value for values in found.values() for value in values}) > 1:
    errors.append(f"public minimum disagrees: {found}")

for error in errors:
    print(f"::error::{error}")
if not errors:
    print(f"Publication gate passed: {found}")
sys.exit(1 if errors else 0)
