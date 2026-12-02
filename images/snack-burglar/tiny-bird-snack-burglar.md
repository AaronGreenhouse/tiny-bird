# "Tiny bird. Snack burglar.": how the image was made

Canonical image #6 in the **"Tiny bird"** series. **Status: final.**

- Files: `tiny-bird-snack-burglar.png`, `tiny-bird-snack-burglar.svg`, `tiny-bird-snack-burglar.md`
- Canvas: artboard "Tiny bird. Snack burglar." (`SnackBurglar.dc.html`) on the "Tiny Bird" canvas

This is the first image set in **the kitchen**. It is based on a well-known cockatiel habit: stealing food from people's plates.

## Concept

It's lunchtime. The man sits at the kitchen table with a plate of spaghetti, reading on his tablet, with an empty fork paused at chest height. He hasn't noticed that the cockatiel, wearing a tiny burglar's mask, is tiptoeing away across the table with one long noodle stretched from her beak back to his plate. A trail of tomato-sauce footprints gives her away.

## Format

- Square 1080 × 1080, flat vector style, daytime.
- One `<svg>` for the artwork, with the caption as HTML text on the canvas artboard.

## The cockatiel (sneaking off)

- The side-profile reference drawing at 50% scale, facing right (away from the plate). Her feet are on the tabletop at about (760, 746).
- She leans forward 42° (`rotate(42 276 905)`) and is lifted 60 units, so her legs show. Her tail sweeps back level behind her.
- Her head is counter-rotated by -38° so she faces straight ahead.
- Her legs are drawn mid-tiptoe: one foot planted and one lifted behind her.
- She is awake, with a bright dot eye and her crest up.
- **Accessory:** a black burglar's domino mask (#2b2e35) across her eye, with an eyehole so the eye stays readable and two ties fluttering behind her head. The mask sits in the head group.
- **The stolen noodle:** a pale yellow strand (#f0d58a, 5 px) runs from her beak, sags across the table and ends at the plate. It carries irregular specks of sauce (#c9473a ellipses of uneven size and spacing, more of them near each end), and there is one small sauce drip on the table under it.
- **Footprints:** red sauce footprints (two toes forward, one back) run across the middle of the tabletop, from the plate to her feet. They are drawn before the bird, so her tail covers the last ones.

## The man

- He uses the reference head and body, seated in side profile facing right at the left end of the table, shifted left by 150 px. He has his usual sage sweater, navy trousers and four soft hair spikes.
- His head is tilted 9–14° down toward the tablet, with a lowered, reading eye and a calm, slight smile.
- **Only one arm is in play.** His near arm has the elbow tucked back and the hand at chest height holding a fork upright. The fork is empty and well below his face. His other arm is out of sight.

## Table setting

- **The plate:** a plate of spaghetti at 80% scale, set straight on the table with no placemat. It is drawn with visible thickness: a darker side band (#d8cfc0), a raised bright rim (#fbfaf6) and a slightly sunken centre (#ece6da / #f4f0e8).
- **The spaghetti:** a tall mound (#ecd081) covered in about 70 thin, curving noodle strokes (#f6e2a4, #dcbb68, #f3da92 and #e4c574), with strands spilling over the edge. On top is a lumpy, irregular splash of tomato sauce (#c9473a) with darker bits (#a8362c), two noodles crossing it, grated cheese and a basil leaf.
- **The tablet:** it stands on its own on the table just behind the plate. It leans back, away from him, on a dark folding triangle stand (#3d4463), and the spaghetti hides its base. Its screen shows lines of text bars.
- **The glass of water:** it stands right behind the plate's edge, against the lawn. It is kept off the door's white centre stile, where it disappeared.
- **The vase:** a blue vase (#6b7fa8 with a pale band) of red, yellow, white, pink and purple five-petal flowers stands at the far right end of the table.

## Setting: the kitchen

- **Sliding glass door:** a two-panel sliding door fills the centre-right of the back wall. It has a white frame, an overlapping centre stile, a silver handle and faint glints on the glass.
- **Roller shade:** a white roller shade spans the top of the door, with its fabric pulled down a little. It has no pull cord.
- **The backyard:** the same trees as the girl's room, a cream picket fence and lawn. The sun is left out.
- **Wall clock:** on the left wall, reading just after noon.
- **Kitchen counter:** below the clock and behind the man. It has cream cabinets with silver handles and a blue worktop. On the worktop are three canisters and a terracotta kettle, kept clear of his head.
- **Furniture:** a light wooden kitchen table that runs off the right edge, and a wooden kitchen chair.
- **Walls and floor:** day wall #b9c8d6 and wood floor #b08a66.

## Typography and layout

- **Headline:** "Tiny bird. / Snack burglar." in Space Grotesk 700, 52 px, #262b40.
- **Subline:** "Your lunch is now her lunch." in Inter 400, 20 px, #3d4463.
- **Placement:** right-aligned at right 56 px, with the caption box raised to bottom 106 px. It sits on the plain floor under the table, with no table legs or plank lines behind it.

## How it was refined

1. **Choosing the scene.** "Snack burglar" was picked from research into funny cockatiel behaviour, and the user called her a "snack burglar". The scene was narrowed to one supporting character (the man) and a single lunch plate in a new kitchen setting. The window became a sliding glass door to the backyard.
2. **The bird.** Her first pose tipped her tail into the table. She was leaned further, lifted so her legs show, and her footprints were turned to point the way she walks.
3. **The pasta.** It first read as one big tomato. It was redrawn as tangled noodles with a lumpy sauce, then given a plate with visible thickness and scaled to 80%.
4. **The table.** A vase of flowers filled the empty end of the table, and the placemat was removed.
5. **The door and wall.** The glass was moved off the door's divider. A roller shade was added, and then its pull cord was removed. A counter was added under the clock.
6. **The man's arms and tablet.** These took several passes to stop a hand passing through the tablet and the arms overlapping. The tablet ended up standing on its own folding stand, leaning back, behind the plate. The fork was lowered from near his eye to chest height.
7. **The noodle and footprints.** The stolen noodle got sauce specks. The footprints were moved back from the table's front edge.

## Export

- **PNG:** the artboard HTML rendered with Playwright at device scale factor 2 (2160 × 2160).
- **SVG:** the same artwork with a background rect and the caption as `<text text-anchor="end">` (baselines 865 / 918 / 966 at x 1024), with Space Grotesk 700 and Inter 400 embedded as base64 `@font-face`.
