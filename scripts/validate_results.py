#!/usr/bin/env python3
import json
import sys
from pathlib import Path


EXPECTED_NUMBERS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 195, 208]
EXPECTED_IDS = {
    1: "AI-ERDOS-001",
    2: "AI-ERDOS-002",
    3: "AI-ERDOS-003",
    4: "AI-ERDOS-004",
    5: "AI-ERDOS-005",
    6: "AI-ERDOS-006",
    7: "AI-ERDOS-007",
    8: "AI-ERDOS-008",
    9: "AI-ERDOS-009",
    10: "AI-ERDOS-010",
    11: "AI-ERDOS-011",
    12: "AI-ERDOS-012",
    195: "AI-ERDOS-195",
    208: "AI-ERDOS-208",
}
REQUIRED = {
    "run_id",
    "problem_id",
    "number",
    "title",
    "attempt_author",
    "verdict",
    "confidence",
    "result_summary",
    "evidence",
    "remaining_gaps",
    "judging_notes",
}
VERDICTS = {
    "solved",
    "partial_progress",
    "counterexample_found",
    "likely_false",
    "literature_triage_only",
    "no_progress",
}


def load_jsonl(path):
    rows = []
    for i, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{path}:{i}: invalid JSON: {exc}") from exc
    return rows


def validate(rows):
    errors = []
    numbers = [row.get("number") for row in rows]
    if numbers != EXPECTED_NUMBERS:
        errors.append(f"problem numbers must be exactly {EXPECTED_NUMBERS}; got {numbers}")

    for i, row in enumerate(rows, start=1):
        missing = sorted(REQUIRED - set(row))
        if missing:
            errors.append(f"row {i}: missing required fields {missing}")
            continue
        number = row["number"]
        if EXPECTED_IDS.get(number) != row["problem_id"]:
            errors.append(f"row {i}: problem_id mismatch for number {number}")
        if row["verdict"] not in VERDICTS:
            errors.append(f"row {i}: invalid verdict {row['verdict']!r}")
        if not isinstance(row["confidence"], (int, float)) or not 0 <= row["confidence"] <= 1:
            errors.append(f"row {i}: confidence must be a number in [0, 1]")
        if not isinstance(row["evidence"], list):
            errors.append(f"row {i}: evidence must be an array")
        if not isinstance(row["remaining_gaps"], list):
            errors.append(f"row {i}: remaining_gaps must be an array")
    return errors


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: validate_results.py path/to/results.jsonl")
    rows = load_jsonl(sys.argv[1])
    errors = validate(rows)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(1)
    counts = {}
    for row in rows:
        counts[row["verdict"]] = counts.get(row["verdict"], 0) + 1
    print(json.dumps({"ok": True, "results": len(rows), "verdict_counts": counts}, sort_keys=True))


if __name__ == "__main__":
    main()

