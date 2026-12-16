# 3x3 linear system solver using Gaussian elimination
# Test system solution: x=2, y=3, z=-1

def solve3(A, b):
    M = []
    for i in range(3):
        M.append([float(A[i][0]), float(A[i][1]), float(A[i][2]), float(b[i])])

    for k in range(3):
        pivot = k
        for i in range(k + 1, 3):
            if abs(M[i][k]) > abs(M[pivot][k]):
                pivot = i
        if abs(M[pivot][k]) < 1e-12:
            raise ValueError("Singular system")

        if pivot != k:
            temp = M[k]
            M[k] = M[pivot]
            M[pivot] = temp

        for i in range(k + 1, 3):
            factor = M[i][k] / M[k][k]
            for j in range(k, 4):
                M[i][j] = M[i][j] - factor * M[k][j]

    x = [0.0, 0.0, 0.0]
    for i in range(2, -1, -1):
        s = M[i][3]
        for j in range(i + 1, 3):
            s = s - M[i][j] * x[j]
        x[i] = s / M[i][i]
    return x

A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
b = [8, -11, -3]
ans = solve3(A, b)
print("3x3 SOLVER")
print("x =", ans[0])
print("y =", ans[1])
print("z =", ans[2])
print("Expected: 2, 3, -1")
