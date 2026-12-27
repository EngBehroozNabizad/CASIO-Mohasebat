# FX-CG50 boundary and combination checks for T02.
# Keep this file in the same Python folder as T02CORE.py.

from T02CORE import analyze, StructuralError, temperature_initial_deformations

passed = 0
total = 7

def near(a, b, tol):
    return abs(a - b) <= tol

def record(name, condition):
    global passed
    if condition:
        print(name + ": PASS")
        passed += 1
    else:
        print(name + ": FAIL")

def run(name, check):
    try:
        record(name, check())
    except Exception as error:
        print(name + ": ERROR", error)

def check_truss_strain_and_prescribed():
    E, A, L = 2000.0, 3.0, 4.0
    eps0, delta = 0.0012, 0.01
    r = analyze(
        {0:(0.0,0.0), 1:(L,0.0)}, [],
        {0:(True,True,True), 1:(True,True,True)}, {},
        truss_elements=[(0,1,E,A)],
        initial_deformations=[{
            "member_type":"truss", "element":0, "axial_strain":eps0
        }],
        prescribed_displacements=[{"node":1,"dof":"ux","value":delta}]
    )
    force = E*A*(delta/L-eps0)
    end = r["truss_end_forces_local"][0]
    return (near(force,7.8,1e-12)
            and near(end[0],-force,1e-10)
            and near(end[3],force,1e-10)
            and near(r["reactions"][0][0],-force,1e-10)
            and near(r["reactions"][1][0],force,1e-10))

def check_parallel_trusses_with_distinct_free_strains():
    E, L, delta = 2000.0, 4.0, 0.01
    areas = (2.0, 1.0)
    strains = (0.001, -0.0005)
    r = analyze(
        {0:(0.0,0.0), 1:(L,0.0)}, [],
        {0:(True,True,True), 1:(True,True,True)}, {},
        truss_elements=[(0,1,E,areas[0]),(0,1,E,areas[1])],
        initial_deformations=[
            {"member_type":"truss","element":0,"axial_strain":strains[0]},
            {"member_type":"truss","element":1,"axial_strain":strains[1]}
        ],
        prescribed_displacements=[{"node":1,"dof":"ux","value":delta}]
    )
    n0 = E*areas[0]*(delta/L-strains[0])
    n1 = E*areas[1]*(delta/L-strains[1])
    return (near(n0,6.0,1e-12) and near(n1,6.0,1e-12)
            and near(r["truss_end_forces_local"][0][3],n0,1e-10)
            and near(r["truss_end_forces_local"][1][3],n1,1e-10)
            and near(r["reactions"][0][0],-(n0+n1),1e-10)
            and near(r["reactions"][1][0],n0+n1,1e-10))

def check_free_thermal_truss_expansion():
    E, A, L, alpha, delta_t = 2000.0, 3.0, 4.0, 1e-5, 30.0
    records = temperature_initial_deformations([{
        "member_type":"truss","element":0,
        "alpha":alpha,"delta_T_mean":delta_t
    }])
    r = analyze(
        {0:(0.0,0.0), 1:(L,0.0)}, [],
        {0:(True,True,True), 1:(False,True,True)}, {},
        truss_elements=[(0,1,E,A)], initial_deformations=records
    )
    expected = alpha*delta_t*L
    end = r["truss_end_forces_local"][0]
    return (near(r["displacements"][1][0],expected,1e-12)
            and near(end[0],0.0,1e-10) and near(end[3],0.0,1e-10))

def check_fully_restrained_thermal_truss():
    E, A, alpha, delta_t = 2000.0, 3.0, 1e-5, 30.0
    records = temperature_initial_deformations([{
        "member_type":"truss","element":0,
        "alpha":alpha,"delta_T_mean":delta_t
    }])
    r = analyze(
        {0:(0.0,0.0), 1:(4.0,0.0)}, [],
        {0:(True,True,True), 1:(True,True,True)}, {},
        truss_elements=[(0,1,E,A)], initial_deformations=records
    )
    force = E*A*alpha*delta_t
    end = r["truss_end_forces_local"][0]
    return (near(force,1.8,1e-12)
            and near(end[0],force,1e-10)
            and near(end[3],-force,1e-10)
            and near(r["reactions"][0][0],force,1e-10)
            and near(r["reactions"][1][0],-force,1e-10))

def check_released_two_span_combined_load_equilibrium():
    E, A, I = 200000.0, 0.01, 8e-6
    nodes = {0:(0.0,0.0), 1:(4.0,0.0), 2:(8.0,0.0)}
    r = analyze(
        nodes, [(0,1,E,A,I),(1,2,E,A,I)],
        {0:(True,True,True), 2:(True,True,True)},
        {1:(10.0,-15.0,20.0)},
        member_loads=[
            {"element":0,"type":"uniform_local","qy":-5.0},
            {"element":1,"type":"linear_local","qy0":-5.0,"qy1":-10.0}
        ],
        releases={0:(False,True)}
    )
    rx = sum(value[0] for value in r["reactions"].values())
    ry = sum(value[1] for value in r["reactions"].values())
    reaction_moment = sum(
        value[2]+nodes[node][0]*value[1]-nodes[node][1]*value[0]
        for node,value in r["reactions"].items()
    )
    q1_moment = (4.0+4.0*(5.0+2.0*10.0)/(3.0*(5.0+10.0)))*(-30.0)
    external_moment = 4.0*(-15.0)+20.0+2.0*(-20.0)+q1_moment
    end = r["element_end_forces_local"][0]
    return (near(rx,-10.0,1e-7) and near(ry,65.0,1e-7)
            and near(reaction_moment+external_moment,0.0,1e-6)
            and near(end[5],0.0,1e-8))

def solve_inclined_truss(reverse):
    E, A = 200000.0, 0.01
    nodes = {0:(0.0,0.0), 1:(3.0,4.0)}
    member = (1,0,E,A) if reverse else (0,1,E,A)
    return analyze(
        nodes, [], {0:(True,True,True),1:(False,True,True)},
        {1:(100.0,0.0,0.0)}, truss_elements=[member]
    )

def check_truss_orientation_invariance():
    a = solve_inclined_truss(False)
    b = solve_inclined_truss(True)
    return (near(a["displacements"][1][0],b["displacements"][1][0],1e-12)
            and near(a["reactions"][0][0],b["reactions"][0][0],1e-9)
            and near(a["reactions"][0][1],b["reactions"][0][1],1e-9)
            and near(a["reactions"][1][1],b["reactions"][1][1],1e-9))

def check_degenerate_and_nonpositive_frame_inputs_rejected():
    invalid = [
        ({0:(0.0,0.0),1:(0.0,0.0)},[(0,1,1000.0,1.0,1.0)]),
        ({0:(0.0,0.0),1:(1.0,0.0)},[(0,1,0.0,1.0,1.0)]),
        ({0:(0.0,0.0),1:(1.0,0.0)},[(0,1,1000.0,0.0,1.0)]),
        ({0:(0.0,0.0),1:(1.0,0.0)},[(0,1,1000.0,1.0,0.0)])
    ]
    for nodes, elements in invalid:
        try:
            analyze(nodes,elements,{0:(True,True,True),1:(True,True,True)},{})
            return False
        except StructuralError:
            pass
    return True

print("T02 FX-CG50 EDGE AND COMBINATION CHECK")
run("TRUSS STRAIN + PRESCRIBED UX", check_truss_strain_and_prescribed)
run("PARALLEL TRUSSES + DISTINCT STRAINS", check_parallel_trusses_with_distinct_free_strains)
run("FREE THERMAL TRUSS", check_free_thermal_truss_expansion)
run("RESTRAINED THERMAL TRUSS", check_fully_restrained_thermal_truss)
run("RELEASE + TWO-SPAN COMBINED LOADS", check_released_two_span_combined_load_equilibrium)
run("INCLINED TRUSS ORIENTATION", check_truss_orientation_invariance)
run("DEGENERATE / NONPOSITIVE INPUTS", check_degenerate_and_nonpositive_frame_inputs_rejected)
print("RESULT:", passed, "/", total)
if passed == total:
    print("ALL CHECKS PASSED")
else:
    print("CHECK FAILED")
