# T02 FX-CG50 Boundary and Combination Probe — Host Result

Date: 2026-12-27

## Scope
Added `calculator/fx_cg50/T02EDGE.py` (7 independent cases; ASCII-only; below the 300-line Script Editor limit) and `tests/test_fx_cg50_edge_probe.py`.

Cases:
1. Truss initial axial strain + prescribed axial displacement; closed-form (N=EA(\delta/L-\epsilon_0)).
2. Parallel trusses with different free strains and shared prescribed displacement.
3. Free thermal truss expansion; expected free extension and zero member force.
4. Fully restrained thermal truss; expected (N=EA\alpha\Delta T).
5. Two-span frame with end release, uniform/linear member loads and nodal load; released moment and global equilibrium.
6. Inclined truss orientation reversal; global displacement/reaction invariance.
7. Rejection of zero-length frame and nonpositive E/A/I.

## GitHub Actions
- Repository: `EngBehroozNabizad/CASIO-Mohasebat`, branch `main`.
- First run #43, ID `52148658548`: failed due to a misspelled function reference in the probe driver. This was a test-driver defect, not an observed solver failure.
- Corrective commit: `ad94a0d3446898e89e56d5aed9a4ebee2536b675`.
- Successful run: **T02 Host Regression #44**, Run ID `52148787063`, Job ID `161254610219`.
- Executed commit: `ad94a0d3446898e89e56d5aed9a4ebee2536b675`.
- Environment: GitHub Actions `ubuntu-latest`, CPython 3.13 (workflow setup).
- Command: `python -m unittest discover -s tests -v`.
- Observed output: `Ran 152 tests in 0.053s`, `OK`.
- T02CHECK=3/3, T02ADV=6/6, T02EDGE=7/7; `ALL CHECKS PASSED`.
- `py_compile`: success; workflow conclusion: success.

Run URL: https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/52148787063

## Evidence classification
| Item | Status |
|---|---|
| T02EDGE source and host harness | committed and read-back |
| Host unit tests | 152/152 passed in CI |
| T02CHECK / T02ADV / T02EDGE on host | 3/3 / 6/6 / 7/7 |
| T02EDGE in calculator Python environment | not yet run by user |
| Independent exhaustive engineering validation | pending; cases use closed-form identities/equilibrium but are not exhaustive |
| Performance/memory benchmark | pending |
| 56-question end-to-end regression | pending |

The seven cases are targeted probes, not exhaustive verification of every solver input or combination.
