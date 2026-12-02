# "Tiny bird. Mighty dreams." (revisited): how the image was made

Canonical image #8 in the **"Tiny bird"** series. It is a redraw of canonical image #1, "Tiny bird. Mighty dreams.", set in the home office as it was later established. The original image, its files, its artboard (`Main.dc.html`) and its animation are unchanged.

## Why it was redrawn

"Mighty dreams" was the first image in the series, made before the home office look was settled. It showed a laptop on a low desk behind the bird. Every later office scene ("Senior reviewer", "Chief inspector") has a different layout: the wooden desk on the right with the white all-in-one computer, and the dark office chair with a tall back and a 5-star base. This version moves the same story into that room.

## Concept

The story is unchanged. Late at night in the home office, the cockatiel sleeps on top of the empty desk chair. In a dream bubble she soars over snowy mountains at sunrise as a bald eagle, and the eagle is clearly her.

**Caption** (unchanged)

- Headline: **Tiny bird. / Mighty dreams.**
- Subline: *Somewhere between naps, every cockatiel is a bald eagle.*

## Format

- Square, 1080 × 1080 px. Exported as a PNG at 2× (2160 × 2160) and as an SVG with the fonts built in.
- Flat vector illustration. The desk lamp's warm glow (#ffd98a) is the only soft light, and the dream sky is the only gradient.
- Artwork: `scripts/gen8/scene.py` writes `inner.svg`. The caption is live HTML on the canvas (artboard `MightyDreamsOffice.dc.html`, titled "Tiny bird. Mighty dreams. (revisited)") and real `<text>` in the SVG.

## What was reused exactly

`scene.py` cuts these pieces straight out of the canvas sources, so nothing was redrawn:

- From `Main.dc.html`: the sleeping cockatiel, the twelve ring circles of the dream bubble, and the whole clipped dream (sunrise sky, sun, clouds, mountains, and the eagle with her crest, wing patches and tail).
- From `ReviewerDay.dc.html`: the office chair, the desk, the computer (with its code lines), the keyboard, the mouse, the mug and the wall shelf with books and a plant.
- The orange desk lamp from `Main.dc.html`, moved onto the new desk.

## Placement

| Element | Settings |
|---|---|
| Cockatiel | The reference drawing at 60% (`S=0.6`), facing right, asleep, feet on the top of the chair back at (265, 528): `translate(99.4 -15) scale(0.6)`. Her head centre lands at about (285, 372). |
| Dream | The original bubble and dream, scaled 72% and centred at (664, 236): `translate(664 236) scale(0.72) translate(-700 -320)`. Three trail circles (r 6, 9.5, 14) rise from her head to its lower left. |
| z z Z | Space Grotesk 700, #c9d1ea, 24 / 31 / 40 px, rising up and left from her head into the window's lower left pane. |
| Lamp | At the left end of the desk (`translate(-12 -94)` from its original spot), with its glow (r 220) centred at (528, 640). |
| Caption | Light text (#eef1f7 / #c9d1ea), right-aligned, raised to bottom 106 px so the subline clears the floor line. It sits on the wall under the desk, between the desk legs. |

The script's environment settings: `S` (bird scale), `FX`/`FY` (her feet), `CX`/`CY` (dream centre) and `BS` (dream scale). The defaults reproduce this image.

## Setting: home office, night

| Element | Details |
|---|---|
| Wall | Deep navy #262b40 |
| Window (top left) | The day-office window shape (frame #3d4463, sill #4a5275) with a night sky #151a33, a crescent moon (#f3eed8) in the upper right pane, small stars, and dark treetops (#1f2a3a / #1b2433) along the bottom |
| Shelf (top right) | Wood #5b4636 with books and a potted plant, as in "Senior reviewer". The dream bubble covers most of it, so only the plant and two books show. |
| Desk (right) | Top #6b5240, body #4a3a30, thin legs |
| Computer | The reference all-in-one computer. Its screen is dimmed for the night by a #1b1f30 overlay at 72%, so the code lines only just show. There's no highlighted line and no cursor. |
| Desk items | White keyboard and mouse, the cream mug (#e8e2d6) and the orange desk lamp (#c9673f, bulb #ffe3a3) |
| Chair | The dark office chair (#3a3f4f) with a tall back, a seat and a 5-star base (#2b2e35), empty |
| Floor | #2e2633 with skirting #3a3346, no sun patch |

## How it was made

1. The bundle's scripts and canvas sources were restored with `restore.sh`.
2. `gen8/scene.py` built the night office from the "Senior reviewer" room, recoloured for night, and placed the original bird, bubble and lamp in it.
3. The dream was moved slightly left (from a centre at x 680 to x 664) to show a little more of the shelf, and the z's were spaced so they clear the window sill.

## Export

- **PNG:** `python3 gen8/scene.py`, then `python3 gen8/render.py out.png 2` (2160 × 2160).
- **SVG:** `python3 gen8/export_svg.py out.svg`. It contains the same artwork plus a background rectangle, with the caption as right-aligned `<text>` (baselines at y = 840, 893, 938 and 966; x = 1024). Space Grotesk Bold and Inter Regular are built in as base64 web fonts.
