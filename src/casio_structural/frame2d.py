"""Linear 2D frame solver (Euler-Bernoulli, direct stiffness method).
Units must be consistent. Node DOFs: ux, uy, rz.
Supports nodal loads and equivalent nodal loads from local member loads.
"""

import math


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


def _shape_values(r, length):
    """Axial linear and transverse Hermite interpolation functions."""
    r2, r3 = r*r, r*r*r
    axial = (1.0-r, r)
    beam = (1.0-3.0*r2+2.0*r3,
            length*(r-2.0*r2+r3),
            3.0*r2-2.0*r3,
            length*(-r2+r3))
    dbeam = ((-6.0*r+6.0*r2)/length,
             1.0-4.0*r+3.0*r2,
             (6.0*r-6.0*r2)/length,
             -2.0*r+3.0*r2)
    return axial, beam, dbeam


def _member_load_vector(length, load):
    """Return consistent local nodal load [Fx1,Fy1,M1,Fx2,Fy2,M2].

    Load dictionaries:
      {'type':'uniform_local','qx':..., 'qy':...}
      {'type':'linear_local','qx0':..., 'qy0':..., 'qx1':..., 'qy1':...}
      {'type':'point_local','x':..., 'px':..., 'py':..., 'mz':...}
    qx/qy are force per unit length in local axes; point values are forces
    and a local couple. Positive signs follow local +x, +y and +rz.
    """
    if not isinstance(load, dict):
        raise StructuralError("بار عضو باید دیکشنری باشد")
    kind = load.get('type')
    f = [0.0] * 6
    if kind in ('uniform_local', 'linear_local'):
        if kind == 'uniform_local':
            qx0 = qx1 = float(load.get('qx', 0.0))
            qy0 = qy1 = float(load.get('qy', 0.0))
        else:
            qx0 = float(load.get('qx0', 0.0))
            qy0 = float(load.get('qy0', 0.0))
            qx1 = float(load.get('qx1', 0.0))
            qy1 = float(load.get('qy1', 0.0))
        points = (0.1127016653792583, 0.5, 0.8872983346207417)
        weights = (0.2777777777777778, 0.4444444444444444, 0.2777777777777778)
        for r, w in zip(points, weights):
            axial, beam, unused = _shape_values(r, length)
            qx = qx0 + (qx1-qx0)*r
            qy = qy0 + (qy1-qy0)*r
            fac = length*w
            f[0] += axial[0]*qx*fac
            f[3] += axial[1]*qx*fac
            for j, dof in enumerate((1, 2, 4, 5)):
                f[dof] += beam[j]*qy*fac
    elif kind == 'point_local':
        x = float(load.get('x', -1.0))
        if x < 0.0 or x > length:
            raise StructuralError("محل بار متمرکز خارج از طول عضو است")
        px = float(load.get('px', 0.0))
        py = float(load.get('py', 0.0))
        mz = float(load.get('mz', 0.0))
        axial, beam, dbeam = _shape_values(x/length, length)
        f[0] += axial[0]*px
        f[3] += axial[1]*px
        for j, dof in enumerate((1, 2, 4, 5)):
            f[dof] += beam[j]*py + dbeam[j]*mz
    else:
        raise StructuralError("نوع بار درون‌عضوی پشتیبانی نمی‌شود")
    return f



def _condense_released_rotations(k_local, active, released):
    """Static-condense released local end rotations from an element."""
    if not released:
        return k_local, None, None, None
    krr = [[k_local[i][j] for j in active] for i in active]
    krq = [[k_local[i][j] for j in released] for i in active]
    kqr = [[k_local[i][j] for j in active] for i in released]
    kqq = [[k_local[i][j] for j in released] for i in released]
    solved_columns = []
    for j in range(len(active)):
        rhs = [kqr[i][j] for i in range(len(released))]
        solved_columns.append(solve_linear(kqq, rhs))
    condensed = _zeros(len(active))
    for i in range(len(active)):
        for j in range(len(active)):
            condensed[i][j] = krr[i][j] - sum(
                krq[i][q] * solved_columns[j][q] for q in range(len(released)))
    return condensed, kqq, kqr, krq


def _condense_member_load(local_load, active, released, kqq, krq):
    if not released:
        return [local_load[i] for i in active]
    q_load = solve_linear(kqq, [local_load[i] for i in released])
    return [local_load[dof] - sum(krq[row][j] * q_load[j] for j in range(len(released)))
            for row, dof in enumerate(active)]


def _recover_released_rotations(local_displacements, local_load, active, released, kqq, kqr):
    if not released:
        return local_displacements
    active_values = [local_displacements[i] for i in active]
    rhs = [local_load[dof] - sum(kqr[row][j] * active_values[j] for j in range(len(active)))
           for row, dof in enumerate(released)]
    released_values = solve_linear(kqq, rhs)
    for i, dof in enumerate(released):
        local_displacements[dof] = released_values[i]
    return local_displacements



def _finite_float(value, label):
    if isinstance(value, bool):
        raise StructuralError(label + " باید عدد متناهی باشد")
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        raise StructuralError(label + " باید عدد متناهی باشد")
    if number != number or number == float("inf") or number == -float("inf"):
        raise StructuralError(label + " باید عدد متناهی باشد")
    return number


def _normalize_springs(springs, node_index):
    """Validate grounded nodal springs and return normalized records.

    A translational spring acts along a global XY direction defined by
    angle_rad (counter-clockwise from global +X). A rotational spring acts
    about the global node rz DOF. Both are connected to fixed ground.
    """
    if springs is None:
        return []
    if not isinstance(springs, (list, tuple)):
        raise StructuralError("تعریف فنرها باید فهرست باشد")
    normalized = []
    for spring in springs:
        if not isinstance(spring, dict):
            raise StructuralError("هر فنر باید دیکشنری باشد")
        node = spring.get("node")
        try:
            node_exists = node in node_index
        except TypeError:
            node_exists = False
        if not node_exists:
            raise StructuralError("فنر به گره تعریف‌نشده متصل است")
        kind = spring.get("type")
        stiffness = _finite_float(spring.get("k"), "سختی فنر")
        if stiffness <= 0.0:
            raise StructuralError("سختی فنر باید مثبت باشد")
        if kind == "translational":
            if "angle_rad" not in spring:
                raise StructuralError("زاویه فنر انتقالی با angle_rad الزامی است")
            angle = _finite_float(spring.get("angle_rad"), "زاویه فنر")
            try:
                c = math.cos(angle)
                s = math.sin(angle)
            except (ValueError, OverflowError):
                raise StructuralError("زاویه فنر انتقالی نامعتبر است")
            normalized.append((node, kind, stiffness, c, s))
        elif kind == "rotational":
            normalized.append((node, kind, stiffness, 0.0, 0.0))
        else:
            raise StructuralError("نوع فنر پشتیبانی نمی‌شود")
    return normalized


def analyze(nodes, elements, restraints, loads, member_loads=None, releases=None, springs=None):
    """Analyze a 2D frame.

    nodes={id:(x,y)}; elements=[(ni,nj,E,A,I[,axial_bool])].
    restraints={node_id:(fix_ux,fix_uy,fix_rz)};
    loads={node_id:(Fx,Fy,Mz)}.
    member_loads is a list of {'element': element_index, 'type': ...} dicts;
    releases maps element indices to (release_start_rotation, release_end_rotation).
    springs is a list of grounded nodal translational/rotational spring dicts.
    Released local end rotations are statically condensed.
    Returns displacements, reactions, local element end forces, K, and spring forces.
    """
    ids = sorted(nodes)
    index = {nid: i for i, nid in enumerate(ids)}
    ndof = 3 * len(ids)
    K, F = _zeros(ndof), [0.0] * ndof
    if releases is None:
        releases = {}
    if not isinstance(releases, dict):
        raise StructuralError("تعریف release باید دیکشنری باشد")
    for eidx, flags in releases.items():
        if (type(eidx) is not int or eidx < 0 or eidx >= len(elements) or
                not isinstance(flags, (tuple, list)) or len(flags) != 2 or
                any(type(flag) is not bool for flag in flags)):
            raise StructuralError("تعریف release یا اندیس عضو نامعتبر است")
    spring_data = _normalize_springs(springs, index)
    for node, kind, stiffness, c, s in spring_data:
        base = 3 * index[node]
        if kind == "translational":
            kxx = stiffness * c * c
            kxy = stiffness * c * s
            kyy = stiffness * s * s
            K[base][base] += kxx
            K[base][base+1] += kxy
            K[base+1][base] += kxy
            K[base+1][base+1] += kyy
        else:
            K[base+2][base+2] += stiffness
    for nid, load in loads.items():
        if nid not in index or len(load) != 3:
            raise StructuralError("گره/بار گره‌ای نامعتبر است")
        base = 3 * index[nid]
        for j in range(3):
            F[base+j] += float(load[j])
    edata = []
    released_rotation_candidates = set()
    member_vectors = [[0.0]*6 for unused in elements]
    for eidx, e in enumerate(elements):
        n1, n2 = e[:2]
        if n1 not in index or n2 not in index:
            raise StructuralError("عضو به گره تعریف‌نشده متصل است")
        length, t, kl, unused_kg = _element_data(nodes, e)
        dofs = [3*index[n1], 3*index[n1]+1, 3*index[n1]+2,
                3*index[n2], 3*index[n2]+1, 3*index[n2]+2]
        flags = releases.get(eidx, (False, False))
        released = ([2] if flags[0] else []) + ([5] if flags[1] else [])
        if 2 in released:
            released_rotation_candidates.add(dofs[2])
        if 5 in released:
            released_rotation_candidates.add(dofs[5])
        active = [i for i in range(6) if i not in released]
        k_eff, kqq, kqr, krq = _condense_released_rotations(kl, active, released)
        b = [t[i] for i in active]
        kg_eff = _mat_mul(_mat_mul(_transpose(b), k_eff), b)
        for i in range(6):
            for j in range(6):
                K[dofs[i]][dofs[j]] += kg_eff[i][j]
        edata.append((dofs, t, kl, length, active, released, kqq, kqr, krq))
    if member_loads is not None:
        for load in member_loads:
            if not isinstance(load, dict) or 'element' not in load:
                raise StructuralError("تعریف بار عضو یا اندیس عضو نامعتبر است")
            eidx = load['element']
            if not isinstance(eidx, int) or eidx < 0 or eidx >= len(elements):
                raise StructuralError("اندیس عضو نامعتبر است")
            local_f = _member_load_vector(edata[eidx][3], load)
            for j in range(6):
                member_vectors[eidx][j] += local_f[j]
            dofs, t, kl, length, active, released, kqq, kqr, krq = edata[eidx]
            f_eff = _condense_member_load(local_f, active, released, kqq, krq)
            b = [t[i] for i in active]
            global_f = _mat_vec(_transpose(b), f_eff)
            for j, dof in enumerate(dofs):
                F[dof] += global_f[j]
    fixed = set()
    for nid, flags in restraints.items():
        if nid not in index or len(flags) != 3:
            raise StructuralError("قید تکیه‌گاهی نامعتبر است")
        base = 3 * index[nid]
        for j, flag in enumerate(flags):
            if flag:
                fixed.add(base+j)
    # A node rotation released by every incident member is an inactive DOF.
    # Do not silently suppress unrelated zero-stiffness translations/mechanisms.
    for dof in released_rotation_candidates:
        if dof in fixed:
            continue
        if all(value == 0.0 for value in K[dof]):
            if abs(F[dof]) > 1e-12:
                raise StructuralError("بار روی درجه آزادی دورانی بدون اتصال اعمال شده است")
            fixed.add(dof)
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
    for eidx, entry in enumerate(edata):
        dofs, t, kl, length, active, released, kqq, kqr, krq = entry
        ug = [u[d] for d in dofs]
        ul = _mat_vec(t, ug)
        ul = _recover_released_rotations(ul, member_vectors[eidx],
                                         active, released, kqq, kqr)
        fl = _mat_vec(kl, ul)
        fl = [fl[j] - member_vectors[eidx][j] for j in range(6)]
        end_forces.append(tuple(fl))
    spring_forces = []
    for node, kind, stiffness, c, s in spring_data:
        base = 3 * index[node]
        if kind == "translational":
            deformation = c*u[base] + s*u[base+1]
            scalar_force = -stiffness * deformation
            spring_forces.append({
                "node": node, "type": kind, "deformation": deformation,
                "force": scalar_force, "fx": scalar_force*c, "fy": scalar_force*s
            })
        else:
            rotation = u[base+2]
            spring_forces.append({
                "node": node, "type": kind, "rotation": rotation,
                "moment": -stiffness * rotation
            })
    return {"displacements": displacements, "reactions": reactions,
            "element_end_forces_local": end_forces, "global_stiffness": K,
            "spring_forces": spring_forces}
