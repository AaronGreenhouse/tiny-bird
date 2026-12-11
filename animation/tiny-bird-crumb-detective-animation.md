# "Tiny bird. Crumb detective." (animated): how the movie was made

This is the animated version of canonical image #14 in the **"Tiny bird"** series. **Status: final** (approved December 11, 2026, on the first draft).

- **Files:**
  - `tiny-bird-crumb-detective.mp4` (with sound)
  - `tiny-bird-crumb-detective-silent.mp4`
  - `tiny-bird-crumb-detective-animation.md` (this description)
- **Based on:** the still `tiny-bird-crumb-detective.png` and its description `tiny-bird-crumb-detective.md`. The movie reuses the still's exact drawing: `ascene.py` holds the text of `gen14/scene.py`, patched so the moving parts read per-frame settings, and executes it for each frame. At 7.0 s the frame matches the still pixel for pixel (only the caption, which is hidden then, differs).
- **Scripts:** `scripts/anim14/` (restored to `/home/claude/anim14`; restore `gen14` too). The frames go through Node Playwright. Run `python3 gen14/scene.py` and `node gen14/render.js /tmp/x.png` (from `gen14`) once, then `python3 anim14/page.py` once. `python3 anim14/frames.py` prints the settings at the still. `python3 anim14/dump.py keys 1.93 4.2 4.55 5.6 7.0` then `node anim14/film.js keys` draws check frames; `python3 anim14/dump.py full` then `node anim14/film.js full video.mp4` renders the silent video; `python3 anim14/audio.py` makes `sfx.wav` (needs numpy and scipy). Mux with `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest out.mp4`.

## Concept

The detective at work, alone under the table. Lunch goes on above: the man's fork clinks on his plate and the girl's foot swings. Neither of them ever notices her, so there's no "Huh?" gag. She sweeps the floor with her magnifying glass, inspects three crumbs and eats each one in turn, faster each time, leaving puffs of dust. Then a fresh crumb falls from the table past the girl's knee and lands with a soft "pat". Her crest flicks up with a curious "prrp?", the glass swings toward it, and she scuttles over and settles the glass over her new clue, beak open: the still. The caption fades in with a contented chirr: "The evidence is delicious."

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 9.5 seconds long, 285 frames.
- The camera stays still on the still's framing.

## Timeline

| Time | What happens | Sound |
|---|---|---|
| 0.0–1.25 s | She shuffles in from the left (BX 110 to 150) with little steps, sweeping the glass back and forth over the floor. The girl's foot swings (±7° about the knee, 1.75 s period) all through the movie. | Kitchen room tone, the man's fork clinks above (0.35, 1.05 s), tippy taps |
| 1.25–2.38 s | Crumb 1: the glass arrives over it and holds, pulls back, she dips (lean 66°, head 22°) and pecks, beak open. A puff of dust; the crumb is gone. She steps on. | A "tik" and a dry crunch at 1.93 s, two step taps |
| 2.38–3.28 s | Crumb 2, a bit faster. | Tik and crunch at 2.88 s, fork clink at 2.6 s |
| 3.28–4.05 s | Crumb 3, faster still. The dust around her builds up with each crumb (40, then 50, 60, 70 specks). | Tik and crunch at 3.68 s, fork clink at 3.9 s |
| 4.05–4.66 s | A crumb drops from the table past the girl's knee, spinning, lands just ahead of her and bounces once. | A soft "pat" at 4.48 s and a tiny one on the bounce |
| 4.5–5.05 s | Her crest flicks up 30°, her head lifts, and the glass swings toward the new crumb. | A curious, rising "prrp?" trill |
| 5.05–6.45 s | She scuttles over (BX 230 to 290) with quick tippy taps, glass held out in front. | Tippy taps, fork clink at 5.4 and 6.3 s |
| 6.45–7.0 s | The glass settles over the crumb (magnified about four times); her beak opens (6.6–6.95 s). | |
| 7.0 s | **The still.** She keeps breathing after it, with one crest twitch at 8.3–8.7 s. | |
| 7.35–8.15 s | The caption fades in; hold to 9.5 s. | A soft contented chirr at 7.6 s, a last fork clink at 8.0 s, fade-out over the last 0.8 s |

## How it was made

- **Scene:** `ascene.build(p)`. Settings: `BX`, `LEAN`, `HR`, `LIFT`, `CRB` (her position, lean, head angle, crouch and crest), `BOPEN` (beak open 0–1, with the beak crumbs fading in), `FL0`, `FL1` (each foot lifting), `LCXA`, `LCYA` (the lens position; her wing tip follows the handle), `GSW` (the girl's swinging shin), `XCR` (the crumbs still to be eaten), `PUFF` (dust puffs), `NDUST` (dust specks), `CLUE`, `CLX`, `CLY`, `CLR` (the clue crumb), and `FALL` (the falling crumb, drawn last).
- **The lens** magnifies the floor group under it (the crumbs, the dust and the clue), so whatever passes under the glass shows four times larger, just like the still.
- **Keeping crumbs steady:** the floor crumbs that the lens hides are picked by a fixed lens x, and each crumb to be eaten has its own random seed, so no crumb changes shape from frame to frame.
- **Pecks:** her whole body tips down; the neck never stretches (the series rule "keep her in one piece").
- **Checks:** key frames at 0.6, 1.6, 1.93, 2.2, 3.0, 4.2, 4.55, 4.75, 5.6, 6.4, 7.0 and 9.0 s, and a pixel comparison of the 7.0 s frame with the still.
- **Render:** Node Playwright, JPEG frames (quality 92) piped into ffmpeg (`libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`).

## Sound design (`audio.py`, 48 kHz)

- **Room tone:** noise low-passed at 300 Hz.
- **Fork clinks (from "Clean freak", a little duller):** partials at 3150, 4720 and 6900 Hz with a short noise click, low-passed at 5 kHz so it sounds muffled through the tabletop. Seven of them.
- **Taps:** the approved tippy-tap recipe (30 ms, 1.5–5 kHz noise plus a 900 Hz knock).
- **Tik (new):** 40 ms, a 2400 Hz ping plus a 2.5–8 kHz noise click: beak on wood.
- **Crunch (new):** 0.16 s of nine dry crackles (1.8–7 kHz noise bursts, 12 ms each).
- **Pat (new):** 60 ms of 400–2500 Hz noise plus a 520 Hz thud; full at landing (gain 0.55), quieter on the bounce (0.25).
- **"prrp?" (new):** a 0.22 s chirp rising from 2500 Hz by 900 Hz, trilled at 38 Hz.
- **Contented chirr:** a 0.32 s chirp at 2300 Hz, rising only 150 Hz, trilled at 30 Hz, at 60%.
- **Mix:** 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

## Feedback

- **Beats:** approved as proposed ("Approved").
- **Draft 1 (final):** two small changes from the plan: the crumb falls past the girl's knee, not the man's (his knee is too far left to land in front of her), and there's no crunch at the end, so the movie still ends on the still; a soft chirr is the last sound. Approved: "This is great. finalize it all".
