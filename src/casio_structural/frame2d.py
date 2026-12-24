"""Linear 2D frame solver (Euler-Bernoulli, direct stiffness method).
Units must be consistent. Node DOFs: ux, uy, rz. Nodal loads only in milestone 0.1.
"""

class StructuralError(Exception):
    pass


def _zeros(n, m=None):
    if m is None:
        m = n
    return [[0.0 for _ in range(m)] for _ in range(n)]


def _mat_vec(a, x):
    return [sum(v * x[j] for j, v in enumerate(row)) for row in a]


def _transpose(a):
    return [list(row) for row in zip(*a)]


def _mat_mul(a, b):
    bt = _transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def solve_linear(a, b, tol=1e-12):
    """Gaussian elimination with partial pivoting; raises on singular systems."""
    n = len(b)
    if len(a) != n or any(len(row) != n for row in a):
        raise StructuralError("ابعاد دستگاه خطی سازگار نیست")
    m = [list(map(float, a[i])) + [float(b[i])] for i in range(n)]
    scale = max([abs(v) for row in a for v in row] + [1.0])
    for k in range(n):
        p = max(range(k, n), key=lambda i: abs(m[i][k]))
        if abs(m[p][k]) <= tol * scale:
            raise StructuralError("ماتریس سختی تکین یا سازه ناپایدار است")
        if p != k:
            m[k], m[p] = m[p], m[k]
        pivot = m[k][k]
        for i in range(k + 1, n):
            factor = m[i][k] / pivot
            if factor:
                for j in range(k + 1, n + 1):
                    m[i][j] -= factor * m[k][j]
                m[i][k] = 0.0
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (m[i][n] - sum(m[i][j] * x[j] for j in range(i + 1, n))) / m[i][i]
    return x


def frame_local_stiffness(E, A, I, L, axial=True):
    if E <= 0 or A <= 0 or I <= 0 or L <= 0:
        raise StructuralError("E، A، I و طول عضو باید مثبت باشند")
    ea = E * A / L if axial else 0.0
    ei = E * I
    l2, l3 = L * L, L * L * L
    k = _zeros(6)
    k[0][0] = k[3][3] = ea
    k[0][3] = k[3][0] = -ea
    vals = [12*ei/l3, 6*ei/l2, 4*ei/L, 2*ei/L]
    v, r, a, b = vals
    # DOFs [u1,v1,r1,u2,v2,r2]
    block = [
        [v, r, -v, r],
        [r, a, -r, b],
        [-v, -r, v, -r],
        [r, b, -r, a],
    ]
    ids = [1, 2, 4, 5]
    for i in range(4):
        for j in range(4):
            k[ids[i]][ids[j]] = block[i][j]
    return k


def transformation(c, s):
    t = _zeros(6)
    rows = [0, 1, 3, 4]
    block = [[c, s], [-s, c]]
    for base in (0, 3):
        t[base][base] = c
        t[base][base + 1] = s
        t[base + 1][base] = -s
        t[base + 1][base + 1] = c
    t[2][2] = t[5][5] = 1.0
    return t


def _element_data(nodes, element):
    n1, n2, E, A, I = element[:5]
    x1, y1 = nodes[n1]
    x2, y2 = nodes[n2]
    dx, dy = x2 - x1, y2 - y1
    length = (dx*dx + dy*dy) ** 0.5
    if length <= 0:
        raise StructuralError("طول عضو صفر است")
    c, s = dx / length, dy / length
    t = transformation(c, s)
    kl = frame_local_stiffness(E, A, I, length, element[5] if len(element) > 5 else True)
    kg = _mat_mul(_mat_mul(_transpose(t), kl), t)
    return length, t, kl, kg


def analyze(nodes, elements, restraints, loads):
    """nodes={id:(x,y)}; elements=[(ni,nj,E,A,I[,axial_bool])].
    restraints={node_id:(fix_ux,fix_uy,fix_rz)}; loads={node_id:(Fx,Fy,Mz)}.
    Returns displacements, reactions, and local end forces by element index.
    """
    ids = sorted(nodes)
    index = {nid: i for i, nid in enumerate(ids)}
    ndof = 3 * len(ids)
    K, F = _zeros(ndof), [0.0] * ndof
    for nid, load in loads.items():
        if nid not in index or len(load) != 3:
            raise StructuralError("گره/بار گره‌ای نامعتبر است")
        base = 3 * index[nid]
        for j in range(3):
            F[base+j] += float(load[j])
    edata = []
    for eidx, e in enumerate(elements):
        n1, n2 = e[:2]
        if n1 not in index or n2 not in index:
            raise StructuralError("عضو به گره تعریف‌نشده متصل است")
        length, t, kl, kg = _element_data(nodes, e)
        dofs = [3*index[n1], 3*index[n1]+1, 3*index[n1]+2,
                3*index[n2], 3*index[n2]+1, 3*index[n2]+2]
        for i in range(6):
            for j in range(6):
                K[dofs[i]][dofs[j]] += kg[i][j]
        edata.append((dofs, t, kl))
    fixed = set()
    for nid, flags in restraints.items():
        if nid not in index or len(flags) != 3:
            raise StructuralError("قید تکیه‌گاهی نامعتبر است")
        base = 3 * index[nid]
        for j, flag in enumerate(flags):
            if flag:
                fixed.add(base+j)
    free = [i for i in range(ndof) if i not in fixed]
    if not free:
        u = [0.0] * ndof
    else:
        kff = [[K[i][j] for j in free] for i in free]
        ff = [F[i] for i in free]
        uf = solve_linear(kff, ff)
        u = [0.0] * ndof
        for i, val in zip(free, uf):
            u[i] = val
    reactions_all = [v - f for v, f in zip(_mat_vec(K, u), F)]
    reactions = {nid: tuple(reactions_all[3*index[nid]+j] for j in range(3))
                 for nid in ids if any(abs(reactions_all[3*index[nid]+j]) > 1e-9 for j in range(3))}
    displacements = {nid: tuple(u[3*index[nid]+j] for j in range(3)) for nid in ids}
    end_forces = []
    for dofs, t, kl in edata:
        ug = [u[d] for d in dofs]
        ul = _mat_vec(t, ug)
        fl = _mat_vec(kl, ul)
        end_forces.append(tuple(fl))
    return {"displacements": displacements, "reactions": reactions,
            "element_end_forces_local": end_forces, "global_stiffness": K}
