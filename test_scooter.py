import unittest

from scooter.assemble import CUTS, MASTER, verify
from scooter.film import draw
from scooter.render import N, FPS, LENGTH
from scooter.timing import TITLES, LINES, VOICES, mouth


class Scooter(unittest.TestCase):
    def test_timing(self):
        self.assertEqual(len(TITLES)*N,4320)
        self.assertEqual(len(TITLES),len(VOICES))
        heard=set()
        for n,events in enumerate(VOICES):
            for at,tag,key in events:
                heard.add(key)
                dur=LINES[key][0]
                self.assertTrue(0<=at<at+dur<=LENGTH)
                self.assertGreater(mouth(n,at+.5*dur,tag),.75)
        self.assertEqual(set(LINES),heard)

    def test_animation(self):
        for n,name in enumerate(TITLES):
            with self.subTest(chapter=name):
                first=draw(n,0,320)
                last=draw(n,(N-1)/FPS,320)
                self.assertEqual((first.get_width(),first.get_height()),(320,180))
                self.assertNotEqual(bytes(first.get_data()),bytes(last.get_data()))

    def test_export(self):
        if not CUTS.exists():
            self.skipTest('No encoded chapters in this checkout')
        for n in range(1,len(TITLES)+1):
            verify(CUTS/f'ride_{n:02}.mp4',LENGTH)
        if MASTER.exists():
            verify(MASTER,LENGTH*len(TITLES))

if __name__=='__main__':
    unittest.main()
