import unittest
from generate import garden
from walkthrough import EYE, STOPS, promenade


class GardenWalk(unittest.TestCase):
    def setUp(self):
        parts={name:[p for tri in faces for p in tri] for name,_,faces in garden()}
        self.path=parts["Gravel promenade"]
        self.beds=[parts[f"Terracotta bed {i}"] for i in (1,2,3)]

    def test_walk_is_clear_of_the_three_flower_beds(self):
        sections=promenade(self.path,self.beds)
        self.assertEqual(len(sections),29)
        self.assertTrue(all(b[0]>a[0] for a,b in zip(sections,sections[1:])))
        self.assertEqual(len({sections[index] for index,_,_ in STOPS}),3)
        self.assertGreater(EYE,1)
        self.assertLess(EYE,2)

    def test_irregular_input_is_rejected(self):
        with self.assertRaises(ValueError):
            promenade(self.path[:3],self.beds)

    def test_overlap_is_not_reported_as_a_clear_walk(self):
        bed_on_path=[(-.3,0,-.3),(.3,.2,.3)]
        with self.assertRaisesRegex(ValueError,"overlaps"):
            promenade(self.path,[bed_on_path,*self.beds[1:]])


if __name__=="__main__":
    unittest.main()
