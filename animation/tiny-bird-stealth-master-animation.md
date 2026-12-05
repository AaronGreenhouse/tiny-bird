# "Tiny bird. Stealth master." (animated): how the movie was made

This is the animated version of canonical image #12 in the **"Tiny bird"** series. **Status: final** (approved December 5, 2026, on the second draft).

- **Files:**
  - `tiny-bird-stealth-master.mp4` (with sound)
  - `tiny-bird-stealth-master-silent.mp4`
  - `tiny-bird-stealth-master-animation.md` (this description)
- **Based on:** the still `tiny-bird-stealth-master.png` and its description `tiny-bird-stealth-master.md`. The movie reuses the still's exact drawing: `ascene.py` carries the still's own code from `gen12/scene.py` verbatim for the room, the photos, the floor and the balustrade, and redraws only what moves (the bird, her tail, the boy, the butterfly) from per-frame settings. `build()` with no settings returns the still's SVG text exactly.
- **Scripts:** `scripts/anim12/` (restored to `/home/claude/anim12`; restore `gen12` and `lineup` too). Python Playwright isn't installed in the cloud sessions, so the frames go through Node: `python3 anim12/page.py` once (needs `gen12/page.html`, written by `node gen12/render.js`); `python3 anim12/ascene.py` confirms `build()` equals the still's SVG text; `python3 anim12/frames.py` confirms the timeline returns the still at 6.9 s; `python3 anim12/dump.py keys 0.7 1.6 2.8 3.5 4.45 5.8` then `node anim12/film.js keys` draws check frames; `python3 anim12/dump.py full` then `node anim12/film.js full video.mp4` renders the silent video; `python3 anim12/audio.py` makes `sfx.wav` (needs scipy); then mux with `ffmpeg -i video.mp4 -i sfx.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out.mp4`.

## Concept

The ninja is convinced she's invisible. The boy waves at her from the start, and she knows it: she startles, glances back at him and snaps her eyes to the front, then tiptoes along the handrail and presses her face to the wall. He leans in and waves bigger. She can't resist one slow peek back at him with her eye, then snaps it front and presses even harder. He gives up with a disappointed "Hmm", and then her tail gives her away, wagging behind the railing. Everything settles onto the still and the caption fades in: "If she can't see you, you can't see her."

There is no "Huh?" gag here, because the person knows where she is from the start: the joke runs the other way, with the bird pretending not to know about him.

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 9.0 seconds long, 270 frames.
- The camera stays still on the still's framing.

## Starting and ending states

- **Start:** the bird stands upright (no lean) on the handrail 75 px short of the wall, facing it, eyes front. The boy stands where he is in the still, waving.
- **6.9 s** matches the still exactly.
- **End:** the still, with the caption showing.

## Timeline

| Time | What happens | Sound |
|---|---|---|
| 0.0–1.0 s | The boy waves (forearm swinging from the elbow, about 12°, 2.2 strokes a second). She startles (a 7 px hop, 0.55 s), her eye flicks back toward him (0.62 s), holds, and snaps front (0.95 s). | Sunny room tone; a small airy swish on each stroke of his hand; a feather ruffle on the startle; a "tik" as her eye snaps front |
| 0.4–6.4 s | A butterfly flutters past outside the window, right to left, inside the window's clip, gone before the still. | |
| 1.0–2.9 s | His waving slows to a lazy 6°. | (lazy waving stays silent) |
| 1.1–2.6 s | She tiptoes six small steps (0.25 s each) along the rail to the wall, feet alternating, a 3 px bob, her hood ties fluttering. | One tippy tap per step |
| 2.6–3.0 s | She leans into the wall (0° to 6°, with a little overshoot): her face pressed to it. | A soft "fmp" |
| 2.9–3.9 s | He leans in 3° and waves big (18°). | A swish on each stroke, louder |
| 4.0–4.65 s | The peek: her eye slides slowly back toward him (0.35 s) and holds. | |
| 4.65–4.72 s | Snap: eye front, and she presses harder (lean +2.2°, body 4.5% narrower). | "tik" |
| 4.9–5.4 s | He gives up: his waving dies away and he leans back 1.8°. | A disappointed "Hmm" (4.95 s), the loudest sound |
| 5.5–6.55 s | The tell: her tail wags three times behind the railing (±10°, 3 Hz). | Six feathery swishes |
| 6.2–6.9 s | Everything eases into the still: she relaxes to her still lean, he straightens. | |
| 6.9 s | **The still.** | |
| 7.0–7.8 s | The caption fades in; hold to 9.0 s. | Fade-out over the last 0.8 s |

## How it was made

- **Scene:** `ascene.build(p)`; `p` merges with `STILL`. Settings: bird `DX` (distance short of the wall), `BOB`, `LEAN` (still 6°), `SQ` (squeeze), `EYE` (0 front, 1 looking back: the eye dot slides 20 units back in her own frame), `LIFT0`/`LIFT1` (a foot lifted; its toe curl over the rail is hidden while lifted), `TA` (tail wag, rotating the tail group, drawn behind the balustrade, about its root), `TI` (hood ties flutter about the knot); boy `W` (forearm angle about the elbow: the arm is drawn as shoulder, elbow and a rotated wrist, with the hand group rotated with it), `BL` (lean about his feet); butterfly `BFV`, `BFX`, `BFY`, `BFF`, `BFR` (the "Clean freak" butterfly, spliced in just before the window group closes).
- **The wave:** `W = A × (0.375 + 0.625 sin(2π·2.2t))`, so the hand swings mostly outward. In draft 1 it swung symmetrically and crossed his face on the big wave.
- **Start position:** the first try started her 110 px from the wall, where her head sat right in front of his raised hand; 75 px keeps them clear.
- **Checks:** `ascene.py` (text identical to the still), `frames.py` (the timeline returns the still at 6.9 s), key frames at the startle, the walk, the press, the big wave, the peek and the tail wag, and frames pulled from the finished file.
- **Render:** Node Playwright, JPEG frames (quality 92) piped into ffmpeg (`libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`).

## Sound design (`audio.py`, 48 kHz)

- **Room tone:** noise low-passed at 300 Hz, with three very faint far-off bird chirps.
- **Wave swish (new, a hand waving):** sound libraries score a wave with a small, airy cloth whoosh. Here: 0.17 s of noise through a band (700–3000 Hz on the down stroke, 900–3600 Hz on the up stroke) that sweeps up about 30% and back as the hand passes, sine-squared envelope, centred on the moment the hand moves fastest (4.4 a second). Loudness follows the wave's size, `(A − 7) / 11`, so lazy waving is silent. Light (RMS about 0.04–0.06).
- **"Hmm" (new, a disappointed boy):** a closed-mouth hum, 0.62 s, after a 70 ms breathy "h" (noise band-passed to 600–3200 Hz). Built additively: harmonics of a pitch that lifts from 168 to about 178 Hz and then falls to about 116 Hz, each weighted by a nasal murmur (a strong peak at 250 Hz, weak ones at 1000 and 2200 Hz), then low-passed at 1.8 kHz. The loudest sound (RMS about 0.32).
- **Tippy taps:** the approved recipe, one per step, the ring alternating 1600 and 1350 Hz.
- **Feather ruffle (startle):** 0.18 s of 1.5–6 kHz noise with sparse crackle.
- **Fmp (face meets the wall):** the head-bump recipe (0.11 s of 150–700 Hz noise, sine-squared, with a quick 2–6 kHz rustle).
- **Tik (new, eye snapping front):** 40 ms: a 2.9 kHz sine decaying at 180/s plus a click high-passed at 3 kHz.
- **Tail swishes:** six 0.13 s rustles of 1.2–5.5 kHz noise, one per half wag, swelling in the middle.
- **Mix:** the "Hmm" loudest, then the taps (crisp: peak high, RMS about 0.04), the tail swishes, the tiks and fmp, the wave swishes light, the room tone underneath. 0.3 s fade-in, 0.8 s fade-out, final peak 0.89.

## Feedback

- **Draft 1:** the boy said "Hi!" at the start and a sing-song "Hi-iii!" on the big wave, and chuckled "heh-heh" when her tail wagged. Aaron didn't like the voices or the laugh: add a small sound for the waving instead (look up what fits), and replace the laugh with a disappointed "Hmm".
- **Draft 2 (final):** airy swishes on each stroke of the wave, the "Hmm" as he gives up right after her peek, the tail wag after it, and his hand no longer swinging across his face. Approved: "Good. Finalize it."
