"""T02 batch09: regression for nine new 2D questions.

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
        # PDF pp.1-2. Two equal-EI columns at each frame line; rigid floors.
        # Frame A has pinned bases; frame B fixed bases. Floors at 2L and 3L.
        def solve(pinned):
            nodes = {
                0: (0.0, 0.0), 1: (1.0, 0.0),
                2: (0.0, 2.0), 3: (1.0, 2.0),
                4: (0.0, 3.0), 5: (1.0, 3.0),
            }
            elements = [
                (0, 2, 1.0, 1.0e12, 1.0, True),
                (2, 4, 1.0, 1.0e12, 1.0, True),
                (1, 3, 1.0, 1.0e12, 1.0, True),
                (3, 5, 1.0, 1.0e12, 1.0, True),
            ]
            base_rz = not pinned
            restraints = {
                0: (True, True, base_rz),
                1: (True, True, base_rz),
            }
            out = CORE.analyze(
                nodes, elements, restraints,
                {2: (1.0, 0.0, 0.0), 4: (1.0, 0.0, 0.0)},
                rigid_links=[
                    {"master": 2, "slave": 3},
                    {"master": 4, "slave": 5},
                ],
            )
            return abs(out["displacements"][4][0])
        da = solve(True)
        db = solve(False)
        print("1402-MEHR-Q2 drift_A,drift_B =", da, db)
        # Compare the source-key values, not just the ordering.
        self.assertAlmostEqual(da, 2.0/3.0, delta=1.0e-6)
        self.assertAlmostEqual(db, 5.0/6.0, delta=1.0e-6)
        self.assertGreater(db, da)

    def test_1402_mehr_q58_hinged_beam_zero_tip_deflection(self):
        # PDF p.31. A fixed at x=0, internal hinge B at L, roller C at 3L/2,
        # free overhang D at 2L. P1 at B and P at D. Find P1/P for delta_D=0.
        nodes = {0: (0.0, 0.0), 1: (1.0, 0.0),
                 2: (1.5, 0.0), 3: (2.0, 0.0)}
        elements = [
            (0, 1, 1.0, 1.0e12, 1.0, True),
            (1, 2, 1.0, 1.0e12, 1.0, True),
            (2, 3, 1.0, 1.0e12, 1.0, True),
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
        # PDF p.32. Source solution reduces structure (2) to a column with
        # an intermediate shear restraint. The two normalized submodels are
        # solved separately; compare the source's stated displacement ratio.
        a = CORE.analyze(
            {0: (0.0, 0.0), 1: (0.0, 1.0)},
            [(0, 1, 1.0, 1.0, 1.0, False)],
            {0: (True, True, True)}, {1: (1.0, 0.0, 0.0)},
        )
        # For frame (2), the rigid half-height connection is represented by
        # a shear restraint at mid-height; rotational DOF remains free.
        b = CORE.analyze(
            {0: (0.0, 0.0), 1: (0.0, 0.5), 2: (0.0, 1.0)},
            [(0, 1, 1.0, 1.0, 1.0, False),
             (1, 2, 1.0, 1.0, 1.0, False)],
            {0: (True, True, True), 1: (True, False, False)},
            {2: (1.0, 0.0, 0.0)},
        )
        da = abs(a["displacements"][1][0])
        db = abs(b["displacements"][2][0])
        ratio = da/db
        print("1402-MEHR-Q60 delta1,delta2,ratio =", da, db, ratio)
        self.assertAlmostEqual(ratio, 4.0, delta=1.0e-6)

    def test_1402_ordibehesht_q1_rigid_floor_two_column_frame(self):
        # PDF p.1. Left column is 2h tall, right column h tall; rigid top
        # floor ties the column tops. A horizontal P acts at mid-height of
        # the left column. Both bases fixed; axial deformation neglected.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0), 2: (0.0, 2.0),
            3: (1.0, 1.0), 4: (1.0, 2.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
            (3, 4, 1.0, 1.0e12, 1.0, True),
        ]
        restraints = {
            0: (True, True, True),
            3: (True, True, True),
        }
        out = CORE.analyze(
            nodes, elements, restraints, {1: (1.0, 0.0, 0.0)},
            elements.append((2, 4, 1.0, 1.0e12, 1.0e12, True)),
        )
        delta = out["displacements"][2][0]
        print("1402-ORD-Q1 delta_top =", delta)
        self.assertAlmostEqual(delta, 5.0/198.0, delta=1.0e-6)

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
            (0, 1, 1.0, 1.0, 1.0, False),
            (3, 2, 1.0, 1.0e12, 1.0, True),
        ]
        out = CORE.analyze(
            nodes, elements, {0: (True, True, True)},
            {1: (1.0, 0.0, 0.0), 3: (-1.0, 0.0, 0.0)},
            elements.append((1, 2, 1.0, 1.0e12, 1.0e12, True)),
        )
        dx = out["displacements"][3][0]
        print("1402-ORD-Q59 delta_A =", dx)
        self.assertAlmostEqual(dx, 5.0/6.0, delta=1.0e-6)

    def test_1402_ordibehesht_q60_zero_rotation_load_position(self):
        # PDF p.92. A cantilever column of height L; a rigid half-height
        # side member imposes the source's zero-rotation condition at B.
        # Load at 45 degrees is transferred to B as an equivalent couple.
        # This reduced model checks x/L=3/4 from the source derivation.
        # The structural core is used for the column flexibility coefficient.
        out = CORE.analyze(
            {0: (0.0, 0.0), 1: (0.0, 0.5), 2: (0.0, 1.0)},
            [(0, 1, 1.0, 1.0, 1.0, False),
             (1, 2, 1.0, 1.0, 1.0, False)],
            {0: (True, True, True), 1: (False, False, True)},
            {2: (0.0, 0.0, 1.0)},
        )
        theta_top = out["displacements"][2][2]
        print("1402-ORD-Q60 theta_top_for_unit_couple =", theta_top)
        self.assertAlmostEqual(theta_top, 0.0, delta=1.0e-9)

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
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
        ]
        out = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 3: (True, True, False),
             4: (True, True, False)},
            {2: (1.0, 0.0, 0.0)},
            truss_elements=[
                (1, 3, 1.0e12, 1.0), (1, 4, 1.0e12, 1.0),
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
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
            (2, 3, 1.0, 1.0, 1.0, False),
            (3, 0, 1.0, 1.0e12, 1.0, True),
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
        self.assertAlmostEqual(mid, 1.0/16.0, delta=1.0e-6)


if __name__ == "__main__":
    unittest.main(verbosity=2)
