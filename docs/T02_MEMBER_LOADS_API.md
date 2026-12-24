# T02 Frame2D API — Member Loads, End Releases and Grounded Springs — Milestone 0.4

## Call signature
analyze(nodes, elements, restraints, loads, member_loads=None, releases=None, springs=None)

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
- `k` is the positive finite rotational stiffness about the node's global `rz) degree of freedom, with moment/radian units.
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

## Scope limitations
This API does not implement springs between two nodes, member-end springs, MPC, independent truss elements, thermal/imposed deformations, geometric nonlinearity, full N/V/M diagrams, or a full user interface. The solver remains first-order linear elastic Euler-Bernoulli frame analysis.
