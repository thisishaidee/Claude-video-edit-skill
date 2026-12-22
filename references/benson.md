# Benson: reference analysis

Not instructions. Source material for `techniques/`. The signature combination to avoid copying whole is listed in `SKILL.md`.

References reviewed 2026-12-14: Solflare "Quick login story" (115.5 s), video 2 thumbnails essay (163.9 s), video 3 Gloam privacy layer (130.1 s); all 30 fps. All previously NOT-reviewed windows now reviewed.
Tag rule: CONFIRMED = seen 3+ times or in 2+ videos; TENTATIVE = seen once.

## QUARANTINE: former "video 1" (101 s security explainer)
The 115.5 s Solflare video is a DIFFERENT video from the former video 1, not a longer cut: at every former timestamp the content contradicts the old notes (no white wipe 2.5 s, no dissolve-to-white 4.4 s, no paper tear/cartoon 24.6 s, no light leak/website sparkles 30.9-33 s; no white-background scene or cartoon anywhere). Claims sourced only to former video 1 — white wipe, dissolve-to-white, paper tear, cartoon slow push-in, website sparkles, icon+label ("Wallet address"/"Stable coin"), and light leak as a 2-video CONFIRMED rule — are UNVERIFIED until that file is supplied and reviewed. Do not use them. `data/benson_cuts.json` source is likewise in doubt.

## Structure (each video a different visual system)
- Solflare (115.5 s): 27.5 s cinematic skit hook (no talking head) -> Earth zoom-out -> problem to camera -> black phone-mockup demo with chapter title card -> payoff -> 7.3 s gold logo outro. No spoken CTA.
- Video 2: collage question cards on green grid (0-21.7 s) -> presenter argument with graphic accents, book insert, collage build, B&W inset gag, eye-bar gag -> tiny-text black end card (4.5 s).
- Video 3: hook graphics + balance card -> argument with B&W cartoon meme insert (17.7-19.27 s) -> brand reveal, Exposed->Private card morph -> feature cards (vault, notes, payroll, AI wallet, bridge) -> 10 s logo end card.
- Shared DNA: presenter set (yellow beanie, lamp left recoloured per brand, plant right), word-by-word captions, hard cuts + 1-2 effect accents, long graphic inserts with continuous internal motion, brand colour drives everything, long logo/end-card holds with speech ending early. [CONFIRMED: 3 videos]

## Cutting rhythm
- Detector (clusters <0.6 s merged): Solflare 9.4, video 2 5.5, video 3 7.4 cuts/min; medians 2.67/4.73/3.1 s. These are FLOORS: detector misses dissolves, black-background graphic swaps, jump/punch cuts. The old "9-10 cuts/min in videos 2 and 3" is REFUTED; video 2 is the slowest. [CONFIRMED by eye + detector]
- Rhythm comes from graphic events inside long holds (presenter holds to 33 s; graphic sequences 10-44 s with internal animation), punch zooms and stare-holds, not cutting.
- Detected clusters <0.6 s were flash/leak effects in every case (Solflare 49.3 s flash punch-in, video 2 98.2 s light leak, video 3 6.3 s silhouette flash), not rapid cutting. [CONFIRMED]

## Transitions
- Hard cut default everywhere. Effect accents mark structural turns; they do not routinely cover insert<->presenter swaps.
- Light-leak wash 0.2-0.3 s AFTER the hard cut, accenting the new shot (video 2, 98.2-98.35 s only). [TENTATIVE: one video — downgraded from CONFIRMED]
- Flash-frame punch-in (Solflare, 49.2-49.4 s), silhouette mask flash (video 3, 6.23-6.47 s), glass-shatter hook overlay (video 3, 0.1-0.4 s). [TENTATIVE each]
- Earth/scale zoom-out ~1.9 s (Solflare, 24.8-26.7 s) [TENTATIVE]; cross-dissolve ~0.4-0.5 s presenter<->insert (Solflare, 40.0 and 100.7 s) [TENTATIVE]; slide-over graphic entry into black space (Solflare, 50.5 s) [TENTATIVE].
- Shrink-to-YouTube-card carousel (video 2, 112.9 s), logo zoom-through (video 3, 28.0-28.3 s), presenter inset-card expansion (video 3, 53.1 s). [TENTATIVE each]
- White flash inside B&W meme clip is mid-clip (character explosion, video 3, 18.4 s); clip continues to 19.27 s hard cut. [CONFIRMED with correction]

## Text
- Word-by-word cumulative lowercase captions, small, bottom, new word every ~0.2-0.4 s, running across cuts/inserts — mechanism [CONFIRMED: 3 videos]. Styling follows brand, NOT always white/bottom-centre: pale yellow left-anchored ~24% W (Solflare), white centre (video 2), white/grey-italic left ~8-10% W (video 3).
- Corner mark: brand logo top-right on sponsored videos (Solflare, video 3); creator handle bottom-left on own-channel video (video 2). [CONFIRMED: 3 videos]
- Behind-head masked display type ("too many Options", video 2, 25.4-27.2 s); circular type-on inset (video 2, 141.8-142.8 s); chapter title card (Solflare, 63.4 s); stage-direction italic caption (Solflare, 4.4 s); captions duplicating card text (video 2). [TENTATIVE each]

## Graphics and screens
- Black-background 3D phone pair + self-drawing dashed arrow (Solflare, 56.9-62 s); highlight-sweep annotation; hand-drawn arrow. [TENTATIVE]
- Collage/sticker card system: green grid, tilted brown cards, yellow stickers, dashed borders, stars, parallax drift (video 2). Comment-bar + hearts overlay (34.0-36.3 s), countdown ring (77.9 s), fisheye monitor push-in (55.1-62.3 s). [TENTATIVE each]
- White/mint UI card system with Exposed->Private state-colour morph + value masking to dots (video 3, 32-38.5 s); spinning-coin vault; cursor click ripple (~58/92 s); stacked-card staircase. [TENTATIVE each]
- Insert taxonomy note: white graphics only in video 3, cartoon only as video 3 meme, website footage in none (screen recordings inside phone frames). The old general insert list is withdrawn.

## Audio (measured, not heard)
- Continuous bed in all three. Loudness inconsistent: Solflare -11.5 LUFS (TP +1.14), video 2 -22.1, video 3 -14.3 (TP +0.65). Do not copy loudness; normalise.

## NOT reviewed
- Nothing outstanding in the three reviewed videos at sheet/strip level. Former video 1 (101 s) entirely unreviewed — see quarantine above.
