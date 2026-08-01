"""The unified method contract.

Every method in this package implements one shape: `run(MethodInput) ->
MethodResult`. Nothing outside `methods/` (no benchmark labels, gold
answers, or judge output) may be passed into `MethodInput` — a method must
be evaluable without knowing which benchmark or case it's being run
against. Keep this file stable; extend `metadata` rather than adding new
required fields when a specific method needs extra provenance.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, Protocol


@dataclass(frozen=True)
class MethodInput:
    query: str
    context: str
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.query, str) or not isinstance(self.context, str):
            raise TypeError("query and context must be strings")


@dataclass(frozen=True)
class MethodResult:
    output: str
    metadata: Mapping[str, Any] = field(default_factory=dict)


class Method(Protocol):
    def run(self, method_input: MethodInput) -> MethodResult: ...
