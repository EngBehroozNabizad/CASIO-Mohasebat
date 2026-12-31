# Test report — near-dependent exact axial constraints — 2027-01-01

| Case | Expected result | Status |
|---|---|---|
| Compatible rows, epsilon=1e-12 | Stable representative displacement; both member force multipliers indeterminate | Test written; execution pending |
| Incompatible near-dependent rows | StructuralError: T02 axial constraint conflict | Test written; execution pending |

Files: tests/test_frame2d.py and tests/test_fx_cg50_core.py.

No production solver code or numerical threshold was changed. No actual test-suite pass is claimed.
