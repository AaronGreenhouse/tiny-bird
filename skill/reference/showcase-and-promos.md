# Tiny bird: promos and the showcase

Part of the `cockatiel-series` skill ("Tiny bird" series). Moved here from SKILL.md on December 20, 2026, when SKILL.md grew past the size limit for skill updates. Treat it with the same authority as SKILL.md.

## Promos

Promos are fun, standalone images for an occasion (a holiday, an announcement) that feature the bird and the logo. They're part of the catalog, in a section of their own, apart from the numbered canonical images.

- No "Tiny bird. X Y." headline or subline. A short greeting is fine (for example "Happy Hanukkah", Space Grotesk 700, centred).
- Feature the logo unchanged (`images/logo/tiny-bird-logo.svg`), standalone or in the scene (for example hanging from its cord), with clear space all round; its edges must not line up with frames or other edges.
- Avoid clichéd holiday clutter (piles of props, snow that has nothing to do with it): Aaron found it tacky. Tie the picture to the occasion's real story, for example through a daydream, and dress her to match it.
- No animation unless asked. On the showcase, promos go in their own "Promos" row below the grid (upload the PNG, add a line to `promos` in `scripts/showcase/build.py` and to `PROMOS` in `local.py`, run both).
- Files: `promos/<title>/` (PNG 2160 × 2160, SVG, `.md`), scripts in `scripts/promo-<title>/`, the README's "Promos" section. On the Tiny Bird canvas: the "Promos" row (`title1` note at y 4500, artboards from x 0, y 4800), titled "Tiny bird. (Greeting). (promo)".

Made so far: **Happy Hanukkah** (Dec 7, 2026, `scripts/promo-hanukkah/`): a night window over a quiet street, the logo hanging in the top-left pane, a brass menorah with all nine candles lit on the sill, and her beside it in a bronze helmet and cape, daydreaming she is a Maccabee with shield and raised hammer before the Temple and its lit seven-branched menorah.

## Showcase canvas

"Tiny Bird Showcase" (https://claude.ai/artifact/WPHE1v9Af1XUcwQsLEcZHc, approved November 30, 2026) is a separate Design canvas that holds only finished work, for sharing the series with others. The working canvas, "Tiny Bird", stays the place for drafts.

- Layout: the title card (4800 × 1600) runs across the top. Below it the canonical images sit in series order in a grid of pairs, three pairs per row. Each pair is the image (1080 × 1080, showing the 2160 PNG) with its animation right beside it (the MP4 with sound, the still as its poster, controls on, looping). Artboards are titled by the headline, and the animation's as "<headline> (animation, <length>)".
- Never put drafts, sketches, variant sheets, the family lineup or logo boards on it.
- When a new image and its animation become final, add them to the showcase as the next pair: upload the PNG and the MP4 with sound to the showcase canvas, add a line to `items` in `scripts/showcase/build.py` with the two new asset ids, run it and publish the new files and `canvas.json`. Then save the updated source to `showcase/` in the bundle.
- The repo also has an offline copy, `showcase.html` at its root, which opens from a local clone by double-clicking and uses the repo's own PNGs and MP4s by relative path (the `showcase/` files only work on the canvas). `scripts/showcase/local.py` writes it. Its layout differs from the canvas: no embedded videos, but one thumbnail per image (four per row) that opens the full-size PNG when clicked, with two links under it, "Full-size image" and "Animation (<length>, with sound)" (the MP4 with sound); promos get only the image link. When a pair is added to the showcase, also add a line to `ITEMS` in `local.py` (folder name, headline, animation length, alt text), run it from the repo and commit the new `showcase.html`.
- The same `showcase.html` is published on the web with GitHub Pages at https://aarongreenhouse.github.io/tiny-bird/ (since December 7, 2026). Pages serves `main` from the repo root, so merging the PR is all it takes to update the site; there is no workflow. `index.html` at the root redirects to `showcase.html`, and `.nojekyll` stops Jekyll from processing the repo; keep both. The page uses relative paths only, so it works both online and offline, and the repo must stay public for Pages on a free plan.

