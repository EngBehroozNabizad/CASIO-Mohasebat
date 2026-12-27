# Controlled larger-model sweep for T02 on fx-CG50 emulator.
# Run from the Python File List beside T02CORE.py.
# Stop immediately at the first failed model; no maximum capacity is claimed.

from T02CORE import analyze

try:
    import time as _time
except Exception:
    _time = None
try:
    import gc as _gc
except Exception:
    _gc = None

NODE_COUNTS = (8, 12, 16, 20)
E = 200000.0
A = 0.01
I = 0.000008
L_TOTAL = 1.0
P_TIP = 1.0
EXPECTED_UY = -P_TIP * L_TOTAL ** 3 / (3.0 * E * I)
EXPECTED_RZ = -P_TIP * L_TOTAL ** 2 / (2.0 * E * I)
TOL = 1e-8

def near(a, b):
    return abs(a - b) <= TOL

def timer():
    if _time is None:
        return None, "UNAVAILABLE", ""
    fn = getattr(_time, "ticks_ms", None)
    if fn is not None:
        return fn, "time.ticks_ms", "ms"
    fn = getattr(_time, "time", None)
    if fn is not None:
        return fn, "time.time", "s"
    return None, "UNAVAILABLE", ""

def memory_free():
    if _gc is None or getattr(_gc, "mem_free", None) is None:
        return None
    try:
        return _gc.mem_free()
    except Exception:
        return None

def make_model(n):
    nodes = {}
    elements = []
    restraints = {}
    dx = L_TOTAL / (n - 1)
    for i in range(n):
        nodes[i] = (dx * i, 0.0)
        restraints[i] = (i == 0, i == 0, i == 0)
        if i:
            elements.append((i - 1, i, E, A, I))
    return nodes, elements, restraints, {n - 1: (0.0, -P_TIP, 0.0)}

_now, _timer_name, _timer_unit = timer()
print("T02 CONTROLLED STRESS SWEEP")
print("TIMER:", _timer_name, "UNIT:", _timer_unit)
print("SIZES:", NODE_COUNTS)
print("NOTE: one solve per size; stop on first error; not a maximum-capacity claim.")

passed = 0
for n in NODE_COUNTS:
    try:
        if _gc is not None and getattr(_gc, "collect", None) is not None:
            _gc.collect()
        free_before = memory_free()
        nodes, elements, restraints, loads = make_model(n)
        start = _now() if _now is not None else None
        result = analyze(nodes, elements, restraints, loads)
        finish = _now() if _now is not None else None
        tip = result["displacements"][n - 1]
        ok = near(tip[1], EXPECTED_UY) and near(tip[2], EXPECTED_RZ)
        if start is not None and finish is not None:
            print("TIME:", finish - start, _timer_unit)
        else:
            print("TIME: UNAVAILABLE")
        if _gc is not None and getattr(_gc, "collect", None) is not None:
            _gc.collect()
        free_after = memory_free()
        if free_before is not None and free_after is not None:
            print("GC_FREE_BEFORE:", free_before, "GC_FREE_AFTER:", free_after)
        else:
            print("GC_MEMORY_API: UNAVAILABLE")
        print("NODES:", n, "MEMBERS:", len(elements),
              "TIP_UY:", tip[1], "TIP_RZ:", tip[2])
        if not ok:
            print("CASE:", n, "NODES: FAIL")
            break
        print("CASE:", n, "NODES: PASS")
        passed += 1
    except Exception as error:
        print("CASE:", n, "NODES: ERROR", error)
        break

print("RESULT:", passed, "/", len(NODE_COUNTS))
if passed == len(NODE_COUNTS):
    print("ALL STRESS CASES PASSED")
else:
    print("STRESS SWEEP STOPPED")
