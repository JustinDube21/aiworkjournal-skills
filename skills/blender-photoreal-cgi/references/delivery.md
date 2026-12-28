# Final deliverable and honest gates

Store a machine-readable JSON report in the project output alongside evidence (source/rights manifest, native render proof, final audit). Example local private report:
```json
{
  "subject_identity": "independent CGI interpretation",
  "claims": {"exact_replica": false, "native_resolution": true},
  "target": {"width": 2160, "height": 3840, "fps": 60, "seconds": 12},
  "render": {"width": 2160, "height": 3840, "fps": 60, "unique_rendered_frames": 720, "upscaled": false, "interpolated": false, "evidence": "native-frame-log.json"},
  "checks": {
    "identity": {"status": "pass", "evidence": "multi-view review"},
    "geometry": {"status": "pass", "evidence": "clay + moving stripes"},
    "materials": {"status": "pass", "evidence": "matched light comparison"},
    "lighting": {"status": "pass", "evidence": "hero and reverse exposure"},
    "camera_motion": {"status": "pass", "evidence": "actual motion test"},
    "temporal": {"status": "pass", "evidence": "full playback and frame neighborhoods"},
    "audio": {"status": "pass", "evidence": "final track listened"},
    "rights": {"status": "pass", "evidence": "asset and audio provenance"}
  },
  "limitations": ["independent geometry, not OEM CAD"]
}
```
This is a schema example, **not an actual proof**; replace each field with observations and files. If a condition is not established mark partial/fail and explain. For exact replica claims supply authenticated model and verification evidence in `replica_evidence` in addition to identity checks. Qualified claims, not invented ratings. Run local:
`python3 -B ~/.codex/skills/blender-photoreal-cgi/scripts/check_contract.py report.json`
It checks JSON completeness and native-format/claim consistency only. Match referenced evidence to actual artifacts, run the existent media preflight and full decode; inspect frame and audio. It does not verify rights, rendered pixels, or actual visual realism automatically. A failing identity/lighting/etc. check is a reason to correct, not a request for more user approvals. For a deliverable intentionally silent by request explicitly mark audio n/a with that reason; default publication uses audible original permitted sound.
