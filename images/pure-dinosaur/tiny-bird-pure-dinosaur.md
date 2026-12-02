# "Tiny bird. Pure dinosaur.": how the image was made

Canonical image #5 in the **"Tiny bird"** series. **Status: final.**

- Files: `tiny-bird-pure-dinosaur.png`, `tiny-bird-pure-dinosaur.svg`, `tiny-bird-pure-dinosaur.md`
- Canvas: artboard "Tiny bird. Pure dinosaur." (`Dinosaur2.dc.html`) on the "Tiny Bird" canvas

This is the first image to show the cockatiel **head-on** rather than in side profile, based on a reference photo of a cockatiel in a territorial display.

## Concept

The cockatiel is on the floor, being territorial about her cardboard box. She faces the viewer with her wings raised high behind her in a tall heart shape, her head low and thrust forward, and her beak open in a shriek ("SKREEE!"). Two details make the point that birds are dinosaurs: her shadow on the wall is a roaring T. rex wearing her crest, and a framed Archaeopteryx fossil hangs on the wall above her.

**Caption**

- Headline: **Tiny bird. / Pure dinosaur.**
- Subline: *Back away from the box. Slowly.*

## Format

- Square, 1080 × 1080 px. It was exported as a PNG at 2× (2160 × 2160) and as an SVG with the fonts built in.
- Flat vector illustration: solid colour shapes, no outlines, no textures, no drop shadows. The T. rex is a flat silhouette in a darker wall tone, not a blurred shadow. A soft sun patch on the floor is the only light effect.
- The artwork is one SVG. The caption is live HTML text on the design canvas and real `<text>` in the SVG export.

## The cockatiel (head-on, territorial)

A new front-view drawing, using her series colours and features, placed with `translate(332 890)` (between her feet on the floor), at scale 1.0:

- **Wings:** raised high behind her body. They're broad at the shoulders (#6e737c near, #62666f far), with a few darker feather lines, and the tips cross at the top (around y −580 above her feet) to make the tall heart or V shape from the reference photo.
- **Body:** a grey oval (#8a8f98) with a lighter belly (#a7abb3).
- **Head:** low and thrust forward. A big white circle (#f4f4f2, radius 100) sits in front of her chest, almost touching the floor.
- **Crest:** her three crest feathers (#c3c6cb, #ecece8, #d4d6d9) standing straight up from the top of her head.
- **Eyes:** both eyes are visible, wide open dark dots (#2b2e35) with white highlights. She has no brow.
- **Beak:** wide open in a shriek. The upper beak (#9a8f8c) has two nostril dots, and below it are a tall dark mouth (#4a2f35), a pink tongue (#d98b95) and the lower beak (#8a807c).
- **Feet:** pinkish (#b9a7a0), planted wide with toes showing.
- **Hidden features:** her white wing patch and long tail don't show in this view. An attempt at white wing patches looked like blobs, then like tusks, and the tail tips looked like grey paper, so all were left out.
- **Shriek:**
  - short, thick yellow lines (#f2b632) radiating from both sides of her head;
  - a jagged yellow speech burst in the upper left reading "SKREEE!" (Space Grotesk Bold, #262b40, tilted −8°), with a pointer aimed down at her.

## Dinosaur references

- **T. rex shadow:** a flat silhouette in #93a5b8 on the right side of the wall, facing right with jaws open. It has teeth and an eye picked out in the wall colour, tiny arms, legs reaching down to the skirting board, and her three crest feathers on its head.
- **Fossil print:** a framed Archaeopteryx fossil, the half-bird, half-dinosaur, hanging in the upper middle of the wall. It has a dark wood frame (#5b4636) and a cream print (#e9e2d2), with a sandy-brown (#a8823e) skeleton showing spread wing bones and feather marks, ribs, legs and a long bony tail.

## Setting and props

| Element | Details |
|---|---|
| Room | A plain daytime room: wall #b9c8d6, skirting #e6dfd2, wood floor #b08a66 with plank lines #a37e5c, and a sun patch from an off-frame window at the left |
| Box | A large cardboard box (#c9a45c) lying on its side behind her with its opening facing her. Its flaps are spread out (#b8954f) and the top flap is tipped back (#d8b878), with one flap flat on the floor and a dark interior (#4a3420 / #5a4022). Scaled up 1.18× |
| Confetti | Small squares and dots in red #e0525a, yellow #f2b632, blue #4f8ed0, green #6f9a6a, pink #f2a7a0, purple #8c6b8f and white, spilling from the box and across the floor. None of it is grey, so it doesn't read as feathers |
| Sola ball | A cream ball (#e9e2d2) made of round discs (#f6f1e6) with brown holes, like the reference photo |
| Cork | A tan cork (#c9965a) lying on its side, with darker pores |
| Clog chew toy | A small blue rubber clog (#4f8ed0 / #3b6fb0) with a low heel, a dark foot opening, a tall rounded toe covered in holes, and a heel strap. No brand logo |
| Rug | A large cream rug (#efe9de with a #d8cfc0 rim) behind the caption |

## Typography and layout

- Headline: Space Grotesk Bold, 52 px, line-height 1.02, colour #262b40.
- Subline: Inter Regular, 20 px, line-height 1.4, colour #3d4463.
- The caption is right-aligned in a 420 px box, 56 px from the right edge and 106 px from the bottom. It sits fully inside the large cream rug, with clear space around it, so it stands out without a label box.
- Composition: the box and bird are left of centre, the "SKREEE!" burst is in the upper left, the fossil print is in the upper middle, the T. rex shadow is on the right, the toys are on the floor at the bottom left, and the caption sits on the rug at the bottom right.

## How it was refined

1. Draft 1 (dropped): a side view of her crouched low with her wings raised, guarding an upright box.
2. Draft 2 switched to a head-on view like the reference photo, with the box on its side and its opening facing her.
3. The wing patches and tail tips were removed because they read as odd shapes. Grey paper became colourful confetti. The beak opened wider, with shriek lines and a "SKREEE!" burst. The box was enlarged, and the toys became a sola ball, a cork and a chew toy.
4. The crocodile toy was replaced with a rubber clog, which was what was meant. The fossil print was added to fill the empty upper wall.
5. The fossil print was moved left and enlarged. The rug was enlarged and lightened, and the box and bird shifted left, so the caption stands out.

## Export

- **PNG:** the artboard rendered in a headless browser at 2× (2160 × 2160 px).
- **SVG:** the same artwork plus a #b9c8d6 background rectangle, with the caption as right-aligned `<text>` (baselines at y = 865, 918 and 966; x = 1024). Space Grotesk Bold and Inter Regular are built in as base64 web fonts.
