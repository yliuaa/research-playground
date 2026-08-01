from __future__ import annotations

import unittest

from methods import MethodInput, PassThroughMethod


class MethodContractTests(unittest.TestCase):
    def test_pass_through_returns_context_unchanged(self):
        result = PassThroughMethod().run(MethodInput(query="q", context="c"))
        self.assertEqual(result.output, "c")

    def test_method_input_rejects_non_string_context(self):
        with self.assertRaises(TypeError):
            MethodInput(query="q", context=None)


if __name__ == "__main__":
    unittest.main()
