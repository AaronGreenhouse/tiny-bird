# "Tiny bird. Big heart." (animated): how the animation was made

The animated version of canonical image #4 in the **"Tiny bird"** series. **Status: final** (approved November 30, 2026).

- Files: `tiny-bird-big-heart.mp4` (with sound), `tiny-bird-big-heart-silent.mp4`, `tiny-bird-big-heart-animation.md`
- Based on: `images/big-heart/tiny-bird-big-heart.png` (the still), drawn by `scripts/gen4/scene.py` and `room.py`
- Scripts: `scripts/anim4/` (restored to `/home/claude/anim4`)

## Concept

The still is the moment of comfort: on a rainy day the sad girl sits sunk in her beanbag, and the cockatiel on her knee presses the top of her head to the girl's forehead, with one big heart above them. The clip leads up to that moment and lets it land. It starts with the girl sad and the bird watching her, curious; the bird leans in and bows her head to the girl's forehead; the heart floats up from between them and beats; the girl's face softens.

The girl is in the scene, but there is no "Huh?" gag. A joke would cut against the comfort, so the payoff is warmth (the heart and its heartbeat), not comedy. This is the first animation in the series that is tender rather than funny.

## Format

- Square 1080 × 1080, 30 fps, 9.5 s (285 frames), H.264 (`-crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`) with AAC sound at 160 kb/s.
- The camera is still. The last frame is identical to the still (checked in code: `build(params(T_END))` equals `gen4/inner.svg`).

## Timeline

| Time (s) | What happens | Sound |
|---|---|---|
| 0–9.5 | Rain streaks run down the window all the way through (560 px/s, wrapping) | Rain: soft hiss, low wash, sparse drops ticking on the glass |
| 0–0.3 | The girl sits head down (bowed 12°), worried brow, small downturned mouth. The bird stands upright on her knee, leaning 6° away, dot eye on the girl | (fade-in) |
| 0.3–1.75 | A tear wells up in her eye, rolls down her cheek and drops away; she blinks at 0.6 | |
| 1.05, 1.35 | Two small sniffles: her head jolts up a little | Two short nasal sniffs |
| 1.3–2.0 | The bird cocks her head curiously, then blinks | A short questioning chirp, rising |
| 2.0–3.1 | A second tear wells up and rolls to its place in the still | |
| 2.4–4.2 | The bird leans in (−6° → 10°) and bows her head (to 40°) until it meets the girl's forehead; her eye blinks (3.3) and closes into the happy arch. The girl bows from 12° to 18° to meet her | Soft feather rustle |
| 4.2 | Heads touch | A soft, trilled, contented coo |
| 4.4–5.0 | The bird's blush and beak-corner crease come up | |
| 4.6–5.65 | The heart appears just above their heads, small, and grows as it floats up to its place, with a small overshoot | A round bloop and a warm two-note chime (A5, E6) |
| 4.65, 5.15 | Two little nuzzles of her head | A second, softer coo at 5.18 |
| 4.6–6.0 | The girl's brow softens (4.6–5.6), her mouth turns into the still's small softening curve and her blush deepens (5.0–6.0); she blinks at 5.3 | |
| 5.8 / 6.05, 6.85 / 7.1, 8.0 / 8.25 | The heart beats "ba-dum" three times, each pair softer (13 %/9 %, 12 %/8 %, 6 %/4 % bigger) | A low thump per beat |
| 5.6–9.2 | Both breathe gently (the bird's body sways ±0.8°, the girl's head rises and falls about 1 px), settling to the still | |
| 7.3–8.1 | The caption fades in | |
| 8.1–9.5 | Hold on the still's moment; the rain keeps falling | (0.8 s fade-out) |

## How it was made

- `ascene.py` rebuilds the still's scene from `gen4/scene.py` and `room.py` with per-frame settings: the rain offset, the girl's head angle and height (`GR`, `GDY`), brow (`BROW`, 0 = the still), mouth (`MOUTH`, 1 = the still), eye (`GEYE`), blush, tears (`TEARS`, a list of position, scale and opacity), the bird's body lean (`L`), head offset and angle (`HX`, `HY`, `HR`), eye (`dot`, `blink`, `happy`), blush, beak crease, and the heart (`HEART`: x, y, scale, opacity). `build()` with no settings reproduces the still byte for byte. The rain streaks are regenerated from the still's random sequence (seed 11) and slid along their own slant.
- `frames.py` is the timeline (time → settings). The rain offset is zero on the last frame, so the last frame is the still.
- The start pose: the bird leans 6° away from the girl with her head at `translate(-27 -2) rotate(4)`, so there is a clear gap between her beak and the girl's face. A first try started with her head upright at `translate(0 0)`, and her beak poked the girl's nose.
- The heart first rose from between the two faces at full size and covered her crest. It now starts just above their heads at 12 % size and grows as it rises.
- Key frames checked: 0.0, 1.1, 1.6, 1.7, 2.9, 3.3, 3.5, 4.3, 4.7, 4.9, 5.2, 5.85, 5.9 and the last frame.
- Render: `film.py` loads `page.html` (from `gen4/page.html`, with `id="cap"` on the caption) in Playwright with the system Chrome, swaps the SVG per frame, sets the caption opacity, and pipes JPEG frames (quality 92) into ffmpeg.

## Sound design

All synthesized in `audio.py` (numpy/scipy, 48 kHz):

- **Rain on the window (new):** noise band-passed to 900–6000 Hz with a slow 0.23 Hz swell (RMS about 0.023 overall with the wash), noise low-passed at 280 Hz for the wash, and about 22 drops a second: 12 ms clicks (4th-order high-pass at 2.5 kHz, decay 900/s) with a faint 2.5–4.2 kHz ring.
- **Sniffles (new):** 0.2 s and 0.16 s nasal inhales, noise band-passed to 900–4200 Hz plus a little 300–900 Hz, swelling and fading.
- **Questioning chirp:** the approved peep recipe, short (0.12 s) and rising 2.6 → 3.5 kHz (as in "Fluff factory").
- **Feather rustle:** 1.7 s of 1.5–6 kHz noise with sparse crackle, very soft (RMS about 0.04).
- **Coo (new):** her soft contented chirr: a 0.42 s tone gliding 1.7 → 2.1 → 1.7 kHz with a 7 Hz vibrato, 2nd and 3rd harmonics, and a 24 Hz amplitude trill (RMS about 0.16). A softer 0.3 s one follows the second nuzzle.
- **Heart appears (new):** the "Mighty dreams" bloop (300 → 680 Hz, 0.12 s) and a warm two-note chime: sines at 880 Hz and 1318.5 Hz, 0.18 s apart, decaying over about 1.5 s.
- **Heartbeat (new):** each beat a 0.22 s thump: a sine falling 62 → 44 Hz with 2nd and 3rd harmonics (so small speakers carry it), decay 22/s, plus a soft low-passed click. Its loudness follows the heart's pulse size. It is the loudest sound (peak 0.89, RMS about 0.16).
- **Mix:** the heartbeat and the chirp are loudest, the coo next, the sniffles and chime softer, the rain a quiet bed throughout. 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

## How it was refined

1. The beats were proposed first: a rainy start, the lean in, the hug with the heart, and the caption. No "Huh?" gag, so the comfort isn't undercut.
2. Key frames showed the bird's beak touching the girl's nose at the start, so the bird now starts leaning away; the heart was changed to grow as it rises instead of covering her crest.
3. The sniffles were turned down to sit under the chirp.
4. Approved as the first draft.

## Re-render

```
sh restore.sh                          # needs gen4 and anim4
python3 /home/claude/anim4/page.py     # once
python3 /home/claude/anim4/film.py keys 0.0 1.7 2.9 4.3 4.9 5.85 9.4667
python3 /home/claude/anim4/film.py full video.mp4
python3 /home/claude/anim4/audio.py    # sfx.wav
ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest tiny-bird-big-heart.mp4
```
