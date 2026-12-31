# General manual-entry interface for the T02 2D structural solver.
# Keep this file beside T02CORE.py in the FX-CG50 Python folder.
import math
from T02CORE import analyze


MAX_NODES = 12
MAX_FRAME = 20
MAX_TRUSS = 20
MAX_MEMBER_LOADS = 30
MAX_SPRINGS = 12
MAX_RIGID_LINKS = 12
MAX_INITIAL = 40
MAX_PRESCRIBED = 36


def _read_int(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))
            if minimum <= value <= maximum:
                return value
        except (ValueError, TypeError, OverflowError):
            pass
        print("Enter an integer from", minimum, "to", maximum)


def _read_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if (value == value and value != float("inf")
                    and value != -float("inf")):
                return value
        except (ValueError, TypeError, OverflowError):
            pass
        print("Enter a finite number")


def _read_flag(prompt):
    while True:
        value = input(prompt).strip().lower()
        if value in ("y", "yes", "1"):
            return True
        if value in ("n", "no", "0"):
            return False
        print("Enter Y or N")


def _read_choice(prompt, choices):
    while True:
        value = input(prompt).strip().lower()
        if value in choices:
            return value
        print("Allowed values:", ", ".join(choices))


def _read_dofs(prompt):
    while True:
        value = input(prompt).strip()
        if len(value) == 3 and all(ch in "01" for ch in value):
            return (value[0] == "1", value[1] == "1",
                    value[2] == "1")
        print("Use UX UY RZ as three 0/1 digits, for example 110")


def _node_id(prompt, count):
    return _read_int(prompt, 1, count)


def _frame_id(prompt, count):
    return _read_int(prompt, 1, count) - 1


def _truss_id(prompt, count):
    return _read_int(prompt, 1, count) - 1


def _component(prompt):
    print("1 UX / Fx")
    print("2 UY / Fy")
    print("3 RZ / Mz")
    return _read_int(prompt, 1, 3) - 1


def _print_triplet(values):
    print("UX/Fx:", values[0], " UY/Fy:", values[1],
          " RZ/Mz:", values[2])


def _show_all(result, node_count, frame_count, truss_count):
    print("NODE DISPLACEMENTS")
    for node in range(1, node_count + 1):
        print("NODE", node)
        _print_triplet(result["displacements"][node])
    print("SUPPORT REACTIONS")
    for node in range(1, node_count + 1):
        print("NODE", node)
        _print_triplet(result["reactions"].get(
            node, (0.0, 0.0, 0.0)))
    print("FRAME END FORCES - LOCAL")
    for element in range(frame_count):
        print("FRAME", element + 1,
              result["element_end_forces_local"][element])
    print("TRUSS END FORCES")
    for element in range(truss_count):
        print("TRUSS", element + 1,
              result["truss_end_forces_local"][element])
    print("SPRING FORCES")
    for spring in result["spring_forces"]:
        print(spring)


def _value_from_result(result, node_count, frame_count, truss_count):
    print("VALUE SOURCE")
    print("1 NODE DISPLACEMENT")
    print("2 SUPPORT REACTION")
    print("3 FRAME LOCAL END FORCE")
    print("4 TRUSS AXIAL END FORCE")
    print("5 SPRING FORCE / MOMENT")
    kind = _read_int("Source: ", 1, 5)
    if kind == 1:
        node = _node_id("Node ID: ", node_count)
        comp = _component("Component: ")
        return result["displacements"][node][comp]
    if kind == 2:
        node = _node_id("Node ID: ", node_count)
        comp = _component("Component: ")
        return result["reactions"].get(
            node, (0.0, 0.0, 0.0))[comp]
    if kind == 3:
        if frame_count < 1:
            print("No frame members")
            return None
        element = _frame_id("Frame ID: ", frame_count)
        print("1 Fx-I  2 Fy-I  3 M-I  4 Fx-J  5 Fy-J  6 M-J")
        comp = _read_int("End-force component: ", 1, 6) - 1
        return result["element_end_forces_local"][element][comp]
    if kind == 4:
        if truss_count < 1:
            print("No truss members")
            return None
        element = _truss_id("Truss ID: ", truss_count)
        return result["truss_end_forces_local"][element][3]
    if not result["spring_forces"]:
        print("No springs")
        return None
    spring_id = _read_int("Spring result ID: ",
                          1, len(result["spring_forces"])) - 1
    record = result["spring_forces"][spring_id]
    if record["type"] == "rotational":
        return record["moment"]
    return record["force"]


def _show_selected(result, node_count, frame_count, truss_count):
    while True:
        print("RESULT VIEW")
        print("1 ALL RESULTS")
        print("2 NODE DISPLACEMENT")
        print("3 SUPPORT REACTION")
        print("4 FRAME END FORCES")
        print("5 TRUSS END FORCES")
        print("6 SPRING FORCES")
        print("7 RATIO OF TWO RESULTS")
        print("0 EXIT")
        choice = _read_int("Select: ", 0, 7)
        if choice == 0:
            return
        if choice == 1:
            _show_all(result, node_count, frame_count, truss_count)
        elif choice == 2:
            node = _node_id("Node ID: ", node_count)
            _print_triplet(result["displacements"][node])
        elif choice == 3:
            node = _node_id("Node ID: ", node_count)
            _print_triplet(result["reactions"].get(
                node, (0.0, 0.0, 0.0)))
        elif choice == 4:
            if frame_count == 0:
                print("No frame members")
            else:
                element = _frame_id("Frame ID: ", frame_count)
                print("LOCAL [FxI,FyI,MI,FxJ,FyJ,MJ]")
                print(result["element_end_forces_local"][element])
        elif choice == 5:
            if truss_count == 0:
                print("No truss members")
            else:
                element = _truss_id("Truss ID: ", truss_count)
                print(result["truss_end_forces_local"][element])
        elif choice == 6:
            spring_index = 0
            for spring in result["spring_forces"]:
                spring_index += 1
                print("SPRING", spring_index, spring)
        else:
            print("Numerator:")
            numerator = _value_from_result(
                result, node_count, frame_count, truss_count)
            print("Denominator:")
            denominator = _value_from_result(
                result, node_count, frame_count, truss_count)
            if numerator is None or denominator is None:
                print("Ratio not calculated")
            elif denominator == 0.0:
                print("Ratio undefined: denominator is zero")
            else:
                print("RATIO =", numerator / denominator)


def _read_nodes():
    nodes = {}
    count = _read_int("Number of nodes (2-12): ", 2, MAX_NODES)
    for node in range(1, count + 1):
        print("NODE", node)
        nodes[node] = (_read_float("X coordinate: "),
                       _read_float("Y coordinate: "))
    return nodes


def _read_frames(node_count):
    elements = []
    releases = {}
    count = _read_int("Number of frame members (0-20): ", 0, MAX_FRAME)
    for element in range(1, count + 1):
        print("FRAME", element)
        ni = _node_id("Start node ID: ", node_count)
        nj = _node_id("End node ID: ", node_count)
        while ni == nj:
            print("Member end nodes must differ")
            nj = _node_id("End node ID: ", node_count)
        modulus = _read_float("E: ")
        area = _read_float("A: ")
        inertia = _read_float("I: ")
        axial = _read_flag("Include axial deformation? Y/N: ")
        elements.append((ni, nj, modulus, area, inertia, axial))
        release_i = _read_flag("Release start rotation? Y/N: ")
        release_j = _read_flag("Release end rotation? Y/N: ")
        if release_i or release_j:
            releases[element - 1] = (release_i, release_j)
    return elements, releases


def _read_trusses(node_count):
    trusses = []
    count = _read_int("Number of independent truss members (0-20): ",
                      0, MAX_TRUSS)
    for element in range(1, count + 1):
        print("TRUSS", element)
        ni = _node_id("Start node ID: ", node_count)
        nj = _node_id("End node ID: ", node_count)
        while ni == nj:
            print("Truss end nodes must differ")
            nj = _node_id("End node ID: ", node_count)
        modulus = _read_float("E: ")
        area = _read_float("A: ")
        trusses.append((ni, nj, modulus, area))
    return trusses


def _read_nodal_data(node_count):
    restraints = {}
    loads = {}
    for node in range(1, node_count + 1):
        print("NODE", node)
        restraints[node] = _read_dofs("Restraints UX UY RZ (0/1): ")
        fx = _read_float("Fx: ")
        fy = _read_float("Fy: ")
        mz = _read_float("Mz: ")
        if fx != 0.0 or fy != 0.0 or mz != 0.0:
            loads[node] = (fx, fy, mz)
    return restraints, loads


def _read_member_loads(frame_count):
    records = []
    count = _read_int("Number of frame member loads (0-30): ",
                      0, MAX_MEMBER_LOADS)
    for item in range(count):
        print("FRAME LOAD", item + 1)
        element = _frame_id("Frame ID: ", frame_count)
        print("1 UNIFORM LOCAL")
        print("2 LINEAR LOCAL")
        print("3 POINT LOCAL")
        kind = _read_int("Load type: ", 1, 3)
        record = {"element": element}
        if kind == 1:
            record["type"] = "uniform_local"
            record["qx"] = _read_float("qx local: ")
            record["qy"] = _read_float("qy local: ")
        elif kind == 2:
            record["type"] = "linear_local"
            record["qx0"] = _read_float("qx at start: ")
            record["qy0"] = _read_float("qy at start: ")
            record["qx1"] = _read_float("qx at end: ")
            record["qy1"] = _read_float("qy at end: ")
        else:
            record["type"] = "point_local"
            record["x"] = _read_float("Distance from start: ")
            record["px"] = _read_float("px local: ")
            record["py"] = _read_float("py local: ")
            record["mz"] = _read_float("Local couple: ")
        records.append(record)
    return records


def _read_springs(node_count):
    records = []
    count = _read_int("Number of grounded springs (0-12): ",
                      0, MAX_SPRINGS)
    for item in range(count):
        print("SPRING", item + 1)
        node = _node_id("Node ID: ", node_count)
        kind = _read_int("1 TRANSLATIONAL  2 ROTATIONAL: ", 1, 2)
        stiffness = _read_float("Spring stiffness k: ")
        if kind == 1:
            angle = _read_float("Direction angle in degrees: ")
            records.append({
                "node": node, "type": "translational", "k": stiffness,
                "angle_rad": angle * math.pi / 180.0
            })
        else:
            records.append({
                "node": node, "type": "rotational", "k": stiffness
            })
    return records


def _read_rigid_links(node_count):
    records = []
    count = _read_int("Number of rigid links (0-12): ",
                      0, MAX_RIGID_LINKS)
    for item in range(count):
        print("RIGID LINK", item + 1)
        master = _node_id("Master node ID: ", node_count)
        slave = _node_id("Slave node ID: ", node_count)
        records.append({"master": master, "slave": slave})
    return records


def _read_initial_deformations(frame_count, truss_count):
    records = []
    total = frame_count + truss_count
    count = _read_int("Number of initial deformation records: ",
                      0, min(total, MAX_INITIAL))
    for item in range(count):
        print("INITIAL DEFORMATION", item + 1)
        member_type = _read_int("1 FRAME  2 TRUSS: ", 1, 2)
        if member_type == 1:
            if frame_count == 0:
                print("No frame members; record skipped")
                continue
            element = _frame_id("Frame ID: ", frame_count)
            label = "frame"
        else:
            if truss_count == 0:
                print("No truss members; record skipped")
                continue
            element = _truss_id("Truss ID: ", truss_count)
            label = "truss"
        mode = _read_int("1 DIRECT STRAIN/CURVATURE  2 TEMPERATURE: ",
                         1, 2)
        if mode == 1:
            strain = _read_float("Axial free strain: ")
            record = {"member_type": label, "element": element,
                      "axial_strain": strain}
            if label == "frame":
                record["curvature"] = _read_float("Free curvature: ")
        else:
            alpha = _read_float("Thermal expansion coefficient alpha: ")
            delta_t = _read_float("Mean temperature change: ")
            strain = alpha * delta_t
            record = {"member_type": label, "element": element,
                      "axial_strain": strain}
            if label == "frame":
                gradient = _read_float("Local-y temperature gradient: ")
                record["curvature"] = -alpha * gradient
            elif _read_float("Truss gradient check (enter 0): ") != 0.0:
                print("Truss temperature gradient is not supported")
                continue
        records.append(record)
    return records


def _read_prescribed(node_count, restraints):
    records = []
    count = _read_int("Number of prescribed support movements (0-36): ",
                      0, MAX_PRESCRIBED)
    for item in range(count):
        print("PRESCRIBED MOVEMENT", item + 1)
        node = _node_id("Node ID: ", node_count)
        dof = _read_int("1 UX  2 UY  3 RZ: ", 1, 3)
        if not restraints[node][dof - 1]:
            print("That DOF must first be restrained; record skipped")
            continue
        value = _read_float("Prescribed value: ")
        names = ("ux", "uy", "rz")
        records.append({"node": node, "dof": names[dof - 1],
                        "value": value})
    return records


def run():
    print("T02 GENERAL MANUAL MODEL")
    print("Use one consistent unit system; no unit conversion.")
    print("IDs are assigned in entry order.")
    nodes = _read_nodes()
    node_count = len(nodes)
    elements, releases = _read_frames(node_count)
    trusses = _read_trusses(node_count)
    if not elements and not trusses:
        print("ERROR: at least one frame or truss member is required")
        return None
    restraints, loads = _read_nodal_data(node_count)
    member_loads = _read_member_loads(len(elements)) if elements else []
    springs = _read_springs(node_count)
    rigid_links = _read_rigid_links(node_count)
    initial = _read_initial_deformations(len(elements), len(trusses))
    prescribed = _read_prescribed(node_count, restraints)

    print("ANALYZING MODEL...")
    try:
        result = analyze(
            nodes, elements, restraints, loads,
            member_loads=member_loads,
            releases=releases,
            springs=springs,
            rigid_links=rigid_links,
            truss_elements=trusses,
            initial_deformations=initial,
            prescribed_displacements=prescribed
        )
    except Exception as error:
        print("T02 SOLVER ERROR:", error)
        print("Check stability, links, supports, IDs, units and input.")
        return None
    print("ANALYSIS COMPLETE")
    _show_selected(result, node_count, len(elements), len(trusses))
    return result


if __name__ == "__main__":
    run()
