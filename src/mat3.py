# 3x3 linear system solver using Gaussian elimination
# Scaled partial pivoting with a dimensionless relative tolerance.
# Test system solution: x=2, y=3, z=-1


def solve3(A, b, tol=1e-12):
    if len(A) != 3 or len(b) != 3:
        raise ValueError("A and b must have size 3")

    M = []
    scales = []
    for i in range(3):
        if len(A[i]) != 3:
            raise ValueError("A must be 3x3")
        row = [float(A[i][0]), float(A[i][1]), float(A[i][2])]
        rhs = float(b[i])
        M.append([row[0], row[1], row[2], rhs])
        scales.append(max(abs(row[0]), abs(row[1]), abs(row[2])))

    tol = float(tol)
    if tol < 0.0:
        raise ValueError("tol must be non-negative")

    # Scaled partial pivoting: compare each candidate pivot with
    # the largest original coefficient in its row.
    for k in range(3):
        pivot = k
        best_ratio = -1.0
        for i in range(k, 3):
            if scales[i] == 0.0:
                ratio = 0.0
            else:
                ratio = abs(M[i][k]) / scales[i]
            if ratio > best_ratio:
                best_ratio = ratio
                pivot = i

        # A dimensionless test avoids rejecting a valid system only
        # because all its coefficients use a small numerical scale.
        if best_ratio <= tol:
            raise ValueError("Singular system")

        if pivot != k:
            temp = M[k]
            M[k] = M[pivot]
            M[pivot] = temp
            temp_scale = scales[k]
            scales[k] = scales[pivot]
            scales[pivot] = temp_scale

        for i in range(k + 1, 3):
            factor = M[i][k] / M[k][k]
            M[i][k] = 0.0
            for j in range(k + 1, 4):
                M[i][j] = M[i][j] - factor * M[k][j]

    x = [0.0, 0.0, 0.0]
    for i in range(2, -1, -1):
        s = M[i][3]
        for j in range(i + 1, 3):
            s = s - M[i][j] * x[j]
        x[i] = s / M[i][i]
    return x


if __name__ == "__main__":
    A = [[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]
    b = [8, -11, -3]
    ans = solve3(A, b)
    print("3x3 SOLVER")
    print("x =", ans[0])
    print("y =", ans[1])
    print("z =", ans[2])
    print("Expected: 2, 3, -1")
