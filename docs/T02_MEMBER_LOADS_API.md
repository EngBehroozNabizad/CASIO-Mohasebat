# T02 Frame2D API — Frame, Truss, Member Loads, Releases, Springs and Rigid Links — Milestone 0.6

## Call signature
analyze(nodes, elements, restraints, loads, member_loads=None, releases=None, springs=None, rigid_links=None, truss_elements=None, initial_deformations=None)

member_loads is an optional list of dictionaries. Each dictionary must contain an integer element index and a type.

## Supported load types

### Uniform local distributed load
~~~python
{'element': 0, 'type': 'uniform_local', 'qx': 0.0, 'qy': -12.0}
~~~
qx and qy are constant force per unit length in local +x and +y directions. Either component may be omitted and defaults to zero.

### Linearly varying local distributed load
~~~python
{'element': 0, 'type': 'linear_local',
 'qx0': 0.0, 'qy0': -8.0, 'qx1': 0.0, 'qy1': -16.0}
~~~
The 0 values apply at the member start; 1 values apply at the member end. Each component varies linearly.

### Concentrated local force and/or couple
~~~python
{'element': 0, 'type': 'point_local',
 'x': 1.25, 'px': 0.0, 'py': -20.0, 'mz': 0.0}
~~~
x is measured from the member start in the local +x direction. px and py are local force components; mz is a local concentrated couple. Omitted force/couple components default to zero. x must lie within [0, L].

## End rotational releases

releases is an optional dictionary mapping each element index to a pair of booleans:

~~~python
releases = {
    0: (True, False),  # release local start rotation only
    1: (False, True),  # release local end rotation only
    2: (True, True),   # release both local end rotations
}
~~~

The first flag releases the local rz at the element start; the second releases local rz at the element end. Translational degrees of freedom are not released by this API. The released local rotational degrees of freedom are statically condensed from the element stiffness matrix and consistent member-load vector. During post-processing, the released rotations are recovered from the internal element equilibrium equations so the corresponding local end moments can be checked.

If every incident member releases a node's rotational DOF, that DOF is treated as inactive when it has no applied nodal moment. A nodal moment applied to such a disconnected released rotation is rejected with StructuralError. A release mapping with an invalid element index or non-boolean flag pair is also rejected.

## Sign convention
Positive qx/px act along local +x; positive qy/py act along local +y; positive mz acts about local +rz. Units must be consistent throughout the model. Distributed load values have force/length units; point loads have force units; point couples have force-length units.

## Numerical method
- Distributed loads are integrated with three-point Gauss-Legendre quadrature on the member's normalized interval.
- Axial consistent loads use linear interpolation functions.
- Transverse consistent loads use cubic Hermite beam interpolation functions.
- Point forces use the corresponding interpolation functions at x/L.
- Point couples use the derivatives of the Hermite interpolation functions.
- Local consistent nodal loads are transformed to global coordinates and assembled.
- Released local end rotations are statically condensed from the element stiffness and equivalent load; the unreleased DOFs are mapped to global coordinates.
- Released end rotations are recovered from the element equilibrium equations for end-force recovery.

## Error handling
Unsupported load types, non-dictionary loads, missing/invalid member indices, point loads outside the member length, invalid release definitions, and nodal moments on disconnected released rotations raise StructuralError.


## Grounded nodal springs

The optional `springs` argument is a list of grounded spring dictionaries. Every spring connects one existing model node to fixed ground. A spring between two model nodes or a spring attached directly to a member end is not supported by this API.

### Translational spring

~~~python
springs = [
    {'node': 2, 'type': 'translational', 'k': 25000.0, 'angle_rad': 1.5707963267948966}
]
~~~

- `node` is an existing node identifier.
- `k` is the positive finite translational stiffness, with force/length units.
- `angle_rad` is required and is measured in radians counter-clockwise from global +X. It defines the spring axis in the global XY plane; it is not a local member angle.
- The positive unit direction is `e = (cos(angle_rad), sin(angle_rad))`.
- The signed spring deformation is `delta = ux*cos(angle_rad) + uy*sin(angle_rad)`.
- The stiffness contribution to the node's global XY block is `k * [[c*c, c*s], [c*s, s*s]]`.
- The restoring force acting on the node is `-k*delta*e`.

A zero angle gives a spring along global +X; pi/2 radians gives a spring along global +Y. Multiple springs can be defined at one node. Their stiffness contributions are assembled additively, including the global coupling terms of inclined springs.

### Rotational spring

~~~python
springs = [
    {'node': 2, 'type': 'rotational', 'k': 18000.0}
]
~~~

- `node` is an existing node identifier.
- `k` is the positive finite rotational stiffness about the node's global `rz` degree of freedom, with moment/radian units.
- The spring deformation is the nodal rotation `rz`.
- The restoring moment acting on the node is `-k*rz`.

### Output and interaction with releases

The result dictionary contains `spring_forces`, with one record per spring in input order:
- Translational: `node`, `type`, `deformation`, scalar `force`, and global restoring components `fx` and `fy`.
- Rotational: `node`, `type`, `rotation`, and restoring `moment`.

The reported spring force/moment uses the restoring sign acting on the node. It is not a support reaction at a separately modelled support object.

Spring stiffness is assembled into the global stiffness matrix before the released-rotation inactive-DOF check. Thus a grounded rotational spring can provide stiffness to a node rotation whose incident member ends are all released. Other unrestrained zero-stiffness DOFs and mechanisms are not automatically restrained by this feature; the linear solver must still reject unstable free systems.

### Input validation and scope

- `springs` must be a list or tuple of dictionaries.
- Every node identifier must exist in `nodes`.
- `type` must be `translational` or `rotational`.
- `k` must be numeric, finite, and strictly positive; Boolean values are rejected.
- Translational springs require a finite `angle_rad`; no implicit direction is assumed.
- Gap, preload, nonlinear behavior, spring damping, inter-node springs, local-member-axis spring orientation, and member-end spring definitions are not implemented.


## Exact rigid-link MPC

The optional `rigid_links` argument imposes exact rigid-body kinematic relations between selected pairs of existing nodes. It is not a high-stiffness approximation and does not add a physical beam/column element.

Input:

~~~python
rigid_links = [
    {'master': 0, 'slave': 1},
    {'master': 1, 'slave': 2},
]
~~~

The global coordinates already stored in `nodes` define each link arm. For a link from master (m) to slave (s):

- `dx = x_s - x_m` and `dy = y_s - y_m`.
- `ux_s = ux_m - dy * rz_m`.
- `uy_s = uy_m + dx * rz_m`.
- `rz_s = rz_m).

Here `rz` is the small-rotation DOF in radians and coordinates/displacements must use consistent length units. The equations are the exact linearized rigid-body kinematic relations used by the small-displacement 2D frame formulation.

### Graph rules and support rules

- `rigid_links` must be a list/tuple of dictionaries containing `master` and `slave` node IDs.
- Both node IDs must exist and must be different.
- A slave may have only one direct master. A master may have several slaves.
- Chains are allowed; link order in the input list does not determine the resolution order.
- Cycles and malformed graphs are rejected with `StructuralError`.
- Links form a directed forest. Nodes that are not slaves are independent roots.
- **Every nonzero/fixed support restraint must be assigned to a root/master node. A restraint flag set to True on a slave node is rejected.** When a support is physically located at one point of a rigid group, define that point as the root/master for the group.
- Springs may be defined at root or slave nodes. Their stiffness/load effects are transformed with the same MPC matrix.

### Exact reduction and result interpretation

The solver constructs a transformation (u=Tq), where (u) contains all physical node DOFs and (q) contains the three independent DOFs of each root node. It assembles the reduced system by congruence and virtual-work-consistent load transfer:

[
K_r = T^T K T, qquad F_r = T^T F.
]

Member stiffness, member equivalent loads, nodal loads and grounded spring stiffness are all included before reduction. No penalty stiffness is introduced.

- `global_stiffness` remains the full physical nodal matrix before MPC reduction.
- `rigid_link_stiffness` is returned when rigid links are used and contains the reduced matrix (K_r).
- `displacements` reports physical DOFs for every original node, including derived slave displacements.
- `reactions` reports support/resultant reactions at root nodes only. Slave-level MPC constraint forces are internal to the rigid-link group and are not returned as separate nodal support reactions.
- `element_end_forces_local` remains the local end-force result for each flexible frame element; rigid links are constraints, not force-reporting elements.

The released-rotation inactive-DOF shortcut is not applied when rigid links are present. A linked node rotation is a physical rigid-body DOF; a true unsupported mechanism must remain visible and be rejected by the reduced stiffness singularity check.

### Current limitations

This milestone implements rigid-link trees only. It does not implement arbitrary cyclic MPC equations, multiple independent masters for one slave, prescribed support displacements/settlements, support restraints applied directly to slave nodes, finite-stiffness semi-rigid links, or rigid-link element force recovery. A rigid link imposes the full 3-DOF planar rigid relation; partial-DOF constraints require a later general MPC feature.


## Independent axial/truss elements

The optional `truss_elements` argument defines axial-only members independently from the `elements` frame-member list. Each truss entry is a 4-item tuple/list:

~~~python
truss_elements = [
    (node_i, node_j, E, A),
]
~~~

- `node_i` and `node_j` are existing, distinct node IDs.
- `E` is the positive finite elastic modulus.
- `A` is the positive finite cross-sectional area.
- The global node coordinates determine member length and direction.
- Each node retains the solver's three global DOFs `(ux, uy, rz)`; the truss contributes stiffness only to the two translational DOFs at each end. It contributes no bending, shear, transverse-local stiffness, or rotational stiffness.
- Axial stiffness is `EA/L`. The global 4-by-4 translational stiffness is assembled into the corresponding translational rows/columns of the full 6-DOF-per-node model.
- A zero-stiffness truss-end rotation is treated as an inactive rotation when no rigid-link transformation is active. A nodal moment applied to a rotational DOF with no rotational resistance raises `StructuralError`. In a model with `rigid_links`, the reduced-system singularity check remains authoritative and does not remove linked rotations.
- `member_loads` and `releases` continue to index only the frame `elements` list. Truss members do not have rotational end releases in this milestone and no equivalent distributed/point truss-member load API is implemented; nodal loads may be applied at their end nodes.
- Frame end actions remain in `element_end_forces_local`. The separate `truss_end_forces_local` list returns one six-entry tuple per truss in input order: `(-N, 0, 0, +N, 0, 0)`. Positive `N` denotes tension under the adopted local +x orientation; compression is negative.
- Truss member-end transverse forces and moments are zero by definition in this axial-only element. The output is not a full stress/strain, buckling, or design check.

Invalid container/item shape, missing/equal nodes, zero length, non-finite properties, or non-positive `E`/`A` raise `StructuralError`.



## Interaction with exact rigid links and grounded springs

Truss stiffness is assembled into the full physical global matrix before any exact rigid-link reduction. When `rigid_links` are supplied, the same transformation is applied to the combined frame, truss, and grounded-spring system:

- `K_r = T^T K_global T` and `F_r = T^T F_global`.
- A truss may connect nodes belonging to two different rigid-link groups; the resulting axial stiffness couples the independent root DOFs through the linked-node kinematics.
- Grounded translational or rotational springs may be attached to a root or a slave node. A spring on a slave contributes through the same transformation and its physical force is recovered at that slave.
- Supports with any active restraint flag remain forbidden directly on a slave node; define supports at the group's root/master.
- The reduced-system singularity check remains authoritative. A truss or a set of rigid links must not be assumed to restrain a common/free rotation merely because the member has axial stiffness.

The regression suite includes a truss joining two independent rigid-link groups with both a slave translational spring and a root rotational spring, checks force/moment equilibrium and end-force recovery, rejects an unconstrained common-rotation mechanism, and rejects a support assigned directly to a slave.


## Scope limitations
This API does not implement springs between two nodes, member-end springs, general multi-point constraints beyond the exact rigid-link tree described below, distributed/point loads along truss members, rotational releases on trusses, frame initial strain/curvature and prescribed support displacements, geometric nonlinearity, full N/V/M diagrams, or a full user interface. The solver remains first-order linear elastic Euler-Bernoulli frame analysis.


## Constant axial initial strain on truss members

The optional `initial_deformations` argument currently supports a constant axial free strain on independent truss members only:

~~~python
initial_deformations = [
    {"member_type": "truss", "element": 0, "axial_strain": 0.0012}
]
~~~

- `element` is the zero-based index in `truss_elements`, not in frame `elements`.
- `axial_strain` is dimensionless and positive for free elongation.
- The equivalent global nodal load is assembled as the transformed local pair `[-EA*epsilon_0, +EA*epsilon_0]` before exact rigid-link reduction.
- Recovered axial force is `N=EA/L*(delta_u-epsilon_0*L)`; positive is tension and negative is compression.
- A free member expands by `epsilon_0*L` and has zero axial force. A fully restrained member under positive free strain is in compression.
- One record per truss is allowed. Duplicate records, invalid indices, non-finite/Boolean strain, a frame record, or curvature on a truss raise `StructuralError`.
- Frame initial strain/curvature and prescribed support displacements are not implemented yet; they remain design items in `docs/T02_INITIAL_DEFORMATIONS_CONTRACT.md`.

