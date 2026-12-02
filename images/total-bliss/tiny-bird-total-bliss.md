# "Tiny bird. Total bliss.": how the image was made

Canonical image #3 in the **"Tiny bird"** series. **Status: final.**

- Files: `tiny-bird-total-bliss.png`, `tiny-bird-total-bliss.svg`, `tiny-bird-total-bliss.md`
- Canvas: artboard "Tiny bird. Total bliss." (`Scritches.dc.html`) on the "Tiny Bird" canvas

This is the first image of the girl and of her room. It sets their reference look.

## Concept

On a sunny day in her bedroom, the girl stands holding the cockatiel on her forearm and gives her "scritches" (scratches on the head) with her other hand. The bird is in total bliss: head bowed, body folded forward, eyes closed, a little smile at the corner of her beak. Small red hearts float up from her, the way the "z z Z" do in canonical image #1. The cage stands open beside them in front of the big window.

**Caption**

- Headline: **Tiny bird. / Total bliss.**
- Subline: *Right there. Don't stop. Never stop.*

## Format

- Square, 1080 × 1080 px. It was exported as a PNG at 2× (2160 × 2160) and as an SVG with the fonts built in.
- Flat vector illustration: solid colour shapes, no outlines, no textures, no drop shadows. The only soft effect is a pale patch of sunlight on the floor.
- The artwork is one SVG. The caption is live HTML text on the design canvas and real `<text>` in the SVG export.

## Characters

### The cockatiel (series star)

- Drawn from the series' reference drawing at 50% scale (`translate(422 71.5) scale(0.5)`), facing right, with her feet on top of the girl's forearm.
- **Folded, bowed pose:**
  - Her body leans 20° forward (`rotate(20 276 905)`, pivoting on her feet).
  - Her head is a separate group moved down in front of her chest and bowed 62° (`translate(76 128) rotate(62 310 645)`), so her beak points down toward the girl's hand.
  - Her crest stands up and forward into the girl's fingers.
  - Her tail hangs down past the forearm.
- **Blissful face, drawn in the head's own frame so it turns with the head:**
  - a closed happy eye (an arch, #2b2e35, 5 px);
  - a pink blush (#f2a7a0 at 70%) between eye and beak;
  - a small upturned crease (#6e6460, 3.5 px) at the corner of the beak.

  There's no separate mouth line. An earlier mouth line read as a smile on her forehead and was removed.
- **Hearts:** three red hearts (#e0525a) rising up and to the right from her head and getting bigger as they go.

### The girl (owner, first appearance)

- 16 years old, slim, standing in true side profile facing right. She and the bird are drawn at 1.12× the office scene's scale (`translate(468 985) scale(1.12) translate(-450 -985)`, anchored at her feet) so the scritches are the focus. The bird keeps the same size relative to her.
- **Head:** round (radius 49), fair skin #f1c7a5 (neck shade #e2ae8c), tilted 10° toward the bird.
- **Hair:** wavy golden blonde (#e8c77a) covering the back of her head and falling past her shoulders, with a wavy lower edge. Darker (#c9a45c) and lighter (#f3dc9a) strands, and a soft fringe sweeping forward over her forehead.
- **Face:**
  - blue eye (#4f8ed0 iris, dark pupil, white highlight) looking down at the bird, with a thin upper lid line;
  - a gently arched blonde brow;
  - a small rounded nose;
  - a soft blush (#f2a7a0 at 55%);
  - a small smile (#c0705a).
- **Outfit:** a terracotta hoodie (#b5694e, darker #9a5940 for the hood, hem and far arm, lighter #c47a5c for the near arm) with white drawstrings, a cuff at the wrist, dark jeans (#3d4463 / #323856) and pale socks (#eef1f7 / #c9d1ea).
- **Arms:**
  - The near arm hangs from the shoulder, bends at the elbow and holds the forearm out level as the bird's perch.
  - The far arm reaches across in front of her to scratch the back of the bird's bowed head: a palm and three rounded fingertips.

## Setting: the girl's room, daytime

| Element | Details |
|---|---|
| Wall | Soft daylight blue-grey #b9c8d6 |
| Window (back wall) | Large: 700 × 490 with a white frame #f4f1ea, one vertical and one horizontal mullion, and a sill #e6dfd2 |
| View | Trees: layered canopies #5e8a5a, #6f9a6a, #7fae74 with brown trunks #6b5240, small glimpses of sky #8fc7ee, and a small pale sun #fff3c4 at the top left. No buildings |
| Roller shade | A rounded white roller #eef1f7 above the window, a strip of fabric #e6dfd2 pulled just below the top of the glass, and a thin pull cord #a7abb3 with a ring |
| Cage (left, in front of the window) | Tall rectangle (250 × 410) on a dark stand #2b2e35. Dark slate bars #4a5275 for daylight, a domed blue top #6b7fa8, and a deep base tray #4a5275. Three wooden perches #a8693f on different sides and heights, a blue water cup and an orange food cup, and a yellow ring with a bell #f2b632. The door is swung open, because she's out |
| Posters (right wall) | A green poster with a yellow sun over hills, and a terracotta poster with two white bars |
| Floor | Wood #b08a66, skirting #e6dfd2, a soft sun patch #fff3d6 at 35%, and a round purple rug (#8c6b8f / #a383a6) under the girl |

There are no curtains and no decorative lights.

## Typography and layout

- Headline: Space Grotesk Bold, 52 px, line-height 1.02, colour #262b40.
- Subline: Inter Regular, 20 px, line-height 1.4, colour #3d4463.
- The caption is right-aligned in a 420 px box, 56 px from the right edge and 106 px from the bottom, clear of the floor line.
- Composition: the cage is on the left, the girl and bird are in the centre in front of the window, the hearts rise to the upper right, and the caption sits in the clear bottom-right corner.

## How it was refined

1. First draft at night, with a city view, string lights and a curtain.
2. The bird was reworked from tipping over to bowing: her head moved in front of her chest with her crest pointing up into the girl's fingers. She was then folded further forward.
3. The girl and bird were scaled up together to make the scritches the focus.
4. The scene was switched to daytime, the default for the series.
5. The room was settled: a tree view, a roller shade, and no curtains or decorative lights.
6. The bird's face was fixed. The separate mouth line was replaced by an upturned crease at the corner of her beak, and all face marks now turn with her head.

## Export

- **PNG:** the artboard rendered in a headless browser at 2× (2160 × 2160 px).
- **SVG:** the same artwork plus a background rectangle, with the caption as right-aligned `<text>` (baselines at y = 865, 918 and 966; x = 1024). Space Grotesk Bold and Inter Regular are built in as base64 web fonts.
