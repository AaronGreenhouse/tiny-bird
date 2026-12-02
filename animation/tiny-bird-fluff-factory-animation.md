# "Tiny bird. Fluff factory." (animated): how the movie was made

This is the animated version of canonical image #9 in the **"Tiny bird"** series. It is the series' fifth animation. **Status: final** (approved November 29, 2026).

- **Files:**
  - `tiny-bird-fluff-factory.mp4` (with sound)
  - `tiny-bird-fluff-factory-silent.mp4`
  - `tiny-bird-fluff-factory-animation.md` (this description)
- **Based on:** the still `tiny-bird-fluff-factory.png` and its description `tiny-bird-fluff-factory.md`. The movie reuses the still's exact drawing: the girl's sunny room, the cage with its play top, and her normal, slightly fuller body (`BODY=A`).
- **Scripts:** `scripts/anim9/` (restored to `/home/claude/anim9`). `page.py` sets it up, `ascene.py` is the scene with per-frame settings, `frames.py` the timeline, `film.py` the renderer and `audio.py` the sound.

## Concept

She is alone in the scene, so the comedy comes from her (the "Mighty dreams" pattern). She puffs up and gives herself a big shake, throwing a cloud of tiny feathers into the air. She's very pleased with herself while they drift down. Then one tiny feather floats down and lands right on her beak. After an "ah... ah...", she sneezes ("ACHOO!"), which blows the feather off and makes the fluff on the cage top hop. The sneeze is the moment of the still. She sniffs twice and ends content.

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 9.8 seconds long, 294 frames.
- The camera stays still on the still's framing.

## Starting and ending states

- **Start:** the room is clean, with no loose feathers anywhere. She sits smooth on the play-top perch with only her few stray molting feathers, eye open, beak shut, no burst, no ghosts.
- **The sneeze (6.75 s)** matches the still: the same feathers in the same places, the ghosts, the shake arcs, the chevron eye, the open beak, the blast of down and the "ACHOO!" burst. The one difference is that the feather on her beak is being blown off.
- **End:** feathers still drifting and lying on the cage top, the tray, the rug and the floor. She's back in her calm pose with a happy closed eye and a blush, and the caption is showing.

## Timeline

| Time | What happens | Sound |
|---|---|---|
| 0.0–1.5 s | Calm. She sits with a gentle idle head sway and blinks at 0.9 s. | A quiet sunny room tone, and two faint birds chirping far away outside |
| 1.5–2.4 s | She puffs up: her body swells (10% wider, 5% taller, around her feet), her stray feathers bristle out and her crest lifts 14°. | A soft rustle that swells |
| 2.5–4.1 s | The big shake: she rocks ±7° around her feet at 6 shakes a second, with a small side-to-side sway and her head jiggling. Her eye is shut. The two pale ghost copies and the shake arcs are on. Between 2.6 and 3.85 s every feather is thrown out from behind her outline, one by one. Each one flies out to its place in about half a second. | A fast feathery "brrrt" (two pulses per shake) over soft low flaps |
| 4.0–4.8 s | She sleeks back down (puff to 30%), her crest settles, and she smiles: a happy closed eye, a blush and the beak crease from 4.1 to 5.3 s. | A very light, airy shimmer as the fluff drifts |
| 4.0–6.75 s | The feathers drift slowly down with a gentle sway. The ones that end up on the cage top, the tray, the rug and the floor land one by one (4.5–7.4 s). | — |
| 4.85–5.95 s | One small white feather floats down from the top of the window, swaying, and she tips her head up to watch it (−10°). It lands on the tip of her beak at 5.95 s. She blinks in surprise. | A tiny "pff" and a questioning chirp that rises |
| 6.1–6.3 s | "Ah...": her head tips back (−12°), her eye squints, her beak opens a little and her crest lifts. | A breathy, squeaky inhale |
| 6.4–6.65 s | "...ah...": further back (−18°), with her beak wider and her crest higher. | A bigger inhale |
| 6.75 s | ACHOO! Her head jerks forward and down in 0.07 s (16°, as in the still). Her eye becomes the chevron and her beak opens wide. The yellow burst pops in with a small overshoot. The feather on her beak and four more puffs of down blast out toward the burst. Nearby airborne feathers are pushed outward, and the two on the cage top hop. A shudder (±4°, fading) brings the ghosts and arcs back. | A sharp "tch", a squeaky falling "oo" with a puff of air, then a short rustle |
| 7.15–7.55 s | The ghosts and arcs fade out. | — |
| 7.65–7.95 s | She recovers: her head and beak go back to normal and the burst shrinks away. She blinks at 7.8 s. | — |
| 7.9–8.7 s | The caption "Tiny bird. / Fluff factory." with "Achoo! Somebody bring the vacuum." fades in. | — |
| 8.25 and 8.47 s | Two little sniffs (her head dips 4°). | Two short sniffs |
| 8.85 s to the end | A happy closed eye, and the blush fades in. | A contented peep at 8.9 s |

## How it was made

1. **Setup** (`page.py`). The room (everything the still draws before the fluff) is cut from `gen9/scene.py` into `room.svg`. `page.html` is the still's render page, with an id on the caption so its opacity can be set.
2. **The scene script** (`ascene.py`). It rebuilds the still's feathers by replaying the still's random sequence, so each feather has the same colour, curl, size and resting place. Its settings are:
   - `PUFF`: how puffed up she is. It also pushes her stray feathers out.
   - `CREST`: the crest's lift in degrees.
   - `ROT` and `SX`: the shake's rocking and sway.
   - `HR`, `HXo` and `HYo`: the head's angle and jerk.
   - `BEAK`: how far the beak is open, from 0 (her closed reference beak) to 1 (the still's open beak). The lower mandible folds up behind the upper one.
   - `EYE`: `dot`, `shut`, `happy`, `squint` or `chev` (the sneeze chevron).
   - `BLUSH`: the blush and beak crease.
   - `STUCK` and `LAND`: the feather on her beak.
   - `GHOST`, `GOFF` and `ARC`: the ghost copies and shake arcs.
   - `BURST`: the burst's scale.
3. **Feather motion.** Each airborne feather has a drifting path that passes through its place in the still at the moment of the sneeze. It drifts at 11–18 px/s, or 26–33 px/s for the low ones, and at 60% of that on the right side of the scene. After the sneeze it slows to 60% and is pushed away from her head by up to 46 px, less the further away it is. Feathers on the right never drift below y = 752, so the caption stays clear. Each feather leaves from her body's edge, in the direction of its path, growing from 55% to full size. The settled ones fall to their resting places and lie still.
4. **The feather on her beak** follows the beak tip, worked out from the head angle on each frame, so it lands exactly on it.
5. **Key frames** were checked at the puff, mid-shake, the landing on her beak, the "ah", the sneeze and the end. The falling feather was made a little bigger (0.75) so it stands out among the others.
6. **Rendering:** `film.py` loads `page.html` once in Playwright (system Chrome), swaps in each frame's SVG and the caption's opacity, and pipes JPEG screenshots (quality 92) into ffmpeg (`-c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`). The sound is added with `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest`.

## Sound design

Synthesized in `audio.py` (numpy/scipy, 48 kHz):

- **Sunny room tone:** noise low-passed at 300 Hz, very quiet. Two far-off birds outside: 70 ms chirps around 3.5–4.7 kHz, very soft.
- **Feather rustle:** noise band-passed to the given band, plus sparse crackle (random spikes through the same band).
  - **Puff:** 1.5–6 kHz, swelling over 0.7 s (RMS about 0.036).
  - **Shake:** 0.7–5.5 kHz, pulsing at 12 Hz (two pulses per shake cycle), with 150–600 Hz flaps on the same pulse (RMS about 0.06).
  - **After-shudder:** 0.9–5.5 kHz at 16 Hz, fading over about 0.25 s.
- **Drift shimmer:** noise band-passed to 4–9 kHz, gently swelling (RMS about 0.006).
- **Landing on her beak:** a 50 ms "pff" (2–6 kHz noise), then a 0.12 s questioning chirp: the approved peep recipe, rising from 2.6 to 3.5 kHz.
- **"Ah... ah...":** a breathy inhale (1.2–5 kHz noise) with a squeaky voiced edge (a sine with a 2nd harmonic, rising 1.5→2.1 kHz, then 1.6→2.5 kHz for the second, louder one).
- **ACHOO!:**
  - a 40 ms "tch" (3–9 kHz noise, sharp attack);
  - a 0.26 s squeaky "oo" falling from 2.7 to 1.7 kHz, with 2nd and 3rd harmonics and a light 30 Hz vibrato;
  - a puff of air (0.8–4 kHz noise, decaying).

  It's the loudest sound (RMS about 0.3).
- **Sniffs:** two 90 ms puffs of 1.8–6 kHz noise.
- **Contented peep:** the approved "Mighty dreams" peep.
- **Mix:** the ACHOO is loudest, then the "ah"s (RMS about 0.08), the peep and the chirp (about 0.05–0.08), the shake (about 0.06) and the rest light. There's a 0.3 s fade-in and a 0.8 s fade-out, and the final peak is 0.89.

## Refinement

- The beats were proposed first (calm, puff up, shake, drift, a feather on her beak, "ah... ah... ACHOO!", the caption) and built as proposed.
- In the first key frames, the feathers drifted too fast, so at the end of the shake many sat high up at the top of the window. Their speed was lowered (11–18 px/s), and they stay close to their places in the still.
- Aaron approved the first full draft as final.

## How to regenerate it

```
sh restore.sh
python3 anim9/page.py                        # once: room.svg and page.html (runs gen9 if needed)
python3 anim9/film.py keys 2.3 3.1 5.9 6.5 6.85
python3 anim9/film.py full video.mp4
python3 anim9/audio.py                       # sfx.wav, and prints each sound's peak and RMS
ffmpeg -i video.mp4 -i anim9/sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest tiny-bird-fluff-factory.mp4
```
