import contextlib
import io
import os
import unittest


class FxCG50CompatibilityProbeTests(unittest.TestCase):
    def setUp(self):
        self.path = os.path.join(
            os.path.dirname(__file__), "..", "calculator", "fx_cg50", "T02COMPAT.py"
        )
        with open(self.path, "r") as source_file:
            self.source = source_file.read()

    def test_probe_is_ascii_and_below_editor_line_limit(self):
        self.assertTrue(self.source.isascii())
        self.assertLessEqual(len(self.source.splitlines()), 300)

    def test_probe_runs_all_checks_on_host(self):
        output = io.StringIO()
        namespace = {"__name__": "__main__"}
        with contextlib.redirect_stdout(output):
            exec(compile(self.source, self.path, "exec"), namespace)
        result = output.getvalue()
        self.assertIn("RESULT: 17 / 17", result)
        self.assertIn("ALL CHECKS PASSED", result)
        self.assertNotIn(": ERROR", result)
        self.assertNotIn(": FAIL", result)


if __name__ == "__main__":
    unittest.main()
