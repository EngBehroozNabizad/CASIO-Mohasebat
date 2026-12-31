import builtins
import contextlib
import io
import unittest
from unittest.mock import patch

import T02UI


class TestT02ManualInput(unittest.TestCase):
    def test_cantilever_manual_entry(self):
        answers = iter([
            "2", "0", "0", "3", "0",
            "1", "1", "2", "200000000000", "0.02", "0.000008",
            "y", "n", "n",
            "111", "0", "0", "0",
            "000", "0", "-1200", "0",
            "0",
            "4"
        ])
        output = io.StringIO()
        with patch.object(builtins, "input", side_effect=lambda prompt="": next(answers)):
            with contextlib.redirect_stdout(output):
                result = T02UI.run()
        self.assertIsNotNone(result)
        self.assertAlmostEqual(result["displacements"][2][1], -0.00675, places=8)
        self.assertAlmostEqual(result["displacements"][2][2], -0.003375, places=8)
        self.assertIn("ANALYSIS COMPLETE", output.getvalue())
        self.assertIn("MEMBER 1", output.getvalue())

    def test_dof_parser_rejects_invalid_values_then_accepts(self):
        answers = iter(["12x", "101"])
        with patch.object(builtins, "input", side_effect=lambda prompt="": next(answers)):
            value = T02UI._read_dofs("DOF: ")
        self.assertEqual(value, (True, False, True))


if __name__ == "__main__":
    unittest.main()
