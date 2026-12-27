import unittest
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


if __name__ == '__main__':
    unittest.main(verbosity=2)
