<p align="center"><img src="images/title-card/tiny-bird-whole-flock-2400.png" alt="Tiny bird. Whole flock." width="100%"></p>

# Tiny bird

**Tiny bird** is a series of flat, captioned illustrations and short animations about a small grey-and-white (whiteface) cockatiel with very big opinions, her girl, and the girl's family. Every scene comes from the real bird's habits: stealing snacks, shredding paper at the desk, guarding her box like a dinosaur, going off like a kitchen timer.

### Why this project exists

I started Tiny bird as a fun way to explore Claude's artistic abilities. It immediately became a case study in guiding Claude, and a showcase for why it pays to take the time to get the specifications right.

The method is simple. When I create a new character or setting, I iterate with Claude until it looks right. Then I fix that character's or setting's description in the `cockatiel-series` skill. The payoff is that new cartoons come quickly, because I never have to describe the same bird, people or rooms again: the skill already holds them.

This parallels writing a program. The skill is the specification and the shared library, each image is built on top of it, and refining the specification once saves rework on every image that follows. I expect this experience to improve how I use Claude Code on other projects.

This repo holds everything behind the series: the `cockatiel-series` skill (style guide and character record), the sixteen canonical images and the animations, the canvas source, and the Python scripts that draw it all.

<table>
  <tr>
    <td align="center" width="20%"><a href="images/mighty-dreams/"><img src="images/mighty-dreams/tiny-bird-mighty-dreams.png" width="160" alt="Tiny bird. Mighty dreams."></a><br><sub>#1. Mighty dreams</sub></td>
    <td align="center" width="20%"><a href="images/senior-reviewer/"><img src="images/senior-reviewer/tiny-bird-senior-reviewer.png" width="160" alt="Tiny bird. Senior reviewer."></a><br><sub>#2. Senior reviewer</sub></td>
    <td align="center" width="20%"><a href="images/total-bliss/"><img src="images/total-bliss/tiny-bird-total-bliss.png" width="160" alt="Tiny bird. Total bliss."></a><br><sub>#3. Total bliss</sub></td>
    <td align="center" width="20%"><a href="images/big-heart/"><img src="images/big-heart/tiny-bird-big-heart.png" width="160" alt="Tiny bird. Big heart."></a><br><sub>#4. Big heart</sub></td>
    <td align="center" width="20%"><a href="images/pure-dinosaur/"><img src="images/pure-dinosaur/tiny-bird-pure-dinosaur.png" width="160" alt="Tiny bird. Pure dinosaur."></a><br><sub>#5. Pure dinosaur</sub></td>
  </tr>
  <tr>
    <td align="center" width="20%"><a href="images/snack-burglar/"><img src="images/snack-burglar/tiny-bird-snack-burglar.png" width="160" alt="Tiny bird. Snack burglar."></a><br><sub>#6. Snack burglar</sub></td>
    <td align="center" width="20%"><a href="images/chief-inspector/"><img src="images/chief-inspector/tiny-bird-chief-inspector.png" width="160" alt="Tiny bird. Chief inspector."></a><br><sub>#7. Chief inspector</sub></td>
    <td align="center" width="20%"><a href="images/mighty-dreams-revisited/"><img src="images/mighty-dreams-revisited/tiny-bird-mighty-dreams-revisited.png" width="160" alt="Tiny bird. Mighty dreams (revisited)."></a><br><sub>#8. Mighty dreams (revisited)</sub></td>
    <td align="center" width="20%"><a href="images/fluff-factory/"><img src="images/fluff-factory/tiny-bird-fluff-factory.png" width="160" alt="Tiny bird. Fluff factory."></a><br><sub>#9. Fluff factory</sub></td>
    <td align="center" width="20%"><a href="images/kitchen-timer/"><img src="images/kitchen-timer/tiny-bird-kitchen-timer.png" width="160" alt="Tiny bird. Kitchen timer."></a><br><sub>#10. Kitchen timer</sub></td>
  </tr>
  <tr>
    <td align="center" width="20%"><a href="images/clean-freak/"><img src="images/clean-freak/tiny-bird-clean-freak.png" width="160" alt="Tiny bird. Clean freak."></a><br><sub>#11. Clean freak</sub></td>
    <td align="center" width="20%"><a href="images/stealth-master/"><img src="images/stealth-master/tiny-bird-stealth-master.png" width="160" alt="Tiny bird. Stealth master."></a><br><sub>#12. Stealth master</sub></td>
    <td align="center" width="20%"><a href="images/living-hat/"><img src="images/living-hat/tiny-bird-living-hat.png" width="160" alt="Tiny bird. Living hat."></a><br><sub>#13. Living hat</sub></td>
    <td align="center" width="20%"><a href="images/crumb-detective/"><img src="images/crumb-detective/tiny-bird-crumb-detective.png" width="160" alt="Tiny bird. Crumb detective."></a><br><sub>#14. Crumb detective</sub></td>
    <td align="center" width="20%"><a href="images/fluffy-potato/"><img src="images/fluffy-potato/tiny-bird-fluffy-potato.png" width="160" alt="Tiny bird. Fluffy potato."></a><br><sub>#15. Fluffy potato</sub></td>
  </tr>
  <tr>
    <td align="center" width="20%"><a href="images/flock-leader/"><img src="images/flock-leader/tiny-bird-flock-leader.png" width="160" alt="Tiny bird. Flock leader."></a><br><sub>#16. Flock leader</sub></td>
  </tr>
</table>

- **Showcase on the web:** https://aarongreenhouse.github.io/tiny-bird/ (GitHub Pages), a thumbnail of every canonical image with links to the full-size image and its animation, plus the promos
- **Series canvas:** https://claude.ai/artifact/WbHpfc9RzNBEofa3NAAidd ("Tiny Bird"), the working canvas with every draft and sheet
- **Showcase canvas:** https://claude.ai/artifact/WPHE1v9Af1XUcwQsLEcZHc ("Tiny Bird Showcase"), finished work only, for sharing. [`showcase.html`](showcase.html) shows the same work as a page of thumbnails with links, published on GitHub Pages and also viewable offline from a local clone.
- **History:** bundle made November 27, 2026; family characters added November 28; the older brother, image #9 and its animation added November 29; image #10 added December 1; moved to GitHub December 2, 2026; image #11 added December 4; image #12 and its animation added December 5; the logo corrected (tail behind the perch) December 6; the first promo, "Happy Hanukkah", added December 7; the showcase published on GitHub Pages December 7; image #13 and its animation added December 8; image #14 and its animation added December 11; image #15 and its animation added December 20; image #16 and its animation added December 20; the "Happy New Year" promo added December 20, 2026.

## How this repo is updated

The repo is the backup and history of the bundle. The Claude project's files stay the working copy, and the two keep the same folder layout.

- Each Claude thread works on its own `thread/<topic>` branch made from the latest `main` (for example `thread/image-11-clearing-the-table`).
- When the thread's work is final and approved, it copies the new and changed files in at the same paths, commits, and opens a pull request into `main`. Aaron reviews and merges it. Nothing is committed straight to `main`.
- Only canonical work goes in: drafts, sketches and update zips stay out. Plain Git, no LFS (the largest file is about 1.3 MB).

The full steps are in "GitHub repo" in [`skill/SKILL.md`](skill/SKILL.md).

## What's inside

| Folder | Contents |
|---|---|
| `skill/SKILL.md` | A copy of the `cockatiel-series` skill. The live skill in your account is the master. This copy is a backup and a reference. |
| `skill/reference/` | The skill's reference files, which the skill reads from here: `drawings.md` (SVG code for the bird, the girl, the man, the mother, the older brother, the sister, the boy and the computer), `settings.md` (home office, girl's room, kitchen, upstairs landing, any room), `canonical-images.md`, `animation.md` and `ideas.md` (the ideas for future images). These files are the only copy of that material, so keep them in this project. |
| `images/<title>/` | Each canonical image as a PNG (2160 × 2160), an SVG (fonts embedded) and an `.md` description of how it was made and refined. |
| `animation/` | "Snack burglar", "Chief inspector", "Mighty dreams", "Mighty dreams (revisited)", "Fluff factory", "Senior reviewer", "Total bliss", "Big heart", "Pure dinosaur", "Kitchen timer", "Clean freak", "Stealth master", "Living hat", "Crumb detective", "Fluffy potato" and "Flock leader", each as an MP4 with sound, a silent MP4 and an `-animation.md` description. |
| `images/family-lineup/` | The approved character lineup as a PNG (3840 × 2160) and an SVG (1920 × 1080, fonts embedded): the man, the mother, the older brother, the girl with the bird, the sister and the boy, to scale. It's a character sheet, not a canonical image. |
| `images/title-card/` | The series title card, "Tiny bird. Whole flock." (SVG 2400 × 800 with outlined text, PNG 4800 × 1600 and 2400 × 800, `.md`): a web header with the logo and all six people peeking up at the bird. |
| `images/logo/` | The series logo (SVG, transparent PNG, `.md`): "Tiny / Bird" and the bird on a forked branch perch (her tail passes behind it), on a sand sign shaped like a cage. |
| `images/social-preview/` | The repository's GitHub social preview (PNG 1280 × 640, SVG, `.md`): the logo hanging by its cord on the light day wall. Upload the PNG in the repo's Settings → General → Social preview. |
| `promos/<title>/` | Promos: seasonal or promotional images featuring the bird and the logo, kept apart from the numbered canonical images. Each has a PNG (2160 × 2160), an SVG (fonts embedded) and an `.md` description. No caption in the series format and no animation. So far: "Happy Hanukkah" and "Happy New Year". |
| `images/variants/` | Example outfit sheets (PNG, 1920 × 1080): four looks each for the man, the mother, the older brother, the girl, the sister and the boy, and four accessory moods for the bird. They're examples, not a closed list. |
| `showcase.html` | The showcase as a web page: thumbnails of the canonical images and promos, each opening the full-size image, with a link to the animation under each canonical image. It opens from a local clone by double-clicking (no server or build step). It uses the repo's own PNGs and MP4s by relative path. Written by `scripts/showcase/local.py`. |
| `index.html`, `.nojekyll` | For GitHub Pages: `index.html` sends the site's front page to `showcase.html`, and `.nojekyll` makes Pages serve the files as they are, without a Jekyll build. |
| `showcase/` | The source of the Tiny Bird Showcase canvas (`canvas.json` and its `*.dc.html` artboards): the title card on top, then the animated canonical images in a grid three pairs wide, each with its animation (with sound) beside it, and a "Promos" row below. |
| `canvas/` | The source of every artboard on the Tiny Bird canvas (`*.dc.html`) and the board layout (`canvas.json`). These are the master copy of images #1 and #2, which were drawn directly as HTML. |
| `scripts/` | The Python scripts that generate images #3–#16, the animations and the family lineup (see below). |
| `fonts/` | Space Grotesk 700 and Inter 400 (`.woff2`), which the renderers load for the caption. |
| `restore.sh` | Copies the scripts and fonts back into the folder layout they expect. |
| `project-instructions.md` | A draft of the instructions to paste into the Claude project. |

## The canonical images

| # | Title | Setting | Made from |
|---|---|---|---|
| 1 | Tiny bird. Mighty dreams. | Home office, night | `canvas/Main.dc.html` |
| 1 (animated) | Mighty dreams, 9 s with sound | Home office, night | `scripts/anim1/` |
| 2 | Tiny bird. Senior reviewer. | Home office, day | `canvas/ReviewerDay.dc.html` |
| 2 (animated) | Senior reviewer, 9 s with sound | Home office, day | `scripts/anim2/` |
| 3 | Tiny bird. Total bliss. | Girl's room, day | `scripts/gen3/scritch.py` |
| 3 (animated) | Total bliss, 9 s with sound | Girl's room, day | `scripts/anim3/` |
| 4 | Tiny bird. Big heart. | Girl's room, rainy day | `scripts/gen4/scene.py` (+ `room.py`) |
| 4 (animated) | Big heart, 9.5 s with sound | Girl's room, rainy day | `scripts/anim4/` |
| 5 | Tiny bird. Pure dinosaur. | Any room, floor | `scripts/gen5/scene2.py` (+ `room2.py`) |
| 5 (animated) | Pure dinosaur, 9.5 s with sound | Any room, floor | `scripts/anim5/` |
| 6 | Tiny bird. Snack burglar. | Kitchen, lunchtime | `scripts/gen6/scene.py` |
| 6 (animated) | Snack burglar, 9 s with sound | Kitchen | `scripts/anim/` |
| 7 | Tiny bird. Chief inspector. | Home office desk, day (zoomed) | `scripts/gen7/scene.py` |
| 7 (animated) | Chief inspector, 8 s with sound | Home office desk | `scripts/anim7/` |
| 8 | Tiny bird. Mighty dreams. (revisited) | Home office, night (established layout) | `scripts/gen8/scene.py` |
| 8 (animated) | Mighty dreams (revisited), 9 s with sound | Home office, night | `scripts/anim8/` |
| 9 | Tiny bird. Fluff factory. | Girl's room, day (cage play top) | `scripts/gen9/scene.py` |
| 9 (animated) | Fluff factory, 9.8 s with sound | Girl's room, day | `scripts/anim9/` |
| 10 | Tiny bird. Kitchen timer. | Kitchen, breakfast | `scripts/gen10/scene.py` |
| 10 (animated) | Kitchen timer, 9.8 s with sound | Kitchen, breakfast | `scripts/anim10/` |
| 11 | Tiny bird. Clean freak. | Kitchen, lunchtime | `scripts/gen11/scene.py` |
| 11 (animated) | Clean freak, 9.6 s with sound | Kitchen, lunchtime | `scripts/anim11/` |
| 12 | Tiny bird. Stealth master. | Upstairs landing, day | `scripts/gen12/scene.py` |
| 12 (animated) | Stealth master, 9 s with sound | Upstairs landing, day | `scripts/anim12/` |
| 13 | Tiny bird. Living hat. | Girl's room, day | `scripts/gen13/scene.py` |
| 13 (animated) | Living hat, 9.2 s with sound | Girl's room, day | `scripts/anim13/` |
| 14 | Tiny bird. Crumb detective. | Kitchen, lunchtime (under the table, floor level) | `scripts/gen14/scene.py` |
| 14 (animated) | Crumb detective, 9.5 s with sound | Kitchen, under the table | `scripts/anim14/` |
| 15 | Tiny bird. Fluffy potato. | Kitchen counter, late afternoon (close-up) | `scripts/gen15/scene.py` |
| 15 (animated) | Fluffy potato, 9.6 s with sound | Kitchen counter | `scripts/anim15/` |
| 16 | Tiny bird. Flock leader. | Any room, day (plant stand) | `scripts/gen16/scene.py` |
| 16 (animated) | Flock leader, 9.5 s with sound | Any room, day (plant stand) | `scripts/anim16/` |

**Character sheet:** "Tiny bird. The family. (character lineup)", 1920 × 1080, in the canvas's second row. Source: `canvas/FamilyLineup.dc.html`, made by `scripts/lineup/scene.py`.

**Series logo:** "Tiny bird. Logo.", final, in the canvas's third row after the five logo sketch boards (`canvas/LogoSketches.dc.html`, `LogoTakeTwo` to `LogoTakeFive`). Files: `images/logo/tiny-bird-logo.svg` (transparent, lettering as outlines, no fonts needed), `tiny-bird-logo.png` (2160 × 1775, transparent) and `tiny-bird-logo.md`. Source: `canvas/Logo.dc.html`, made by `scripts/logo/final.py`.

**Title card:** "Tiny bird. Whole flock. (title card)", 2400 × 800, in the canvas's fourth row. Files in `images/title-card/`. Source: `canvas/TitleCard.dc.html`, made by `scripts/titlecard/tc.py`.

## Promos

Promos are fun, standalone images for an occasion (a holiday, an announcement) that feature the bird and the series logo. They're part of the catalog but sit in their own section, apart from the numbered canonical images: they have no "Tiny bird. X Y." headline or subline (only a short greeting, if any), and no animation. On the canvas they're in the "Promos" row below the title card.

| Promo | Setting | Files | Made from |
|---|---|---|---|
| Tiny bird. Happy Hanukkah. | Night window, menorah on the sill; she daydreams of the Maccabees | `promos/happy-hanukkah/` | `scripts/promo-hanukkah/scene.py` |
| Tiny bird. Happy New Year. | Indoor party at midnight: the family in party hats cheers round her on the table; "Happy New Year 2027" | `promos/happy-new-year/` | `scripts/promo-new-year/scene.py` |

## The scripts

The scripts were written in Claude's cloud workspace and use absolute paths under `/home/claude/`. To use them again in a new chat:

1. Clone this repo (or upload the bundle, or just its `scripts/` and `fonts/` folders, to the chat or the project).
2. Run `sh restore.sh` (or ask Claude to). Wherever the repo sits, it copies everything back to `/home/claude/gen3` to `gen16`, `anim`, `anim1`, `anim7`, `anim8`, `anim9` and `lineup`, and the fonts to `/home/claude/export/`.
3. Each image's scene script writes `inner.svg` (the artwork) next to itself. Its `render*.py` turns that into a PNG at 2160 × 2160 (Playwright, Chromium), with the caption in HTML.

How each one runs:

- **#3 Total bliss:** `python3 gen3/scritch.py`, then `python3 gen3/render.py out.png`. `gen3/build.py` wraps a body into a canvas artboard. It's the template reused for every artboard: change its body path, title and output file name.
- **#4 Big heart:** `python3 gen4/scene.py`, then `python3 gen4/render.py out.png`. The defaults reproduce the final image, and `HX`, `HY` and `HR` nudge the bird's head.
- **#5 Pure dinosaur:** `python3 gen5/scene2.py`, then `python3 gen5/render2.py out.png`. The defaults reproduce the final image.
- **#6 Snack burglar:** the final pose needs these settings (the script's defaults are from draft 1):

  ```
  BX=760 BY=746 L=42 H=-38 LIFT=60 FL=40 HT=14 PX=490 GX=566 python3 gen6/scene.py
  python3 gen6/render.py out.png
  ```

  The settings mean:
  - `BX` and `BY`: the bird's feet.
  - `L` and `H`: her body lean and head angle.
  - `LIFT` and `FL`: her leg pose.
  - `HT`: the man's head tilt.
  - `PX`: the plate.
  - `GX`: the glass.
  - `PS`: the plate scale (0.8).
  - `TY`: the tablet height.
- **#7 Chief inspector:** `python3 gen7/scene.py`, then `python3 gen7/render.py out.png 2` (scale 2 gives 2160 × 2160). The defaults reproduce the final image. The render uses the system Chrome at `/usr/bin/google-chrome`.
- **#8 Mighty dreams (revisited):** `python3 gen8/scene.py`, then `python3 gen8/render.py out.png 2` (2160 × 2160) and `python3 gen8/export_svg.py out.svg`. The defaults reproduce the final image. `scene.py` cuts the bird, the dream and the room straight out of `canvas/Main.dc.html` and `canvas/ReviewerDay.dc.html` (restored to `/home/claude/canvas/project/`); `S`, `FX`, `FY`, `CX`, `CY` and `BS` move the bird and the dream. Canvas artboard: `canvas/MightyDreamsOffice.dc.html`.
- **#9 Fluff factory:** `python3 gen9/scene.py`, then `python3 gen9/render.py out.png 2` (2160 × 2160) and `python3 gen9/export_svg.py out.svg`. The defaults reproduce the final image (`BODY=A`). `FX`, `FY` and `S` move and scale the bird; `HR`, `HXo` and `HYo` set the sneeze's head jerk; `BODY` picks the body (`A` final, `C` oval with feathers, `P` pear, `L` layered). `wisp()` draws one tiny feather and `poke()` sets feathers sticking out of an outline. `gen9/build.py` writes the canvas artboard (`canvas/FluffStorm.dc.html`); `gen9/sheet.py` and `render_sheet.py` build the rough body sketches board (`canvas/FluffBodySketches.dc.html`) from the `bird_<k>.svg` files that `scene.py` writes.
- **#10 Kitchen timer:** `python3 gen10/scene.py`, then `python3 gen10/render.py out.png 2` (2160 × 2160) and `python3 gen10/export_svg.py out.svg`. The defaults reproduce the final image. Its kitchen code is copied from `gen6/scene.py` (image #6), so it runs on its own. `gen10/birdfn.py` holds `bird()`, the side-view contact-call pose (lean, head lift, crest up, beak opening and shriek lines are all arguments); `mug()` draws a logo mug (the logo comes from `gen10/logo_inner.svg`, cut from `images/logo/tiny-bird-logo.svg`); `millet()` draws one millet spray. `FX`, `FY` and `S` move the bird; `GX`, `GY` move the girl; `MUGX`, `BCX` and `PLX` move her mug, the bird's mug and the millet plate. `gen10/build.py` writes the canvas artboard (`canvas/WhereDidYouGo.dc.html`).
- **#11 Clean freak:** `python3 gen11/scene.py`, then `python3 gen11/render.py out.png 2` (2160 × 2160) and `python3 gen11/export_svg.py out.svg`. The defaults reproduce the final image. It reads `person()` from `lineup/scene.py` for the sister, so restore `lineup` too. `POSE=wipe` draws the rejected mid-wipe pose (head down on the table, ghost head, swish arcs), handy for an animation; `FLOWERS=1` adds a jug of flowers. `gen11/build.py` writes the canvas artboard (`canvas/BeakCleaning.dc.html`).
- **#12 Stealth master:** `python3 gen12/scene.py`, then `cd gen12 && node render.js out.png 2` (2160 × 2160; Node Playwright, with the caption and alt text from `caption.html`) and `python3 gen12/export_svg.py out.svg`. The defaults reproduce the final image. It reads `person()`, `arm()` and the awake bird from `lineup/scene.py`, so restore `lineup` too. `FL`, `WALLX`, `RY` set the floor line, the near wall and the handrail; `BS`, `BLEAN` the bird's scale and lean; `GX`, `GY` the boy. `portrait()` draws one framed school photo (`away=True` mirrors it, as for the older brother). `render.js` writes `body.html`, which `gen12/build.py` wraps into the canvas artboard (`canvas/HidingInPlainSight.dc.html`).
- **#13 Living hat:** `python3 gen13/scene.py`, then `cd gen13 && node render.js out.png 2` (2160 × 2160; Node Playwright, with the caption and alt text from `caption.html`) and `python3 gen13/export_svg.py out.svg`. The defaults reproduce the final image. It runs on its own: `room.py` is the day room from `gen3/scritch.py`, and the girl and beanbag are copied from `gen4/scene.py`. `GX` moves the girl, `GT` tilts her head, `BR` pivots the book, `BL` and `HR` set the bird's lean and head angle, `TL` lifts her tail. `render.js` writes `body.html`, which `gen13/build.py` wraps into the canvas artboard (`canvas/HeadPerch.dc.html`).
- **#14 Crumb detective:** `python3 gen14/scene.py`, then `cd gen14 && node render.js out.png 2` (2160 × 2160; Node Playwright, caption from `caption.html`) and `python3 gen14/export_svg.py out.svg`. The defaults reproduce the final image, and it runs on its own. It places everything by depth from a floor-level camera (`U` px per cm at depth 1, camera height `CAM`, horizon `H`; `DN` and `DF` are the table's near and far edges). `MD` and `GD` set how far away the man's and the girl's legs are, `BX`, `LEAN`, `HR`, `LIFT` and `CRB` the bird's position, lean, head angle, crouch and crest, `LRS` and `MAG` the lens size and magnification, `SEED` and `NCR` the crumbs, `NDUST` the dust and `SUNO` the sun patches. `render.js` writes `body.html`, which `gen14/build.py` wraps into the canvas artboard (`canvas/CrumbDetective.dc.html`).
- **#15 Fluffy potato:** `python3 gen15/scene.py` (it reads the people code from `lineup/scene.py`, so restore `lineup` too), then `cd gen15 && node render.js out.png 2` (2160 × 2160; Node Playwright, caption from `caption.html`) and `python3 gen15/export_svg.py out.svg`. The defaults reproduce the final image. `BX` and `RIM` place the bowl, `FX`, `FY`, `S`, `HD` and `TR` the bird (feet, scale, how far her head sinks into the fluff, her tail swung back over the pile), `FRY` the wedge in her beak, `K`, `GX` and `GT` the girl (scale, feet, head tilt), `ELX`/`ELY`/`HX`/`HY`/`HA` her reaching arm, and `PANX`, `CBX` and `UX` the pan, the cutting board and the utensil crock. `render.js` writes `body.html`, which `gen15/build.py` wraps into the canvas artboard (`canvas/FluffyPotato.dc.html`). `scene_v1_peeled.py` and `scene_v2_bare_wall.py` are drafts 1 and 2.
- **#16 Flock leader:** `python3 gen16/scene.py` (it reads the family's heads from `lineup/scene.py`, so restore `lineup` too), then `cd gen16 && node render.js out.png 2` (2160 × 2160; Node Playwright, caption from `caption.html`) and `python3 gen16/export_svg.py out.svg`. The defaults reproduce the final image. `pecker()` draws a cockatiel body tipped forward to peck, with her own head or a human head group in its place (`crown=True` adds her gold crown). `BS`, `FX`, `FY`, `LEAN`, `HR`, `HOX` and `HOY` place the real bird on the pot's rim; `CX`, `CY` the dream bubble, `FK` the flock's scale and `HK` the human heads' size; the `flock` list places each family member. `render.js` writes `body.html`, which `gen16/build.py` wraps into the canvas artboard (`canvas/FlockMentality.dc.html`).
- **Family lineup:** `python3 lineup/scene.py`, then `python3 lineup/render.py out.png 2` (3840 × 2160) and `python3 lineup/export_svg.py out.svg`. `person(kind, height, head_radius)` draws each character standing, facing right, feet at (0, 0); `arm()` draws the hanging arm. The render uses the system Chrome at `/usr/bin/google-chrome`. To refresh the canvas artboard, put the new `inner.svg` inside the `<svg>` of `canvas/FamilyLineup.dc.html`.
- **Outfit and accessory sheets:** `python3 lineup/variants.py` writes `var_<kind>.svg` for man, mother, elder (the older brother), girl, sister, brother (the boy) and bird; `python3 lineup/render_var.py <kind> out.png 2` renders one. It reuses `person()` from `lineup/scene.py`. Canvas artboards: `canvas/Variants*.dc.html`.
- **Logo:** `python3 logo/final.py out.svg 400` writes the logo's SVG elements (S = 400, the side of the square holding "Tiny / Bird"). Wrap them in `<svg viewBox="10 34 910 748">`, or render a transparent PNG with `python3 logo/shot_t.py out.svg out.png 910 748 2.3736 "10 34 910 748"` (2160 wide). `logo/logo5.py` draws the sign (`logo(X, Y, S, ..., style='arch')`; `plain` and `faint` are the rejected border options), `logo/outline.py` converts text to Space Grotesk outlines (needs `fonttools`, `brotli` and `uharfbuzz`, and reads `sg700.woff2` from `/home/claude/export/`), and `logo/birdparts.py` is the bird.
- **Title card:** `PS=1.45 FY=1570 EX=150 MX=410 WX=665 GX=1815 SX=2055 BX=2285 python3 titlecard/tc.py` (also in `titlecard/settings.txt`) writes `titlecard/card.svg`, the inner elements of a 2400 × 800 SVG. It imports `logo()` from `logo/logo5.py` and `person()` from `lineup/scene.py`, so run `restore.sh` first. Render it with `python3 logo/shot_t.py titlecard/card.svg out.png 2400 800 2`.
- **Social preview:** `python3 social/social.py <path>/images/logo/tiny-bird-logo.svg out.svg`, then `node social/render.js out.svg out.png` (1280 × 640). It places the final logo, unchanged, on the day wall #dfe6ee, hanging by a cord as on the title card.
- **Happy Hanukkah promo:** `python3 promo-hanukkah/scene.py`, then `cd promo-hanukkah && node render.js out.png 2` (2160 × 2160) and `python3 promo-hanukkah/export_svg.py out.svg`. The defaults reproduce the final image. It reads the final logo straight from `images/logo/tiny-bird-logo.svg` in the project files (set `LOGO` to point elsewhere). `bird(dream, tilt)` draws her as a Maccabee. `promo-hanukkah/build.py <path>/PromoHanukkah.dc.html` writes the canvas artboard.
- **Happy New Year promo:** `python3 promo-new-year/scene.py` (it reads the family from `lineup/scene.py`, so restore `lineup` too), then `cd promo-new-year && node render.js out.png 2` (2160 × 2160) and `python3 promo-new-year/export_svg.py out.svg`. The defaults reproduce the final image. It wraps the lineup's heads and `arm()` for party mode (grins, `hat(col, top, dx)`, and the `toast`, `cheer` and `horn` arm poses); `birdparty.py` is the bird in her party hat with her horn. `TT`, `K`, `TILT`, `BX`, `BS`, `BTILT` and `YEAR` are the main settings. `promo-new-year/build.py <path>/PromoHappyNewYear.dc.html` writes the canvas artboard. `scene_v1_clock.py`, `scene_v2_garden.py` and `scene_v3_bored.py` are the earlier takes.
- **Mighty dreams animation:** `scripts/anim1/` (restored to `/home/claude/anim1`). It is self-contained: `still_inner.svg` is the still's artwork from `Main.dc.html`. Run `python3 anim1/page.py` once. `python3 anim1/film.py keys 3.7 5.35` draws check frames, `python3 anim1/film.py full video.mp4` renders the video, and `python3 anim1/audio.py` makes `sfx.wav`. Mux with the ffmpeg line below.
- **Senior reviewer animation:** `scripts/anim2/` (restored to `/home/claude/anim2`). It is self-contained: run `python3 anim2/page.py` once (it cuts the still out of `canvas/ReviewerDay.dc.html`, restored to `/home/claude/canvas/project/`). `python3 anim2/film.py keys 2.3 4.45 4.98` draws check frames, `python3 anim2/film.py full video.mp4` renders the video, and `python3 anim2/audio.py` makes `sfx.wav`. Mux with the ffmpeg line below. With no settings, `ascene.build({})` reproduces the still.
- **Total bliss animation:** `scripts/anim3/` (restored to `/home/claude/anim3`). It reuses the still's own script, so restore `gen3` too and run `python3 gen3/scritch.py` and `python3 gen3/render.py /tmp/x.png` once (for `gen3/page.html`), then `python3 anim3/page.py` once. `python3 anim3/check.py` confirms the animated scene reproduces the still (0 pixels different). `python3 anim3/film.py keys 1.2 3.8 4.55 6.3 8.9` draws check frames, `python3 anim3/film.py full video.mp4` renders the video, and `python3 anim3/audio.py` makes `sfx.wav`. Mux with the ffmpeg line below.
- **Big heart animation:** `scripts/anim4/` (restored to `/home/claude/anim4`). It rebuilds the still from `gen4/room.py`, so restore `gen4` too; `python3 anim4/page.py` once (it writes `page.html` from `gen4/page.html`). `python3 anim4/ascene.py` confirms that `build()` with no settings reproduces the still. `python3 anim4/film.py keys 0.0 1.7 2.9 4.3 4.9 5.85 9.4667` draws check frames, `python3 anim4/film.py full video.mp4` renders the video, and `python3 anim4/audio.py` makes `sfx.wav` (rain, sniffles, chirp, coo, chime, heartbeat). Mux with the ffmpeg line below.
- **Pure dinosaur animation:** `scripts/anim5/` (restored to `/home/claude/anim5`). It cuts the room and props out of `gen5/room2.py` and `gen5/scene2.py`, so restore `gen5` too, and run `python3 gen5/scene2.py` and `python3 gen5/render2.py /tmp/x.png` once (for `gen5/page2.html`), then `python3 anim5/page.py` once. `ascene.build(ascene.STILL)` reproduces the still, which the clip matches at 4.6 s. `python3 anim5/film.py keys 0.5 2.6 3.6 4.25 4.6 6.8 8.3` draws check frames, `python3 anim5/film.py full video.mp4` renders the video, and `python3 anim5/audio.py` makes `sfx.wav` (sleeve rustle, hiss, SKREEE!, whoosh, fluff, peep). Mux with the ffmpeg line below.
- **Snack burglar animation:** `scripts/anim/` (restored to `/home/claude/anim`). `anim/ascene.py` is the scene with per-frame settings, and `anim/frames.py` is the timeline (what happens when). `python3 anim/film.py keys 1.5 3.3 4.0 6.6` draws check frames, and `python3 anim/film.py full out.mp4` renders the video. `python3 anim/audio.py` makes `sfx.wav` (tippy taps, tug, slurp, "Huh?"). Mux with the ffmpeg line below. `film.py` uses `gen6/page.html` as its page, so restore `gen6` too.
- **Chief inspector animation:** `scripts/anim7/` (restored to `/home/claude/anim7`). `python3 anim7/film.py keys 1.2 4.2` draws check frames, `python3 anim7/film.py full video.mp4` renders the video, and `python3 anim7/audio.py` makes `sfx.wav`. Mux with the ffmpeg line below. It uses `gen7/page.html`, so run `gen7/render.py` once first.
- **Mighty dreams (revisited) animation:** `scripts/anim8/` (restored to `/home/claude/anim8`), a copy of `anim1` placed in the revisited office. It is self-contained: `still_inner.svg` is `gen8/inner.svg`. Run `python3 anim8/page.py` once, then the same `keys`, `full` and `audio.py` commands as anim1, with `anim8` in place of `anim1`. Mux with the ffmpeg line below.
- **Fluff factory animation:** `scripts/anim9/` (restored to `/home/claude/anim9`). Run `python3 anim9/page.py` once (it cuts the room out of `gen9/scene.py` into `room.svg` and writes `page.html` from the still's render page, so restore `gen9` too). `python3 anim9/film.py keys 2.3 3.1 5.9 6.85` draws check frames, `python3 anim9/film.py full video.mp4` renders the video, and `python3 anim9/audio.py` makes `sfx.wav`. Mux with the ffmpeg line below. `ascene.py` replays the still's random sequence, so every feather matches the still at the sneeze (6.75 s).
- **Kitchen timer animation:** `scripts/anim10/` (restored to `/home/claude/anim10`). It cuts the still's room out of `gen10/scene.py`, so restore `gen10` too, and run `python3 gen10/scene.py` and `python3 gen10/render.py /tmp/x.png` once (for `gen10/page.html`), then `python3 anim10/page.py` once. `python3 anim10/check.py` confirms `build(STILL)` reproduces the still (0 pixels different), and the clip matches it at 6.1 s. `python3 anim10/film.py keys 0.42 2.3 4.65 5.5 6.1 7.17 7.8 9.7` draws check frames, `python3 anim10/film.py full video.mp4` renders the video, and `python3 anim10/audio.py` makes `sfx.wav` (footsteps, seed crunches, peeps, clock ticks, WHEEEP?!, chirr). Mux with the ffmpeg line below.
- **Clean freak animation:** `scripts/anim11/` (restored to `/home/claude/anim11`). It executes the still's own code from `gen11/scene.py` in segments, so restore `gen11` and `lineup` too; then run `python3 anim11/page.py` once (it renders the still once if needed). `python3 anim11/check.py` confirms `build(STILL)` reproduces the still (0 pixels different), and `python3 anim11/frames.py` confirms the clip matches it at 7.3 s. `python3 anim11/film.py keys 1.1 1.6 2.5 4.75 5.3 6.4 7.3` draws check frames, `python3 anim11/film.py full video.mp4` renders the video, and `python3 anim11/audio.py` makes `sfx.wav` (fork clinks, tea sips, fwips, toe taps, chirps, tings, "Huh?"). `frames.wipe_pose()` is a reusable per-frame solver that puts her beak on a target point by lean, head turn and a small foot shift. Mux with the ffmpeg line below.
- **Stealth master animation:** `scripts/anim12/` (restored to `/home/claude/anim12`). It carries the still's own code from `gen12/scene.py` verbatim and redraws only the bird, her tail, the boy and a butterfly, so restore `gen12` and `lineup` too. Python Playwright isn't needed: frames go through Node. Run `node gen12/render.js /tmp/x.png` (from `gen12`) once for `gen12/page.html`, then `python3 anim12/page.py` once. `python3 anim12/ascene.py` confirms `build()` returns the still's SVG text exactly, and `python3 anim12/frames.py` confirms the clip matches the still at 6.9 s. `python3 anim12/dump.py keys 0.7 1.6 2.8 3.5 4.45 5.8` then `node anim12/film.js keys` draws check frames; `python3 anim12/dump.py full` then `node anim12/film.js full video.mp4` renders the video; `python3 anim12/audio.py` makes `sfx.wav` (wave swishes, ruffle, tippy taps, fmp, tiks, "Hmm", tail swishes). Mux with the ffmpeg line below.
- **Living hat animation:** `scripts/anim13/` (restored to `/home/claude/anim13`). `ascene.py` holds the text of `gen13/scene.py` with the moving parts read from per-frame settings, so restore `gen13` too. Frames go through Node. Run `python3 gen13/scene.py` and `node gen13/render.js /tmp/x.png` (from `gen13`) once, then `python3 anim13/page.py` once. `python3 anim13/ascene.py` confirms `build({})` returns the still's SVG text exactly, and `python3 anim13/frames.py` confirms the clip matches the still at 7.0 s. `python3 anim13/dump.py keys 1.85 3.4 4.05 5.2 6.6` then `node anim13/film.js keys` draws check frames; `python3 anim13/dump.py full` then `node anim13/film.js full video.mp4` renders the video; `python3 anim13/audio.py` makes `sfx.wav` (page turn, taps, ruffle, scritches, chirrs, sigh). Mux with the ffmpeg line below.
- **Crumb detective animation:** `scripts/anim14/` (restored to `/home/claude/anim14`). `ascene.py` patches the text of `gen14/scene.py` so the moving parts read per-frame settings, so restore `gen14` too. Frames go through Node. Run `python3 gen14/scene.py` and `node gen14/render.js /tmp/x.png` (from `gen14`) once, then `python3 anim14/page.py` once. `python3 anim14/frames.py` prints the settings at the still (7.0 s). `python3 anim14/dump.py keys 1.93 4.2 4.55 5.6 7.0` then `node anim14/film.js keys` draws check frames; `python3 anim14/dump.py full` then `node anim14/film.js full video.mp4` renders the video; `python3 anim14/audio.py` makes `sfx.wav` (fork clinks, taps, tiks, crunches, pat, "prrp?", chirr). Mux with the ffmpeg line below.
- **Fluffy potato animation:** `scripts/anim15/` (restored to `/home/claude/anim15`; restore `gen15` and `lineup` too). `ascene.py` executes `gen15/scene.py` in segments, drawing the room and the bowl once and only the pan's wedges and steam, the bird and the girl per frame. Run `python3 anim15/page.py` once. `python3 anim15/dump.py keys 1.3 2.45 2.58 3.3 6.6` then `node anim15/film.js keys` draws check frames; `python3 anim15/dump.py full` then `node anim15/film.js full video.mp4` renders the video; `python3 anim15/audio.py` makes `sfx.wav` (sizzle, humming, hops, taps, tik, rustles, chirrs, "Huh?", crunches, gulp). The still is at 6.9 s. Mux with the ffmpeg line below.
- **Flock leader animation:** `scripts/anim16/` (restored to `/home/claude/anim16`; restore `gen16` and `lineup` too). `ascene.py` executes `gen16/scene.py` once with markers, keeps the room, stand and pot as one layer, and redraws the real bird, flying chips, the trail circles, the opening bubble and each flock member per frame; `frames.py` drives the real and dream bird from one pecking track (they move in sync) and each family member on their own tempo, with the flock calls and the payoff. `python3 anim16/check.py` then `node anim16/film.js keys` (after copying `check.jsonl` to `keys.jsonl`) confirms `build(STILL)` matches the still. Run `python3 anim16/page.py` once; `python3 anim16/dump.py full` then `node anim16/film.js full video.mp4` renders the video; `python3 anim16/audio.py` makes `sfx.wav` (chip pecks, bloops, garden birds, flock whistles, peeps, chir-RUP, chirr). The still is from 8.1 s. Mux with the ffmpeg line below.

**Adding the sound:** each animation's `audio.py` writes `sfx.wav`, which is muxed onto the silent render with ffmpeg:

```
ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest out.mp4
```

Images #1 and #2 have no image scripts (their animations, `anim1` and `anim2`, cut the artwork from the canvas). Their artwork lives in the canvas artboards; to rework one, start from its `.dc.html`.

## The showcase canvas

"Tiny Bird Showcase" (https://claude.ai/artifact/WPHE1v9Af1XUcwQsLEcZHc, made November 30, 2026) holds only finished work, for sharing the series. The title card ("Tiny bird. Whole flock.", 4800 × 1600) runs across the top. Below it, the canonical images sit in series order in a grid of pairs, three pairs to a row (sixteen pairs since December 20, 2026, when "Flock leader" was added): each image (1080 × 1080, the 2160 PNG) with its animation right beside it (the MP4 with sound, with the still as its poster, controls on, looping). Below the grid, a "Promos" row holds the finished promos (images only, no animation), starting with "Happy Hanukkah" (added December 7, 2026). No drafts, sketches, variant sheets, lineups or logo boards go on it.

The artboards show uploaded copies of the PNGs and MP4s by their asset address (`/_blob/<id>`) on that canvas, so the files in `showcase/` only work on it. `scripts/showcase/build.py` writes them: to add a new finished image, upload its PNG and MP4 to the showcase canvas, add a line to `items` with the two new asset ids, and run it (it writes to `/home/claude/showcase/project/`). For a new promo, upload just its PNG and add a line to `promos`.

### The showcase on the web (GitHub Pages)

`showcase.html` is published with GitHub Pages at https://aarongreenhouse.github.io/tiny-bird/ (since December 7, 2026). Pages serves the `main` branch from the repo root (Settings → Pages → "Deploy from a branch", `main`, `/ (root)`), so every merge to `main` updates the site within a minute or two; there is no build step or workflow. `index.html` redirects the front page to `showcase.html`, and `.nojekyll` stops Pages from running Jekyll over the repo's Markdown. Because the page loads the PNGs and MP4s by relative path, the same file works on the web and offline. The repo must stay public for Pages to work on a free GitHub plan.

### Viewing the showcase locally

The `showcase/` files don't render in a local clone, because their `/_blob/` addresses exist only on the online canvas. For a local view, open [`showcase.html`](showcase.html) at the repo root in any browser (double-click it; no server needed). Its layout differs from the canvas (since December 7, 2026): the title card on top, then the sixteen images in series order as thumbnails, four per row (three, two or one on narrower windows). Clicking a thumbnail opens the full-size 2160 PNG. Under each thumbnail are its headline and two links: "Full-size image" (the PNG) and "Animation (<length>, with sound)" (the MP4 with sound, which the browser plays on its own page). The "Promos" section below uses the same thumbnails, with only the image link, since promos have no animation.

`scripts/showcase/local.py` writes it, using the files in `images/` and `animation/` by relative path. To add a new finished image, add a line to `ITEMS` in series order (folder name, headline, animation length, alt text) and run `python3 scripts/showcase/local.py` from the repo. Promos go in `PROMOS` (folder name, title, alt text) and appear in a "Promos" section below the grid, using the PNGs in `promos/`. It stops with a list of any PNG or MP4 that's missing.

## Still to come

The skill's "Ideas for future images" lists nine scenarios not yet made ("Fluff storm" became image #9, "Where'd you go?!" became image #10, "Beak cleaning" became image #11, "Hiding in plain sight" became image #12 and "Head perch" became image #13, "Crumb detective" became image #14 and "Fluffy potato" became image #15):

1. Sink sprint (best as an animation)
2. Love hurts
3. Forearm perch
4. Beak grinding (cartoon)
5. Random acts of violence
6. Clearing the table
7. Geese (the sunroom)
8. Chores
9. Morning zoomies
