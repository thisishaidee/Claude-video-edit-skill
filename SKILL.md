---
name: video-edit-by-creator
description: Edit raw footage in the style of a named creator (Romeo, Joshua, Riri, Benson) or learn a new creator's style from reference videos. Use when the user gives raw video or a repo of footage and asks for an edit "like <creator>", or sends reference videos to add a style.
---

# Video edit by creator

## Editing raw footage
1. Read the repo / footage folder. List clips, durations, fps, resolution (`ffprobe`).
2. Ask which style (or read it from the request). Open `styles/<creator>.md`. If none given, propose one by content type.
3. Read `core/workflow.md` (timing in frames, build order) and `core/transitions.md` (how each transition is built).
4. Build the edit with the tools the repo uses. Apply CONFIRMED rules strictly. Treat TENTATIVE rules as defaults and say so in the reply. Where a style file lists variants (e.g. Joshua's two caption styles), ask the user which to use.
5. Match the source fps and resolution; reference videos vary (24/30/60 fps, 3:2, 4:3, 16:9). Never retime footage to fit.
6. Check the result with `scripts/make_strips.py` around every cut and transition before delivering.

## Adding a new creator or more videos
1. Run `scripts/detect_cuts.py` on each reference video; save to `data/`.
2. Run `scripts/make_strips.py` (0.1 s frames, 3 s windows) around: the first cut, a typical cut, every distinct transition, every cluster of detected cuts, and the ending. Review frames around changes, not every frame.
3. Update the style file. A rule is CONFIRMED if seen 3+ times or in 2+ videos; otherwise TENTATIVE. If a new video contradicts a rule, record both as variants instead of overwriting.
4. List what was NOT reviewed at the bottom of the file.

## Limits
- Audio is measured, not heard. All references have a continuous audio bed (no digital silence), so silence detection says nothing. Sound design and music timing are unknown until beat/energy analysis is added.
- Detector output needs checking by eye: clusters of 3+ cuts within 0.5 s are usually transition effects or shaky footage; `soft_or_motion_bursts_s` is noisy on caption-heavy videos.
- Each creator has 2-3 reference videos; most rules are still TENTATIVE.
