from unittest import TestCase
from movement import Move,Path,follow,pivot

class MovementTests(TestCase):
    def test_stops_and_distance(self):
        route=Path(0,0,Move(1,2,3,4),Move(4,5,0,0))
        self.assertEqual(route.pose(3,5),(3,4,1,0))
        self.assertEqual(route.sample(6),(0,0,10))
    def test_framing(self):
        for a,b in [(10,20),(2100,50),(-18,302)]:
            left,z=follow(a,b)
            for x in (a,b):
                self.assertTrue(0<=(x-left)*z<=360)
    def test_turn(self):
        self.assertTrue(pivot(.5,0,1,1)[2])
        self.assertEqual(pivot(2,0,1,1)[0],-1)
    def test_overlap(self):
        with self.assertRaises(ValueError):
            Path(0,0,Move(0,2,10,0),Move(1,3,20,3))
