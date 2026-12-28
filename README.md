# AIWorkJournal Skills

Original reusable agent skills for local creative production and operational workflows.

- [Blender Photoreal CGI](skills/blender-photoreal-cgi/SKILL.md): geometry, lighting, materials, cinematic camera, compositing, native render review and local resource budgeting.
- [Operating Workflow](skills/operating-workflow/SKILL.md): task coordination, progressive loading, local diagnostics, and independent review.
- [Reel Hook Editorial](skills/reel-hook-editorial/SKILL.md): opening stakes, immediate visual evidence, short-video hook and retention review.
- [Cinematic Edit & Sound](skills/cinematic-edit-sound/SKILL.md): purposeful compositions and camera moves, rough-cut workflow, sound layers and cue review.

- [Business Systems Blueprint](skills/business-systems-blueprint/SKILL.md): integrated operating architecture for launch, consulting, and business transformation.

- [Social Content Research Loop](skills/social-content-research-loop/SKILL.md): research peer benchmarks, hook patterns, original creative briefs and post-performance learning.

Copy a skill directory into your Codex/Agent Skills directory. Each skill has an entrypoint and supporting references; scripts run with Python 3 and the standard library. No model, paid service, API key, or external assets are included. Technical validators check declarations and media planning, not artistic quality.

Run CGI tests:

```sh
cd skills/blender-photoreal-cgi/scripts
python3 -B -m unittest -v test_check_contract test_resource_budget
```

These are initial public versions. Third-party libraries, assets and documentation retain their respective licenses. No additional license is granted here until one is selected by the owner.
