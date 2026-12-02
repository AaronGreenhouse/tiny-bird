# Tiny bird. Fluff factory.

Canonical image #9 in the "Tiny bird" series, made November 29, 2026 from idea #6, "Fluff storm".

- **Files:** `tiny-bird-fluff-factory.png` (2160 × 2160), `tiny-bird-fluff-factory.svg` (1080 × 1080, fonts embedded) and this description.
- **Canvas:** the artboard "Tiny bird. Fluff factory." (`canvas/FluffStorm.dc.html`) on the Tiny Bird canvas, after "Mighty dreams (revisited)". The rough "Fluff storm. Body sketches." board (`canvas/FluffBodySketches.dc.html`) sits next to it.
- **Scripts:** `scripts/gen9/` (restored to `/home/claude/gen9`).

## Story

She's molting. On a sunny day in the girl's room, she sits on the play-top perch of her cage and gives herself a big shake. That throws a cloud of tiny white and grey feathers into the air, and the feathers make her sneeze. The picture catches the sneeze in the middle of the shake: her head jerks forward, her eye is squeezed shut and her beak is open. A yellow "ACHOO!" burst sits beside her, and feathers drift down onto the cage, the rug and the floor.

## Caption

"Tiny bird. / Fluff factory." Subline: "Achoo! Somebody bring the vacuum." Dark text (#262b40 / #3d4463), caption box raised to bottom 106 px, on the plain wall to the right of the cage. In the SVG, the text baselines are at y = 868, 921 and 966, at x = 1024.

"Fluff factory" was chosen over "Fluff storm" because the headline describes her, not the event.

## The cockatiel

- **Placement:** feet at (422, 420), scale 0.8, facing right: `translate(422 420) scale(0.8) translate(-276 -905)`.
- **Body:** her normal shape, a little fuller: body ellipse (262, 782) rx 96 ry 128 and belly ellipse (294, 802) rx 62 ry 100, both rotated −15°. The wing and white patch are the reference ones, and the tail is the reference tail.
- **Scruffy, molting look:** a few stray feathers stick out of her back, chest and lower wing. They're drawn the same way as the loose feathers, in her body greys, and sit behind the body so only their tips show (`poke()` in `scene.py`).
- **Rejected looks (for the record):**
  - a round ball with a scalloped edge ("too much like a ball");
  - a football-shaped oval, first with a scalloped edge and then with feathers all around it;
  - a pear shape and layered rows of lifted feathers, tried on the body sketches board.

  Her head was clean in the end: the stray white feathers on her head and a blue-grey pin feather on her crown were both removed.
- **Sneeze:** the head group is rotated 16° around (318, 662) and moved (14, 2), so her head jerks forward and down.
  - **Eye:** squeezed shut as a dark chevron ">" pointing at the beak (5 px, round joins).
  - **Beak:** open, with a dark mouth (#4a2f35) and the lower mandible (#8a807c) dropped below the upper beak.
  - **Beak tip:** a small white wisp of fluff sticks to it.
  - **Head circle:** r 64. The crest is her usual three feathers.
- **Shake:**
  - Two pale ghost copies of her body, head and crest (#eef1f7 at 38%), one on each side, offset ±30 px and tilted ±7°.
  - Three nested arcs on each side of her body, twice per side (#3d4463, 5 px, 60%).

## The fluff

Tiny feathers rather than puffs, drawn by `wisp()` in `scene.py`. Cotton-puff down and puffs with strands were tried and read as popcorn or bugs.

Each feather is about 30 px long at scale 1 and has three parts:
- a soft vane with one split in its edge,
- a thin quill in a darker tone,
- three short fluffy barbs at the base.

They come in her colours: #f4f4f2, #ecece8, #d4d6d9, #c3c6cb, #a7abb3 and #8a8f98. There are 54 feathers in a loose ring around her and 12 drifting lower down. A few more have settled lying flat on the cage top, the tray, the rug and the floor. A few more are blasted out of her beak toward the burst.

Keep them out of the caption area (x > 560, y > 760) and away from the burst.

## The room (girl's room, sunny day)

- **Wall and window:** wall #b9c8d6. The large white-framed window has the roller shade, trees and a small sun at the top left (250, 150), with a small cloud on the right.
- **Wall and floor extras:** the two posters on the right wall. Wood floor with a sun patch, and the round purple rug centred under the cage.
- **The cage:**
  - Floor-standing at the centre-left (x 280–560, y 500–920), with dark slate bars (#4a5275), three perches, food and water cups, a yellow ring with a bell, and a slate-blue base tray on two short legs.
  - **New here: a flat play top** (#6b7fa8) with a wooden perch on two posts. That's where she sits.
  - The cage top is drawn again over her tail, so her tail hangs down behind it.
- **The burst:** a jagged yellow (#f2b632) "ACHOO!" burst centred at (708, 222) on the window, in Space Grotesk 700, 46 px, #262b40, rotated −6°. Its pointer is aimed at her beak.

## How to regenerate it

```
sh restore.sh
python3 gen9/scene.py                       # writes gen9/inner.svg (BODY=A is the final body)
python3 gen9/render.py out.png 2            # 2160 × 2160 PNG
python3 gen9/export_svg.py out.svg          # SVG, fonts embedded
python3 gen9/build.py                       # canvas artboard → /home/claude/canvasout/project/FluffStorm.dc.html
```

Settings:
- `FX`, `FY` and `S`: her feet and scale.
- `HR`, `HXo` and `HYo`: the sneeze's head jerk.
- `BODY`: `A` is the final body. `C` is the oval with feathers, `P` the pear and `L` the layered rows.

`BODY=<k> python3 gen9/scene.py` also writes `bird_<k>.svg`. `gen9/sheet.py` and `gen9/render_sheet.py` build the body sketches board from those files.
