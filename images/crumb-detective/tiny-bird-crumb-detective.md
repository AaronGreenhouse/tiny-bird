# Tiny bird. Crumb detective.

Canonical image #14 in the "Tiny bird" series, made December 10–11, 2026 from idea #9, "Crumb detective".

- **Files:** `tiny-bird-crumb-detective.png` (2160 × 2160), `tiny-bird-crumb-detective.svg` (1080 × 1080, fonts embedded) and this description.
- **Canvas:** the artboard "Tiny bird. Crumb detective." (`canvas/CrumbDetective.dc.html`) on the Tiny Bird canvas, after "Tiny bird. Living hat.".
- **Scripts:** `scripts/gen14/` (restored to `/home/claude/gen14`). `python3 gen14/scene.py` writes `inner.svg`; `cd gen14 && node render.js out.png 2` renders the 2160 × 2160 PNG with the caption (Node Playwright; the caption and alt text live in `caption.html`, fonts from `/home/claude/export/`); `python3 gen14/export_svg.py out.svg` writes the SVG. `render.js` also writes `body.html`, which `gen14/build.py` wraps into the canvas artboard. The defaults reproduce the final image. It runs on its own.
- **The first floor-level image.** The camera sits under the kitchen table, about 60 cm off the floor. Everything is placed by depth `d` (1 = her distance): `fy(d)` is the floor line at that depth, `hy(h, d)` a height in cm, and sizes scale by `U / d` px per cm.
- **Settings:** `U` (10 px per cm at d = 1), `CAM` the camera height (60 cm), `H` the horizon (222). `DN` and `DF` are the tabletop's near and far edges (0.68, 1.6); `NLX` and `DNL` place the near table leg. `MD` and `MK` set the man's depth and knee (1.4, 250); `GD` and `GHIP` the girl's (1.65, 990). For the bird: `BD` her depth (1.0), `BX` her feet (290), `LEAN` her forward tip (52°), `HR` her head turn (6°), `CRB` how far the crest is swept back (−20°), `LIFT` her leg length (34), `TL` her tail lift (30°). `LRS` the lens radius (44), `LDX` and `LCH` its place under her beak, `MAG` the magnification (4.2), `HL` and `HA` the handle's length and angle. `SEED` and `NCR` scatter the crumbs, `DSEED` and `NDUST` the dust, `SUNO` the sun patches' opacity (0.2).

## Story

Crumb detective, a real habit: after a meal she wanders the floor under the kitchen table, pecking up crumbs one by one. Here she's in a tweed deerstalker, holding a magnifying glass in her wing over the crumb right under her beak, which is open to eat it. Crumb dust around her feet and a few crumbs stuck to her beak show she's already eaten plenty. Above her, the man and the girl sit at lunch, only their legs showing.

## Caption

"Tiny bird. / Crumb detective." Subline: "The evidence is delicious." Dark text (#262b40 / #3d4463) on the plain floor, caption box at the default bottom 80 px but 480 px wide, so "Crumb detective." fits on one line. SVG baselines 891, 944, 992.

## The setting: under the kitchen table

The kitchen seen from the floor. Across the top, the tabletop: its front edge (#c4935f, #9a6a44) and its underside in a lighter, warmer wood (#a07a56, board seams #936e4c, a thin far rail #8a5f3e). A table leg close to the camera on the left (#8a5f3e) and a far leg behind the man (#7a5236). Far behind, the bottom of the kitchen: the counter's cream base cabinets with silver handles and a pale toe kick, and the sliding door with the lawn, the cream picket fence and the trees outside. The wood floor (#b08a66) with sparse plank lines, and two long, pale sun patches (#fff3d6 at 20%) slanting in from the door, kept clear of the caption.

## The people (legs only)

- **The man**, at the left end, facing right: navy trousers (#3d4463, far leg #323853), a grey sock and dark shoes, thighs coming in from the left edge on his chair (#6b5240 / #5b4636), shins straight down.
- **The girl**, on the far side, facing left toward the bird: slate-blue jeans (#6b7fa8, far leg #5d6f96), white ankle socks and tan shoes (#c9a45c), on her chair, which runs off the right edge. Her tan shoe points at the bird.

## The cockatiel

The reference side view, facing right, at scale 1.13 (twice life size, as always), tipped 52° forward from her feet with her head turned 6° further, so she crouches with her beak right over a crumb. Her legs come from under her belly (found by `body_bottom()`), both feet on the floor; her tail lifts behind her. Her near wing swings forward, and its tip grips the handle of a magnifying glass (dark wood handle, navy rim #3d4463, pale lens with a white glint), like the Maccabee's hammer in the Hanukkah promo. The lens sits over the crumb under her beak, which shows 4.2× bigger through it. Her beak is open a little (dark mouth #6e6460, lower beak #8a807c), with five tiny crumbs stuck to it. Awake dot eye under a raised, curved brow.

**The deerstalker:** tweed tan (#c9a45c) with a check of thin #a8823e lines, peaks front and back and the ear flaps tied on top (#a8823e), set back 24° on her head so it stays on top when she bends down. Her crest pokes up through it, swept back a little against the head turn.

**The crumbs:** small irregular bread crumbs in #e8cf9a, #d9b27a and #c9a45c, the bigger ones with a crusty #b07a45 edge, scattered over the whole floor and sized by depth. Crumbs behind the legs and chairs are drawn under them. Fine dust (tiny circles in the same colours) lies around her feet and under the glass.

## How it got here

1. Draft 1: the low camera (about 33 cm), with the tabletop's underside overhead, the man's legs from the left, the girl's on the far side. She held the glass up to her eye in a raised foot, her eye showing big through it. Caption "Every crumb is a clue."
2. Draft 2: the glass held in her wing tip instead (Aaron's idea, like the Maccabee's hammer), leaning far forward to peck. Subline "Every crumb is a clue, and they are delicious."
3. Draft 3: her legs moved under her belly (they had seemed to come out of her tail). The glass held out front over a crumb, so the gag no longer blocks the pecking. Beak slightly open. The subline became "The evidence is delicious.", so "crumb" isn't used twice.
4. Draft 4: the glass right under her beak, over the crumb she's about to eat. A more compact pose (she looked stretched). Crumbs scattered over the floor, not in a trail. Camera raised and pulled back, for less tabletop.
5. Draft 5: no crumbs on the table leg or the girl's leg (crumbs behind them drawn first); the crumb in the lens much bigger.
6. Draft 6: crumb dust around her and crumbs on her beak, to show she's been eating.
7. Draft 7: the man and the girl moved closer to the camera (they looked far away).
8. Draft 8: sun patches from the door, and a napkin, pea and blueberry on the floor. Aaron kept the sun and dropped the clutter.
9. Draft 9 (final): the clutter removed; the underside lighter and a little shallower, with a thinner far rail.
