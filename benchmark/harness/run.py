"""Run a method (and optionally a downstream OpenAI-compatible model) over cases."""

from __future__ import annotations

import argparse
import importlib
import json
import os
import time
from pathlib import Path
from typing import Any

from methods.base import MethodInput

from .schema import read_cases


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument(
        "--method", default="methods.dummy_method:PassThroughMethod",
        help="MODULE:ATTRIBUTE, e.g. methods.my_method:MyMethod",
    )
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--model", help="downstream OpenAI-compatible model, omit for --dry-run")
    parser.add_argument("--base-url")
    parser.add_argument("--api-key", default=os.environ.get("OPENAI_API_KEY", "EMPTY"))
    parser.add_argument("--max-tokens", type=int, default=512)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--dry-run", action="store_true")
    return parser


def load_method(spec: str) -> Any:
    module_name, separator, attribute_name = spec.partition(":")
    if not separator:
        raise ValueError("--method must use MODULE:ATTRIBUTE syntax")
    value = getattr(importlib.import_module(module_name), attribute_name)
    method = value() if isinstance(value, type) else value
    if not callable(getattr(method, "run", None)):
        raise TypeError(f"{spec} does not provide run(MethodInput)")
    return method


def main() -> int:
    args = build_parser().parse_args()
    if not args.dry_run and not args.model:
        raise SystemExit("--model is required unless --dry-run is set")

    client = None
    if not args.dry_run:
        from openai import OpenAI

        client = OpenAI(api_key=args.api_key, base_url=args.base_url)

    method = load_method(args.method)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with args.output.open("w", encoding="utf-8") as destination:
        for case in read_cases(args.input):
            if args.limit and count >= args.limit:
                break
            started = time.perf_counter()
            result = method.run(MethodInput(
                query=case.query,
                context=case.context,
                metadata={"benchmark": case.benchmark, "case_id": case.case_id},
            ))
            method_elapsed = time.perf_counter() - started

            response_text = None
            if client is not None:
                # Customize this prompt for your project's actual task shape.
                messages = [
                    {"role": "user", "content": f"{case.query}\n\n{result.output}"}
                ]
                response = client.chat.completions.create(
                    model=args.model,
                    messages=messages,
                    temperature=args.temperature,
                    max_tokens=args.max_tokens,
                )
                response_text = response.choices[0].message.content or ""

            row: dict[str, Any] = {
                "benchmark": case.benchmark,
                "case_id": case.case_id,
                "query": case.query,
                "raw_context": case.context,
                "method_output": result.output,
                "method_metadata": dict(result.metadata),
                "response": response_text,
                "labels": dict(case.labels),
                "generation_metadata": {"model": args.model, "method": args.method},
                "method_elapsed_seconds": method_elapsed,
            }
            destination.write(json.dumps(row, ensure_ascii=False) + "\n")
            count += 1
    print(f"wrote {count} results to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
