# T02 controlled larger-model stress sweep — 2026-12-27

## Purpose
Extend the prior 2–6 node cantilever probe with a conservative, one-run-per-size sweep at 8, 12, 16, and 20 nodes. The test stops at the first failure. It does not claim a maximum calculator capacity.

## Implementation
- Calculator file: `calculator/fx_cg50/T02STRESS.py`
- Host test: `tests/test_fx_cg50_stress_probe.py`
- Workflow: `.github/workflows/t02-host-tests.yml`
- Model: straight cantilever frame, total length 1.0, tip load 1.0, E=200000, A=0.01, I=0.000008.
- Closed-form tip response: uy=-0.20833333333333334, rz=-0.3125.
- Sizes: (8, 12, 16, 20) nodes, corresponding to 7, 11, 15, 19 members.
- One solve per size. The probe optionally detects time and gc.mem_free; it makes no assumption that these APIs exist.

## Actual CI execution
- Repository: EngBehroozNabizad/CASIO-Mohasebat
- Branch: main
- Commit: a204fa0c422ca25d1c90a0ee8d4ae5a73c9fbf71
- Workflow: T02 Host Regression, Run #48
- Run ID: 52159261837
- Job ID: 161288085636
- Environment: GitHub Actions ubuntu-26.04, CPython 3.13.18
- Unit command: `python -m unittest discover -s tests -v`
- Actual result: `Ran 153 tests in 0.066s`, `OK`
- Stress command: `python calculator/fx_cg50/T02STRESS.py`
- Actual stress result: 8/8, 12/12, 16/16, 20/20 nodes PASS; `RESULT: 4 / 4`; `ALL STRESS CASES PASSED`.
- Actual host times reported: approximately 0.00104 s, 0.00157 s, 0.00221 s, and 0.00296 s. These are host-only values and must not be interpreted as FX-CG50 performance.
- Host `gc.mem_free` was unavailable. No memory consumption or peak memory was measured.
- Existing probes in the same CI: T02CHECK=3/3, T02ADV=6/6, T02EDGE=7/7, T02BENCH=5/5. py_compile succeeded.
- Workflow conclusion: success.

## Status distinction
- Written and committed: yes.
- Host execution: yes, 4/4 stress sizes; 153 unit tests OK.
- Independent engineering validation: not completed. The cantilever solution is checked against its closed-form response, but this is not comprehensive validation of every solver branch.
- Windows fx-CG Manager PLUS execution: not yet performed for T02STRESS.
- Physical FX-CG50 execution: not performed; the device has not been purchased.
- Maximum node/member capacity and memory ceiling: unknown.

## Next action
Continue in parallel with completion of the 56-question data records and design of the T02 input workflow. Have the user run T02STRESS.py in the Windows emulator when the next compact emulator batch is prepared; do not ask for a separate interim screenshot.
