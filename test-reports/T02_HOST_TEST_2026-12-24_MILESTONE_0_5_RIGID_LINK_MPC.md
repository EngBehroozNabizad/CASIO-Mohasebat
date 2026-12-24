# T02 Milestone 0.5 — Exact rigid-link MPC — 2026-12-24

## Scope and implementation

Milestone 0.5 adds an exact kinematic rigid-link tree to the linear 2D frame solver. A rigid link is not a high-EI frame element and does not add a penalty stiffness.

Input:

~~~python
rigid_links = [
    {'master': 0, 'slave': 1},
    {'master': 1, 'slave': 2},
]
~~~

For each master/slave pair, the actual global node coordinates define dx = x_slave - x_master and dy = y_slave - y_master. The small-rotation planar rigid kinematics are:

- ux_slave = ux_master - dy * rz_master
- uy_slave = uy_master + dx * rz_master
- rz_slave = rz_master

The implementation builds a physical-to-independent transformation u = T q. It supports a directed forest: chains are allowed, multiple slaves may share one master, each slave may have only one direct master, and cycles are rejected. Link resolution is independent of the order in the input list.

The stiffness and load system is reduced by the congruence/virtual-work transformation:

- K_r = T^T K T
- F_r = T^T F

All member stiffnesses, nodal loads, member equivalent loads, and grounded nodal springs are assembled in physical coordinates before reduction.

### Support and output rules

- Every root node (a node that is not a slave) retains three independent DOFs.
- A support restraint set to True on a slave node is rejected. Supports for a rigid group must be assigned to its root/master node.
- The full physical matrix remains in result key global_stiffness.
- When rigid links are used, result key rigid_link_stiffness returns the reduced matrix.
- displacements reports the physical displacement/rotation at every original node.
- reactions reports support resultants at root nodes only. Individual slave MPC constraint forces are not reported as separate support reactions.
- Springs may be attached to a master or slave node; their forces are calculated from physical nodal displacements.
- The inactive released-rotation shortcut is not applied in models containing rigid links. A true free mechanism must remain visible and be rejected by the reduced stiffness singularity check.

## New regression coverage

Eight test methods were added to the existing 31-test suite; 39 methods total:

1. Transfers a slave nodal force and applied couple to the root support, including the moment arm.
2. Verifies a two-link chain with the input links deliberately listed in reverse dependency order; checks root/master/slave displacements, load transformation, and root spring forces against closed-form values.
3. Allows multiple slaves from one master and checks the corresponding exact displacements.
4. Couples an exact rigid offset to a flexible frame member; the master rotation, slave motion, member end actions, support reactions, spring moment, and global equilibrium are checked.
5. Rejects a support restraint directly assigned to a slave node.
6. Rejects malformed rigid-link graphs: bad container/item, missing keys, self-link, unknown node, duplicate master for a slave, cycle, and unhashable node identifier.
7. Checks that a grounded translational spring attached at a rigid slave contributes stiffness and restoring force to the root through the MPC transformation.
8. Checks that a released member-end rotation remains kinematically tied to the rigid root rotation, while the released local member-end moment remains zero and the frame/spring system satisfies global equilibrium.

## Actual CI execution and test-history transparency

Intermediate successful run on the original six-MPC-test set:
- Run ID: 51585292109; Job ID: 159437096552; commit: d65bd9251045a9433b3a3b7b4be3d0a6b2683d73.
- Ubuntu 26.04.1, CPython 3.13.18; 37/37 PASS and py_compile success.

Final successful run after adding the two cross-feature tests:
- Repository: EngBehroozNabizad/CASIO-Mohasebat
- Branch: main
- Commit checked out by runner: b671adf194834624725c147564f5ca3861427306
- Workflow: T02 Host Regression
- Run ID: 51586002111
- Job ID: 159439432300
- Runner: Ubuntu 26.04.1
- Python: CPython 3.13.18
- Test command: PYTHONPATH=src python -m unittest discover -s tests -v
- Observed output: Ran 39 tests in 0.015s; 39 individual tests reported ok; no FAIL or ERROR records.
- Compile command: python -m py_compile src/T02.py src/casio_structural/__init__.py src/casio_structural/frame2d.py tests/test_frame2d.py
- The test and compile steps, job and workflow all concluded success.

Earlier failed CI attempts were not hidden:

- Run 51584901462 (test commit f941046bf633c5eb136636d11ba6d0b1682dcbc3) failed one assertion in the new frame interaction test. The test had both ends effectively restrained and expected a reaction at the far node even though the rigidly constrained model had no member deformation and the far node correctly carried no resultant in that setup.
- Run 51585043063 (test commit 69e63da4de317af74b5093ba46372dba8a82a506) failed the same support-set expectation. In that geometry, the vertical load had zero horizontal lever arm from the master, so it did not activate master rotation or a far-end support reaction.
- The test geometry was corrected again: the slave now has a nonzero horizontal offset, the master rotation is free and controlled by a grounded rotational spring, and the attached frame member participates in the response. The final run above passed all 37 tests.
- These two failures were in the test scenario expectations/geometry; no solver code change was made to mask them. The failed runs remain documented here.

## Separate analytical checks

The explicit rigid-link transformations were checked independently from the solver equations:
- For a slave offset (dx,dy)=(2,1) and master state (ux,uy,rz)=(4,2.5,3), the expected slave state is (1,8.5,3).
- For a chained slave offset (3,3) from the root, the expected state is (-5,11.5,3).
- A point load at (dx,dy)=(2,1) with (Fx,Fy,M)=(100,0,20) has root generalized moment M_root = M - dy*Fx + dx*Fy = -80; with the root fully restrained, the balancing root support moment is +80.
- These checks validate selected kinematic and load-transfer formulas only. They are not an independent FEM software comparison or comprehensive engineering validation.

## Status separation

- **Written and registered:** exact rigid-link tree transformation, solver integration, tests, entry point, API contract, decision and logs are committed to GitHub.
- **Read back:** source, tests, API documentation, entry point, module/test guides, report, decision, README and PROJECT_STATUS are retrieved from GitHub after writes and SHA/marker checks are recorded.
- **Actually executed:** GitHub Actions final run 51586002111 executed all 39 tests and py_compile successfully on CPython 3.13.18. The 37-test run 51585292109 was an intermediate successful run before the last two cross-feature tests.
- **Independent analytical validation:** selected rigid-link kinematics and load moment-arm formulas checked separately; limited only.
- **FX-CG50/MicroPython 1.9.4:** not run.
- **57-question T02 regression:** not run.
- **Speed/memory benchmark and physical calculator:** not run.
- **General MPC:** not implemented. Current feature is only a directed forest of full planar rigid links.

## Limitations and next work

The current API does not support cycles, multiple independent masters for a slave, partial-DOF MPC equations, support restraints applied directly to slave nodes, settlement/prescribed support motion, finite-stiffness links, or separate internal link-force recovery. Next, complete boundary and release interaction tests for rigid groups, then implement an independent axial/truss element. Later, test MicroPython 1.9.4 on the FX-CG50 emulator and run the 57-question regression and resource benchmarks.
