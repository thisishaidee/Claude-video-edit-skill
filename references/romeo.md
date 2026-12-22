# Romeo: reference analysis

Not instructions. Source material for `techniques/`. Techniques taken from here are in `techniques/`; the signature combination to avoid copying whole is listed in `SKILL.md`.

References: video 1 Monica promo (120 s, 24 fps) and video 2 Raenest creator explainer (170.9 s, 30 fps). Full re-analysis 2026-12-14; all sections reviewed, including video 1, 10-12 s and 39-45 s, both endings, and all of video 2.
Tag rule: CONFIRMED = seen 3+ times or in 2+ videos; TENTATIVE = seen once.

## Structure
- Both videos: hook -> B&W pain story -> product reveal -> repeated walkthrough/proof loops -> callback reuse of pain footage with new text -> CTA/logo card -> credit. Video 2 adds a post-credit gag (161-170.9 s); video 1's F1 car across the end card is the equivalent flourish. [CONFIRMED: 2 videos]
- Video 2 is a day-in-the-life narrative with four proof loops (USDC, USDT/vault/convert, SOL, card/sending). Video 1 walkthrough is four numbered chapters with pill badges (63-97 s).

## Cutting rhythm
- Video 1: montage burst of ~0.3 s cuts (7-8 frames at 24 fps) while text builds across them (5.92-7.71 s). No equivalent sub-0.4 s montage in video 2. [CONFIRMED in video 1]
- Video 2 real rate is ~30-35 beats/min, median beat ~1.3-1.8 s. The old "62.5 cuts/min, median 0.67 s" is REFUTED: raw detector gives 40.4/min and double-counts whip transitions (hit pairs 0.03-0.13 s apart).
- Detector undercounts video 1 (nothing detected 60.9-96.9 s; walkthrough layout static while screens/headlines change every ~2 s).
- Deliberate holds punctuate fast sentence-builds: empty-stage pauses (video 2, 48.3-49.3 s), proof layout (video 1, 101.4-105.5 s), CTA/logo cards 3-7 s. Rhythm is not uniformly fast. [CONFIRMED: 2 videos]

## Transitions (stage morph family; durations ±0.05 s)
- Shrink-to-card on flat background, swap inside, expand: out 0.2-0.3 s, in 0.1-0.3 s. Dozens of times, BOTH videos — the core move. [CONFIRMED]
- Whole-scene horizontal whip (card + text + phone blur-slide together) 0.2-0.3 s, 15+ times in video 2 — video 2's equivalent of shrink-to-card. (Replaces the old "blur-slide card" description.) [CONFIRMED within video 2]
- Card aspect morph, card-to-background morph, nested card-in-card, squash-to-line, circle expand, shrink-to-dot, rounded-mask expand: 0.1-0.4 s each. [CONFIRMED as a family]
- Cream flash frame ~0.2 s (video 1, 44.5 s) [TENTATIVE]; colour returns mid-shot B&W->colour (video 2, 24.0 s) [TENTATIVE]; selective colour inside B&W (yellow sponge, video 1) [TENTATIVE].
- No dissolves in either video; hard swaps inside cards. [CONFIRMED: 2 videos]

## Text (three systems; there are NO bottom subtitles)
- Kinetic full-sentence caption (dominant): tiny connector words (~2% of frame height) accumulate one by one around a huge keyword (8-15% H); sentence reflows/slides/rotates, survives cuts and whips, exits with the card. Entrances: word-by-word blur-fade 0.1-0.2 s (video 2) or letter-by-letter type-on (video 1: "travelled", "Cowries crossed oceans", "wash plates"). Edge bleed and occlusion by presenter are intentional. [CONFIRMED: 2 videos]
- Condensed poster caps: tall condensed all-caps pops fully formed ("EVERYTHING", "TRANSFER?", "ANYWHERE", "CAR", "IN MY ACCOUNT"), ~10-14% H. [CONFIRMED: 2 videos]
- Small functional text: walkthrough headline + pill step-badge + grey subline (video 1 headline is modest ~4-5% H — "big headline beside phone" is wrong for video 1); tiny corner asides in BOTH videos; serif credits/receipt labels; elongated gag spelling ("freeeeee..."). [CONFIRMED: 2 videos]
- Colour follows the project and encodes state: red = old/pain, green = product (video 1); indigo/lavender stages (video 2). [CONFIRMED: 2 videos]

## Graphics and screens
- Phone: video 1 fixed right with headline/badge/subline left and zoomed callout cards flying out of the phone screen to bottom-left (80.9, 82.3 s); video 2 phone mobile — drifts, swaps sides, zooms until bezel crops off-frame; real phone in hand sometimes replaces mockup. [CONFIRMED: 2 videos]
- Tap ripples 0.2-0.3 s, 6+ instances video 2. [CONFIRMED]
- Counters: money counts up ~0.4 s ease-out ($31->$200 video 2, 56.6-57.0 s). 3D flag coins fall/burst/flip; spinning 3D logo. [CONFIRMED within video 2]
- Privacy masking as design: animated logo blob + blur over addresses/QR (video 2, 60.4-62.2, 91.4, 122.7-128.6 s). [CONFIRMED within video 2]
- Literal screen inserts (Google search, email, CapCut, X post) treated as cards that expand/shrink like footage. Stock persona clips with labels; tilted cards. [CONFIRMED: 2 videos]
- Maps: dotted routes draw on, object travels, camera pans following route (video 1, 2.2-2.9 s; video 2, 2.4-2.8 and 14.0-16.8 s). Flat icons drop/bounce 0.2-0.3 s. [CONFIRMED: 2 videos]
- B&W pain beat in BOTH videos (video 1 with scanlines + red title; video 2 higher contrast, no clear scanlines). [CONFIRMED: 2 videos]

## Format
- 24 fps (video 1) vs 30 fps (video 2). Match the source; report transition lengths in frames at source fps.

## Audio (measured, not heard)
- Video 1 -15.68 LUFS / -0.57 dBTP; video 2 -12.88 LUFS / +0.95 dBTP (clipping). No silence >=0.4 s at -45 dB in either — continuous bed including logo cards and post-credit gag.

## NOT reviewed
- Nothing outstanding at contact-sheet/strip level. Some walkthrough steps reviewed at sampled strips, not every 0.1 s; colours described, not hex-sampled.
