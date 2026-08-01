"""Reference method: delete once a real method exists.

Kept as a worked example of the contract and as something
`benchmark/harness/run.py` and the tests can exercise on a fresh clone.
"""

from __future__ import annotations

from .base import MethodInput, MethodResult


class PassThroughMethod:
    """Returns the context unchanged. The simplest thing satisfying the contract."""

    def run(self, method_input: MethodInput) -> MethodResult:
        return MethodResult(
            output=method_input.context,
            metadata={"method": "pass_through"},
        )
