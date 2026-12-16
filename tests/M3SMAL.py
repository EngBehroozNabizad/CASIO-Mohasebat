# Small-scale nonsingular system test for mat3.py
from mat3 import solve3

A = [[1e-13, 0, 0],
     [0, 2e-13, 0],
     [0, 0, 3e-13]]
b = [1e-13, 4e-13, 9e-13]

print("SMALL SCALE TEST")
try:
    ans = solve3(A, b)
    print("x =", ans[0])
    print("y =", ans[1])
    print("z =", ans[2])
    print("Expected mathematically: 1, 2, 3")
except ValueError as e:
    print("CAUGHT:", e)
    print("Likely fixed-threshold limitation")
