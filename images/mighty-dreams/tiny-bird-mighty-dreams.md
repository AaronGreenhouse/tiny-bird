# "Tiny bird. Mighty dreams.": how the image was made

Canonical image #1 in the **"Tiny bird"** series.

## Concept

Late at night in her home office, the cockatiel sleeps on the back of a desk chair. In a dream bubble above her, she soars over snowy mountains at sunrise as a mighty bald eagle. The eagle is clearly her: it has her crest, her white wing patches and her long grey tail feathers.

**Caption**

- Headline: **Tiny bird. / Mighty dreams.**
- Subline: *Somewhere between naps, every cockatiel is a bald eagle.*

## Format

- Square, 1080 × 1080 px. It was exported as a PNG at 2× (2160 × 2160) and as an SVG with the fonts built in.
- Flat vector illustration: solid colour shapes, no outlines, no textures, no drop shadows. The only soft effect is the warm glow of the desk lamp. The dream sky is the one gradient.
- The artwork is one SVG. The caption is live HTML text on the design canvas and real `<text>` in the SVG export.

## The cockatiel (asleep)

- Whiteface cockatiel: grey body (#8a8f98), lighter belly (#a7abb3), darker wing (#6e737c) with a white wing patch (#f1f1ee), and two long tail feathers (#7b8089, #9ba0a8) hanging down over the chair back.
- Pure-white round head (#f4f4f2) that is large for her body, with three swept-back crest feathers (#c3c6cb, #ecece8, #d4d6d9). She has no yellow face and no orange cheeks.
- Small grey-pink beak (#9a8f8c) and pinkish feet (#b9a7a0) gripping the top of the chair.
- Asleep: her eye is a gentle closed curve (#2b2e35). Three "z z Z" letters (Space Grotesk Bold, #c9d1ea) rise to her upper left.
- Drawn at full size from the series' reference drawing, in the lower left, facing right.

## The dream

- **Bubble:** a ring of overlapping pale circles (#eef1f7) around an ellipse (centre 700, 320; 300 × 220 radii) in the upper right. Three small circles trail from her head up to the bubble.
- **Inside (clipped to the ellipse):** a sunrise sky gradient (#8fb3e0, then #f6c99a, then #f3a77a), a pale sun (#fff0c9), two small white clouds, and two mountain ranges (#7d8aa6 behind, #4d5a78 in front) with white snowcaps.

### The eagle is the cockatiel

The eagle is a bald eagle seen from the front with its wings fully spread:

- Dark brown wings with fingered tips (#3d2a1e) and faint feather lines (#5a412f).
- A dark brown body.
- A white head and neck.
- A yellow hooked beak (#f2b632), a dark eye with a grey brow, and yellow talons.
- A white fan-shaped tail.

Three of the cockatiel's own features are added so there's no doubt who it is:

1. **Her crest:** an exact copy of the cockatiel's three crest feathers, in the same colours, scaled to 72% and set on the eagle's head. It was placed with `translate(700 252) scale(0.72) translate(-310 -645)`, which maps the cockatiel's head centre onto the eagle's.
2. **Her wing patches:** a white (#f1f1ee) swoosh near the shoulder of each wing, echoing the white patch on her folded wing.
3. **Her tail:** her two long grey tail feathers (#7b8089, #9ba0a8) trailing out below the eagle's white tail.

## Setting: home office, night

| Element | Details |
|---|---|
| Wall | Deep navy #262b40 |
| Window (top left) | Frame #3d4463, night sky #151a33 with a crescent moon (#f3eed8) and small stars, sill #4a5275 |
| Desk (left, behind the bird) | Top #6b5240, body #4a3a30, a drawer with a light handle |
| Desk items | A laptop with a dim blue screen, a cream mug (#e8e2d6) and an orange desk lamp (#c9673f) with a bulb (#ffe3a3) |
| Lamp glow | One soft radial glow (#ffd98a), the only soft light in the picture |
| Shelf (right) | Wood #5b4636, books in #6b7fa8, #b5694e, #4f6b5c, #c9a45c, #8c6b8f, #7d8aa6, and a potted plant (#6f9a6a in a #9a6a4e pot) |
| Chair | Padded desk-chair back (#3a3f4f / #454b5e) with vertical seams, the cockatiel's perch |
| Floor | #2e2633 with skirting #3a3346 |

## Typography and layout

- Headline: Space Grotesk Bold, 52 px, line-height 1.02, colour #eef1f7.
- Subline: Inter Regular, 20 px, line-height 1.4, colour #c9d1ea. It wraps onto two lines.
- The caption is right-aligned in a 420 px box, 56 px from the right edge and 80 px from the bottom.
- Composition: the sleeping cockatiel is in the lower left, the dream bubble fills the upper right, and the caption sits in the bottom-right corner, clear of all artwork.

## How it was refined

1. First version: the cockatiel slept on a tree branch under the night sky.
2. The branch was replaced by the back of a desk chair, and the background became a home office at night.
3. The eagle was made unmistakably the cockatiel. Its small tuft was replaced with her full crest, and her white wing patches and long grey tail feathers were added.

## Export

- **PNG:** the artboard rendered in a headless browser at 2× (2160 × 2160 px).
- **SVG:** the same artwork plus a background rectangle, with the caption as right-aligned `<text>` (baselines at y = 866, 919, 964 and 992; x = 1024). Space Grotesk Bold and Inter Regular are built in as base64 web fonts.
