# Methods

This package holds **only** methodology: the things you're actually
building and want to compare against each other. It must not import
anything from `benchmark/` — a method should be runnable without knowing
which benchmark or case it's being evaluated against.

## The contract

```python
from methods import MethodInput, MethodResult

result = my_method.run(MethodInput(
    query="the current task/question",
    context="whatever input the method operates on",
    metadata={"optional": "audit provenance, never required for the decision"},
))
result.output    # what a downstream consumer (or the harness) uses next
result.metadata  # method name/version/diagnostics — not required to interpret output
```

No benchmark labels, gold answers, or judge output may reach `MethodInput`.
`metadata` is for provenance only, never for information the method needs
to make its decision.

## Adding a method

One module per method. Some methods will legitimately need extra
constructor arguments (model name, thresholds, etc.) — that's fine, keep
those as `__init__` parameters with env-var-driven defaults (see
`dummy_method.py` for the minimal shape; a real method calling an LLM
should read its model/base-url/api-key from `os.environ` the way
`utils.py` documents, not take them from `MethodInput`).

```python
from methods.base import MethodInput, MethodResult


class MyMethod:
    def run(self, method_input: MethodInput) -> MethodResult:
        # apply the method here
        return MethodResult(output=method_input.context, metadata={"method": "my_method", "version": 1})
```

Load it via `--method methods.my_method:MyMethod` — see the root README's
Quickstart for the full `run` command.

Delete `dummy_method.py` and its test once a real method exists — it's a
worked example, not something to keep around as a baseline unless it's
actually useful as one (a pass-through/no-op control often is).
