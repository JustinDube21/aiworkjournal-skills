#!/usr/bin/env python3
"""Read-only local resource report and measured disk projection; no changes or secret access."""
import argparse,json,math,platform,shutil,subprocess
from pathlib import Path
G=1024**3; M=1024**2
def plan(w,h,fps,seconds,sample_mib,scratch_gib,master_gib,free):
    vals=[w,h,fps,seconds,sample_mib,scratch_gib,master_gib,free]
    if any(not isinstance(x,(float,int)) or not math.isfinite(x) or x<0 for x in vals) or min(w,h,fps,seconds,sample_mib)<=0: raise ValueError("invalid nonpositive estimate")
    count=math.ceil(fps*seconds)
    estimated=count*sample_mib*M+(scratch_gib+master_gib)*G
    return {"frames_estimate":count,"one_rgba8_frame_mib":round(w*h*4/M,2),
            "one_rgba_float32_frame_mib":round(w*h*16/M,2),
            "estimated_disk_gib":round(estimated/G,2),"minimum_free_after_gib":3,
            "projected_free_after_gib":round((free-estimated)/G,2),
            "disk_budget_ok":free-estimated>=3*G,
            "note":"Disk projection from supplied estimates only. Single frame memory is not total render or Metal RAM."}
def run(args):
    try: return subprocess.run(args,check=True,text=True,capture_output=True,timeout=5).stdout.strip()
    except (OSError,subprocess.SubprocessError): return None
def snapshot(path):
    disk=shutil.disk_usage(path)
    d={"physical_free_gib":round(disk.free/G,2),"render_reserve_gib":3,"os":platform.system()}
    if platform.system()=="Darwin":
        mem=run(["sysctl","-n","hw.memsize"])
        d["unified_memory_gib"]=round(int(mem)/G,2) if mem and mem.isdigit() else None
        d["memory_pressure_raw"]=run(["memory_pressure","-Q"])
        d["swap_usage"]=run(["sysctl","-n","vm.swapusage"])
    return d,disk.free
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--path",default=str(Path.home()/"Documents"))
    for k in ("width","height","fps","seconds","sample-frame-mib","scratch-gib","master-gib"):p.add_argument("--"+k,type=float)
    a=p.parse_args(); d,free=snapshot(a.path)
    inputs=(a.width,a.height,a.fps,a.seconds,a.sample_frame_mib,a.scratch_gib,a.master_gib)
    if any(x is not None for x in inputs):
        if any(x is None for x in inputs):p.error("supply all seven projection arguments, using observed sample sizes")
        try:d["projection"]=plan(*inputs,free)
        except ValueError as e:p.error(str(e))
    print(json.dumps(d,indent=2,ensure_ascii=False))
if __name__=="__main__":main()
