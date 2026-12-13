# Claude-video-edit-skill

A skill for editing raw video in the style of specific creators.

- `SKILL.md` - entry point (workflow, how to pick a style)
- `core/` - shared workflow and the transition catalogue (with measured durations)
- `styles/` - one file per creator; every rule is tagged CONFIRMED or TENTATIVE
- `scripts/` - analysis tools (cut detection, 0.1 s contact strips, audio check)
- `data/` - raw cut-detection output per reference video

Reference videos so far: Romeo, Joshua, Riri, Benson (one video each).
