# Tiny bird. Kitchen timer.

Canonical image #10 in the "Tiny bird" series, made December 1, 2026 from idea #3, "Where'd you go?!".

- **Files:** `tiny-bird-kitchen-timer.png` (2160 × 2160), `tiny-bird-kitchen-timer.svg` (1080 × 1080, fonts embedded) and this description.
- **Canvas:** the artboard "Tiny bird. Kitchen timer." (`canvas/WhereDidYouGo.dc.html`) on the Tiny Bird canvas, after "Fluff storm. Body sketches.".
- **Scripts:** `scripts/gen10/` (restored to `/home/claude/gen10`). `python3 gen10/scene.py`, then `python3 gen10/render.py out.png 2` (2160 × 2160) and `python3 gen10/export_svg.py out.svg`. The defaults reproduce the final image. `gen10/build.py` writes the canvas artboard.

## Story

Breakfast time, 8 o'clock. The girl sat down with her coffee and her tablet, then got up for a moment to fetch her plate of scrambled eggs. The second she left, the bird panicked: alone on the kitchen table, beside her own little plate of millet, she screams a contact call after her ("WHEEEP?!"). The girl is already walking back in from the left, plate in hand, smiling. She was gone four seconds.

This is the real cockatiel habit of the loud contact call to a flock mate who has disappeared.

## Caption

"Tiny bird. / Kitchen timer." Subline: "You were gone four whole seconds." Dark text (#262b40 / #3d4463), caption box raised to bottom 106 px, on the floor under the table. SVG baselines y = 868, 921 and 966 at x = 1024.

The headline was Aaron's: a kitchen timer goes off loudly after a set time, and it fits both the kitchen and the "four seconds" subline. "Lonely siren." was the working title.

## The cockatiel

- **Placement:** feet at (816, 736) on the table, scale 0.5 (the kitchen's series scale), facing left toward the doorway: `translate(816 736) scale(-0.5 0.5) translate(-276 -905)`.
- **Pose (contact call):** `bird()` in `gen10/birdfn.py`.
  - Body, wing and tail rotated 28° forward around her feet (276, 905), so she leans hard toward where the girl went.
  - A grey neck (two ellipses, #8a8f98 and #a7abb3) bridges the leaning body and the head.
  - The head group moves with the lean, is pushed out (10, 2) and lifted −14°.
  - **Crest straight up:** her three crest feathers rotated 28° around the head centre and scaled 1.12.
  - **Beak wide open:** the reference upper mandible rotated −14° around (358, 652), the lower mandible (#8a807c) rotated 20° down around (356, 668), a dark mouth (#4a2f35) and a pink tongue (#c98a8a).
  - **Eye:** the awake dot (r 7, white highlight) under a gently raised, curved pale brow (#c3c6cb). Never a brow slanting down to the beak.
  - **Shriek lines:** seven thick yellow (#f2b632, 11 px, round caps) dashes around her head, in the head's own frame.
- **The burst:** a jagged yellow burst centred at (590, 420) on the sliding door's glass, "WHEEEP?!" in Space Grotesk 700, 38 px, #262b40, rotated −5°, with its pointer aimed at her beak.

## The girl

- At the left edge, walking in, so only the front of her face, her near arm and her plate are in frame. Standing figure from the family lineup at scale 1.0 (head radius 49), feet at (−10, 1016), slightly in front of the counter.
- **Outfit:** her default matched outfit: slate-blue top #6b7fa8, navy jeans, tan belt, shoes and hair clip.
- **Walking:** back leg rotated 10° back, front leg 14° forward with the foot tilted.
- **Head:** the reference head, tilted 4°, with her calm, warm smile, looking ahead into the room.
- **The eggs:** her near arm bent with the forearm forward, hand under a white plate (rim #fbfaf6, side #d8cfc0, well #ece6da) of scrambled eggs: a low, lumpy mound of soft curds (#f2c94c, an irregular outline, not balls) with lighter folds (#f8e39a) and a few chives (#6f9a6a). Round yellow balls were tried first and read as lemons.

## The table

- **Her place:** the empty kitchen chair at the left end, pushed back a little (the "Snack burglar" chair moved −176 px). In front of it, at the chair-side edge of the table: her tablet on its folding stand, and next to it her coffee mug.
- **Mugs:** `mug()` in `scene.py`: a cream mug (#f4f1ea) with a handle on the right and the series logo printed on its side (the real logo, `images/logo/tiny-bird-logo.svg`, embedded as a nested `<svg>`; its ids are prefixed per mug). Her mug is 72 × 76 with coffee (#6b4a32). The bird has her own smaller matching mug, 38 × 36, with water (#c6dbea), because caffeine is toxic to birds.
- **Her breakfast:** a small white plate with three millet sprays (`millet()` in `scene.py`, from a reference photo): golden spikes (#a8823e body) covered in small round seed clusters (#c9a45c, #d8b878, #c39a52, #e0c48a), fullest near the stem and tapering to a soft tip, each with a thin straw stem (#c9a45c).
- **Vase:** the "Snack burglar" blue vase of flowers at the far right end.

## The room (kitchen, early morning)

Lifted unchanged from `gen6/scene.py` (image #6): the sliding glass door to the backyard with its roller shade, trees, fence and lawn; the cream counter with the blue worktop, canisters and terracotta kettle; the wood floor; the light wooden table running off the right edge. The wall clock reads 8 o'clock (hour hand to 8, minute hand to 12) for breakfast. No meal toxic to birds is within her reach.

## How it got here (for the record)

The first five drafts were set in the girl's room, on the cage's play top, with the girl leaving through her bedroom door. Aaron's notes along the way set two rules for that room: her door always opens into the room, and it is on the wall opposite the window (behind the usual camera), never beside the window. The scene then moved to the kitchen, where the empty place at the table tells the story more clearly.
