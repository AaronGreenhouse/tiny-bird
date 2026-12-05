# Tiny bird. Stealth master.

Canonical image #12 in the "Tiny bird" series, made December 4–5, 2026 from idea #2, "Hiding in plain sight".

- **Files:** `tiny-bird-stealth-master.png` (2160 × 2160), `tiny-bird-stealth-master.svg` (1080 × 1080, fonts embedded) and this description.
- **Canvas:** the artboard "Tiny bird. Stealth master." (`canvas/HidingInPlainSight.dc.html`) on the Tiny Bird canvas, after "Tiny bird. Clean freak.".
- **Scripts:** `scripts/gen12/` (restored to `/home/claude/gen12`). `python3 gen12/scene.py` writes `inner.svg`; `cd gen12 && node render.js out.png 2` renders the 2160 × 2160 PNG with the caption (Node Playwright; the caption and alt text live in `caption.html`, and the fonts load from `/home/claude/export/`); `python3 gen12/export_svg.py out.svg` writes the SVG. `render.js` also writes `body.html`, which `gen12/build.py` wraps into the canvas artboard. The defaults reproduce the final image. The script reads `person()`, `arm()` and the awake bird (`BIRD`) from `lineup/scene.py`, so restore `lineup` too.
- **Settings:** `FL` floor line (905), `WALLX` where the near wall's side face starts (596), `RY` top of the handrail (512), `BS` bird scale (0.6), `BLEAN` her lean into the wall (6°), `GX`, `GY` the boy's feet (250, 940).

## Story

Hiding in plain sight, a real habit: she presses herself up against a wall and acts as if nobody can see her. Here she's taken it all the way and dressed as a ninja. She sits on the wooden handrail of the upstairs landing's balustrade, right at the end where it runs into the wall, her masked face pressed to the wall and her eye fixed on it. The boy stands a step away, grinning and waving at her. She's facing away, pretending he isn't there. On the wall, the children's school photos look on; even in his graduation photo, the older brother faces away from her.

## Caption

"Tiny bird. / Stealth master." Subline: "If she can't see you, you can't see her." Dark text (#262b40 / #3d4463) on the plain hallway wall. The caption box is raised to bottom 206 px so the subline clears the floor line (y 905). SVG baselines 768, 821, 866.

## The setting: the upstairs landing (new)

- **Back wall:** the front wall of the house, on the second floor (#a9b9c9, a touch darker than the near wall because it's farther back). A big single-pane window (white frame #f4f1ea, sill #e6dfd2, no mullions) spans most of it.
- **The view:** sky, a pale sun and a cloud, treetops, and the upper floors and roofs of three houses across the street: a pale yellow house with a terracotta roof and a chimney, a pale blue house with a navy roof, and a cream house with a plum roof and a chimney. Their windows are slate blue in white frames.
- **Roller shade:** the kitchen style: a rounded white housing (#eef1f7, #dfe3ec underside) just above the frame, shade fabric #e6dfd2 with a #d8cfc0 bottom rail. Here it is pulled down over the top quarter of the glass. No cord.
- **Balustrade:** a wooden handrail (#8a5f3e, top #a8693f) on white spindles (#f4f1ea, 12 px, every 42 px) with a pale base rail (#e6dfd2), a wooden newel post at the left end (#8a5f3e, cap #a8693f, inset panel #7a5236). The rail runs right and stops against the near wall.
- **Near wall:** the hallway wall (#b9c8d6) on the right, with its side face (#93a5b8, 34 px) showing where the rail meets it, and skirting #e6dfd2.
- **School photos:** four framed school photos (dark wood #5b4636, cream mat #e9e2d2) in a 2 × 2 grid on the near wall, in age order: the older brother's high school graduation photo (navy cap and gown, gold tassel and stole, sand backdrop), the sister (plum sweatshirt, sage backdrop), the girl (terracotta top, blue backdrop) and the boy (yellow T-shirt, lavender backdrop). Head and shoulders in profile on a mottled backdrop (a lighter oval behind the head). The three younger ones face the bird; the older brother faces away.
- **Floor:** wood #b08a66 with a plank line, a soft sun patch from the window, and a long striped runner rug (sage #4f6b5c edge, mustard #c9a45c border, terracotta #b5694e field with cream diamonds and a fringed left end) running off the right edge.

## The cockatiel

Side view from the lineup's awake bird, facing right, scale 0.6, leaning 6° into the wall so the tip of her mask just touches its side face. Her tail is drawn first, behind the balustrade, so it hangs down behind the handrail and spindles; the rest of her sits on top of the rail, toes in dark wraps curled over it.

The ninja outfit, in her own frame: a dark hood (#2b2e35) clipped to her head, leaving an eye slit that shows her white face and dot eye; a dark mask over her beak; the hood's two long ties (#2b2e35, #3d4463) streaming behind her head from a knot; her crest poking up through the top. A dark wrap-over top on her chest with navy lapel lines, a red sash (#c9473a) with a knot and two trailing tails, drawn UNDER her wing, and dark foot wraps. Her grey wing, white wing patch and long grey tail stay uncovered.

Rejected along the way: a back view of her alone on the floor of the girl's room facing the wall (draft 1), a small sword on her back (cluttered her outline), and a throwing star tucked in the sash (looked silly).

## The boy

The lineup's boy (697 px, head radius 49), facing right, feet at (250, 940) in front of the balustrade, open grin. Default yellow T-shirt and blue shorts, but with a red stripe (#c9473a) so it doesn't blend into the windowsill behind it. His near arm is raised in a wave: short yellow sleeve, bare arm bent at the elbow, open hand with four fingers and a thumb up near his head height.

## How it got here

1. Draft 1 (Claude's own take): the girl's room, the bird on the floor facing the wall from behind, the girl at the open cage with her chin in her hand. Aaron liked the caption but not the scene.
2. Draft 2: Aaron's real-life scene: the landing, the bird on the balustrade's top rail pressed to the wall at its end, pretending not to see the boy.
3. Drafts 3–4: the ninja outfit (hood and mask, then the full suit), the big window with the neighbours' rooftops, one pane, a roller shade, a red stripe on the boy's shirt.
4. Drafts 5–7: no throwing star, sash under the wing, shade at a quarter, a runner rug to fill the empty bottom right, then the school photos: first one big photo of the girl, then the 2 × 2 grid of all four children.
5. Draft 8 (final): the older brother's photo faces away from her, and her tail hangs behind the railing.
