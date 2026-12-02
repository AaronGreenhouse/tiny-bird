# "Tiny bird. Chief inspector.": how the image was made

Canonical image #7 in the **"Tiny bird"** series. **Status: final.**

- Files: `tiny-bird-chief-inspector.png`, `tiny-bird-chief-inspector.svg`, `tiny-bird-chief-inspector.md`
- Canvas: artboard "Tiny bird. Chief inspector." (`ChiefInspector.dc.html`) on the "Tiny Bird" canvas
- Script: `scripts/gen7/scene.py` (writes `inner.svg`) and `scripts/gen7/render.py` (renders the PNG and writes the artboard body). They use `room_zoom.svg` and `screen.svg` from the same folder. The render script uses the system Chrome (`/usr/bin/google-chrome`), because the Playwright browser download is blocked in the cloud workspace.

This image comes from idea 4 in the skill's list, "Quality control", and follows up "Senior reviewer". It is the first image framed as a **pan and zoom** onto part of a setting instead of the whole room.

## Concept

The man is editing a printed manuscript with a red pen at his desk. The cockatiel, in her tiny reading glasses, has taken over the next page. His page has red marks only on its top half, and he has paused with his pen in the air. Hers is marked up from top to bottom, its corner torn off and its front edge bitten into scallops. She holds the torn corner, which also has red marks on it, in her beak and looks diligent and very pleased with herself. Colourful paper confetti is scattered around her. She has been at his sticky notes too.

## Format

- Square 1080 × 1080, flat vector style, daytime.
- One `<svg>` for the artwork, with the caption as HTML text on the canvas artboard.
- **Zoomed framing:** the whole scene is drawn in the usual 1080 coordinates of the home office, then wrapped in `scale(1080/720) translate(-280 -340)`, so the view shows x 280–1000 and y 340–1060 of the room at 1.5×. Only the chair, the man, the desk, the computer and the bird are in frame. The window and the shelf are left out, and a strip of floor shows at the bottom.

## The cockatiel (checking his work)

- The side-profile reference drawing at 50% scale, mirrored to face left toward the man: `translate(770 726) scale(-0.5 0.5) translate(-276 -905)`. Her feet stand on her page.
- Her body leans 14° toward him (`rotate(14 276 905)`). Her feet stay flat on the paper, outside the rotation. Her tail drapes over the front edge of the desk.
- Her head is turned to a net -6° (`rotate(-20 310 645)` inside the lean), so she looks level at him.
- **Diligent:** a dot eye with a white highlight under a gently raised, curved grey brow, and the tiny round reading glasses from "Senior reviewer" (dark rim, pale lens, an arm back toward the crest).
- **Pleased with herself:** a pink blush on the cheek and the small upturned crease at the corner of the beak.
- **The scrap:** a torn piece of white paper (#fbfaf6) with a ragged lower edge hangs below her beak, drawn in the head group so it turns with her. It has two grey text lines and his red marks: a strike-through, a circled word and a caret. The beak is drawn over its top edge.

## The man

- He uses the reference head and body, seated in side profile facing right, in his usual sage sweater and navy trousers. His head is tilted 12° down toward her (`rotate(12 418 578)`). His brow is raised a little higher than usual, for mild surprise, with a slight smile.
- **Writing grip:** his forearm rises from the elbow to a fist at about (554, 648). A red pen (#c9473a, nib #a8362c) runs through the fist, with its top end sticking up behind his knuckles and its nib angled down. His index finger lies along the pen, his thumb is on the far side and his fingers curl under. The nib is paused just above his stack.
- The chair is the usual dark office chair, moved 30 px toward him so it stays in the frame.

## The desk and papers

- **The desk** is drawn slightly from above so the papers lie flat on it: a top surface (#6b5240) from y 676 to 744, a front edge (#5b4636), the body (#4a3a30) and thin legs.
- **Paper orientation:** the papers face the man. The top of each page points away from him (to the right), so the printed lines (#9aa3b8) run across the desk's depth and start on his left (the back edge). Each page has a dark heading bar at its top end.
- **His stack:** six neat sheets with visible edges (#d8cfc0). The top sheet has red-pen edits (#d0453a) on its top half only: a tick, strike-throughs, an insertion caret in the margin, a circled word and a wavy underline. Its bottom half is clean.
- **Her page:** the same kind of page, with red edits all the way down. Its back-left corner (nearest the man) is torn off in a jagged diagonal: that's the scrap in her beak. Its front edge is bitten into round scallops. The text and edits are clipped to the page.
- **The sticky-note pad:** a yellow pad (#f2b632 on #d8b878) with a ragged, chewed edge, to the right of her.
- **The computer:** the reference all-in-one at 60% (`translate(796 686) scale(0.6) translate(-590 -715)`), at the back right of the desk, with its code screen and one highlighted line. The keyboard is pushed to the back of the desk.

## Confetti

- About 48 small paper bits on the desk around her and the pad, in palette colours and white (#c9673f, #f2b632, #6b7fa8, #4f6b5c, #8c6b8f, #8fc7ee, #e0525a, #fbfaf6), never grey. They're kept off his stack, off most of her page and away from the computer stand.
- A few bits are in the air near her beak, a few tumble past the front of the desk, and a few lie on the floor. All are kept clear of the caption.

## Typography and layout

- **Headline:** "Tiny bird. / Chief inspector." in Space Grotesk 700, 52 px, #262b40.
- **Subline:** "She checked every page. With her beak." in Inter 400, 20 px, #3d4463.
- **Placement:** right-aligned at right 56 px. The caption box is raised to bottom 126 px so the subline stays clear of the floor line. It sits on the plain wall under the desk.

## How it was refined

1. **First draft.** The whole day office was shown, as in "Senior reviewer", with the headline "Tiny bird. Quality control.". The sheet's bitten edge was hidden behind her, so the bites were moved to its front edge. A bite hole under her read as a blob and was removed.
2. **Papers turned to face him.** The printed lines first ran along the desk, as if the pages faced the viewer. They were turned so the pages face the man.
3. **Pan and zoom.** The window and shelf were dropped, and the view was zoomed onto the chair, man, desk, computer and bird. A version with a rug under the caption was tried and dropped. The final crop leaves a strip of floor and puts the caption on the plain wall under the desk.
4. **The headline.** "Quality control" describes the activity, not her. It became "Chief inspector", which describes her and goes with "checked" in the subline. This led to a new skill rule: every headline is "Tiny bird. X Y.", where X Y describes the state of the bird, ideally with Y a noun.
5. **The pen grip.** The pen first stuck out from his hand like a baton or a paintbrush. It was redrawn as a writing grip, running through his fist with the nib angled down.
6. **Completing the joke.** The pen became red. His page got edits on its top half only, hers all over, and the scrap in her beak got an edit mark too.
7. **Where the scrap came from.** A version with a long strip still attached to her page was tried and rejected. The original loose scrap was kept, and her page got a torn-off corner instead.

## Export

- **PNG:** the artboard HTML rendered with Playwright at device scale factor 2 (2160 × 2160).
- **SVG:** the same artwork with a background rect and the caption as `<text text-anchor="end">` (baselines 845 / 898 / 946 at x 1024, 20 px higher than usual because the caption box is at bottom 126 px), with Space Grotesk 700 and Inter 400 embedded as base64 `@font-face`. It was rendered once and checked against the PNG.
