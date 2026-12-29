#!/usr/bin/env python3
"""Task 03 - simulated sensor logic validator.
Uses only supplied fictional practice data and clearly labeled synthetic tests.
"""
import argparse
import csv
from pathlib import Path

REQUIRED_FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]

def classify(row):
    # Do not silently replace missing fields.
    missing = [field for field in REQUIRED_FIELDS if row.get(field) is None or str(row.get(field)).strip() == ""]
    if missing:
        return "MISSING_REQUIRED_FIELD", "Missing: " + ", ".join(missing)

    try:
        value = float(row["value"])
        threshold = float(row["threshold"])
    except (TypeError, ValueError):
        return "INVALID_NUMERIC_VALUE", "value and threshold must be numeric"

    # Assumption: fictional sensor values are non-negative.
    if value < 0 or threshold < 0:
        return "INVALID_NEGATIVE_VALUE", "Negative value/threshold violates documented simulation constraint"

    # Assumption: a reading greater than its row threshold is out of range.
    if value > threshold:
        return "OUT_OF_RANGE_ABOVE_THRESHOLD", f"value {value:g} exceeds threshold {threshold:g}"

    return "WITHIN_THRESHOLD", f"value {value:g} is at or below threshold {threshold:g}"

def run(input_path, output_path):
    with open(input_path, newline="", encoding="utf-8-sig") as src:
        reader = csv.DictReader(src)
        missing_columns = [c for c in REQUIRED_FIELDS if c not in (reader.fieldnames or [])]
        if missing_columns:
            raise ValueError("Input missing required columns: " + ", ".join(missing_columns))
        rows = list(reader)

    output_fields = REQUIRED_FIELDS + ["logic_result", "reason"]
    with open(output_path, "w", newline="", encoding="utf-8") as dst:
        writer = csv.DictWriter(dst, fieldnames=output_fields)
        writer.writeheader()
        for row in rows:
            result, reason = classify(row)
            writer.writerow({**{k: row.get(k, "") for k in REQUIRED_FIELDS},
                             "logic_result": result, "reason": reason})
    return len(rows)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Validate simulated sensor samples.")
    parser.add_argument("--input", default="practice-data-original.csv")
    parser.add_argument("--output", default="test-results.csv")
    args = parser.parse_args()
    count = run(args.input, args.output)
    print(f"Processed {count} records. Output: {args.output}")
