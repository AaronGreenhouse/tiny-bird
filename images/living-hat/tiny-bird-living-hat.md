# Tiny bird. Living hat.

Canonical image #13 in the "Tiny bird" series, made December 8, 2026 from idea #1, "Head perch".

- **Files:** `tiny-bird-living-hat.png` (2160 × 2160), `tiny-bird-living-hat.svg` (1080 × 1080, fonts embedded) and this description.
- **Canvas:** the artboard "Tiny bird. Living hat." (`canvas/HeadPerch.dc.html`) on the Tiny Bird canvas, after "Tiny bird. Stealth master.".
- **Scripts:** `scripts/gen13/` (restored to `/home/claude/gen13`). `python3 gen13/scene.py` writes `inner.svg`; `cd gen13 && node render.js out.png 2` renders the 2160 × 2160 PNG with the caption (Node Playwright; the caption and alt text live in `caption.html`, and the fonts load from `/home/claude/export/`); `python3 gen13/export_svg.py out.svg` writes the SVG. `render.js` also writes `body.html`, which `gen13/build.py` wraps into the canvas artboard. The defaults reproduce the final image. `room.py` is the girl's room on a sunny day, copied from `gen3/scritch.py` (image #3) with the rug moved under the beanbag; the girl and the beanbag come from `gen4/scene.py` (image #4). It runs on its own.
- **Animated:** "Living hat", 9.2 s with sound (approved December 8, 2026), in `animation/` (`scripts/anim13/`); see `animation/tiny-bird-living-hat-animation.md`.
- **Settings:** `GX` the girl's group (408, the feet anchor; Big heart used 468), `GT` her head tilt down toward the book (10°), `BR` the book's pivot (18°), `BL` the bird's body lean (4°), `HR` her head angle (8°, slightly tucked), `TL` how far her tail is lifted back over the girl's hair (30°).

## Story

Head perch, a real habit: she loves to sit on people's heads. On a sunny afternoon the girl sits sunk into her terracotta beanbag, knees up, reading a book. The bird has settled on top of her head like a hat, fluffed up, wearing a little nightcap, eyes closed in perfect comfort. The girl reads on as if nothing were up there.

## Caption

"Tiny bird. / Living hat." Subline: "The comfiest nest in the house." Dark text (#262b40 / #3d4463) on the plain wall, caption box raised to bottom 106 px, as in Big heart. SVG baselines 865, 918, 966.

## The setting: the girl's room, day

The day room from "Total bliss": wall #b9c8d6, the big white-framed window with trees, sky and a pale sun, the roller shade, the cage on its stand at the left with the door open, the two posters on the right wall, the wood floor with its sun patch, and the round purple rug, here centred under the beanbag (cx 440).

## The girl

Big heart's seated girl and beanbag, at the same 1.12× scale, moved 60 px left (`translate(408 985) scale(1.12) translate(-450 -985)`) so the beanbag clears the caption. She sits fairly upright with her knees up. The reference head is tilted 10° down toward the book, with her blue eye lowered to it and a small smile. She wears her default matched outfit: slate-blue top (#6b7fa8, darker arm #5a6d94, lighter near arm #7b8fb8), navy jeans, and tan (#c9a45c) belt, shoes and hair clip.

**The book:** a green hardcover (#4f6b5c, spine #3a5546) held open on her knees, its spine pointing away from her into the room and its open pages facing up toward her eyes. We see the far page (cream #f4efe2 with grey text lines) and the near half's back cover, which has a few lines of blurb and a small white barcode. Her near hand holds it at the bottom, her far hand behind it.

## The cockatiel

The reference side-view bird at 0.5 scale, facing right, standing on top of the girl's head inside the head group, counter-rotated by the head's tilt so she stays upright. She's sunk into the hair: a little mound of blonde waves covers her feet. Her body is a touch rounder (fluffed up), leaning 4° forward, and her tail is lifted 30° so it drapes back over the girl's hair. Her head is tucked 8°, with a happy closed eye, a pink blush and the upturned crease at the beak.

**The nightcap** (the skill's "sleepy" accessory): slate blue (#6b7fa8) with two cream (#eef1f7) stripes and a cream band, slumped over the back of her head, with a cream bobble drooping behind her. Her three crest feathers are redrawn over the cap so they stay fully visible.

## How it got here

1. Draft 1: "Tiny bird. / Head honcho." The bird stood tall, chest out, beak up and half-lidded, looking extremely important. The book was an open book in side view. Aaron found the book hard to read and the bird too serious, and asked for comfortable instead of important.
2. Draft 2: the bird fluffed up and settled into the hair, eyes happily closed. The caption became "Living hat." The book became a cover facing the viewer, but it opened into the room, away from her.
3. Drafts 3 to 5: the book turned so its open pages face her, then pivoted until the pages tilt up toward her eyes. A plum blanket was tried, first as a ring tucked around her (it read as a purple hat on the girl), then as a shawl over her shoulders. Aaron didn't like the blanket.
4. Draft 6 (final): a nightcap instead of the blanket, and the visible cover made a back cover (blurb and barcode, no title).
