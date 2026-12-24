"""T02 standalone entry point; run from the Python app on the calculator.
Milestone 0.4 adds grounded nodal translational and rotational springs.
"""
from casio_structural.frame2d import analyze, StructuralError


def main():
    print("T02 - 2D FRAME ENGINE / MILESTONE 0.4")
    print("Core API: casio_structural.frame2d.analyze")
    print("Current scope: linear frame, nodal/member loads and grounded springs")
    print("Member loads: uniform, linear, point force and point couple")
    print("End releases: local start/end rotation release")
    print("Not yet implemented: MPC, truss elements, P-Delta")


if __name__ == '__main__':
    main()
