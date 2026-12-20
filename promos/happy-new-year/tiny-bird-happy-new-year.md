# Tiny bird. Happy New Year. (promo)

**Final, approved December 20, 2026.** The series' second promo: a New Year greeting featuring the bird, the whole family and the series logo. It is not a canonical image. It has no headline, subline or story caption, only the greeting "Happy New Year 2027", and it has no animation.

Files: `tiny-bird-happy-new-year.png` (2160 × 2160), `tiny-bird-happy-new-year.svg` (1080 × 1080, Space Grotesk embedded). Canvas artboard: "Tiny bird. Happy New Year. (promo)" (`canvas/PromoHappyNewYear.dc.html`), in the canvas's "Promos" row next to Happy Hanukkah. The three earlier takes sit to its right on the canvas.

## What it shows

An indoor New Year's Eve party at midnight, on the night wall (#262b40).

- **Behind them:** a window in the middle of the back wall shows fireworks (gold, red, blue and white flat bursts of rays tipped with dots) over the three houses across the street. The gold burst's glow is the picture's one radial glow. A round wall clock at the top right (terracotta rim, cream face) has both hands on twelve.
- **The logo** hangs from a cord at the top left, clear of the window, the clock and the hats. It is the final logo, unchanged (read straight from `images/logo/tiny-bird-logo.svg`).
- **The family**, seen from the waist up behind the party table (the table top cuts them at the hips), drawn from the family lineup at full series scale (the man is 810 px tall in full). Everyone wears a striped cone party hat, each a different palette colour with cream stripes and a cream pompom, seated square on the head with its point straight above the head centre. Everyone but the older brother turns toward the middle with heads tipped slightly down toward the bird and open grins (drawn inside the face circle, where the boy's grin sits):
  - left: the man (terracotta hat) and the mother (green hat), each raising a flute of something sparkling;
  - right: the girl (slate-blue hat) throwing her arm up, the boy (red hat) blowing a yellow-and-white party horn upward, and the sister (yellow hat) raising her flute;
  - far left: the older brother in over-ear headphones and a plum party hat, facing the other way with his usual calm smile. He ignores the bird, as always.
- **The bird** stands on the table edge in the middle, her tail hanging over the front: a slate-blue party hat with cream stripes, a yellow band and a yellow pompom, set in front of her crest so all three crest feathers show; eyes squeezed happily shut with a blush; blowing a red-and-white party horn up toward the girl, with colourful confetti flying from it and a few pieces settled on the table.
- **The greeting** on the table front (#4a3a30): "Happy New Year 2027" centred in Space Grotesk 700, 84 px, "Happy New Year" in #eef1f7 and "2027" in gold #f2b632.

## How it was made

`scripts/promo-new-year/`: `python3 scene.py` writes `inner.svg`; `node render.js out.png 2` renders the 2160 PNG (Node Playwright, Space Grotesk from `/home/claude/export/`); `python3 export_svg.py out.svg` writes the SVG; `python3 build.py <path>/PromoHappyNewYear.dc.html` writes the canvas artboard.

- The family comes straight from the lineup's `person()` (`scripts/lineup/scene.py`, restored to `/home/claude/lineup`; set `LINEUP` to point elsewhere). `scene.py` loads everything above the lineup's scene section and wraps a few functions for party mode: `girlish_head`, `MAN_HEAD` and `boy_head` get open grins and party hats, `elder_head` gets headphones and a hat, and `arm` takes a pose (`toast` with a flute, `cheer`, or `horn`).
- `hat(col, top, dx)` draws a hat in the head's own frame, base at height `top` (just into the hair: man −66, older brother −60, boy −52, the girlish heads −54 nudged back 10), so it turns with the head.
- `birdparty.py` holds the bird with her party hat and horn (`TAIL`, `bird_body(tilt)`).
- Settings: `TT` (table top), `K` (family scale), `TILT` (head tip), `HIPS`, `BX`, `BS`, `BTILT` (the bird), `LW`, `LCX`, `LTOP` (the logo), `YEAR`.
- Earlier takes: `scene_v1_clock.py` (take one), `scene_v2_garden.py` (take two) and `scene_v3_bored.py` (take three).

## How we got there

1. Aaron asked for a New Year promo card. Take one: the bird alone in a party hat on top of a big wall clock at midnight, blowing a party horn at a window full of fireworks. Aaron liked it, and the fireworks, but wanted the whole family, and "2027" in the greeting.
2. Take two: the whole family in the back garden watching the fireworks, with the bird riding on the girl's head. Aaron wanted it indoors, as a party scene, with the family seen only from the torso up.
3. Take three: the indoor party, the family cut off at the waist behind the table and the bird on it. Aaron found the family bored: they should be partying too.
4. Take four added party hats, raised glasses, a cheering arm, the boy's party horn and open grins. The man's, the mother's and the older brother's mouths sat past the edge of the round head; a chin under them looked worse, so the mouths moved inside the face, where the boy's grin already sits. Then the hats were seated square on the heads, and the older brother got one too. Approved as final.
