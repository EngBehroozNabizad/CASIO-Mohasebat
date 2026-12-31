# T02 near-dependent regression execution setup — 2027-01-01

## Repository
- Repository: EngBehroozNabizad/CASIO-Mohasebat
- Owner: EngBehroozNabizad
- Branch: main
- Write permission: push/admin true
- Starting HEAD: da8ff1404137e6eae68d7042ec4e700694ec6e2c
- Master read: REV231, blob 1adca20092e7503e3413e56eaea26a813b1919a3

## Review
- Read back host and flat calculator solver and both near-dependent tests.
- Current rank classifier uses two-pass modified Gram-Schmidt with 1e-10 threshold; RHS consistency is checked separately.
- No demonstrated production defect; no solver threshold or production code changed.

## Workflow
- Added .github/workflows/t02-host-regression.yml.
- It runs unittest discovery, T02CHECK, T02ADV, T02EDGE, T02BENCH, T02STRESS and py_compile under CPython 3.13.
- Workflow was read back from GitHub (blob c1d0c495307403fd0db2f2a08e05404c1add22c5).
- Commits: d4cb64515a57c1be6b812baeaa3b7da7decfcc86 and 814f8c19db05b50e8249df456b74cdc3f0a899df.
- fetch_commit_workflow_runs for the second commit (event=push) returned no runs.
- Local git clone failed: could not resolve github.com (DNS failure).
- Prior Host #120 / 53039110655 ran on old head c01f42bc7921078845c661d16db901dbd70f598a and passed 321/321; it does not include the two new tests.

## Actual host execution — GitHub Actions
- T02 Host Regression #9 / Run ID 53043069104 completed successfully on commit 42704efa8cc429660cc8cf04832b9b43b9d8ffa8.
- CPython 3.13.18 on Ubuntu 26.04.1.
- `python -m unittest discover -s tests -v`: 325 tests in 0.284s, OK.
- All four near-dependent tests (host + flat core, compatible + incompatible) appeared as `ok` in the job log.
- T02CHECK 3/3; T02ADV 6/6; T02EDGE 7/7; T02BENCH 5/5; T02STRESS 4/4.
- py_compile step completed successfully for 14 source/test files.
- No production solver or threshold change was required/attempted. Emulator and hardware remain untested.

## Evidence state
- Written/committed: yes.
- Actual execution of the newly added tests: no.
- Independent engineering validation: no.
- Emulator / physical FX-CG50: no.

## Next
Host Regression #9 has now completed successfully on commit 42704efa8cc429660cc8cf04832b9b43b9d8ffa8 (325/325, all probes, py_compile). Next: run T02CHECK and targeted Q1/Q2 on the Windows FX-CG50 emulator. Keep manual Q3 paused until emulator confirmation.
