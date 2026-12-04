# "Tiny bird. Clean freak." (animated): how the movie was made

This is the animated version of canonical image #11 in the **"Tiny bird"** series. **Status: final** (approved December 4, 2026, on the third draft).

- **Files:**
  - `tiny-bird-clean-freak.mp4` (with sound)
  - `tiny-bird-clean-freak-silent.mp4`
  - `tiny-bird-clean-freak-animation.md` (this description)
- **Based on:** the still `tiny-bird-clean-freak.png` and its description `tiny-bird-clean-freak.md`. The movie reuses the still's exact drawing: `ascene.py` executes the still's own code from `gen11/scene.py` in segments (room, sister, table, plate) and redraws only what moves (the sister's eyes and mug arm, the man's head and fork arm, the mess, the bird, the sparkles, the "?", the butterfly) from per-frame settings.
- **Scripts:** `scripts/anim11/` (restored to `/home/claude/anim11`; restore `gen11` too). `python3 anim11/page.py` once (it renders the still once if `gen11/page.html` is missing); `python3 anim11/check.py` confirms that `build(STILL)` matches the still (0 pixels different); `python3 anim11/frames.py` confirms the timeline hits `STILL` exactly at 7.3 s; `python3 anim11/film.py keys 1.1 1.6 2.5 4.75 5.3 6.4 7.3` draws check frames; `python3 anim11/film.py full video.mp4` renders the silent video; `python3 anim11/audio.py` makes `sfx.wav`; then mux with `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest out.mp4`.

## Concept

Lunch at the kitchen table. The bird has spaghetti sauce on her beak from earlier snack burgling, and she cleans it the way cockatiels do: by wiping her beak on the table, side to side, again and again. The sister sips her tea, eyes on her mug, in her own world. The man eats. Only when the bird pops up spotless and gives a proud "chirp!" does he look up and see the streaks: "Huh?". She gives one last swipe right in front of him, chirps again and sparkles, landing on the still. A butterfly flutters past outside the sliding door the whole time, a small bit of life in the background.

The movie also explains the still for viewers who don't know birds, which was the worry when the still was made: the subline "She wiped her beak on the table. A lot." tells it in words, the animation shows it.

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 9.6 seconds long, 288 frames.
- The camera stays still on the still's framing.

## Starting and ending states

- **Start:** the bird stands at her spot (the still's place, lean 6°) with sauce on her beak and no mess on the table (only her sauce footprints). The man eats with his head down; the sister has her eyes lowered to her mug. No sparkles, no "?".
- **7.3 s** matches the still exactly: the bird proud and spotless with two sparkles at her beak, six streaks of sauce on the table, the man looking at the mess (brow up, "o" mouth), the sister smiling at the bird, the "?" gone.
- **End:** the still, with the caption showing.

## Timeline

| Time | What happens | Sound |
|---|---|---|
| 0.0–0.9 s | Lunch. The man eats (fork dipping on a 1.5 s cycle, chewing). The sister lifts her mug and sips with her eyes shut (0.3–2.3 s). The bird glances down at the table. | Kitchen room tone; the fork clinks on the plate |
| 0.9–1.25 s | She hops a little toward the mess and tips her whole body down to the table (lean about 42–58°), head bowed (about 80–100°) so the side of her beak meets the wood. Her head stays on her shoulders: no neck. | Two tiny toe taps |
| 1.25–4.25 s | Five swipes, 0.6 s each: her head swings side to side along each streak, drawing it out as it goes; a pale ghost head and swish arcs show the motion; the sauce on her beak fades. Between swipes she shuffles her feet a touch to the next streak. The sister sips again (2.9–4.8 s), eyes shut, then back on her mug. | A feathery "fwip" per swipe, a little louder each time; fork clinks at 1.5, 3.0 and 4.5 s; soft tea sips and a quiet "ahh" |
| 1.6–7.0 s | A butterfly flutters past outside the sliding door, left to right in a loopy arc, behind the glass glare and the door's middle frame, gone before the still. | |
| 4.25–4.6 s | She pops up tall, spotless, and hops home. | Toe taps |
| 4.6–4.9 s | A proud "chirp!": beak open (dark mouth, pink tongue), crest flick, head lifted a touch. | "chir-RUP!", the loudest sound |
| 4.75–5.05 s | The chirp makes the man look up: fork stops, head lifts toward the mess, brow up, "o" mouth. | |
| 4.9 s | Two sparkles pop in at her beak (overshoot). | A small bright "ting!" |
| 5.15 s | The "?" pops up over the man. | "Huh?" |
| 6.05–6.95 s | Right in front of him: a hop, one last swipe (the sixth streak), pop up, hop home. The "?" fades out (6.9–7.25 s). | Taps, a "fwip" |
| 6.95–7.15 s | Chirp again; the sister finally looks up at her (7.0–7.25 s). | "chir-rup!" |
| 7.15 s | The sparkles pop in again. | "ting!" |
| 7.3 s | **The still.** | |
| 7.6–8.4 s | The caption fades in; hold to 9.6 s. | Fade-out over the last 0.8 s |

## How it was made

- **Scene:** `ascene.build(p)`; `p` merges with `STILL`. Settings: sister `SHT` (head tilt), `SEYE` (eyes shut), `SDOWN` (eyes lowered: an upper lid over the top of the eye), `SIP` (mug raised); man `HT`, `BROW`, `MO` ("o" mouth), `FA` (fork arm), `CHEW`; mess `MESS` (0–6 streaks, the current one drawn out progressively); bird `WIPE` (0 standing, 1 tipped down), `LW` (lean when tipped), `HRx` (extra head turn), `HXo`/`HYo` (small head nudge), `BXo`/`BYo` (feet offset from the still's spot), `CR` (crest), `BK` (beak open), `SAUCE`, `GHOST`/`GDX` (ghost head); `SPARK`/`SPARKS`, `Q` ("?"); butterfly `BFV`, `BFX`, `BFY`, `BFF` (wing flap), `BFR` (tilt).
- **Hitting a target with the beak (`frames.wipe_pose`):** for each frame, a small grid search over lean (30–54°), head turn and a feet shift (±26 px) finds the pose that puts her beak on the point the streak has reached, preferring the base pose (lean 42°, head bowed 50° more); whatever tiny gap is left goes to a head nudge. This keeps the head on the shoulders instead of stretching a neck.
- **The butterfly:** two mirrored wing pairs (upper #f2b632 with a pale spot, lower #c9673f), a dark body #3a2a22 and two antennae, about 60 px across; it flaps by scaling the wings' width (0.2–1.0, 4.5 flaps a second) and drifts on summed sines. It is spliced into the room just before the glass glare, inside the door's clip, so it passes behind the middle frame.
- **Checks:** `check.py` (0 pixels different), `frames.py` (the timeline equals `STILL` at 7.3 s), key frames at the busiest moments in each draft (wipe poses, the chirp's beak, the sister's lowered eyes, the butterfly behind the frame), and frames pulled from the finished file.
- **Render:** Playwright with the system Chrome, JPEG frames (quality 92) piped into ffmpeg (`libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`), about 12 s for 288 frames.

## Sound design (`audio.py`, 48 kHz)

- **Room tone:** noise low-passed at 300 Hz.
- **Fork clink (new):** a light ceramic clink, 0.25 s: sines at 3150, 4720 and 6900 Hz with fast decays plus a 3–9 kHz click.
- **Tea sip (new):** noise with a 14–24 Hz wobble through a band that rises from about 500 Hz to 1.8 kHz, 0.3–0.38 s; a quiet "ahh" breath (400–2500 Hz noise) after each sip. Light (RMS about 0.02).
- **Fwip (new, beak wiped on a surface):** 0.3 s of noise through a band that rises to about 3.3 kHz and falls, plus a faint squeak around 1.5–2 kHz in the middle. RMS about 0.1.
- **Toe taps (new):** 30 ms, 1.5–5 kHz noise with a faint 900 Hz knock, two per landing.
- **Chirp! (her proud verdict):** the "peep!" recipe (0.15 s from 2.9 kHz rising about 1 kHz, 30 Hz vibrato), followed by a shorter higher note (0.1 s from 3.3 kHz): "chir-RUP!". The loudest sound (RMS about 0.45).
- **Ting! (new, sparkle):** a small bell: 2637 Hz with partials at 5274 and 7240 Hz, slow decays, 0.9 s. RMS about 0.19.
- **"Huh?":** the approved recipe, timed with the "?". RMS about 0.21.
- **Mix:** the chirps loudest, then "Huh?" and the tings, the fwips and clinks crisp, the sips and taps light, the room tone underneath. 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

## Feedback

- **Draft 1:** the beats as proposed (sister sipping while the bird wipes; sparkle; "Huh?"; one last swipe). Aaron: the sister seemed to be staring at the bird the whole time; and the bird should give a proud chirp before the sparkle's ting, and that chirp is what makes the man look up.
- **Draft 2:** the sister's eyes lowered to her mug between sips (shut while sipping), looking up only at the very end; a "chir-RUP!" with an open beak before each sparkle, the man looking up on the first. Aaron: good, but the wiping pose (head pushed far from the body on a long neck) looked like a wing; the body should tilt down to the table and the head just move side to side. And, for fun, a butterfly fluttering by outside the sliding door.
- **Draft 3 (final):** the neck removed; the whole body tips down with the head bowed on the shoulders, and a per-frame solver moves lean, head turn and a small foot shuffle so the beak follows each streak; hops to the mess and back with toe taps; the butterfly. Approved: "This is great."
