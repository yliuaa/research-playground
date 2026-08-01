from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from benchmark.dummy_task.adapter import dummy_task_cases
from benchmark.harness.run import load_method, main
from benchmark.harness.schema import EvaluationCase, read_cases, write_cases


class SchemaRoundTripTests(unittest.TestCase):
    def test_write_then_read_preserves_cases(self):
        cases = list(dummy_task_cases())
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "cases.jsonl"
            count = write_cases(path, cases)
            self.assertEqual(count, 3)
            round_tripped = list(read_cases(path))
        self.assertEqual([c.case_id for c in round_tripped], [c.case_id for c in cases])

    def test_case_rejects_unsupported_schema_version(self):
        with self.assertRaises(ValueError):
            EvaluationCase(benchmark="b", case_id="1", query="q", context="c", schema_version=99)


class LoadMethodTests(unittest.TestCase):
    def test_loads_pass_through_by_module_attribute_spec(self):
        method = load_method("methods.dummy_method:PassThroughMethod")
        self.assertTrue(callable(method.run))

    def test_rejects_spec_without_colon(self):
        with self.assertRaises(ValueError):
            load_method("methods.dummy_method")


class HarnessRunDryRunTests(unittest.TestCase):
    def test_dry_run_writes_one_row_per_case(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "dummy_task.jsonl"
            output_path = Path(directory) / "out.jsonl"
            write_cases(input_path, dummy_task_cases())

            import sys

            argv = sys.argv
            sys.argv = [
                "run", "--input", str(input_path), "--output", str(output_path), "--dry-run",
            ]
            try:
                self.assertEqual(main(), 0)
            finally:
                sys.argv = argv

            rows = [json.loads(line) for line in output_path.read_text().splitlines()]
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[0]["method_output"], rows[0]["raw_context"])


if __name__ == "__main__":
    unittest.main()
