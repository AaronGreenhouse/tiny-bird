# "Tiny bird. Mighty dreams." (animated): how the movie was made

This is the animated version of canonical image #1 in the **"Tiny bird"** series. It is the series' third animation and the first with no person in it. **Status: final (approved on the first draft).**

- **Files:**
  - `tiny-bird-mighty-dreams.mp4` (with sound)
  - `tiny-bird-mighty-dreams-silent.mp4`
  - `tiny-bird-mighty-dreams-animation.md` (this description)
- **Based on:** the still `tiny-bird-mighty-dreams.png` and its description `tiny-bird-mighty-dreams.md`. The movie reuses the still's exact drawing: the static room is cut straight out of the canonical artboard `canvas/Main.dc.html`.
- **Scripts:** `scripts/anim1/`:
  - `scene.py`: the scene with per-frame settings;
  - `frames.py`: the timeline;
  - `film.py`: the renderer;
  - `audio.py`: the sound;
  - `page.py`: writes the artboard page with local fonts;
  - `still_inner.svg`: the still's artwork, extracted from `Main.dc.html`.

## Concept

At night in the home office, she sleeps on the chair back. A dream bubble opens, and in it she is a mighty bald eagle that swoops in and beats its wings over the mountains. Her real folded wing twitches along in her sleep. The eagle throws its head back for a great cry, but what comes out is her tiny sleepy cockatiel "peep". All that dream flapping tips her forward on the chair. She wobbles, her feet re-grip, and she settles back to sleep with a small smile while the eagle glides into its pose from the still. The joke is how small the real bird is next to the dream.

Nobody else is in the scene, so the recurring "Huh?" gag doesn't apply here.

## Format

- MP4 (H.264, AAC sound), square 1080 × 1080, 30 fps.
- 9.0 seconds long, 270 frames.
- The camera stays still on the still's framing.

## Starting and ending states

- **Start:** the night office with no bubble, no trail circles and no "z z Z". She is asleep in the still's pose.
- **End:** the same as the still, with one difference. She keeps the small sleepy smile from the settle: a blush (#f2a7a0 at 70%) and a beak-corner crease (#6e6460, 3.5 px), with her sleepy U-shaped eye unchanged.

## Timeline

| Time | The bird | The dream | Sound |
|---|---|---|---|
| 0.0–1.5 s | Asleep, breathing (body scales about 1.2% up and down around her feet, with a 1.7 s period). The "z", "z", "Z" rise in one by one from 30 px lower-right (0.15, 0.55, 0.95 s, each over 0.6 s). | — | Faint room hum, soft breathing on each inhale |
| 1.5, 1.75, 2.0 s | — | The three trail circles pop in, nearest her head first (0.22 s each, with a slight overshoot). | Three soft rising "bloops" |
| 2.2–2.7 s | — | The bubble puffs open from its centre (700, 320) with a slight overshoot, revealing the sunrise sky and mountains. The clouds start 36 px right and drift home by the end. | An airy puff with a low bloop |
| 2.7–3.45 s | — | The eagle swoops in from off-bubble left (`translate(-620 190)`, banked −18°) to (−80, 34) with an ease-out, gliding with its wings at an 8° dihedral. | A long swoop whoosh |
| 3.45–4.95 s | Her real wing twitches up to 7° (pivot 246, 704) on each downstroke. | Three wingbeats of 0.5 s: wing angle 8° ± 30° (each wing rotates around its shoulder, 684/716, 296). The body lifts 9 px on each downstroke while climbing to (−26, −12). | A whoosh on each downstroke |
| 5.05–5.75 s | At 5.25–5.55 s her beak parts slightly (lower beak +11°, upper −4°). | The cry: head thrown back 18° (pivot 700, 272), beak opens (lower jaw +26° and dark mouth), wings flared to 16°. | Her tiny "peep" at 5.3 s |
| 5.8–6.8 s | The wobble: a damped forward sway around her feet (12° × e^(−3u) × sin(4πu)). The "z z Z" vanish. Her feet shuffle: the front foot steps 8 px forward at 5.95 s and back at 6.45 s, and the back foot steps 6 px back at 6.2 s and returns at 6.62 s. | The eagle lurches with her (bank = 0.9 × her sway) and its wings flail briefly. | A soft fabric creak on the chair, then four light re-grip taps |
| 6.72–7.2 s | She settles, fluffed up, and her sleepy smile fades in. The "z z Z" rise back in from 7.07 s. | The eagle glides home from 6.55 s and lands in the still's exact pose at 7.1 s. | A soft fluff-up |
| 7.1–7.9 s | The caption "Tiny bird. / Mighty dreams." with "Somewhere between naps, every cockatiel is a bald eagle." fades in. | | — |
| 7.9–9.0 s | The scene holds. | | The sound fades out over the last 0.8 s |

## How it was made

1. **Scene script.** Image #1 had no script (it was drawn directly as an HTML artboard), so `scene.py` was built from `Main.dc.html`.
   - The room, from the defs down to the chair, is cut straight from the artboard.
   - The bubble, the dream, the eagle and the bird are rebuilt as groups that take per-frame settings:
     - trail circles `T0`–`T2` and bubble scale `BS`;
     - cloud drift `CX`;
     - the eagle's position and bank `EX`, `EY`, `EB`, its wing angle `WA`, head tilt `HT` and beak open `OB`;
     - her sway `SW`, breathing `BR`, wing twitch `TW`, feet `F1` and `F2`, beak parting `PB` and smile `SM`;
     - the z's `Z0`–`Z2` and their drift `ZD0`–`ZD2`.
   - Two parts were added for opening the beaks: the eagle's lower jaw (#d99a22) with a dark mouth (#5a2a1e), and her lower beak (#857a77) with a dark mouth (#5a4a48). Both are hidden when the beak is closed.
   - With no settings, it reproduces the still. Checked against the canonical PNG: mean pixel difference 0.36/255, which is only anti-aliasing.
2. **Timeline:** `frames.py` maps time to those settings. The key times are constants that `audio.py` imports, so the sound stays in sync.
3. **Key frames** were checked at 0, 1.0, 2.0, 2.45, 3.0, 3.7, 5.35, 5.92, 6.05, 6.3 and 8.9 s. The bubble's first overshoot (1.8) pushed it past the top edge, so it was softened to 0.9.
4. **Rendering:** `film.py` loads `page.html` once in Playwright (system Chrome) and swaps in each frame's SVG and the caption's opacity. It pipes JPEG screenshots (quality 92) into ffmpeg with `-c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -movflags +faststart`. The sound is then added with `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest`.

To rebuild:

```
python3 anim1/page.py
python3 anim1/film.py keys 3.7 5.35
python3 anim1/film.py full video.mp4
python3 anim1/audio.py
```

## Sound design

Synthesized in `audio.py` (numpy/scipy, 48 kHz):

- **Room tone:** noise low-passed at 180 Hz plus a whisper of 60 Hz. Barely there (RMS about 0.005).
- **Breathing:** noise band-passed to 500–2200 Hz, swelling on each inhale in step with her breathing.
- **Bloops:** 90 ms sines that glide up (320→720 Hz, 410→860 Hz, 500→1000 Hz) under a soft sine envelope, one per trail circle (RMS about 0.2).
- **Puff:** 0.45 s of noise band-passed to 300–2400 Hz with a fast attack and decay, plus a low 200→420 Hz bloop.
- **Whooshes:** noise through a band that rises and falls. The swoop lasts 0.75 s with the band's low edge sweeping 250→900 Hz; each wingbeat lasts 0.32 s at 180→650 Hz (RMS about 0.12–0.15).
- **Peep (new):** a 0.16 s chirp. Its pitch rises from about 2.7 to 3.6 kHz and dips to about 3.3 kHz, with a light 38 Hz vibrato and weak 2nd and 3rd harmonics. It is the loudest moment (RMS about 0.35), because it's the punchline.
- **Re-grip taps:** the approved tippy-tap recipe, kept light (gain 0.22).
- **Chair creak:** 0.5 s of noise band-passed to 250–900 Hz, pulsing at 22 Hz.
- **Settle:** a soft 0.35 s airy fluff (200–1400 Hz).
- **Mix:** a 0.3 s fade-in and a 0.8 s fade-out, normalised to a 0.89 peak.

## How it was refined

1. **Beats:** six beats were proposed (asleep; the dream starts; soaring with her wing twitching; the mighty cry that comes out as a peep; the wobble; the caption). The person approved them as presented.
2. **Draft 1** was approved as final, with no changes.
