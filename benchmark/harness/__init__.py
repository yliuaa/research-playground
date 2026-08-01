"""Shared, benchmark-agnostic evaluation runner. See benchmark/README.md."""

from .schema import EvaluationCase, read_cases, write_cases

__all__ = ["EvaluationCase", "read_cases", "write_cases"]
