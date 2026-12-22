# Transition techniques (measured at 0.1 s; v = reference video number)

CONFIRMED = seen 3+ times or in 2+ videos; everything else is TENTATIVE. Joshua-specific moves live in `styles/joshua-talking-head.md`. Hard cut is the default everywhere; effect transitions are rare accents at structural turns (Romeo stage morphs excepted — they are his signature).

| Technique | How it looks | Length | Source | Status |
|---|---|---|---|---|
| Hard cut | instant swap, no effect | 0 | all | CONFIRMED |
| Empty-colour beat + staggered build | cut to empty brand colour/canvas, elements pop/slide in staggered, group drifts | beat 0.3-1.1 s, stagger 0.1-0.6 s | Riri v2 8+ times, v1; Joshua v1 glass cards | CONFIRMED |
| Shrink-to-card | clip scales to rounded card on flat bg, swap inside, expand | out 0.2-0.3 s, in 0.1-0.3 s | Romeo v1+v2, dozens | CONFIRMED |
| Whole-scene whip | card + text + phone blur-slide sideways together | 0.2-0.3 s | Romeo v2, 15+ times | CONFIRMED (one video) |
| Stage morphs | aspect morph, card-to-background morph, nested cards, squash-to-line, circle expand, shrink-to-dot, rounded-mask expand | 0.1-0.4 s | Romeo v1, v2 | CONFIRMED as family |
| Flash-frame accent | 1-2 frame white/cream flash, flash punch-in, or silhouette mask flash marking a turn; does not cover a swap | 0.07-0.25 s | Riri v1 7.02; Benson Solflare 49.3, v3 6.3/18.4; Romeo v1 44.5 | CONFIRMED as family |
| Blur + logo / blur-words | footage blurs, logo or words hold over blur, hard cut out (often tighter) | 0.8-1.3 s | Riri v2 74.0/50.2; Joshua v2 19.1-23.4 | CONFIRMED |
| Whip-pan blur | horizontal motion blur between cards or within footage; text may persist | 0.2-0.5 s | Joshua v1 67.8-72.0; Romeo v1 24.1 | CONFIRMED |
| Black tail | hard cut to black at end, watermark persists | 0.5-1.1 s | Riri v1, v2 | CONFIRMED |
| Cross-dissolve | presenter <-> insert dissolve | 0.4-0.5 s | Benson Solflare 40.0, 100.7 | TENTATIVE |
| Light-leak wash | warm overexposure AFTER hard cut, accents new shot; does not cover swap | 0.2-0.3 s | Benson v2 98.2 only | TENTATIVE (downgraded) |
| Scale zoom-out set-piece | through-window-to-space scale transition | ~1.9 s | Benson Solflare 24.8-26.7 | TENTATIVE |
| Shrink-to-platform-card carousel | presenter shrinks into platform video card, cards slide | ~2 s | Benson v2 112.9 | TENTATIVE |
| Logo zoom-through / inset-card expansion | logo shape expands wiping to next scene; presenter card expands to full frame | 0.2-0.3 s | Benson v3 28.0/53.1; Joshua v2 47.3 | TENTATIVE |
| Slide-in label/card | pill or card slides in ease-out, no bounce | 0.3-0.4 s | Riri v1 13.9-14.3 (corrects old 0.1 s pop-in) | TENTATIVE |
| ~~White wipe / dissolve to white / paper tear~~ | QUARANTINED: sourced only to unreviewed Benson former v1; do not use | — | — | UNVERIFIED |

## Reading detector output
Clusters of detected cuts within ~0.6 s are usually a transition effect (whip, flash, leak) or shaky/blurred footage, not rapid cutting — de-duplicate before counting. Conversely the detector misses static-layout screen changes, same-background jump cuts, dissolves, black-background graphic swaps, dark B-roll cuts and reframe cuts. Report cuts/min as a floor/ceiling with the failure mode named, and check by eye.
