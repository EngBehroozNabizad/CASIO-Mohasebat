"""Batch 08 historical T02 regressions (1404 Dey / 1404 Khordad).

All models below call the flat calculator/fx_cg50/T02CORE.py solver.
Normalized units are used; answer expressions are dimensionless coefficients.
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


class T02Batch08(unittest.TestCase):
    def test_1404_khordad_q2_three_span_beam_moment_at_point_load(self):
        # Supports at x=0,1,2,3; middle span EI=2EI; P at x=1.5.
        nodes = {0:(0,0), 1:(1,0), 2:(1.5,0), 3:(2,0), 4:(3,0)}
        elements = [
            (0,1,1,1,1,False), (1,2,1,1,2,False),
            (2,3,1,1,2,False), (3,4,1,1,1,False),
        ]
        restraints = {
            0:(True,True,False), 1:(True,True,False),
            2:(True,False,False), 3:(True,True,False), 4:(True,True,False),
        }
        result = CORE.analyze(nodes,elements,restraints,{},
            member_loads=[{"element":1,"type":"point_local","x":0.5,"py":-1.0}])
        f = result["element_end_forces_local"][1]
        moment_at_load = abs(-f[2] + f[1]*0.5 - 1.0*0.5/2.0)
        self.assertAlmostEqual(moment_at_load,11.0/56.0,places=8)

    def test_1404_dey_q59_rigid_link_rotation(self):
        # AB=L/3 and CD=L/6 are cantilevers; BC=L/2 is rigid.
        # Uniform q acts on both flexible members; exact rigid link ties B-C.
        nodes = {0:(0,0), 1:(1.0/3.0,0), 2:(5.0/6.0,0), 3:(1,0)}
        elements = [
            (0,1,1,1,1,False),
            (2,3,1,1,1,False),
        ]
        restraints = {0:(True,True,True),1:(True,False,False),3:(True,True,True)}
        result = CORE.analyze(nodes,elements,restraints,{},
            member_loads=[
                {"element":0,"type":"uniform_local","qy":-1.0},
                {"element":1,"type":"uniform_local","qy":-1.0},
            ],
            rigid_links=[{"master":1,"slave":2}])
        theta = result["displacements"][1][2]
        self.assertAlmostEqual(abs(theta),1.0/120.0,delta=0.0005)

    def test_1404_dey_q58_portal_with_center_hinge(self):
        # Symmetric portal, rigid top beam represented by high-EI beam halves.
        # Center hinge is represented by released rotations at both beam ends.
        nodes = {0:(0,0),1:(0,1),2:(0.5,1),3:(1,1),4:(1,0)}
        elements = [
            (0,1,1,1,1,False),
            (1,2,1,1,1.0e9,False),
            (2,3,1,1,1.0e9,False),
            (4,3,1,1,1,False),
        ]
        restraints = {0:(True,True,True),1:(True,False,False),2:(True,False,False),3:(True,False,False),4:(True,True,True)}
        result = CORE.analyze(nodes,elements,restraints,{},
            member_loads=[
                {"element":1,"type":"uniform_local","qy":-1.0},
                {"element":2,"type":"uniform_local","qy":-1.0},
            ],
            releases={1:(False,True),2:(True,False)})
        dy = result["displacements"][2][1]
        self.assertAlmostEqual(abs(dy),1.0/64.0,delta=2.0e-4)

    def test_1404_khordad_q34_two_story_hinged_column_frame(self):
        # Two columns with mid-height hinges; rigid top beam; P at left mid joint.
        nodes = {
            0:(0,0),1:(0,1),2:(0,2),
            3:(1,0),4:(1,1),5:(1,2),
        }
        elements = [
            (0,1,1,1,1,False),(1,2,1,1,1,False),
            (3,4,1,1,1,False),(4,5,1,1,1,False),
        ]
        restraints = {
            0:(True,True,True),3:(True,True,False),
            1:(False,True,False),2:(False,True,False),
            4:(False,True,False),
        }
        result = CORE.analyze(nodes,elements,restraints,{1:(1,0,0)},
            rigid_links=[{"master":2,"slave":5}],
            releases={0:(False,True),1:(True,False),
                      2:(False,True),3:(True,False)})
        dx = result["displacements"][4][0]
        self.assertAlmostEqual(abs(dx),1.0/3.0,delta=2.0e-4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
