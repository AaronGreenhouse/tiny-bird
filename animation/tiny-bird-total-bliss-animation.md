# "Tiny bird. Total bliss." (animated): how the animation was made

The animated version of canonical image #3, "Tiny bird. Total bliss.". **Status: final** (approved November 30, 2026).

- Files: `tiny-bird-total-bliss.mp4` (with sound), `tiny-bird-total-bliss-silent.mp4`, `tiny-bird-total-bliss-animation.md`
- Based on: `images/total-bliss/` (the still), made by `scripts/gen3/scritch.py`
- Scripts: `scripts/anim3/` (restored to `/home/claude/anim3`)

## Concept

The girl scratches the bird's head while she perches on her forearm. The bird melts into a bow, eyes closed and blushing, and a first heart floats up. Then the girl lifts her hand away. The bird's head pops up, her eye snaps open, her crest flicks up and she chirps a question. She bumps her head up into the girl's fingers twice ("don't stop"), the girl smiles a little wider and the hand comes back. The bird sinks even deeper into the bow, landing exactly on the still's pose as the three hearts rise into their places in the still. The caption fades in while the scritches slow down.

There's no "Huh?" gag: the bird isn't up to mischief, and the girl is in on it from the start. The comedy is the bird's demand for more, which is what the subline says ("Right there. Don't stop. Never stop.").

## Format

- 1080 × 1080, 30 fps, 9.0 s (270 frames), H.264 (`-crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`), AAC 160 kbps.
- The camera stays still. The caption is hidden at the start.

## Timeline

| Time (s) | What happens | Sound |
|---|---|---|
| 0–0.85 | The girl's fingers scritch the back of the bird's head (a small circle, 3.2 a second). The bird is fairly upright, eye open (dot). | Sunny room tone, faint birds outside, soft scritches |
| 0.85–1.5 | Her eye drifts shut (a relaxed line). | Contented chirr at 1.0 s |
| 1.5–2.7 | Happy arch eye, blush and beak crease fade in, and she sinks into the bow (from 32% to 80% of the still's bow). The girl blinks at 2.1 s. | Scritches |
| 2.55–3.9 | The first small heart rises up and to the right, and fades as the hand lifts. | A soft bloop at 2.6 s |
| 3.6 | The hand lifts about 20 px away. Her head pops up to nearly upright in 0.12 s, the eye snaps open, blush gone, crest flicks up 16°. | A tiny crest rustle, then a rising questioning chirp (the loudest sound) |
| 4.2 | One blink. | |
| 4.45, 4.85 | Two head bumps up into the lifted fingers (head up 22 px, forward a little, body leaning in 3°). The hand gives slightly. The girl's smile widens. | A soft feathery "fmp" with each bump, then a short "more!" peep |
| 5.15–5.45 | The hand comes back down onto her head and the scritching restarts. | Scritches |
| 5.6–6.3 | Her eye closes again, then the happy arch, blush and crease return. | A second, softer chirr at 6.0 s |
| 5.3–7.3 | She sinks all the way into the still's bow (head translate(76 128) rotate(62)). | Beak grind from 6.2 s to the end |
| 5.75, 6.15, 6.55 | The three hearts pop out of her head and rise into their places in the still, each in about 0.9 s, growing from 30% with a small overshoot, then bobbing ±2.5 px. | A soft bloop for each, rising in pitch |
| 6.8 | The girl blinks. | |
| 7.5–8.3 | The caption fades in. The scritches slow to 40%. | Beak grind, fading out over the last 0.8 s |

## How it was made

- `ascene.py` runs the still's own scene script (`gen3/scritch.py`), keeps its list of elements and swaps only the moving ones each frame: the far (scratching) arm, the hand and fingertips, the bird (body lean, head transform, crest angle, eye, blush, crease), the girl's eye (blink) and smile, and the hearts. `build(STILL)` reproduces the still exactly: `check.py` renders both and compares them, with 0 pixels different.
- The head pose is a blend between an alert pose (`translate(88 30) rotate(4)`, sitting on her leaning body) and the still's bow (`translate(76 128) rotate(62)`), driven by one "bow" setting.
- The girl's fingertips follow a point on the top and back of the bird's head: the still's offset (−36, −54 in the bird's frame) turned 40% as much as the head, so the hand stays on top of her head when she's upright. The elbow follows the hand by about 40%.
- Scritching: the hand circles ±3.2 × ±2.2 px at 3.2 Hz, the three fingertips wiggle out of phase by ±2.2 px, and her head rocks ±1.6° with the hand (she leans into it).
- `frames.py` is the timeline. Key frames checked: 0.0, 1.2, 2.9, 3.8, 4.55, 4.58, 5.6, 6.3 and 8.9 s. The first check showed the hand resting on her back instead of her head when she was upright, which the contact point fix above solved.
- Render: `film.py` (Playwright with `/usr/bin/google-chrome`), loading `page.html` (the still's render page with `id="cap"` on the caption), JPEG frames at quality 92 piped into ffmpeg.

## Sound design (`audio.py`, 48 kHz)

- **Room tone:** noise low-passed at 300 Hz (amplitude 0.02), with four very faint far-off bird chirps (3.5–4.7 kHz, 70 ms).
- **Scritches (new):** soft fingernail-in-feathers noise, 2.5–7 kHz plus half as much 0.9–2.5 kHz, shaped by |sin|³ of the hand's circle (one stroke per half turn) and by the scratching amplitude, so it stops when the hand lifts and slows at the end. RMS about 0.03.
- **Contented chirr (new):** a soft, low trill: a tone gliding 2.1→1.7 kHz (weak 2nd harmonic) with a 26 Hz flutter, 0.42 s (and a softer 0.36 s one at 6.0 s).
- **Heart bloops:** the "Mighty dreams" bubble bloop, quieter (gain 0.14): 90 ms sines gliding up, 380→760 Hz for the first heart and 420→820, 500→950, 580→1100 Hz for the three.
- **Questioning chirp:** the peep recipe, short (0.13 s), rising 2.6→3.55 kHz, after a 0.12 s crest rustle (1.5–6 kHz). The loudest sound (RMS about 0.45).
- **Head bumps (new):** 0.11 s feathery "fmp": noise band-passed to 150–700 Hz under a sine-squared envelope, with a quick 2–6 kHz rustle. Then a 90 ms "more!" peep (2.9 kHz base).
- **Beak grind (new):** tiny 4 ms scrapes (noise decaying at 900/s, band-passed to 2.5–8 kHz), about 24 a second with ±20% timing jitter, swelling in soft bursts at 0.9 Hz. RMS about 0.04.
- **Mix:** the questioning chirp is loudest, then the "more!" peep and the chirr (about 0.17–0.29), the bumps and bloops (about 0.11), then the scritches and the grind (about 0.03–0.04). A 0.3 s fade-in and 0.8 s fade-out, with a final peak of 0.89.
- Muxed with `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest`.

## How it was refined

- The beats were proposed first and approved as built; the first draft was approved with no changes ("finalize").
