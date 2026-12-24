# گزارش آزمون میزبان نسخه FX-CG50 برای T02

تاریخ: 2026-12-25
Commit اجرای CI: 5664e543cd54155366e4990bd6b732c2b7f13c19
Run: 51688214485
Job: 159779939589

## فایل‌ها
- calculator/fx_cg50/T02CORE.py — 29,880 bytes, 724 lines, ASCII only.
- calculator/fx_cg50/T02CHECK.py — 2,171 bytes, 75 lines, ASCII only.
- tests/test_fx_cg50_core.py — 74 test methods (71 cloned solver regressions + 3 smoke cases).
- Source import dependencies: math only.

## Environment and commands
- Runner: ubuntu-latest.
- CPython: 3.13.18.
- PYTHONPATH=src:calculator/fx_cg50.
- Unit tests: python -m unittest discover -s tests -v
- Observed: Ran 145 tests in 0.033s; OK.
- Calculator smoke script: python calculator/fx_cg50/T02CHECK.py
- Observed output:
  CANTILEVER: PASS -0.006750000000000001 -0.0033750000000000004
  SIMPLE BEAM: PASS -0.0020833333333333333 2000.0000000000002 1999.9999999999998
  TWO-SPAN BEAM: PASS 1499.9999999999998 5000.0 1500.0000000000005
  RESULT: 3 / 3
  ALL CHECKS PASSED
- py_compile of original source, calculator core, driver and tests: successful.
- Job conclusion: success.

## Interpretation
This proves that the ASCII-only copy behaves consistently under CPython 3.13.18 across the 71 existing solver regressions plus three closed-form cases. It does not prove execution on MicroPython 1.9.4, memory/time adequacy on fx-CG50, or hardware compatibility.

## Next required test
Transfer T02CORE.py and T02CHECK.py to the same Python folder on the FX-CG50 emulator and run T02CHECK.py. Record exact observed output, error text and runtime. If the 724-line imported module fails to load or execute, split it into smaller same-folder modules or build a smaller specialized T02 engine.
