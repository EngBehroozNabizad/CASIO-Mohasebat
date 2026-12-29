import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
RUNNER = ROOT / "calculator" / "fx_cg50" / "T02RUN.py"


class TestT02EmulatorRunner(unittest.TestCase):
    def test_runner_is_ascii_and_within_script_editor_limit(self):
        raw = RUNNER.read_bytes()
        raw.decode("ascii")
        text = raw.decode("ascii")
        self.assertLessEqual(len(text.splitlines()), 300)

    def test_runner_imports_only_existing_calculator_probes(self):
        text = RUNNER.read_text(encoding="ascii")
        for module in ("T02CHECK", "T02COMPAT", "T02ADV"):
            self.assertIn("import " + module, text)
            self.assertTrue((RUNNER.parent / (module + ".py")).is_file())

    def test_runner_does_not_depend_on_desktop_test_framework(self):
        text = RUNNER.read_text(encoding="ascii")
        for forbidden in ("unittest", "importlib", "pathlib", "subprocess"):
            self.assertNotIn(forbidden, text)


if __name__ == "__main__":
    unittest.main()
