# Large-scale system test for mat3.py
from mat3 import solve3

A = [[1e6, 0, 0],
     [0, 2e6, 0],
     [0, 0, 3e6]]
b = [1e6, 4e6, 9e6]

print("LARGE SCALE TEST")
ans = solve3(A, b)
print("x =", ans[0])
print("y =", ans[1])
print("z =", ans[2])
print("Expected: 1, 2, 3")
