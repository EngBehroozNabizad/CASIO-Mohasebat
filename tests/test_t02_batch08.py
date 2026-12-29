"""T02 batch08: ten previously untested F01/T02 questions.

Each model calls the flattened FX-CG50 T02CORE module directly. Where the
solver has no exact axial-inextensibility MPC, the model uses explicit
kinematic restraints or a documented high-EA axial truss. Reduced submodels
are used only where the source solution itself decomposes the structure.
"""
import importlib.util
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
        # PDF p.3. AB is a rigid column pinned at A; BC is flexible EI.
        # The axial-inextensible beam is represented by a high-EA truss.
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

    def test_1402_mehr_q59_rigid_arm_zero_midcolumn_displacement(self):
        # PDF p.32. Column AB=L is fixed at B. A rigid arm from A reaches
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
            nodes, elements, restraints, {3: (-1.0, 0.0, 0.0)},
            rigid_links=[{"master": 0, "slave": 3}],
        )
        dx_mid = out["displacements"][1][0]
        print("1402-MEHR-Q59 delta_mid =", dx_mid)
        self.assertAlmostEqual(dx_mid, 0.0, delta=1.0e-8)

    def test_1403_aban_q1_roller_support_horizontal_displacement(self):
        # PDF p.1. Fixed column AB and beam BC, C is a vertical roller.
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
        # PDF pp.1-2. Column of total height 2L is fixed at both ends;
        # horizontal beam has a left pin and a right free end with couple M.
        # Axial deformations are suppressed by member-axis translation fixes.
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
        # PDF pp.68-69. Symmetric fixed-base portal, L=1, h=2/3,
        # equal EI, q=1. A high-EA truss enforces top-beam axial restraint.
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

    def test_1403_mordad_q1_rigid_lower_column_rigid_top_beam_displacement(self):
        # PDF p.1. Lower column AM and top beam TB are rigid; MT is flexible.
        # A is a pin, B a vertical roller. Axial compatibility of MT requires
        # T-uy=0; with B-uy=0 and the rigid top beam this also fixes B-rz.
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

    def test_1403_mordad_q2_portal_beam_moment_ratio(self):
        # PDF pp.2-3. Pin-base portal, h=1, L=4/3, EI equal. Point load
        # acts at beam midspan. The ratio M_positive/M_negative is 2.
        length = 4.0 / 3.0
        height = 1.0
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
            0: (True, True, False),
            3: (True, True, False),
            1: (False, True, False),
            2: (False, True, False),
        }
        out = CORE.analyze(
            nodes, elements, restraints, {},
            member_loads=[{
                "element": 1, "type": "point_local",
                "x": length / 2.0, "py": -1.0,
            }],
            truss_elements=[(1, 2, 1.0e12, 1.0)],
        )
        f = out["element_end_forces_local"][1]
        m_end = abs(f[2])
        m_mid = abs(-f[2] + f[1] * length / 2.0)
        ratio = m_mid / m_end
        print("1403-MORDAD-Q2 Mmid/Mend =", ratio)
        self.assertAlmostEqual(ratio, 2.0, delta=1.0e-6)

    def test_1404_khordad_q2_symmetric_continuous_beam_moments(self):
        # PDF pp.2-3. Use symmetry: half of central span (L/2, EI=2)
        # and one outer span (L, EI=1). P/2 acts at the symmetry point.
        nodes = {0: (0.0, 0.0), 1: (1.0, 0.0), 2: (1.5, 0.0)}
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 2.0, False),
        ]
        restraints = {
            0: (True, True, False),
            1: (True, True, False),
            2: (True, False, True),
        }
        out = CORE.analyze(
            nodes, elements, restraints,
            {2: (0.0, -0.5, 0.0)},
        )
        f_outer = out["element_end_forces_local"][0]
        f_half = out["element_end_forces_local"][1]
        m_b = abs(f_outer[5])
        m_a = abs(f_half[5])
        print("1404-KHORDAD-Q2 MB,MA =", m_b, m_a)
        self.assertAlmostEqual(m_b, 3.0 / 56.0, delta=1.0e-7)
        self.assertAlmostEqual(m_a, 11.0 / 56.0, delta=1.0e-7)

    def test_1404_dey_q59_rigid_link_rotation_from_cantilever_deflections(self):
        # PDF p.83. The source solution decomposes the rigid BC rotation into
        # deflections of two cantilever arms AB (L/3) and CD (L/6), each under
        # q and the qL/4 end force transferred from the rigid member.
        left = CORE.analyze(
            {0: (0.0, 0.0), 1: (1.0 / 3.0, 0.0)},
            [(0, 1, 1.0, 1.0, 1.0, False)],
            {0: (True, True, True), 1: (True, False, False)},
            {1: (0.0, -0.25, 0.0)},
            member_loads=[{"element": 0, "type": "uniform_local", "qy": -1.0}],
        )
        right = CORE.analyze(
            {0: (0.0, 0.0), 1: (1.0 / 6.0, 0.0)},
            [(0, 1, 1.0, 1.0, 1.0, False)],
            {0: (True, False, False), 1: (True, True, True)},
            {0: (0.0, -0.25, 0.0)},
            member_loads=[{"element": 0, "type": "uniform_local", "qy": -1.0}],
        )
        delta_b = left["displacements"][1][1]
        delta_c = right["displacements"][0][1]
        theta = abs((delta_b - delta_c) / 0.5)
        print("1404-DEY-Q59 theta_BC =", theta)
        self.assertAlmostEqual(theta, 43.0 / 5184.0, delta=1.0e-7)

    def test_1405_aban_q18_rigid_floor_frame_displacement(self):
        # PDF pp.27-28. Three fixed-base columns and two rigid floor beams.
        # Column lengths: AB=2L; ED=DC=FG=L. All EI equal. Axial deformation
        # is neglected; rigid floor nodes have zero vertical translation and
        # rotation. Expected delta_B=2PL^3/(19EI).
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 2.0),
            2: (1.0, 0.0), 3: (1.0, 1.0), 4: (1.0, 2.0),
            5: (2.0, 0.0), 6: (2.0, 1.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (2, 3, 1.0, 1.0, 1.0, False),
            (3, 4, 1.0, 1.0, 1.0, False),
            (5, 6, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            0: (True, True, True),
            2: (True, True, True),
            5: (True, True, True),
            1: (False, True, True),
            3: (False, True, True),
        }
        out = CORE.analyze(
            nodes, elements, restraints, {1: (1.0, 0.0, 0.0)},
            rigid_links=[
                {"master": 1, "slave": 4},
                {"master": 3, "slave": 6},
            ],
        )
        dx_b = out["displacements"][1][0]
        print("1405-ABAN-Q18 delta_B =", dx_b)
        self.assertAlmostEqual(dx_b, 2.0 / 19.0, delta=1.0e-7)


if __name__ == "__main__":
    unittest.main()
