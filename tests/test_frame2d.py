import math
import unittest
from casio_structural.frame2d import analyze, StructuralError

class Frame2DTests(unittest.TestCase):
    def test_cantilever_tip_vertical_load(self):
        E, I, L, P, A = 200e9, 8e-6, 3.0, -1200.0, 0.02
        r = analyze({0:(0,0),1:(L,0)}, [(0,1,E,A,I)],
                    {0:(True,True,True)}, {1:(0,P,0)})
        ux, uy, rz = r['displacements'][1]
        self.assertAlmostEqual(uy, P*L**3/(3*E*I), places=10)
        self.assertAlmostEqual(rz, P*L**2/(2*E*I), places=10)
        self.assertAlmostEqual(r['reactions'][0][1], -P, places=7)

    def test_axial_bar_response(self):
        E, A, L, P = 200e9, 0.01, 2.0, 10000.0
        r = analyze({0:(0,0),1:(L,0)}, [(0,1,E,A,1e-5)],
                    {0:(True,True,True),1:(False,True,True)}, {1:(P,0,0)})
        self.assertAlmostEqual(r['displacements'][1][0], P*L/(E*A), places=12)
        self.assertAlmostEqual(r['reactions'][0][0], -P, places=6)

    def test_unstable_model_is_rejected(self):
        with self.assertRaises(StructuralError):
            analyze({0:(0,0),1:(1,0)}, [(0,1,1,1,1)], {}, {1:(1,0,0)})

if __name__ == '__main__':
    unittest.main()
