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
