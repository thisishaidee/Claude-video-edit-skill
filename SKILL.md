---
name: video-edit-by-creator
description: Edit raw footage in the style of a named creator (Romeo, Joshua, Riri, Benson) or learn a new creator's style from reference videos. Use when the user gives raw video or a repo of footage and asks for an edit "like <creator>", or sends reference videos to add a style.
---

# Video edit by creator

## Editing raw footage
1. Read the repo / footage folder. List clips, durations, fps, resolution (`ffprobe`).
2. Ask which style (or read it from the request). Open `styles/<creator>.md`. If none given, propose one by content type.
3. Read `core/workflow.md` (timing in frames, build order) and `core/transitions.md` (how each transition is built).
4. Build the edit with the tools the repo uses. Apply CONFIRMED rules strictly. Treat TENTATIVE rules as defaults and say so in the reply.
5. Match the source fps for cut timing (Romeo's reference is 24 fps, the others 30 fps). Never retime footage to fit.
6. Check the result with `scripts/make_strips.py` around every cut and transition before delivering.

## Adding a new creator
1. Run `scripts/detect_cuts.py` on each reference video; save to `data/`.
2. Run `scripts/make_strips.py` (0.1 s frames, 3 s windows) around: the first cut, a typical cut, every distinct transition, every burst of cuts, and the ending. Do not review every frame; review the frames around changes.
3. Copy `styles/_template.md` and fill it in. Tag each rule CONFIRMED (seen 3+ times, or in 2+ videos) or TENTATIVE (seen once).
4. List what was NOT reviewed at the bottom of the file.

## Limits
- Audio is measured, not heard. All four references have a continuous audio bed (no digital silence), so silence detection says nothing. Sound design and music timing are unknown until beat/energy analysis is added.
- Rules come from one video per creator. More videos per creator raise confidence.
- `soft_or_motion_bursts_s` in `data/` is noisy on caption-heavy videos (Joshua: most bursts are caption animation, not transitions). Verify by eye.
