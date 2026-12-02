# "Tiny bird. Senior reviewer." (animated): how the animation was made

The animated version of canonical image #2, "Tiny bird. Senior reviewer." **Status: final** (approved November 30, 2026).

- Files: `tiny-bird-senior-reviewer.mp4` (with sound), `tiny-bird-senior-reviewer-silent.mp4`, `tiny-bird-senior-reviewer-animation.md`
- Based on the still `images/senior-reviewer/` (artboard `canvas/ReviewerDay.dc.html`)
- Scripts: `scripts/anim2/` (restored to `/home/claude/anim2`)

## Concept

The man types away in his sunny home office while the cockatiel, in her tiny reading glasses, reviews every line from the back of his chair. After each new line she gives a small disapproving "hm" and leans in a little closer. Finally she leans all the way over his head. He glances up ("?", "Huh?"), and she answers with one sharp "peep!", crest up, as the bug line on his screen lights up orange. He turns back to the screen and the picture lands exactly on the still. She has notes.

## Format

- Square 1080 × 1080, 30 fps, 9.0 s, 270 frames. H.264 (crf 18, yuv420p, faststart) with AAC 160 kb/s sound.
- The camera is still. The last frames are pixel-identical to the canonical still (checked by image difference).

## Timeline

| Time (s) | What happens | Sound |
|---|---|---|
| 0–0.3 | Calm. She stands nearly upright on the chair back (lean 6°), face toward the screen; the code ends at line 10 with a blinking cursor. | Sunny room tone, two faint far-off bird chirps |
| 0.3–0.9 | He types line 11 (the green bar grows), his forearm dipping on each keystroke. | Keyboard clacks, about 11 a second |
| 1.0 | She nods with a small beak-open "hm" and leans to 13°. | "hm" |
| 1.15–2.2 | He types line 12. | Clacks |
| 2.3 | "hm", lean to 21°. | "hm" |
| 2.45–3.4 | He types line 13. | Clacks |
| 3.5 | "hm", lean to 26°. | "hm" |
| 3.6–4.25 | She leans all the way in over his head, into the still's 42° lean, her head counter-turned so her face stays on the screen. | Soft chair creak |
| 4.35 | The "Huh?" gag: his head tips up 5°, his brow lifts, his eye glances up, and a "?" pops in above his head. | "Huh?" |
| 4.95 | Payoff: a quick jab toward the screen, beak wide open, crest swinging up 16°. The bug line's highlight pops in (flaring to 45% and settling at the still's 28%), and the cursor jumps onto it. | Her sharp "peep!" (loudest) |
| 5.3–5.65 | He turns back to the screen; the "?" fades out. The scene now matches the still. | |
| 6.6–7.4 | The caption fades in. Hold to 9.0. | Fade-out over the last 0.8 s |

## How it was made

- `page.py` cuts the still's SVG out of `canvas/ReviewerDay.dc.html` into `still_inner.svg` and writes `page.html` (local fonts, caption with `id="cap"`).
- `ascene.py` `build(p)` edits the still's SVG text per frame; with no settings it reproduces the still. Settings:
  - `TL` lines typed (0–3) of the last three code lines (y = 548, 562, 576); `CUR` cursor on the bug line; `BLINK`; `HL` highlight opacity;
  - `HT` the man's head tilt (rotated about the neck, (−13, 56) in the head's frame), `EY` eye glance, `BR` brow lift, `TY` forearm dip per keystroke (rotated about the elbow, (404, 702));
  - `L` her body lean (still: 42) and `H` her head turn (still: −49); the timeline keeps `L + H = −7` so her face always points at the screen, plus a 9° nod per "hm" and a 4° jab on the peep;
  - `BK` beak open (lower beak rotates down 38°, upper beak up 14°, dark mouth); `CR` crest lift; `DY` a 1.2 px idle bob while she's upright; `QM` the "?" (Space Grotesk 700, #262b40, at (508, 452)).
- `frames.py` is the timeline (`LINES`, `KEYS`, `CHIRPS`, `LEAN`, `HUH`, `PEEP`, `BACK`, `CAP`).
- Check frames: 0.1, 2.32, 4.0, 4.45, 4.98 and 9.0 s. The beak and crest were enlarged after the first check because the open beak didn't read at her 50% scale.
- Render: `python3 anim2/film.py full video.mp4` (Playwright with `/usr/bin/google-chrome`, JPEG q92 frames piped to ffmpeg).

## Sound design (`audio.py`)

- **Room tone:** noise low-passed at 300 Hz, plus two very faint 3.6–4.5 kHz bird chirps outside.
- **Keyboard clacks (new):** 35 ms: noise high-passed at 1.8 kHz (decay 1600/s), a soft 350–1200 Hz plastic body (decay 260/s) and a faint 1.1–1.5 kHz ring, one per keystroke. Kept light (peak about 0.35, RMS about 0.01).
- **"hm" (new, her disapproval):** the peep recipe pitched down into two short falling notes: 70 ms around 2.35 kHz, a 25 ms gap, then 90 ms falling from about 2.2 to 1.8 kHz. RMS about 0.16.
- **Chair creak:** the Mighty dreams recipe, softer.
- **"Huh?":** the approved recipe (RMS about 0.28).
- **"peep!":** the peep recipe, brighter and sure: 0.15 s from 2.9 kHz rising about 1 kHz, 30 Hz vibrato. The loudest sound (RMS about 0.5).
- **Mix:** 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

## Refinement

- The beats were proposed and built in one pass; Aaron approved the first draft as final ("Fantastic").
