import math
import unittest
from rig import FACES, joint, stride, wall, rebound, squash

class Controls(unittest.TestCase):
    def test_faces(self):
        self.assertEqual(len(set(FACES.values())),30)

    def test_leg(self):
        knee=joint((0,0),(6,0),5,1)
        for end in [(0,0),(6,0)]:
            self.assertAlmostEqual(math.dist(end,knee),5)
        self.assertEqual(stride(.5,-1,1),stride(0,1,1))

    def test_hit(self):
        self.assertEqual(wall(2,0,10,20),(20,0))
        self.assertLess(wall(3,0,10,20)[0],20)
        self.assertEqual(rebound(8,90),0)
        for i in range(120):
            w,h=squash(i/24)
            self.assertAlmostEqual(w*h,1)
            self.assertGreaterEqual(rebound(i/24,90),0)
