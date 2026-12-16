# Combined regression tests for mat3.solve3
from mat3 import solve3


def near(a, b, tol=1e-8):
    return abs(a - b) <= tol * max(1.0, abs(b))


def check_solution(name, A, b, expected, tol=1e-8):
    try:
        x = solve3(A, b)
        ok = True
        for i in range(3):
            if not near(x[i], expected[i], tol):
                ok = False
        print(name, "PASS" if ok else "FAIL", x)
        return ok
    except Exception as e:
        print(name, "ERROR", e)
        return False


def check_singular(name, A, b):
    try:
        x = solve3(A, b)
        print(name, "FAIL unexpected solution", x)
        return False
    except ValueError as e:
        ok = str(e) == "Singular system"
        print(name, "PASS" if ok else "FAIL", e)
        return ok
    except Exception as e:
        print(name, "FAIL wrong error", e)
        return False


passed = 0
total = 0

# Original baseline
A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
b = [8, -11, -3]
total += 1
if check_solution("BASE", A, b, [2, 3, -1]):
    passed += 1

# Requires row pivoting
A = [[0, 2, 1], [1, -2, -3], [2, 3, 1]]
b = [3, 0, 7]
total += 1
if check_solution("PIVOT", A, b, [1, 2, -1]):
    passed += 1

# Singular system
A = [[1, 2, 3], [2, 4, 6], [1, 1, 1]]
b = [6, 12, 3]
total += 1
if check_singular("SINGULAR", A, b):
    passed += 1

# Small coefficients: previously rejected by absolute 1e-12 threshold
A = [[1e-13, 0, 0], [0, 2e-13, 0], [0, 0, 3e-13]]
b = [1e-13, 4e-13, 9e-13]
total += 1
if check_solution("SMALL_1E-13", A, b, [1, 2, 3]):
    passed += 1

# Intermediate scale
A = [[1e-6, 0, 0], [0, 2e-6, 0], [0, 0, 3e-6]]
b = [1e-6, 4e-6, 9e-6]
total += 1
if check_solution("MID_1E-6", A, b, [1, 2, 3]):
    passed += 1

# Large coefficients
A = [[1e6, 0, 0], [0, 2e6, 0], [0, 0, 3e6]]
b = [1e6, 4e6, 9e6]
total += 1
if check_solution("LARGE_1E6", A, b, [1, 2, 3]):
    passed += 1

# Rows with different scales
A = [[1e-13, 0, 0], [0, 2e3, 0], [0, 0, 3e-4]]
b = [1e-13, 4e3, 9e-4]
total += 1
if check_solution("MIXED_ROW_SCALE", A, b, [1, 2, 3]):
    passed += 1

# Near-singular system should be rejected by the relative pivot threshold
A = [[1, 1, 1], [1, 1 + 1e-13, 1], [1, 1, 1 + 1e-13]]
b = [3, 3 + 1e-13, 3 + 1e-13]
total += 1
if check_singular("NEAR_SINGULAR", A, b):
    passed += 1

print("--------------------")
print("RESULT:", passed, "/", total)
print("ALL TESTS PASSED" if passed == total else "SOME TESTS FAILED")
