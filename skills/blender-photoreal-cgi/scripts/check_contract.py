#!/usr/bin/env python3
"""Validate declared CGI review completeness; never certify visual truth."""
import json, sys, math
from pathlib import Path
REQUIRED = ("identity","geometry","materials","lighting","camera_motion","temporal","audio","rights")
def check(d):
    errors=[]
    def need(ok,msg):
        if not ok: errors.append(msg)
    def positive(v):
        return isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) and v>0
    if not isinstance(d,dict): return ["report must be object"]
    ident=d.get("subject_identity")
    need(isinstance(ident,str) and bool(ident.strip()),"missing subject identity")
    c,t,r,checks=(d.get(k,{}) for k in ("claims","target","render","checks"))
    if not all(isinstance(x,dict) for x in (c,t,r,checks)): return ["invalid report sections"]
    need(all(isinstance(c.get(k),bool) for k in ("exact_replica","native_resolution")),"claims must be explicit booleans")
    if c.get("exact_replica"): need(isinstance(d.get("replica_evidence"),str) and bool(d["replica_evidence"].strip()),"exact replica claim lacks OEM/verified-model evidence")
    need(all(positive(t.get(k)) for k in ("width","height","fps","seconds")),"positive target width/height/fps/seconds required")
    if c.get("native_resolution"):
        need(all(r.get(k)==t.get(k) for k in ("width","height","fps")),"native claim has mismatched source dimensions/fps")
        need(r.get("upscaled") is False and r.get("interpolated") is False,"native claim requires no upscale/interpolation")
        if positive(t.get("fps")) and positive(t.get("seconds")):
            n=t["fps"]*t["seconds"]; expected=round(n)
            need(abs(n-expected)<=0.51 and type(r.get("unique_rendered_frames")) is int and r["unique_rendered_frames"]==expected,"rendered frame count mismatches duration/fps")
        need(isinstance(r.get("evidence"),str) and bool(r["evidence"].strip()),"native claim lacks render evidence")
    for k in REQUIRED:
        x=checks.get(k,{})
        if not isinstance(x,dict): errors.append(f"{k}: invalid check");continue
        ok=x.get("status")=="pass" or (k=="audio" and x.get("status")=="n/a" and x.get("requested_silent") is True)
        need(ok,f"{k}: review not passed")
        need(isinstance(x.get("evidence"),str) and bool(x["evidence"].strip()),f"{k}: evidence missing")
    need(isinstance(d.get("limitations"),list) and all(isinstance(x,str) and bool(x.strip()) for x in d["limitations"]),"explicit limitations list required")
    return errors
def main():
    if len(sys.argv)!=2: print("Usage: check_contract.py report.json");return 2
    try: d=json.loads(Path(sys.argv[1]).read_text()); errors=check(d)
    except (OSError,ValueError,TypeError) as e: errors=[str(e)]
    print(json.dumps({"status":"complete_declarations" if not errors else "incomplete","errors":errors,"visual_realism_certified":False,"evidence_verified":False},indent=2))
    return 1 if errors else 0
if __name__=="__main__": raise SystemExit(main())
