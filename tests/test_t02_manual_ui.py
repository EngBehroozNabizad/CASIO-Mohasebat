import builtins
import contextlib
import io
import math
import unittest
from unittest.mock import patch

import T02UI


class TestT02ManualInput(unittest.TestCase):
    def test_cantilever_manual_entry(self):
        answers = iter([
            "2", "0", "0", "3", "0",
            "1", "1", "2", "200000000000", "0.02", "0.000008",
            "y", "n", "n",
            "0",
            "111", "0", "0", "0",
            "000", "0", "-1200", "0",
            "0", "0", "0", "0", "0",
            "1", "0"
        ])
        output = io.StringIO()
        with patch.object(builtins, "input",
                          side_effect=lambda prompt="": next(answers)):
            with contextlib.redirect_stdout(output):
                result = T02UI.run()
        self.assertIsNotNone(result)
        self.assertAlmostEqual(result["displacements"][2][1],
                               -0.00675, places=8)
        self.assertAlmostEqual(result["displacements"][2][2],
                               -0.003375, places=8)
        self.assertIn("ANALYSIS COMPLETE", output.getvalue())
        self.assertIn("FRAME END FORCES", output.getvalue())

    def test_autorun_policy_supports_fx_cg50_import_launch(self):
        self.assertTrue(T02UI._should_autorun("__main__", "cpython"))
        self.assertTrue(T02UI._should_autorun("T02UI", "micropython"))
        self.assertFalse(T02UI._should_autorun("T02UI", "cpython"))
    def test_runtime_detection_falls_back_when_sys_is_unavailable(self):
        real_import = builtins.__import__

        def import_without_sys(name, *args, **kwargs):
            if name == "sys":
                raise ImportError("sys module is unavailable")
            return real_import(name, *args, **kwargs)

        with patch("builtins.__import__", side_effect=import_without_sys):
            self.assertEqual(T02UI._runtime_name(), "micropython")

    def test_runtime_detection_keeps_cpython_identifiable(self):
        self.assertEqual(T02UI._runtime_name(), "cpython")

    def test_display_output_is_wrapped_to_21_columns(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            T02UI._say("THIS IS A LONG DISPLAY MESSAGE")
        lines = output.getvalue().splitlines()
        self.assertTrue(lines)
        self.assertLessEqual(max(len(line) for line in lines), 21)

    def test_dof_parser_rejects_invalid_values_then_accepts(self):
        answers = iter(["12x", "101"])
        with patch.object(builtins, "input",
                          side_effect=lambda prompt="": next(answers)):
            value = T02UI._read_dofs("DOF: ")
        self.assertEqual(value, (True, False, True))

    def test_extended_inputs_are_forwarded_to_solver_api(self):
        answers = iter([
            "2", "0", "0", "1", "0",
            "1", "1", "2", "200000000000", "0.02", "0.000008",
            "y", "n", "n",
            "1", "1", "2", "200000000000", "0.01",
            "111", "0", "0", "0",
            "000", "1", "0", "0",
            "0",
            "1", "2", "1", "100", "90",
            "1", "1", "2",
            "1", "1", "1", "1", "0.0001", "0.0002",
            "1", "1", "1", "0.001",
            "0"
        ])
        fake_result = {
            "displacements": {1: (0.0, 0.0, 0.0), 2: (0.0, 0.0, 0.0)},
            "reactions": {},
            "element_end_forces_local": [(0.0,) * 6],
            "truss_end_forces_local": [(0.0,) * 6],
            "spring_forces": [],
            "axial_force_indeterminate": [0]
        }
        output = io.StringIO()
        with patch.object(builtins, "input",
                          side_effect=lambda prompt="": next(answers)):
            with patch.object(T02UI, "analyze", return_value=fake_result) as solver:
                with contextlib.redirect_stdout(output):
                    result = T02UI.run()
        self.assertIs(result, fake_result)
        self.assertIn("NOT UNIQUE", output.getvalue())
        self.assertIn("FRAME 1", output.getvalue())
        args, kwargs = solver.call_args
        self.assertEqual(len(args[1]), 1)
        self.assertEqual(len(kwargs["truss_elements"]), 1)
        self.assertEqual(kwargs["springs"][0]["type"], "translational")
        self.assertAlmostEqual(kwargs["springs"][0]["angle_rad"], math.pi/2)
        self.assertEqual(kwargs["rigid_links"], [{"master": 1, "slave": 2}])
        self.assertEqual(kwargs["initial_deformations"][0]["member_type"],
                         "frame")
        self.assertEqual(kwargs["prescribed_displacements"][0]["dof"], "ux")


if __name__ == "__main__":
    unittest.main(verbosity=2)
