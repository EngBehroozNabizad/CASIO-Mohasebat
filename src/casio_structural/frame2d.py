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



def temperature_initial_deformations(records):
    """Convert uniform member temperature fields to initial strain/curvature.

    Frame records may include a linear local-y temperature gradient.
    Truss records support only uniform temperature. The result can be passed
    directly as analyze(..., initial_deformations=...).
    """
    if not isinstance(records, (list, tuple)):
        raise StructuralError("تعریف بارهای دمایی باید فهرست باشد")
    result = []
    for record in records:
        if not isinstance(record, dict):
            raise StructuralError("هر رکورد دمایی باید دیکشنری باشد")
        member_type = record.get("member_type")
        element = record.get("element")
        if type(element) is not int or element < 0:
            raise StructuralError("اندیس عضو در رکورد دمایی نامعتبر است")
        if member_type not in ("frame", "truss"):
            raise StructuralError("member_type دمایی باید frame یا truss باشد")
        alpha = _finite_float(record.get("alpha"), "ضریب انبساط حرارتی")
        delta_t = _finite_float(record.get("delta_T_mean"), "تغییر دمای میانگین")
        gradient_y = _finite_float(record.get("gradient_y", 0.0), "گرادیان دما در راستای +y محلی")
        if member_type == "truss" and gradient_y != 0.0:
            raise StructuralError("گرادیان دما برای عضو خرپایی در این مدل پشتیبانی نمی‌شود")
        converted = {
            "member_type": member_type,
            "element": element,
            "axial_strain": alpha * delta_t
        }
        if member_type == "frame":
            converted["curvature"] = -alpha * gradient_y
        result.append(converted)
    return result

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


def _truss_element_data(nodes, element, node_index):
    """Validate an independent 2D axial member and return its global data.

    Input is (node_i, node_j, E, A). The member contributes axial stiffness
    only; its end rotations and transverse local displacement carry no force.
    """
    if not isinstance(element, (tuple, list)) or len(element) != 4:
        raise StructuralError("هر عضو خرپایی باید به‌صورت (ni, nj, E, A) تعریف شود")
    n1, n2, modulus, area = element
    try:
        valid_nodes = n1 in node_index and n2 in node_index
    except TypeError:
        valid_nodes = False
    if not valid_nodes or n1 == n2:
        raise StructuralError("گره‌های عضو خرپایی نامعتبر یا یکسان هستند")
    modulus = _finite_float(modulus, "مدول الاستیسیته عضو خرپایی")
    area = _finite_float(area, "سطح مقطع عضو خرپایی")
    if modulus <= 0.0 or area <= 0.0:
        raise StructuralError("E و A عضو خرپایی باید مثبت باشند")
    try:
        coord_i, coord_j = nodes[n1], nodes[n2]
        if (not isinstance(coord_i, (tuple, list)) or len(coord_i) != 2 or
                not isinstance(coord_j, (tuple, list)) or len(coord_j) != 2):
            raise StructuralError("مختصات گره عضو خرپایی باید زوج (x, y) باشد")
        x1 = _finite_float(coord_i[0], "مختصات X گره خرپایی")
        y1 = _finite_float(coord_i[1], "مختصات Y گره خرپایی")
        x2 = _finite_float(coord_j[0], "مختصات X گره خرپایی")
        y2 = _finite_float(coord_j[1], "مختصات Y گره خرپایی")
    except (KeyError, TypeError, IndexError):
        raise StructuralError("مختصات گره عضو خرپایی نامعتبر است")
    dx, dy = x2 - x1, y2 - y1
    length = _finite_float(math.sqrt(dx*dx + dy*dy), "طول عضو خرپایی")
    if length <= 0.0:
        raise StructuralError("طول عضو خرپایی باید مثبت باشد")
    c, s = dx / length, dy / length
    axial_stiffness = _finite_float(modulus * area / length, "سختی محوری عضو خرپایی")
    if axial_stiffness <= 0.0:
        raise StructuralError("سختی محوری عضو خرپایی باید مثبت باشد")
    return n1, n2, c, s, axial_stiffness, length


def _build_rigid_link_transform(nodes, ids, node_index, rigid_links):
    """Build exact 2D rigid-body MPC transformation.

    Each link is {'master': master_id, 'slave': slave_id}. The slave
    displacement is the master rigid-body displacement at the slave's
    actual global coordinate. Links must form a directed forest: each
    slave has one master, while a master may have multiple children.
    """
    if rigid_links is None:
        return None
    if not isinstance(rigid_links, (list, tuple)):
        raise StructuralError("تعریف rigid_links باید فهرست باشد")
    if len(rigid_links) == 0:
        return None
    parents = {}
    for link in rigid_links:
        if not isinstance(link, dict) or "master" not in link or "slave" not in link:
            raise StructuralError("هر rigid_link باید master و slave داشته باشد")
        master = link["master"]
        slave = link["slave"]
        try:
            valid_nodes = master in node_index and slave in node_index
        except TypeError:
            valid_nodes = False
        if not valid_nodes or master == slave:
            raise StructuralError("گره master/slave در rigid_link نامعتبر است")
        if slave in parents:
            raise StructuralError("هر گره slave فقط می‌تواند یک master مستقیم داشته باشد")
        xm, ym = nodes[master]
        xs, ys = nodes[slave]
        dx = _finite_float(xs, "مختصات X گره slave") - _finite_float(xm, "مختصات X گره master")
        dy = _finite_float(ys, "مختصات Y گره slave") - _finite_float(ym, "مختصات Y گره master")
        parents[slave] = (master, dx, dy)

    roots = [nid for nid in ids if nid not in parents]
    transforms = {}
    identity = [[1.0, 0.0, 0.0],
                [0.0, 1.0, 0.0],
                [0.0, 0.0, 1.0]]
    for root in roots:
        transforms[root] = (root, identity)

    pending = list(parents.keys())
    while pending:
        remaining = []
        progress = False
        for slave in pending:
            master, dx, dy = parents[slave]
            if master not in transforms:
                remaining.append(slave)
                continue
            root, master_matrix = transforms[master]
            arm = [[1.0, 0.0, -dy],
                   [0.0, 1.0, dx],
                   [0.0, 0.0, 1.0]]
            transforms[slave] = (root, _mat_mul(arm, master_matrix))
            progress = True
        if not progress:
            raise StructuralError("rigid_links دارای چرخه یا زنجیره نامعتبر است")
        pending = remaining

    root_index = {nid: i for i, nid in enumerate(roots)}
    ndof = 3 * len(ids)
    reduced_dof = 3 * len(roots)
    transform = _zeros(ndof, reduced_dof)
    node_to_root = {}
    for nid in ids:
        root, matrix = transforms[nid]
        node_to_root[nid] = root
        row_base = 3 * node_index[nid]
        col_base = 3 * root_index[root]
        for i in range(3):
            for j in range(3):
                transform[row_base+i][col_base+j] = matrix[i][j]
    return {
        "roots": roots,
        "root_index": root_index,
        "node_to_root": node_to_root,
        "slave_nodes": set(parents.keys()),
        "transform": transform,
    }


def _solve_with_axial_constraints(K, F, free, fixed, q, constraints):
    """Solve exact axial constraints and report non-unique force recovery."""
    active, indeterminate = [], []
    for item in constraints:
        element_index, row, c, s = item
        row_free = [row[i] for i in free]
        row_norm = max([abs(v) for v in row_free] or [0.0])
        rhs = -sum(row[i] * q[i] for i in fixed)
        if row_norm <= 1e-12:
            if abs(rhs) > 1e-10:
                raise StructuralError("T02 axial constraint conflict")
            indeterminate.append(element_index)
            continue
        active.append((element_index, row, c, s, row_free, rhs))
    basis_rows, basis_rhs, basis_elements = [], [], []
    independent = []
    for item in active:
        element_index, row, c, s, row_free, constraint_rhs = item
        scale = max([abs(v) for v in row_free] or [0.0])
        normalized = [v / scale for v in row_free]
        residual, residual_rhs = normalized[:], constraint_rhs / scale
        dependent_elements = []
        for pass_index in range(2):
            for basis_index, (basis, beta) in enumerate(zip(basis_rows, basis_rhs)):
                coefficient = sum(a * b for a, b in zip(residual, basis))
                if abs(coefficient) > 1e-10:
                    dependent_elements.append(basis_elements[basis_index])
                residual = [a - coefficient * b for a, b in zip(residual, basis)]
                residual_rhs -= coefficient * beta
        residual_norm = max([abs(v) for v in residual] or [0.0])
        if residual_norm <= 1e-10:
            if abs(residual_rhs) > 1e-9 * max(1.0, abs(constraint_rhs / scale)):
                raise StructuralError("T02 axial constraint conflict")
            indeterminate.append(element_index)
            indeterminate.extend(dependent_elements)
            continue
        basis_rows.append([v / residual_norm for v in residual])
        basis_rhs.append(residual_rhs / residual_norm)
        basis_elements.append(element_index)
        independent.append(item)
    active = independent
    indeterminate = sorted(set(indeterminate))
    if not active:
        if free:
            kff = [[K[i][j] for j in free] for i in free]
            ff = [F[i] - sum(K[i][j] * q[j] for j in fixed) for i in free]
            values = solve_linear(kff, ff)
            for i, value in zip(free, values):
                q[i] = value
        return q, {}, [0.0] * len(F), indeterminate
    nf, nc = len(free), len(active)
    size = nf + nc
    matrix = _zeros(size)
    rhs_all = [0.0] * size
    for i, dof_i in enumerate(free):
        rhs_all[i] = F[dof_i] - sum(K[dof_i][j] * q[j] for j in fixed)
        for j, dof_j in enumerate(free):
            matrix[i][j] = K[dof_i][dof_j]
    for k, item in enumerate(active):
        element_index, row, c, s, row_free, constraint_rhs = item
        rhs_all[nf+k] = constraint_rhs
        for j, value in enumerate(row_free):
            matrix[j][nf+k] = value
            matrix[nf+k][j] = value
    solution = solve_linear(matrix, rhs_all)
    for dof, value in zip(free, solution[:nf]):
        q[dof] = value
    axial_forces = {}
    constraint_force = [0.0] * len(F)
    for k, item in enumerate(active):
        element_index, row, c, s, row_free, constraint_rhs = item
        axial_force = solution[nf+k]
        axial_forces[element_index] = axial_force
        for j in range(len(F)):
            constraint_force[j] += row[j] * axial_force
    return q, axial_forces, constraint_force, indeterminate


def analyze(nodes, elements, restraints, loads, member_loads=None, releases=None, springs=None, rigid_links=None, truss_elements=None, initial_deformations=None, prescribed_displacements=None):
    """Analyze a 2D frame.

    nodes={id:(x,y)}; elements=[(ni,nj,E,A,I[,axial_bool])].
    restraints={node_id:(fix_ux,fix_uy,fix_rz)};
    loads={node_id:(Fx,Fy,Mz)}.
    member_loads is a list of {'element': element_index, 'type': ...} dicts;
    releases maps element indices to (release_start_rotation, release_end_rotation).
    springs is a list of grounded nodal translational/rotational spring dicts.
    Released local end rotations are statically condensed.
    rigid_links is a forest of exact master/slave rigid-body kinematic links.
    truss_elements is a separate list of (ni,nj,E,A) axial-only members.
    initial_deformations supports constant axial free strain on frames/trusses and
    constant free curvature on frame members. prescribed_displacements applies
    nonzero values only to explicitly restrained root DOFs. Temperature input is
    converted separately by temperature_initial_deformations().
    Supports must be assigned to root/master nodes of each rigid-link group.
    Returns physical nodal displacements, root support reactions, local member
    end forces, the full global K, spring forces and (when used) reduced K.
    """
    ids = sorted(nodes)
    index = {nid: i for i, nid in enumerate(ids)}
    ndof = 3 * len(ids)
    rigid_data = _build_rigid_link_transform(nodes, ids, index, rigid_links)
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
    if truss_elements is None:
        truss_elements = []
    if not isinstance(truss_elements, (list, tuple)):
        raise StructuralError("تعریف truss_elements باید فهرست باشد")
    truss_initial_strains = {}
    frame_initial_deformations = {}
    if initial_deformations is not None:
        if not isinstance(initial_deformations, (list, tuple)):
            raise StructuralError("تعریف initial_deformations باید فهرست باشد")
        for record in initial_deformations:
            if not isinstance(record, dict):
                raise StructuralError("هر تغییرشکل اولیه عضو باید دیکشنری باشد")
            member_type = record.get("member_type")
            eidx = record.get("element")
            if type(eidx) is not int or eidx < 0:
                raise StructuralError("اندیس عضو در initial_deformations نامعتبر است")
            if member_type == "truss":
                if eidx >= len(truss_elements):
                    raise StructuralError("اندیس عضو خرپایی در initial_deformations نامعتبر است")
                if eidx in truss_initial_strains:
                    raise StructuralError("برای هر عضو خرپایی فقط یک رکورد تغییرشکل اولیه مجاز است")
                if "curvature" in record:
                    raise StructuralError("عضو خرپایی curvature ندارد")
                truss_initial_strains[eidx] = _finite_float(
                    record.get("axial_strain", 0.0), "کرنش آزاد محوری خرپا")
            elif member_type == "frame":
                if eidx >= len(elements):
                    raise StructuralError("اندیس عضو قاب در initial_deformations نامعتبر است")
                if eidx in frame_initial_deformations:
                    raise StructuralError("برای هر عضو قاب فقط یک رکورد تغییرشکل اولیه مجاز است")
                epsilon_0 = _finite_float(
                    record.get("axial_strain", 0.0), "کرنش آزاد محوری قاب")
                curvature_0 = _finite_float(
                    record.get("curvature", 0.0), "انحنای آزاد قاب")
                frame_initial_deformations[eidx] = (epsilon_0, curvature_0)
            else:
                raise StructuralError("member_type باید frame یا truss باشد")
    truss_data = []
    for truss_index, truss in enumerate(truss_elements):
        n1, n2, c, s, axial_stiffness, length = _truss_element_data(nodes, truss, index)
        dofs = [3*index[n1], 3*index[n1]+1,
                3*index[n2], 3*index[n2]+1]
        direction = [-c, -s, c, s]
        for i in range(4):
            for j in range(4):
                K[dofs[i]][dofs[j]] += axial_stiffness * direction[i] * direction[j]
        epsilon_0 = truss_initial_strains.get(truss_index, 0.0)
        ea = axial_stiffness * length
        # Consistent equivalent nodal loads for constant axial free strain.
        F[dofs[0]] -= ea * epsilon_0 * c
        F[dofs[1]] -= ea * epsilon_0 * s
        F[dofs[2]] += ea * epsilon_0 * c
        F[dofs[3]] += ea * epsilon_0 * s
        released_rotation_candidates.add(3*index[n1]+2)
        released_rotation_candidates.add(3*index[n2]+2)
        truss_data.append((dofs, c, s, axial_stiffness, length, epsilon_0))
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
        epsilon_0, curvature_0 = frame_initial_deformations.get(eidx, (0.0, 0.0))
        E, A, I = e[2], e[3], e[4]
        axial_enabled = e[5] if len(e) > 5 else True
        if not axial_enabled and epsilon_0 != 0.0:
            raise StructuralError("کرنش آزاد محوری برای قاب بدون سختی محوری مجاز نیست")
        initial_local = [
            -E*A*epsilon_0, 0.0, -E*I*curvature_0,
            E*A*epsilon_0, 0.0, E*I*curvature_0
        ]
        member_vectors[eidx] = initial_local
        initial_active = _condense_member_load(
            initial_local, active, released, kqq, krq)
        initial_global = _mat_vec(_transpose(b), initial_active)
        for j, dof in enumerate(dofs):
            F[dof] += initial_global[j]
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
    # Retain the physical assembled matrix for compatibility and form the
    # exact reduced system only when rigid links are present.
    K_global = K
    if rigid_data is not None:
        transform = rigid_data["transform"]
        K = _mat_mul(_mat_mul(_transpose(transform), K_global), transform)
        F = _mat_vec(_transpose(transform), F)
        solve_ids = rigid_data["roots"]
        solve_index = rigid_data["root_index"]
    else:
        solve_ids = ids
        solve_index = index

    fixed = set()
    for nid, flags in restraints.items():
        if nid not in index or not isinstance(flags, (tuple, list)) or len(flags) != 3:
            raise StructuralError("قید تکیه‌گاهی نامعتبر است")
        if rigid_data is not None and nid in rigid_data["slave_nodes"] and any(flags):
            raise StructuralError("تکیه‌گاه مستقیم روی slave مجاز نیست؛ گره تکیه‌گاهی را به‌عنوان master/root تعریف کنید")
        support_node = rigid_data["node_to_root"][nid] if rigid_data is not None else nid
        base = 3 * solve_index[support_node]
        for j, flag in enumerate(flags):
            if flag:
                fixed.add(base+j)
    prescribed_values = {}
    if prescribed_displacements is not None:
        if not isinstance(prescribed_displacements, (list, tuple)):
            raise StructuralError("تعریف prescribed_displacements باید فهرست باشد")
        dof_map = {"ux": 0, "uy": 1, "rz": 2}
        for record in prescribed_displacements:
            if not isinstance(record, dict):
                raise StructuralError("هر جابه‌جایی تحمیلی باید دیکشنری باشد")
            node = record.get("node")
            try:
                node_exists = node in index
            except TypeError:
                node_exists = False
            if not node_exists:
                raise StructuralError("گره جابه‌جایی تحمیلی تعریف نشده است")
            if rigid_data is not None and node in rigid_data["slave_nodes"]:
                raise StructuralError("اعمال جابه‌جایی تحمیلی مستقیم روی rigid-link Slave مجاز نیست")
            dof_name = record.get("dof")
            if dof_name not in dof_map:
                raise StructuralError("dof باید یکی از ux، uy یا rz باشد")
            dof_number = dof_map[dof_name]
            flags = restraints.get(node)
            if (not isinstance(flags, (tuple, list)) or len(flags) != 3 or
                    flags[dof_number] is not True):
                raise StructuralError("جابه‌جایی تحمیلی فقط روی DOF دارای قید True مجاز است")
            solve_node = rigid_data["node_to_root"][node] if rigid_data is not None else node
            reduced_dof = 3 * solve_index[solve_node] + dof_number
            if reduced_dof in prescribed_values:
                raise StructuralError("برای هر DOF فقط یک مقدار تحمیلی مجاز است")
            prescribed_values[reduced_dof] = _finite_float(
                record.get("value"), "مقدار جابه‌جایی/دوران تحمیلی")
    # A rotation belonging to a rigid-link group is a physical kinematic DOF.
    # Keep it in the reduced system so an unrestrained linked-body mechanism
    # remains visible. An unlinked node attached only to axial-only/released
    # members may still have a genuinely inactive zero-stiffness rz DOF; that
    # local null DOF is safely removed even when other rigid links exist.
    if rigid_data is None:
        released_rotation_dofs = list(released_rotation_candidates)
    else:
        linked_roots = set(
            rigid_data["node_to_root"][slave]
            for slave in rigid_data["slave_nodes"]
        )
        released_rotation_dofs = []
        for dof in released_rotation_candidates:
            node_id = ids[dof // 3]
            if node_id in rigid_data["slave_nodes"]:
                continue
            root = rigid_data["node_to_root"][node_id]
            if root in linked_roots:
                continue
            released_rotation_dofs.append(3 * solve_index[root] + 2)
    for dof in released_rotation_dofs:
        if dof in fixed:
            continue
        if all(value == 0.0 for value in K[dof]):
            if abs(F[dof]) > 1e-12:
                raise StructuralError("بار روی درجه آزادی دورانی بدون اتصال اعمال شده است")
            fixed.add(dof)
    free = [i for i in range(len(F)) if i not in fixed]
    fixed_ordered = sorted(fixed)
    q = [0.0] * len(F)
    for dof, value in prescribed_values.items():
        q[dof] = value
    axial_constraints = []
    transform = rigid_data["transform"] if rigid_data is not None else None
    for eidx, element in enumerate(elements):
        axial_enabled = element[5] if len(element) > 5 else True
        if axial_enabled:
            continue
        n1, n2 = element[:2]
        x1, y1 = nodes[n1]
        x2, y2 = nodes[n2]
        length = math.sqrt((x2-x1)*(x2-x1) + (y2-y1)*(y2-y1))
        c, s = (x2-x1)/length, (y2-y1)/length
        row = [0.0] * len(K_global)
        i1, i2 = index[n1], index[n2]
        row[3*i1], row[3*i1+1] = -c, -s
        row[3*i2], row[3*i2+1] = c, s
        if transform is not None:
            row = [sum(row[k]*transform[k][j] for k in range(len(row)))
                   for j in range(len(F))]
        axial_constraints.append((eidx, row, c, s))
    q, axial_forces, constraint_force, axial_force_indeterminate = _solve_with_axial_constraints(
        K, F, free, fixed_ordered, q, axial_constraints
    )
    if rigid_data is not None:
        u = _mat_vec(rigid_data["transform"], q)
    else:
        u = q
    reactions_all = [v - f + c for v, f, c in zip(_mat_vec(K, q), F, constraint_force)]
    reactions = {nid: tuple(reactions_all[3*solve_index[nid]+j] for j in range(3))
                 for nid in solve_ids
                 if any(abs(reactions_all[3*solve_index[nid]+j]) > 1e-9 for j in range(3))}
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
        if eidx in axial_forces:
            fl[0] -= axial_forces[eidx]
            fl[3] += axial_forces[eidx]
        end_forces.append(tuple(fl))
    truss_end_forces = []
    for dofs, c, s, axial_stiffness, length, epsilon_0 in truss_data:
        u1 = c*u[dofs[0]] + s*u[dofs[1]]
        u2 = c*u[dofs[2]] + s*u[dofs[3]]
        axial_force = axial_stiffness * (u2 - u1 - epsilon_0*length)
        truss_end_forces.append((-axial_force, 0.0, 0.0,
                                  axial_force, 0.0, 0.0))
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
    result = {"displacements": displacements, "reactions": reactions,
              "element_end_forces_local": end_forces,
              "truss_end_forces_local": truss_end_forces,
              "global_stiffness": K_global, "spring_forces": spring_forces,
              "axial_force_indeterminate": axial_force_indeterminate}
    if rigid_data is not None:
        result["rigid_link_stiffness"] = K
    return result
