# Tiny bird. Flock leader.

Canonical image #16 in the "Tiny bird" series, made December 20, 2026 from Aaron's new idea (the flock daydream).

- **Files:** `tiny-bird-flock-leader.png` (2160 × 2160), `tiny-bird-flock-leader.svg` (1080 × 1080, fonts embedded) and this description.
- **Canvas:** the artboard "Tiny bird. Flock leader." (`canvas/FlockMentality.dc.html`, named after the first caption) on the Tiny Bird canvas, after "Tiny bird. Fluffy potato.".
- **Scripts:** `scripts/gen16/` (restored to `/home/claude/gen16`). `python3 gen16/scene.py` writes `inner.svg`; `cd gen16 && node render.js out.png 2` renders the 2160 × 2160 PNG with the caption (Node Playwright; caption and alt text in `caption.html`, fonts from `/home/claude/export/`); `python3 gen16/export_svg.py out.svg` writes the SVG; `gen16/build.py` wraps `body.html` into the canvas artboard. `scene.py` reads the family's heads from `/home/claude/lineup/scene.py`, so restore `lineup` too (restore.sh does). The defaults reproduce the final image.
- **Settings:** for the real bird, `BS` her scale (0.5), `FX`, `FY` her feet on the pot's rim (248, 684), `LEAN` her forward tip (58°), `HR` her head's total turn (22°), `HOX`, `HOY` the head's offset forward and down in her own frame (30, 60). For the dream, `CX`, `CY` the bubble's centre (556, 274, ellipse 440 × 215) and `FK` the flock's scale (1.2). `HK` sets the human heads' size against her own head (1.25). `SEED` scatters the chips and grass.

## Story

A real habit: she loves to forage in the wood chips of a flower pot on a plant stand. Here she leans in from the pot's rim with her beak in the chips, eyes happily closed, blushing, daydreaming. In the bubble she forages on a sunny lawn with her flock, and her flock is the family: cockatiel bodies with their own human heads, all pecking at the grass. She leads them, in a little gold crown.

## Caption

"Tiny bird. / Flock leader." Subline: "In her mind, the whole family has feathers." Dark text (#262b40 / #3d4463) on a plain cream rug (#efe9de, rim #d8cfc0) at the default bottom 80 px, caption box 480 px wide. SVG baselines 891, 944, 992. "Flock mentality." was the first caption; Aaron found it didn't match the other titles, and chose "Flock leader." from a list (Bird brain, Flock leader, Wishful thinker, Family bird, Big dreamer).

## The setting: any room, by a plant stand

The plain day room ("Any room"): wall #b9c8d6, skirting #e6dfd2 at y 812, wood floor #b08a66 with plank lines #a37e5c, and a pale sun patch from an off-frame window on the left.

- **Plant stand:** a round wooden top (#6b5240 / #4a3a30, highlight #8a6a50) on three tapered legs with a cross rail.
- **Pot:** terracotta (#b5694e body, #c9673f rim with a #a85a3e line), a small leafy plant (#6f9a6a leaves, #4f6b5c stems) at its back right, clear of her.
- **Wood chips:** a low mound heaped just above the rim, about 150 small rounded chips in #c9a45c, #a8823e, #8a6a48, #d8b878, #b88a5a and #7a5a3e on a dark #6b5240 base, clipped to the pot's opening so they read clearly from slightly above. A few chips she has flicked out lie on the stand and the floor, and three fly up from her beak.

## The cockatiel (real)

The side view, facing right, at scale 0.5, standing on the left of the rim and tipped 58° forward so she leans into the pot. Her head is moved forward and down in her own frame (30, 60) and turned 22° in all, so her beak is in the chips while her crest still sweeps back. Happy closed eye (∩), blush and the smile crease at the beak. Three thought circles rise from her head to the bubble.

## The daydream

A cloud bubble (14 pale #eef1f7 circles round an ellipse) holding a sunny backyard: day sky gradient (#8fb3e0 to #d6e6f4), a pale sun, a white picket fence with shrubs (#4f6b5c) and a lawn (#8fbf6a, tufts #7aa85a).

**The flock**, all pecking: each is her body (tail, body, wing and patch, feet) tipped 50–56° forward, with a human head from the family lineup in place of hers, set forward and low on the chest and turned 34–44° down. Heads are 1.25 times her head size so their faces read. Long hair is shortened (the girl's and the sister's to 0.55, the mother's to 0.75) so it drapes over the back without hiding the body.

- Back row (scale 0.22): the older brother, facing away from her (left), with headphones (black band, terracotta cups), as always; the boy, on the right, facing her.
- Front row (scale 0.27–0.28): the man (facing right), the mother (with her glasses), the bird herself in the middle, the girl facing her nose to nose, and the sister on the right.
- **Her crown (the leader):** a small gold crown (#f2b632, band #d9a030, red jewel #c9473a, three ball-tipped points) on top of her head, inside her head group, with her crest poking up through it.

## How it got here

1. Draft 1: the pot on its stand, her leaning in, the family as cockatiels in the bubble. Caption "Flock mentality." Aaron liked it but asked for other headlines.
2. Draft 2 (final): headline "Flock leader."; a gold crown on the dream bird to show she leads.
