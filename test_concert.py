import json
from pathlib import Path
import unittest

import numpy as np
from kb_render import FPS,renderers,verify


class Concert(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.script=json.loads(Path("ConcertEscape.json").read_text())
        cls.draw,_,_=renderers(cls.script,180)

    def picture(self,t):
        surface=type(self).draw(t)
        return np.frombuffer(surface.get_data(),np.uint8).reshape(320,180,4)[:,:,:3].copy()

    def test_timing(self):
        s=self.script
        self.assertEqual(round(s["duration"]*FPS),590)
        self.assertAlmostEqual(s["drop"]+16*s["beat"],20.22,delta=1/FPS)
        for t in s["frames"]:
            self.assertLess(t,s["duration"])
            self.assertGreater(self.picture(t).std(),36)
        if Path("ConcertEscape.mp4").exists():
            verify("ConcertEscape.mp4",1080,590)

    def test_jacket(self):
        def lime(t):
            b,g,r=self.picture(t)[148:233,52:130].transpose(2,0,1)
            return np.count_nonzero((g>200)&(b<87)&(r>94)&(r<225))
        self.assertLess(lime(12.64),28)
        self.assertGreater(lime(13.42),670)
        self.assertGreater(lime(13.96),670)
        # The orange jacket travels to the soloist.
        def orange(t):
            b,g,r=self.picture(t)[152:263,30:150].transpose(2,0,1)
            return np.count_nonzero((r>193)&(g>51)&(g<147)&(b<81))
        self.assertGreater(orange(14.91),orange(8.34)+640)
