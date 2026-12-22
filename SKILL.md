---
name: video-edit-by-creator
description: Edit raw footage for AI agents. Talking-head videos use the standalone Joshua talking-head style. Other videos are built by mixing techniques from the reference library, not by copying one creator.
---

# Video editing skill

## 1. Pick the path by video type
- **Talking-head video** -> follow `styles/joshua-talking-head.md`. It has two genre variants: A (demo/ad: giant masked captions, dense graphics, CTA) and B (essay/vlog: tiny highlighted subtitles, long holds, no CTA). Pick by genre; ask the user if unclear. Do not mix in other creators' signature combinations (below), but shared vocabulary (white-canvas cards, punch reframing, slow push-in, semantic keyword colour) is part of the style itself.
- **Anything else** (explainers, promos, screen walkthroughs, graphic-heavy edits) -> build from `techniques/` using the blending rules below.

## 2. House style
`styles/house-style.md` is the user's own look. It is not fully defined yet, but it now holds provisional direction from the Playbook Creative reference: voice leads, picture proves, presenter carries opinion, boards carry facts, exact captions sit in negative space, and colour roles stay locked. Still ask the user for colours and fonts per video. When the house style is fully defined, it overrides borrowed colours, fonts and timing. One rule is already firm: the user loves thin fonts, not thick ones, even for hero words. Borrowed heavy hero type must be adapted to thin or light weight, with size, colour and spacing carrying emphasis.

## 3. Blending rules (non-talking-head videos)
- Pick 2-4 techniques that fit the moments in the footage, from at least two different references.
- Adapt each one to the house style: change colour, font, timing and layout so it does not look lifted.
- Never reproduce one creator's whole combination. Combinations to avoid:
  - Romeo: kinetic full-sentence captions (tiny connectors accumulating around a huge keyword) + constantly morphing card stage (shrink-to-card / whole-scene whip) on brand-colour backgrounds + phone walkthrough with keyword text. That system, not just word pairs, is Romeo.
  - Riri: small italic phrase captions (always top layer) + tiny corner watermark + brand-colour full-frame inserts that start empty, build staggered, then drift + offset presenter with keywords flanking the head.
  - Benson: brand-coloured word-by-word cumulative captions (often left-anchored) + centred punch-zoom presenter with stare-holds + long internally-animated graphic inserts on brand background + 1-2 effect accents at structural turns + long logo end-card hold.
  - Playbook Creative: serif setup line + heavy keyword board + purple agency and red client colour roles + follower and view counters + logo connection line. Take the clarity system, not that exact surface.
- Use an effect transition only to mark a change of scene or idea; hard cut otherwise. Effect accents are rare (1-2 per video in Benson/Riri); Romeo's stage morphs are the exception and are his signature.
- Text is its own layer, timed to speech, not to cuts. Captions may run across cuts/inserts, crossfade, or switch off for layout/pause beats; caption absence can itself be a beat.
- Colour encodes state as well as brand (pain vs product, exposed vs private, problem vs benefit). Adapt the encoding, not just the palette.

## 4. Technical
- Read the footage folder; list clips, duration, fps, resolution with `ffprobe`. Reference videos vary (24/30/60 fps, 3:2, 4:3, 16:9), so match the source and never retime footage to fit.
- Apply CONFIRMED rules as given. Treat TENTATIVE rules as defaults and mention which were used.
- Romeo Recut repo notes in `references/romeo.md` are stated method and script defaults, not observed film evidence. Use their measurements as testable defaults, keep evidence layers separate, and do not copy Recut code into this skill without a separate user decision and licence care.
- Check the result with `scripts/make_strips.py` around every cut and transition before delivering.

## 5. Adding a creator or more videos
1. Run `scripts/detect_cuts.py`; save to `data/`.
2. Run `scripts/make_strips.py` (0.1 s frames, 3 s windows) around the first cut, a typical cut, every distinct transition, every cluster of detected cuts and the ending. Review frames around changes, not every frame.
3. Record findings in `references/<creator>.md`. CONFIRMED = seen 3+ times or in 2+ videos; otherwise TENTATIVE. If a new video contradicts a rule, record both as variants.
4. Move reusable techniques into `techniques/`. List what was NOT reviewed.

## Limits
- Audio is measured, not heard. All references have a continuous audio bed, so silence detection says nothing. Music and sound-effect timing are unknown.
- Detector output needs checking by eye: 3+ cuts within 0.5 s are usually a transition effect or shaky footage; `soft_or_motion_bursts_s` is noisy on caption-heavy videos.
- Each creator has 1-3 reference videos; most rules are still TENTATIVE.
- Detector output both over- and under-counts, creator-dependently: it double-counts whip/flash transitions (clusters <0.6 s), and misses static-layout screen changes, same-background jump cuts, dissolves, and black-background graphic swaps. De-duplicate clusters, cross-check by eye, report cuts/min as a floor/ceiling with the failure mode named, and report bimodal shot lengths, not a lone median.
- Reference loudness is inconsistent (-22 to -11.5 LUFS) and often clips (true peaks above 0 dBTP). Do not copy it; normalise to the platform target with true-peak headroom. Sponsored/demo references sit around -13 to -16 LUFS, essay around -22 LUFS.
- All references are landscape (16:9, 3:2, 4:3). There is no vertical (9:16) evidence in this library; do not extrapolate safe zones or caption placement for vertical delivery.
- Benson reference "video 1" (101 s) was not in the 2026-12-14 upload set; the 115.5 s Solflare video is a different reference. Claims sourced only to Benson v1 are quarantined as UNVERIFIED in references/benson.md and techniques/ until that file is reviewed.
