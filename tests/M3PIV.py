# Partial pivoting test for mat3.py
from mat3 import solve3

A = [[0, 2, 1],
     [1, -2, -3],
     [2, 3, 1]]
b = [3, 0, 7]

print("PIVOT TEST")
ans = solve3(A, b)
print("x =", ans[0])
print("y =", ans[1])
print("z =", ans[2])
print("Expected: 1, 2, -1")
