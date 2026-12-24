# T02 Milestone 0.4 — Grounded nodal springs — 2026-12-24

## Scope and implementation

Milestone 0.4 adds two linear-elastic spring types to the T02 2D frame solver. Both spring types are defined at an existing model node and connect that node to fixed ground. A spring between two nodes and a spring attached directly to a member end are outside this milestone.

API signature:

~~~python
analyze(nodes, elements, restraints, loads,
        member_loads=None, releases=None, springs=None)
~~~

Translational spring:

~~~python
{'node': 2, 'type': 'translational', 'k': 25000.0, 'angle_rad': 1.5707963267948966}
~~~

- node is an existing node identifier.
- k is the positive finite translational stiffness, with force/length units.
- angle_rad is required and is measured in radians counter-clockwise from global +X. It defines the spring axis in the global XY plane; it is not a local member angle.
- The positive unit direction is e = (cos(angle_rad), sin(angle_rad)).
- The signed spring deformation is delta = ux*cos(angle_rad) + uy*sin(angle_rad).
- The stiffness contribution to the node's global XY block is k * [[c*c, c*s], [c*s, s*s]].
- The restoring force acting on the node is -k*delta*e.

A zero angle gives a spring along global +X; pi/2 radians gives a spring along global +Y. Multiple springs can be defined at one node. Their stiffness contributions are assembled additively, including the global coupling terms of inclined springs.

Rotational spring:

~~~python
{'node': 2, 'type': 'rotational', 'k': 18000.0}
~~~

- node is an existing node identifier.
- k is the positive finite rotational stiffness about the node's global rz degree of freedom, with moment/radian units.
- The spring deformation is the nodal rotation rz.
- The restoring moment acting on the node is -k*rz.

The result dictionary contains spring_forces, with one record per spring in input order:
- Translational: node, type, deformation, scalar force, and global restoring components fx and fy.
- Rotational: node, type, rotation, and restoring moment.

The reported spring force/moment uses the restoring sign acting on the node. It is not a support reaction at a separately modelled support object.

Spring stiffness is assembled into the global stiffness matrix before the released-rotation inactive-DOF check. Thus a grounded rotational spring can provide stiffness to a node rotation whose incident member ends are all released. Other unrestrained zero-stiffness DOFs and mechanisms are not automatically restrained by this feature; the linear solver must still reject unstable free systems.

## New regression coverage

Nine new test methods were added to the existing 22-test suite (31 methods total):

1. Isolated translational spring: P=1200, k=300, expected ux=4 and restoring force=-1200.
2. Isolated rotational spring: M=60, kr=30, expected rz=2 and restoring moment=-60.
3. Two orthogonal translational springs at one node.
4. Inclined translational spring: checks the global XY coupling terms.
5. Translational spring in parallel with an axial member: checks shared load transfer.
6. Rotational spring at a released member end: checks that spring stiffness retains the released nodal rotation while the member-end moment remains zero.
7. Parallel translational springs: checks additive stiffness and forces.
8. Spring does not conceal an unrestrained mechanism.
9. Invalid spring definitions are rejected, including missing angle, unknown node, unhashable node identifier, non-positive/non-finite/Boolean stiffness, non-finite angle, unsupported type, invalid container.

## Actual CI execution

- Repository: EngBehroozNabizad/CASIO-Mohasebat
- Branch: main
- Commit checked out by the runner: c34f992f9d7c514b136691ce763abda1f9e82435
- GitHub Actions workflow: T02 Host Regression
- Run ID: 51581425080
- Job ID: 159424142571
- Runner: Ubuntu 26.04.1
- Python: CPython 3.13.18
- Test command: PYTHONPATH=src python -m unittest discover -s tests -v
- Observed output: Ran 31 tests in 0.008s, OK; all 31 individual tests reported ok.
- Compile command: python -m py_compile src/T02.py src/casio_structural/__init__.py src/casio_structural/frame2d.py tests/test_frame2d.py
- Observed CI step conclusion: success; the workflow run and job both concluded success.

The run above includes the final validation hardening commits for non-hashable node identifiers and Boolean stiffness values. The earlier CI run is not used as the final evidence.

## Separate closed-form spot checks

A separate arithmetic check of the defining spring equations (not a second FEM solver) confirmed:
- Isolated translational spring: ux=4.0.
- Isolated rotational spring: rz=2.0 rad.
- Inclined spring at 60 degrees, k=800 and ux=1: Kxx=200, Kxy=346.4101615, Kyy=600; transverse reaction magnitude=346.4101615 for the restrained-y check.
- Axial member and spring in parallel: member stiffness=50, spring stiffness=50, load=100, displacement=1.0; member and spring each carry 50 in magnitude.

These are analytical formula checks for selected cases only. They are not validation against an independent structural-analysis package and do not establish comprehensive engineering correctness.

## Status separation

- **Written and registered:** spring implementation, API documentation, tests, entry point update and CI workflow are committed to GitHub.
- **Read back:** source, tests, API documentation, entry point and workflow have been retrieved from GitHub after writes. Documentation/report/log/master synchronization is tracked separately in the session log and next Master.
- **Actually executed:** GitHub Actions ran all 31 tests and py_compile successfully on CPython 3.13.18.
- **Independent validation:** selected spring equations were checked separately with closed-form arithmetic. No independent FEM-package comparison or comprehensive engineering validation was performed.
- **FX-CG50/MicroPython 1.9.4:** not run.
- **57-question T02 regression:** not run.
- **Speed/memory benchmark and physical calculator:** not run.

## Limitations and next work

No inter-node or member-end springs, gap/preload/nonlinear springs, MPC, independent truss element, imposed deformation/temperature, P-Delta/P-delta, full N/V/M diagrams or final calculator UI were added. Next, complete the T02 host API hardening and continue with exact rigid-link MPC and an independent axial/truss element; later, test MicroPython 1.9.4 on the FX-CG50 emulator and run the 57-question regression and resource benchmarks.
