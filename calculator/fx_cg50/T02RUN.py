# FX-CG50 emulator runner for T02CORE
# Keep T02RUN.py, T02CORE.py and the three probe files in one Python folder.
# Run T02RUN from the calculator Python file list.

print("T02 FX-CG50 EMULATOR RUN")
print("Stage 1/3: core smoke tests")
try:
    import T02CHECK
    print("T02CHECK: MODULE FINISHED")
except Exception as error:
    print("T02CHECK: RUN ERROR", error)

print("Stage 2/3: MicroPython compatibility probes")
try:
    import T02COMPAT
    print("T02COMPAT: MODULE FINISHED")
except Exception as error:
    print("T02COMPAT: RUN ERROR", error)

print("Stage 3/3: advanced solver tests")
try:
    import T02ADV
    print("T02ADV: MODULE FINISHED")
except Exception as error:
    print("T02ADV: RUN ERROR", error)

print("T02RUN: EXECUTION FINISHED")
print("Check each module RESULT line above.")
print("Expected: 3/3, 17/17 and 6/6; all checks passed.")
