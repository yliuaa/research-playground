"""Versioned JSONL case format shared by every benchmark adapter."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterable, Iterator, Mapping

SCHEMA_VERSION = 1


@dataclass(frozen=True)
class EvaluationCase:
    """One benchmark-native case, normalized to the method boundary.

    `labels` (gold answers, expected actions, judge rubrics) exists for
    scoring after the fact — it must never be read by a method or passed
    into `MethodInput`.
    """

    benchmark: str
    case_id: str
    query: str
    context: str
    labels: Mapping[str, Any] = field(default_factory=dict)
    metadata: Mapping[str, Any] = field(default_factory=dict)
    schema_version: int = SCHEMA_VERSION

    def __post_init__(self) -> None:
        if self.schema_version != SCHEMA_VERSION:
            raise ValueError(f"unsupported schema version: {self.schema_version}")


def write_cases(path: Path, cases: Iterable[EvaluationCase]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", encoding="utf-8") as destination:
        for case in cases:
            destination.write(json.dumps(asdict(case), ensure_ascii=False) + "\n")
            count += 1
    return count


def read_cases(path: Path) -> Iterator[EvaluationCase]:
    with path.open(encoding="utf-8") as source:
        for line in source:
            if not line.strip():
                continue
            yield EvaluationCase(**json.loads(line))
