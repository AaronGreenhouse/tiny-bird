# Tiny bird. Happy Hanukkah. (promo)

**Final, approved December 7, 2026.** The series' first promo: a seasonal greeting image featuring the bird and the series logo. It is not a canonical image. It has no headline, subline or story caption, only the greeting "Happy Hanukkah", and it has no animation.

Files: `tiny-bird-happy-hanukkah.png` (2160 × 2160), `tiny-bird-happy-hanukkah.svg` (1080 × 1080, Space Grotesk embedded). Canvas artboard: "Tiny bird. Happy Hanukkah. (promo)" (`canvas/PromoHanukkah.dc.html`), in the canvas's "Promos" section below the title card.

## What it shows

Night, seen from inside. A big window looks out over a quiet street: a clear starry sky, dark houses with lit windows and a few dark trees. No snow (snow has nothing to do with Hanukkah).

- **The logo** hangs from a cord inside the top-left pane of glass, with clear space on every side so none of its edges line up with the window frame. It is the final logo, unchanged (read straight from `images/logo/tiny-bird-logo.svg`).
- **The menorah:** a brass hanukkiah on the sill, left of centre, with all nine candles lit for the eighth night: eight candles alternating slate blue #6b7fa8 and white #eef1f7 with a contrasting stripe, and the raised shamash in the middle. Its candle glow is the picture's one radial glow.
- **The bird** sits on the sill at the right, facing the candles, her head lifted toward a thought bubble. She is daydreaming: a dot eye under a heavy lid, with the happy blush and beak crease. She wears a Maccabee costume: a small bronze helmet (#d9b25c, brim and cheek guard #a8823e) with her crest poking through the top, and a terracotta cape (#b5694e) hanging down her back, behind her wing so the wing patch and tail still show.
- **The daydream** (the series' cloud bubble, with three trailing circles to her head): at dawn, on a hill before the Temple in Jerusalem (cream stone with columns, a tall doorway glowing gold, the Temple's seven-branched menorah lit inside), she stands on a rock as a Maccabee: the same helmet and a flying cape, a round bronze shield on her chest, and one wing raised high gripping a hammer (the name Maccabee is usually read as "hammer").
- **The greeting:** "Happy Hanukkah" centred below the sill in Space Grotesk 700, 96 px, "Happy" in #eef1f7 and "Hanukkah" in gold #f2b632.

## How it was made

`scripts/promo-hanukkah/`: `python3 scene.py` writes `inner.svg`; `node render.js out.png 2` renders the 2160 PNG (Node Playwright, Space Grotesk from `/home/claude/export/`); `python3 export_svg.py out.svg` writes the SVG; `python3 build.py <path>/PromoHanukkah.dc.html` writes the canvas artboard. `bird(dream, tilt)` in `scene.py` draws the bird as a Maccabee (`dream=True` gives the raised hammer wing, the shield and the flying cape). Settings: `LW`, `LCX`, `LTOP` size and place the logo; `BX`, `BS`, `TILT` the bird; `MX` the menorah; `DCX`, `DCY`, `DRX`, `DRY` the bubble. `scene_v1_snow.py` is the rejected first take.

## How we got there

1. Aaron asked for a fun "Happy Hanukkah" promo featuring the bird and the logo, with no tagline or title, and full creative freedom. Promos are to be part of the catalog, but in a separate section.
2. Take one: a snowy night window, the logo hanging in the middle of it, the menorah, and the bird in a blue-and-white scarf with a dreidel, gelt and a jelly doughnut. Paused while the logo was fixed in another thread (her tail now hangs behind the perch), then re-rendered with the fixed logo.
3. Aaron found take one a bit tacky. Take two kept the window, the sill and the menorah; dropped the snow, dreidel and gelt (and the doughnut and hearts); and replaced the scarf with a Maccabee helmet and cape to match a new daydream of the Maccabees.
4. The logo was moved so its borders no longer line up with the window frame. Approved.
