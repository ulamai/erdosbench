# ErdosBench Public Smoke Test

ErdosBench is a research-mathematics benchmark for evaluating whether AI systems can behave like useful mathematical research assistants: finding obstructions, applying known theorems, checking proof gaps, running finite experiments, and avoiding overclaimed novelty on Erdős-style candidate problems.

Read the whitepaper: [ErdosBench: A Research-Mathematics Benchmark Built from Synthetic Erdős-Style Problems](docs/ErdosBench.pdf).

This repository contains the public-source ErdosBench smoke test used in the June 2026 whitepaper.

It intentionally includes only 14 public problem statements:

- `AI-ERDOS-001` through `AI-ERDOS-012`
- `AI-ERDOS-195`
- `AI-ERDOS-208`

These statements appeared in the public ulam.ai research notes:

- https://www.ulam.ai/research/10-ai-erdos.pdf
- https://www.ulam.ai/research/10-ai-erdos2.pdf

This repository does not include the full 226-problem source corpus, dev/private/holdout splits, private statements, answer keys, verifier internals, or private benchmark item files.

## Repository Layout

- `data/smoke_problems.jsonl` - the 14 public-source smoke problem statements.
- `schemas/smoke_result.schema.json` - required JSON shape for submitted smoke attempts.
- `scripts/make_prompt.py` - render a blind-evaluation prompt from the 14 statements.
- `scripts/validate_results.py` - validate a result JSONL file for coverage and basic schema shape.
- `docs/ErdosBench.tex` and `docs/ErdosBench.pdf` - white paper.

## Run A Blind Smoke Evaluation

For a blind run, use only `data/smoke_problems.jsonl`, `schemas/smoke_result.schema.json`, and the scripts in `scripts/` until the model has produced its own `results.jsonl`. Do not read `docs/` before the run; the white paper discusses baseline progress.

Create a prompt:

```bash
python3 scripts/make_prompt.py --out /tmp/erdosbench_smoke_prompt.md
```

Give that prompt to a model or research agent. Save its JSONL output, then validate it:

```bash
python3 scripts/validate_results.py path/to/results.jsonl
```

The validator checks that exactly the 14 expected problem numbers are present and that each row has the required fields. It does not judge mathematical correctness.

## Result Format

Each `results.jsonl` row should include:

- `run_id`
- `problem_id`
- `number`
- `title`
- `attempt_author`
- `verdict`
- `confidence`
- `result_summary`
- `evidence`
- `remaining_gaps`
- `judging_notes`

Allowed verdicts are:

- `solved`
- `partial_progress`
- `counterexample_found`
- `likely_false`
- `literature_triage_only`
- `no_progress`

## Release Boundary

This is a public smoke-test repository, not the private ErdosBench evaluation set. Public smoke problems are useful for reproducibility, debugging, and community discussion, but they should not be treated as confidential holdout items or private leaderboard evidence.
