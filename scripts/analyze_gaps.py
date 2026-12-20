#!/usr/bin/env python3
"""Analyze pain-point opportunity gaps in paid Chrome Extensions & US Paid iOS Apps."""
import csv, sys
from collections import Counter

path = sys.argv[1] if len(sys.argv) > 1 else "data/sample-30-paid-extensions-ios-apps.csv"
with open(path, newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))

print(f"Total rows: {len(rows)}")
print("By platform:", dict(Counter(r["platform"] for r in rows)))
gaps = [r for r in rows if float(r["rating"] or 5) < 4.2]
print(f"\nHigh pain-point gaps (<4.2★ with proven paid demand): {len(gaps)}")
for r in sorted(gaps, key=lambda x: int(x["rating_count"] or 0), reverse=True)[:10]:
    print(f"  - [{r['platform']}] {r['name']} | {r['rating']}★ ({r['rating_count']} ratings) | {r['monetization']}")
