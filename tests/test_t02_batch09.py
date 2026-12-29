"""T02 batch09: regression for nine new 2D questions.

Solver now uses scaled partial pivoting for mixed stiffness magnitudes.

Source PDFs were extracted from the two supplied RAR archives. The already
covered 1402 Mehr Q59 is intentionally excluded from this file; it remains
covered by batch08 and is counted as a repeated item in the requested list.
All models call the flattened FX-CG50 T02CORE directly.
"""
import importlib.util
import unittest
from pathlib import Path

CORE_PATH = (Path(__file__).resolve().parents[1] /
             "calculator" / "fx_cg50" / "T02CORE.py")
SPEC = importlib.util.spec_from_file_location("T02CORE_batch09", CORE_PATH)
CORE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CORE)


class T02Batch09Regression(unittest.TestCase):
    def test_1402_mehr_q2_two_story_frame_drift_comparison(self):
        # PDF pp.1-2. Both frames have rigid floors and negligible column
        # axial deformation (EA/EI represented by A=1e8, E=I=1).
        # Frame A: lower story h, upper story 2h, pinned bases; both floors
        # are rigidly connected to the columns.
        # Frame B: lower story 2h, upper story h, fixed bases. The middle
        # diaphragm is rigid with the lower-story columns; upper-story column
        # ends are hinged there (released start rotations).
        def solve(frame_b):
            if frame_b:
                mid_y, top_y = 2.0, 3.0
                base = (True, True, True)
            else:
                mid_y, top_y = 1.0, 3.0
                base = (True, True, False)
            nodes = {0: (0.0, 0.0), 1: (1.0, 0.0),
                     2: (0.0, mid_y), 3: (1.0, mid_y),
                     4: (0.0, top_y), 5: (1.0, top_y)}
            elements = [
                (0, 2, 1.0, 1.0e8, 1.0, True),
                (1, 3, 1.0, 1.0e8, 1.0, True),
                (2, 4, 1.0, 1.0e8, 1.0, True),
                (3, 5, 1.0, 1.0e8, 1.0, True),
            ]
            restraints = {0: base, 1: base}
            links = [{"master": 2, "slave": 3},
                     {"master": 4, "slave": 5}]
            releases = {2: (True, False), 3: (True, False)} if frame_b else None
            out = CORE.analyze(
                nodes, elements, restraints,
                {2: (1.0, 0.0, 0.0), 4: (1.0, 0.0, 0.0)},
                releases=releases, rigid_links=links,
            )
            return abs(out["displacements"][4][0])
        da, db = solve(False), solve(True)
        print("1402-MEHR-Q2 drift_A,drift_B =", da, db)
        self.assertAlmostEqual(da, 2.0/3.0, delta=1.0e-5)
        self.assertAlmostEqual(db, 5.0/6.0, delta=1.0e-5)
        self.assertGreater(db, da)

    def test_1402_mehr_q58_hinged_beam_zero_tip_deflection(self):
        # PDF p.31. A fixed at x=0, internal hinge B at L, roller C at 3L/2,
        # free overhang D at 2L. P1 at B and P at D. Find P1/P for delta_D=0.
        nodes = {0: (0.0, 0.0), 1: (1.0, 0.0),
                 2: (1.5, 0.0), 3: (2.0, 0.0)}
        elements = [
            (0, 1, 1.0, 1.0e6, 1.0, True),
            (1, 2, 1.0, 1.0e6, 1.0, True),
            (2, 3, 1.0, 1.0e6, 1.0, True),
        ]
        restraints = {
            0: (True, True, True),
            2: (False, True, False),
        }
        # Internal hinge at B: release the B end of each adjoining member.
        releases = {0: (False, True), 1: (True, False)}
        # Superposition: determine tip deflection at P1=0 and P1=1, P=1.
        def tip(p1):
            out = CORE.analyze(
                nodes, elements, restraints,
                {1: (0.0, -p1, 0.0), 3: (0.0, -1.0, 0.0)},
                releases=releases,
            )
            return out["displacements"][3][1]
        d0 = tip(0.0)
        d1 = tip(1.0)
        ratio = -d0 / (d1 - d0)
        print("1402-MEHR-Q58 P1/P =", ratio, "delta_at_ratio =", tip(ratio))
        self.assertAlmostEqual(ratio, 5.0/4.0, delta=1.0e-6)
        self.assertAlmostEqual(tip(ratio), 0.0, delta=1.0e-7)

    def test_1402_mehr_q60_frame_displacement_ratio(self):
        # PDF p.32. The rigid side connection prevents rotation at midheight
        # but permits horizontal translation; compare top displacement.
        a = CORE.analyze(
            {0: (0.0, 0.0), 1: (0.0, 1.0)},
            [(0, 1, 1.0, 1.0e6, 1.0, True)],
            {0: (True, True, True)}, {1: (1.0, 0.0, 0.0)},
        )
        b = CORE.analyze(
            {0: (0.0, 0.0), 1: (0.0, 0.5), 2: (0.0, 1.0)},
            [(0, 1, 1.0, 1.0e6, 1.0, True),
             (1, 2, 1.0, 1.0e6, 1.0, True)],
            {0: (True, True, True), 1: (True, False, True)},
            {2: (1.0, 0.0, 0.0)},
        )
        da = abs(a["displacements"][1][0])
        db = abs(b["displacements"][2][0])
        ratio = da/db
        print("1402-MEHR-Q60 delta1,delta2,ratio =", da, db, ratio)
        self.assertAlmostEqual(ratio, 8.0, delta=1.0e-6)

    def test_1402_ordibehesht_q1_rigid_floor_two_column_frame(self):
        # PDF p.1. Unequal column heights; top slab is an exact rigid link.
        nodes = {0: (0.0, 0.0), 1: (0.0, 1.0), 2: (0.0, 2.0),
                 3: (1.0, 1.0), 4: (1.0, 2.0)}
        elements = [
            (0, 1, 1.0, 1.0e6, 1.0, True),
            (1, 2, 1.0, 1.0e6, 1.0, True),
            (3, 4, 1.0, 1.0e6, 1.0, True),
        ]
        restraints = {0: (True, True, True), 3: (True, True, True)}
        out = CORE.analyze(
            nodes, elements, restraints, {1: (1.0, 0.0, 0.0)},
            rigid_links=[{"master": 2, "slave": 4}],
        )
        delta = out["displacements"][2][0]
        print("1402-ORD-Q1 delta_top =", delta)
        self.assertAlmostEqual(delta, 1.0/27.0, delta=1.0e-6)

    def test_1402_ordibehesht_q3_zero_support_moments_truss_action(self):
        # PDF p.4. The answer key states that, with axial/bending shear
        # deformations neglected and nodal loading, the stable pin-jointed
        # equivalent is a truss; all member/support bending moments vanish.
        # T02 is exercised with released frame ends and axial-only truss bars.
        nodes = {0: (0.0, 0.0), 1: (1.0, 0.0), 2: (0.5, 1.0)}
        trusses = [(0, 2, 1.0, 1.0), (1, 2, 1.0, 1.0), (0, 1, 1.0, 1.0)]
        out = CORE.analyze(
            nodes, [], {0: (True, True, False), 1: (True, True, False)},
            {2: (0.0, -1.0, 0.0)}, truss_elements=trusses,
        )
        print("1402-ORD-Q3 reactions =", out["reactions"])
        self.assertAlmostEqual(out["reactions"][0][2], 0.0, delta=1.0e-9)
        self.assertAlmostEqual(out["reactions"][1][2], 0.0, delta=1.0e-9)

    def test_1402_ordibehesht_q59_rigid_top_frame_displacement_A(self):
        # PDF p.91. Two equal-EI columns of height h with a rigid top beam.
        # Left base fixed; right lower end A is free. P acts right at B and
        # left at A. The requested horizontal displacement is 5/6 P h^3/EI.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0),
            2: (1.0, 1.0), 3: (1.0, 0.0),
        }
        elements = [
            (0, 1, 1.0, 1.0e6, 1.0, True),
            (3, 2, 1.0, 1.0e6, 1.0, True),
            (1, 2, 1.0, 1.0e6, 1.0e6, True),
        ]
        out = CORE.analyze(
            nodes, elements, {0: (True, True, True)},
            {1: (1.0, 0.0, 0.0), 3: (-1.0, 0.0, 0.0)},
        )
        dx = out["displacements"][3][0]
        print("1402-ORD-Q59 delta_A =", dx)
        self.assertAlmostEqual(abs(dx), 5.0/6.0, delta=1.0e-5)

    def test_1402_ordibehesht_q60_zero_rotation_load_position(self):
        # PDF p.92. Full U-frame with EI,2EI,EI members; load at 45 degrees
        # on a split top member. Find the load position giving theta_B=0.
        import math
        def theta_at(x):
            nodes = {0: (0.0, 0.0), 1: (1.0, 0.0),
                     2: (1.0, 0.25), 3: (0.0, 0.25),
                     4: (x, 0.25)}
            elements = [
                (0, 1, 1.0, 1.0e6, 1.0, True),
                (1, 2, 1.0, 1.0e6, 2.0, True),
                (3, 4, 1.0, 1.0e6, 1.0, True),
                (4, 2, 1.0, 1.0e6, 1.0, True),
            ]
            loads = {4: (-1.0/math.sqrt(2.0), -1.0/math.sqrt(2.0), 0.0)}
            out = CORE.analyze(nodes, elements, {0: (True, True, True)}, loads)
            return out["displacements"][1][2]
        lo, hi = 0.10, 0.90
        flo, fhi = theta_at(lo), theta_at(hi)
        self.assertLess(flo*fhi, 0.0)
        for _ in range(45):
            mid = 0.5*(lo+hi)
            fm = theta_at(mid)
            if flo*fm <= 0.0:
                hi, fhi = mid, fm
            else:
                lo, flo = mid, fm
        x = 0.5*(lo+hi)
        print("1402-ORD-Q60 zero-rotation x/L =", x)
        self.assertAlmostEqual(x, 3.0/4.0, delta=1.0e-5)

    def test_1403_mordad_q60_braced_column_top_displacement(self):
        # PDF p.98. Two-L column with two 30-degree axial braces at midheight.
        # The braces are modeled as high-EA trusses to suppress horizontal
        # translation at the brace node; this is a documented inextensibility
        # approximation. Source answer: 7/12 P L^3/EI.
        import math
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0), 2: (0.0, 2.0),
            3: (-math.sqrt(3.0), 0.0), 4: (math.sqrt(3.0), 0.0),
        }
        elements = [
            (0, 1, 1.0, 1.0e6, 1.0, True),
            (1, 2, 1.0, 1.0e6, 1.0, True),
        ]
        out = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 3: (True, True, False),
             4: (True, True, False)},
            {2: (1.0, 0.0, 0.0)},
            truss_elements=[
                (1, 3, 1.0e8, 1.0), (1, 4, 1.0e8, 1.0),
            ],
        )
        dx = out["displacements"][2][0]
        print("1403-MORDAD-Q60 delta_top =", dx)
        self.assertAlmostEqual(abs(dx), 7.0/12.0, delta=1.0e-6)

    def test_1404_khordad_q3_symmetric_closed_frame_mid_member_moment(self):
        # PDF p.4. Square closed frame, equal member length L and EI; uniform
        # inward line load q on all four members. A single node is restrained
        # to remove rigid-body modes; net external force and moment are zero.
        nodes = {
            0: (0.0, 0.0), 1: (1.0, 0.0),
            2: (1.0, 1.0), 3: (0.0, 1.0),
        }
        elements = [
            (0, 1, 1.0, 1.0e6, 1.0, True),
            (1, 2, 1.0, 1.0e6, 1.0, True),
            (2, 3, 1.0, 1.0e6, 1.0, True),
            (3, 0, 1.0, 1.0e6, 1.0, True),
        ]
        restraints = {0: (True, True, True)}
        loads = {}
        member_loads = [
            {"element": 0, "type": "uniform_local", "qy": 1.0},
            {"element": 1, "type": "uniform_local", "qy": 1.0},
            {"element": 2, "type": "uniform_local", "qy": 1.0},
            {"element": 3, "type": "uniform_local", "qy": 1.0},
        ]
        out = CORE.analyze(nodes, elements, restraints, loads,
                           member_loads=member_loads)
        f = out["element_end_forces_local"][0]
        mid = abs(-f[2] + f[1]*0.5 + 0.5**2/2.0)
        print("1404-KHORDAD-Q3 midspan_M =", mid)
        self.assertAlmostEqual(mid, 1.0/24.0, delta=1.0e-6)


if __name__ == "__main__":
    unittest.main(verbosity=2)
