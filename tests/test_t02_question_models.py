import importlib.util
import unittest
from pathlib import Path
from casio_structural.frame2d import analyze


class HistoricalT02QuestionModelTests(unittest.TestCase):
    def test_1402_mehr_q1_l_frame_support_moment(self):
        # Original source: 1402 Mehr, Q1, PDF page 1.
        # Two equal-EI members AB and BC, A fixed, C pinned support,
        # end couple M at C. Answer-key magnitude at support A is M/7.
        # Large A approximates the stem's neglected axial deformations; this is
        # a convergence approximation, not an exact axial-inextensibility MPC.
        length = 2.0
        modulus = 200000.0
        area = 1.0e8
        inertia = 3.0
        applied_moment = 14.0
        nodes = {
            0: (0.0, 0.0),
            1: (0.0, length),
            2: (length, length),
        }
        elements = [
            (0, 1, modulus, area, inertia),
            (1, 2, modulus, area, inertia),
        ]
        restraints = {
            0: (True, True, True),
            2: (True, True, False),
        }
        loads = {2: (0.0, 0.0, applied_moment)}
        result = analyze(nodes, elements, restraints, loads)
        support_a_moment = result['element_end_forces_local'][0][2]
        self.assertAlmostEqual(abs(support_a_moment), applied_moment/7.0, delta=1.0e-6)

    def test_1402_mehr_q1_exact_axial_inextensibility(self):
        nodes = {0:(0.0,0.0), 1:(0.0,2.0), 2:(2.0,2.0)}
        elements = [
            (0,1,200000.0,1.0,3.0,False),
            (1,2,200000.0,1.0,3.0,False),
        ]
        result = analyze(
            nodes, elements,
            {0:(True,True,True), 2:(True,True,False)},
            {2:(0.0,0.0,14.0)}
        )
        self.assertAlmostEqual(abs(result["element_end_forces_local"][0][2]),
                               14.0/7.0, places=9)
        self.assertEqual(result["axial_force_indeterminate"], [])

    def test_1402_mehr_q2_frame_a_exact_axial_inextensibility(self):
        nodes = {
            0:(0.0,0.0), 1:(1.0,0.0),
            2:(0.0,1.0), 3:(1.0,1.0),
            4:(0.0,3.0), 5:(1.0,3.0),
        }
        elements = [
            (0,2,1.0,1.0,1.0,False), (1,3,1.0,1.0,1.0,False),
            (2,4,1.0,1.0,1.0,False), (3,5,1.0,1.0,1.0,False),
        ]
        result = analyze(
            nodes, elements,
            {0:(True,True,False), 1:(True,True,False)},
            {2:(1.0,0.0,0.0), 4:(1.0,0.0,0.0)},
            rigid_links=[{"master":2,"slave":3},{"master":4,"slave":5}]
        )
        self.assertAlmostEqual(abs(result["displacements"][4][0]), 2.0/3.0, places=8)
        self.assertTrue(result["axial_force_indeterminate"])

    def test_1402_mehr_q2_frame_b_exact_axial_inextensibility(self):
        nodes = {
            0:(0.0,0.0), 1:(1.0,0.0),
            2:(0.0,2.0), 3:(1.0,2.0),
            4:(0.0,3.0), 5:(1.0,3.0),
        }
        elements = [
            (0,2,1.0,1.0,1.0,False), (1,3,1.0,1.0,1.0,False),
            (2,4,1.0,1.0,1.0,False), (3,5,1.0,1.0,1.0,False),
        ]
        result = analyze(
            nodes, elements,
            {0:(True,True,True), 1:(True,True,True)},
            {2:(1.0,0.0,0.0), 4:(1.0,0.0,0.0)},
            releases={2:(True,False),3:(True,False)},
            rigid_links=[{"master":2,"slave":3},{"master":4,"slave":5}]
        )
        self.assertAlmostEqual(abs(result["displacements"][4][0]), 5.0/6.0, places=8)
        self.assertTrue(result["axial_force_indeterminate"])

    def test_1403_mordad_q3_brace_force_ratio(self):
        # Original source: 1403 Mordad, Q3, PDF page 4.
        # Reduced model: axial-only braces; top rigid-link group has common
        # horizontal translation and zero vertical displacement; lower
        # central joint is supported. E=A=F=1 are normalized equal values.
        nodes = {
            0: (0.0, 4.0),   # upper left brace joint
            1: (4.5, 4.0),   # master point on the inextensible top line
            2: (9.0, 4.0),   # upper right brace joint
            3: (6.0, 0.0),   # lower central support
        }
        rigid_links = [
            {"master": 1, "slave": 0},
            {"master": 1, "slave": 2},
        ]
        restraints = {
            1: (False, True, True),
            3: (True, True, False),
        }
        truss_elements = [
            (0, 3, 1.0, 1.0),  # length sqrt(52), compression
            (3, 2, 1.0, 1.0),  # length 5, tension
        ]
        loads = {0: (1.0, 0.0, 0.0)}
        result = analyze(
            nodes, [], restraints, loads,
            rigid_links=rigid_links,
            truss_elements=truss_elements,
        )
        forces = result["truss_end_forces_local"]
        self.assertEqual(len(forces), 2)
        n_compression = forces[0][3]
        n_tension = forces[1][3]
        self.assertLess(n_compression, 0.0)
        self.assertGreater(n_tension, 0.0)
        ratio = abs(n_compression) / abs(n_tension)
        self.assertAlmostEqual(ratio, 25.0/26.0, places=10)
        self.assertAlmostEqual(ratio, 0.96, delta=0.002)
        disp = result["displacements"]
        self.assertAlmostEqual(disp[0][0], disp[2][0], places=12)
        self.assertAlmostEqual(disp[0][1], 0.0, places=12)
        self.assertAlmostEqual(disp[2][1], 0.0, places=12)

    def test_1403_mordad_q3_flat_fx_cg50_core_matches_host(self):
        # The same reduced model must also work in the flat calculator copy.
        core_path = (Path(__file__).resolve().parents[1] /
                     "calculator" / "fx_cg50" / "T02CORE.py")
        spec = importlib.util.spec_from_file_location("T02CORE_flat_test", core_path)
        self.assertIsNotNone(spec)
        flat_core = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(flat_core)

        nodes = {
            0: (0.0, 4.0),
            1: (4.5, 4.0),
            2: (9.0, 4.0),
            3: (6.0, 0.0),
        }
        rigid_links = [
            {"master": 1, "slave": 0},
            {"master": 1, "slave": 2},
        ]
        restraints = {
            1: (False, True, True),
            3: (True, True, False),
        }
        truss_elements = [
            (0, 3, 1.0, 1.0),
            (3, 2, 1.0, 1.0),
        ]
        result = flat_core.analyze(
            nodes, [], restraints, {0: (1.0, 0.0, 0.0)},
            rigid_links=rigid_links,
            truss_elements=truss_elements,
        )
        forces = result["truss_end_forces_local"]
        ratio = abs(forces[0][3]) / abs(forces[1][3])
        self.assertAlmostEqual(ratio, 25.0/26.0, places=10)
        self.assertAlmostEqual(ratio, 0.96, delta=0.002)


    def test_1399_mehr_q4_cantilever_columns_with_top_spring(self):
        # Original source: 1399 Mehr, Q4, PDF page 4.
        # Two unit-height cantilever columns, EI=1, joined at their tops
        # by a horizontal spring k=3EI/L^3=3. Loads P=1 and 2P=2
        # act to the right. The spring is represented as an axial-only truss.
        nodes = {
            0: (0.0, 0.0),  # left base A
            1: (0.0, 1.0),  # left top
            2: (1.0, 0.0),  # right base B
            3: (1.0, 1.0),  # right top
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0),
            (2, 3, 1.0, 1.0, 1.0),
        ]
        restraints = {
            0: (True, True, True),
            2: (True, True, True),
        }
        loads = {
            1: (1.0, 0.0, 0.0),
            3: (2.0, 0.0, 0.0),
        }
        result = analyze(
            nodes, elements, restraints, loads,
            truss_elements=[(1, 3, 1.0, 3.0)],
        )
        forces = result["element_end_forces_local"]
        self.assertEqual(len(forces), 2)
        left_base = abs(forces[0][2])
        right_base = abs(forces[1][2])
        self.assertAlmostEqual(left_base, 4.0/3.0, places=10)
        self.assertAlmostEqual(right_base, 5.0/3.0, places=10)
        self.assertAlmostEqual(left_base / right_base, 4.0/5.0, places=10)


    def test_1399_mehr_q4_flat_fx_cg50_core_matches_host(self):
        # The same two-column/top-spring case must also run in the flat
        # calculator module, not only in the package implementation.
        core_path = (Path(__file__).resolve().parents[1] /
                     "calculator" / "fx_cg50" / "T02CORE.py")
        spec = importlib.util.spec_from_file_location("T02CORE_flat_q4_test", core_path)
        self.assertIsNotNone(spec)
        flat_core = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(flat_core)
        nodes = {
            0: (0.0, 0.0),
            1: (0.0, 1.0),
            2: (1.0, 0.0),
            3: (1.0, 1.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0),
            (2, 3, 1.0, 1.0, 1.0),
        ]
        restraints = {
            0: (True, True, True),
            2: (True, True, True),
        }
        loads = {1: (1.0, 0.0, 0.0), 3: (2.0, 0.0, 0.0)}
        result = flat_core.analyze(
            nodes, elements, restraints, loads,
            truss_elements=[(1, 3, 1.0, 3.0)],
        )
        forces = result["element_end_forces_local"]
        self.assertAlmostEqual(abs(forces[0][2]), 4.0/3.0, places=10)
        self.assertAlmostEqual(abs(forces[1][2]), 5.0/3.0, places=10)


    def test_1403_aban_q3_equal_max_column_moments_at_unit_height_ratio(self):
        # Original source: 1403 Aban, Q3, PDF page 2.
        # Rigid top beam; left column EI with fixed base; right column 2EI
        # with pinned base. Axial deformation is neglected exactly by fixing
        # both top vertical translations; rigid_link enforces common rigid-beam
        # motion. The question asks h1/h2 for equal maximum column moments.
        nodes = {
            0: (0.0, 0.0),  # left fixed base
            1: (0.0, 1.0),  # left top
            2: (1.0, 0.0),  # right pinned base
            3: (1.0, 1.0),  # right top
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0),  # left EI
            (2, 3, 1.0, 1.0, 2.0),  # right 2EI
        ]
        restraints = {
            0: (True, True, True),
            2: (True, True, False),
            # Root/master carries the top vertical and rotational restraints.
            # The slave receives these kinematics through the rigid link.
            1: (False, True, True),
        }
        rigid_links = [{"master": 1, "slave": 3}]
        result = analyze(
            nodes, elements, restraints, {1: (1.0, 0.0, 0.0)},
            rigid_links=rigid_links,
        )
        forces = result["element_end_forces_local"]
        self.assertEqual(len(forces), 2)
        left_max = max(abs(forces[0][2]), abs(forces[0][5]))
        right_max = max(abs(forces[1][2]), abs(forces[1][5]))
        self.assertAlmostEqual(left_max, right_max, places=8)
        self.assertAlmostEqual(left_max, 1.0/3.0, places=8)
        self.assertAlmostEqual(right_max, 1.0/3.0, places=8)

    def test_1403_aban_q3_flat_fx_cg50_core_matches_host(self):
        # The same exact reduced rigid-beam model must run in flat T02CORE.
        core_path = (Path(__file__).resolve().parents[1] /
                     "calculator" / "fx_cg50" / "T02CORE.py")
        spec = importlib.util.spec_from_file_location("T02CORE_flat_1403_aban_q3", core_path)
        self.assertIsNotNone(spec)
        flat_core = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(flat_core)
        nodes = {
            0: (0.0, 0.0),
            1: (0.0, 1.0),
            2: (1.0, 0.0),
            3: (1.0, 1.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0),
            (2, 3, 1.0, 1.0, 2.0),
        ]
        restraints = {
            0: (True, True, True),
            2: (True, True, False),
            1: (False, True, True),
        }
        result = flat_core.analyze(
            nodes, elements, restraints, {1: (1.0, 0.0, 0.0)},
            rigid_links=[{"master": 1, "slave": 3}],
        )
        forces = result["element_end_forces_local"]
        left_max = max(abs(forces[0][2]), abs(forces[0][5]))
        right_max = max(abs(forces[1][2]), abs(forces[1][5]))
        self.assertAlmostEqual(left_max, right_max, places=8)
        self.assertAlmostEqual(left_max, 1.0/3.0, places=8)



if __name__ == '__main__':
    unittest.main(verbosity=2)


# Additional historical T02 question regressions (REV199 work).\n# These models are executed against the flat FX-CG50 T02CORE copy in CI.
"""Six additional historical T02 regressions using the flat FX-CG50 solver.

The four previously registered models (1399 Mehr Q4, 1402 Mehr Q1,
1403 Mordad Q3, 1403 Aban Q3) plus these six cases form a 10-question
sample. All model inputs are normalized; units are internally consistent.
"""
import importlib.util
import unittest
from pathlib import Path


def load_flat_core():
    path = (Path(__file__).resolve().parents[1] /
            "calculator" / "fx_cg50" / "T02CORE.py")
    spec = importlib.util.spec_from_file_location("T02CORE_ten_question", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CORE = load_flat_core()


class T02SixMoreHistoricalQuestions(unittest.TestCase):
    def test_1402_mehr_q1_exact_axial_inextensibility_flat_core(self):
        nodes = {0:(0.0,0.0), 1:(0.0,2.0), 2:(2.0,2.0)}
        elements = [
            (0,1,200000.0,1.0,3.0,False),
            (1,2,200000.0,1.0,3.0,False),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0:(True,True,True), 2:(True,True,False)},
            {2:(0.0,0.0,14.0)}
        )
        self.assertAlmostEqual(abs(result["element_end_forces_local"][0][2]),
                               14.0/7.0, places=9)
        self.assertEqual(result["axial_force_indeterminate"], [])

    def test_1402_mehr_q2_frame_a_exact_axial_inextensibility_flat_core(self):
        nodes = {
            0:(0.0,0.0), 1:(1.0,0.0),
            2:(0.0,1.0), 3:(1.0,1.0),
            4:(0.0,3.0), 5:(1.0,3.0),
        }
        elements = [
            (0,2,1.0,1.0,1.0,False), (1,3,1.0,1.0,1.0,False),
            (2,4,1.0,1.0,1.0,False), (3,5,1.0,1.0,1.0,False),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0:(True,True,False), 1:(True,True,False)},
            {2:(1.0,0.0,0.0), 4:(1.0,0.0,0.0)},
            rigid_links=[{"master":2,"slave":3},{"master":4,"slave":5}]
        )
        self.assertAlmostEqual(abs(result["displacements"][4][0]), 2.0/3.0, places=8)
        self.assertTrue(result["axial_force_indeterminate"])

    def test_1402_mehr_q2_frame_b_exact_axial_inextensibility_flat_core(self):
        nodes = {
            0:(0.0,0.0), 1:(1.0,0.0),
            2:(0.0,2.0), 3:(1.0,2.0),
            4:(0.0,3.0), 5:(1.0,3.0),
        }
        elements = [
            (0,2,1.0,1.0,1.0,False), (1,3,1.0,1.0,1.0,False),
            (2,4,1.0,1.0,1.0,False), (3,5,1.0,1.0,1.0,False),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0:(True,True,True), 1:(True,True,True)},
            {2:(1.0,0.0,0.0), 4:(1.0,0.0,0.0)},
            releases={2:(True,False),3:(True,False)},
            rigid_links=[{"master":2,"slave":3},{"master":4,"slave":5}]
        )
        self.assertAlmostEqual(abs(result["displacements"][4][0]), 5.0/6.0, places=8)
        self.assertTrue(result["axial_force_indeterminate"])

    def test_1405_aban_q16_continuous_beam_end_moment_ratio(self):
        # PDF: 1405 Aban, Q16, page 25.
        # AB=BC=L; A and C fixed, B vertical roller; 2P at x=L/2 on AB.
        # L=EI=P=1 normalization; axial deformation is suppressed exactly.
        nodes = {0: (0.0, 0.0), 1: (1.0, 0.0), 2: (2.0, 0.0)}
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            0: (True, True, True),
            1: (True, True, False),
            2: (True, True, True),
        }
        result = CORE.analyze(
            nodes, elements, restraints, {},
            member_loads=[{"element": 0, "type": "point_local",
                           "x": 0.5, "py": -2.0}],
        )
        forces = result["element_end_forces_local"]
        ma = abs(forces[0][2])
        mc = abs(forces[1][5])
        self.assertAlmostEqual(ma, 5.0 / 16.0, places=9)
        self.assertAlmostEqual(mc, 1.0 / 16.0, places=9)
        self.assertAlmostEqual(ma / mc, 5.0, places=9)

    def test_1405_aban_q19_l_frame_stiffness_ratio(self):
        # PDF: 1405 Aban, Q19, pages 28-29.
        # AB horizontal beam, BC vertical column; both length L.
        # A,C fixed; axial deformations neglected; q acts on AB.
        # For I2/I1=1.5 the answer-key condition |MA|=4|MC| is satisfied.
        nodes = {0: (0.0, 0.0), 1: (1.0, 0.0), 2: (1.0, -1.0)}
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.5, False),
        ]
        restraints = {
            0: (True, True, True),
            1: (True, True, False),
            2: (True, True, True),
        }
        result = CORE.analyze(
            nodes, elements, restraints, {},
            member_loads=[{"element": 0, "type": "uniform_local", "qy": -1.0}],
        )
        forces = result["element_end_forces_local"]
        ma = abs(forces[0][2])
        mc = abs(forces[1][5])
        self.assertAlmostEqual(ma, 0.1, places=9)
        self.assertAlmostEqual(mc, 0.025, places=9)
        self.assertAlmostEqual(ma / mc, 4.0, places=9)

    def test_1403_mordad_q59_zero_fixed_end_moment(self):
        # PDF: 1403 Mordad, Q59, page 97.
        # Flexible AB=L, rigid overhang BC=L; A fixed, B vertical support.
        # q on AB and downward P at C. The exact rigid link transfers P to B.
        # qL/P=4; normalized q=L=1 and P=1/4; expected MA=0.
        nodes = {
            0: (0.0, 0.0),
            1: (1.0, 0.0),
            2: (2.0, 0.0),
        }
        elements = [(0, 1, 1.0, 1.0, 1.0, False)]
        restraints = {
            0: (True, True, True),
            1: (True, True, False),
        }
        result = CORE.analyze(
            nodes, elements, restraints, {2: (0.0, -0.25, 0.0)},
            member_loads=[{"element": 0, "type": "uniform_local", "qy": -1.0}],
            rigid_links=[{"master": 1, "slave": 2}],
        )
        ma = result["element_end_forces_local"][0][2]
        self.assertAlmostEqual(ma, 0.0, delta=1.0e-9)

    def test_1404_dey_q57_portal_with_equal_overhangs(self):
        # PDF: 1404 Dey, Q57, page 80.
        # Column height L=1; column spacing L; beam overhangs L/2 each.
        # Fixed column bases, symmetric q over the full 2L beam.
        # Axial-inextensibility is imposed by the symmetric zero-translation
        # constraints at the beam nodes; bending DOFs remain free.
        nodes = {
            0: (0.0, 1.0),
            1: (0.5, 1.0),
            2: (1.5, 1.0),
            3: (2.0, 1.0),
            4: (0.5, 0.0),
            5: (1.5, 0.0),
        }
        elements = [
            (4, 1, 1.0, 1.0, 1.0, False),
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
            (2, 3, 1.0, 1.0, 1.0, False),
            (5, 2, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            4: (True, True, True),
            5: (True, True, True),
            0: (True, False, False),
            1: (True, True, False),
            2: (True, True, False),
            3: (True, False, False),
        }
        member_loads = [
            {"element": 1, "type": "uniform_local", "qy": -1.0},
            {"element": 2, "type": "uniform_local", "qy": -1.0},
            {"element": 3, "type": "uniform_local", "qy": -1.0},
        ]
        result = CORE.analyze(nodes, elements, restraints, {}, member_loads=member_loads)
        base_moment_left = abs(result["element_end_forces_local"][0][2])
        self.assertAlmostEqual(base_moment_left, 1.0 / 72.0, places=8)

    def test_1404_khordad_q60_inclined_frame_support_reaction(self):
        # PDF: 1404 Khordad, Q60, page 84.
        # AC=4L vertical, CB is 3-4-5 diagonal; A fixed, B pin, EI equal.
        # A unit positive couple at C gives By=7M/(16L), with L=1.
        nodes = {
            0: (0.0, 0.0),   # A
            1: (0.0, 4.0),   # C
            2: (3.0, 0.0),   # B
        }
        elements = [
            (0, 1, 1.0, 1.0e8, 1.0),
            (1, 2, 1.0, 1.0e8, 1.0),
        ]
        restraints = {
            0: (True, True, True),
            2: (True, True, False),
        }
        # A large EA approximates the question's neglected axial deformations.
        result = CORE.analyze(nodes, elements, restraints, {1: (0.0, 0.0, -1.0)})
        by = result["reactions"][2][1]
        self.assertAlmostEqual(by, 7.0 / 16.0, places=8)

    def test_1401_dey_q59_pinned_portal_minimum_max_beam_moment(self):
        # PDF: 1401 Dey, Q59, page 98.
        # Symmetric portal: beam/column lengths L; pin bases; q on beam.
        # EI_column/EI_beam=2. With no axial deformation and no sidesway,
        # the beam end hogging moment and midspan sagging moment are both qL²/16.
        nodes = {
            0: (0.0, 0.0),   # left base
            1: (0.0, 1.0),   # left top
            2: (1.0, 1.0),   # right top
            3: (1.0, 0.0),   # right base
        }
        elements = [
            (0, 1, 1.0, 1.0, 2.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
            (3, 2, 1.0, 1.0, 2.0, False),
        ]
        restraints = {
            0: (True, True, False),
            3: (True, True, False),
            1: (True, True, False),
            2: (True, True, False),
        }
        result = CORE.analyze(
            nodes, elements, restraints, {},
            member_loads=[{"element": 1, "type": "uniform_local", "qy": -1.0}],
        )
        beam_forces = result["element_end_forces_local"][1]
        left_end_moment = abs(beam_forces[2])
        right_end_moment = abs(beam_forces[5])
        self.assertAlmostEqual(left_end_moment, 1.0 / 16.0, places=8)
        self.assertAlmostEqual(right_end_moment, 1.0 / 16.0, places=8)
        midspan_moment = abs(-beam_forces[2] + beam_forces[1] * 0.5 - 1.0 * 0.5 ** 2 / 2.0)
        self.assertAlmostEqual(midspan_moment, 1.0 / 16.0, places=8)


if __name__ == "__main__":
    unittest.main(verbosity=2)
