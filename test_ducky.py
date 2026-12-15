"""Run from the repository root with python3 -m unittest test_ducky."""
import json
import unittest
import wave
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from duck_game import draw, validate
from duck_score import score
from pail import positions


class Ducky(unittest.TestCase):
    def setUp(self):
        self.story=json.loads(Path('FindDucky.json').read_text(encoding='utf8'))

    def test_swap_order(self):
        validate(self.story)
        swaps=self.story['swaps']
        for at,index in [(0,1),(3.7,2),(6.5,2)]:
            self.assertEqual(positions(at,swaps)[index][0],'red')
        for i in range(24*7):
            arr=positions(i/24,swaps)
            self.assertEqual(sorted(v[0] for v in arr),['blue','mint','red'])
            self.assertTrue(all(0<=x-48*z and x+48*z<=360 for _,x,y,z,r in arr))
        self.story['swaps'].pop()
        with self.assertRaises(ValueError):
            validate(self.story)

    def test_loop(self):
        def pixels(frame):
            s=draw(self.story,frame/24,180)
            return np.frombuffer(bytes(s.get_data()),dtype=np.uint8).astype(float)
        self.assertTrue(np.array_equal(pixels(0),pixels(528)))
        gap=np.abs(pixels(527)-pixels(0)).mean()
        self.assertLess(gap,1.6*np.abs(pixels(1)-pixels(0)).mean())

    def test_audio(self):
        with TemporaryDirectory() as d:
            dest=str(Path(d)/'score.wav')
            score(self.story,dest)
            with wave.open(dest) as w:
                self.assertEqual((w.getnchannels(),w.getframerate(),w.getnframes()),
                                 (2,48000,48000*self.story['duration']))


if __name__=='__main__':
    unittest.main()
