import unittest
from casio_structural.frame2d import analyze, StructuralError


class Frame2DTests(unittest.TestCase):
    def test_cantilever_tip_vertical_nodal_load(self):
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

    def test_cantilever_uniform_transverse_member_load(self):
        E, I, A, L, q = 200e9, 8e-6, 0.02, 3.0, -1000.0
        r = analyze({0:(0,0),1:(L,0)}, [(0,1,E,A,I)],
                    {0:(True,True,True)}, {},
                    [{'element':0,'type':'uniform_local','qy':q}])
        self.assertAlmostEqual(r['displacements'][1][1], q*L**4/(8*E*I), places=11)
        self.assertAlmostEqual(r['displacements'][1][2], q*L**3/(6*E*I), places=11)
        self.assertAlmostEqual(r['reactions'][0][1], -q*L, places=7)
        self.assertAlmostEqual(r['reactions'][0][2], -q*L**2/2, places=7)

    def test_cantilever_midspan_point_member_load(self):
        E, I, A, L, P = 200e9, 8e-6, 0.02, 3.0, -1200.0
        a = L/2.0
        r = analyze({0:(0,0),1:(L,0)}, [(0,1,E,A,I)],
                    {0:(True,True,True)}, {},
                    [{'element':0,'type':'point_local','x':a,'py':P}])
        expected_v = P*a*a*(3*L-a)/(6*E*I)
        expected_r = P*a*a/(2*E*I)
        self.assertAlmostEqual(r['displacements'][1][1], expected_v, places=11)
        self.assertAlmostEqual(r['displacements'][1][2], expected_r, places=11)
        self.assertAlmostEqual(r['reactions'][0][1], -P, places=7)
        self.assertAlmostEqual(r['reactions'][0][2], -P*a, places=7)

    def test_fixed_fixed_linear_transverse_load_equilibrium(self):
        E, I, A, L = 200e9, 8e-6, 0.02, 3.0
        q0, q1 = -1000.0, -2000.0
        r = analyze({0:(0,0),1:(L,0)}, [(0,1,E,A,I)],
                    {0:(True,True,True),1:(True,True,True)}, {},
                    [{'element':0,'type':'linear_local','qy0':q0,'qy1':q1}])
        ra, rb = r['reactions'][0], r['reactions'][1]
        total_load = L*(q0+q1)/2.0
        load_moment = L*L*(q0+2*q1)/6.0
        self.assertAlmostEqual(ra[1]+rb[1]+total_load, 0.0, places=7)
        self.assertAlmostEqual(ra[2]+rb[2]+rb[1]*L+load_moment, 0.0, places=7)

    def test_cantilever_uniform_axial_member_load(self):
        E, A, I, L, q = 200e9, 0.02, 8e-6, 3.0, 1000.0
        r = analyze({0:(0,0),1:(L,0)}, [(0,1,E,A,I)],
                    {0:(True,True,True),1:(False,True,True)}, {},
                    [{'element':0,'type':'uniform_local','qx':q}])
        self.assertAlmostEqual(r['displacements'][1][0], q*L**2/(2*E*A), places=13)
        self.assertAlmostEqual(r['reactions'][0][0], -q*L, places=7)

    def test_point_member_load_outside_element_is_rejected(self):
        with self.assertRaises(StructuralError):
            analyze({0:(0,0),1:(1,0)}, [(0,1,1,1,1)],
                    {0:(True,True,True)}, {},
                    [{'element':0,'type':'point_local','x':1.1,'py':1}])

    def test_invalid_member_index_is_rejected(self):
        with self.assertRaises(StructuralError):
            analyze({0:(0,0),1:(1,0)}, [(0,1,1,1,1)],
                    {0:(True,True,True)}, {},
                    [{'element':1,'type':'uniform_local','qy':1}])

    def test_midspan_point_couple_equilibrium(self):
        E, I, A, L, M = 200e9, 8e-6, 0.02, 3.0, 1000.0
        r = analyze({0:(0,0),1:(L,0)}, [(0,1,E,A,I)],
                    {0:(True,True,True)}, {},
                    [{'element':0,'type':'point_local','x':L/2.0,'mz':M}])
        self.assertAlmostEqual(r['reactions'][0][2], -M, places=7)
        self.assertAlmostEqual(r['reactions'][0][1], 0.0, places=7)

    def test_inclined_member_local_axial_load_global_resultant(self):
        E, A, I, L, q = 200e9, 0.02, 8e-6, 5.0, 100.0
        r = analyze({0:(0,0),1:(3,4)}, [(0,1,E,A,I)],
                    {0:(True,True,True),1:(True,True,True)}, {},
                    [{'element':0,'type':'uniform_local','qx':q}])
        rx = r['reactions'][0][0] + r['reactions'][1][0]
        ry = r['reactions'][0][1] + r['reactions'][1][1]
        self.assertAlmostEqual(rx, -q*L*(3.0/5.0), places=7)
        self.assertAlmostEqual(ry, -q*L*(4.0/5.0), places=7)

    def test_member_load_superposition(self):
        E, I, A, L = 200e9, 8e-6, 0.02, 3.0
        nodes = {0:(0,0),1:(L,0)}
        elements = [(0,1,E,A,I)]
        restraints = {0:(True,True,True)}
        empty = {}
        load_a = [{'element':0,'type':'uniform_local','qy':-500.0}]
        load_b = [{'element':0,'type':'point_local','x':1.2,'py':-700.0}]
        result_a = analyze(nodes,elements,restraints,empty,load_a)
        result_b = analyze(nodes,elements,restraints,empty,load_b)
        result_ab = analyze(nodes,elements,restraints,empty,load_a+load_b)
        for dof in range(3):
            self.assertAlmostEqual(result_ab['displacements'][1][dof],
                                   result_a['displacements'][1][dof]+result_b['displacements'][1][dof],
                                   places=12)

    def test_unsupported_member_load_type_is_rejected(self):
        with self.assertRaises(StructuralError):
            analyze({0:(0,0),1:(1,0)}, [(0,1,1,1,1)],
                    {0:(True,True,True)}, {},
                    [{'element':0,'type':'triangular_unknown'}])


if __name__ == '__main__':
    unittest.main()
