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

## Evidence state
- Written/committed: yes.
- Actual execution of the newly added tests: no.
- Independent engineering validation: no.
- Emulator / physical FX-CG50: no.

## Next
Run the new workflow on current main (or enable/dispatch it from GitHub UI), capture run ID and complete logs, then resolve any failures. Keep manual Q3 paused until host regression and emulator Q1/Q2 checks pass.
