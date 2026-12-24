"""T02 standalone entry point; run from the Python app on the calculator.
Milestone 0.5 adds exact tree-based rigid-link MPC on top of grounded nodal springs.
"""
from casio_structural.frame2d import analyze, StructuralError


def main():
    print("T02 - 2D FRAME ENGINE / MILESTONE 0.5")
    print("Core API: casio_structural.frame2d.analyze")
    print("Current scope: linear frame, nodal/member loads, grounded springs and exact rigid links")
    print("Member loads: uniform, linear, point force and point couple")
    print("End releases: local start/end rotation release")
    print("Rigid links: exact master/slave kinematic constraints")
    print("Not yet implemented: independent truss elements, imposed deformations, P-Delta")


if __name__ == '__main__':
    main()
