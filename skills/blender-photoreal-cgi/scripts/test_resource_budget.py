import unittest
from resource_budget import plan,G
class Budget(unittest.TestCase):
    def test_720(self):
        p=plan(2160,3840,60,12,0.8,1,0.3,22*G)
        self.assertEqual(p["frames_estimate"],720);self.assertTrue(p["disk_budget_ok"])
        self.assertGreater(p["one_rgba_float32_frame_mib"],p["one_rgba8_frame_mib"])
    def test_low(self): self.assertFalse(plan(4320,7680,60,12,8,2,1,7*G)["disk_budget_ok"])
    def test_bad(self):
        with self.assertRaises(ValueError):plan(0,10,60,12,1,0,0,30*G)
    def test_roundup(self):self.assertEqual(plan(1080,1920,60,1.01,1,0,0,10*G)["frames_estimate"],61)
if __name__=="__main__":unittest.main()
