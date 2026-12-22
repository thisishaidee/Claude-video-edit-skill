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

## Recut repo evidence (added 2026-12-22, careful layer)

Source: Romeoonchain/recut at commit 8d1c006, public MIT repo, read after the user asked for more detail about Romeo's edit because Romeo is part of her reference set. This is stated method and script defaults, not observed film evidence. Do not upgrade these claims to CONFIRMED film facts. No Recut code was copied into this skill.

Evidence layers:
- Strong: rules repeated across SKILL.md, references, presets, templates and script defaults.
- Likely house taste: minimal kinetic preset and starter motion scene, because they match Monica and Raenest closely.
- Generic packaging: documentary, hype and talking head presets may come from other references or from making the skill useful to buyers.

Stated numbers worth testing:
- Minimal kinetic captions: small lowercase connector words about 2.8% of frame height, spread wide near 30% height, one hero word starting near 15% of frame height, hero shrinks only past 88% of frame width, one hero per sentence, topic word by 0.5 s, sync within 2 frames.
- Premium captions: 6-8 words per page, one clause and one special phrase per page, filler about 3.6% H, special about 9.2% H, caption centre near 58% H, word build blur to sharp over about 240 ms, lead 80 ms for premium, 0 ms for kinetic, 50 ms for pop and clean.
- Default palette in templates: off white #F2F1EF, ink #141414, tinted white #F4F1EC, red accent #E5141F. Treat red as a house default, not a rule. Brand colour replaces it.
- House easings in templates: cubic bezier 0.16, 1, 0.3, 1 for soft landings; 0.83, 0, 0.17, 1 for box moves and wipes; 0.7, 0, 0.2, 1 for snap moves.
- Box transition recipe: next shot grows from box or icon over 6-8 frames, outgoing shot shrinks into box or dot over 7-8 frames, rise about 260 px over 6 frames with fade in over first 3, corner radius interpolates with size, footage cover crops to box shape. This agrees with the observed 0.2-0.3 s stage morph family. Ignore the slower 0.9 s starter timing when the films disagree.
- Motion rules: entrances ease out 6-10 frames, exits ease in 4-6 frames, moves ease in out cubic, never linear. Camera may open near 117% scale and pull back to 100% over first second. Punch in 8-12% on emphasis words.
- Structure recipe: hook, problem, one product flow, payoff, trust, call to action. Neighbouring frames contrast light and dark, wide and close, type and UI. One recurring object carries the eye. Setup returns near the end with a change. Logo moment once, late.
- Read time check: card hold needs about 0.25 s plus words divided by 4.5. Cards land about 60 ms before first word in shot list mode.
- Colour roles: special, shape, tinted text, tinted ground. Warm grade recipe protects skin, whites and brand colours. Grade live action only. Never grade B&W flashbacks, UI walkthroughs, whitespace cards or end cards.
- Sound recipe: dense premium edits 10-15 cues per 10 s, minimal kinetic fewer and sharper. Same hero hit repeats on purpose, other effects do not repeat. Sounds prelap into moves. Quiet beat before biggest reveal, result and call to action. Master target minus 14 LUFS, true peak under minus 1 dB. Listen back target 85% line clarity, drift under 0.12 s.
- Talking head preset numbers are stated only: about 57% speaker with text, 24% B roll, 18% full screen design, jump cuts every 2-4 s, B roll every 6-10 s, full screen scene every 15-20 s, eyes at 30-35% height, silence removal over 0.35 s with 60-100 ms pad. Do not treat these as Romeo film measurements.

Conflicts and adaptation for this user:
- Recut minimal kinetic says hard on with no fade. Observed Raenest often uses fade or blur builds and Monica often types letter by letter. Trust the films for connector entrances. Hard on fits hero words.
- Recut hero type is heavy condensed. This user loves thin fonts, not thick ones, even for hero words. In her cuts, hero emphasis comes from size, colour and spacing with thin or light weight.
- Recut captions include shadow. This user wants no caption shadow or glow. Leave shadow out unless readability truly fails and she approves.
- Recut sound recipe uses whoosh and sub hits. When this user asks for premium effects, clean pop, tick and tock override whoosh and bell sounds.
- Poppins, Anton, Inter and Bebas Neue in Recut are repo choices and substitutes, not confirmed Romeo project fonts. Exact original fonts, sound pack, music choices and editor project settings remain unknown.
- Borrow the system and measurements. Change palette, type, stage shapes, sound kit and end card so the result reads as the user's own work at Romeo level neatness, not as a Romeo copy.

Test note: a 7.2 s Claimia scene test on 2026-12-22 used kinetic connectors, thin hero words after user correction, box growth, counter, verdict cards, exact Claimia arc logo, pop and tick sounds and no caption shadow. It proved hierarchy and timing, while the sparse stage showed the missing layer: presenter, stock, phone proof or real screen must carry the middle for premium feel.

## NOT reviewed
- Nothing outstanding at contact-sheet/strip level. Some walkthrough steps reviewed at sampled strips, not every 0.1 s; colours described, not hex-sampled.
- Recut scripts were smoke tested separately on a synthetic clip. Transcription, motion render, thumbnail and smart reframe were not fully proven in that test because dependencies were missing.
