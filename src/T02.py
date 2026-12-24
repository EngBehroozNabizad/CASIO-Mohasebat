"""T02 standalone entry point; run from the Python app on the calculator.
This initial milestone exposes the 2D frame analysis module. User interface and
member-load/constraint features are added in later milestones.
"""
from casio_structural.frame2d import analyze, StructuralError


def main():
    print("T02 - 2D FRAME ENGINE / MILESTONE 0.1")
    print("Core API: casio_structural.frame2d.analyze")
    print("Current scope: linear frame, nodal loads, restrained DOFs")
    print("Not yet implemented: member loads, releases, springs, MPC, P-Delta")


if __name__ == '__main__':
    main()
