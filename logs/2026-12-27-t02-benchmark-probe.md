# Session log - 2026-12-27 - T02EDGE target result and benchmark probe

## User-reported target result
The user confirmed that all seven T02EDGE tests passed in the calculator Python environment. The raw output, exact runtime version, and whether the environment was the emulator or physical calculator were not supplied. Record only 7/7 PASS by direct user report.

## Development
- Added calculator/fx_cg50/T02BENCH.py. It detects timer APIs rather than assuming them, performs a small 2-6 node cantilever sweep, repeats each size twice, and compares tip displacement/rotation with a closed-form result.
- Added benchmark execution and compilation to .github/workflows/t02-host-tests.yml.
- Source commit: 397dff620e998ddf3605d515698297156fbfb322.
- Workflow commit: c56deeb861f8139bdcada9a12349b0151ff032ba.
- Read-back confirmed T02BENCH blob SHA 270fed5e95e007adb3fd7ccd333ce0c8a280e771 and workflow blob SHA d8053f6733e59dbf7883cb0e115bc063ad2ee378.

## CI result
Run #46 / 52151932706, Job 161264636324, commit c56deeb861f8139bdcada9a12349b0151ff032ba.
Environment: ubuntu-latest, CPython 3.13.18.
Command: python -m unittest discover -s tests -v.
Observed: 152 tests in 0.037s, OK. T02CHECK 3/3, T02ADV 6/6, T02EDGE 7/7, T02BENCH 5/5, py_compile success, workflow success.
Run URL: https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/52151932706

## Important limitation
Host time.time produced 0.000-0.001 s readings and host gc.mem_free was unavailable. No claim is made about target speed or memory. Current probe's GC free-memory delta is not peak memory.

## Stop point and next action
User should place only T02BENCH.py beside T02CORE.py in the calculator Python folder and run only T02BENCH from File List. Do not edit existing T02 files. Capture timer/memory API lines, per-size timings, node/member counts, and RESULT. After observing the target output, design the next safe scaling sweep. T02 remains unapproved for exam use; interface, 56-question end-to-end regression, and independent engineering validation remain open.
