"""T02 standalone entry point; run from the Python app on the calculator.
Milestone 0.2 adds consistent local member loads to the 2D frame engine.
"""
from casio_structural.frame2d import analyze, StructuralError


def main():
    print("T02 - 2D FRAME ENGINE / MILESTONE 0.2")
    print("Core API: casio_structural.frame2d.analyze")
    print("Current scope: linear frame, nodal and local member loads")
    print("Member loads: uniform, linear, point force and point couple")
    print("Not yet implemented: releases, springs, MPC, P-Delta")


if __name__ == '__main__':
    main()
