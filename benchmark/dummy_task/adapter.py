"""Reference benchmark adapter: delete once a real benchmark exists.

A real adapter reads a benchmark's native raw format (parquet/json/etc,
under benchmark/raw/<name>/) and yields EvaluationCase. This one just
yields three hardcoded toy cases, so the harness and tests have something
to run against on a fresh clone.
"""

from __future__ import annotations

from typing import Iterator

from benchmark.harness.schema import EvaluationCase

_TOY_CASES = [
    ("What color is the sky?", "The sky is blue on a clear day.", "blue"),
    ("What is 2+2?", "Two plus two equals four.", "four"),
    ("Where is the Eiffel Tower?", "The Eiffel Tower is in Paris.", "Paris"),
]


def dummy_task_cases() -> Iterator[EvaluationCase]:
    for index, (query, context, answer) in enumerate(_TOY_CASES):
        yield EvaluationCase(
            benchmark="dummy_task",
            case_id=f"dummy_task:{index:04d}",
            query=query,
            context=context,
            labels={"answer": answer},
        )
