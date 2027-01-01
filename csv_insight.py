"""CSV Insight Studio core: profile a CSV file with zero dependencies.

Reports row/column counts, duplicate rows, and per-column type inference,
missing values, unique counts, and numeric summary statistics.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import statistics
import sys
from collections import Counter


def _is_number(value: str) -> bool:
    try:
        float(value.replace(",", ""))
        return True
    except ValueError:
        return False


def profile_csv(text: str) -> dict:
    reader = csv.reader(io.StringIO(text))
    rows = [row for row in reader if any(cell.strip() for cell in row)]
    if not rows:
        return {"rows": 0, "columns": 0, "duplicate_rows": 0, "column_profiles": []}

    header = [h.strip() or f"column_{i + 1}" for i, h in enumerate(rows[0])]
    data = rows[1:]
    width = len(header)
    data = [(row + [""] * width)[:width] for row in data]

    seen = Counter(tuple(row) for row in data)
    duplicate_rows = sum(count - 1 for count in seen.values() if count > 1)

    profiles = []
    for idx, name in enumerate(header):
        values = [row[idx].strip() for row in data]
        present = [v for v in values if v != ""]
        numeric = [float(v.replace(",", "")) for v in present if _is_number(v)]
        is_numeric = bool(present) and len(numeric) == len(present)
        profile = {
            "name": name,
            "type": "number" if is_numeric else "text",
            "missing": len(values) - len(present),
            "unique": len(set(present)),
            "top_values": [
                {"value": value, "count": count}
                for value, count in Counter(present).most_common(3)
            ],
        }
        if is_numeric:
            profile["min"] = min(numeric)
            profile["max"] = max(numeric)
            profile["mean"] = round(statistics.fmean(numeric), 4)
            profile["median"] = statistics.median(numeric)
        profiles.append(profile)

    return {
        "rows": len(data),
        "columns": width,
        "duplicate_rows": duplicate_rows,
        "column_profiles": profiles,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Profile a CSV file.")
    parser.add_argument("path", nargs="?", help="CSV file path; omit to read stdin")
    args = parser.parse_args(argv)
    text = open(args.path, encoding="utf-8-sig").read() if args.path else sys.stdin.read()
    print(json.dumps(profile_csv(text), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
