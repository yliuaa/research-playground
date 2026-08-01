"""Unified CLI entry point.

Thin dispatcher over the per-module CLIs so a single reproducible command
line (`python main.py <command> ...`) replaces remembering which
`python -m package.module` path each step lives under. Add new commands
here as `benchmark/harness/` grows (prepare/generate/export/etc). Each
command still has its own full flag set — run `python main.py <command> --help`.
"""

from __future__ import annotations

import importlib
import sys

import utils  # noqa: F401  (loads .env as a side effect before any command runs)

COMMANDS = {
    "run": "benchmark.harness.run",
    "train": "train",
}


def _print_usage() -> None:
    print("usage: python main.py <command> [args...]", file=sys.stderr)
    print("\ncommands:", file=sys.stderr)
    for name, module in sorted(COMMANDS.items()):
        print(f"  {name:12s} -> python -m {module}", file=sys.stderr)


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help") or sys.argv[1] not in COMMANDS:
        _print_usage()
        return 0 if len(sys.argv) >= 2 and sys.argv[1] in ("-h", "--help") else 1

    command = sys.argv[1]
    module_name = COMMANDS[command]
    sys.argv = [module_name, *sys.argv[2:]]
    module = importlib.import_module(module_name)
    return module.main()


if __name__ == "__main__":
    raise SystemExit(main())
