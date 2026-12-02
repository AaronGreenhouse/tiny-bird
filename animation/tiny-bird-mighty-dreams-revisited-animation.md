# "Tiny bird. Mighty dreams." (revisited, animated): how the movie was made

This is the animated version of canonical image #8, "Mighty dreams (revisited)", in the **"Tiny bird"** series. It is the original "Mighty dreams" animation (image #1's) replayed in the established home office. **Status: final (approved on the first draft).** The original animation and its files are unchanged.

- **Files:**
  - `tiny-bird-mighty-dreams-revisited.mp4` (with sound)
  - `tiny-bird-mighty-dreams-revisited-silent.mp4`
  - `tiny-bird-mighty-dreams-revisited-animation.md` (this description)
- **Based on:** the still `tiny-bird-mighty-dreams-revisited.png` and its description, and the original animation, `tiny-bird-mighty-dreams-animation.md`.
- **Scripts:** `scripts/anim8/`, a copy of `scripts/anim1/` adapted to the new scene:
  - `scene.py`: the scene with per-frame settings;
  - `frames.py`: the timeline (unchanged from anim1);
  - `film.py`: the renderer;
  - `audio.py`: the sound (unchanged from anim1);
  - `page.py`: writes the artboard page with local fonts, with the caption raised to bottom 106 px;
  - `still_inner.svg`: the still's artwork, `gen8/inner.svg`.

## Concept, timeline and sound

All three are the same as the original animation; see `tiny-bird-mighty-dreams-animation.md` for the full timeline and sound recipes. In short, she sleeps on top of the office chair. The bubble pops open, and the eagle swoops in and beats its wings while her real wing twitches. Its mighty cry comes out as her tiny "peep", she wobbles, re-grips and settles with a sleepy smile, and the caption fades in. MP4 (H.264, AAC), 1080 × 1080, 30 fps, 9.0 s, 270 frames, with the camera still.

## What changed from anim1

`scene.py` keeps every moving part and setting of anim1 and only places them in the revisited office:

- **Room:** cut from `still_inner.svg` up to the dream group. It holds the night office with the window, shelf, lamp glow, office chair, desk, dimmed computer, mug and lamp.
- **Dream:** the whole animated bubble (ring, sky, clouds and eagle, with all its settings) is wrapped in `translate(664 236) scale(0.72) translate(-700 -320)`, the still's placement. The puff still scales around the bubble's own centre.
- **Bird:** her whole animated group (sway, breathing, wing twitch, feet, peep and smile) is wrapped in `translate(99.4 -15) scale(0.6)`, so her feet sit on the chair back at (265, 528). Her sway still pivots on her feet.
- **Trail circles:** at (333, 320) r 6, (357, 292) r 9.5 and (389, 260) r 14, nearest her head first.
- **z z Z:** at (199, 336) 24 px, (157, 258) 31 px and (99, 210) 40 px. Their rise-in drift is scaled to 60% to match her size.
- **Caption:** bottom 106 px, as in the still.

With no settings, `build()` reproduces the canonical still: the mean pixel difference was 0.00001/255. Key frames were checked at 0, 2.45, 3.7, 5.35, 6.05 and 8.9 s.

To rebuild:

```
python3 anim8/page.py
python3 anim8/film.py keys 3.7 5.35
python3 anim8/film.py full video.mp4
python3 anim8/audio.py
ffmpeg -i anim8/video.mp4 -i anim8/sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest out.mp4
```

## How it was refined

Draft 1 was approved as final, with no changes.
