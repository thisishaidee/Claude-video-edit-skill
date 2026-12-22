# Workflow notes

- Measure transition lengths in frames at the source fps. 0.1 s resolution in the style files means +/-0.1 s; the real value is usually a whole number of frames (24 fps: 2-7 frames; 30 fps: 3-9 frames).
- Build order: cut the picture to the voiceover first, then add the graphic scenes, then the text layer, then transitions, then sound.
- Text is its own layer, timed to the speech, not to the cuts. In Romeo's edit one word stays on screen across several cuts.
- Keep cuts hard unless the style file names a transition for that situation.
- Deliver a short note listing which TENTATIVE rules were used.
- When analysing a reference, de-duplicate detector clusters <0.6 s (usually one whip/flash/leak) and check static-layout stretches, dissolves, and black-background graphic swaps by eye; detector cuts/min is a floor or ceiling depending on creator — say which. Report bimodal shot lengths, not a lone median.
- Normalise loudness to the platform target with true-peak headroom; reference loudness (-22 to -11.5 LUFS, peaks above 0 dBTP) is not a target.
- Benson former "video 1" claims are quarantined (see references/benson.md); do not apply white wipe / dissolve-to-white / paper tear / cartoon push-in / website sparkles / icon+label until that file is reviewed.
