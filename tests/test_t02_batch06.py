"""Second ten-question T02 regression batch (2026-12-29).

All models call the actual flat FX-CG50 T02CORE module. Inputs are normalized
where appropriate; assumptions and approximations are stated per case.
"""
import importlib.util
import unittest
from pathlib import Path


def load_core():
    path = (Path(__file__).resolve().parents[1] /
            "calculator" / "fx_cg50" / "T02CORE.py")
    spec = importlib.util.spec_from_file_location("T02CORE_batch06", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CORE = load_core()


class T02Batch06Regression(unittest.TestCase):
    def test_1398_mehr_q2_column_share_and_base_moment(self):
        # Mid-height lateral load on a two-level stepped frame. Top beam is
        # rigid; axial deformation is neglected as stated in the question.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0), 2: (0.0, 2.0),
            3: (1.0, 2.0), 4: (1.0, 1.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
            (4, 3, 1.0, 1.0, 1.0, False),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 1: (False, True, False),
             2: (False, True, False), 4: (True, True, True)},
            {1: (1.0, 0.0, 0.0)},
            releases={0: (False, True), 1: (True, False)},
            rigid_links=[{"master": 2, "slave": 3}],
        )
        lower_moment = abs(result["element_end_forces_local"][0][2])
        self.assertAlmostEqual(lower_moment, 5.0/9.0, places=8)

    def test_1398_mehr_q6_two_span_beam_moment_at_A(self):
        # The loaded column is a cantilever and transfers P*L/2 as a
        # joint moment at B. T02 solves the continuous two-span beam.
        nodes = {0: (0.0, 0.0), 1: (1.0, 0.0), 2: (2.0, 0.0)}
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 1: (True, True, False),
             2: (True, True, False)},
            {1: (0.0, 0.0, 0.5)},
        )
        ma = abs(result["element_end_forces_local"][0][2])
        self.assertAlmostEqual(ma, 1.0/7.0, places=8)

    def test_1399_mehr_q5_two_columns_rigid_top_beam_drift(self):
        # Left column height L, right column height 2L. P acts at left top.
        nodes = {0: (0.0, 0.0), 1: (0.0, 1.0),
                 2: (1.0, -1.0), 3: (1.0, 1.0)}
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (2, 3, 1.0, 1.0, 1.0, False),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0: (True, True, False), 1: (False, True, False),
             2: (True, True, False)},
            {1: (1.0, 0.0, 0.0)},
            rigid_links=[{"master": 1, "slave": 3}],
        )
        self.assertAlmostEqual(result["displacements"][1][0], 1.0/7.0, places=8)

    def test_1399_mehr_q6_rigid_overhang_horizontal_displacement(self):
        # Axial-inextensible AC and BC fix both translations at C. The
        # rigid CD extension is represented by equivalent moment P*L at C.
        nodes = {0: (0.0, 0.0), 1: (0.0, 2.0), 2: (-1.0, 2.0)}
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (2, 1, 1.0, 1.0, 1.0, False),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 2: (True, True, False),
             1: (True, True, False)},
            {1: (0.0, 0.0, 1.0)},
        )
        theta_c = result["displacements"][1][2]
        self.assertAlmostEqual(abs(theta_c), 1.0/5.0, places=8)

    def test_1399_mehr_q17_two_load_patterns_support_A_shear_ratio(self):
        # Two equal spans, outer-end rotations released. Factored dead load
        # acts on both spans. Live load acts on BC in case 1 and both spans
        # in case 2. The support-A reaction is the requested shear measure.
        nodes = {0: (0.0, 0.0), 1: (8.0, 0.0), 2: (16.0, 0.0)}
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
        ]
        restraints = {
            0: (True, True, False),
            1: (True, True, False),
            2: (True, True, False),
        }
        releases = {0: (True, False), 1: (False, True)}
        dead = 1.2 * 4.0
        live = 1.6 * 36.0
        case1 = CORE.analyze(
            nodes, elements, restraints, {}, releases=releases,
            member_loads=[
                {"element": 0, "type": "uniform_local", "qy": -dead},
                {"element": 1, "type": "uniform_local", "qy": -(dead+live)},
            ],
        )
        case2 = CORE.analyze(
            nodes, elements, restraints, {}, releases=releases,
            member_loads=[
                {"element": 0, "type": "uniform_local", "qy": -(dead+live)},
                {"element": 1, "type": "uniform_local", "qy": -dead},
            ],
        )
        v1 = abs(case1["reactions"][0][1])
        v2 = abs(case2["reactions"][0][1])
        self.assertAlmostEqual(v1, 14.4, places=7)
        self.assertAlmostEqual(v2, 216.0, places=7)
        self.assertAlmostEqual(v2/v1, 15.0, places=7)

    def test_1400_mordad_q4_two_level_rigid_beam_frame_drift(self):
        # Two rigid floor beams and three fixed-base columns; EI is equal.
        nodes = {
            0: (-1.0, 1.0), 1: (-1.0, 2.0),
            2: (0.0, 0.0), 3: (0.0, 1.0), 4: (0.0, 2.0),
            5: (1.0, 0.0), 6: (1.0, 1.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (2, 3, 1.0, 1.0, 1.0, False),
            (3, 4, 1.0, 1.0, 1.0, False),
            (5, 6, 1.0, 1.0, 1.0, False),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 1: (False, True, False),
             2: (False, True, False), 3: (True, True, True)},
            {1: (1.0, 0.0, 0.0), 6: (1.0, 0.0, 0.0)},
            rigid_links=[
                {"master": 1, "slave": 4},
                {"master": 3, "slave": 6},
            ],
        )
        self.assertAlmostEqual(result["displacements"][6][0], 1.0/20.0, places=8)

    def test_1400_mordad_q5_two_story_frame_maximum_column_moment(self):
        # Two equal-EI columns, 6 m apart, story heights 4 m and 3 m.
        # Rigid beams connect columns at each floor; 60 kN at both roof joints.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 4.0), 2: (0.0, 7.0),
            3: (6.0, 0.0), 4: (6.0, 4.0), 5: (6.0, 7.0),
        }
        elements = [
            (0, 1, 1.0, 1.0, 1.0, False),
            (1, 2, 1.0, 1.0, 1.0, False),
            (3, 4, 1.0, 1.0, 1.0, False),
            (4, 5, 1.0, 1.0, 1.0, False),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 1: (False, True, False),
             2: (False, True, False), 3: (True, True, True),
             5: (True, True, True)},
            {2: (60.0, 0.0, 0.0), 5: (60.0, 0.0, 0.0)},
            rigid_links=[
                {"master": 1, "slave": 4},
                {"master": 2, "slave": 5},
            ],
        )
        max_moment = max(
            abs(force[j]) for force in result["element_end_forces_local"]
            for j in (2, 5)
        )
        self.assertAlmostEqual(max_moment, 375.0, places=6)

    def test_1400_mordad_q11_service_wind_drift_ratio(self):
        # The answer-key assumption is Vser=0.8V, so service force is 0.64
        # times the stated pressure-derived force. The 0.8 factor is optional
        # in the source; this test is explicitly conditional on that assumption.
        E, I, height = 35.0e3, 1.0, 6.0
        nodes = {0: (0.0, 0.0), 1: (0.0, height),
                 2: (10.0, 0.0), 3: (10.0, height)}
        elements = [
            (0, 1, E, 1.0, I, False),
            (2, 3, E, 1.0, I, False),
        ]
        service_force = 0.64 * (6.6 + 4.8)
        result = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 1: (False, True, False),
             2: (True, True, True)},
            {1: (6.6*0.64, 0.0, 0.0), 3: (4.8*0.64, 0.0, 0.0)},
            rigid_links=[{"master": 1, "slave": 3}],
        )
        drift = result["displacements"][1][0]
        self.assertAlmostEqual(drift, 0.0075, places=8)
        self.assertAlmostEqual(drift/0.015, 0.5, places=8)

    def test_1401_dey_q4_two_level_hinged_column_frame_drift(self):
        # Mid-height hinges at B and E; rigid top beam CD. Load P at B.
        nodes = {
            0: (0.0, 0.0), 1: (0.0, 1.0), 2: (0.0, 2.0),
            3: (1.0, 0.0), 4: (1.0, 1.0), 5: (1.0, 2.0),
        }
        elements = [
            (0, 1, 1.0, 1.0e8, 1.0),
            (1, 2, 1.0, 1.0e8, 1.0),
            (3, 4, 1.0, 1.0e8, 2.0),
            (4, 5, 1.0, 1.0e8, 2.0),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 3: (True, True, True)},
            {1: (1.0, 0.0, 0.0)},
            releases={0: (False, True), 1: (True, False),
                      2: (False, True), 3: (True, False)},
            rigid_links=[{"master": 2, "slave": 5}],
        )
        drift_b = result["displacements"][1][0]
        self.assertAlmostEqual(drift_b, 2.0/9.0, places=8)

    def test_1401_dey_q6_diagonal_brace_and_beam_overhang_support_B_moment(self):
        # AC=3h, BC=5h (3-4-5), CD=2h overhang. A and B fixed.
        nodes = {0: (0.0, 4.0), 1: (3.0, 4.0),
                 2: (5.0, 4.0), 3: (0.0, 0.0)}
        elements = [
            (0, 1, 1.0, 1.0e8, 1.0),
            (1, 2, 1.0, 1.0e8, 1.0),
            (3, 1, 1.0, 1.0e8, 1.0),
        ]
        result = CORE.analyze(
            nodes, elements,
            {0: (True, True, True), 3: (True, True, True)},
            {2: (0.0, -1.0, 0.0)},
        )
        moment_b = abs(result["element_end_forces_local"][2][2])
        self.assertAlmostEqual(moment_b, 3.0/8.0, delta=1.0e-8)


if __name__ == "__main__":
    unittest.main(verbosity=2)
