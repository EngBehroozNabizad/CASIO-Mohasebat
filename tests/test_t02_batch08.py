"""T02 fourth ten-question regression batch (2026-12-29).

All ten cases are selected from the 55-row F01/T02 index and had no prior
question-specific flat-T02CORE regression. Geometry/supports are transcribed
from the cited source pages. Large axial trusses are explicit numerical
approximations for axial-inextensibility where the solver has no MPC for it.
"""
import importlib.util
import math
import unittest
from pathlib import Path


def load_core():
    path = (Path(__file__).resolve().parents[1] /
            "calculator" / "fx_cg50" / "T02CORE.py")
    spec = importlib.util.spec_from_file_location("T02CORE_batch08", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CORE = load_core()


class T02Batch08Regression(unittest.TestCase):
    def test_1402_ordibehesht_q2_rigid_column_beam_tip_displacement(self):
        # PDF page 3. AB is a rigid column pinned at A; BC is a flexible
        # beam, C is a vertical roller. Axial inextensibility of BC is
        # represented by a high-EA axial truss in parallel with its frame.
        nodes = {0: (0.0, 0.0), 1: (0.0, 1.0), 2: (1.0, 1.0)}
        elements = [(1, 2, 1.0, 1.0, 1.0, False)]
        restraints = {
            0: (True, True, False),
            2: (False, True, False),
        }
        out = CORE.analyze(
            nodes, elements, restraints, {1: (1.0, 0.0, 0.0)},
            rigid_links=[{"master": 0, "slave": 1}],
            truss_elements=[(1, 2, 1.0e12, 1.0)],
        )
        dx = out["displacements"][2][0]
        print("1402-ORD-Q2 delta_C =", dx)
        self.assertAlmostEqual(dx, 1.0 / 3.0, delta=1.0e-7)

    def test_1402_ordibehesht_q59_rigid_top_frame_displacement(self):
        # PDF page 91. Two EI columns and a rigid top beam; left base fixed,
        # right lower end A is free in x and loaded oppositely to the top load.
        # Neglected column axial deformation fixes the vertical translations
        # at the top and at the free lower end; the rigid top beam has zero
        # rotation under these axial-inextensibility constraints.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0),
            2: (1.0, 1.0), 3: (1.0, 0.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (3, 2, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            0: (True, True, True),
            1: (False, True, False),
        }
        out = CORE.analyze(
            nodes, elements, restraints,
            {1: (1.0, 0.0, 0.0), 3: (-1.0, 0.0, 0.0)},
            rigid_links=[{"master": 1, "slave": 2}],
            truss_elements=[
                (0, 1, 1.0e12, 1.0),
                (3, 2, 1.0e12, 1.0),
            ],
        )
        dx = out["displacements"][3][0]
        print("1402-ORD-Q59 delta_A =", dx)
        self.assertAlmostEqual(abs(dx), 5.0 / 6.0, delta=1.0e-7)

    def test_1402_ordibehesht_q60_zero_rotation_load_position(self):
        # PDF page 92. U-frame: fixed A,C; EI on horizontal members and 2EI
        # on DB. Axial deformations are suppressed by x restraints at B,D
        # and a high-EA axial truss parallel to DB.
        nodes = {
            0: (0.0, 0.0), 1: (1.0, 0.0),
            2: (0.0, 0.5), 3: (1.0, 0.5),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (2, 3, 1.0, 1.0, 1.0, False),
            (1, 3, 1.0, 1.0, 2.0, False),
        ]
        restraints = {
            0: (True, True, True),
            2: (True, True, True),
            1: (True, False, False),
            3: (True, False, False),
        }
        out = CORE.analyze(
            nodes, elements, restraints, {},
            member_loads=[{
                "element": 1, "type": "point_local", "x": 0.75,
                "px": -1.0 / math.sqrt(2.0),
                "py": -1.0 / math.sqrt(2.0),
            }],
            truss_elements=[(1, 3, 1.0e12, 1.0)],
        )
        theta_b = out["displacements"][1][2]
        print("1402-ORD-Q60 theta_B =", theta_b)
        self.assertAlmostEqual(theta_b, 0.0, delta=1.0e-8)

    def test_1402_mehr_q58_internal_hinge_overhang_zero_tip_displacement(self):
        # PDF page 31. AB=L, BC=CD=L/2; A fixed, C vertical roller,
        # internal hinge at B. P=1 at D; answer-key P1/P=5/4 at B.
        nodes = {
            0: (0.0, 0.0), 1: (1.0, 0.0),
            2: (1.5, 0.0), 3: (2.0, 0.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
            (2, 3, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            0: (True, True, True),
            1: (False, False, True),
            2: (False, True, False),
        }
        out = CORE.analyze(
            nodes, elements, restraints,
            {1: (0.0, -1.25, 0.0), 3: (0.0, -1.0, 0.0)},
            releases={0: (False, True), 1: (True, False)},
            truss_elements=[
                (0, 1, 1.0e12, 1.0),
                (1, 2, 1.0e12, 1.0),
                (2, 3, 1.0e12, 1.0),
            ],
        )
        tip = out["displacements"][3][1]
        print("1402-MEHR-Q58 delta_D =", tip)
        self.assertAlmostEqual(tip, 0.0, delta=1.0e-8)

    def test_1402_mehr_q59_rigid_arm_zero_midcolumn_displacement(self):
        # PDF page 32. Column AB=L is fixed at B. A rigid arm from A reaches
        # (L/3,x), where a unit horizontal force acts. The axial column DOFs
        # are suppressed; the rigid arm is an exact rigid-link transform.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 0.5), 2: (0.0, 1.0),
            3: (1.0 / 3.0, 5.0 / 6.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            0: (False, True, False),
            1: (False, True, False),
            2: (True, True, True),
        }
        out = CORE.analyze(
            nodes, elements, restraints,
            {3: (-1.0, 0.0, 0.0)},
            rigid_links=[{"master": 0, "slave": 3}],
        )
        dx_mid = out["displacements"][1][0]
        print("1402-MEHR-Q59 delta_mid =", dx_mid)
        self.assertAlmostEqual(dx_mid, 0.0, delta=1.0e-8)

    def test_1403_aban_q1_roller_support_horizontal_displacement(self):
        # PDF page 1. Fixed column AB and beam BC, C is a vertical roller.
        # Column axial deformation is suppressed by fixing B-uy; beam axial
        # inextensibility is approximated by a high-EA truss parallel to BC.
        nodes = {0: (0.0, 0.0), 1: (0.0, 1.0), 2: (1.0, 1.0)}
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            0: (True, True, True),
            1: (False, True, False),
            2: (False, True, False),
        }
        out = CORE.analyze(
            nodes, elements, restraints, {1: (1.0, 0.0, 0.0)},
            truss_elements=[(1, 2, 1.0e12, 1.0)],
        )
        dx = out["displacements"][2][0]
        print("1403-ABAN-Q1 delta_C =", dx)
        self.assertAlmostEqual(dx, 7.0 / 48.0, delta=1.0e-7)

    def test_1403_aban_q2_frame_tip_vertical_displacement_under_couple(self):
        # PDF pages 1-2. Column of total height 2L is fixed at both ends;
        # horizontal beam has a left pin and a right free end with couple M.
        # Axial deformations are suppressed by fixing the corresponding
        # member-axis translations at the intermediate and free nodes.
        nodes = {
            0: (0.0, 1.0), 1: (1.0, 1.0), 2: (2.0, 1.0),
            3: (1.0, 2.0), 4: (1.0, 0.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
            (4, 1, 1.0, 1.0, 1.0, False),
            (1, 3, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            0: (True, True, False),
            1: (True, True, False),
            2: (True, False, False),
            3: (True, True, True),
            4: (True, True, True),
        }
        out = CORE.analyze(nodes, elements, restraints,
                           {2: (0.0, 0.0, -1.0)})
        dy = out["displacements"][2][1]
        print("1403-ABAN-Q2 delta_C =", dy)
        self.assertAlmostEqual(abs(dy), 13.0 / 22.0, delta=1.0e-7)

    def test_1403_aban_q60_portal_midspan_moment_equals_end_moment(self):
        # PDF pages 68-69. Symmetric fixed-base portal, L=1, h=2/3,
        # equal EI, q=1. Axial inextensibility is enforced by top-node
        # vertical restraints and a high-EA truss along the top beam.
        length = 1.0
        height = 2.0 / 3.0
        nodes = {
            0: (0.0, 0.0), 1: (0.0, height),
            2: (length, height), 3: (length, 0.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
            (3, 2, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            0: (True, True, True),
            3: (True, True, True),
            1: (False, True, False),
            2: (False, True, False),
        }
        out = CORE.analyze(
            nodes, elements, restraints, {},
            member_loads=[{"element": 1, "type": "uniform_local", "qy": -1.0}],
            truss_elements=[(1, 2, 1.0e12, 1.0)],
        )
        f = out["element_end_forces_local"][1]
        mid = abs(-f[2] + f[1] * 0.5 - 1.0 * 0.5 ** 2 / 2.0)
        end = abs(f[2])
        print("1403-ABAN-Q60 Mmid,Mend =", mid, end)
        self.assertAlmostEqual(mid, end, delta=1.0e-7)

    def test_1403_mordad_q2_portal_beam_moment_ratio(self):
        # PDF pages 2-3. Pin-base portal, L/h=3, EI equal. A point load
        # acts at beam midspan. Axial inextensibility is approximated by a
        # high-EA truss along the top beam and fixed column-top uy DOFs.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0),
            2: (3.0, 1.0), 3: (3.0, 0.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
            (3, 2, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            0: (True, True, False),
            3: (True, True, False),
            1: (False, True, False),
            2: (False, True, False),
        }
        out = CORE.analyze(
            nodes, elements, restraints, {},
            member_loads=[{
                "element": 1, "type": "point_local",
                "x": 1.5, "py": -1.0,
            }],
            truss_elements=[(1, 2, 1.0e12, 1.0)],
        )
        f = out["element_end_forces_local"][1]
        m_end = abs(f[2])
        m_mid = abs(-f[2] + f[1] * 1.5)
        ratio = m_mid / m_end
        print("1403-MORDAD-Q2 Mmid/Mend =", ratio)
        self.assertAlmostEqual(ratio, 2.0, delta=1.0e-6)

    def test_1403_mordad_q1_rigid_lower_column_rigid_top_beam_displacement(self):
        # PDF page 1. Lower column AM and top beam TB are rigid; MT is the
        # flexible EI column. A is a pin, B a vertical roller. A high-EA
        # axial truss parallel to MT enforces the neglected axial deformation.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0),
            2: (0.0, 2.0), 3: (1.0, 2.0),
        }
        elements = [(1, 2, 1.0, 1.0, 1.0, False)]
        restraints = {
            0: (True, True, False),
            3: (False, True, True),
        }
        out = CORE.analyze(
            nodes, elements, restraints, {1: (1.0, 0.0, 0.0)},
            rigid_links=[
                {"master": 0, "slave": 1},
                {"master": 3, "slave": 2},
            ],
        )
        dx_b = out["displacements"][3][0]
        print("1403-MORDAD-Q1 delta_B =", dx_b)
        self.assertAlmostEqual(abs(dx_b), 3.0 / 2.0, delta=1.0e-6)


if __name__ == "__main__":
    unittest.main()
