"""Summarise the validation matrix: counts per label, per domain and per architecture.

Usage:  python scripts/summary.py
Needs only the Python standard library.
"""
import csv
from collections import Counter
from pathlib import Path

DOMAINS = ["HCI", "VR_AR", "Sports", "Healthcare", "Surveillance"]
LABELS = ["Validated", "Partial", "Gap"]

path = Path(__file__).resolve().parent.parent / "data" / "validation_matrix.csv"
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

total = Counter()
by_domain = {d: Counter() for d in DOMAINS}
for row in rows:
    for d in DOMAINS:
        label = row[d].strip()
        if label not in LABELS:
            raise ValueError(f"{row['architecture']} / {d}: unknown label {label!r}")
        total[label] += 1
        by_domain[d][label] += 1

cells = len(rows) * len(DOMAINS)
print(f"{len(rows)} architectures x {len(DOMAINS)} domains = {cells} cells")
print("Overall: " + ", ".join(f"{k} {total[k]}" for k in LABELS))

print("\nBy domain:")
for d in DOMAINS:
    c = by_domain[d]
    print(f"  {d:<13}" + "  ".join(f"{k} {c[k]:>2}" for k in LABELS))

all_gap = [r["architecture"] for r in rows if all(r[d] == "Gap" for d in DOMAINS)]
full = [r["architecture"] for r in rows if all(r[d] == "Validated" for d in DOMAINS)]
print(f"\nArchitectures with no evidence in any domain ({len(all_gap)}): " + ", ".join(all_gap))
print(f"Architectures validated in all five domains ({len(full)}): " + (", ".join(full) or "none"))
