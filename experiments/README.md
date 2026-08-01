# Formalized experiments

The experiments you intend to report in the paper — a higher bar than
`../explorations/`, which is for hypothesis-validating side quests and
methodology exploration.

## Convention

Each experiment gets its own subfolder named `exp-k-<short-slug>/`, `k`
increasing in the order experiments were started (not necessarily the order
they'll appear in the paper). Inside each subfolder:

- `spec.md` — written by hand before or alongside the run: what's being
  tested, the hypothesis, the exact configuration, and what would count as
  evidence for or against the hypothesis.
- Evidence (results tables, figures, scripts used to produce them) — added
  as the experiment runs, and committed since it's the summarized record
  the spec references.

Raw run outputs (generations, per-case JSONL, logs) are **not** kept inside
`exp-k-*/` — they live in `outputs/<run-name>/` (gitignored), a sibling of
the `exp-k-*/` folders, named by run, not by experiment. A single run is
often analyzed by more than one `exp-k-*` spec (and sometimes by an
`../explorations/` write-up too), so ownership isn't 1:1 with a subfolder;
`spec.md` should just point at the run-name(s) under `outputs/` it draws
on.

Nothing here yet — the first `exp-k-*` folder should be added once a
finding from `../explorations/` is ready to be promoted to a paper-track
experiment.
