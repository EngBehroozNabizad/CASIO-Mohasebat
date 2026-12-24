# T02 Member Loads and End Releases API — Milestone 0.3

## Call signature
analyze(nodes, elements, restraints, loads, member_loads=None, releases=None)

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

## Scope limitations
This API does not implement translational/rotational springs, MPC, thermal/imposed deformations, geometric nonlinearity, or a full user interface. The solver remains first-order linear elastic Euler-Bernoulli frame analysis.
