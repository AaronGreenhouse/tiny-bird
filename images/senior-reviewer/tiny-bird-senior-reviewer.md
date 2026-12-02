# "Tiny bird. Senior reviewer.": how the image was made

Canonical image #2 in the **"Tiny bird"** series. **Status: final.**

- Files: `tiny-bird-senior-reviewer.png`, `tiny-bird-senior-reviewer.svg`, `tiny-bird-senior-reviewer.md`
- Canvas: artboard "Tiny bird. Senior reviewer." (`ReviewerDay.dc.html`) on the "Tiny Bird" canvas

## Concept

The cockatiel sits on the back of the man's desk chair in a sunny home office. Wearing tiny reading glasses, she leans far forward over his head, her face turned intently toward his screen, while he types. One line of code on the screen is highlighted, as if she has already spotted the bug.

**Caption**

- Headline: **Tiny bird. / Senior reviewer.**
- Subline: *She has notes. So many notes.*

## Format

- Square, 1080 × 1080 px. It was exported as a PNG at 2× (2160 × 2160) and as an SVG with the fonts built in.
- Flat vector illustration: solid colour shapes, no outlines, no textures, no drop shadows. The only soft effect is a pale patch of sunlight on the floor.
- The artwork is one SVG. The caption is live HTML text on the design canvas and real `<text>` in the SVG export.

## Characters

### The cockatiel (series star)

- Whiteface cockatiel: grey body (#8a8f98), lighter belly (#a7abb3), darker wing (#6e737c) with a white wing patch (#f1f1ee), and two long tail feathers (#7b8089, #9ba0a8).
- Pure-white round head (#f4f4f2) that is large for her body, with three swept-back crest feathers (#c3c6cb, #ecece8, #d4d6d9). She has no yellow face and no orange cheeks.
- Small grey-pink beak (#9a8f8c) and pinkish feet (#b9a7a0).
- Awake and studious: a dark dot eye (#2b2e35) with a tiny white highlight, shifted forward in her face, and a gently raised, curved grey brow (#8a8f98) that reads as curious and focused, not cross.
- Tiny round reading glasses: a dark rim (#2b2e35) around her eye with a pale lens (#c9d1ea at 30%) and an arm running back toward her crest.
- Drawn from the series' reference drawing at 50% scale, with her body leaning 42° forward from her feet on top of the chair back, so she reaches out over the top of his head. Her tail swings back as a counterbalance.
- Her head is turned back up by 49° on its own (crest, face, glasses and beak rotate together around the head centre), so her eye and beak point straight at the screen even though her body is tipped far forward.
- SVG transforms: `translate(128 76) scale(0.5)` on the bird, `rotate(42 276 905)` on the body, and `rotate(-49 310 645)` on the head group.

### The man (recurring supporting character)

- The girl's father, 6 ft tall. He is not the cockatiel's owner (she belongs to his daughter); here the bird has joined him in his home office.
- A slim man in true side profile facing right, seated at the desk. His head and body are both side-on.
- His torso is about as deep as his head is wide. His upper arm hangs from the top of his shoulder, and his forearm reaches forward to the keyboard.
- Round head (skin #d9a27c) on a short neck. The ear (#c98f6a) is mid-head, level with the eye. He has a small rounded nose and no glasses or beard.
- Dark brown hair (#3a2a22) covering the back of his head, with four soft, rounded spikes across the top sweeping slightly forward and two small tufts at the back.
- Calm, focused expression: a gently arched eyebrow, a dot eye and a slight smile.
- Sage-green crew-neck sweater (#4f6b5c) with a darker arm (#435c4f) and a white T-shirt collar, navy trousers (#3d4463) and dark shoes (#2b2e35).

## Setting: home office, daytime

| Element | Details |
|---|---|
| Wall | Soft daylight blue-grey #b9c8d6 |
| Window (top left) | White frame #f4f1ea and sill #e6dfd2. Sky #8fc7ee with a pale sun #fff3c4, two small white clouds and green treetops (#6f9a6a, #5e8a5a) clipped to the window |
| Shelf (top right) | Wood #5b4636, books #6b7fa8, #b5694e, #4f6b5c, #c9a45c, #7d8aa6, #8c6b8f, and a potted plant #6f9a6a in a #9a6a4e pot |
| Desk (right) | Top #6b5240, body and thin legs #4a3a30 |
| Computer | Contemporary all-in-one with no brand logo: white bezel #eef1f7, blue chin #6b7fa8, silver stand #a7abb3. Dark code editor (#1b1f30, sidebar #22283b) with rounded code bars in palette colours; one line highlighted #c9673f at 28% |
| Desk items | White keyboard #eef1f7, small white mouse, cream mug #e8e2d6 |
| Chair | Dark office chair #3a3f4f with a tall back and a 5-star base #2b2e35 |
| Floor | Wood #b08a66, skirting #e6dfd2, soft sun patch #fff3d6 at 35% |

There's no sunbeam across the room, because it washed out the cockatiel's white head.

## Typography and layout

- Headline: Space Grotesk Bold, 52 px, line-height 1.02, colour #262b40.
- Subline: Inter Regular, 20 px, line-height 1.4, colour #3d4463.
- The caption is right-aligned in a 420 px box, 56 px from the right edge and 106 px from the bottom. This keeps the subline clear of the floor line.
- Composition: the window and the cockatiel are on the left, the man is in the centre-left, the computer is on the right, and the caption sits under the desk in the bottom-right corner, clear of all artwork.

## How it was refined

1. First draft: the cockatiel was on the man's shoulder in the night office.
2. The man's torso was slimmed. His beard line and glasses were removed and his nose was enlarged.
3. The cockatiel moved to the chair back. The man's neck was shortened and his expression softened.
4. The man was rebuilt in true side profile, which removed the "hump" and made his hips and legs match his torso.
5. His nose was made smaller and his hair was tousled.
6. The scene was switched to daytime and the caption was changed to dark text.
7. His hair went spiky, then softer, then down to four rounded spikes. The caption was raised off the floor line.
8. The bird's angled brow read as angry, so it became a raised, curious brow. Her eye was shifted forward and tiny reading glasses were added. Dashed sight lines to the screen were tried and dropped.
9. A whispering version (whisper arcs and a "psst…") was tried and dropped.
10. Final pose: her body leans 42° forward over his head, and her head is turned separately so her face points straight at the screen.

## Export

- **PNG:** the artboard rendered in a headless browser at 2× (2160 × 2160 px).
- **SVG:** the same artwork plus a background rectangle, with the caption as right-aligned `<text>` (baselines at y = 865, 918 and 966; x = 1024). Space Grotesk Bold and Inter Regular are built in as base64 web fonts.
