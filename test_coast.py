import unittest
from studio import validate, sample

class BeachCast(unittest.TestCase):
    def test_timeline(self):
        for kind in ('duck','gull','crab'):
            actor=dict(kind=kind,phase=[[0,0],[1,2]],flap=1,action=.5,mood='smug')
            self.assertEqual(validate(dict(duration=1,actors=[actor])),24)
            self.assertEqual(sample(actor,kind,.5)['phase'],1)
