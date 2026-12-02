# "Tiny bird. Kitchen timer." (animated): how the movie was made

This is the animated version of canonical image #10 in the **"Tiny bird"** series. **Status: final** (approved December 1, 2026, on the first draft).

- **Files:**
  - `tiny-bird-kitchen-timer.mp4` (with sound)
  - `tiny-bird-kitchen-timer-silent.mp4`
  - `tiny-bird-kitchen-timer-animation.md` (this description)
- **Based on:** the still `tiny-bird-kitchen-timer.png` and its description `tiny-bird-kitchen-timer.md`. The movie reuses the still's exact drawing: `page.py` cuts everything drawn before the bird out of `gen10/scene.py` into `room.svg`, and `ascene.py` draws the bird (with `bird()` from `gen10/birdfn.py`), the girl and the burst on top.
- **Scripts:** `scripts/anim10/` (restored to `/home/claude/anim10`; restore `gen10` too). `python3 anim10/page.py` once; `python3 anim10/check.py` confirms that `build(STILL)` matches the still (0 pixels different); `python3 anim10/frames.py` confirms the timeline hits `STILL` exactly at 6.1 s; `python3 anim10/film.py keys 0.42 2.3 4.65 5.5 6.1 7.17 7.8 9.7` draws check frames; `python3 anim10/film.py full video.mp4` renders the silent video; `python3 anim10/audio.py` makes `sfx.wav`; then mux with `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest out.mp4`.

## Concept

She is the kitchen timer. The girl steps away from the breakfast table, and the clock on the wall ticks off the seconds while the bird winds up a notch on every tick. On the fourth second she "goes off": "WHEEEP?!". The girl was already on her way back with her scrambled eggs, and the bird is instantly calm and innocent again. The timing keeps the subline honest: the girl is gone (1.6 s) to the scream (5.6 s) for exactly four seconds.

There is no "Huh?" gag: the girl is in on it, and the joke is the bird's over-reaction, not anyone's late notice.

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 9.8 seconds long, 294 frames.
- The camera stays still on the still's framing.

## Starting and ending states

- **Start:** the girl has just stood up from her pushed-back chair and is facing left, empty-handed; the bird stands calm (lean 4°, beak shut, crest relaxed), bending to her millet. No burst.
- **6.1 s** matches the still exactly: the contact-call pose, the shriek lines, the burst and the girl at the left edge mid-stride with her eggs.
- **End:** the bird calm and upright with her crest relaxed; the girl stopped a little further in (x ≈ 150), glancing down at her; the caption showing.

## Timeline

| Time | What happens | Sound |
|---|---|---|
| 0.0–1.65 s | The girl walks out to the left (mirrored, empty-handed, arm swinging, a small bob, about 1 stride a second). The bird dips to her millet three times (0.3, 0.75, 1.2 s; lean 40°, head bowed 62°). | Morning room tone with faint birds outside; the girl's soft footsteps fading; two tiny seed crunches per dip |
| 1.6–2.45 s | She's gone. The bird straightens and looks toward the doorway (lean 6°, head −8°, crest up a touch). At 2.15 s a little head tilt and beak part: "peep?". | The first, quiet tick; a questioning peep rising 2.6→3.5 kHz |
| 2.6, 3.6, 4.6 s | Each tick winds her up: lean +5.5°, crest +0.25 of the way up, head lifting, with a small jolt (3° damped). On the 2nd and 3rd tick she gives an anxious peep (beak parting). | Tick… tock… tick…, louder each time; anxious peeps, higher each time |
| 5.35–5.6 s | A breath in: she draws back a touch (lean 16°), crest fully up, beak starting to open. | A short breathy inhale |
| 5.6 s | WHEEEP?!: she snaps into the still's pose with a small overshoot (0.14 s), the shriek lines appear and the burst pops in with an overshoot (0.18 s). A small head buzz (±1.6 px at 18 Hz, zero at 6.1 s). | The contact call: a rising "wheee" whistle (2.3→3.3 kHz, 0.5 s) jumping to a sharp "EEP?" (3.7 kHz, lifting at the end), 0.84 s, the loudest sound |
| 5.3–6.1 s | The girl walks back in from the left with her plate of eggs, at a steady 160 px/s; her legs lock to the still's exact pose at 6.1 s. | Her footsteps, in step with her stride |
| 6.1 s | **The still.** | |
| 6.45–6.8 s | Instantly innocent: beak shut, shriek lines off, the burst shrinks away, crest down, lean back to 4°. The girl walks on a few steps and slows to a stop (by 7.4 s). | |
| 7.05–7.4 s | One more innocent dip to the millet. The girl glances down at her (head tilt 4°→9°). | Two seed crunches |
| 7.6–8.25 s | A happy closed eye (the arch). | A soft contented chirr (2.1→1.7 kHz) |
| 8.0–8.8 s | The caption fades in; hold to 9.8 s. | Faint birds outside; fade-out over the last 0.8 s |

## How it was made

- **Scene:** `ascene.build(p)` = `room.svg` + bird + girl + burst. Bird settings: `lean`, `hr`, `hx`, `hy`, `beak`, `crest`, `shriek`, `eye`; feet fixed at the still's (816, 736), scale 0.5, facing left. Girl settings: `gx`, `gy`, `face` (−1 walking out, +1 walking in), `plate`, leg angles `lf`/`ln`, foot tilt `ft`, arm swing `arm`, head tilt `ghr`, `gvis`. Burst: `burst` (scale around its centre; the pointer stays aimed at her beak).
- **Poses (in `frames.py`):** CALM (lean 4), NIB (lean 40, head 62°, pushed (−18, 54), beak 0.2), LOOK (lean 6, head −8°), CALL = the still. A first nibble pose (lean 26) didn't reach the plate; lean 56 made her lie flat; lean 40 with the head pushed down works.
- **Walking:** legs ±12–13° on a sine stride (1.05 strides a second), the forward foot tilting, a 3 px bob; when she arrives the legs blend to the still's exact angles within ±0.25 s of 6.1 s.
- **Checks:** `check.py` (0 pixels different from the still), `frames.py` (no difference from `STILL` at 6.1 s), key frames at 0.42, 0.8, 1.25, 2.3, 4.65, 5.5, 6.1, 7.15, 7.17, 7.8 and 9.7 s, and frames pulled from the finished file at 1.0, 3.7, 5.65, 6.1 and 8.9 s.
- **Render:** Playwright with the system Chrome, JPEG frames (quality 92) piped into ffmpeg (`libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`), about 15 s for 294 frames.

## Sound design (`audio.py`, 48 kHz)

- **Room tone:** noise low-passed at 300 Hz, with faint far-off bird chirps (3.5–4.7 kHz) near the start and end.
- **Footsteps (new):** soft shoe soles on wood: 90 ms of noise low-passed at 380 Hz (decay 55/s) plus a light 1.2–4 kHz scuff, one per half stride, in step with her legs.
- **Seed crunches:** the "Chief inspector" nibble recipe, shorter (30 ms, 1.8–7 kHz, a little crackle and a faint ring), two per dip.
- **Peeps:** the "Mighty dreams" recipe: a questioning rise (0.13 s, 2.6→3.5 kHz) and two anxious peeps (0.11 s from 2.9 and 3.15 kHz, rising 0.5–0.6 kHz).
- **Clock ticks (new):** 50 ms: a click high-passed at 1.5 kHz (4th order, decay 900/s), a 500–1400 Hz body and a faint ring alternating 3.3 / 2.7 kHz (tick, tock), gains 0.35, 0.55, 0.75, 0.95.
- **Breath:** 0.22 s of 1.5–6 kHz noise swelling in.
- **WHEEEP?! (new, her contact call):** "whee" 0.5 s rising 2.3→3.3 kHz, a tiny break, then "EEP?" 0.34 s at 3.7 kHz sagging and lifting at the end; harmonics 2–4, a 24 Hz vibrato, a slow random pitch drift and 2–7 kHz grit. RMS about 0.44, the loudest sound.
- **Contented chirr:** the "Total bliss" recipe (0.4 s, 2.1→1.7 kHz, 26 Hz flutter).
- **Mix:** the WHEEEP (RMS 0.44) well above the peeps (about 0.17), the ticks crisp (peak 0.71, RMS 0.04), the chirr softer (0.06), footsteps and crunches light (0.01–0.02), the room tone underneath. 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

## Feedback

Aaron approved the first draft. He checked that the timing kept faith with the "four whole seconds" subline: the girl leaves at 1.6 s and the call goes off at 5.6 s.
