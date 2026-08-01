# Benchmark

All dataset, benchmark, and evaluation code and data lives here, organized
so a new benchmark is always the same shape to add and to read.

```text
benchmark/
  harness/          shared, benchmark-agnostic: schema.py (case format),
                     run.py (apply a method, optionally call a downstream
                     model). Add prepare.py/generate.py/export.py here as
                     your project needs a real download step, multi-stage
                     generation, or native-evaluator export — don't stub
                     them out before you need them.
  <benchmark_name>/  one folder per benchmark
  raw/<benchmark_name>/       downloaded, untouched (gitignored)
  processed/                  normalized EvaluationCase JSONL (gitignored)
```

## Per-benchmark file naming convention

- `adapter.py` — raw format -> `EvaluationCase` (always present).
- `export.py` — harness results -> a native evaluator's expected input
  format, if the benchmark has an official scorer that wants its own shape.
- `metrics.py` — pure, dependency-free scoring functions.
- The benchmark's own CLI entry point that calls `metrics.py`: name it
  `experiment.py` if it drives an LLM-judge endpoint, `score.py` if scoring
  is deterministic and needs no model call. A benchmark with neither either
  has no local scorer (official scoring runs externally) or `metrics.py`
  alone is enough.

`dummy_task/adapter.py` is a worked example (three hardcoded toy cases) —
delete it once a real benchmark exists, or keep it as a fast smoke-test
fixture if that's useful.

## Adding a benchmark

1. `benchmark/<name>/adapter.py`: a `<name>_cases(path) -> Iterator[EvaluationCase]`.
2. Wire it into `harness/prepare.py` once you have one (a real download +
   normalize step), or call the adapter directly for now.
3. Run a method over it — see the root README's Quickstart for the `run` command.

## Reporting discipline

If you add more than one benchmark, report each one's score separately —
don't combine multiple benchmarks into one blended number unless you have
an explicit, stated reason to.
