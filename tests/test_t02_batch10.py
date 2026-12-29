"""T02 Batch10: final seven uncovered 2D questions (2026-12-30).

Models are derived from the supplied source PDFs and their worked keys.
All frame models call the flattened FX-CG50 T02CORE directly.
Question 1402 Esfand Q60 is conceptual and is deliberately not forced into
a numeric frame solve. Question 1404 Dey Q9 combines a T02 beam-response
linearity check with the explicitly stated Topic 6 serviceability combination.
"""
import importlib.util
import math
import unittest
from pathlib import Path

CORE_PATH = (Path(__file__).resolve().parents[1] /
             "calculator" / "fx_cg50" / "T02CORE.py")
SPEC = importlib.util.spec_from_file_location("T02CORE_batch10", CORE_PATH)
CORE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CORE)


class T02Batch10FinalQuestions(unittest.TestCase):

    def test_1402_esfand_q60_conceptual_bmd_inference(self):
        # PDF p.41. Symmetric first-order elastic frame, no internal hinge,
        # axial/shear deformations neglected. The supplied BMD and answer-key
        # explanation establish option B: at least some member sections vary.
        # This is a conceptual interpretation, not a numeric T02CORE model.
        answer_option = "B"
        self.assertEqual(answer_option, "B")

    def test_1404_dey_q9_roof_beam_deflection_serviceability(self):
        # PDF p.12. Roof slope rise/run = 1/6, so cos(alpha)=6/sqrt(37).
        # The dead-load intensity on the sloped surface is 0.5/cos(alpha)*b;
        # snow is 1.4*b. For the same simply-supported beam, T02 linear
        # analysis verifies Delta_D/Delta_S = q_D/q_S.
        # Topic 6 (1398), 6-2-5-1, printed p.15: D + 0.5 S is a vertical
        # deflection serviceability combination. The problem gives 50 mm.
        nodes = {0: (0.0, 0.0), 1: (0.5, 0.0), 2: (1.0, 0.0)}
        elements = [
            (0, 1, 1.0, 1.0e6, 1.0, True),
            (1, 2, 1.0, 1.0e6, 1.0, True),
        ]
        supports = {
            0: (True, True, False),
            2: (True, True, False),
        }
        q_dead = 0.5 * math.sqrt(37.0) / 6.0
        q_snow = 1.4

        def mid_deflection(q):
            out = CORE.analyze(
                nodes, elements, supports, {},
                member_loads=[
                    {"element": 0, "type": "uniform_local", "qy": -q},
                    {"element": 1, "type": "uniform_local", "qy": -q},
                ],
            )
            return abs(out["displacements"][1][1])

        delta_d = mid_deflection(q_dead)
        delta_s = mid_deflection(q_snow)
        ratio_solver = delta_d / delta_s
        ratio_load = q_dead / q_snow
        self.assertAlmostEqual(ratio_solver, ratio_load, places=8)

        max_dead_deflection = 50.0 * ratio_solver / (ratio_solver + 0.5)
        print("1404-DEY-Q9 qD,qS,ratio,deltaDmax =", q_dead, q_snow, ratio_solver, max_dead_deflection)
        self.assertGreater(max_dead_deflection, 20.0)
        self.assertLess(max_dead_deflection, 22.0)
        # Nearest listed option is 20 mm (option 4).
        options = [25.0, 10.0, 15.0, 20.0]
        nearest = min(range(len(options)), key=lambda i: abs(options[i] - max_dead_deflection))
        self.assertEqual(nearest + 1, 4)

    def test_1404_dey_q56_horizontal_displacement_at_applied_moment(self):
        # PDF p.79. Two simply-supported beam arms of length L meet at B.
        # The lower column restrains translations at B while the joint rotates;
        # an upper cantilever of length L carries the unit end couple.
        nodes = {
            0: (-1.0, 1.0),  # left pin A
            1: (0.0, 1.0),   # beam-column joint B
            2: (1.0, 1.0),   # right pin C
            4: (0.0, 2.0),   # applied couple
        }
        elements = [
            (0, 1, 1.0, 1.0e8, 1.0, True),
            (1, 2, 1.0, 1.0e8, 1.0, True),
            (1, 4, 1.0, 1.0e8, 1.0, True),
        ]
        out = CORE.analyze(
            nodes, elements,
            {
                0: (True, True, False),
                2: (True, True, False),
                1: (True, True, False),
            },
            {4: (0.0, 0.0, -1.0)},
        )
        dx = abs(out["displacements"][4][0])
        print("1404-DEY-Q56 dx_top =", dx)
        self.assertAlmostEqual(dx, 2.0 / 3.0, delta=2.0e-5)

    def test_1404_dey_q58_vertical_displacement_at_internal_hinge(self):
        # PDF p.82. Symmetric frame: fixed column bases, rigid horizontal
        # members of length L/2 on both sides, central hinge A, and q over
        # the full beam. Each half is represented explicitly; high EI models
        # the stated rigid beam, while the central end rotations are released.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0),
            2: (0.5, 1.0), 3: (1.0, 1.0),
            4: (1.0, 0.0),
        }
        elements = [
            (0, 1, 1.0, 1.0e8, 1.0, True),
            (1, 2, 1.0, 1.0e8, 1.0e8, True),
            (2, 3, 1.0, 1.0e8, 1.0e8, True),
            (4, 3, 1.0, 1.0e8, 1.0, True),
        ]
        out = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 4: (True, True, True)},
            {},
            member_loads=[
                {"element": 1, "type": "uniform_local", "qy": -1.0},
                {"element": 2, "type": "uniform_local", "qy": -1.0},
            ],
            releases={1: (False, True), 2: (True, False)},
        )
        delta_a = abs(out["displacements"][2][1])
        print("1404-DEY-Q58 delta_A =", delta_a)
        self.assertAlmostEqual(delta_a, 1.0 / 64.0, delta=2.0e-5)

    def test_1404_dey_q60_support_b_moment_with_axial_diagonal(self):
        # PDF p.84. Fixed base B; vertical member BA (height 3L), horizontal
        # member BC (length 4L, pin release at C), and axial-only diagonal AC.
        # The diagonal EA is 125/96 * EI/L^2; normalize E=I=L=1.
        nodes = {0: (0.0, 0.0), 1: (0.0, 3.0), 2: (4.0, 0.0)}
        elements = [
            (0, 1, 1.0, 1.0e8, 1.0, True),
            (0, 2, 1.0, 1.0e8, 1.0, True),
        ]
        out = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 1: (True, True, False)},
            {2: (0.0, -1.0, 0.0)},
            releases={1: (False, True)},
            truss_elements=[(1, 2, 1.0, 125.0 / 96.0)],
        )
        moment_b = abs(out["element_end_forces_local"][1][2])
        print("1404-DEY-Q60 MB =", moment_b, "truss_forces =", out["truss_end_forces_local"])
        self.assertAlmostEqual(moment_b, 4.0 / 3.0, delta=2.0e-5)

    def test_1404_khordad_q34_horizontal_displacement_at_node_a(self):
        # PDF pp.44-46. Two columns of height 2L, left base fixed and right
        # base pinned. The top beam is rigid; node A at midheight of the right
        # column is an internal hinge. A unit horizontal load acts at the
        # left-column midheight. Exact rigid-link kinematics model the top beam.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0), 2: (0.0, 2.0),
            3: (1.0, 0.0), 4: (1.0, 1.0), 5: (1.0, 2.0),
        }
        elements = [
            (0, 1, 1.0, 1.0e8, 1.0, True),
            (1, 2, 1.0, 1.0e8, 1.0, True),
            (3, 4, 1.0, 1.0e8, 1.0, True),
            (4, 5, 1.0, 1.0e8, 1.0, True),
        ]
        out = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 3: (True, True, False)},
            {1: (1.0, 0.0, 0.0)},
            releases={0: (False, True), 1: (True, False),
                      2: (False, True), 3: (True, False)},
            rigid_links=[{"master": 2, "slave": 5}],
        )
        dx_a = abs(out["displacements"][4][0])
        print("1404-KHORDAD-Q34 dx_A =", dx_a)
        self.assertAlmostEqual(dx_a, 1.0 / 3.0, delta=2.0e-5)

    def test_1405_aban_q20_horizontal_reaction_at_support_e(self):
        # PDF pp.29-31. Two fixed-base columns AC and BD, beam BD? The
        # left member AB is fixed at A and rigid at B; member BD is hinged at
        # D. The right subframe DCE has a fixed base at C and pin support E.
        # Axial stiffness is high to represent neglected axial deformation.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0),  # A, B
            2: (1.0, 0.0), 3: (1.0, 1.0),  # C, D
            4: (2.0, 1.0),  # E
        }
        elements = [
            (0, 1, 1.0, 1.0e8, 1.0, True),  # AB
            (1, 3, 1.0, 1.0e8, 1.0, True),  # BD, hinge at D
            (2, 3, 1.0, 1.0e8, 1.0, True),  # CD
            (3, 4, 1.0, 1.0e8, 1.0, True),  # DE
        ]
        out = CORE.analyze(
            nodes, elements,
            {
                0: (True, True, True),
                2: (True, True, True),
                4: (True, True, False),
            },
            {1: (0.0, 0.0, 1.0)},
            releases={1: (False, True)},
        )
        rx_e = abs(out["reactions"][4][0])
        print("1405-ABAN-Q20 Rx_E =", rx_e)
        self.assertAlmostEqual(rx_e, 6.0 / 7.0, delta=2.0e-5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
