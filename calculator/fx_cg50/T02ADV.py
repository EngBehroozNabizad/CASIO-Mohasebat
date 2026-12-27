# Advanced FX-CG50 solver smoke tests.
# Keep this file in the same Python folder as T02CORE.py.

from T02CORE import analyze

passed = 0
total = 6

def near(a, b, tol):
    return abs(a - b) <= tol

def near_values(values, expected, tol):
    if len(values) != len(expected):
        return False
    for i in range(len(values)):
        if not near(values[i], expected[i], tol):
            return False
    return True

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

def check_release():
    E, A, I, L = 200000000000.0, 0.02, 0.000008, 4.0
    r = analyze(
        {0:(0.0,0.0), 1:(L,0.0)},
        [(0,1,E,A,I)],
        {0:(True,True,True), 1:(True,True,False)},
        {},
        member_loads=[{"element":0,"type":"uniform_local","qy":-10.0}],
        releases={0:(True,False)}
    )
    end = r["element_end_forces_local"][0]
    return (near(end[2],0.0,1e-8) and near(end[5],0.0,1e-8)
            and near(r["reactions"][0][1],20.0,1e-7)
            and near(r["reactions"][1][1],20.0,1e-7))

def check_translational_spring():
    r = analyze(
        {0:(0.0,0.0)}, [],
        {0:(False,True,True)},
        {0:(1200.0,0.0,0.0)},
        springs=[{"node":0,"type":"translational","k":300.0,"angle_rad":0.0}]
    )
    sf = r["spring_forces"][0]
    return (near(r["displacements"][0][0],4.0,1e-10)
            and near(sf["force"],-1200.0,1e-8)
            and near(sf["fx"],-1200.0,1e-8))

def check_rigid_link():
    r = analyze(
        {0:(0.0,0.0), 1:(2.0,1.0)}, [],
        {0:(True,True,True)},
        {1:(100.0,0.0,20.0)},
        rigid_links=[{"master":0,"slave":1}]
    )
    reaction = r["reactions"][0]
    return (near(reaction[0],-100.0,1e-8)
            and near(reaction[1],0.0,1e-8)
            and near(reaction[2],80.0,1e-8)
            and 1 not in r["reactions"])

def check_truss():
    E, A, L, load = 200000000000.0, 0.01, 2.0, 10000.0
    r = analyze(
        {0:(0.0,0.0), 1:(L,0.0)}, [],
        {0:(True,True,True), 1:(False,True,False)},
        {1:(load,0.0,0.0)},
        truss_elements=[(0,1,E,A)]
    )
    end = r["truss_end_forces_local"][0]
    expected_u = load*L/(E*A)
    return (near(r["displacements"][1][0],expected_u,1e-12)
            and near(end[0],-load,1e-7)
            and near(end[3],load,1e-7))

def check_initial_deformation():
    E, A, I, L = 200000.0, 0.01, 0.000008, 4.0
    eps0, curvature = 0.00012, 0.0008
    r = analyze(
        {0:(0.0,0.0), 1:(L,0.0)},
        [(0,1,E,A,I)],
        {0:(True,True,True)}, {},
        initial_deformations=[{
            "member_type":"frame", "element":0,
            "axial_strain":eps0, "curvature":curvature
        }]
    )
    end = r["element_end_forces_local"][0]
    return (near(r["displacements"][1][0],eps0*L,1e-11)
            and near(r["displacements"][1][1],curvature*L*L/2.0,1e-10)
            and near(r["displacements"][1][2],curvature*L,1e-10)
            and near_values(end,[0.0,0.0,0.0,0.0,0.0,0.0],1e-8))

def check_prescribed_displacement():
    r = analyze(
        {0:(0.0,0.0), 1:(2.0,0.0)}, [],
        {0:(True,True,True), 1:(True,True,True)}, {},
        truss_elements=[(0,1,1000.0,1.0)],
        prescribed_displacements=[{"node":1,"dof":"ux","value":0.01}]
    )
    end = r["truss_end_forces_local"][0]
    return (near(r["displacements"][1][0],0.01,1e-12)
            and near(end[0],-5.0,1e-9)
            and near(end[3],5.0,1e-9)
            and near(r["reactions"][0][0],-5.0,1e-9)
            and near(r["reactions"][1][0],5.0,1e-9))

print("T02 FX-CG50 ADVANCED CHECK")
run("RELEASE", check_release)
run("TRANSLATIONAL SPRING", check_translational_spring)
run("RIGID LINK", check_rigid_link)
run("TRUSS", check_truss)
run("INITIAL DEFORMATION", check_initial_deformation)
run("PRESCRIBED DISPLACEMENT", check_prescribed_displacement)

print("RESULT:", passed, "/", total)
if passed == total:
    print("ALL CHECKS PASSED")
else:
    print("CHECK FAILED")
