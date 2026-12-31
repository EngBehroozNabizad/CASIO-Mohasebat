import unittest
import math
import builtins
import os
from T02CORE import analyze, StructuralError, temperature_initial_deformations
from T02CORE import _solve_with_axial_constraints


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



    def test_combined_loads_on_inclined_member_global_equilibrium(self):
        E, A, I = 200e9, 0.02, 8e-6
        nodes = {0:(0.0,0.0), 1:(3.0,4.0)}
        elements = [(0,1,E,A,I)]
        nodal = {1:(5.0,-7.0,11.0)}
        member = [
            {'element':0,'type':'uniform_local','qx':100.0,'qy':-40.0},
            {'element':0,'type':'linear_local','qx0':10.0,'qy0':-20.0,'qx1':30.0,'qy1':-40.0},
            {'element':0,'type':'point_local','x':2.0,'px':30.0,'py':50.0,'mz':20.0},
        ]
        r = analyze(nodes,elements,{0:(True,True,True),1:(True,True,True)},nodal,member)
        # Independent resultants: local qx=630, local qy=-300, point couple=20.
        total_fx = 0.6*630.0 - 0.8*(-300.0) + 5.0
        total_fy = 0.8*630.0 + 0.6*(-300.0) - 7.0
        self.assertAlmostEqual(sum(v[0] for v in r['reactions'].values()) + total_fx, 0.0, places=7)
        self.assertAlmostEqual(sum(v[1] for v in r['reactions'].values()) + total_fy, 0.0, places=7)
        # Applied moment about global origin: distributed qy + point + nodal load.
        applied_moment = (-500.0) + (-416.6666666666667) + 100.0 + 20.0 + (3.0*(-7.0)-4.0*5.0+11.0)
        reaction_moment = sum(v[2] + nodes[nid][0]*v[1] - nodes[nid][1]*v[0]
                              for nid,v in r['reactions'].items())
        self.assertAlmostEqual(reaction_moment + applied_moment, 0.0, places=7)

    def test_two_member_frame_combined_loads_and_global_equilibrium(self):
        E, A, I = 200e9, 0.02, 8e-6
        nodes = {0:(0.0,0.0), 1:(4.0,0.0), 2:(4.0,3.0)}
        elements = [(0,1,E,A,I),(1,2,E,A,I)]
        restraints = {0:(True,True,True),2:(True,True,True)}
        nodal = {1:(5.0,-8.0,2.0)}
        member_a = [
            {'element':0,'type':'uniform_local','qy':-10.0},
            {'element':0,'type':'point_local','x':1.5,'px':4.0,'py':-6.0,'mz':3.0},
        ]
        member_b = [
            {'element':1,'type':'linear_local','qx0':2.0,'qy0':-3.0,'qx1':6.0,'qy1':-5.0},
            {'element':1,'type':'point_local','x':1.0,'px':-2.0,'py':4.0,'mz':-1.0},
        ]
        r = analyze(nodes,elements,restraints,nodal,member_a+member_b)
        # Global load resultants independently integrated for each member.
        total_fx = 4.0 + 8.0 + 5.0
        total_fy = -46.0 + 10.0 - 8.0
        total_m = -86.0 + 23.5 + (4.0*(-8.0)+2.0)
        self.assertAlmostEqual(sum(v[0] for v in r['reactions'].values()) + total_fx, 0.0, places=7)
        self.assertAlmostEqual(sum(v[1] for v in r['reactions'].values()) + total_fy, 0.0, places=7)
        reaction_moment = sum(v[2] + nodes[nid][0]*v[1] - nodes[nid][1]*v[0]
                              for nid,v in r['reactions'].items())
        self.assertAlmostEqual(reaction_moment + total_m, 0.0, places=7)
        self.assertEqual(len(r['element_end_forces_local']),2)
        self.assertEqual(set(r['reactions']),{0,2})

    def test_multi_member_load_superposition_across_elements(self):
        E, A, I = 200e9, 0.02, 8e-6
        nodes = {0:(0.0,0.0), 1:(4.0,0.0), 2:(4.0,3.0)}
        elements = [(0,1,E,A,I),(1,2,E,A,I)]
        restraints = {0:(True,True,True),2:(True,True,True)}
        nodal = {1:(5.0,-8.0,2.0)}
        load_a = [{'element':0,'type':'uniform_local','qy':-10.0}]
        load_b = [{'element':1,'type':'linear_local','qx0':2.0,'qy0':-3.0,'qx1':6.0,'qy1':-5.0}]
        load_c = [{'element':1,'type':'point_local','x':1.0,'px':-2.0,'py':4.0,'mz':-1.0}]
        base = analyze(nodes,elements,restraints,nodal,{})
        ra = analyze(nodes,elements,restraints,nodal,load_a)
        rb = analyze(nodes,elements,restraints,nodal,load_b)
        rc = analyze(nodes,elements,restraints,nodal,load_c)
        rab = analyze(nodes,elements,restraints,nodal,load_a+load_b+load_c)
        for nid in nodes:
            for dof in range(3):
                self.assertAlmostEqual(rab['displacements'][nid][dof],
                    ra['displacements'][nid][dof]+rb['displacements'][nid][dof]+rc['displacements'][nid][dof]
                    -2.0*base['displacements'][nid][dof], places=10)
        for nid in {0,2}:
            for dof in range(3):
                self.assertAlmostEqual(rab['reactions'][nid][dof],
                    ra['reactions'][nid][dof]+rb['reactions'][nid][dof]+rc['reactions'][nid][dof]
                    -2.0*base['reactions'][nid][dof], places=7)

    def test_member_end_force_recovery_equilibrium_for_combined_loads(self):
        E, A, I = 200e9, 0.02, 8e-6
        # Inclined member: all three supported load forms act together.
        nodes = {0:(0.0,0.0),1:(3.0,4.0)}
        loads = [
            {'element':0,'type':'uniform_local','qx':100.0,'qy':-40.0},
            {'element':0,'type':'linear_local','qx0':10.0,'qy0':-20.0,'qx1':30.0,'qy1':-40.0},
            {'element':0,'type':'point_local','x':2.0,'px':30.0,'py':50.0,'mz':20.0},
        ]
        inclined = analyze(nodes,[(0,1,E,A,I)],
            {0:(True,True,True),1:(True,True,True)},{},loads)
        f = inclined['element_end_forces_local'][0]
        self.assertAlmostEqual(f[0]+f[3]+630.0,0.0,places=7)
        self.assertAlmostEqual(f[1]+f[4]-300.0,0.0,places=7)
        self.assertAlmostEqual(f[2]+f[5]+f[4]*5.0+(-796.6666666666667),0.0,places=7)

        # Two-member L frame: verify each member's recovered local end actions.
        nodes = {0:(0.0,0.0),1:(4.0,0.0),2:(4.0,3.0)}
        elements = [(0,1,E,A,I),(1,2,E,A,I)]
        loads = [
            {'element':0,'type':'uniform_local','qy':-10.0},
            {'element':0,'type':'point_local','x':1.5,'px':4.0,'py':-6.0,'mz':3.0},
            {'element':1,'type':'linear_local','qx0':2.0,'qy0':-3.0,'qx1':6.0,'qy1':-5.0},
            {'element':1,'type':'point_local','x':1.0,'px':-2.0,'py':4.0,'mz':-1.0},
        ]
        frame = analyze(nodes,elements,
            {0:(True,True,True),2:(True,True,True)},{1:(5.0,-8.0,2.0)},loads)
        f0, f1 = frame['element_end_forces_local']
        self.assertAlmostEqual(f0[0]+f0[3]+4.0,0.0,places=7)
        self.assertAlmostEqual(f0[1]+f0[4]-46.0,0.0,places=7)
        self.assertAlmostEqual(f0[2]+f0[5]+4.0*f0[4]+(-86.0),0.0,places=7)
        self.assertAlmostEqual(f1[0]+f1[3]+10.0,0.0,places=7)
        self.assertAlmostEqual(f1[1]+f1[4]+(-8.0),0.0,places=7)
        self.assertAlmostEqual(f1[2]+f1[5]+3.0*f1[4]+(-16.5),0.0,places=7)


    def test_single_end_release_zero_moment_and_support_reactions(self):
        E, A, I, L = 200e9, 0.02, 8e-6, 4.0
        r = analyze({0:(0.0,0.0),1:(L,0.0)},[(0,1,E,A,I)],
            {0:(True,True,True),1:(True,True,False)},{},
            [{'element':0,'type':'uniform_local','qy':-10.0}],
            {0:(True,False)})
        end = r['element_end_forces_local'][0]
        self.assertAlmostEqual(end[2],0.0,places=10)
        self.assertAlmostEqual(end[5],0.0,places=10)
        self.assertAlmostEqual(r['reactions'][0][1],20.0,places=9)
        self.assertAlmostEqual(r['reactions'][1][1],20.0,places=9)
        self.assertAlmostEqual(r['reactions'][0][2],0.0,places=10)
        self.assertAlmostEqual(r['reactions'][1][2],0.0,places=10)

    def test_double_end_release_with_free_node_rotations(self):
        E, A, I, L = 200e9, 0.02, 8e-6, 4.0
        r = analyze({0:(0.0,0.0),1:(L,0.0)},[(0,1,E,A,I)],
            {0:(True,True,False),1:(True,True,False)},{},
            [{'element':0,'type':'uniform_local','qy':-10.0}],
            {0:(True,True)})
        end = r['element_end_forces_local'][0]
        self.assertAlmostEqual(end[2],0.0,places=10)
        self.assertAlmostEqual(end[5],0.0,places=10)
        self.assertAlmostEqual(r['reactions'][0][1],20.0,places=9)
        self.assertAlmostEqual(r['reactions'][1][1],20.0,places=9)
        self.assertAlmostEqual(r['displacements'][0][2],0.0,places=12)
        self.assertAlmostEqual(r['displacements'][1][2],0.0,places=12)

    def test_released_member_end_in_multi_member_frame(self):
        E, A, I = 200e9, 0.02, 8e-6
        nodes = {0:(0.0,0.0),1:(4.0,0.0),2:(4.0,3.0)}
        elements = [(0,1,E,A,I),(1,2,E,A,I)]
        r = analyze(nodes,elements,{0:(True,True,True),2:(True,True,True)},
            {},[{'element':0,'type':'uniform_local','qy':-10.0}],
            {0:(False,True)})
        self.assertAlmostEqual(r['element_end_forces_local'][0][5],0.0,places=9)
        total_fx = sum(v[0] for v in r['reactions'].values())
        total_fy = sum(v[1] for v in r['reactions'].values())
        self.assertAlmostEqual(total_fx,0.0,places=8)
        self.assertAlmostEqual(total_fy-40.0,0.0,places=8)

    def test_moment_on_disconnected_released_rotation_is_rejected(self):
        E, A, I = 200e9, 0.02, 8e-6
        with self.assertRaises(StructuralError):
            analyze({0:(0.0,0.0),1:(4.0,0.0)},[(0,1,E,A,I)],
                {0:(True,True,False),1:(True,True,False)},{0:(0.0,0.0,1.0)},
                [],{0:(True,True)})

    def test_invalid_release_definition_is_rejected(self):
        E, A, I = 200e9, 0.02, 8e-6
        nodes={0:(0.0,0.0),1:(1.0,0.0)}
        elements=[(0,1,E,A,I)]
        with self.assertRaises(StructuralError):
            analyze(nodes,elements,{0:(True,True,True)}, {}, releases={1:(True,False)})
        with self.assertRaises(StructuralError):
            analyze(nodes,elements,{0:(True,True,True)}, {}, releases={0:(1,False)})


    def test_isolated_node_translational_spring(self):
        force, stiffness = 1200.0, 300.0
        r = analyze({0:(0.0,0.0)}, [], {0:(False,True,True)},
            {0:(force,0.0,0.0)},
            springs=[{'node':0,'type':'translational','k':stiffness,'angle_rad':0.0}])
        self.assertAlmostEqual(r['displacements'][0][0], force/stiffness, places=12)
        self.assertAlmostEqual(r['global_stiffness'][0][0], stiffness, places=12)
        self.assertAlmostEqual(r['spring_forces'][0]['force'], -force, places=10)
        self.assertAlmostEqual(r['spring_forces'][0]['fx'], -force, places=10)

    def test_isolated_node_rotational_spring(self):
        moment, stiffness = 60.0, 30.0
        r = analyze({0:(0.0,0.0)}, [], {0:(True,True,False)},
            {0:(0.0,0.0,moment)},
            springs=[{'node':0,'type':'rotational','k':stiffness}])
        self.assertAlmostEqual(r['displacements'][0][2], moment/stiffness, places=12)
        self.assertAlmostEqual(r['spring_forces'][0]['moment'], -moment, places=10)

    def test_two_orthogonal_translational_springs_at_one_node(self):
        px, py = 500.0, -600.0
        kx, ky = 1000.0, 2000.0
        r = analyze({0:(0.0,0.0)}, [], {0:(False,False,True)},
            {0:(px,py,0.0)},
            springs=[
                {'node':0,'type':'translational','k':kx,'angle_rad':0.0},
                {'node':0,'type':'translational','k':ky,'angle_rad':math.pi/2.0},
            ])
        self.assertAlmostEqual(r['displacements'][0][0], px/kx, places=12)
        self.assertAlmostEqual(r['displacements'][0][1], py/ky, places=12)
        self.assertAlmostEqual(r['global_stiffness'][0][1], 0.0, places=10)

    def test_inclined_translational_spring_global_coupling(self):
        stiffness, angle, force = 800.0, math.pi/3.0, 200.0
        c, s = math.cos(angle), math.sin(angle)
        r = analyze({0:(0.0,0.0)}, [], {0:(False,True,True)},
            {0:(force,0.0,0.0)},
            springs=[{'node':0,'type':'translational','k':stiffness,'angle_rad':angle}])
        expected_kxx = stiffness*c*c
        expected_kxy = stiffness*c*s
        expected_ux = force/expected_kxx
        expected_ry = stiffness*c*s*expected_ux
        self.assertAlmostEqual(r['global_stiffness'][0][0], expected_kxx, places=10)
        self.assertAlmostEqual(r['global_stiffness'][0][1], expected_kxy, places=10)
        self.assertAlmostEqual(r['displacements'][0][0], expected_ux, places=12)
        self.assertAlmostEqual(r['reactions'][0][1], expected_ry, places=9)
        self.assertAlmostEqual(r['spring_forces'][0]['fy'], -expected_ry, places=9)

    def test_translational_spring_in_parallel_with_axial_member(self):
        E, A, L = 100.0, 2.0, 4.0
        member_k = E*A/L
        spring_k = 50.0
        load = 100.0
        r = analyze({0:(0.0,0.0),1:(L,0.0)}, [(0,1,E,A,1.0)],
            {0:(True,True,True),1:(False,True,True)}, {1:(load,0.0,0.0)},
            springs=[{'node':1,'type':'translational','k':spring_k,'angle_rad':0.0}])
        expected_u = load/(member_k+spring_k)
        self.assertAlmostEqual(r['displacements'][1][0], expected_u, places=12)
        self.assertAlmostEqual(r['reactions'][0][0], -member_k*expected_u, places=10)
        self.assertAlmostEqual(r['spring_forces'][0]['force'], -spring_k*expected_u, places=10)

    def test_rotational_spring_stabilizes_released_member_end_rotation(self):
        E, A, I, L = 200e9, 0.02, 8e-6, 4.0
        moment, spring_k = 60.0, 30.0
        r = analyze({0:(0.0,0.0),1:(L,0.0)}, [(0,1,E,A,I)],
            {0:(True,True,True),1:(True,True,False)},
            {1:(0.0,0.0,moment)}, [], {0:(False,True)},
            springs=[{'node':1,'type':'rotational','k':spring_k}])
        self.assertAlmostEqual(r['displacements'][1][2], moment/spring_k, places=12)
        self.assertAlmostEqual(r['element_end_forces_local'][0][5], 0.0, places=9)
        self.assertAlmostEqual(r['spring_forces'][0]['moment'], -moment, places=9)

    def test_parallel_translational_springs_sum_stiffness(self):
        force = 100.0
        r = analyze({0:(0.0,0.0)}, [], {0:(False,True,True)},
            {0:(force,0.0,0.0)},
            springs=[
                {'node':0,'type':'translational','k':25.0,'angle_rad':0.0},
                {'node':0,'type':'translational','k':75.0,'angle_rad':0.0},
            ])
        self.assertAlmostEqual(r['global_stiffness'][0][0], 100.0, places=12)
        self.assertAlmostEqual(r['displacements'][0][0], 1.0, places=12)
        self.assertAlmostEqual(sum(item['force'] for item in r['spring_forces']), -force, places=10)

    def test_spring_does_not_hide_unrestrained_mechanisms(self):
        with self.assertRaises(StructuralError):
            analyze({0:(0.0,0.0)}, [], {},
                {0:(0.0,0.0,0.0)},
                springs=[{'node':0,'type':'translational','k':100.0,'angle_rad':0.0}])

    def test_invalid_spring_definitions_are_rejected(self):
        nodes = {0:(0.0,0.0)}
        restraints = {0:(True,True,True)}
        invalid = [
            [{'node':9,'type':'rotational','k':1.0}],
            [{'node':[],'type':'rotational','k':1.0}],
            [{'node':0,'type':'translational','k':1.0}],
            [{'node':0,'type':'translational','k':0.0,'angle_rad':0.0}],
            [{'node':0,'type':'translational','k':1.0,'angle_rad':float('inf')}],
            [{'node':0,'type':'rotational','k':float('inf')}],
            [{'node':0,'type':'rotational','k':True}],
            [{'node':0,'type':'axial','k':1.0}],
            [None],
        ]
        for springs in invalid:
            with self.subTest(springs=springs):
                with self.assertRaises(StructuralError):
                    analyze(nodes, [], restraints, {}, springs=springs)
        with self.assertRaises(StructuralError):
            analyze(nodes, [], restraints, {}, springs={'node':0,'type':'rotational','k':1.0})




    def test_rigid_link_transfers_slave_load_and_moment_to_root_support(self):
        r = analyze({0:(0.0,0.0),1:(2.0,1.0)}, [],
            {0:(True,True,True)}, {1:(100.0,0.0,20.0)},
            rigid_links=[{'master':0,'slave':1}])
        self.assertAlmostEqual(r['reactions'][0][0], -100.0, places=10)
        self.assertAlmostEqual(r['reactions'][0][1], 0.0, places=10)
        self.assertAlmostEqual(r['reactions'][0][2], 80.0, places=10)
        self.assertNotIn(1, r['reactions'])
        for nid in (0,1):
            for value in r['displacements'][nid]:
                self.assertAlmostEqual(value, 0.0, places=12)
        self.assertEqual(len(r['global_stiffness']), 6)
        self.assertEqual(len(r['rigid_link_stiffness']), 3)

    def test_rigid_link_chain_exact_kinematics_and_load_transformation(self):
        nodes = {0:(0.0,0.0),1:(2.0,1.0),2:(3.0,3.0)}
        r = analyze(nodes, [], {}, {2:(40.0,50.0,60.0)},
            springs=[
                {'node':0,'type':'translational','k':10.0,'angle_rad':0.0},
                {'node':0,'type':'translational','k':20.0,'angle_rad':math.pi/2.0},
                {'node':0,'type':'rotational','k':30.0},
            ],
            # Deliberately reverse the dependency order to test resolution.
            rigid_links=[{'master':1,'slave':2},{'master':0,'slave':1}])
        self.assertAlmostEqual(r['displacements'][0][0], 4.0, places=12)
        self.assertAlmostEqual(r['displacements'][0][1], 2.5, places=12)
        self.assertAlmostEqual(r['displacements'][0][2], 3.0, places=12)
        self.assertAlmostEqual(r['displacements'][1][0], 1.0, places=12)
        self.assertAlmostEqual(r['displacements'][1][1], 8.5, places=12)
        self.assertAlmostEqual(r['displacements'][1][2], 3.0, places=12)
        self.assertAlmostEqual(r['displacements'][2][0], -5.0, places=12)
        self.assertAlmostEqual(r['displacements'][2][1], 11.5, places=12)
        self.assertAlmostEqual(r['displacements'][2][2], 3.0, places=12)
        self.assertAlmostEqual(r['spring_forces'][0]['force'], -40.0, places=10)
        self.assertAlmostEqual(r['spring_forces'][1]['force'], -50.0, places=10)
        self.assertAlmostEqual(r['spring_forces'][2]['moment'], -90.0, places=10)
        self.assertEqual(len(r['rigid_link_stiffness']), 3)

    def test_rigid_link_allows_multiple_slaves_from_one_master(self):
        nodes = {0:(0.0,0.0),1:(1.0,0.0),2:(2.0,1.0)}
        r = analyze(nodes, [], {}, {1:(10.0,0.0,0.0),2:(0.0,20.0,0.0)},
            springs=[
                {'node':0,'type':'translational','k':10.0,'angle_rad':0.0},
                {'node':0,'type':'translational','k':20.0,'angle_rad':math.pi/2.0},
                {'node':0,'type':'rotational','k':30.0},
            ],
            rigid_links=[{'master':0,'slave':1},{'master':0,'slave':2}])
        self.assertAlmostEqual(r['displacements'][0][0], 1.0, places=12)
        self.assertAlmostEqual(r['displacements'][0][1], 1.0, places=12)
        self.assertAlmostEqual(r['displacements'][0][2], 4.0/3.0, places=12)
        self.assertAlmostEqual(r['displacements'][1][0], 1.0, places=12)
        self.assertAlmostEqual(r['displacements'][1][1], 7.0/3.0, places=12)
        self.assertAlmostEqual(r['displacements'][2][0], -1.0/3.0, places=12)
        self.assertAlmostEqual(r['displacements'][2][1], 11.0/3.0, places=12)

    def test_rigid_link_with_frame_element_preserves_global_equilibrium(self):
        E, A, I = 200e9, 0.02, 8e-6
        nodes = {0:(0.0,0.0),1:(1.0,1.0),2:(4.0,1.0)}
        r = analyze(nodes, [(1,2,E,A,I)],
            {0:(True,True,False),2:(True,True,True)},
            {1:(0.0,-10.0,0.0)},
            springs=[{'node':0,'type':'rotational','k':100000.0}],
            rigid_links=[{'master':0,'slave':1}])
        self.assertEqual(set(r['reactions']), {0,2})
        self.assertNotAlmostEqual(r['displacements'][0][2], 0.0, places=15)
        self.assertAlmostEqual(r['displacements'][1][0],
                               -r['displacements'][0][2], places=12)
        self.assertAlmostEqual(r['displacements'][1][1],
                               r['displacements'][0][2], places=12)
        self.assertGreater(max(abs(value) for value in r['reactions'][2]), 1e-8)
        total_fx = sum(v[0] for v in r['reactions'].values())
        total_fy = sum(v[1] for v in r['reactions'].values()) - 10.0
        self.assertAlmostEqual(total_fx, 0.0, places=7)
        self.assertAlmostEqual(total_fy, 0.0, places=7)
        reaction_moment = sum(v[2] + nodes[nid][0]*v[1] - nodes[nid][1]*v[0]
                              for nid,v in r['reactions'].items())
        applied_moment = nodes[1][0]*(-10.0)
        self.assertAlmostEqual(reaction_moment + applied_moment
                               + r['spring_forces'][0]['moment'], 0.0, places=5)
        self.assertTrue(any(abs(value) > 1e-8 for value in r['element_end_forces_local'][0]))

    def test_rigid_link_rejects_restraint_on_slave_node(self):
        with self.assertRaises(StructuralError):
            analyze({0:(0.0,0.0),1:(1.0,0.0)}, [], {1:(True,False,False)}, {},
                rigid_links=[{'master':0,'slave':1}])

    def test_invalid_rigid_link_graphs_are_rejected(self):
        nodes = {0:(0.0,0.0),1:(1.0,0.0),2:(2.0,0.0)}
        invalid = [
            [None],
            [{}],
            [{'master':0,'slave':0}],
            [{'master':0,'slave':9}],
            [{'master':0,'slave':1},{'master':2,'slave':1}],
            [{'master':0,'slave':1},{'master':1,'slave':0}],
            [{'master':[],'slave':1}],
        ]
        for links in invalid:
            with self.subTest(links=links):
                with self.assertRaises(StructuralError):
                    analyze(nodes, [], {}, {}, rigid_links=links)
        with self.assertRaises(StructuralError):
            analyze(nodes, [], {}, {}, rigid_links={'master':0,'slave':1})




    def test_grounded_spring_at_rigid_slave_transfers_stiffness_and_reaction_to_root(self):
        r = analyze({0:(0.0,0.0),1:(2.0,1.0)}, [], {0:(True,True,False)},
            {0:(0.0,0.0,50.0)},
            springs=[{'node':1,'type':'translational','k':100.0,'angle_rad':0.0}],
            rigid_links=[{'master':0,'slave':1}])
        self.assertAlmostEqual(r['displacements'][0][2], 0.5, places=12)
        self.assertAlmostEqual(r['displacements'][1][0], -0.5, places=12)
        self.assertAlmostEqual(r['displacements'][1][1], 1.0, places=12)
        self.assertAlmostEqual(r['spring_forces'][0]['deformation'], -0.5, places=12)
        self.assertAlmostEqual(r['spring_forces'][0]['fx'], 50.0, places=10)
        self.assertAlmostEqual(r['reactions'][0][0], -50.0, places=10)

    def test_rigid_link_with_released_member_end_keeps_root_rotation_kinematic(self):
        E, A, I = 200000.0, 0.02, 8e-6
        nodes = {0:(0.0,0.0),1:(0.0,1.0),2:(3.0,1.0)}
        r = analyze(nodes, [(1,2,E,A,I)],
            {0:(True,True,False),2:(True,True,True)},
            {1:(10.0,0.0,0.0)}, [], {0:(True,False)},
            springs=[{'node':0,'type':'rotational','k':100.0}],
            rigid_links=[{'master':0,'slave':1}])
        self.assertNotAlmostEqual(r['displacements'][0][2], 0.0, places=12)
        self.assertAlmostEqual(r['displacements'][1][0],
                               -r['displacements'][0][2], places=12)
        self.assertAlmostEqual(r['element_end_forces_local'][0][2], 0.0, places=9)
        self.assertGreater(abs(r['element_end_forces_local'][0][0]), 1e-6)
        total_fx = sum(v[0] for v in r['reactions'].values()) + 10.0
        total_fy = sum(v[1] for v in r['reactions'].values())
        self.assertAlmostEqual(total_fx, 0.0, places=7)
        self.assertAlmostEqual(total_fy, 0.0, places=7)
        reaction_moment = sum(v[2] + nodes[nid][0]*v[1] - nodes[nid][1]*v[0]
                              for nid,v in r['reactions'].items())
        applied_moment = -10.0
        self.assertAlmostEqual(reaction_moment + applied_moment
                               + r['spring_forces'][0]['moment'], 0.0, places=5)



    def test_rigid_link_supports_multiple_independent_roots(self):
        nodes = {
            0:(0.0,0.0), 1:(2.0,1.0),
            2:(10.0,0.0), 3:(11.0,-2.0),
        }
        r = analyze(nodes, [], {
            0:(True,True,True), 2:(True,True,True),
        }, {
            1:(100.0,0.0,20.0),
            3:(0.0,50.0,5.0),
        }, rigid_links=[
            {'master':0,'slave':1},
            {'master':2,'slave':3},
        ])
        self.assertEqual(set(r['reactions']), {0,2})
        self.assertAlmostEqual(r['reactions'][0][0], -100.0, places=10)
        self.assertAlmostEqual(r['reactions'][0][1], 0.0, places=10)
        self.assertAlmostEqual(r['reactions'][0][2], 80.0, places=10)
        self.assertAlmostEqual(r['reactions'][2][0], 0.0, places=10)
        self.assertAlmostEqual(r['reactions'][2][1], -50.0, places=10)
        self.assertAlmostEqual(r['reactions'][2][2], -55.0, places=10)
        self.assertNotIn(1, r['reactions'])
        self.assertNotIn(3, r['reactions'])

    def test_rigid_link_multiple_slave_springs_and_root_rotation_spring_superpose(self):
        theta = 100.0 / (20.0*1.0**2 + 10.0*2.0**2 + 5.0)
        r = analyze(
            {0:(0.0,0.0), 1:(1.0,0.0), 2:(0.0,2.0)},
            [], {0:(True,True,False)}, {0:(0.0,0.0,100.0)},
            springs=[
                {'node':1,'type':'translational','k':20.0,'angle_rad':math.pi/2.0},
                {'node':2,'type':'translational','k':10.0,'angle_rad':0.0},
                {'node':0,'type':'rotational','k':5.0},
            ],
            rigid_links=[
                {'master':0,'slave':1},
                {'master':0,'slave':2},
            ])
        self.assertAlmostEqual(r['displacements'][0][2], theta, places=12)
        self.assertAlmostEqual(r['displacements'][1][1], theta, places=12)
        self.assertAlmostEqual(r['displacements'][2][0], -2.0*theta, places=12)
        self.assertAlmostEqual(r['spring_forces'][0]['fy'], -20.0*theta, places=10)
        self.assertAlmostEqual(r['spring_forces'][1]['fx'], 20.0*theta, places=10)
        self.assertAlmostEqual(r['spring_forces'][2]['moment'], -5.0*theta, places=10)

    def test_rigid_links_with_both_frame_end_rotations_released(self):
        E, A, I = 200000.0, 0.02, 8e-6
        nodes = {
            0:(0.0,0.0), 1:(0.0,1.0),
            2:(4.0,1.0), 3:(4.0,0.0),
        }
        r = analyze(
            nodes, [(1,2,E,A,I)],
            {0:(True,True,True), 3:(True,True,True)}, {},
            [{'element':0,'type':'uniform_local','qy':-10.0}],
            {0:(True,True)},
            rigid_links=[
                {'master':0,'slave':1},
                {'master':3,'slave':2},
            ])
        end = r['element_end_forces_local'][0]
        self.assertAlmostEqual(end[2], 0.0, places=9)
        self.assertAlmostEqual(end[5], 0.0, places=9)
        self.assertAlmostEqual(end[1] + end[4] - 40.0, 0.0, places=8)
        self.assertAlmostEqual(sum(v[1] for v in r['reactions'].values()) - 40.0, 0.0, places=8)
        self.assertEqual(set(r['reactions']), {0,3})

    def test_rigid_link_does_not_hide_unrestrained_root_rotation_mechanism(self):
        with self.assertRaises(StructuralError):
            analyze(
                {0:(0.0,0.0), 1:(0.0,1.0)}, [],
                {0:(True,True,False)}, {},
                rigid_links=[{'master':0,'slave':1}])


    def test_truss_axial_bar_response_and_end_force_recovery(self):
        E, A, L, load = 200e9, 0.01, 2.0, 10000.0
        r = analyze(
            {0:(0.0,0.0), 1:(L,0.0)}, [],
            {0:(True,True,True), 1:(False,True,False)},
            {1:(load,0.0,0.0)},
            truss_elements=[(0,1,E,A)])
        expected_u = load*L/(E*A)
        self.assertAlmostEqual(r['displacements'][1][0], expected_u, places=14)
        self.assertAlmostEqual(r['reactions'][0][0], -load, places=7)
        self.assertEqual(len(r['element_end_forces_local']), 0)
        end = r['truss_end_forces_local'][0]
        self.assertAlmostEqual(end[0], -load, places=8)
        self.assertAlmostEqual(end[3], load, places=8)
        for dof in (1,2,4,5):
            self.assertAlmostEqual(end[dof], 0.0, places=12)

    def test_inclined_truss_with_orthogonal_grounded_spring(self):
        E, A, length, load = 1000.0, 2.0, 5.0, 100.0
        c, s = 3.0/5.0, 4.0/5.0
        angle = math.atan2(4.0, 3.0) + math.pi/2.0
        r = analyze(
            {0:(0.0,0.0), 1:(3.0,4.0)}, [],
            {0:(True,True,True)}, {1:(load*c,load*s,0.0)},
            springs=[{'node':1,'type':'translational','k':800.0,'angle_rad':angle}],
            truss_elements=[(0,1,E,A)])
        extension = load*length/(E*A)
        self.assertAlmostEqual(r['displacements'][1][0], c*extension, places=12)
        self.assertAlmostEqual(r['displacements'][1][1], s*extension, places=12)
        self.assertAlmostEqual(r['truss_end_forces_local'][0][3], load, places=9)
        self.assertAlmostEqual(r['spring_forces'][0]['deformation'], 0.0, places=10)
        self.assertAlmostEqual(r['reactions'][0][0], -load*c, places=8)
        self.assertAlmostEqual(r['reactions'][0][1], -load*s, places=8)

    def test_mixed_frame_and_truss_axial_load_path(self):
        E, A, I, length, load = 1000.0, 2.0, 3.0, 2.0, 100.0
        nodes = {0:(0.0,0.0), 1:(length,0.0), 2:(2.0*length,0.0)}
        r = analyze(
            nodes, [(0,1,E,A,I)],
            {0:(True,True,True), 2:(False,True,True)},
            {2:(load,0.0,0.0)},
            truss_elements=[(1,2,E,A)])
        self.assertAlmostEqual(r['displacements'][1][0], load*length/(E*A), places=12)
        self.assertAlmostEqual(r['displacements'][2][0], 2.0*load*length/(E*A), places=12)
        self.assertAlmostEqual(r['element_end_forces_local'][0][0], -load, places=8)
        self.assertAlmostEqual(r['element_end_forces_local'][0][3], load, places=8)
        self.assertAlmostEqual(r['truss_end_forces_local'][0][0], -load, places=8)
        self.assertAlmostEqual(r['truss_end_forces_local'][0][3], load, places=8)
        self.assertAlmostEqual(r['reactions'][0][0], -load, places=8)

    def test_truss_member_at_released_frame_joint_adds_no_rotational_stiffness(self):
        E, A, I, length, load = 1000.0, 2.0, 3.0, 2.0, 100.0
        nodes = {0:(0.0,0.0), 1:(length,0.0), 2:(2.0*length,0.0)}
        r = analyze(
            nodes, [(0,1,E,A,I)],
            {0:(True,True,True), 2:(False,True,True)},
            {2:(load,0.0,0.0)}, releases={0:(False,True)},
            truss_elements=[(1,2,E,A)])
        self.assertAlmostEqual(r['displacements'][2][0], 2.0*load*length/(E*A), places=12)
        self.assertAlmostEqual(r['element_end_forces_local'][0][5], 0.0, places=10)
        self.assertAlmostEqual(r['truss_end_forces_local'][0][3], load, places=8)

    def test_truss_free_transverse_mechanism_is_rejected(self):
        with self.assertRaises(StructuralError):
            analyze(
                {0:(0.0,0.0), 1:(2.0,0.0)}, [],
                {0:(True,True,True)}, {1:(100.0,0.0,0.0)},
                truss_elements=[(0,1,1000.0,1.0)])

    def test_invalid_truss_element_inputs_are_rejected(self):
        nodes = {0:(0.0,0.0), 1:(1.0,0.0), 2:(0.0,0.0)}
        invalid = [
            [None],
            [(0,1,1.0,1.0,1.0)],
            [(0,9,1.0,1.0)],
            [(0,0,1.0,1.0)],
            [(0,2,1.0,1.0)],
            [(0,1,0.0,1.0)],
            [(0,1,1.0,-1.0)],
            [(0,1,True,1.0)],
            [(0,1,float('inf'),1.0)],
        ]
        for trusses in invalid:
            with self.subTest(truss_elements=trusses):
                with self.assertRaises(StructuralError):
                    analyze(nodes, [], {0:(True,True,True)}, {}, truss_elements=trusses)
        with self.assertRaises(StructuralError):
            analyze(nodes, [], {}, {}, truss_elements={'nodes':(0,1),'E':1.0,'A':1.0})


    def test_truss_between_independent_rigid_link_groups_with_root_and_slave_springs(self):
        E, A, length = 2000.0, 1.0, 4.0
        nodes = {
            0:(0.0,0.0), 1:(0.0,1.0),
            2:(length,0.0), 3:(length,1.0)
        }
        r = analyze(
            nodes, [],
            {0:(True,True,True), 2:(True,True,False)},
            {2:(0.0,0.0,80.0)},
            springs=[
                {'node':3,'type':'translational','k':200.0,'angle_rad':0.0},
                {'node':2,'type':'rotational','k':100.0}
            ],
            rigid_links=[
                {'master':0,'slave':1},
                {'master':2,'slave':3}
            ],
            truss_elements=[(1,3,E,A)]
        )
        # The truss contributes EA/L=500, the slave spring contributes
        # k*dy^2=200, and the root rotational spring contributes 100.
        self.assertAlmostEqual(r['displacements'][2][2], 80.0/800.0, places=12)
        self.assertAlmostEqual(r['displacements'][3][0], -0.1, places=12)
        self.assertAlmostEqual(r['displacements'][3][2], 0.1, places=12)
        self.assertAlmostEqual(r['truss_end_forces_local'][0][0], 50.0, places=10)
        self.assertAlmostEqual(r['truss_end_forces_local'][0][3], -50.0, places=10)
        self.assertAlmostEqual(r['spring_forces'][0]['deformation'], -0.1, places=12)
        self.assertAlmostEqual(r['spring_forces'][0]['fx'], 20.0, places=10)
        self.assertAlmostEqual(r['spring_forces'][1]['moment'], -10.0, places=10)
        self.assertAlmostEqual(r['reactions'][0][0], 50.0, places=10)
        self.assertAlmostEqual(r['reactions'][0][2], -50.0, places=10)
        self.assertAlmostEqual(r['reactions'][2][0], -70.0, places=10)
        # Global force and moment equilibrium, including grounded springs.
        self.assertAlmostEqual(r['reactions'][0][0] + r['reactions'][2][0] +
                               r['spring_forces'][0]['fx'], 0.0, places=10)
        self.assertAlmostEqual(80.0 + r['reactions'][0][2] -
                               r['spring_forces'][0]['fx'] -
                               10.0, 0.0, places=10)

    def test_truss_rigid_link_combination_does_not_hide_common_rotation_mechanism(self):
        nodes = {
            0:(0.0,0.0), 1:(0.0,1.0),
            2:(4.0,0.0), 3:(4.0,1.0)
        }
        with self.assertRaises(StructuralError):
            analyze(
                nodes, [],
                {0:(True,True,False), 2:(True,True,False)},
                {},
                rigid_links=[
                    {'master':0,'slave':1},
                    {'master':2,'slave':3}
                ],
                truss_elements=[(1,3,2000.0,1.0)]
            )

    def test_truss_rigid_link_rejects_support_on_slave(self):
        nodes = {
            0:(0.0,0.0), 1:(0.0,1.0),
            2:(4.0,0.0), 3:(4.0,1.0)
        }
        with self.assertRaises(StructuralError):
            analyze(
                nodes, [],
                {0:(True,True,True), 1:(False,True,False),
                 2:(True,True,True)},
                {},
                rigid_links=[
                    {'master':0,'slave':1},
                    {'master':2,'slave':3}
                ],
                truss_elements=[(1,3,2000.0,1.0)]
            )


    def test_two_truss_members_across_three_independent_rigid_link_groups(self):
        E, A, length = 2000.0, 1.0, 4.0
        nodes = {
            0:(0.0,0.0), 1:(0.0,1.0),
            2:(length,0.0), 3:(length,1.0),
            4:(2.0*length,0.0), 5:(2.0*length,1.0)
        }
        r = analyze(
            nodes, [],
            {0:(True,True,True), 2:(True,True,False),
             4:(True,True,False)},
            {2:(0.0,0.0,100.0), 4:(0.0,0.0,50.0)},
            rigid_links=[
                {'master':0,'slave':1},
                {'master':2,'slave':3},
                {'master':4,'slave':5}
            ],
            truss_elements=[(1,3,E,A),(3,5,E,A)]
        )
        self.assertAlmostEqual(r['displacements'][2][2], 0.3, places=12)
        self.assertAlmostEqual(r['displacements'][4][2], 0.4, places=12)
        self.assertAlmostEqual(r['displacements'][3][0], -0.3, places=12)
        self.assertAlmostEqual(r['displacements'][5][0], -0.4, places=12)
        self.assertAlmostEqual(r['truss_end_forces_local'][0][0], 150.0, places=10)
        self.assertAlmostEqual(r['truss_end_forces_local'][0][3], -150.0, places=10)
        self.assertAlmostEqual(r['truss_end_forces_local'][1][0], 50.0, places=10)
        self.assertAlmostEqual(r['truss_end_forces_local'][1][3], -50.0, places=10)
        self.assertAlmostEqual(r['reactions'][0][0], 150.0, places=10)
        self.assertAlmostEqual(r['reactions'][0][2], -150.0, places=10)
        self.assertAlmostEqual(r['reactions'][2][0], -100.0, places=10)
        self.assertAlmostEqual(r['reactions'][4][0], -50.0, places=10)
        self.assertAlmostEqual(
            r['reactions'][0][0] + r['reactions'][2][0] +
            r['reactions'][4][0], 0.0, places=10
        )
        self.assertAlmostEqual(100.0 + 50.0 + r['reactions'][0][2],
                               0.0, places=10)


    def test_truss_free_member_expands_by_uniform_initial_strain(self):
        E, A, length, epsilon_0 = 2000.0, 3.0, 4.0, 0.0012
        r = analyze(
            {0:(0.0,0.0), 1:(length,0.0)}, [],
            {0:(True,True,True), 1:(False,True,True)}, {},
            truss_elements=[(0,1,E,A)],
            initial_deformations=[{
                "member_type":"truss", "element":0,
                "axial_strain":epsilon_0
            }]
        )
        self.assertAlmostEqual(r["displacements"][1][0], epsilon_0*length, places=12)
        self.assertAlmostEqual(r["truss_end_forces_local"][0][0], 0.0, places=10)
        self.assertAlmostEqual(r["truss_end_forces_local"][0][3], 0.0, places=10)

    def test_truss_fully_restrained_initial_strain_causes_compression(self):
        E, A, length, epsilon_0 = 2000.0, 3.0, 4.0, 0.0012
        ea_strain = E*A*epsilon_0
        r = analyze(
            {0:(0.0,0.0), 1:(length,0.0)}, [],
            {0:(True,True,True), 1:(True,True,True)}, {},
            truss_elements=[(0,1,E,A)],
            initial_deformations=[{
                "member_type":"truss", "element":0,
                "axial_strain":epsilon_0
            }]
        )
        self.assertAlmostEqual(r["truss_end_forces_local"][0][0], ea_strain, places=10)
        self.assertAlmostEqual(r["truss_end_forces_local"][0][3], -ea_strain, places=10)
        self.assertAlmostEqual(r["reactions"][0][0], ea_strain, places=10)
        self.assertAlmostEqual(r["reactions"][1][0], -ea_strain, places=10)

    def test_inclined_truss_initial_strain_is_transformed_to_global_loads(self):
        E, A, epsilon_0 = 2000.0, 2.0, 0.001
        length, c, s = 5.0, 0.6, 0.8
        r = analyze(
            {0:(0.0,0.0), 1:(3.0,4.0)}, [],
            {0:(True,True,True), 1:(False,True,True)}, {},
            truss_elements=[(0,1,E,A)],
            initial_deformations=[{
                "member_type":"truss", "element":0,
                "axial_strain":epsilon_0
            }]
        )
        self.assertAlmostEqual(r["displacements"][1][0], epsilon_0*length/c, places=12)
        self.assertAlmostEqual(r["truss_end_forces_local"][0][0], 0.0, places=10)
        self.assertAlmostEqual(r["truss_end_forces_local"][0][3], 0.0, places=10)
        self.assertNotIn(1, r["reactions"])  # zero reactions are omitted from the result mapping

    def test_invalid_truss_initial_deformation_records_are_rejected(self):
        nodes = {0:(0.0,0.0), 1:(2.0,0.0)}
        base = (nodes, [], {0:(True,True,True), 1:(True,True,True)}, {})
        invalid_records = [
            {"member_type":"truss", "element":1, "axial_strain":0.001},
            {"member_type":"frame", "element":0, "axial_strain":0.001},
            {"member_type":"truss", "element":0, "axial_strain":float("inf")},
            {"member_type":"truss", "element":0, "axial_strain":True},
            {"member_type":"truss", "element":0, "axial_strain":0.001, "curvature":0.0},
        ]
        for record in invalid_records:
            with self.subTest(record=record):
                with self.assertRaises(StructuralError):
                    analyze(*base, truss_elements=[(0,1,1000.0,1.0)],
                            initial_deformations=[record])
        with self.assertRaises(StructuralError):
            analyze(*base, truss_elements=[(0,1,1000.0,1.0)],
                    initial_deformations=[
                        {"member_type":"truss","element":0,"axial_strain":0.001},
                        {"member_type":"truss","element":0,"axial_strain":0.002}
                    ])
    def test_frame_free_axial_strain_and_curvature(self):
        E, A, I, length = 200000.0, 0.01, 8e-6, 4.0
        epsilon_0, curvature_0 = 1.2e-4, 8e-4
        r = analyze(
            {0:(0.0,0.0), 1:(length,0.0)},
            [(0,1,E,A,I)],
            {0:(True,True,True)}, {},
            initial_deformations=[{
                "member_type":"frame", "element":0,
                "axial_strain":epsilon_0, "curvature":curvature_0
            }]
        )
        ux, uy, rz = r["displacements"][1]
        self.assertAlmostEqual(ux, epsilon_0*length, places=12)
        self.assertAlmostEqual(uy, curvature_0*length**2/2.0, places=12)
        self.assertAlmostEqual(rz, curvature_0*length, places=12)
        for force in r["element_end_forces_local"][0]:
            self.assertAlmostEqual(force, 0.0, places=9)

    def test_frame_fully_restrained_initial_strain_and_curvature(self):
        E, A, I, length = 200000.0, 0.01, 8e-6, 4.0
        epsilon_0, curvature_0 = 1.2e-4, 8e-4
        ea = E*A*epsilon_0
        ei = E*I*curvature_0
        r = analyze(
            {0:(0.0,0.0), 1:(length,0.0)},
            [(0,1,E,A,I)],
            {0:(True,True,True), 1:(True,True,True)}, {},
            initial_deformations=[{
                "member_type":"frame", "element":0,
                "axial_strain":epsilon_0, "curvature":curvature_0
            }]
        )
        expected = (ea, 0.0, ei, -ea, 0.0, -ei)
        for actual, target in zip(r["element_end_forces_local"][0], expected):
            self.assertAlmostEqual(actual, target, places=10)
        self.assertAlmostEqual(r["reactions"][0][0], ea, places=10)
        self.assertAlmostEqual(r["reactions"][0][2], ei, places=10)
        self.assertAlmostEqual(r["reactions"][1][0], -ea, places=10)
        self.assertAlmostEqual(r["reactions"][1][2], -ei, places=10)

    def test_inclined_frame_initial_deformation_transforms_to_global(self):
        E, A, I, length = 200000.0, 0.01, 8e-6, 5.0
        epsilon_0, curvature_0 = 1.2e-4, 8e-4
        c, s = 0.6, 0.8
        local_u = epsilon_0*length
        local_v = curvature_0*length**2/2.0
        r = analyze(
            {0:(0.0,0.0), 1:(3.0,4.0)},
            [(0,1,E,A,I)],
            {0:(True,True,True)}, {},
            initial_deformations=[{
                "member_type":"frame", "element":0,
                "axial_strain":epsilon_0, "curvature":curvature_0
            }]
        )
        ux, uy, rz = r["displacements"][1]
        self.assertAlmostEqual(ux, c*local_u-s*local_v, places=12)
        self.assertAlmostEqual(uy, s*local_u+c*local_v, places=12)
        self.assertAlmostEqual(rz, curvature_0*length, places=12)
        for force in r["element_end_forces_local"][0]:
            self.assertAlmostEqual(force, 0.0, places=9)

    def test_frame_initial_deformation_with_end_release_recovers_zero_moment(self):
        E, A, I, length = 200000.0, 0.01, 8e-6, 4.0
        curvature_0 = 8e-4
        r = analyze(
            {0:(0.0,0.0), 1:(length,0.0)},
            [(0,1,E,A,I)],
            {0:(True,True,True)}, {},
            releases={0:(False,True)},
            initial_deformations=[{
                "member_type":"frame", "element":0,
                "curvature":curvature_0
            }]
        )
        forces = r["element_end_forces_local"][0]
        self.assertAlmostEqual(forces[5], 0.0, places=10)
        for force in forces[:5]:
            self.assertAlmostEqual(force, 0.0, places=9)

    def test_invalid_frame_initial_deformation_records_are_rejected(self):
        nodes = {0:(0.0,0.0), 1:(2.0,0.0)}
        elements = [(0,1,1000.0,1.0,0.1)]
        base = (nodes, elements, {0:(True,True,True), 1:(True,True,True)}, {})
        invalid_records = [
            {"member_type":"frame", "element":1, "axial_strain":0.001},
            {"member_type":"frame", "element":0, "axial_strain":float("nan")},
            {"member_type":"frame", "element":0, "curvature":float("inf")},
            {"member_type":"frame", "element":0, "axial_strain":True},
            {"member_type":"other", "element":0, "axial_strain":0.001},
        ]
        for record in invalid_records:
            with self.subTest(record=record):
                with self.assertRaises(StructuralError):
                    analyze(*base, initial_deformations=[record])
        with self.assertRaises(StructuralError):
            analyze(*base, initial_deformations=[
                {"member_type":"frame","element":0,"axial_strain":0.001},
                {"member_type":"frame","element":0,"curvature":0.001}
            ])
        with self.assertRaises(StructuralError):
            analyze(
                nodes, [(0,1,1000.0,1.0,0.1,False)],
                {0:(True,True,True),1:(True,True,True)}, {},
                initial_deformations=[{
                    "member_type":"frame","element":0,"axial_strain":0.001
                }]
            )


    def test_prescribed_translation_for_fully_restrained_truss(self):
        r = analyze(
            {0:(0.0,0.0), 1:(2.0,0.0)}, [],
            {0:(True,True,True), 1:(True,True,True)}, {},
            truss_elements=[(0,1,1000.0,1.0)],
            prescribed_displacements=[{"node":1,"dof":"ux","value":0.01}]
        )
        self.assertAlmostEqual(r["displacements"][1][0], 0.01, places=12)
        self.assertAlmostEqual(r["truss_end_forces_local"][0][0], -5.0, places=10)
        self.assertAlmostEqual(r["truss_end_forces_local"][0][3], 5.0, places=10)
        self.assertAlmostEqual(r["reactions"][0][0], -5.0, places=10)
        self.assertAlmostEqual(r["reactions"][1][0], 5.0, places=10)

    def test_prescribed_translation_over_two_frame_members(self):
        nodes = {0:(0.0,0.0), 1:(2.0,0.0), 2:(4.0,0.0)}
        elements = [
            (0,1,1000.0,2.0,0.1),
            (1,2,1000.0,2.0,0.1)
        ]
        r = analyze(
            nodes, elements,
            {0:(True,True,True), 1:(False,True,True), 2:(True,True,True)},
            {},
            prescribed_displacements=[
                {"node":0,"dof":"ux","value":0.0},
                {"node":2,"dof":"ux","value":0.02}
            ]
        )
        self.assertAlmostEqual(r["displacements"][1][0], 0.01, places=12)
        self.assertAlmostEqual(r["reactions"][0][0], -10.0, places=9)
        self.assertAlmostEqual(r["reactions"][2][0], 10.0, places=9)
        for end_forces in r["element_end_forces_local"]:
            self.assertAlmostEqual(end_forces[0], -10.0, places=9)
            self.assertAlmostEqual(end_forces[3], 10.0, places=9)

    def test_prescribed_rotation_for_fully_restrained_frame(self):
        r = analyze(
            {0:(0.0,0.0), 1:(2.0,0.0)},
            [(0,1,1000.0,1.0,0.2)],
            {0:(True,True,True), 1:(True,True,True)}, {},
            prescribed_displacements=[{"node":1,"dof":"rz","value":0.001}]
        )
        self.assertAlmostEqual(r["displacements"][1][2], 0.001, places=12)
        self.assertAlmostEqual(r["reactions"][0][2], 0.2, places=10)
        self.assertAlmostEqual(r["reactions"][1][2], 0.4, places=10)
        self.assertAlmostEqual(r["element_end_forces_local"][0][2], 0.2, places=10)
        self.assertAlmostEqual(r["element_end_forces_local"][0][5], 0.4, places=10)

    def test_prescribed_root_translation_propagates_through_rigid_link(self):
        r = analyze(
            {0:(0.0,0.0), 1:(0.0,1.0)}, [], 
            {0:(True,True,True)}, {},
            rigid_links=[{"master":0,"slave":1}],
            prescribed_displacements=[{"node":0,"dof":"ux","value":0.005}]
        )
        self.assertAlmostEqual(r["displacements"][0][0], 0.005, places=12)
        self.assertAlmostEqual(r["displacements"][1][0], 0.005, places=12)
        self.assertAlmostEqual(r["displacements"][1][1], 0.0, places=12)

    def test_prescribed_displacement_on_rigid_link_slave_is_rejected(self):
        with self.assertRaises(StructuralError):
            analyze(
                {0:(0.0,0.0), 1:(0.0,1.0)}, [],
                {0:(True,True,True)}, {},
                rigid_links=[{"master":0,"slave":1}],
                prescribed_displacements=[{"node":1,"dof":"ux","value":0.005}]
            )

    def test_invalid_prescribed_displacements_are_rejected(self):
        nodes = {0:(0.0,0.0), 1:(2.0,0.0)}
        elements = [(0,1,1000.0,1.0,0.1)]
        restraints = {
            0:(True,True,True),
            1:(False,True,True)
        }
        invalid_records = [
            {"node":9,"dof":"ux","value":0.1},
            {"node":0,"dof":"bad","value":0.1},
            {"node":1,"dof":"ux","value":0.1},
            {"node":0,"dof":"ux","value":float("nan")},
            {"node":0,"dof":"ux","value":float("inf")},
            {"node":0,"dof":"ux","value":True},
            {"node":0,"dof":"ux"},
        ]
        for record in invalid_records:
            with self.subTest(record=record):
                with self.assertRaises(StructuralError):
                    analyze(nodes, elements, restraints, {},
                            prescribed_displacements=[record])
        with self.assertRaises(StructuralError):
            analyze(
                nodes, elements, restraints, {},
                prescribed_displacements=[
                    {"node":0,"dof":"ux","value":0.1},
                    {"node":0,"dof":"ux","value":0.2}
                ]
            )
        with self.assertRaises(StructuralError):
            analyze(nodes, elements, restraints, {},
                    prescribed_displacements={"node":0,"dof":"ux","value":0.1})

    def test_frame_initial_strain_transfers_through_rigid_links_and_spring(self):
        E, A, I, length = 2000.0, 1.0, 0.2, 4.0
        epsilon_0, spring_k = 0.001, 100.0
        r = analyze(
            {
                0:(0.0,0.0), 1:(0.0,1.0),
                2:(length,0.0), 3:(length,1.0)
            },
            [(1,3,E,A,I)],
            {0:(True,True,True), 2:(True,True,False)}, {},
            springs=[{"node":3,"type":"rotational","k":spring_k}],
            rigid_links=[
                {"master":0,"slave":1},
                {"master":2,"slave":3}
            ],
            initial_deformations=[{
                "member_type":"frame","element":0,
                "axial_strain":epsilon_0
            }]
        )
        theta = -E*A*epsilon_0 / (E*A/length + 4.0*E*I/length + spring_k)
        self.assertAlmostEqual(r["displacements"][2][2], theta, places=12)
        self.assertAlmostEqual(r["displacements"][3][0], -theta, places=12)
        self.assertAlmostEqual(r["spring_forces"][0]["moment"], -spring_k*theta, places=10)
        self.assertAlmostEqual(r["reactions"][0][0], 1.0, places=9)
        self.assertAlmostEqual(r["reactions"][0][1], -0.3, places=9)
        self.assertAlmostEqual(r["reactions"][0][2], -1.4, places=9)
        self.assertAlmostEqual(r["reactions"][2][0], -1.0, places=9)
        self.assertAlmostEqual(r["reactions"][2][1], 0.3, places=9)
        self.assertAlmostEqual(r["reactions"][0][0] + r["reactions"][2][0], 0.0, places=10)
        self.assertAlmostEqual(r["reactions"][0][1] + r["reactions"][2][1], 0.0, places=10)
        total_moment = (
            r["reactions"][0][2] + r["reactions"][2].__getitem__(2)
            + length*r["reactions"][2][1] + r["spring_forces"][0]["moment"]
        )
        self.assertAlmostEqual(total_moment, 0.0, places=9)

    def test_temperature_initial_deformation_adapter_and_solver_integration(self):
        records = temperature_initial_deformations([
            {
                "member_type":"frame","element":0,
                "alpha":1.2e-5,"delta_T_mean":20.0,"gradient_y":50.0
            },
            {
                "member_type":"truss","element":0,
                "alpha":1.0e-5,"delta_T_mean":-10.0
            }
        ])
        self.assertAlmostEqual(records[0]["axial_strain"], 2.4e-4, places=15)
        self.assertAlmostEqual(records[0]["curvature"], -6.0e-4, places=15)
        self.assertAlmostEqual(records[1]["axial_strain"], -1.0e-4, places=15)
        self.assertNotIn("curvature", records[1])

        r = analyze(
            {0:(0.0,0.0), 1:(4.0,0.0)},
            [(0,1,200000.0,0.01,8e-6)],
            {0:(True,True,True)}, {}, 
            initial_deformations=records[:1]
        )
        self.assertAlmostEqual(r["displacements"][1][0], 2.4e-4*4.0, places=12)
        self.assertAlmostEqual(r["displacements"][1][1], -6.0e-4*4.0**2/2.0, places=12)
        for force in r["element_end_forces_local"][0]:
            self.assertAlmostEqual(force, 0.0, places=8)

    def test_temperature_adapter_rejects_invalid_records_and_truss_gradient(self):
        invalid_records = [
            [{"member_type":"other","element":0,"alpha":1e-5,"delta_T_mean":10.0}],
            [{"member_type":"frame","element":-1,"alpha":1e-5,"delta_T_mean":10.0}],
            [{"member_type":"frame","element":0,"alpha":True,"delta_T_mean":10.0}],
            [{"member_type":"frame","element":0,"alpha":1e-5,"delta_T_mean":float("nan")}],
            [{"member_type":"truss","element":0,"alpha":1e-5,"delta_T_mean":10.0,"gradient_y":2.0}],
            [{"member_type":"frame","element":0,"alpha":1e-5}],
        ]
        for records in invalid_records:
            with self.subTest(records=records):
                with self.assertRaises(StructuralError):
                    temperature_initial_deformations(records)
        with self.assertRaises(StructuralError):
            temperature_initial_deformations(None)
        with self.assertRaises(StructuralError):
            temperature_initial_deformations([None])




    def test_dependent_axial_constraints_flag_nonunique_member_forces(self):
        nodes = {0:(0.0,0.0), 1:(4.0,0.0)}
        elements = [
            (0,1,2000.0,3.0,2.0,False),
            (0,1,2000.0,3.0,2.0,False),
        ]
        result = analyze(
            nodes, elements,
            {0:(True,True,True), 1:(False,True,True)},
            {1:(10.0,0.0,0.0)}
        )
        self.assertEqual(result["axial_force_indeterminate"], [0, 1])
        self.assertAlmostEqual(result["displacements"][1][0], 0.0, places=12)
        # The selected independent multiplier is only one valid force split.
        self.assertAlmostEqual(result["element_end_forces_local"][0][3], 10.0, places=9)
        self.assertAlmostEqual(result["element_end_forces_local"][1][3], 0.0, places=9)

    def test_independent_axial_constraints_remain_solvable(self):
        nodes = {0:(0.0,0.0), 1:(4.0,0.0), 2:(0.0,3.0)}
        elements = [
            (0,1,2000.0,3.0,2.0,False),
            (0,2,2000.0,3.0,2.0,False),
        ]
        result = analyze(
            nodes, elements,
            {
                0:(True,True,True),
                1:(False,True,True),
                2:(True,False,True),
            },
            {1:(10.0,0.0,0.0), 2:(0.0,20.0,0.0)}
        )
        self.assertAlmostEqual(result["displacements"][1][0], 0.0, places=12)
        self.assertAlmostEqual(result["displacements"][2][1], 0.0, places=12)
        self.assertAlmostEqual(result["element_end_forces_local"][0][3], 10.0, places=9)
        self.assertAlmostEqual(result["element_end_forces_local"][1][3], 20.0, places=9)


    def test_inextensible_frame_with_uniform_axial_member_load(self):
        length, q = 4.0, 100.0
        result = analyze(
            {0:(0.0,0.0), 1:(length,0.0)},
            [(0,1,2000.0,3.0,2.0,False)],
            {0:(True,True,True), 1:(False,True,True)},
            {},
            member_loads=[{"element":0,"type":"uniform_local","qx":q}]
        )
        self.assertAlmostEqual(result["displacements"][1][0], 0.0, places=12)
        self.assertAlmostEqual(result["reactions"][0][0], -q*length, places=9)
        self.assertAlmostEqual(result["element_end_forces_local"][0][0], -q*length, places=9)
        self.assertAlmostEqual(result["element_end_forces_local"][0][3], 0.0, places=9)

    def test_inextensible_frame_with_point_axial_member_load(self):
        length, load, location = 4.0, 100.0, 1.5
        result = analyze(
            {0:(0.0,0.0), 1:(length,0.0)},
            [(0,1,2000.0,3.0,2.0,False)],
            {0:(True,True,True), 1:(False,True,True)},
            {},
            member_loads=[{"element":0,"type":"point_local",
                           "x":location,"px":load}]
        )
        self.assertAlmostEqual(result["displacements"][1][0], 0.0, places=12)
        self.assertAlmostEqual(result["reactions"][0][0], -load, places=9)
        self.assertAlmostEqual(result["element_end_forces_local"][0][0], -load, places=9)
        self.assertAlmostEqual(result["element_end_forces_local"][0][3], 0.0, places=9)

    def test_inextensible_frame_with_linear_axial_member_load(self):
        length, q0, q1 = 4.0, 20.0, 60.0
        resultant = length * (q0 + q1) / 2.0
        result = analyze(
            {0:(0.0,0.0), 1:(length,0.0)},
            [(0,1,2000.0,3.0,2.0,False)],
            {0:(True,True,True), 1:(False,True,True)},
            {},
            member_loads=[{"element":0,"type":"linear_local",
                           "qx0":q0,"qx1":q1}]
        )
        self.assertAlmostEqual(result["displacements"][1][0], 0.0, places=12)
        self.assertAlmostEqual(result["reactions"][0][0], -resultant, places=9)
        self.assertAlmostEqual(result["element_end_forces_local"][0][0], -resultant, places=9)
        self.assertAlmostEqual(result["element_end_forces_local"][0][3], 0.0, places=9)

    def test_inconsistent_fully_fixed_axial_constraint_is_rejected(self):
        with self.assertRaisesRegex(StructuralError, "axial constraint conflict"):
            analyze(
                {0:(0.0,0.0), 1:(4.0,0.0)},
                [(0,1,2000.0,3.0,2.0,False)],
                {0:(True,True,True), 1:(True,True,True)},
                {},
                prescribed_displacements=[{"node":1,"dof":"ux","value":0.01}]
            )

    def test_fully_fixed_inextensible_member_flags_ambiguous_axial_force(self):
        result = analyze(
            {0:(0.0,0.0), 1:(4.0,0.0)},
            [(0,1,2000.0,3.0,2.0,False)],
            {0:(True,True,True), 1:(True,True,True)},
            {}
        )
        self.assertEqual(result["axial_force_indeterminate"], [0])


    def test_inextensible_frame_with_thermal_gradient_and_zero_mean_temperature(self):
        E, A, I, length = 200000.0, 0.01, 8e-6, 4.0
        alpha, gradient = 1.2e-5, 50.0
        curvature = -alpha * gradient
        initial = temperature_initial_deformations([{
            "member_type":"frame", "element":0,
            "alpha":alpha, "delta_T_mean":0.0, "gradient_y":gradient
        }])
        result = analyze(
            {0:(0.0,0.0), 1:(length,0.0)},
            [(0,1,E,A,I,False)],
            {0:(True,True,True)}, {},
            initial_deformations=initial
        )
        ux, uy, rz = result["displacements"][1]
        self.assertAlmostEqual(ux, 0.0, places=12)
        self.assertAlmostEqual(uy, curvature*length**2/2.0, places=12)
        self.assertAlmostEqual(rz, curvature*length, places=12)
        for force in result["element_end_forces_local"][0]:
            self.assertAlmostEqual(force, 0.0, places=8)

    def test_inextensible_frame_rejects_nonzero_uniform_thermal_strain(self):
        initial = temperature_initial_deformations([{
            "member_type":"frame", "element":0,
            "alpha":1.2e-5, "delta_T_mean":20.0
        }])
        with self.assertRaises(StructuralError):
            analyze(
                {0:(0.0,0.0), 1:(4.0,0.0)},
                [(0,1,200000.0,0.01,8e-6,False)],
                {0:(True,True,True)}, {},
                initial_deformations=initial
            )

    def test_inextensible_frame_with_transverse_grounded_spring(self):
        E, A, I, length, load, spring_k = 2000.0, 3.0, 2.0, 4.0, -10.0, 25.0
        result = analyze(
            {0:(0.0,0.0), 1:(length,0.0)},
            [(0,1,E,A,I,False)],
            {0:(True,True,True)}, {1:(0.0,load,0.0)},
            springs=[{"node":1,"type":"translational",
                      "k":spring_k,"angle_rad":math.pi/2.0}]
        )
        ux, uy, rz = result["displacements"][1]
        spring = result["spring_forces"][0]
        self.assertAlmostEqual(ux, 0.0, places=12)
        self.assertAlmostEqual(spring["fy"], -spring_k*uy, places=10)
        self.assertAlmostEqual(result["reactions"][0][1] + load + spring["fy"], 0.0, places=9)
        self.assertAlmostEqual(result["reactions"][0][2] + length*(load+spring["fy"]), 0.0, places=9)

    def test_inextensible_frame_in_series_with_truss_axial_load_path(self):
        E, A, I, length, load = 1000.0, 2.0, 3.0, 2.0, 100.0
        result = analyze(
            {0:(0.0,0.0), 1:(length,0.0), 2:(2.0*length,0.0)},
            [(0,1,E,A,I,False)],
            {0:(True,True,True), 1:(False,True,True), 2:(False,True,True)},
            {2:(load,0.0,0.0)},
            truss_elements=[(1,2,E,A)]
        )
        self.assertAlmostEqual(result["displacements"][1][0], 0.0, places=12)
        self.assertAlmostEqual(result["displacements"][2][0], load*length/(E*A), places=12)
        truss = result["truss_end_forces_local"][0]
        self.assertAlmostEqual(truss[0], -load, places=9)
        self.assertAlmostEqual(truss[3], load, places=9)
        frame = result["element_end_forces_local"][0]
        self.assertAlmostEqual(frame[0], -load, places=9)
        self.assertAlmostEqual(frame[3], load, places=9)
        self.assertAlmostEqual(result["reactions"][0][0], -load, places=9)


    def test_nearly_dependent_axial_constraints_are_flagged_without_unstable_kkt(self):
        epsilon = 1e-12
        q, forces, constraint_force, indeterminate = _solve_with_axial_constraints(
            [[1.0,0.0],[0.0,1.0]], [0.0,1.0], [0,1], [], [0.0,0.0],
            [(0,[1.0,0.0],1.0,0.0),(1,[1.0,epsilon],1.0,epsilon)]
        )
        self.assertAlmostEqual(q[0], 0.0, places=12)
        self.assertAlmostEqual(q[1], 1.0, places=12)
        self.assertEqual(forces, {0:0.0})
        self.assertEqual(indeterminate, [0,1])
        self.assertLessEqual(abs(q[0] + epsilon*q[1]), 1.1e-12)

    def test_nearly_dependent_incompatible_axial_constraints_are_rejected(self):
        with self.assertRaisesRegex(StructuralError, "axial constraint conflict"):
            _solve_with_axial_constraints(
                [[1.0]], [0.0,0.0], [1], [0], [1e-6,0.0],
                [(0,[0.0,1.0],1.0,0.0),(1,[1.0,1.0],1.0,1e-12)]
            )


class RestrictedBuiltinCompatibilityTests(unittest.TestCase):
    def test_core_runs_without_builtin_enumerate(self):
        source_path = os.path.join(
            os.path.dirname(__file__), "..", "calculator", "fx_cg50", "T02CORE.py"
        )
        with open(source_path, "r") as source_file:
            source = source_file.read()
        restricted_builtins = dict(vars(builtins))
        restricted_builtins.pop("enumerate", None)
        namespace = {
            "__builtins__": restricted_builtins,
            "__name__": "T02CORE_RESTRICTED_BUILTINS"
        }
        exec(compile(source, source_path, "exec"), namespace)
        analyze_restricted = namespace["analyze"]
        E, I, A, L, P = 200e9, 8e-6, 0.02, 3.0, -1200.0
        result = analyze_restricted(
            {0:(0.0,0.0), 1:(L,0.0)},
            [(0,1,E,A,I)],
            {0:(True,True,True)},
            {1:(0.0,P,0.0)}
        )
        self.assertAlmostEqual(result["displacements"][1][1], -0.00675, places=10)
        self.assertAlmostEqual(result["displacements"][1][2], -0.003375, places=10)



if __name__ == '__main__':
    unittest.main()


class FxCG50SmokeTests(unittest.TestCase):
    def test_fx_cg50_cantilever_closed_form(self):
        E, I, A, L, P = 200e9, 8e-6, 0.02, 3.0, -1200.0
        r = analyze({0:(0.0,0.0), 1:(L,0.0)}, [(0,1,E,A,I)],
                    {0:(True,True,True)}, {1:(0.0,P,0.0)})
        self.assertAlmostEqual(r["displacements"][1][1], -0.00675, places=10)
        self.assertAlmostEqual(r["displacements"][1][2], -0.003375, places=10)

    def test_fx_cg50_simply_supported_uniform_load(self):
        E, I, A, q = 200e9, 8e-6, 0.02, -1000.0
        L = 2.0
        nodes = {0:(0.0,0.0), 1:(L,0.0), 2:(2.0*L,0.0)}
        elements = [(0,1,E,A,I), (1,2,E,A,I)]
        restraints = {0:(True,True,False), 2:(False,True,False)}
        member_loads = [
            {"element":0,"type":"uniform_local","qy":q},
            {"element":1,"type":"uniform_local","qy":q}
        ]
        r = analyze(nodes,elements,restraints,{},member_loads=member_loads)
        self.assertAlmostEqual(r["displacements"][1][1], -0.0020833333333333333, places=9)
        self.assertAlmostEqual(r["reactions"][0][1], 2000.0, places=7)
        self.assertAlmostEqual(r["reactions"][2][1], 2000.0, places=7)

    def test_fx_cg50_two_span_continuous_beam_uniform_load(self):
        E, I, A, q, L = 200e9, 8e-6, 0.02, -1000.0, 4.0
        nodes = {0:(0.0,0.0), 1:(L,0.0), 2:(2.0*L,0.0)}
        elements = [(0,1,E,A,I), (1,2,E,A,I)]
        restraints = {0:(True,True,False), 1:(False,True,False), 2:(False,True,False)}
        member_loads = [
            {"element":0,"type":"uniform_local","qy":q},
            {"element":1,"type":"uniform_local","qy":q}
        ]
        r = analyze(nodes,elements,restraints,{},member_loads=member_loads)
        self.assertAlmostEqual(r["reactions"][0][1], 1500.0, places=7)
        self.assertAlmostEqual(r["reactions"][1][1], 5000.0, places=7)
        self.assertAlmostEqual(r["reactions"][2][1], 1500.0, places=7)
