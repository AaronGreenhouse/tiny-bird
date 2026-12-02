# "Tiny bird. Chief inspector." (animated): how the movie was made

This is the animated version of canonical image #7 in the **"Tiny bird"** series. It is the series' second animation. **Status: final.**

- **Files:**
  - `tiny-bird-chief-inspector.mp4` (with sound)
  - `tiny-bird-chief-inspector-silent.mp4`
  - `tiny-bird-chief-inspector-animation.md` (this description)
- **Based on:** the still `tiny-bird-chief-inspector.png` and its description `tiny-bird-chief-inspector.md`. The movie reuses the still's exact drawing and zoomed framing of the home office desk.
- **Scripts:** `scripts/anim7/` (`ascene.py` the scene with per-frame settings, `frames.py` the timeline, `film.py` the renderer, `audio.py` the sound).

## Concept

Two things happen at once. The man is busy marking up the page in front of him with his red pen. Meanwhile the cockatiel tears the corner off the page she is standing on and chews it to shreds. He looks up and goes "Huh?" while one small piece is still in her beak. She holds his gaze for a beat, then gulps the last piece down in front of him, very pleased with herself.

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 8.0 seconds long, 240 frames.
- The camera stays still on the still's zoomed framing of the desk.

## Starting and ending states

- **Start:** her page is whole (no torn corner) and her beak is empty. His page is clean, and he is looking down at it with the pen on the paper. The sticky-note pad and its confetti are already there, from an earlier crime. The still's confetti frozen in mid-air is left out, keeping only the bits already on the floor.
- **End:** the same as the still, except her beak is empty and there is a fresh pile of shreds on and around her page. His page has edits on its top half only.

## Timeline

| Time | The man | The bird | Sound |
|---|---|---|---|
| 0.0–3.2 s | Head tilted down 22°, calm brow. He writes six red marks one after another (tick, strike-through, caret, circled word, wavy underline, strike-through), each drawn in 0.33 s. The nib traces each mark, then lifts about 7 px and moves to the next. | — | Soft pen scratching while each mark is drawn |
| 0.6–1.1 s | Writing | She bows: body lean 14° → 36°, head dipped down and forward (`translate(30 70)` in the head frame) and turned to 58°, so her beak reaches the back-left corner of her page. | — |
| 1.1–1.28 s | Writing | Grips the corner. | — |
| 1.28–1.8 s | Writing | Yanks back (lean 36° → 6°, then settles at 14°). The corner tears off at 1.33 s and is in her beak. | A crackly paper *rrrip* at 1.30 s |
| 1.85–3.8 s | Writing, then lifting his pen | Rapid nibbles: her head bobs up to 6° about 6 times a second. At 1.95, 2.25 … 3.75 s (7 bites) the scrap shrinks and a white shred with a red fleck tumbles down onto the desk (0.45 s fall, with sway and spin). The scrap shrinks to 45% of its size. | Crisp nibble crunches, 6 a second, with a bigger snip on each shred |
| 3.2–3.6 s | His pen lifts back to the still's paused pose. | — | — |
| 3.35–3.8 s | His head turns from 22° to 12° toward her and his brow lifts. | Holds, with the small piece still in her beak. | — |
| 3.65–4.0 s | A "?" (Space Grotesk 700, #262b40) pops in above his head. | — | "Huh?" at 3.75 s |
| 4.6–4.9 s | Watching | The gulp: the last piece vanishes (0.12 s) with a quick upward flick of her head. | One last crunch and a little falling-tone swallow |
| 4.8–5.3 s | — | She sits up (lean 10°), pleased: blush and beak-corner smile fade in. | — |
| 5.6–6.4 s | The caption "Tiny bird. / Chief inspector." with "She checked every page. With her beak." fades in. | | — |
| 6.4–8.0 s | The scene holds. | | — |

## How it was made

1. **Scene script.** `ascene.py` is the still's `scene.py` with per-frame settings:
   - the man's head tilt (`HT`), brow (`BR`) and pen-hand offset (`PDX`, `PDY`);
   - how many of his edits are drawn (`MK`). The current mark is drawn part-way with `pathLength="1"` and a stroke dash offset;
   - whether her corner is torn (`TORN`), the scrap's size (`SC`), her body lean and head angle (`L`, `H`) and head dip (`HDX`, `HDY`);
   - her pleased look (`SM`), the falling and landed shreds (`FALL`, `LAND`) and the "?" (`QM`).

   With no settings, it reproduces the still exactly.
2. **The timeline** (`frames.py`) maps time to those settings. The nib follows each mark's own path, so the hand really draws it.
3. **Reaching the corner.** Leaning alone couldn't bring her beak down to the page without laying her flat, so her head also dips down and forward in its own frame (the neck stretches), as in "Total bliss".
4. **Key frames** were checked at the bow, the tear, mid-chew, the "Huh?" and the gulp.
5. **Rendering:** `film.py` loads the artboard page once in Playwright (system Chrome), swaps in each frame's SVG and the caption's opacity, and pipes JPEG screenshots (quality 92) into ffmpeg. The settings are `-c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`, followed by `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest`.

## Sound design

Synthesized in `audio.py` (numpy/scipy, 48 kHz):

- **Pen scratching:** noise band-passed to 2.5–6.5 kHz, with little stroke pulses at about 7 Hz, for each mark's drawing time. Light (RMS about 0.015).
- **Rip:** 0.22 s of noise with random crackle, through a band-pass that rises from 0.9–4 kHz to 2.4–8 kHz, fading slightly. Peak about 0.8, RMS about 0.11.
- **Nibbles:** 35 ms crisp crunches (noise band-passed to 1.8–7 kHz with a fast decay, a little crackle and a faint ring at 2.2–3 kHz), 6 a second with slight timing jitter. Each shred gets a louder snip. RMS about 0.03.
- **Gulp:** one last crunch, then a 0.12 s sine falling from 520 to 260 Hz.
- **"Huh?":** the approved recipe from "Snack burglar" (a breathy h into an "uh" with pitch rising from 120 to 210 Hz), the loudest sound (RMS about 0.25). The mix is normalised to a 0.89 peak.

## How it was refined

1. **Draft 1 (9 s):** he noticed only after the last shred had landed. The person asked for him to look up sooner.
2. **Draft 2 (8 s):** he noticed as she took her last bite. That was still too late.
3. **Draft 3, final:** she stops with a small piece still in her beak, he notices ("?" and "Huh?"), and only then does she gulp the last piece down in front of him. The remaining piece was enlarged from 30% to 45% of the scrap so it reads clearly.
4. **The recurring gag:** the "Huh?" moment (the person busy and unaware, noticing just before she finishes, then her finishing the job in front of them) was made a recurring gag for the series' animations, recorded in `animation.md`.
