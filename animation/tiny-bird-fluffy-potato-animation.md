# "Tiny bird. Fluffy potato." (animated): how the movie was made

This is the animated version of canonical image #15 in the **"Tiny bird"** series. **Status: final** (approved December 20, 2026, on draft 2) (December 20, 2026).

- **Files:**
  - `tiny-bird-fluffy-potato.mp4` (with sound)
  - `tiny-bird-fluffy-potato-silent.mp4`
  - `tiny-bird-fluffy-potato-animation.md` (this description)
- **Based on:** the still `tiny-bird-fluffy-potato.png` and its description `tiny-bird-fluffy-potato.md`. The movie reuses the still's exact drawing: `ascene.py` executes `gen15/scene.py` in segments (the room, counter and props, the pan, the back of the bowl, the front of the bowl) once, and redraws only the pan's wedges and steam, the bird and the girl per frame. `build({})` matches the still's render pixel for pixel (checked: 0 pixels different), and at 6.9 s the timeline returns exactly the still.
- **Scripts:** `scripts/anim15/` (restored to `/home/claude/anim15`; restore `gen15` and `lineup` too). The frames go through Node Playwright. Run `python3 anim15/page.py` once (it renders the still and writes `page.html`). `python3 anim15/dump.py keys 1.3 2.45 2.58 3.3 6.6` then `node anim15/film.js keys` draws check frames; `python3 anim15/dump.py full` then `node anim15/film.js full video.mp4` renders the silent video (about 11 s); `python3 anim15/audio.py` makes `sfx.wav` (needs numpy and scipy). Mux with `ffmpeg -i video.mp4 -i sfx.wav -c:v copy -c:a aac -b:a 160k -shortest out.mp4`.

## Concept

A heist with the "Huh?" gag. The pan of fried potatoes sizzles on the counter while the girl, her back turned, hums a little tune with her eyes shut. The bird, fluffed up in the bowl of potatoes, opens one eye, flicks her crest up, turns, hops out onto the worktop, leans into the pan and plucks a fried wedge. She hops back into the bowl, wriggles down, fluffs up into a potato and shuts her eyes. The girl turns round and, still humming with her eyes shut, reaches into the bowl by feel. The bird's contented chirr gives her away: the girl looks down, freezes, "?" and "Huh?" (the still). Then, right in front of her, the bird crunches the wedge down, gulps and chirrs, and the caption fades in.

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 9.6 seconds long, 288 frames.
- The camera stays still on the still's framing.

## Timeline

| Time | What happens | Sound |
|---|---|---|
| 0.0–1.0 s | The girl faces left (mirrored about her feet), arm hanging, eyes shut, head bobbing to her tune. The bird sits fluffed in the bowl, eyes happily shut, no wedge yet; the pan has one extra wedge on top. Steam drifts. | Room tone, the pan's sizzle, the girl's hum (ten notes, 0.15–4.7 s) |
| 1.0–1.55 s | Her eye opens (awake dot under a raised brow); her crest flicks up (−8° to +12°), her head rises out of the fluff and she slims down a little. | A quiet "prrp?" at 1.1 s |
| 1.55 s | She turns to face the pan. | A feather ruffle |
| 1.75–2.2 s | She hops out over the rim (an arc 90 px high) to the worktop by the pan, slimming to her normal shape, tail swinging down to 40°. Drawn in front of the bowl once clear of the rim. | A wing whoosh, two toe taps on landing |
| 2.28–2.9 s | She tips in (lean 40°, head 25° more) so her beak meets the extra wedge, plucks it (2.58 s) and straightens up with it hanging from her beak. | A "tik" and a spit of sizzle at 2.58 s, two toe taps |
| 2.98–3.52 s | She turns and hops back into the bowl. | A ruffle, a whoosh, a soft feathery "fmp" and a knock of potatoes |
| 3.56–4.42 s | She wriggles down (±6°, 4 Hz, dying away), fluffs up, sinks her head into the fluff and lays her tail back across the pile; her eye half closes, then shuts happily. | A swelling feather rustle, another potato knock |
| 4.85–5.85 s | The girl turns round (facing right), eyes still shut, still humming, and reaches into the bowl: her arm moves from hanging to the still's reach. | A sleeve rustle |
| 6.0 s | The bird gives a contented chirr. | Chirr |
| 6.18–6.66 s | The girl's eyes open wide, brows up, mouth an "o", head tipping 6° to the bowl; the "?" pops in (6.5 s, scaling up over 0.16 s). | "Huh?" (pitched up for her) at 6.4 s |
| 6.9 s | **The still.** | |
| 7.1–7.76 s | Right in front of her, the bird slurps the wedge into her beak (it shortens toward the beak), a small head bob on each crunch, then a gulp (head dips 5 units). | Three crunches (7.14, 7.34, 7.54 s), a gulp at 7.76 s |
| 7.98 s | A last happy chirr. | Chirr |
| 8.15–8.95 s | The caption fades in and holds to the end. | Fade-out over the last 0.8 s |

## How it was made

- **Settings (`frames.py`):** `T_STILL` 6.9; the bird's feet in the bowl (604, 600) and on the worktop (724, 662), found with `beak_tip()` so that her beak meets the extra wedge (pan x − 44, y − 20) at lean 40° and head 25°. The girl's hanging arm comes from the lineup's arm (elbow and wrist at −0.615 H and −0.485 H), her reach from the still.
- **The bird (`ascene.bird()`):** `PUFF` blends her between her normal shape (reference body, belly, wing and wing patch) and the still's fluffed shape, number by number. `HD` sinks the head, `HTILT`, `HR` and `CR` turn the head and crest, `TR` and `TS` swing and lengthen the tail, `LEAN` tips her round her feet, `WIG` wriggles her, `FACE` turns her, `FEET` and `TUCK` show and lift her feet, `EYE` is happy, half or open, `FRY` is how much of the wedge still hangs from her beak, and `LAYER` puts her between the potatoes (in the bowl) or in front of the bowl (out of it).
- **The girl (`ascene.girl()`):** `GFACE` mirrors her about her feet, `GEXP` swaps her face between humming (eyes shut, a small closed smile) and the still's double take, `GT` tilts her head, and `ELX`, `ELY`, `HX`, `HY` and `HA` place her arm and hand. `Q` is the "?" (opacity and scale).
- **Ambient:** the steam wisps sway (`STEAM`, 0.8 cycles a second, zero at the still).
- **Checks:** `build({})` against the still's render (0 pixels different); key frames at 0.5, 1.3, 1.9, 2.45, 2.7, 3.3, 3.9, 5.4, 6.6 and 7.4 s. The first key frames showed her tail hanging through the worktop when she stood on it; it now swings to 40° while she's out of the bowl.
- **Render:** `dump.py` writes each frame's SVG and caption opacity; `film.js` loads `page.html` once, swaps them in and pipes JPEGs (quality 92) into ffmpeg (`-crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`).

## Sound design (`audio.py`)

- **Sizzle (new):** a steady hiss of noise band-passed to 2.5–9 kHz, swelling gently at 0.37 Hz, plus about 900 tiny crackles (1–4 ms bursts, 1.8–9 kHz). A quiet bed under everything. When she plucks a wedge, a 0.25 s spit of the same hiss.
- **Humming (new):** the girl hums a ten-note tune (D, E, F♯, E, D; D, E, G, F♯, E) with the closed-mouth voice from "Stealth master" (`voice()`, a nasal murmur at 300 Hz with weak upper formants), low-passed at 2.5 kHz. RMS about 0.12.
- **"Huh?":** the approved recipe, pitched up for the girl (190 → 310 Hz, formants 700, 1250, 2600 Hz). The loudest sound (RMS about 0.23).
- **Her sounds:** "prrp?" and two contented chirrs (the peep recipe with a 28–38 Hz trill, about 2.2–2.5 kHz), the beak "tik" (2.6 kHz), three crunches (eleven dry 1.8–7 kHz crackles each) and a gulp (a sine falling 520 → 260 Hz).
- **Movement:** feather ruffles (1.5–6 kHz), wing whooshes (the "Mighty dreams" wingbeat, quieter), tippy taps, the "fmp" of landing in the potatoes with a low knock of potatoes shifting (a 170–210 Hz thump), a swelling feather rustle for the fluff-up, and a 300–2500 Hz sleeve rustle as the girl turns.
- **Mix:** "Huh?" loudest, then the chirrs and the hum, the whooshes and rustles next, the crunches crisp, the sizzle underneath. 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

## Refinements

- Draft 1 (December 20, 2026).
- Draft 2: the girl's hand replaced, in the still and the movie, by the series' approved hand from "Pure dinosaur" (Aaron found the first one odd). Hanging at her side it points down along her arm (`HA` 0); reaching, it tips 45° down toward the bowl.
