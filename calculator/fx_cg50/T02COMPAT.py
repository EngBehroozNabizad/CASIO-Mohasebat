# Runtime compatibility probe for builtins used by T02CORE.py
# Keep this file in the same Python folder as T02CORE.py.

passed = 0
total = 17

def _record(name, condition):
    global passed
    if condition:
        print(name + ": PASS")
        passed += 1
    else:
        print(name + ": FAIL")

def _run(name, check):
    try:
        _record(name, check())
    except Exception:
        print(name + ": ERROR")

print("T02 FX-CG50 COMPATIBILITY CHECK")

_run("all", lambda: all(value > 0 for value in [1, 2]))
_run("any", lambda: any(value > 1 for value in [1, 2]))
_run("map", lambda: list(map(lambda value: value * 2, [1, 2, 3])) == [2, 4, 6])
_run("sorted", lambda: sorted({3: "c", 1: "a", 2: "b"}) == [1, 2, 3])
_run("sorted_key", lambda: sorted([("b", 2), ("a", 1)], key=lambda item: item[1]) == [("a", 1), ("b", 2)])
_run("sum_list", lambda: sum([1, 2, 3]) == 6)
_run("sum_generator", lambda: sum(value for value in [1, 2, 3]) == 6)
_run("zip", lambda: list(zip([1, 2], [3, 4])) == [(1, 3), (2, 4)])
_run("set", lambda: set([1, 2, 1]) == set([2, 1]))
_run("max_key", lambda: max([1, 3, 2], key=lambda value: -value) == 1)
_run("isinstance", lambda: isinstance(3, int))
_run("type", lambda: type(3) is int)
_run("dict_keys", lambda: set(dict([(1, "a"), (2, "b")]).keys()) == set([1, 2]))
_run("dict_items", lambda: set(dict([(1, "a"), (2, "b")]).items()) == set([(1, "a"), (2, "b")]))
_run("dict_get", lambda: dict([(1, "a")]).get(1) == "a")
_run("tuple", lambda: tuple([1, 2]) == (1, 2))
_run("range_list", lambda: list(range(3)) == [0, 1, 2])

print("RESULT:", passed, "/", total)
if passed == total:
    print("ALL CHECKS PASSED")
else:
    print("CHECK FAILED")
