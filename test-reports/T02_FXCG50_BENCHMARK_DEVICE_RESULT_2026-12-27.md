# T02 FX-CG50 Benchmark — Target Python Environment Result

Date: 2026-12-27

## Evidence
- Program: calculator/fx_cg50/T02BENCH.py; unchanged source, blob SHA 270fed5e95e007adb3fd7ccd333ce0c8a280e771.
- Evidence: direct user report of execution in the calculator Python environment.
- Exact runtime version and emulator-versus-physical-device status were not specified.

## Verbatim result summary
- TIMER: UNAVAILABLE; UNIT blank.
- REPEATS_PER_SIZE: 2.
- For each mesh from 2 through 6 nodes, TIME: UNAVAILBLE and GC_MEMORY_API: UNAVAILBLE.
- Mesh 2 nodes / 1 member: TIP_UY=-0.208333333333333333; TIP_RZ=-0.3125; PASS.
- Mesh 3 nodes / 2 members: TIP_UY=-0.20833333333333333335; TIP_RZ=-0.312500000000004; PASS.
- Mesh 4 nodes / 3 members: TIP_UY=-0.208333333333333333349; TIP_RZ=-0.3125000000000017; PASS.
- Mesh 5 nodes / 4 members: TIP_UY=-0.208333333333333333353; TIP_RZ=-0.3125000000000028; PASS.
- Mesh 6 nodes / 5 members: TIP_UY=-0.208333333333333333444; TIP_RZ=-0.3125000000000165; PASS.
- Final output: RESULT: 5/5; ALL BENCHMARK CASES PASSED.

## Interpretation
- Five target-environment analytical cases passed according to the user's report.
- Timer unavailable: no target execution time or speed claim is supported.
- GC memory API unavailable: memory consumption, peak memory, and practical capacity limit were not measured.
- The literal output spelling UNAVAILBLE is retained as reported and interpreted as unavailable.
- This result does not establish broad engineering validity or exam readiness.

## Next step
Prepare a separate conservative size-scaling probe with a few larger models and one run per size, stopping immediately on any exception or unusual delay. This can explore solver stability and observable limits but cannot provide precise timing or memory measurements. Keep existing T02 source/test files unchanged.