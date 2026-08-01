# [PROJECT NAME]

### [One-line pitch — what this project does and why]

**Status:** [source of truth as of DATE]. This file is the single living
reference — pitch, scope, and current state in one place. Update it, not
just the code, whenever positioning, scope, or dataset ownership changes.
Keep it short; link out to `explorations/*/*.md` for detailed evidence
rather than duplicating findings here.

<!-- Delete this comment block once the sections below have real content. -->

## Core goal

[The research question this project answers, in 2-3 sentences.]

## Scope

**What this is:** [the one-paragraph statement of the core contribution —
what it does, where it sits relative to adjacent systems.]

**What this explicitly is not:** [non-goals, stated explicitly — this
prevents scope creep. Not "future work"; things deliberately not claimed.]

## Method

[What a "method" concretely means for this project. Every method in
`methods/` implements one contract — see `methods/README.md` for the
interface (`MethodInput` / `MethodResult` / `Method.run`).]

## Datasets

[One row per benchmark, own separate score — see `benchmark/README.md`
for the per-benchmark code convention.]

| Benchmark | Measures | Status |
|---|---|---|

## Hypothesis and evidence

**Hypothesis:** [what you expect to be true, stated so it can be falsified.]

**Evidence so far:** [link to `explorations/` write-ups as they exist —
one or two sentences per finding plus a link, not a restatement.]

## Repository layout

```text
methods/              Methodology only — the unified Method.run(MethodInput)
                      -> MethodResult contract. No benchmark/eval imports.
benchmark/            All dataset/benchmark/evaluation code and data:
                        harness/        shared run.py (+ prepare/generate/
                                        export as you add them)
                        <name>/         per-benchmark adapters/metrics
                        raw/ processed/ downloaded and normalized data (gitignored)
explorations/         Smaller, hypothesis-validating experiments, one subfolder each.
                        outputs/<run>/  raw run outputs (gitignored), by run
                                        name, not by exploration.
experiments/          Formalized exp-k-* experiments intended for the paper.
                        outputs/<run>/  same run-named convention.
main.py / utils.py    Unified CLI entry point and shared settings.
train.py              Training entry point (placeholder until a modeling
                      approach is decided — see the file's docstring).
tests/                Contract and adapter tests.
scripts/              Shell helpers, added as needed.
```

Gitignored, nothing here is committed: `benchmark/{raw,processed}/`
(downloaded/normalized inputs), `explorations/outputs/` and
`experiments/outputs/` (raw run outputs), `checkpoints/` (trained
weights), `logs/` (server/process logs — infra, kept separate from
`outputs/` because it isn't evaluation evidence).

## Quickstart

```bash
uv sync --group dev   # or: pip install -e ".[dev]" if you're not using uv
uv run pytest         # passes on a fresh clone — dummy_method + dummy_task
                       # exercise the whole pipeline end to end

python main.py run \
  --method methods.dummy_method:PassThroughMethod \
  --input benchmark/processed/dummy_task.jsonl \
  --output explorations/outputs/dummy_dry.jsonl \
  --dry-run
```

`python main.py` with no arguments lists every available command.
Configuration and credentials belong in an ignored root `.env`, loaded
automatically by `main.py`/`train.py` via `utils.py` (e.g. `OPENAI_API_KEY=...`).

## Action items

Ordered by priority. Cheap, de-risking probes before scaling any expensive
data synthesis or training run.

- [ ]

## Open questions log

*(Append with a date; don't delete resolved ones — mark resolved in place.)*

- **[DATE]** — Opened: [question].
