---
name: video-edit-by-creator
description: Edit raw footage for AI agents. Talking-head videos use the standalone Joshua talking-head style. Other videos are built by mixing techniques from the reference library, not by copying one creator.
---

# Video editing skill

## 1. Pick the path by video type
- **Talking-head video** -> follow `styles/joshua-talking-head.md` as a complete style. Do NOT mix in techniques from other creators.
- **Anything else** (explainers, promos, screen walkthroughs, graphic-heavy edits) -> build from `techniques/` using the blending rules below.

## 2. House style
`styles/house-style.md` is the user's own look. It is not fully defined yet, but it now holds provisional direction from the Playbook Creative reference: voice leads, picture proves, presenter carries opinion, boards carry facts, exact captions sit in negative space, and colour roles stay locked. Still ask the user for colours and fonts per video. When the house style is fully defined, it overrides borrowed colours, fonts and timing.

## 3. Blending rules (non-talking-head videos)
- Pick 2-4 techniques that fit the moments in the footage, from at least two different references.
- Adapt each one to the house style: change colour, font, timing and layout so it does not look lifted.
- Never reproduce one creator's whole combination. Combinations to avoid:
  - Romeo: big/small word pairs + shrinking or sliding cards + brand-colour flat backgrounds + headline beside a phone mockup.
  - Riri: hard cuts only + lowercase bottom subtitles + brand-colour full-frame inserts + corner watermark.
  - Benson: word-by-word lowercase subtitles + light-leak flash between inserts and the presenter + cartoon/meme/website inserts.
  - Playbook Creative: serif setup line + heavy keyword board + purple agency and red client colour roles + follower and view counters + logo connection line. Take the clarity system, not that exact surface.
- Use an effect transition only to mark a change of scene or idea; hard cut otherwise.
- Text is its own layer, timed to speech, not to cuts.

## 4. Technical
- Read the footage folder; list clips, duration, fps, resolution with `ffprobe`. Reference videos vary (24/30/60 fps, 3:2, 4:3, 16:9), so match the source and never retime footage to fit.
- Apply CONFIRMED rules as given. Treat TENTATIVE rules as defaults and mention which were used.
- Check the result with `scripts/make_strips.py` around every cut and transition before delivering.

## 5. Adding a creator or more videos
1. Run `scripts/detect_cuts.py`; save to `data/`.
2. Run `scripts/make_strips.py` (0.1 s frames, 3 s windows) around the first cut, a typical cut, every distinct transition, every cluster of detected cuts and the ending. Review frames around changes, not every frame.
3. Record findings in `references/<creator>.md`. CONFIRMED = seen 3+ times or in 2+ videos; otherwise TENTATIVE. If a new video contradicts a rule, record both as variants.
4. Move reusable techniques into `techniques/`. List what was NOT reviewed.

## Limits
- Audio is measured, not heard. All references have a continuous audio bed, so silence detection says nothing. Music and sound-effect timing are unknown.
- Detector output needs checking by eye: 3+ cuts within 0.5 s are usually a transition effect or shaky footage; `soft_or_motion_bursts_s` is noisy on caption-heavy videos.
- Each creator has 2-3 reference videos; most rules are still TENTATIVE.
