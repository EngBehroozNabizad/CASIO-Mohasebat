# T02 FX-CG50 Benchmark Probe - Host CI - 2026-12-27

## Purpose
A conservative first-pass benchmark probe was added for execution in the FX-CG50 Python runtime. It checks analytical response for five small cantilever meshes and reports available timer and garbage-collector memory APIs.

## Source and configuration
- Source: calculator/fx_cg50/T02BENCH.py
- Mesh sizes: 2, 3, 4, 5, 6 nodes (1 to 5 frame members).
- Repetitions per size: 2.
- Total length: 1.0; tip load: 1.0; E=200000; A=0.01; I=0.000008.
- Expected tip response: uy=-0.20833333333333334; rz=-0.3125.
- Timer detection order: time.ticks_us, time.ticks_ms, time.time.
- Memory detection: gc.mem_free and gc.collect when available.
- The reported free-memory difference is retained-memory change after collection, not peak memory.

## Host CI execution
- Workflow: T02 Host Regression
- Run: #46
- Run ID: 52151932706
- Job ID: 161264636324
- Commit: c56deeb861f8139bdcada9a12349b0151ff032ba
- Environment: GitHub Actions ubuntu-latest, CPython 3.13.18
- Unit command: python -m unittest discover -s tests -v
- Unit result: Ran 152 tests in 0.037s; OK.
- T02CHECK: 3/3 PASS.
- T02ADV: 6/6 PASS.
- T02EDGE: 7/7 PASS.
- T02BENCH: 5/5 PASS; all five analytical cantilever responses matched.
- py_compile: success.
- Workflow conclusion: success.
- Run URL: https://github.com/EngBehroozNabizad/CASIO-Mohasebat/actions/runs/52151932706

## Host measurement limitations
CPython selected time.time; observed elapsed values were 0.000 to 0.001 seconds, too coarse for meaningful timing at these mesh sizes. gc.mem_free was unavailable in the host environment. Therefore this run validates probe execution and analytical response only; it is not an FX-CG50 speed or memory benchmark.

## Target-runtime status
T02BENCH.py has not yet been run in the calculator Python environment. Awaiting user execution. The target runtime, timer API, memory API, timing results, and practical node/member limit remain unknown.
