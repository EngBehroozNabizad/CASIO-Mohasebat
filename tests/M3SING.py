# Singular system detection test for mat3.py
from mat3 import solve3

A = [[1, 2, 3],
     [2, 4, 6],
     [1, 1, 1]]
b = [6, 12, 3]

print("SINGULAR TEST")
try:
    ans = solve3(A, b)
    print("UNEXPECTED SOLUTION:", ans)
except ValueError as e:
    print("CAUGHT:", e)
    print("Expected: Singular system")
