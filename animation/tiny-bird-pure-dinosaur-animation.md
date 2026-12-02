# "Tiny bird. Pure dinosaur." (animated): how the animation was made

The animated version of canonical image #5 in the **"Tiny bird"** series. **Status: final** (November 30, 2026).

- Files: `tiny-bird-pure-dinosaur.mp4` (with sound), `tiny-bird-pure-dinosaur-silent.mp4`, `tiny-bird-pure-dinosaur-animation.md`
- Still: `images/pure-dinosaur/tiny-bird-pure-dinosaur.png` (made by `scripts/gen5/scene2.py` and `room2.py`)
- Scripts: `scripts/anim5/` (`page.py`, `ascene.py`, `frames.py`, `film.py`, `audio.py`)

## Concept

She stands calmly in front of her box until the girl's hand reaches in for it. She rears up into the still's territorial display, wings raised in the heart, head low and thrust forward. Her ordinary little shadow on the wall swells into the roaring T. rex, and she shrieks "SKREEE!". The hand yanks back out of the frame. She holds her glare, then folds her wings, gives a pleased little fluff and a happy blink, and the caption fades in: "Back away from the box. Slowly."

The frame at 4.6 s is the still, pixel for pixel, apart from the caption, which is still hidden at that point. The shriek lands at 4.2 s, and the hand has left the frame by 4.5 s.

## Format

- 1080 × 1080, 30 fps, 9.5 s, 285 frames. H.264 (crf 18, yuv420p, faststart), AAC 160 kbps.
- Camera still throughout.

## Timeline

| Time (s) | What happens | Sound |
|---|---|---|
| 0–1.9 | Calm: wings folded at her sides, head up, beak closed, a blink at 1.0. Her wall shadow is a small side-view cockatiel silhouette. | Sunny room tone, faint birds outside |
| 1.9–3.0 | The girl's hand (back of the hand, thumb on top, slate-blue sleeve) slides in from the right toward the box. Her pupils lock onto it (2.05–2.3) and her crest shoots up (2.3–2.5). | Soft sleeve rustle; a tiny feather flick on the crest |
| 3.0–4.1 | She rears up: wings swing up into the heart, her body puffs, her head drops low, and her beak parts in a hiss. Her shadow swells and crossfades into the T. rex. The hand creeps a little closer. | Swelling feather rustle, rising hiss |
| 4.2 | SKREEE!: beak wide open, shriek lines and burst pop in with an overshoot, and her head buzzes (±3 px, fading). The hand yanks back off the frame (4.23–4.5). | Harsh scratchy shriek (loudest); whoosh |
| 4.6 | The still. | |
| 5.4–6.4 | The burst and lines fade, her beak closes, and she holds her glare. | |
| 6.4–7.3 | She stands down: wings fold, head rises, the T. rex shrinks back into the small cockatiel shadow, and she blinks at 6.9. | Soft settling rustle |
| 7.45–8.0 | A pleased little fluff (body and crest puff and settle). | Short "brrt" fluff rustle |
| 7.95– | Happy closed eyes, blush and beak-corner smile creases. | Satisfied peep (8.05) |
| 7.9–8.7 | The caption fades in, then holds to 9.5. | 0.8 s fade-out |

## How it was made

- `page.py` cuts the still's script into static layers: `room.svg` (wall, floor, sun patch and rug, from `room2.py` without the T. rex) and `props.svg` (the fossil print, the box, its confetti and the toys, from `scene2.py`). It writes `page.html` from `gen5/page2.html` with an id on the caption.
- `ascene.build(p)` draws the room, then the wall shadow, the props, the hand, the bird, the shriek lines and the burst. `build(ascene.STILL)` reproduces the still. Settings:
  - `W`: the wings. At 1 they're raised as in the still. At 0 they're folded: flipped down and narrowed about each shoulder, so only their edges show at her sides (scale x 0.62→1, y −0.5→1).
  - `HL`: the head height. At 0 the head is raised 112 px to sit on top of her body (calm). At 1 it's low, as in the still. The crest, eyes, beak and shriek lines move with it.
  - `PUFF`: the body, from sleek (0.9 × 0.95) to full (1.0).
  - `CREST`: the crest height, from 72% (calm) to full.
  - `BEAK`: 0 shows only the upper beak, as the skill asks for calm head-on moods. Above that, the mouth, tongue and lower beak scale open from under the upper beak.
  - `EYE`: `dot`, `shut` or `happy`. `PUP` shifts the pupils toward the hand by up to 7 px. `BLUSH` adds the blush and the smile creases.
  - `SH`: the wall shadow, from 0 (her side-view drawing from `drawings.md` as a flat #93a5b8 silhouette, 0.42 scale, feet on the skirting at 792, 590) to 1 (the still's T. rex). They crossfade while the bird silhouette grows and the T. rex grows from 45% around its feet (800, 588). Both are clipped to the wall.
  - `HAND`: the x of the girl's wrist, or `None`. The hand is drawn at 1.5× in its own frame, rotated −10°, at y 646.
  - `LINES` and `BURST`: the shriek lines grow out from their inner ends, and the burst scales around (178, 190).
  - `JIT`: the head buzz during the shriek.
- Key frames checked: 0.5, 2.6, 3.6, 4.25, 4.6, 6.8, 8.3 and 9.4 s. The frame at 4.6 s was compared with a render of the still, and only the caption area differed.
- Render: `python3 anim5/film.py full video.mp4`, using Playwright with the system Chrome. Each frame is a JPEG (quality 92) piped into ffmpeg.

## Sound design (`audio.py`, 48 kHz)

- **Room tone:** noise low-passed at 300 Hz, plus four faint far-off chirps.
- **Sleeve rustle:** 1.15 s of noise band-passed to 300–2500 Hz, swelling in and out (RMS about 0.03).
- **Crest flick:** 0.12 s of crackly 2.5–7 kHz rustle with a fast decay.
- **Rearing:** the "Fluff factory" puff-up rustle (1.2–6 kHz, swelling), plus a hiss: noise at 2.5–9 kHz with some 1.2–3 kHz, rising over 0.98 s (RMS about 0.1).
- **SKREEE!:** 1.15 s long. A tone rises from 2.5 to 3.2 kHz and sags slightly, with harmonics 2 to 4, a 23 Hz vibrato and a slow random pitch drift. It's gated by an 85 Hz square buzz that pulses at 7 Hz, which makes it scratchy, plus 2–7 kHz grit. It's the loudest sound (RMS about 0.23, peak 0.89).
- **Hand whoosh:** 0.35 s of noise through a band whose low edge rises from 400 to 1500 Hz.
- **Settle and fluff:** a soft 1–5 kHz rustle as the wings fold. The pleased fluff is the "Fluff factory" brrt (0.7–5.5 kHz pulsing at 12 Hz) over 0.55 s.
- **Peep:** the approved "Mighty dreams" peep (0.16 s, about 2.7→3.6 kHz).
- **Mix:** a 0.3 s fade-in and a 0.8 s fade-out, with a final peak of 0.89.

## How it was refined

1. Draft 1 followed the proposed beats.
2. Aaron: "The thumb on the hand looks like it's pointing the wrong way." The thumb was redrawn pointing forward.
3. Aaron: "We need to be seeing the back of the hand, with the thumb facing up." The hand was redrawn from the back: four fingers reaching left, small knuckle marks, and the thumb along the top, angled forward and up.
4. Aaron: "The hand and arm should be scaled up." Both were scaled 1.5× around the wrist, and the wrist positions were moved so the fingertips reach the same spot. Approved as final.
