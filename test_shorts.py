import json
import unittest
from pathlib import Path

from kb_render import renderers, verify


class Shorts(unittest.TestCase):
    def test_episodes(self):
        for name in ('MysteryDriver','OneMorePhoto','ScentTrail'):
            story=json.loads(Path(name+'.json').read_text(encoding='utf8'))
            draw,_,_=renderers(story,180)
            frames=round(24*story['duration'])
            with self.subTest(name=name):
                for t in story['frames']:
                    self.assertTrue(0<=round(t*24)<frames)
                    frame=draw(round(t*24)/24)
                    self.assertEqual((frame.get_width(),frame.get_height()),(180,320))
                self.assertNotEqual(bytes(draw(0).get_data()),bytes(draw((frames-1)/24).get_data()))
                master=Path(name+'.mp4')
                if master.is_file():
                    verify(master,1080,frames)

    def test_unknown_story(self):
        with self.assertRaises(ValueError):
            renderers({'short':'missing'},360)
