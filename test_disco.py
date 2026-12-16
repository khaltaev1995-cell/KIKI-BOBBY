import json
import unittest
from pathlib import Path

import numpy as np

from kb_render import FPS, renderers, verify

class Disco(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.story=json.loads(Path('MallDisco.json').read_text(encoding='utf8'))

    def test_cues(self):
        s=self.story
        times=[s[k] for k in ['intro','lights_out','drop','freeze','restart','lights_on','duration']]
        self.assertEqual(times,sorted(times))
        self.assertAlmostEqual(s['restart']-s['drop'],16*s['beat'],delta=1/FPS)
        self.assertEqual(round(s['duration']*FPS),576)
        for t,_,_ in s['calls']:
            self.assertLess(t,s['duration'])

    def test_blackout_freeze_and_reprise(self):
        draw,_,_=renderers(self.story,180)
        def frame(t):
            picture=draw(t)
            self.assertEqual((picture.get_width(),picture.get_height()),(180,320))
            return np.array(picture.get_data(),dtype='uint8').reshape(320,180,4)[:,:,:3].copy()
        self.assertLess(frame(8.32).mean(),.36*frame(9.3).mean())
        self.assertTrue(np.array_equal(frame(15.35),frame(15.66)))
        self.assertFalse(np.array_equal(frame(15.66),frame(15.99)))
        self.assertFalse(np.array_equal(frame(7.75),frame(22.8)))
        for at in self.story['frames']:
            self.assertLess(at,self.story['duration'])
            frame(at)
        if Path('MallDisco.mp4').exists():verify('MallDisco.mp4',1080,576)
