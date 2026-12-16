# FX-CG50 MicroPython compatibility smoke test
import math


def run():
    print("FX-CG50 SELFTEST")
    print("----------------")
    passed = 0
    total = 4

    a = 12.5 * 4
    ok = abs(a - 50.0) < 1e-9
    print("Arithmetic:", ok)
    if ok:
        passed += 1

    b = math.sqrt(144.0)
    ok = abs(b - 12.0) < 1e-9
    print("math.sqrt:", ok)
    if ok:
        passed += 1

    vals = [1.0, 2.0, 3.0, 4.0]
    value_sum = 0.0
    for value in vals:
        value_sum = value_sum + value
    ok = abs(value_sum - 10.0) < 1e-9
    print("List and loop:", ok)
    if ok:
        passed += 1

    try:
        c = float("3.5")
        ok = abs(c - 3.5) < 1e-9
    except (ValueError, TypeError):
        ok = False
    print("Float conversion:", ok)
    if ok:
        passed += 1

    print("----------------")
    print("RESULT:", passed, "/", total)
    print("SELFTEST PASSED" if passed == total else "SELFTEST FAILED")


if __name__ == "__main__":
    run()
