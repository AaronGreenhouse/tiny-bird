# "Tiny bird. Living hat." (animated): how the movie was made

This is the animated version of canonical image #13 in the **"Tiny bird"** series. **Status: final** (approved December 8, 2026, on the second draft).

- **Files:**
  - `tiny-bird-living-hat.mp4` (with sound)
  - `tiny-bird-living-hat-silent.mp4`
  - `tiny-bird-living-hat-animation.md` (this description)
- **Based on:** the still `tiny-bird-living-hat.png` and its description `tiny-bird-living-hat.md`. The movie reuses the still's exact drawing: `ascene.py` holds the text of `gen13/scene.py` with the moving parts read from per-frame settings instead of the environment, and executes it for each frame. `build({})` returns the still's SVG text exactly.
- **Scripts:** `scripts/anim13/` (restored to `/home/claude/anim13`; restore `gen13` too). The frames go through Node Playwright. Run `python3 gen13/scene.py` and `node gen13/render.js /tmp/x.png` (from `gen13`) once, for `gen13/inner.svg` and `gen13/page.html`, then `python3 anim13/page.py` once. `python3 anim13/ascene.py` confirms `build({})` equals the still's SVG text, and `python3 anim13/frames.py` confirms the timeline returns the still at 7.0 s. `python3 anim13/dump.py keys 1.85 3.4 4.05 5.2 6.6` then `node anim13/film.js keys` draws check frames; `python3 anim13/dump.py full` then `node anim13/film.js full video.mp4` renders the silent video; `python3 anim13/audio.py` makes `sfx.wav` (needs scipy). Mux with `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest out.mp4`.

## Concept

A cozy scene with no joke at anyone's expense. The girl reads; the bird dozes on her head like a hat. The page turn jostles her, the girl's head dips as she reads down the page and the bird slides toward her forehead, opens one sleepy eye and shuffles back to the top, then fluffs up. Without looking up from her book, the girl reaches up behind her head and gives her forehead a scritch; the bird bows into it, chirring. The hand goes back to the book, and the bird sinks deeper into the girl's hair with a tiny sigh. The caption fades in: "The comfiest nest in the house."

The girl is in on it, so there is no "Huh?" gag (see "Cozy scenes" in the skill's `animation.md`).

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 9.2 seconds long, 276 frames.
- The camera stays still on the still's framing.

## Timeline

| Time | What happens | Sound |
|---|---|---|
| 0.0–1.6 s | Quiet. The girl reads; the bird breathes (body ±1.2% around her feet, 1.7 s period); the cap's bobble sways ±2°. | Sunny room tone, faint far-off birds |
| 1.6–2.1 s | The page turns: it lifts off the far page, narrows to an edge mid-turn and slips behind the near cover. Her head lifts from 10° to 6° to the top of the new page. | A papery flutter and a soft flap |
| 1.85–2.6 s | The bird sways (a damped ±7° wobble around her feet) and re-grips; the bobble swings against it. | Two tiny re-grip taps |
| 2.4–3.4 s | The girl reads down the page: her head dips to 17°. The bird tips forward (lean 4° to 12°) and slides 9 units toward her forehead. | |
| 3.2–3.95 s | One sleepy eye opens (a dot under a heavy lid), she takes two tiny steps back to the top of the head (3 px bob each), and the eye closes. | Two tippy taps |
| 3.95–4.35 s | She fluffs up (body 7% wider, 4% taller); the bobble swings. | A feather ruffle |
| 4.3–4.85 s | Without looking up, the girl's far hand leaves the book, travels behind her torso and rises behind her head, elbow out to the side. | |
| 4.9–5.7 s | Her fingertips scratch the bird's forehead just in front of the crest (three fingers wiggling at 6 Hz). The bird bows her head 24° into it and leans a little forward. | Fingernail scritches; two contented chirrs |
| 5.75–6.25 s | The hand goes back to the book; her head returns to 10°. | |
| 6.35–7.0 s | A tiny sigh: the bird's body sinks 3% and drops 4 px, then settles. | A breathy sigh with a soft falling coo |
| 7.0 s | **The still.** Breathing continues after it. | |
| 7.2–8.0 s | The caption fades in; hold to 9.2 s. | Fade-out over the last 0.8 s |

## How it was made

- **Scene:** `ascene.build(Q)`. Settings: `GT` (the girl's head tilt; the bird is drawn inside the head group and counter-rotated by it, so she stays upright), `FLIP` (page turn 0–1, drawn between the far page and the near pages, so it covers the far page first and goes behind the cover at the end), `BDX`, `BY` (the bird's slide and sink, in the head frame), `WB` (wobble around her feet), `SX`, `SY` (breathing and fluffing; the head rides up with the body), `BL`, `HR` (lean and head angle), `EYE` (0 the happy closed arch; above 0 a sleepy open eye), `CAP` (the cap and bobble swinging about the back of her head), `PAT` (the far arm: 0 on the book, rising behind her torso and head to 1 at the bird's forehead) and `SCR` (the fingers' wiggle phase).
- **The far arm:** shoulder, elbow, hand. It moves behind her torso (hidden) to a point behind her head, then up with the elbow out to the left beyond her hair, so the sleeve shows reaching up and around. The hand's target follows the bird's forehead through every transform (`head_to_local()`). Only the hand (seen from the back, palm and three fingertips) is drawn in front of the bird.
- **Checks:** `ascene.py` (text identical to the still), `frames.py` (the timeline returns the still at 7.0 s), key frames at the page turn, the slide, the open eye, the fluff, the reach and the scritch, and frames pulled from the finished file.
- **Render:** Node Playwright, JPEG frames (quality 92) piped into ffmpeg (`libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`). About 15 s for the full clip.

## Sound design (`audio.py`, 48 kHz)

- **Room tone:** noise low-passed at 300 Hz, with four very faint far-off chirps.
- **Page turn (new):** 0.55 s of noise with sparse crackle through a band that sweeps from about 1.8 kHz up to 4.2 kHz and back as the page lifts and lands (band 0.5–1.6× the centre), then a 60 ms soft flap (300–1500 Hz). RMS about 0.08.
- **Taps:** the approved tippy-tap recipe: two lighter re-grips, then two steps.
- **Feather ruffle:** 0.4 s of 1.5–6 kHz noise with sparse crackle.
- **Scritches:** the "Total bliss" recipe (2.5–7 kHz plus some 0.9–2.5 kHz noise, a stroke on each half wiggle).
- **Chirrs:** the "Total bliss" contented chirr (a soft trill falling from 2.1 to 1.7 kHz), twice.
- **Sigh (new):** 0.55 s: breathy noise (700–3500 Hz, fading) over a soft coo falling from 1500 to 1000 Hz.
- **Mix:** the chirrs and scritches loudest (RMS about 0.09–0.12), the page turn and ruffle next, the sigh soft, the taps crisp (high peak, low RMS). 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

## Feedback

- **Beats:** approved as proposed ("Script looks great").
- **Draft 1:** the girl patted the bird's back twice. Aaron: she shouldn't pet the bird's back; scratch her forehead instead.
- **Draft 2 (final):** forehead scritches, the bird bowing into them, with the scritch sound and two chirrs. Approved: "Awesome. Finalize the whole thing."
