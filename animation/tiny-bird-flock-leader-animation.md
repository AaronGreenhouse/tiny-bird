# "Tiny bird. Flock leader." (animated): how the movie was made

This is the animated version of canonical image #16 in the **"Tiny bird"** series. **Status: final** (approved December 20, 2026, on the first draft).

- **Files:**
  - `tiny-bird-flock-leader.mp4` (with sound)
  - `tiny-bird-flock-leader-silent.mp4`
  - `tiny-bird-flock-leader-animation.md` (this description)
- **Based on:** the still `tiny-bird-flock-leader.png` and its description `tiny-bird-flock-leader.md`. The movie reuses the still's exact drawing: `ascene.py` executes `gen16/scene.py` once with markers, keeps the room, stand, pot and chips as one static layer, and redraws only what moves. From 8.1 s the frame is the still, pixel for pixel (`check.py` compares `build(STILL)` with the still's own `inner.svg`: 0 pixels differ).
- **Scripts:** `scripts/anim16/` (restored to `/home/claude/anim16`; restore `gen16` and `lineup` too). Frames go through Node Playwright. Run `python3 gen16/scene.py` and `node gen16/render.js /tmp/x.png` (from `gen16`) once, then `python3 anim16/page.py` once. `python3 anim16/dump.py keys 2.0 3.9 4.35 7.0` then `node anim16/film.js keys` draws check frames; `python3 anim16/dump.py full` then `node anim16/film.js full video.mp4` renders the silent video; `python3 anim16/audio.py` makes `sfx.wav` (numpy, scipy). Mux with `ffmpeg -i video.mp4 -i sfx.wav -c:v copy -c:a aac -b:a 160k -shortest out.mp4`.

## Concept

She pecks happily in the wood chips, eyes closed, and the daydream opens: a sunny lawn where she, in her little gold crown, forages with her flock, the family as cockatiels with their own human heads. As in "Mighty dreams", the dream echoes her exactly: the dream bird pecks, lifts her head and calls on the same beats as the real bird. The family peck out of step, each at their own tempo, and now and then one looks around. Flock calls go back and forth (the man, then the girl; she answers each with a "peep!"; the mother and the boy trade calls), then her commanding "chir-RUP!" makes every head lift to her at once, except the older brother's, who pecks on in his headphones. Everyone settles into the still, a contented chirr, and the caption.

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 9.5 seconds long, 285 frames.
- The camera stays still on the still's framing.

## Timeline

| Time | What happens | Sound |
|---|---|---|
| 0.0–1.2 s | She pecks in the pot (0.25, 0.8 s), eyes closed; chips flick up from her beak and fall back. | Sunny room tone; a woody "tik" and a dry chip rustle per peck; tiny ticks as chips land |
| 1.2–2.3 s | The three trail circles pop in (1.2, 1.38, 1.56 s); the bubble opens from its centre (1.72–2.32 s, back-out 0.9). The flock is already pecking. | Three bloops, an airy puff and a low bloop |
| 2.3–3.8 s | Real and dream bird peck in sync (1.35 … 3.6 s). The family each peck at their own tempo (the older brother fast and steady, the sister slow with a look around at 2.7–3.4 s, the boy at 3.1–3.5 s). | Faint far-off garden birds; very soft grass pecks for the family |
| 3.85 s | The man lifts his head and calls (mouth open, two pale sound arcs). | A low contact whistle (1.55 kHz) |
| 4.15–4.6 s | Both birds lift their heads; "peep!" at 4.3 s, beaks open, sound arcs. The thought-trail circles follow her head. | "peep!" |
| 5.12 s | The girl calls. | A higher whistle (2.65 kHz) |
| 5.42–5.9 s | Both birds answer, "peep!" at 5.58 s. | "peep!" |
| 6.0, 6.3 s | The mother calls, the boy answers. | Whistles at 2.15 and 2.4 kHz |
| 6.78–7.45 s | Payoff: she lifts high and gives "chir-RUP!" at 6.92 s (beak open twice, a 7 px hop, crest and crown bob). At 7.04 s every head but the older brother's lifts to her (staggered 0.04 s), held to about 7.45 s. | "chir-RUP!" (the loudest sound), a soft feathery rustle as the heads lift |
| 7.45–8.1 s | Everyone pecks back down into the still's poses (the girl at 7.58 s … the older brother at 7.8 s); her final peck at 7.82 s ends at the bottom, and the still's three kicked chips appear. | Her last chip peck |
| 8.1 s | **The still.** | A contented chirr at 8.15 s |
| 7.9–8.7 s | The caption fades in; hold to 9.5 s. | Fade-out over the last 0.8 s |

## How it was made

- **Scene:** `ascene.build(st)`. `ru` lifts her head (0 = the still's peck, about 0.7 between pecks, 1.2 for an answer, 1.4 for the payoff): lean 58 − 26u, head turn 22 − 30u, head offset (30 − 10u, 60 − 46u). `rbeak` opens her beak (upper beak up 20°, lower down 30°, dark mouth, pink tongue), `rcrest` bobs the crest (and half as much the crown), `rhop` lifts her, `rmarks` shows the sound arcs. `chips` are flying chips; `kick` shows the still's three. `trail` counts the trail circles, `bub` scales the bubble and the whole dream from its centre. `f[name]` gives each flock member `u` (head lift: lean −24u, head turn −30u, head offset up 40–46u), `mouth` (an open mouth on the human heads) and `marks`.
- **Synced pecking:** `frames.her()` drives both the real bird and the dream bird, so the dream echoes her exactly.
- **Out-of-step pecking:** each family member has their own period (0.52–1.25 s) with ±20% jitter and their own phase, and no pecks while they call or look around.
- **Pecks:** 0.1 s down, 0.08 s at the bottom, 0.16 s back up; the whole body tips, the neck never stretches.
- **Checks:** key frames at 0.5, 2.0, 3.9, 4.35, 5.6, 6.98, 7.0, 7.2, 7.95 and 9.4 s, and the pixel comparison of `build(STILL)` with the still.
- **Render:** Node Playwright, JPEG frames (quality 92) piped into ffmpeg (`libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`).

## Sound design (`audio.py`, 48 kHz)

- **Room tone:** noise low-passed at 300 Hz.
- **Chip peck:** a woody "tik" (a 1.9 kHz sine decaying at 160/s plus a click high-passed at 2.2 kHz), then a 0.16 s rustle of seven 12 ms crackles (0.9–5 kHz). Chips landing: tiny 20 ms ticks.
- **Bubble:** the "Mighty dreams" bloops (90 ms sines gliding up), an airy 300–2400 Hz puff and a low 200→420 Hz bloop.
- **Dream lawn:** far-off garden birds (90 ms chirps at 3.8–4.7 kHz, very quiet) and soft 1.5–6 kHz grass pecks for the family.
- **Flock contact whistle ("wee-oo"):** 0.34 s (the boy's 0.24 s); the pitch rises about 32% and falls back below the start, 28 Hz vibrato, 2nd and 3rd harmonics. Pitched for each person: the man 1.55 kHz, the mother 2.15, the boy 2.4, the girl 2.65.
- **Her answers:** the approved "peep!" (0.15 s from 2.9 kHz rising about 1 kHz, 30 Hz vibrato). **"chir-RUP!":** that peep, then a 0.1 s note from 3.3 kHz rising 0.5 kHz at 70%.
- **Heads lifting:** a 0.3 s feathery rustle (1.5–6 kHz). **Contented chirr:** 2.1→1.7 kHz with a 26 Hz flutter, 0.42 s.
- **Mix:** the "chir-RUP!" and her peeps loudest, the family's whistles softer (she's the star), pecks crisp, the lawn birds and grass underneath. 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

## How it got here

Aaron's notes on the plan: her movement synchronized with the dream bird's, as in "Mighty dreams"; the flock's pecking not coordinated; flock calls back and forth. Draft 1 followed them and was approved as final.
