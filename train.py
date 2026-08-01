"""Training entry point.

Status: placeholder. Dataset loading is a real, minimal JSONL reader;
the trainer call is not implemented — wire up a standard recipe (e.g. TRL's
SFTTrainer, or whatever fits your modeling choice) once you have an
assembled train/val/test split to point it at.

If the training *method* itself becomes a research contribution (a novel
loss, a custom RL loop, self-play, etc.), that belongs in `methods/` as a
dedicated trainer module instead of here — this script is deliberately the
boring, standard-recipe path, for when training is a means, not the novelty.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import utils  # noqa: F401  (loads .env as a side effect)

DEFAULT_BASE_MODEL = "REPLACE_ME"


def read_training_rows(path: Path) -> list[dict[str, Any]]:
    """Expects one JSON object per line with at least `input` and `target` keys.

    Replace this with a real schema (mirroring `benchmark/harness/schema.py`'s
    pattern: a frozen dataclass + read/write helpers) once your training
    data has a fixed shape worth validating.
    """
    rows = []
    with path.open(encoding="utf-8") as source:
        for line in source:
            if not line.strip():
                continue
            row = json.loads(line)
            if "input" not in row or "target" not in row:
                raise ValueError(f"row missing input/target: {row}")
            rows.append(row)
    return rows


def train(args: argparse.Namespace) -> int:
    rows = read_training_rows(args.input)
    print(f"loaded {len(rows)} training rows from {args.input}")
    raise NotImplementedError(
        "no trainer is wired up yet — this is a placeholder for a standard "
        "training recipe once the modeling approach is decided."
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="JSONL of {input, target} rows")
    parser.add_argument("--output-dir", type=Path, default=Path("checkpoints/run"))
    parser.add_argument("--base-model", default=DEFAULT_BASE_MODEL)
    parser.add_argument("--epochs", type=float, default=3.0)
    parser.add_argument("--learning-rate", type=float, default=1e-5)
    parser.add_argument("--batch-size", type=int, default=8)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    return train(args)


if __name__ == "__main__":
    raise SystemExit(main())
