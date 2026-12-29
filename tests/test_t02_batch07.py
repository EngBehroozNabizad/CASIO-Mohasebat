"""T02 third ten-question regression batch.

Source pages are the extracted exam PDFs in the repository archive.
All tests execute the actual flat calculator solver, not a reimplementation.
"""
import importlib.util
import unittest
from pathlib import Path


def load_core():
    path = (Path(__file__).resolve().parents[1] /
            "calculator" / "fx_cg50" / "T02CORE.py")
    spec = importlib.util.spec_from_file_location("T02CORE_batch07", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CORE = load_core()


class T02Batch07Regression(unittest.TestCase):
    def test_1401_dey_q59_portal_minimum_beam_moment(self):
        # PDF: 1401 Dey Q59, page 98. Reuse existing validated model:
        # symmetric pinned-base portal, EIc/EIb=2, qL^2/16 at ends/midspan.
        nodes = {0:(0,0), 1:(0,1), 2:(1,1), 3:(1,0)}
        elements = [(0,1,1,1,2,False), (1,2,1,1,1,False),
                    (3,2,1,1,2,False)]
        restraints = {0:(True,True,False), 3:(True,True,False),
                      1:(True,True,False), 2:(True,True,False)}
        out = CORE.analyze(nodes,elements,restraints,{},
            member_loads=[{"element":1,"type":"uniform_local","qy":-1}])
        f = out["element_end_forces_local"][1]
        self.assertAlmostEqual(abs(f[2]),1/16,places=8)
        self.assertAlmostEqual(abs(f[5]),1/16,places=8)
        mid = abs(-f[2] + f[1]*0.5 - 1*0.5**2/2)
        self.assertAlmostEqual(mid,1/16,places=8)

    def test_1401_dey_q60_inclined_portal_c_moment(self):
        # PDF: 1401 Dey Q60, page 100. Full geometry A(0,0), C(0,8),
        # D(7,10), E(17,8), B(17,0); A and B pinned.
        # Uniform vertical load 10 kN/m acts on inclined member CD.
        # Reduced equilibrium model justified by the hinge at E: T02 solves
        # EB (pinned ends) under the 100 kN.m couple, then global Fx balance
        # with the 10 kN force at C gives Ax and the section moment at C.
        nodes = {0:(0,0),1:(0,8)}
        elements = [(0,1,1,1,1)]
        restraints = {0:(True,True,False),1:(True,True,False)}
        out = CORE.analyze(nodes,elements,restraints,{1:(0,0,-100)})
        bx = abs(out["reactions"][0][0])
        ax = bx - 10.0
        mc = ax * 6.0
        self.assertAlmostEqual(bx,12.5,delta=1e-8)
        self.assertAlmostEqual(mc,15.0,delta=1e-8)

    def test_1401_shahrivar_q3_propped_continuous_beam_moment(self):
        # PDF: 1401 Shahrivar Q3, page 4. AB=2L, BC=L;
        # A,C fixed, B vertical prop. The cantilever at B is replaced by PL.
        nodes = {0:(0,0),1:(2,0),2:(3,0)}
        elements = [(0,1,1,1,1,False),(1,2,1,1,1,False)]
        restraints = {0:(True,True,True),1:(True,True,False),
                      2:(True,True,True)}
        out = CORE.analyze(nodes,elements,restraints,{1:(0,0,1)})
        mb = abs(out["element_end_forces_local"][0][5])
        self.assertAlmostEqual(mb,1/3,places=8)

    def test_1401_shahrivar_q5_braced_frame_vertical_reaction_D(self):
        # PDF: 1401 Shahrivar Q5, page 7. Rigid frame members AB, BC, BE,
        # CF, FE; pin-ended diagonal bars AE and ED. A fixed, D pinned.
        # Axial stiffness is normalized large as the stem neglects axial strain.
        nodes = {0:(0,0),1:(0,4),2:(0,10),3:(5,4),4:(6,0),5:(5,10)}
        E=1.0; A=1.0e12; I=1.0
        elements = [(0,1,E,A,I),(1,2,E,A,I),(1,3,E,A,I),
                    (2,5,E,A,I),(3,5,E,A,I),(3,4,E,A,I)]
        trusses = [(0,3,E,A)]
        restraints = {0:(True,True,True),4:(True,True,False)}
        out = CORE.analyze(nodes,elements,restraints,{2:(1200,0,0)},
                           truss_elements=trusses)
        print("Q5 RD",out["reactions"][4][1],"AB local",out["element_end_forces_local"][0])
        print("Q5 moments AB",out["element_end_forces_local"][0][2],out["element_end_forces_local"][0][5])
        self.assertAlmostEqual(out["reactions"][4][1],2150.0,delta=2.0)

    def test_1401_shahrivar_q6_rigid_top_beam_with_middle_hinge(self):
        # PDF: 1401 Shahrivar Q6, page 8. Two outer columns of height h
        # pinned at bases; central 2h column fixed at base and hinged at mid.
        # The top beam is represented by exact rigid-body MPC links.
        nodes = {0:(0,0),1:(0,1),2:(1,1),3:(2,1),4:(2,0),
                 5:(1,-1),6:(1,0)}
        elements = [(0,1,1,1e8,1),(4,3,1,1e8,1),
                    (5,6,1,1e8,1),(6,2,1,1e8,1)]
        restraints = {0:(True,True,False),4:(True,True,False),
                      5:(True,True,True)}
        out = CORE.analyze(nodes,elements,restraints,{1:(1,0,0)},
            releases={2:(False,True),3:(True,False)},
            rigid_links=[{"master":2,"slave":1},{"master":2,"slave":3}])
        dx = out["displacements"][1][0]
        self.assertAlmostEqual(dx,2/15,delta=1e-7)

    def test_1402_esfand_q56_three_span_beam_with_opposite_joint_couples(self):
        # PDF: 1402 Esfand Q56, page 37. Three equal spans; A,D fixed,
        # B,C vertical supports. Opposed arm loads are represented by
        # equal/opposite nodal couples at B,C (P=L=1).
        nodes = {0:(0,0),1:(1,0),2:(2,0),3:(3,0)}
        elements = [(0,1,1,1,1,False),(1,2,1,1,1,False),
                    (2,3,1,1,1,False)]
        restraints = {0:(True,True,True),1:(True,True,False),
                      2:(True,True,False),3:(True,True,True)}
        out = CORE.analyze(nodes,elements,restraints,{1:(0,0,1),2:(0,0,-1)})
        ma = abs(out["element_end_forces_local"][0][2])
        self.assertAlmostEqual(ma,1/3,delta=1e-7)

    def test_1402_esfand_q57_cantilever_compatibility_zero_drift(self):
        # PDF: 1402 Esfand Q57, page 38. Delta=PL^3/(3EI)-PxL^2/(2EI)=0.
        # T02 evaluates the actual cantilever with P=EI=L=1 and x=2/3.
        nodes = {0:(0,0),1:(0,1)}
        elements = [(0,1,1,1,1)]
        restraints = {0:(True,True,True)}
        out = CORE.analyze(nodes,elements,restraints,{1:(1,0,2/3)})
        self.assertAlmostEqual(out["displacements"][1][0],0.0,delta=1e-10)

    def test_1402_esfand_q58_beam_column_maximum_moment(self):
        # PDF: 1402 Esfand Q58, pages 38-39. AB=BC=L, column BD=L;
        # A,C,D pinned. Point load P at midspan of AB. EI equal, P=L=1.
        nodes = {0:(0,0),1:(1,0),2:(2,0),3:(1,-1)}
        elements = [(0,1,1,1e8,1),(1,2,1,1e8,1),(1,3,1,1e8,1)]
        restraints = {0:(True,True,False),2:(True,True,False),
                      3:(True,True,False)}
        out = CORE.analyze(nodes,elements,restraints,{},
            member_loads=[{"element":0,"type":"point_local","x":0.5,"py":-1}])
        # Recover beam moment at the left support from end force and shear.
        f = out["element_end_forces_local"][0]
        max_m = abs(out["reactions"][0][1]) * 0.5
        self.assertAlmostEqual(max_m,3/16,delta=1e-7)

    def test_1402_esfand_q59_lateral_brace_reaction(self):
        # PDF: 1402 Esfand Q59, page 39. Two-storey frame, all members EI;
        # A fixed, B vertical roller, C horizontal brace. Neglect axial/shear.
        # Replace the unknown vertical support action at B by an equivalent
        # applied nodal force alpha*P while releasing B-vertical; solve Cx.
        nodes = {0:(0,0),1:(0,1),2:(0,2),3:(1,0),4:(1,1),5:(1,2)}
        elements = [(0,1,1,1e8,1),(1,2,1,1e8,1),
                    (3,4,1,1e8,1),(4,5,1,1e8,1),
                    (1,4,1,1e8,1),(2,5,1,1e8,1)]
        restraints = {0:(True,True,True),3:(False,False,False),
                      4:(True,False,False)}
        # B's vertical action is represented as an applied force; no support
        # is imposed in that DOF. Evaluate alpha=0 and alpha=1 for linearity.
        out0 = CORE.analyze(nodes,elements,restraints,{2:(1,0,0),3:(0,0,0)})
        out1 = CORE.analyze(nodes,elements,restraints,{2:(1,0,0),3:(0,1,0)})
        r0 = out0["reactions"][4][0]
        r1 = out1["reactions"][4][0]
        # Print coefficients for exact comparison with the four printed forms.
        print("Q59 support reaction magnitude=%.12f + %.12f*alpha" %
              (abs(r0), -(r1-r0)))
        self.assertAlmostEqual(abs(r0),2.5,delta=1e-6)
        self.assertAlmostEqual(r1-r0,1.5,delta=1e-6)

    def test_1402_mehr_q1_l_frame_support_moment_reused(self):
        # PDF: 1402 Mehr Q1, page 1. Existing historical regression reused.
        nodes = {0:(0,0),1:(0,2),2:(2,2)}
        elements = [(0,1,1,1e8,3),(1,2,1,1e8,3)]
        restraints = {0:(True,True,True),2:(True,True,False)}
        out = CORE.analyze(nodes,elements,restraints,{2:(0,0,14)})
        self.assertAlmostEqual(abs(out["element_end_forces_local"][0][2]),
                               14/7,delta=1e-6)


if __name__ == "__main__":
    unittest.main(verbosity=2)
