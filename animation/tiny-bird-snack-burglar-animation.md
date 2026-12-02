# "Tiny bird. Snack burglar." (animated): how the movie was made

This is the animated version of canonical image #6 in the **"Tiny bird"** series. It is the first animation in the series. **Status: final.**

- **Files:**
  - `tiny-bird-snack-burglar.mp4` (with sound)
  - `tiny-bird-snack-burglar-silent.mp4`
  - `tiny-bird-snack-burglar-animation.md` (this description)
- **Based on:** the still `tiny-bird-snack-burglar.png` and its description `tiny-bird-snack-burglar.md`. The movie reuses the still's exact drawing: the same kitchen, the same man and the same masked cockatiel, in the same flat style.

## Concept

The still image comes to life. The cockatiel tiptoes away from the man's lunch with a spaghetti noodle stretched from her beak. She gives it a tug and slurps the whole thing up, then scurries off. Only then does the man look down at his plate, puzzled. The caption fades in at the end.

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 9.0 seconds long, 270 frames.
- The camera is still the whole time: no zooms, pans or cuts.

## Timeline

| Time | What happens | Sound |
|---|---|---|
| 0.0–3.0 s | She tiptoes from about x 668 to x 760, alternating which foot is lifted 4 times a second with a small 4 px bob. The noodle stretches back to the plate. Sauce footprints appear behind her as she passes, and a sauce drip appears on the table at 1.2 s. | A "tok" tippy tap on each step (11 taps) |
| 3.0–3.6 s | The tug: she leans back about 10° and returns, with her head counter-rotated so she keeps looking ahead. | A soft stretchy squeak |
| 3.6–4.4 s | The slurp: the noodle's far end pops off the plate and zips along its own curve into her beak, straightening as it shortens (eased). | A wet, rising slurp, ending in a little pop at 4.38 s |
| 4.6–6.0 s | She scurries on to about x 800, stepping about 7 times a second, and eases to a stop short of the vase. | Quicker tippy taps (9 taps) |
| 5.6–6.4 s | The man's head dips from 14° to 24° toward his plate. | — |
| 6.0–6.4 s | A "?" (Space Grotesk 700, #262b40) fades in above his head. | "Huh?" with a rising, questioning pitch |
| 6.8–7.6 s | The caption "Tiny bird. / Snack burglar." with "Your lunch is now her lunch." fades in. | — |
| 7.6–9.0 s | The scene holds. | — |

## How it was made

1. **Scene script.** The still's scene script was copied and changed to take pose values for each frame:
   - her feet position and bob, body lean and head angle;
   - which foot is lifted;
   - how much of the noodle has been slurped;
   - how far the footprints reach, and whether the drip shows;
   - the man's head tilt and the "?" opacity.

   A timeline function maps each moment to those values, with smoothstep easing on starts and stops.
2. **Key frames first.** Key frames at 1.5, 3.3, 4.0, 6.6 and 8.5 s were drawn and checked before the full render. That check caught her scurrying into the vase, so the scurry was shortened from x 830 to x 800.
3. **Rendering.** Playwright loaded the artboard page once. For each frame it swapped in the new SVG and set the caption's opacity, then took a JPEG screenshot (quality 92). The screenshots were piped straight into ffmpeg (libx264, crf 18, veryfast, yuv420p, faststart).
4. **Checks.** A few frames were pulled from the finished file and checked.

## Sound design

All sounds were synthesized in Python (numpy/scipy) at 48 kHz mono. Sound-effect downloads and text-to-speech voices weren't available. The track was added with `-c:v copy`, so the picture wasn't re-encoded.

- **Tippy taps:** a single short, dry "tok" per step, alternating slightly in pitch for left and right feet.
  - Each tok is high-passed noise (4th-order high-pass at about 1100 Hz, decay about 2100/s) plus a faint ring at about 1.3–1.7 kHz (decay about 750/s).
- **Tug:** a sine squeak that rises and falls between about 900 and 1400 Hz.
- **Slurp:** noise through a resonance that sweeps from about 350 Hz to 2.5 kHz, with a gurgle wobble that speeds up and a rising pop at the end.
- **"Huh?":** a breathy "h" made from noise shaped by the vowel's formants, then a short "uh" vowel (formants about 640, 1190, 2390 and 3300 Hz) from glottal pulses. The pitch rises from 120 to 210 Hz.
- **Mix:** the voice (RMS about 0.19) and the slurp (about 0.09) are loudest. The taps are crisp but light (high peak, RMS under 0.01). The overall peak is 0.89.

## How it was refined

1. **Sound added.** The first version was silent. The user asked for a slurp, "tippy tap" footsteps and a "Huh?" when the "?" appears, and a small tug squeak was added as well.
2. **Tap round 1.** The first taps were soft wooden clicks. The user wanted them more like a mechanical keyboard.
3. **Tap round 2.** A keyboard-style click followed by a clack sounded like horse clip-clops. The fix was a single hit per step, with no low knock.
4. **Tap round 3.** A single high "tik" was too high-pitched. It was lowered in two steps to the final woody "tok".
5. **Mix rebalanced.** Each time the taps changed, the mix was rebalanced so the slurp and the "Huh?" stayed clear.
