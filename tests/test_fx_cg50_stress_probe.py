import contextlib
import io
import runpy
import unittest


class TestFxCg50StressProbe(unittest.TestCase):
    def test_controlled_larger_model_sweep(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            runpy.run_path("calculator/fx_cg50/T02STRESS.py")
        text = output.getvalue()
        self.assertIn("RESULT: 4 / 4", text)
        self.assertIn("ALL STRESS CASES PASSED", text)
        for count in (8, 12, 16, 20):
            self.assertIn("CASE: %d NODES: PASS" % count, text)


if __name__ == "__main__":
    unittest.main()
