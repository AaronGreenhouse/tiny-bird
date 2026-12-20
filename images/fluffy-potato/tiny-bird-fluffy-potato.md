# Tiny bird. Fluffy potato.

Canonical image #15 in the "Tiny bird" series, made December 17–20, 2026 from idea #9, "Fluffy potato".

- **Files:** `tiny-bird-fluffy-potato.png` (2160 × 2160), `tiny-bird-fluffy-potato.svg` (1080 × 1080, fonts embedded) and this description.
- **Canvas:** the artboard "Tiny bird. Fluffy potato." (`canvas/FluffyPotato.dc.html`) on the Tiny Bird canvas, after "Tiny bird. Crumb detective.".
- **Scripts:** `scripts/gen15/` (restored to `/home/claude/gen15`; it reads the people code from `/home/claude/lineup/scene.py`). `python3 gen15/scene.py` writes `inner.svg`; `cd gen15 && node render.js out.png 2` renders the 2160 × 2160 PNG with the caption (Node Playwright; the caption and alt text live in `caption.html`); `python3 gen15/export_svg.py out.svg` writes the SVG. `render.js` also writes `body.html`, which `gen15/build.py` wraps into the canvas artboard. The defaults reproduce the final image. `scene_v1_peeled.py` is draft 1 (peeled potatoes instead of the pan) and `scene_v2_bare_wall.py` draft 2 (before the board, crock and trivet), `scene_v3_old_hand.py` draft 3 (the first hand).
- **Settings:** `BX` and `RIM` the bowl's centre and rim (570, 548); `FX`, `FY` and `S` the bird's feet and scale (604, 600, 0.72); `HD` how far her head sinks into the fluff (44); `TR` her tail's swing back over the pile (88°); `FRY` the wedge in her beak (1 = on). `K` the girl's scale (1.3), `GX` and `FLOOR` her feet (196, 1190, off the bottom), `GT` her head tilt (6°); `ELX`/`ELY` and `HX`/`HY` her elbow and hand, `HA` the hand's turn (45°), `HS` its scale (0.62). `PANX` the frying pan, `CBX` the cutting board, `UX` the utensil crock.

## Story

A real habit, two of them: when she fluffs up she really does look like a potato, and she loves to eat potato, especially fried. Here it's about half past five and the girl is making dinner. She has fried a pan of potato wedges and reaches into the bowl of raw potatoes for more, and freezes: one of the "potatoes" is the bird, fluffed up round and plump among them, eyes happily shut, a stolen fried wedge hanging from her beak.

## Caption

"Tiny bird. / Fluffy potato." Subline: "She likes hers fried." Dark text (#262b40 / #3d4463) on the wide plain cabinet door at the bottom right, caption box at bottom 72 px. SVG baselines 906, 959, 1000.

## The setting: the kitchen counter, close up

A new framing of the kitchen: the camera is close to the counter, at the girl's scale 1.3 (the series' kitchen at about 1.3× zoom). The day wall (#b9c8d6) fills the top, with the wall clock (cream face, terracotta rim, navy hands) at about half past five. At the right edge, a strip of the sliding door's frame, roller-shade housing and backyard (trees, picket fence, lawn), since the counter stops short of the door. The blue worktop is seen a little from above (top #7a8db5, front edge #6b7fa8, lip shadow #5b6e96). Below it, the cream cabinets (#f4f1ea): a row of three drawers, then three doors (#ebe5da) with silver handles near their tops; the right-hand door is wide and plain, and the caption sits on it.

**On the worktop:** a wide cream bowl (#f4f1ea, rim lip #fbfaf6, foot ring #e6dfd2) with a terracotta band (#c9673f), heaped with raw potatoes; a dark wooden cutting board (#9a6a44, edge #7d5536, handle hole) leaning on the wall behind the bowl's left side; on the right, a navy frying pan (#3d4463, inside #2b2e35 / #3a3f52) of golden fried potato wedges (face #f2b632, crisp edge #c9873a) on a round cork trivet (#d2a46c, edge #b8875a), with two pale steam wisps; behind the pan, a terracotta utensil crock (#b5694e, rim #9a5940) holding two wooden spoons and a slate spatula.

**Potatoes:** irregular smooth blobs (eight points, a Catmull-Rom curve) in three tan tones (#c9a45c, #d2ae68, #bf9850) so neighbours separate, each with a flat darker shade along its underside and a few spots and eye marks (#a8823e). No outlines.

## The cockatiel

The side view, facing left toward the girl (mirrored), at scale 0.72, nestled in the pile. **Fluffed, but still her shape:** the body ellipse widened (rx 114, ry 116) and the belly fuller; her head sinks 44 units into the fluff and tips −6°, crest relaxed a little (−8°). Her lower body is hidden by the front potatoes and the bowl's rim. Her tail swings back 88° and lengthens 1.15× so it rests across the pile behind her, with tapered tips. Happy closed eye, blush and beak crease. A fried wedge (scaled 1.45, turned 72°) hangs from the tip of her beak, with her upper beak redrawn over it so she holds it.

## The girl

The lineup's girl at scale 1.3 (head radius 64), facing right, standing at the counter's left end, cropped at the thighs. Matched outfit: sage-green top (#4f6b5c, arm #435c4f), navy jeans, tan belt, shoes and hair clip. Her hanging arm is replaced by her near arm reaching out over the bowl, hand frozen mid-reach. The hand is the one from "Pure dinosaur" (seen from the back, thumb on top, four fingers), turned to point right, scaled 0.62 and tipped 45° down from the forearm so the fingers reach for the potatoes. Double take: brows raised high, eye wider, a small "o" mouth (#a84d45), head tipped 6° toward the bowl, and a "?" (Space Grotesk 700, #262b40) above her head.

## How it got here

1. Setup chosen by Aaron from three: her nestled in a bowl of potatoes (over side by side with one potato, or one in each of the girl's hands).
2. Draft 1: the bowl on the kitchen worktop, the girl reaching in, peeled potatoes and a peeler on a cutting board. Subline "One of these is not for dinner."
3. Draft 2: Aaron added that she loves potato, especially fried. The peeled potatoes became a frying pan of fried wedges, and she holds a stolen wedge in her beak. Subline "She likes hers fried."
4. Draft 3 (final): the wall above the bowl seemed bare, so the cutting board and the utensil crock were added (darker wood than "Clean freak"'s board, which blended into the potatoes), and the pan was set on a cork trivet.
5. Final: Aaron found the girl's hand odd (a mitten with a thumb sticking up). It was replaced by the series' approved hand from "Pure dinosaur", pointing at the bowl.
