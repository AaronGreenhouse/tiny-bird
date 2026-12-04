# Tiny bird. Clean freak.

Canonical image #11 in the "Tiny bird" series, made December 4, 2026 from idea #9, "Beak cleaning".

- **Files:** `tiny-bird-clean-freak.png` (2160 × 2160), `tiny-bird-clean-freak.svg` (1080 × 1080, fonts embedded) and this description.
- **Canvas:** the artboard "Tiny bird. Clean freak." (`canvas/BeakCleaning.dc.html`) on the Tiny Bird canvas, after "Tiny bird. Kitchen timer.".
- **Scripts:** `scripts/gen11/` (restored to `/home/claude/gen11`). `python3 gen11/scene.py`, then `python3 gen11/render.py out.png 2` (2160 × 2160) and `python3 gen11/export_svg.py out.svg`. The defaults reproduce the final image. `gen11/build.py` writes the canvas artboard. The script reads the people code (`person()`, `girlish_head()`) from `lineup/scene.py`, so restore `lineup` too.
- **Options:** `POSE=wipe` draws the rejected mid-wipe pose (useful for an animation): head down on the table, tail up, a pale ghost head and swish arcs, a smudge of sauce on her beak. `FLOWERS=1` brings back a yellow jug of flowers at the far right. `SX`, `SHY` move the sister's head; `KNEE`, `SFLOOR` set her knees and feet; `FX`, `FY` the bird's feet; `WX`, `WY` the centre of the mess.

## Story

Lunchtime, a few minutes after a spaghetti burglary (inspired by "Snack burglar", but not a direct continuation). The bird's beak was covered in tomato sauce, so she did what real cockatiels do: wiped it on the table, firmly, side to side, again and again. Now she stands tall and proud, eyes happily shut, her beak spotless and sparkling, next to the mess she made of the table. The man looks down at the streaks in puzzlement, fork paused. The sister, across the table with her mug of tea, smiles at the bird.

## Caption

"Tiny bird. / Clean freak." Subline: "She wiped her beak on the table. A lot." (Aaron's line). Dark text (#262b40 / #3d4463), caption box raised to bottom 106 px, on the floor under the table. SVG baselines y = 868, 921 and 966 at x = 1024.

The subline carries the story: without it, a viewer who doesn't know cockatiels sees only a bird beside a spill. The animation will show the wiping itself.

## The cockatiel

- **Placement:** feet at (900, 728) on the right end of the table, scale 0.5, facing left (`translate(900 728) scale(-0.5 0.5) translate(-276 -905)`).
- **Pose (proud):** body leaning 6°, chest a touch fuller (belly rx 58, ry 98), head turned −24° so her beak lifts. Crest as normal.
- **Face:** happy closed eye (arch), blush (#f2a7a0 at 70%), beak-corner crease (#6e6460), all in the head group. A small pale shine line (#d9d2cf) on the upper beak, and two flat four-point sparkles (#fbfaf6, r 11 and 6) beside the beak.

## The mess

- Centred at (790, 744), in front of her on the table.
- Six wipes, alternating left and right. Each is a heavier blob (#b23c30) where the beak first pressed, then five thin, broken drag lines (#c9473a, #b23c30, #d0584a, 1.8–3.4 px, 55–90% opacity) that give out at different points, so the smear looks streaky. A solid lens-shaped smear was tried first and read as bacon.
- Sauce blobs (#a8362c), noodle bits (#ecd081, #dcbb68, #f3da92), cheese flecks (#fff8e6) and a basil scrap (#6f9a6a).
- The old giveaway: tomato footprints (two toes forward, one back) leading from his plate to the mess.

## The man

The "Snack burglar" seated man (shifted −150 px) at the left end, with his fork paused. Head tilted 20° down toward the mess, an open dot eye with a highlight, his brow raised higher, and a small "o" mouth (#8a4f3a): "Huh?". No tablet this time.

## The sister

- **Placement:** seated on the far side of the table, facing right toward the bird, head centre (562, 552), head tilted 10° down. Her standing figure from the family lineup (`person('sister', 697, 47)`) with the hanging arm removed, clipped at the table top (y 686).
- **Outfit:** her default plum sweatshirt and grey-blue joggers, white sneakers.
- **Arms:** her near arm rests on the table, sleeve pulled over her hand (ribbed cuff #7a5c7d) around a sage-green mug of tea (#4f6b5c).
- **Legs and chair:** seated like the man: knees forward of her hips (96 px, scaled to her 5 ft 2 in), shins hanging straight down under the table, feet at y 874 (higher than his, because she is farther back in the room), sneakers pointing forward. Her chair's back post shows behind her and a leg under the table. Her feet stay left of the caption.

## The table and counter

- His spaghetti plate at (500, 726), scale 0.8, with a glass of water behind it at x 452. No vase of flowers.
- **Counter, restocked for this picture:** a terracotta utensil crock with wooden spoons, a wooden cutting board leaning on the wall, a sage-green toaster, and a blue bowl of bananas, apples and a lemon. All are left of the man's head.

## The room (kitchen, lunchtime)

The kitchen from `gen6`/`gen10`: the sliding glass door with its roller shade, trees, fence and lawn; the cream counter with the blue worktop; the wood floor; the light wooden table running off the right edge. The wall clock reads about ten past twelve.

## How it got here (for the record)

1. Draft 1: the sister sat behind the table on the right, facing left, drawn from the waist up only. Aaron: she had no legs or chair.
2. Draft 2: she moved to the middle of the far side with legs under the table, but her shins slanted back. Aaron: she is sitting, so her legs should come forward like the man's.
3. Draft 3: knees forward and shins straight down, but her thighs were too long for her height. Draft 4 shortened them and moved the vase fully onto the table.
4. Aaron pointed out that someone who doesn't know cockatiels won't see what happened. Options: catch her mid-wipe, or keep the proud "after" moment and let the subline explain. Aaron wrote the subline "She wiped her beak on the table. A lot." and chose the proud pose. The flowers came out.
5. Draft 6: the counter was restocked (crock, cutting board, toaster, fruit bowl), since this isn't a direct continuation of "Snack burglar". Approved.
