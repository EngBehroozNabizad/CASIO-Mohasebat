# Manual-entry interface for the general T02 2D frame solver.
# Keep this file in the same Python folder as T02CORE.py.
from T02CORE import analyze


def _read_int(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))
            if minimum <= value <= maximum:
                return value
        except (ValueError, TypeError):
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


def _read_dofs(prompt):
    while True:
        value = input(prompt).strip()
        if len(value) == 3 and all(ch in "01" for ch in value):
            return (value[0] == "1", value[1] == "1",
                    value[2] == "1")
        print("Use three digits UX UY RZ, for example 110")


def _node_id(prompt, count):
    return _read_int(prompt, 1, count)


def _element_id(prompt, count):
    return _read_int(prompt, 1, count)


def _print_triplet(values):
    print("UX/Fx:", values[0], " UY/Fy:", values[1],
          " RZ/Mz:", values[2])


def _show_all(result, node_count, element_count):
    print("NODE DISPLACEMENTS")
    for node in range(1, node_count + 1):
        _print_triplet(result["displacements"][node])
    print("SUPPORT REACTIONS")
    for node in range(1, node_count + 1):
        _print_triplet(result["reactions"].get(node, (0.0, 0.0, 0.0)))
    print("FRAME END FORCES - LOCAL")
    for element in range(element_count):
        force = result["element_end_forces_local"][element]
        print("MEMBER", element + 1, force)


def _show_selected(result, node_count, element_count):
    print("RESULT VIEW")
    print("1 NODE DISPLACEMENT")
    print("2 SUPPORT REACTION")
    print("3 MEMBER END FORCES")
    print("4 ALL RESULTS")
    choice = _read_int("Select: ", 1, 4)
    if choice == 1:
        node = _node_id("Node ID: ", node_count)
        _print_triplet(result["displacements"][node])
    elif choice == 2:
        node = _node_id("Node ID: ", node_count)
        _print_triplet(result["reactions"].get(
            node, (0.0, 0.0, 0.0)))
    elif choice == 3:
        element = _element_id("Member ID: ", element_count)
        print("LOCAL END FORCES [Fx1,Fy1,M1,Fx2,Fy2,M2]")
        print(result["element_end_forces_local"][element - 1])
    else:
        _show_all(result, node_count, element_count)


def run():
    print("T02 MANUAL MODEL INPUT")
    print("Use one consistent unit system.")
    print("Node/member IDs are assigned in entry order.")
    nodes = {}
    node_count = _read_int("Number of nodes (2-12): ", 2, 12)
    for node in range(1, node_count + 1):
        print("NODE", node)
        x = _read_float("X coordinate: ")
        y = _read_float("Y coordinate: ")
        nodes[node] = (x, y)

    elements = []
    releases = {}
    element_count = _read_int("Number of frame members (1-20): ",
                              1, 20)
    for element in range(1, element_count + 1):
        print("MEMBER", element)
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

    restraints = {}
    loads = {}
    for node in range(1, node_count + 1):
        print("NODE", node, "SUPPORT")
        restraints[node] = _read_dofs(
            "Restraints UX UY RZ (0/1 x3): ")
        print("NODE", node, "LOAD")
        fx = _read_float("Fx: ")
        fy = _read_float("Fy: ")
        mz = _read_float("Mz: ")
        if fx != 0.0 or fy != 0.0 or mz != 0.0:
            loads[node] = (fx, fy, mz)

    member_loads = []
    load_count = _read_int("Number of member loads (0-30): ", 0, 30)
    for item in range(load_count):
        print("MEMBER LOAD", item + 1)
        element = _element_id("Member ID: ", element_count) - 1
        print("1 UNIFORM LOCAL")
        print("2 LINEAR LOCAL")
        print("3 POINT LOCAL")
        kind = _read_int("Load type: ", 1, 3)
        record = {"element": element}
        if kind == 1:
            record["type"] = "uniform_local"
            record["qx"] = _read_float("qx: ")
            record["qy"] = _read_float("qy: ")
        elif kind == 2:
            record["type"] = "linear_local"
            record["qx0"] = _read_float("qx at start: ")
            record["qy0"] = _read_float("qy at start: ")
            record["qx1"] = _read_float("qx at end: ")
            record["qy1"] = _read_float("qy at end: ")
        else:
            record["type"] = "point_local"
            record["x"] = _read_float("Distance x from start: ")
            record["px"] = _read_float("px: ")
            record["py"] = _read_float("py: ")
            record["mz"] = _read_float("Local couple mz: ")
        member_loads.append(record)

    print("ANALYZING MODEL...")
    try:
        result = analyze(nodes, elements, restraints, loads,
                         member_loads=member_loads, releases=releases)
    except Exception as error:
        print("T02 SOLVER ERROR:", error)
        print("Check stability, supports, IDs, units and input data.")
        return None
    print("ANALYSIS COMPLETE")
    _show_selected(result, node_count, element_count)
    return result


if __name__ == "__main__":
    run()
