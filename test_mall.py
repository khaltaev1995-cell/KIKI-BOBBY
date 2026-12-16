import json
from pathlib import Path
import unittest

from kb_render import FPS, renderers, verify
from scooter.timing import LINES
from voices import TAKES

class Mall(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.story=json.loads(Path('CityMall.json').read_text(encoding='utf8'))

    def test_timing(self):
        self.assertEqual(self.story['cuts'],[0,4,8])
        self.assertEqual(self.story['duration']*FPS,576)
        self.assertEqual(set(w for _,w,_ in self.story['calls']),{'k','b','s'})
        for t,w,key in self.story['calls']:
            self.assertTrue(key in TAKES or key=='howl')
            self.assertLessEqual(t+LINES[key][0],self.story['duration'])
        for cue in ('catch','bell','frames'):
            times=self.story[cue]
            self.assertEqual(times,sorted(times))
            self.assertLess(round(times[-1]*FPS),576)

    def test_three_sets_and_phone(self):
        draw,_,_=renderers(self.story,180)
        for t in self.story['frames']+[3.25,4,7.25,8,12.19,18.1,20.16,23.95]:
            with self.subTest(t=t):
                frame=draw(t)
                self.assertEqual((frame.get_width(),frame.get_height()),(180,320))
        self.assertNotEqual(bytes(draw(10).get_data()),bytes(draw(18.5).get_data()))
        if Path('CityMall.mp4').is_file():verify('CityMall.mp4',1080,576)

