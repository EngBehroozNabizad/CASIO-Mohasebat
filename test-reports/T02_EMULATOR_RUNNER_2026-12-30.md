# T02 emulator runner — preparation report

Date: 2026-12-30
Repository: `EngBehroozNabizad/CASIO-Mohasebat`, branch `main`

## Purpose and scope
- Added `calculator/fx_cg50/T02RUN.py` as a calculator-side entry point.
- It imports and runs the existing small calculator probes in sequence: `T02CHECK.py`, `T02COMPAT.py`, and `T02ADV.py`.
- The three modules retain their own per-check output and final RESULT lines. The runner reports import/runtime exceptions separately and asks the operator to inspect each module's result.
- Expected probe totals are 3 + 17 + 6 = 26 checks. This runner does NOT yet execute the 54 historical question models; those are currently expressed as desktop `unittest` methods and need a separate MicroPython-compatible question harness after the initial emulator gate.

## FX-CG50 constraints
- Keep `T02RUN.py`, `T02CORE.py`, `T02CHECK.py`, `T02COMPAT.py`, and `T02ADV.py` in the same Python folder.
- Run `T02RUN` from the calculator Python file list.
- Do not OPEN `T02CORE.py` in Script Editor: the existing port guide records that it exceeds the 300-line editor display limit. The runner imports it indirectly through the probe modules.
- Runner is ASCII-only and below 300 lines; it avoids `unittest`, `importlib`, `pathlib`, and `subprocess`.
- A module that imports successfully can still report individual FAIL/ERROR results; inspect all three RESULT lines and the final module completion messages.

## Files
- `calculator/fx_cg50/T02RUN.py`
- `tests/test_t02_emulator_runner.py`
- Updated `.github/workflows/t02-ten-question-regression.yml` to test and compile the runner.

## Validation status
- Written and registered: yes; see commits `f4d06ff2ab685544013261e268c64869809ddd17`, `76e023a7bd89b088179c97c05f19d91f64ac7432`, and `2fb75d5b14760862f2dafeb26a25c6bf43ed4a82`.
- GitHub read-back and host CI: pending at the time this report was drafted.
- Windows FX-CG50 emulator: not yet executed in this session.
- Physical FX-CG50: not purchased / not tested.
- No claim of 54-question emulator coverage or exam readiness is made.

## Operator procedure
1. Copy the five `.py` files listed above into one Python folder in the emulator.
2. Open the Python file list and run `T02RUN`.
3. Capture or transcribe the complete output, especially the three `RESULT` lines and any `RUN ERROR`.
4. A successful initial gate should show `3 / 3`, `17 / 17`, and `6 / 6`, with no import/runtime error.
5. Report the exact output. Do not treat the expected values above as observed results.

## Next engineering step
After the initial emulator gate, build a separate compact, menu-driven manual input interface for the general T02 frame solver. It must accept user-defined nodes, members, restraints, loads, releases and requested output quantities; it must not hard-code the 54 answer cases. The 54 historical cases will then be converted into representative manual-entry verification scenarios and used to validate the input workflow and solver behavior.


## Addendum — validation observed after initial draft (2026-12-30)
- Local packaging test command: `python -m unittest discover -s tests -v`; observed output: 3 tests, OK.
- Local compile command: `python -m py_compile calculator/fx_cg50/T02RUN.py tests/test_t02_emulator_runner.py`; exit code 0.
- The local check used a temporary directory with placeholder files for T02CORE/T02CHECK/T02COMPAT/T02ADV, so it validated the runner's ASCII/line-count/dependency packaging contract only. It did not execute the real T02 engine or probes.
- GitHub Actions run for the new runner was not returned by the workflow-run lookup; no new CI success is claimed.
- Windows FX-CG50 emulator has not yet been run. User must execute T02RUN and report its complete output.
