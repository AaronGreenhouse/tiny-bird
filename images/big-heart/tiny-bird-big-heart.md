# "Tiny bird. Big heart.": how the image was made

Canonical image #4 in the **"Tiny bird"** series. **Status: final.**

- Files: `tiny-bird-big-heart.png`, `tiny-bird-big-heart.svg`, `tiny-bird-big-heart.md`
- Canvas: artboard "Tiny bird. Big heart." (`BigHeart.dc.html`) on the "Tiny Bird" canvas

## Concept

The title came first, and the story was built from it: the tiny bird has a big heart. On a grey, rainy day the girl is having a rough time. She sits sunk into a beanbag in her room with her knees pulled up and a tear on her cheek. The cockatiel perches on her knee and leans in to press the top of her head against the girl's forehead, eyes closed, comforting her. One big red heart floats above them.

**Caption**

- Headline: **Tiny bird. / Big heart.**
- Subline: *Some hugs come with feathers.*

## Format

- Square, 1080 × 1080 px. It was exported as a PNG at 2× (2160 × 2160) and as an SVG with the fonts built in.
- Flat vector illustration: solid colour shapes, no outlines, no textures, no drop shadows, and no soft glow. It's overcast, so there's no sun patch.
- The artwork is one SVG. The caption is live HTML text on the design canvas and real `<text>` in the SVG export.

## Characters

### The cockatiel (series star)

- Drawn from the series' reference drawing at 50% scale and **mirrored to face left**, toward the girl, with her feet on the girl's knee: `translate(540 670) scale(-0.5 0.5) translate(-276 -905)`.
- Her body leans 10° toward the girl (`rotate(10 276 905)`). Her head is a separate group bowed 40° down into the girl's forehead (`translate(-16 -4) rotate(40 310 645)`), with her crest standing up behind. Her tail hangs down over the girl's shin.
- **Face:** a closed happy eye, a pink blush and the upturned crease at the corner of her beak, all in the head's own frame. She has no separate mouth.
- **Heart:** one big red heart (#e0525a) floats above the two of them, about twice the size of the hearts in canonical image #3, centred over the window's horizontal bar.

All of the figures (girl, beanbag and bird) sit in the same group used in canonical image #3: `translate(468 985) scale(1.12) translate(-450 -985)`.

### The girl (owner)

- Her head is the series reference head, moved onto the sitting body and **bowed 18°** toward the bird (`translate(-8 245) rotate(18 440 345)`), so her forehead meets the bird's head.
- **Sad but comforted:**
  - a soft worried brow, with the front end lifted;
  - her blue eye half-lowered, looking at the bird;
  - one light-blue tear (#8fc7ee) on her cheek;
  - a slightly stronger blush;
  - a small, softening mouth, not a frown.
- **Pose:** sitting in true side profile facing right. She is sunk into the beanbag, with her knees pulled up (near knee at about (542, 692) before scaling) and her near arm wrapped around her shins, the hand resting at the front of them.
- **Outfit:** a lavender hoodie (#8c6b8f, darker #765877, lighter arm #9c7d9f), dark jeans (#3d4463 / #323856) and white socks.

## Setting: the girl's room, rainy day

| Element | Details |
|---|---|
| Wall | Slightly greyer daylight blue #aebccb for the overcast day |
| Window | Large white frame #f4f1ea with two mullions and a sill #e6dfd2 |
| View | Trees in deeper, rain-darkened greens (#4f7a50, #5f8a5c, #6c9a66) with trunks, a grey sky #a9b8c8, no sun, and light diagonal rain streaks (#e6edf5 at 75%) across the glass |
| Roller shade | A white roller #eef1f7 above the window, a strip of fabric #e6dfd2 and a pull cord with a ring |
| Cage (left) | As in canonical image #3: tall cage on a stand, dark slate bars, three perches, cups, a ring with a bell, door open |
| Beanbag (new) | A terracotta beanbag (#b5694e, lighter #c47a5c, creases #9a5940). It is a slumped, squishy shape that puffs up behind her back, with a front rim that rises around her hips so she sinks into the dip in the middle |
| Posters (right wall) | The same green and terracotta posters as canonical image #3 |
| Floor | Wood #b08a66 with skirting #e6dfd2 and the round purple rug |

There are no curtains and no decorative lights.

## Typography and layout

- Headline: Space Grotesk Bold, 52 px, line-height 1.02, colour #262b40.
- Subline: Inter Regular, 20 px, line-height 1.4, colour #3d4463.
- The caption is right-aligned in a 420 px box, 56 px from the right edge and 106 px from the bottom.
- Composition: the cage is on the left, the girl in the beanbag is in the centre, the bird is on her knee with the big heart above them, and the caption sits in the clear bottom-right corner.

## How it was refined

1. First draft: the comfort story on a rainy day, with a round beanbag and a heart three times the standard size.
2. The beanbag looked like a rock, so it became a slumped, squishy shape. The heart was doubled, and the bird's head was bowed further, from 18° to 40°.
3. The girl was sunk into the beanbag with a rising front rim, and the heart was lowered closer to the pair.

## Export

- **PNG:** the artboard rendered in a headless browser at 2× (2160 × 2160 px).
- **SVG:** the same artwork plus a #aebccb background rectangle, with the caption as right-aligned `<text>` (baselines at y = 865, 918 and 966; x = 1024). Space Grotesk Bold and Inter Regular are built in as base64 web fonts.
