"""T02 standalone entry point; run from the Python app on the calculator.
Milestone 0.6 adds independent axial truss members alongside the linear frame and exact tree-based rigid-link MPC.
"""
from casio_structural.frame2d import analyze, StructuralError


def main():
    print("T02 - 2D FRAME + TRUSS ENGINE / MILESTONE 0.6")
    print("Core API: casio_structural.frame2d.analyze")
    print("Current scope: linear frame and independent axial truss, nodal/member loads, grounded springs and exact rigid links")
    print("Member loads: uniform, linear, point force and point couple")
    print("End releases: local start/end rotation release")
    print("Rigid links: exact master/slave kinematic constraints")
    print("Truss API: truss_elements=(ni,nj,E,A)")
    print("Truss output: truss_end_forces_local")
    print("Not yet implemented: imposed deformations, P-Delta")


if __name__ == '__main__':
    main()
