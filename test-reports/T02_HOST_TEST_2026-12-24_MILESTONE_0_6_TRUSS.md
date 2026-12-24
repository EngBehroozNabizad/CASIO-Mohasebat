# T02 Host Test Report — Milestone 0.6 Independent Truss — 2026-12-24

## Scope
Milestone 0.6 adds an independent axial-only truss member list to the existing linear 2D frame solver. The existing per-node DOFs remain (ux, uy, rz). Truss members contribute stiffness only to the four end translations; they do not add bending, transverse shear or rotational stiffness.

## API and implementation
- `analyze(..., rigid_links=None, truss_elements=None)`; new optional argument appended to preserve prior positional calls.
- Each truss: `(node_i, node_j, E, A)`.
- Global axial stiffness: (EA/L), direction vector ([-c,-s,c,s]), global translational block (K_t=(EA/L)d^T d).
- `member_loads` and `releases` continue to index frame `elements` only.
- New result key `truss_end_forces_local`, one 6-value tuple per truss in input order: ((-N,0,0,+N,0,0)), tension positive.
- Frame end actions remain in `element_end_forces_local`.
- The solver rejects unstable transverse mechanisms instead of treating an axial-only member as a complete restraint.

## Six added tests
1. Horizontal axial bar: closed-form (u=PL/(EA)), support reaction and local axial end-force recovery.
2. Inclined 3-4-5 truss with an orthogonal grounded spring.
3. Mixed frame/truss series load path with both member-force outputs.
4. Truss attached at a frame joint where the frame end rotation is released; the truss adds no rotational stiffness.
5. A free transverse truss mechanism is rejected as singular.
6. Invalid container/entry, bad node IDs, equal node IDs, zero length, non-positive or non-finite properties are rejected.

The preceding MPC suite also includes tests for independent roots, multiple simultaneous slave/root springs, double-end frame release, and free root rotation mechanisms. Total suite: 49 test methods.

## Actual CI execution history
### First truss CI — incomplete/failing
- Run: `51590358572`; job: `159453895832`.
- Checked-out commit: `27868f1303df2881e77c0da083e48549ea590ea7`.
- Environment: Ubuntu 26.04.1; CPython 3.13.18.
- Unit-test command: `PYTHONPATH=src python -m unittest discover -s tests -v`.
- Observed: `Ran 49 tests in 0.013s`; `OK`.
- Compile command failed on line 14 of `src/T02.py`: unterminated string literal in the diagnostic print. This run is not classified as fully successful.

### Corrective commit
- Commit: `e24a1315875a5f49764017feef1c7629d5ae61f1`.
- Fixed the split diagnostic string into separate print calls and updated the module description to Milestone 0.6.
- T02 entry point was read back from GitHub after the corrective commit.

### Final CI — full success
- Run: `51590527749`; job: `159454466313`.
- Checked-out commit: `e24a1315875a5f49764017feef1c7629d5ae61f1`.
- Environment: Ubuntu 26.04.1; CPython 3.13.18.
- Unit-test command: `PYTHONPATH=src python -m unittest discover -s tests -v`.
- Observed: `Ran 49 tests in 0.018s`; `OK`.
- Compile command: `python -m py_compile src/T02.py src/casio_structural/__init__.py src/casio_structural/frame2d.py tests/test_frame2d.py`.
- Test step, compile step, job and workflow all concluded success.

## Read-back
After writes, the following files were retrieved from GitHub and their Blob SHAs confirmed:
- `src/casio_structural/frame2d.py`: `5bfc9e1ffe6a94fcabb9da13e5e53d33d6c1d456`.
- `tests/test_frame2d.py`: `3e631ee4824fc494612320ab597f7994214facb3`; 49 test methods and all six truss test names present.
- `src/T02.py` corrective version: `2d0977e151300b2643b9826a8d5faf83f07dd5e6`.
- `docs/T02_MEMBER_LOADS_API.md`: `54b99b37ba962b156b609e9fc0178b8063e5413d`.
- `src/casio_structural/README.md`: `92214af941711658ea48b50a075bedf75d739914`.
- `tests/README.md`: `c024bc3b03261863432d1e813a90cd771bad04d3`.

## Independent analytical checks and limits
Expected values in tests use separate closed-form axial bar response, direction cosines for a 3-4-5 member, series axial stiffness/load path and static equilibrium. These are limited analytical references. No comparison against ETABS, SAP2000, OpenSees, another independent FEM solver, or full engineering design validation has been performed.

Not yet performed:
- FX-CG50/MicroPython 1.9.4 compatibility and memory/speed measurement.
- Physical fx-CG50 hardware.
- 57-question T02 regression.
- Truss distributed/point member loads, truss end releases, buckling or design checks.
- Thermal/imposed deformations and P-Delta.

## Status separation
- Written and registered: source, six regression tests, API contract, module guide and entry point are in GitHub.
- Read back: source, test file and API/README documents listed above were fetched again; SHA values recorded.
- Actually executed: final GitHub Actions run 51590527749 ran all 49 tests and py_compile successfully.
- Independently validated: selected closed-form axial and equilibrium cases only; no external FEM comparison.
