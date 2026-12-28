import copy,unittest
from check_contract import check, REQUIRED
class Gate(unittest.TestCase):
    def setUp(self):
        self.d={"subject_identity":"independent illustration","claims":{"exact_replica":False,"native_resolution":True},"target":{"width":2160,"height":3840,"fps":60,"seconds":12},"render":{"width":2160,"height":3840,"fps":60,"unique_rendered_frames":720,"upscaled":False,"interpolated":False,"evidence":"fixture log"},"checks":{k:{"status":"pass","evidence":"fixture"} for k in REQUIRED},"limitations":["synthetic fixture"]}
    def test_valid(self): self.assertEqual(check(self.d),[])
    def test_upscale(self): self.d["render"]["upscaled"]=True; self.assertTrue(check(self.d))
    def test_interpolation(self): self.d["render"]["interpolated"]=True; self.assertTrue(check(self.d))
    def test_count(self): self.d["render"]["unique_rendered_frames"]=360; self.assertTrue(check(self.d))
    def test_replica(self): self.d["claims"]["exact_replica"]=True; self.assertTrue(check(self.d))
    def test_geometry(self): self.d["checks"]["geometry"]["status"]="partial"; self.assertTrue(check(self.d))
    def test_audio(self): self.d["checks"]["audio"]={"status":"n/a","evidence":"not requested"}; self.assertTrue(check(self.d))
    def test_requested_silence(self): self.d["checks"]["audio"]={"status":"n/a","requested_silent":True,"evidence":"user specified silent"}; self.assertEqual(check(self.d),[])
    def test_evidence(self): del self.d["checks"]["temporal"]["evidence"]; self.assertTrue(check(self.d))
    def test_fps_mismatch(self): self.d["render"]["fps"]=30; self.assertTrue(check(self.d))
if __name__=="__main__": unittest.main()
