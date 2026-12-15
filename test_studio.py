import json
import unittest
from pathlib import Path
from studio import validate,sample

class Story(unittest.TestCase):
    def test_example(self):
        self.assertEqual(validate(json.loads(Path(__file__).with_name('fetch.json').read_text())),120)

    def test_tracks(self):
        pose=sample(dict(x=[[0,20],[2,40]],face=[[0,1],[2,-1]]),'dog',1)
        self.assertEqual((pose['x'],pose['face']),(30,1))

    def test_invalid(self):
        for actor in [{'kind':'dog','mood':'bad'}, {'kind':'cat','x':[[2,0],[1,1]]},
                      {'kind':'ball','scale':0}]:
            with self.assertRaises(ValueError):
                validate(dict(duration=5,actors=[actor]))
