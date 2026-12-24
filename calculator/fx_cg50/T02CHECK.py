# FX-CG50 calculator-side smoke tests for T02CORE.py
# Keep this file and T02CORE.py in the same Python folder.
from T02CORE import analyze

def near(a, b, tol):
    return abs(a-b) <= tol

passed = 0
total = 3

print("T02 FX-CG50 CORE CHECK")

# Case 1: cantilever, vertical tip load
E = 200000000000.0
I = 0.000008
A = 0.02
L = 3.0
P = -1200.0
r = analyze({0:(0.0,0.0), 1:(L,0.0)},
            [(0,1,E,A,I)],
            {0:(True,True,True)},
            {1:(0.0,P,0.0)})
v = r["displacements"][1][1]
rot = r["displacements"][1][2]
ok = near(v, -0.00675, 1e-8) and near(rot, -0.003375, 1e-8)
print("CANTILEVER:", "PASS" if ok else "FAIL", v, rot)
if ok:
    passed += 1

# Case 2: simply supported beam, two elements, uniform load
E = 200000000000.0
I = 0.000008
A = 0.02
L = 2.0
q = -1000.0
nodes = {0:(0.0,0.0), 1:(L,0.0), 2:(2.0*L,0.0)}
elements = [(0,1,E,A,I), (1,2,E,A,I)]
restraints = {0:(True,True,False), 2:(False,True,False)}
member_loads = [
    {"element":0,"type":"uniform_local","qy":q},
    {"element":1,"type":"uniform_local","qy":q}
]
r = analyze(nodes,elements,restraints,{},member_loads=member_loads)
v_mid = r["displacements"][1][1]
ra = r["reactions"][0][1]
rb = r["reactions"][2][1]
ok = near(v_mid, -0.0020833333333333333, 1e-7) and near(ra,2000.0,1e-5) and near(rb,2000.0,1e-5)
print("SIMPLE BEAM:", "PASS" if ok else "FAIL", v_mid, ra, rb)
if ok:
    passed += 1

# Case 3: two-span continuous beam, both spans uniformly loaded
L = 4.0
nodes = {0:(0.0,0.0), 1:(L,0.0), 2:(2.0*L,0.0)}
elements = [(0,1,E,A,I), (1,2,E,A,I)]
restraints = {0:(True,True,False), 1:(False,True,False), 2:(False,True,False)}
member_loads = [
    {"element":0,"type":"uniform_local","qy":q},
    {"element":1,"type":"uniform_local","qy":q}
]
r = analyze(nodes,elements,restraints,{},member_loads=member_loads)
ra = r["reactions"][0][1]
rm = r["reactions"][1][1]
rb = r["reactions"][2][1]
ok = near(ra,1500.0,1e-5) and near(rm,5000.0,1e-5) and near(rb,1500.0,1e-5)
print("TWO-SPAN BEAM:", "PASS" if ok else "FAIL", ra, rm, rb)
if ok:
    passed += 1

print("RESULT:", passed, "/", total)
if passed == total:
    print("ALL CHECKS PASSED")
else:
    print("CHECK FAILED")
