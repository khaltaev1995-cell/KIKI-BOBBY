"""Run with python3 -m unittest test_locations from the project root."""
import json
import unittest
from pathlib import Path
import characters as m
import dubai
import studio
from locations import LOCATIONS
from locations.preview import draw


class DubaiScenes(unittest.TestCase):
    def test_gallery(self):
        self.assertEqual(len(LOCATIONS),10)
        for key,place in LOCATIONS.items():
            with self.subTest(location=key):
                self.assertTrue(450<place.floor<590)
                self.assertTrue(Path('locations/previews',key+'.png').is_file())
                image=draw(key,1.35,0,180)
                diff=draw(key,2.25,0,180)
                self.assertNotEqual(bytes(image.get_data()),bytes(diff.get_data()))
                self.assertEqual(draw(key,.1,60,180,False,True).get_height(),320)

    def test_registry_in_studio(self):
        story=json.loads(Path('locations/example.json').read_text())
        for key in LOCATIONS:
            story['location']=key
            self.assertEqual(studio.validate(story),96)
            self.assertEqual(studio.frame(story,1.15).get_width(),1080)
        for k,v in [('location','unknown'),('riders','true'),('live',1)]:
            with self.assertRaises(ValueError):
                studio.validate({**story,k:v})

    def test_original_and_new_routes(self):
        s=m.C.ImageSurface(m.C.FORMAT_RGB24,360,640)
        m.c=m.C.Context(s)
        m.t=0
        dubai.background(0,'jumeirah')
        dubai.background(0,'jbr')
        self.assertEqual(dubai.background(.2,'creek'),LOCATIONS['creek'].floor)
        original=json.loads(Path('fetch.json').read_text())
        self.assertEqual(studio.validate(original),120)
        self.assertEqual(studio.frame(original,.5).get_height(),1920)

if __name__=='__main__':
    unittest.main()
