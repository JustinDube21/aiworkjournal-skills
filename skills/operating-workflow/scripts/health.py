#!/usr/bin/env python3
"""Report basic local runtime readiness. Read-only, no credentials, no network."""
import json, shutil, sys
from pathlib import Path
home = Path.home()
base = Path.cwd()
disk = shutil.disk_usage(base if base.exists() else home)
skills = home / ".codex" / "skills"
result = {
  "free_gib": round(disk.free / 2**30, 2),
  "render_headroom_ok": disk.free >= 3 * 2**30,
  "tools_on_path": {x: bool(shutil.which(x)) for x in ("python3", "ffmpeg", "ffprobe", "git", "codex", "claude")},
  "skill_count": sum(p.is_file() for p in skills.glob("*/SKILL.md")),
  "no_changes": True,
}
print(json.dumps(result, ensure_ascii=False, indent=2))
