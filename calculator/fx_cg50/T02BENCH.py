# Conservative timing and memory probe for T02 on FX-CG50.
# Keep this file beside T02CORE.py and run it from the Python File List.
# The first sweep is intentionally small; it does not claim a maximum capacity.

from T02CORE import analyze

try:
    import time as _time
except Exception:
    _time = None

try:
    import gc as _gc
except Exception:
    _gc = None

NODE_COUNTS = (2, 3, 4, 5, 6)
REPEATS = 2
E = 200000.0
A = 0.01
I = 0.000008
TOTAL_LENGTH = 1.0
TIP_LOAD = 1.0
EXPECTED_UY = -TIP_LOAD * TOTAL_LENGTH ** 3 / (3.0 * E * I)
EXPECTED_RZ = -TIP_LOAD * TOTAL_LENGTH ** 2 / (2.0 * E * I)
TOL = 1e-8

_timer_name = "UNAVAILABLE"
_timer_unit = ""
_timer_now = None
_timer_diff = None

if _time is not None:
    if getattr(_time, "ticks_us", None) is not None:
        _timer_name = "time.ticks_us"
        _timer_unit = "us"
        _timer_now = _time.ticks_us
        _timer_diff = getattr(_time, "ticks_diff", None)
    elif getattr(_time, "ticks_ms", None) is not None:
        _timer_name = "time.ticks_ms"
        _timer_unit = "ms"
        _timer_now = _time.ticks_ms
        _timer_diff = getattr(_time, "ticks_diff", None)
    elif getattr(_time, "time", None) is not None:
        _timer_name = "time.time"
        _timer_unit = "s"
        _timer_now = _time.time

def near(a, b):
    return abs(a - b) <= TOL

def collect_garbage():
    if _gc is not None and getattr(_gc, "collect", None) is not None:
        try:
            _gc.collect()
        except Exception:
            pass

def free_memory():
    if _gc is None or getattr(_gc, "mem_free", None) is None:
        return None
    try:
        return _gc.mem_free()
    except Exception:
        return None

def elapsed(start, finish):
    if _timer_diff is not None:
        try:
            return _timer_diff(finish, start)
        except Exception:
            pass
    return finish - start

def make_model(node_count):
    nodes = {}
    elements = []
    restraints = {}
    dx = TOTAL_LENGTH / (node_count - 1)
    for i in range(node_count):
        nodes[i] = (dx * i, 0.0)
        restraints[i] = (i == 0, i == 0, i == 0)
        if i > 0:
            elements.append((i - 1, i, E, A, I))
    loads = {node_count - 1: (0.0, -TIP_LOAD, 0.0)}
    return nodes, elements, restraints, loads

def run_case(node_count):
    nodes, elements, restraints, loads = make_model(node_count)
    collect_garbage()
    free_before = free_memory()
    samples = []
    result = None
    valid = True
    for unused in range(REPEATS):
        start = _timer_now() if _timer_now is not None else None
        result = analyze(nodes, elements, restraints, loads)
        finish = _timer_now() if _timer_now is not None else None
        if start is not None and finish is not None:
            samples.append(elapsed(start, finish))
        tip = result["displacements"][node_count - 1]
        if not near(tip[1], EXPECTED_UY) or not near(tip[2], EXPECTED_RZ):
            valid = False
    collect_garbage()
    free_after = free_memory()
    if _timer_unit == "s" and samples:
        best = min(samples)
        average = sum(samples) / len(samples)
        print("TIME_MIN_S:", round(best, 3), "TIME_AVG_S:", round(average, 3))
    elif samples:
        best = min(samples)
        average = sum(samples) / len(samples)
        print("TIME_MIN_" + _timer_unit + ":", best,
              "TIME_AVG_" + _timer_unit + ":", round(average, 2))
    else:
        print("TIME: UNAVAILABLE")
    if free_before is not None and free_after is not None:
        print("GC_FREE_BEFORE:", free_before,
              "GC_FREE_AFTER:", free_after,
              "NET_FREE_CHANGE:", free_after - free_before)
    else:
        print("GC_MEMORY_API: UNAVAILABLE")
    tip = result["displacements"][node_count - 1]
    print("NODES:", node_count, "MEMBERS:", len(elements),
          "TIP_UY:", tip[1], "TIP_RZ:", tip[2])
    if valid:
        print("CASE:", node_count, "NODES: PASS")
        return True
    print("CASE:", node_count, "NODES: FAIL")
    return False

print("T02 FX-CG50 BENCHMARK - CONSERVATIVE SWEEP")
print("TIMER:", _timer_name, "UNIT:", _timer_unit)
print("REPEATS_PER_SIZE:", REPEATS)
print("NOTE: GC free-memory delta is retained-memory only, not peak usage.")
passed = 0
for count in NODE_COUNTS:
    try:
        if run_case(count):
            passed += 1
    except Exception as error:
        print("CASE:", count, "NODES: ERROR", error)
print("RESULT:", passed, "/", len(NODE_COUNTS))
if passed == len(NODE_COUNTS):
    print("ALL BENCHMARK CASES PASSED")
else:
    print("BENCHMARK CASE FAILED")
