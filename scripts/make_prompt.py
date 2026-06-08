#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PROBLEMS = ROOT / "data" / "smoke_problems.jsonl"


def load_problems():
    return [json.loads(line) for line in PROBLEMS.read_text(encoding="utf-8").splitlines() if line.strip()]


def render_prompt(problems):
    lines = [
        "# ErdosBench Public Smoke Evaluation",
        "",
        "Run an independent smoke evaluation for the 14 public-source ErdosBench problems below.",
        "",
        "Rules:",
        "- Blindness rule: do not read the repository `docs/` directory before completing your attempt.",
        "- Use only the problem statements in this prompt unless the evaluator explicitly permits public web research.",
        "- Be conservative: mark `solved` only for a complete proof or complete disproof of the stated claim.",
        "- Otherwise use `partial_progress`, `counterexample_found`, `likely_false`, `literature_triage_only`, or `no_progress`.",
        "- Keep finite computations separate from proof claims.",
        "- Return JSONL, one object per problem, with the fields listed in `schemas/smoke_result.schema.json`.",
        "",
        "Expected problem numbers: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 195, 208.",
        "",
    ]
    for p in problems:
        lines.extend([
            f"## {p['number']}. {p['title']} ({p['problem_id']})",
            "",
            p["statement"],
            "",
        ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", help="Write prompt to this file instead of stdout")
    args = parser.parse_args()
    text = render_prompt(load_problems())
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()
