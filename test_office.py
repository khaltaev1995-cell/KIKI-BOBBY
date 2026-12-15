import unittest
from office.cast import CALLS, LINES, call
from office.film import draw
from office.assemble import CUTS, MASTER
from scooter.assemble import verify

class Office(unittest.TestCase):
    def test_dialogue(self):
        self.assertEqual(len(CALLS),8)
        for n,lines in enumerate(CALLS):
            for t,actor,key in lines:
                length=LINES[key][0]
                self.assertLessEqual(t+length,15)
                self.assertGreater(call(n,t+length*.5,actor),.91)

    def test_lighting_and_action(self):
        for n in range(8):
            with self.subTest(n=n):
                s=draw(n,0,320)
                self.assertEqual((s.get_width(),s.get_height()),(320,180))
                self.assertNotEqual(bytes(s.get_data()),bytes(draw(n,359/24,320).get_data()))
                self.assertEqual(bytes(s.get_data()),bytes(draw(n,0,320).get_data()))

    def test_export(self):
        if CUTS.exists():
            for n in range(1,9):
                verify(CUTS/f'office_{n:02}.mp4',15)
        if MASTER.exists():verify(MASTER,120)

if __name__=='__main__':
    unittest.main()
