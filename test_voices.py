import unittest
import numpy as np
from scooter.timing import LINES
from voices import R, voice, mix_scene, take

class Voices(unittest.TestCase):
    def test_duration_edges_and_levels(self):
        for key,(duration,_) in LINES.items():
            for variation in range(5):
                with self.subTest(key=key,variation=variation):
                    y=voice(key,duration,variation)
                    self.assertEqual(len(y),round(duration*R))
                    self.assertEqual((y[0],y[-1]),(0.,0.))
                    self.assertTrue(.04<np.sqrt(np.mean(y*y))<.13)
                    self.assertLess(np.max(np.abs(y)),.53)
        self.assertTrue(np.isfinite(take('quack')).all())

    def test_center_no_noise_or_echo(self):
        silent=np.zeros((15*R,2))
        dry,bed=mix_scene([(1.,'b','arf')],LINES,[],silent,silent,0)
        self.assertTrue(np.array_equal(dry[:,0],dry[:,1]))
        self.assertFalse(dry[:R].any())
        self.assertFalse(dry[R+round(R*LINES['arf'][0]):].any())
        self.assertFalse(bed.any())
