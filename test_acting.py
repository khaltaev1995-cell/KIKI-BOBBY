import unittest
from acting import performance, POSES, FACES

class PerformanceTest(unittest.TestCase):
    def test_poses(self):
        for beat in POSES:
            name,mood,values=performance(1,[(0,beat)])
            self.assertIn(mood,FACES)
            self.assertGreater(values[3],0)
    def test_gaze_leads(self):
        before=performance(0,[(0,'watch')])[2]
        during=performance(1.04,[(0,'watch'),(1,'shy')])[2]
        self.assertLess(during[0],before[0])
        self.assertEqual(during[2:],before[2:])
