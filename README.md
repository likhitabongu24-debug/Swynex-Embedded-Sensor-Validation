# Task 03 - Test Sensor Logic

## Project context
This is a simulated sensor-monitor practice project for the Swynex Technologies Embedded Systems Internship. The supplied inputs are fictional practice data, not real client or production data.

## Files
- `practice-data-original.csv` - unchanged supplied 24-record practice input.
- `data-dictionary-original.csv` - unchanged supplied field guide.
- `mock-input-original.json` - unchanged supplied mock input.
- `validation-template-original.csv` - unchanged supplied validation template.
- `sensor_validator.py` - Python validation logic.
- `test-results.csv` - output for all supplied practice records.
- `synthetic-validation-inputs.csv` - clearly labeled test inputs, including missing and negative-value cases.
- `validation-evidence.csv` - expected versus observed results and evidence for four test cases.
- `run-log.txt` - execution summary and validation outcomes.

## Fields and input handling
The input fields are `sample_id`, `timestamp`, `sensor`, `value`, `threshold`, and `status`. The data dictionary describes the values as fictional practice values and does not define physical units or sensor-specific physical operating ranges. Therefore, no physical units or real-world operating limits are invented. Original field names and source values are retained in the output; missing values are not silently filled.

## Assumptions and decisions
1. A record with any required field blank is classified as `MISSING_REQUIRED_FIELD`.
2. `value` and `threshold` must be numeric.
3. For this simulation only, negative `value` or `threshold` is treated as an invalid constraint violation. This is a documented software assumption, not a physical sensor specification.
4. A reading where `value > threshold` is classified as `OUT_OF_RANGE_ABOVE_THRESHOLD`; a reading at or below the threshold is `WITHIN_THRESHOLD`.
5. The original `status` field is preserved and is not rewritten by the validator.
6. The threshold comparison is a relative test against each row's supplied threshold, not a claim about physical operating limits.

## Setup and reproduction
Requires Python 3. No third-party packages are needed.

Run from this folder:
```bash
python sensor_validator.py --input practice-data-original.csv --output test-results.csv
```

The program checks required columns, reads each record, classifies it, and writes a separate output CSV. It does not modify the original input.

## Validation
Four validation cases are recorded in `validation-evidence.csv`:
- Normal supplied record.
- Synthetic missing-value record.
- Supplied record whose value exceeds its threshold.
- Synthetic negative-value constraint violation.

A test is marked PASS only when the observed classification matches the expected classification.

## Limitations
- This is a software-only simulation; no physical sensor or hardware was connected.
- The supplied dictionary does not specify units or physical sensor ranges.
- The negative-value rule is an explicit test assumption for this exercise.
- Threshold logic is intentionally simple and does not model calibration, noise, timing faults, or sensor-specific safety limits.
