# T02 exact axial constraint near-dependency review — 2027-01-01

## Scope
Investigate the fixed numerical thresholds in _solve_with_axial_constraints before extending the combined topology matrix.

## Repository checkpoint
- Repository: EngBehroozNabizad/CASIO-Mohasebat; branch main.
- Parent checkpoint: d30bd9920991e2417f27f7b1f4127c8a869cdf6c.
- Owner/permission checked: EngBehroozNabizad, admin/push enabled.
- Production solver read from both src/casio_structural/frame2d.py and calculator/fx_cg50/T02CORE.py; classification uses two-pass modified Gram-Schmidt with fixed thresholds 1e-10 and a scaled RHS consistency check.

## Changes written
- Added two direct solver regression tests to tests/test_frame2d.py.
- Mirrored the same tests in tests/test_fx_cg50_core.py.
- Case A: nearly dependent rows with epsilon 1e-12 and compatible RHS; expected: flag non-unique member forces and retain a stable representative solution.
- Case B: nearly dependent rows with incompatible prescribed values; expected: StructuralError('T02 axial constraint conflict').

## Numerical reasoning
- Compatible case: first row constrains u1=0; second row u1+1e-12*u2=0 is numerically dependent under the current 1e-10 threshold. With unit stiffness, u2=1 leaves residual 1e-12. Member force distribution is non-unique and must remain flagged.
- Incompatible case: one fixed DOF contributes 1e-6 to the row-space RHS residual, exceeding the consistency tolerance; reject the system.
- This is a boundary-policy regression, not evidence of a pre-existing wrong answer. No production tolerance or solver algorithm changed.

## Execution and validation
- Written/committed: yes; both test files updated.
- GitHub read-back: yes; imports and both methods confirmed in each file.
- Actual project test suites: not executed. Workflow lookup returned no runs for the contents-API commits; local runtime could not reach raw.githubusercontent.com.
- A separate Python reproduction of the row-space classification returned the expected compatible/incompatible classifications. This is not project test execution.
- MicroPython, FX-CG50 emulator, physical calculator and independent engineering validation: not run/not claimed.

## Next
1. Obtain actual host suite execution and py_compile on the exact committed tree.
2. Extend multi-member N + multiple rigid-link roots + directional springs + multi-path trusses.
3. Add rank/conditioning sweep around 1e-10 before changing tolerance.
4. Keep manual Q3 paused until host regression and emulator Q1/Q2 checks are complete.
