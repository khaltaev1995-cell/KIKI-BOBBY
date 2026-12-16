import json
import unittest
from pathlib import Path

from kb_render import FPS,renderers,verify
from scooter.timing import LINES
from voices import TAKES


class Uzbekistan(unittest.TestCase):
    def test_shots(self):
        for name in ('UzbekTea','TashkentCity'):
            story=json.loads(Path(name+'.json').read_text(encoding='utf8'))
            frame,_,_=renderers(story,180)
            count=round(story['duration']*FPS)
            self.assertEqual(count,540)
            for t,who,key in story['calls']:
                self.assertIn(who,('k','b'))
                self.assertLessEqual(t+LINES[key][0],story['duration'])
                self.assertTrue(key in TAKES or key=='howl')
            for tm in story['frames']:
                with self.subTest(name=name,t=tm):
                    self.assertLess(round(tm*FPS),count)
                    s=frame(tm)
                    self.assertEqual((s.get_width(),s.get_height()),(180,320))
            self.assertNotEqual(bytes(frame(0).get_data()),bytes(frame(1).get_data()))
            path=Path(name+'.mp4')
            if path.exists():verify(path,1080,count)

    def test_bad_scene(self):
        with self.assertRaises(ValueError):
            renderers({'uzbekistan':'unknown'},360)
