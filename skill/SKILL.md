---
name: "cockatiel-series"
description: "Use for any work on the \"Tiny bird\" series about the grey-and-white (whiteface) cockatiel, her girl and the girl's family: new pictures and animations in the series' flat illustration style, and the series' files, GitHub repo and conversation history."
---

# "Tiny bird": series character and style guide

The series is titled **"Tiny bird"**. Use that name for the series (canvas titles, file sets, descriptions). Every image in this series shows the SAME cockatiel, drawn in the SAME flat vector style as the first canonical image, "Tiny bird. Mighty dreams." (a whiteface cockatiel asleep on the back of a desk chair in a home office at night, dreaming it is a bald eagle). Keep the character and style consistent; only the scene, pose and story change.

## Reference files (read them; they are part of this guide)

This guide is split into this file plus four reference files kept in the Tiny Bird project files, in `tiny-bird-project/skill/reference/` (in a cloud session, usually `/mnt/project-files/tiny-bird-project/skill/reference/`). They hold the bulky material: drawing code and full records. Treat them with the same authority as this file.

| File | What it holds | Read it when |
|---|---|---|
| `drawings.md` | The SVG groups for the cockatiel (side view and head-on view), the girl, the man and the home office computer, plus all six family members standing to scale (the man, the mother, the older brother, the girl, the sister and the boy). | Always, before drawing anything. Paste characters from here; never redraw them. |
| `settings.md` | Full detail of each setting: home office (day and night), the girl's room, the kitchen, any room. | Before drawing a scene in one of those settings. |
| `canonical-images.md` | The full record of each canonical image: story, caption, exact transforms, room. | Before reworking, animating or following up an image, and to check a new image doesn't contradict one. |
| `animation.md` | Format, storyboard shape, motion, rendering and the approved sound recipes. | Before planning or rendering an animation. |

If the reference folder can't be found (for example in a chat outside the project), say so and ask the person to add the Tiny Bird bundle; don't improvise the drawings from memory. The bundle's `README.md` explains the scripts and `restore.sh`.

## Style rules

- Flat vector illustration: solid fills, no outlines, no textures. The only soft effects allowed are one radial glow for a light source (lamp, moon, screen) and nothing else.
- Simple geometric shapes (circles, ellipses, smooth Bezier paths), slightly storybook-like, calm and cozy.
- Default time of day: **daytime**, with a light wall, a sunny window and a soft sun patch on the floor (see each setting's day version). Use night only when the scenario calls for it (sleeping, dreaming, a late-night scene, or the person asks): deep navy wall and one warm lamp glow. Keep the same flat treatment either way.
- Dreams or thoughts go in a cloud bubble: a ring of overlapping pale circles (#eef1f7) around an ellipse, with three small circles trailing from the bird's head. Contents are clipped to the ellipse and drawn in the same flat style.
- No emoji, no gradient washes except a dream's sky, no drop shadows.

## Palette

| Role | Hex |
|---|---|
| Night wall / background | #262b40 (window sky #151a33, frame #3d4463) |
| Floor | #2e2633, skirting #3a3346 |
| Light text / bubble | #eef1f7 |
| Secondary text, zzz | #c9d1ea |
| Moon / stars | #f3eed8 |
| Wood (desk, shelf) | #6b5240, #4a3a30, #5b4636 |
| Lamp accent | #c9673f, bulb #ffe3a3, glow #ffd98a |
| Accent yellow (eagle beak, talons) | #f2b632 |
| Dream sky | gradient #8fb3e0, then #f6c99a, then #f3a77a; mountains #7d8aa6 and #4d5a78 |
| Books / props | #6b7fa8, #b5694e, #4f6b5c, #c9a45c, #8c6b8f; plant #6f9a6a |

## Typography and caption

- Headline: Space Grotesk 700, 52 px, line-height 1.02, #eef1f7, right-aligned in the bottom-right corner (right 56 px, bottom 80 px, box 420 px wide).
- Subline: Inter 400, 20 px, line-height 1.4, #c9d1ea.
- The series title is "Tiny bird". Every headline has the form "Tiny bird. X Y.": "Tiny bird." on the first line, then a two-word second line "X Y." that describes the state of the bird: what she is, or what mood or condition she's in, never what is happening in the scene. Ideally Y is a noun ("Senior reviewer.", "Snack burglar.", "Chief inspector.", "Pure dinosaur.", "Big heart."). For example, "Quality control." was rejected because it describes the activity, not her; "Chief inspector." replaced it. Add a one-line whimsical subline. Ask the person for their caption, or propose one that follows this form.
- When the joke depends on a bird habit that people who don't know cockatiels won't recognise from the picture alone (for example wiping her beak on the table), let the subline say plainly what she did ("She wiped her beak on the table. A lot."). The animation can then show it.
- Keep the bottom-right caption area clear of artwork.
- Make sure the caption stands out: it needs a calm, even background with space around it. On a busy floor, put a large plain rug or patch of floor (for example #efe9de with a #d8cfc0 rim) fully behind all three lines, and keep props, box flaps and confetti from touching the text. Don't use a label box.
- Keep the subline at least 16 px above any floor line behind it. When the floor sits behind the caption, raise the caption box (for example bottom: 106px), and move the SVG export's text baselines up by the same amount.

## The character (never change these)

- Names: she can be called "the bird" or "the cockatiel". Both mean this same character, in requests, captions and descriptions.

- Whiteface cockatiel: grey body, white face, NO yellow face and NO orange cheek patches.
- A pure-white round head that is large for the body. Three swept-back crest feathers (light grey #c3c6cb, off-white #ecece8, grey #d4d6d9).
- Grey body #8a8f98 with a lighter belly #a7abb3, a darker grey wing #6e737c, and a white wing patch #f1f1ee.
- Two long tail feathers (#7b8089, #9ba0a8), small grey-pink beak #9a8f8c, pinkish feet #b9a7a0.
- Eyes are a simple curved line (#2b2e35) when asleep. When awake, use a small solid dark dot (#2b2e35, r about 6) with a tiny white highlight.
- Happy or smiling: she has a beak, never a separate mouth. Show a smile with a happy closed eye (an arch, ∩, instead of the sleepy U-curve), a soft pink blush (#f2a7a0 at about 70%) on the cheek between eye and beak, and a small upturned crease (#6e6460, about 3.5 px) at the corner of the beak, curving up toward the eye. Draw all of them in the head's own frame so they turn with the head and stay lined up with the beak; never counter-rotate face marks to the viewer.
- Expressions: never give her a brow that slants down toward the beak, because it reads as angry. For serious, focused or studious moods, use a gently raised, curved brow and add props such as tiny reading glasses (see "Accessories and clothing" below).
- Showing what she is looking at: turn her face to it. When her body leans or tilts, wrap the head parts (crest, head circle, eye, brow, any glasses and the beak) in their own group and rotate it around the head centre (310, 645) to cancel the lean, so her eye and beak point at the target. Don't use sight lines, whisper marks or other literal graphic cues; let the pose and the face direction tell it.
- Faces right by default. To face left, mirror the whole group with `transform="translate(W,0) scale(-1,1)"`.

The reference drawing of her (asleep, side view, feet at about y=905 in a 1080x1080 viewBox) is in `drawings.md`. Reuse that group and move or scale it with a `transform` on the `<g>`. Do not redraw the bird from scratch. New poses (flying, walking, eating and so on) are fine. Keep the same parts, colours and head-to-body proportion (head radius is about half the body's width), and keep the crest as three swept-back feathers.

### Head-on view

She is drawn in side profile by default. When a pose needs her facing the viewer (a territorial display, for example), use the head-on drawing in `drawings.md` (from canonical image #5).

- Both eyes show. Her crest stands straight up.
- Her white wing patch and long tail are hidden in this view; leave them out rather than forcing them in. White patches here read as blobs or tusks, and tail tips read as grey scraps.
- The reference version has wings raised in a heart/V with crossed tips, her head low and her beak open in a shriek. For calmer moods, fold the wings down at her sides, raise the head, and close the beak by keeping only the upper beak.

### Accessories and clothing

It's fine, and encouraged, to give her small accessories or bits of clothing that tell her mood or situation at a glance. Canonical image #2 (tiny reading glasses for "studious") is the model. Examples:

- **Studious or serious:** tiny round reading glasses.
- **Cold or wintry:** a knitted scarf, maybe with a small bobble hat.
- **Celebrating:** a party hat.
- **Adventurous:** a little backpack or an explorer's hat.
- **Cooking:** a chef's hat or an apron.
- **Sleepy:** a nightcap.
- **Rainy:** a tiny raincoat, or an umbrella held in one foot.
- **Fancy:** a bow tie.
- **Sneaky or thieving:** a black burglar's domino mask across her eye, with an eyehole so the eye still reads and two little ties fluttering behind her head (canonical image #6).
- **Heroic or historical (the Maccabees):** a small bronze helmet (#d9b25c, brim and cheek guard #a8823e) with her crest poking out through the top, and a terracotta cape (#b5694e) hanging behind her wing so the wing patch and tail still show (the Happy Hanukkah promo). In a dream, add a round bronze shield on her chest and a hammer gripped in one raised wing.
- **Stealthy or hiding:** a ninja outfit (canonical image #12): a dark hood with an eye slit showing her white face and eye, crest through the top, a mask over her beak and two long ties behind; a dark wrap top, a red sash UNDER her wing, dark foot wraps. Wing, wing patch and tail stay uncovered. No weapons or throwing stars.

Approved examples are drawn on the bird's "Four moods" sheet on the canvas (`scripts/lineup/variants.py`): reading glasses with a book, a bobble hat with a striped scarf, a party hat with confetti, and a red bow tie. They're examples, not a closed list.

Rules:

- One or two accessories per picture, sized to her, drawn in the same flat style (solid fills; a thin dark rim is fine for glasses frames).
- Use palette colours that stand out from her greys and white: for example #c9673f, #f2b632, #6b7fa8, #4f6b5c or #b5694e.
- Never hide or replace her signature features. The crest stays visible (hats sit in front of or under it, or the crest pokes through), her white face and eye stay readable, and her wing patch and long grey tail still show.
- Put head-worn items inside the head group so they turn with her face when she looks somewhere.

## Recurring motifs (use when they fit)

- The "dream self": when the cockatiel imagines being something else, the figure she becomes must carry her signature features (see "Dream selves" below).
- Sleepy "z z Z" in Space Grotesk 700, #c9d1ea, rising up and to the left from the head.
- Happy or loved: three small red hearts (#e0525a), solid flat shapes, rising up and away from her head and getting bigger as they go (as in canonical image #3). Keep them clear of the sun, moon and caption.
- Deep affection or comfort: one big red heart (#e0525a, about 190 px wide) floating just above the characters sharing the moment, as in canonical image #4.
- Shrieking or loud: short, thick yellow lines (#f2b632, about 9 px, round caps) radiating from both sides of her head, plus a jagged yellow speech burst with the sound in Space Grotesk 700, #262b40 (for example "SKREEE!"), with a pointer aimed at her. Keep the burst on the wall, clear of the caption.
- Contact call (calling for someone who has left, from canonical image #10): the side-view shriek. Body leaning about 28° toward where they went, head lifted, crest straight up, beak wide open with a dark mouth and pink tongue, awake dot eye under a raised curved brow, yellow shriek dashes around the head and a "WHEEEP?!" burst. Reuse `bird()` in `scripts/gen10/birdfn.py` rather than redrawing it.
- Caught in the act: a trail of small footprints in whatever she walked through (for example tomato sauce, #c9473a), two toes forward and one back, leading from the scene of the crime to her feet, on the surface and away from its edges (as in canonical image #6).
- Molting and fluff (from canonical image #9): draw loose down as tiny feathers, never cotton puffs or bare strands (they read as popcorn or bugs). Each has a soft vane with one split, a thin darker quill and a few fluffy barbs at the base, in her whites and greys. For a scruffy, molting look, keep her normal body shape (never a round or scalloped ball) and let a few such feathers stick out of her back, chest and wing, tips only. Keep her head clean.
- Shaking: two pale ghost copies of her body, head and crest (#eef1f7 at about 38%), offset to either side and slightly tilted, plus nested arcs (#3d4463) beside her body.
- Sneezing: eye squeezed shut as a dark ">" chevron pointing at the beak, head jerked forward and down, beak open, and a jagged yellow burst ("ACHOO!") with a pointer aimed at her beak, styled like the shriek burst.
- Birds are dinosaurs: when a scene calls for it, cast her shadow on the wall as a flat T. rex silhouette in a darker wall tone (#93a5b8 on the day wall) wearing her three crest feathers, and/or hang a framed Archaeopteryx fossil print (dark wood frame #5b4636, cream print #e9e2d2, sandy-brown skeleton #a8823e).

## Recurring characters

The cockatiel is always the star; the people are supporting cast. Include them only when the story calls for them.

The family: the man and his wife (the mother), and their four children: the older brother (19, the eldest), the sister (18), the girl (16, the bird's owner) and the boy (13). The approved character sheet is the "Tiny bird. The family. (character lineup)" artboard on the canvas (`canvas/FamilyLineup.dc.html`); the standing drawings of all six are in `drawings.md`.

Example outfits: the "Four looks" sheets on the canvas show four approved outfits for each person (code in `scripts/lineup/variants.py`). Use them freely, but they're examples, not a closed list: invent new outfits for any picture, within each character's clothing rule.

### Scale between characters

- Heights: the man and the older brother 6 ft 0 in (183 cm), the girl 5 ft 5 in (165 cm), the sister and the boy 5 ft 2 in (157 cm), and the mother 5 ft 0 in (152 cm), the shortest. The girl stands at about 90% of the man's height: the top of her head reaches roughly his eyebrows.
- A real cockatiel is about 12–13 in (30–33 cm) from crest to tail tip. In the series the bird is drawn about twice life size for readability, so on a person she can look like a large parrot. Keep the two people's heights to scale with each other, and keep the bird the same size relative to them from picture to picture.
- Head size gives scale: draw a standing adult about 7.5 heads tall. At the series scale (6 ft = 810 px): the man 810 px (head radius 54), the older brother 810 px (54), the girl 731 px (49), the sister 697 px (47), the boy 697 px (49) and the mother 675 px (46).
- Standing in profile, every character's head sits over the shoulders, with the neck centred on the top of the torso and the back straight. A head pushed forward of the torso makes a hump. Give the man, the older brother and the boy sloping shoulders, a slight chest and a gentle taper to the waist, never a plain rectangle. Keep torso sides fairly straight: a ballooning chest reads as inflated, not muscular.

### The girl (the cockatiel's owner)

She is the man's daughter. The cockatiel belongs to her, and the two are close: the bird is happiest on her shoulder or hand, or in her room.

- Age and build: 16 years old, 5 ft 5 in, slim. Draw her as an ordinary teenager, in the same simple flat style as the man.
- Hair: blonde and wavy, falling past her shoulders. Use soft wave shapes in a warm golden blonde (for example #e8c77a with lighter strands #f3dc9a and a shadow tone #c9a45c).
- Eyes: blue (for example #4f8ed0, with a small white highlight). In profile, keep the dot-eye style the man has, just tinted blue.
- Clothes: she dresses in nicely matched outfits: two or three coordinated colours, with accessories that pick up one of them. The default, from the family lineup, is a fitted slate-blue top #6b7fa8, navy slim jeans #3d4463, and a tan #c9a45c belt, shoes and hair clip. Her outfits vary between pictures but are always coordinated, in palette colours that stand out from the cockatiel's greys. (The terracotta hoodie in images #3 and #4 predates this rule.) Keep each outfit consistent within a picture. Her build, hair and face always stay the same.
- Expression: warm, friendly and calm, never exaggerated.
- Look (from canonical image #3): fair skin #f1c7a5 (shade #e2ae8c), head radius 49, wavy golden blonde hair covering the back of her head and falling past her shoulders with a wavy lower edge, darker (#c9a45c) and lighter (#f3dc9a) strands and a soft forward-sweeping fringe. Blue eye (#4f8ed0 iris, dark pupil, white highlight) with a thin upper lid line, a gently arched blonde brow, a small rounded nose, a soft blush (#f2a7a0 at 55%) and a small smile (#c0705a). Always in true side profile, like the man.
- Reference drawings: in `drawings.md`: standing in her matched outfit (family lineup), and from image #3 with her forearm out as a perch, scratching the bird's head. Reuse the head group as-is; repose the arms and change the outfit freely.

### The man (not the owner)

A slim man who appears in some images. He is the girl's father and the mother's husband. He is NOT the cockatiel's owner (she belongs to his daughter); in his scenes the bird joins him in his own space, for example supervising his work in the home office.

- Height: 6 ft (183 cm), the tallest character, together with the older brother.

- Build: slim, seen in true side profile (head and body both side-on; never a torso turned toward the viewer, which reads as a hump). His torso is about as deep as his head is wide (about 100 px when the head radius is 54). His arm hangs from the top of the shoulder.
- Head: round, skin #d9a27c, short neck (only a little shows above the collar). The ear (#c98f6a) sits at the middle of the head, level with the eye. He has a small rounded nose, no glasses and no beard.
- Hair: dark brown #3a2a22, covering the whole back of the head down to the nape, styled in four soft, rounded spikes across the top that sweep slightly forward, plus two small tufts at the back.
- Expression: calm and focused. A gently arched eyebrow, a small dot eye, and a slight smile. Never a brow slanting down toward the nose, which reads as angry.
- Clothes: his default outfit is a sage-green crew-neck sweater #4f6b5c with a darker arm #435c4f and a white T-shirt collar #eef1f7, navy trousers #3d4463 and dark shoes #2b2e35. His clothing may vary between pictures (another sweater, a shirt, a T-shirt or a seasonal outfit), in palette colours. His build, head, hair and face always stay the same.
- Reference drawings: in `drawings.md`, seated at a desk facing right with a hand on a keyboard, and standing (family lineup). For other poses (holding the bird, for example) keep the same head group and proportions.

### The mother (the man's wife)

"The mother", "the wife" and "the woman" all mean her. She is the man's wife and the mother of the older brother, the sister, the girl and the boy.

- Height and build: 5 ft 0 in (152 cm), the shortest of the family. Curvy and full-figured: a full bust, a defined waist and rounded hips and seat, drawn in the same soft flat style as everyone else.
- Head: built from the girl's head group (fair skin #f1c7a5, head radius 46), with her own hair, eyes and glasses.
- Hair: long, wavy and brown (#6e4a30, strands #8f6646 and #523622), falling to about mid-chest. It's longer than the girl's, but not waist length.
- Eyes: hazel (#8a7d3c iris, dark pupil, white highlight).
- Glasses: she always wears them, in a contemporary style: dark (#3b2a24) soft-cornered rectangular frames with a slightly heavier top rim and a straight temple back into her hair. NEVER the small round glasses the bird wears.
- Clothes: usually slim-fit pants and a sweater. The default is a terracotta sweater #b5694e (hem and arm #9a5940), slim charcoal pants #2f3347 and brown flats #5b4636. The colours may vary between pictures.
- Expression: warm, with a small smile.
- Reference drawing: standing, in `drawings.md`.

### The sister

The girl's older sister, 18 years old.

- Height and build: 5 ft 2 in (157 cm), shorter than the girl.
- Face: rounder than the girl's. Use the girl's head group (head radius 47) with a fuller cheek and chin: an extra skin ellipse at (452, 314), rx 42, ry 38, in the girl's head frame. Give her a slightly larger blush.
- Hair: brown and wavy, the same length and shape as the girl's (#7a5236, strands #9a6e4c and #5a3c27).
- Eyes: brown (#7a4e2c), with a brown brow.
- Clothes: loose and comfy: oversized tops with sleeves over the hands, and baggy pants or joggers. The default is an oversized plum sweatshirt #8c6b8f with ribbed cuffs and hem, grey-blue joggers #7d8aa6 and white sneakers. The colours may vary between pictures.
- Reference drawing: standing, in `drawings.md`.

### The older brother

The eldest child of the man and the mother, 19 years old. "The older brother" means him; plain "the brother" and "the boy" mean the 13-year-old.

- Relationship with the bird: he ignores her. In scenes with him, he's absorbed in his own thing (his phone, food, headphones) and never looks at, talks to or reacts to her, however hard she tries for his attention. Any comedy comes from her efforts against his total indifference.
- Because he ignores her, every representation of him in a picture with the bird faces away from her, including pictures of him in the scene (photos on the wall, a poster, a screen). Mirror him if needed.
- Height and build: 6 ft 0 in (183 cm), the man's height, with head radius 54. Athletic: a little broader in the shoulders than the man, with thicker arms and a slight biceps bulge, but the torso keeps the man's straight-sided shape with a gentle taper. Never a rounded, ballooning chest (rejected as "inflated").
- Head: built from the man's head shape (round, same nose, visible ear #e2ae8c), with the family's fair skin #f1c7a5.
- Hair: brown and curly (#6b4a32, curl marks #86603f and #523826): a ring of small, tight curls close to the head over the top and back, plus one small curl on the forehead. Keep it compact, never poofy.
- Eyes: black (#141212), with a white highlight, and a thick dark-brown brow.
- Five o'clock shadow: one flat, semi-transparent stubble tone (#7a5a48 at about 24% opacity) over the jaw, chin and upper lip, clipped to the head circle, starting just in front of the ear.
- Expression: calm, with a small smile.
- Clothes: fitted T-shirts with jeans or chinos. The default is a fitted terracotta T-shirt #c9673f (sleeve and crew neck #b0582f), blue jeans #4c5d82 with a dark belt, and brown boots #5b4636. The colours vary between pictures.
- Reference drawing: standing, in `drawings.md`; code in `person('elder', ...)` and `elder_head()` in `scripts/lineup/scene.py`.

### The boy (the girl's little brother)

"The brother", "the little brother" and "the boy" all mean him. He is the youngest, 13 years old.

- Height and build: 5 ft 2 in (157 cm), the same height as the sister, and slim. His head radius is 49, a little large for his height because he's younger.
- Head: built from the man's head shape (round, with the same nose and a visible ear #e2ae8c), with fair skin #f1c7a5.
- Hair: a sandy-brown buzz cut (#b8925e, highlight #cfae7a) that covers the top and back of his head, with the hairline running from the forehead over the temple and behind the ear down to the nape.
- Eyes: dark brown, almost black (#2e2420), with a white highlight.
- Expression: smiling most of the time. Give him an open grin (#a84d45 with a white strip of top teeth), a blush and a small crease at the corner of the mouth.
- Clothes: a T-shirt and shorts. The colours and styles vary between pictures. The default is a yellow T-shirt #f2b632 with a white stripe, blue shorts #6b7fa8, white socks and red sneakers #c9473a.
- Reference drawing: standing, in `drawings.md`.

## Settings

Full detail for each setting is in `settings.md`; read the matching section before drawing. In short:

- **Home office:** the man's space. Window top left, wall shelf with books and a plant top right, wooden desk on the right with a white all-in-one computer showing dark code, and a dark office chair whose back is her favourite perch. Day by default; night version for sleep and dreams (model: canonical image #8, "Mighty dreams (revisited)"). For a scene about something on the desk, zoom in on the desk area (see "Desk close-ups" in `settings.md`).
- **The girl's room:** the bird's home base. A large white-framed window with only trees outside and a roller shade (no curtains, no decorative lights), a tall cage with perches in front of it (it can have a flat play top with a perch, where she sits), two posters, a round purple rug and a squishy terracotta beanbag. Rainy-day variant for low moods. Her door is on the wall opposite the window (behind the usual camera) and always opens into the room; never put it on the window wall.
- **The kitchen:** a sliding glass door to the backyard with a full-width roller shade, a wall clock set to suit the meal, a cream counter with a blue worktop on the left, a light wooden table with one plated meal, a glass of water and usually a vase of flowers (optional; "Clean freak" has none). Restock the worktop with different items for each new picture unless it's a direct continuation of another. Someone sitting on the far side of the table shows their legs and chair under it, seated like the man (knees forward, shins straight down), with their feet kept clear of the caption. At breakfast (canonical image #10) the girl has a cream mug printed with the series logo, and the bird has her own place: a smaller matching logo mug of water (never coffee) and a small plate of millet sprays.
- **Any room (floor scenes):** a plain day room with a wood floor and a sun patch, a cardboard box she may guard, colourful (never grey) confetti and her toys.

- **The upstairs landing (from "Stealth master"):** the second-floor landing. One big single-pane window on the back wall (the front of the house) with a kitchen-style roller shade; outside, always the same three houses across the street. A balustrade runs into the hallway wall on the right, which always has the children's four school photos in a 2 × 2 grid. A striped runner rug always lies on the floor. Time of day, weather and the shade's height vary with the scene.
- **The sunroom (idea stage, not yet canonical):** on the second floor of the house, with a very high ceiling and a large window looking out over the neighborhood (rooftops and treetops), with a sill she sits on (idea #8). Design it with the person, and add it to `settings.md` once an image there is approved.

For a setting that isn't listed, build it in the same flat style with the palette, and offer to add it to `settings.md` once the person likes it.

## Dream selves: the cockatiel as other animals (or roles)

When she dreams or imagines being another animal (a bald eagle, a lion, a shark, an owl and so on) or a role (an astronaut, a chef), draw that creature or figure honestly in the series' flat style. Then graft on the cockatiel's signature features, so a viewer instantly sees that it is HER. Canonical image #1, "Tiny bird. Mighty dreams." (bald eagle), is the model.

### Her signature features, in order of importance

1. **The crest (always).** Use an exact copy of her three crest feathers, not a generic tuft: #c3c6cb, #ecece8 and #d4d6d9, swept back. Scale it to the new head, at least 70% of her own crest relative to head size, so it reads clearly. Place it by mapping her head centre (310, 645) onto the new head's centre:
   `<g transform="translate(HX HY) scale(S) translate(-310 -645)">` wrapping her three crest paths, drawn BEFORE the new head so the head covers the base. For the eagle (head at 700, 252) that was `translate(700 252) scale(0.72) translate(-310 -645)`. Mirror it with `scale(-S, S)` if the figure faces left.
2. **The white wing patch.** Echo her #f1f1ee patch on the matching body part: a white swoosh near the shoulder of each wing for a bird, a white flash on the shoulder or flank for a mammal, a pale stripe on the pectoral fin for a fish.
3. **The long grey tail.** Her two tail feathers (#7b8089, #9ba0a8), long and tapered, trailing from under the creature's own tail. For tailless figures, use a scarf, cape tails or ribbon in the same two greys.
4. **Optional extra touches, when they suit:**
   - her grey-pink beak colour (#9a8f8c) for a nose or beak tip;
   - pinkish feet or paws (#b9a7a0);
   - grey (#8a8f98) body tones blended into the creature's coat;
   - her dot eye with a white highlight;
   - a pale face mask (#f4f4f2) where the animal has a face patch.

### Rules

- Keep the creature recognisable. Its defining traits stay (an eagle's white head and yellow hooked beak, a lion's mane, a shark's fin). Use two or three of her features, not all of them, so it reads as "her, as an X", not as a strange hybrid.
- The crest is the non-negotiable tell. Add the wing patch and tail when the body allows.
- Draw in the same flat style: solid fills, no outlines, and colours from the palette or close to the animal's real colours.
- Show the dream self in a cloud bubble (asleep or daydreaming), or, when the whole picture is the fantasy, as the main subject with the real cockatiel small somewhere in the scene.
- Write the caption in the series rhythm, for example "Tiny bird. / Mighty dreams." with a subline naming the animal.

## Canonical images

These finished images define the series. Each image is titled by its large headline text. Match their look, character drawings, layout and caption treatment in new images, and never contradict them. The full record of each (story, caption, transforms, room) is in `canonical-images.md`.

| # | Headline | Setting | In short |
|---|---|---|---|
| 1 | Tiny bird. Mighty dreams. | Home office, night | Asleep on the chair back, dreaming she is a bald eagle. Also animated (9 s). |
| 2 | Tiny bird. Senior reviewer. | Home office, day | In reading glasses, leaning over the man's head to review his code. |
| 3 | Tiny bird. Total bliss. | Girl's room, day | Getting head scritches on the girl's forearm, hearts rising. Sets the girl's look. |
| 4 | Tiny bird. Big heart. | Girl's room, rainy day | Pressing her head to the sad girl's forehead on the beanbag; one big heart. Also animated (9.5 s). |
| 5 | Tiny bird. Pure dinosaur. | Any room, floor | Head-on shriek guarding her box, with a T. rex shadow and a fossil print. Also animated (9.5 s). |
| 6 | Tiny bird. Snack burglar. | Kitchen, lunchtime | In a burglar mask, tiptoeing off with the man's spaghetti noodle. Also animated (9 s). |
| 7 | Tiny bird. Chief inspector. | Home office desk, day (zoomed in) | In reading glasses, standing on the man's red-penned manuscript with a torn corner in her beak, among colourful confetti. Also animated (8 s). |
| 8 | Tiny bird. Mighty dreams. (revisited) | Home office, night | Image #1 redrawn in the established office: asleep on the office chair beside the desk and its dimmed computer, dreaming she is a bald eagle. Also animated (9 s). |
| 9 | Tiny bird. Fluff factory. | Girl's room, day (cage play top) | Molting: mid-shake on her cage's play top, sneezing ("ACHOO!") in a cloud of tiny white and grey feathers. Her normal shape, a little scruffy. Also animated (9.8 s). |
| 10 | Tiny bird. Kitchen timer. | Kitchen, breakfast (8 o'clock) | Alone on the kitchen table by her millet and her own little logo mug, she screams "WHEEEP?!" after the girl, who is already walking back in from the left with her scrambled eggs. Sets the side-view contact-call pose. Also animated (9.8 s). |
| 11 | Tiny bird. Clean freak. | Kitchen, lunchtime | Having wiped her sauce-covered beak clean on the table, she stands proud and sparkling beside the streaky mess, while the man stares at it ("Huh?") and the sister, across the table, smiles. First image with the sister and with two people at the table. Also animated (9.6 s). |
| 12 | Tiny bird. Stealth master. | Upstairs landing, day | Dressed as a ninja, she sits on the balustrade's handrail with her face pressed to the wall at its end, pretending not to see the boy, who waves at her. The children's school photos hang on the wall; the older brother's faces away. First image on the landing and with the ninja outfit. Also animated (9 s). |

## Series logo

The approved series logo (November 29, 2026; tail moved behind the perch December 6) is in `images/logo/` in the project files (`tiny-bird-logo.svg`, `.png`, `.md`) and on the canvas as "Tiny bird. Logo.". Use it as-is wherever the series needs a mark, and build the title card and other branding from it. Don't redraw it: regenerate it with `scripts/logo/final.py`, and read `tiny-bird-logo.md` for the full spec and the uses to update if it changes.

In short: "Tiny" (terracotta) over "Bird" (slate blue) and the awake bird on a forked branch perch, on a sand sign shaped like a cage.

## Series title card

The approved title card (November 29, 2026), "Tiny bird. Whole flock.", is in `images/title-card/` in the project files (SVG 2400 × 800 with outlined text, PNG 4800 × 1600 and 2400 × 800, `.md`) and on the canvas as "Tiny bird. Whole flock. (title card)". Use it as the series' web page header. Regenerate it with `scripts/titlecard/tc.py` (settings in `settings.txt`) rather than redrawing it, and read `tiny-bird-whole-flock.md` for the full spec.

In short: the logo hangs from a cord on the day wall while the family peeks up from below, all looking at the bird except the older brother, who turns away in headphones. Caption top-left: "Tiny bird. / Whole flock." If the family changes, update the subline's count.

## Promos

Promos are fun, standalone images for an occasion (a holiday, an announcement) that feature the bird and the series logo. They're part of the catalog, in a section of their own, apart from the numbered canonical images.

- **No caption in the series format:** no "Tiny bird. X Y." headline and no subline. A short greeting is fine (for example "Happy Hanukkah" in Space Grotesk 700, centred).
- **Feature the logo,** unchanged, read from `images/logo/tiny-bird-logo.svg`: standalone, or worked into the scene (for example hanging from its cord). Keep its edges from lining up with frames or other edges in the scene; give it clear space on every side.
- **Avoid clichéd holiday clutter** (props piled up for the occasion, snow that has nothing to do with it); Aaron found that tacky. Tie the picture to the occasion's real story instead, for example through a daydream in her cloud bubble, and dress her to match the dream.
- **No animation** unless the person asks.
- **Files:** `promos/<title>/` in the bundle (PNG 2160 × 2160, SVG, `.md`), scripts in `scripts/promo-<title>/`, listed in the README's "Promos" section. On the Tiny Bird canvas they go in the "Promos" row (a `title1` note "Promos" at y 4500, artboards from x 0, y 4800, 80 px apart), titled "Tiny bird. <Greeting>. (promo)". Promos don't go on the showcase canvas unless the person asks.

| Promo | In short |
|---|---|
| Tiny bird. Happy Hanukkah. (Dec 7, 2026) | Night window onto a quiet street, logo hanging inside the top-left pane, a brass menorah with all nine candles lit on the sill. She sits beside it in a bronze helmet and terracotta cape, daydreaming that she is a Maccabee with shield and raised hammer before the Temple and its lit seven-branched menorah. "Happy Hanukkah" below the sill. Made by `scripts/promo-hanukkah/scene.py`. |

## Showcase canvas

"Tiny Bird Showcase" (https://claude.ai/artifact/WPHE1v9Af1XUcwQsLEcZHc, approved November 30, 2026) is a separate Design canvas that holds only finished work, for sharing the series with others. The working canvas, "Tiny Bird", stays the place for drafts.

- Layout: the title card (4800 × 1600) runs across the top. Below it the canonical images sit in series order in a grid of pairs, three pairs per row. Each pair is the image (1080 × 1080, showing the 2160 PNG) with its animation right beside it (the MP4 with sound, the still as its poster, controls on, looping). Artboards are titled by the headline, and the animation's as "<headline> (animation, <length>)".
- Never put drafts, sketches, variant sheets, the family lineup or logo boards on it.
- When a new image and its animation become final, add them to the showcase as the next pair: upload the PNG and the MP4 with sound to the showcase canvas, add a line to `items` in `scripts/showcase/build.py` with the two new asset ids, run it and publish the new files and `canvas.json`. Then save the updated source to `showcase/` in the bundle.
- The repo also has an offline copy, `showcase.html` at its root, which opens from a local clone by double-clicking and uses the repo's own PNGs and MP4s by relative path (the `showcase/` files only work on the canvas). `scripts/showcase/local.py` writes it. When a pair is added to the showcase, also add a line to `ITEMS` in `local.py` (folder name, headline, animation length, alt text), run it from the repo and commit the new `showcase.html`.

## Ideas for future images

Scenarios the person wants to make later, drawn from the real bird's habits. They aren't made yet, so nothing here is canonical. When the person asks for the next image or for ideas, start from this list and offer these first. Once one is made and approved, move it to "Canonical images".

1. **Head perch.** She loves to sit on people's heads. She perches proudly on top of someone's head (the girl's or the man's) as if it were the best lookout in the house, while they carry on with their day. Possible touches: her feet nestled in the man's spiky hair or the girl's blonde waves, the person glancing upward, a crown-like pose.
2. **Sink sprint (best as an animation).** In the bathroom, she runs laps around the edge of the sink, fast and impatient, demanding water. When someone finally turns on the faucet and lifts her to it, she takes one tiny sip and flies off. Story beats: frantic tippy-tap laps (speeding up), the hand turning the tap and a thin stream of water, her lifted to it, one small sip (a tiny "plip" sound), a beat of stillness, then a flap and she's gone, leaving the person holding nothing next to the running tap. This needs a new setting, the bathroom (a sink, faucet, mirror and tiles in the same flat style); add it to `settings.md` once the person approves it.
3. **Love hurts.** She grooms her people by nibbling on their neck: a real sign of affection and acceptance (she's preening them like a flock mate), but it can pinch. She's on someone's shoulder (the girl's or the man's), eyes closed in loving concentration, beak busy at their neck, with a small heart or two rising from her. The person is mid-wince but trying to smile: one eye squeezed shut, shoulder hunched up toward the nibble, a tiny jagged "ouch" mark near the spot. The joke is the clash between her pure devotion and their gritted-teeth smile. Suggested headline: "Tiny bird. Love hurts." Draw the wince as funny, never as real pain or injury: no blood, no marks on the skin. It also suits a short animation: contented nibbles, a sharper nibble with a flinch, then she nuzzles back in.

4. **Forearm perch.** She likes to sit on the man's forearm while he types. Possible touches: the man at his desk in the home office, typing on as if a parrot on his arm were the most normal thing in the world, his arm a little awkward to keep her level, her watching the screen or the keys.
5. **Beak grinding (cartoon).** When she's content and drowsy, she grinds her beak: a soft, rhythmic grinding sound real cockatiels make as they settle down to rest. Make it a cartoon (animation) showing her blissful contentment: eyes half closed or happily shut, feathers a little fluffed, lower beak working side to side, with the gentle grinding sound. Setting and characters to be decided with the person.
6. **Random acts of violence.** Out of nowhere, in the middle of a calm moment, she delivers a sudden little attack: a nip, a lunge or a swipe at someone (or something) for no apparent reason, then goes straight back to looking sweet and innocent. The joke is the unprovoked surprise and her instant return to innocence. Keep it comic, never real pain or injury. Details (who, where, the caption) to be decided with the person.
7. **Clearing the table.** She tosses pencils, pens and papers off the table for no reason, one by one, a real habit of hers. The joke still needs work: decide with the person what makes it land (for example a person's reaction, her calm satisfaction as each item drops, or one last item she pointedly pushes off while looking at them). Possibly a good animation.
8. **Geese (the sunroom).** She sits on the sunroom window sill, looking out over the neighborhood. A V of geese flies past outside, honking, and she gets upset and screams back. She is always agitated by the geese: every flock sets her off. The gag isn't decided yet; work it out with the person (for example: she shrieks until they're gone, then fluffs up as if she drove them off; or one goose honks back and she takes it personally). The honking and her answering shriek suit an animation. Needs the new sunroom setting (see "Settings").
9. **Chores.** She rides on the man's shoulder while he does housework, as if supervising. To decide with the person: which chore (dishes, vacuuming, laundry or another). Dishes reads simplest (kitchen setting plus a sink; he stands in profile, so the perch shows clearly); vacuuming suits an animation (she screams back at it, like the geese); laundry allows a sock-theft gag. Open art problem: at twice life size she may crowd his head. Try her upright, tucked behind his neck with her tail down his back, or a waist-up crop; shrink her only if the person agrees. Reuse the fix for #3. Possible headline: "Tiny bird. Shift supervisor."

## How to make a new image

1. Ask at most one quick question if the scene or story is unclear (what is the cockatiel doing or dreaming, which setting, which people appear, and what is the caption). Otherwise decide and build.
2. Canvas: square 1080x1080 by default, using the Design artifact type. Add it as a new artboard on the series canvas, "Tiny Bird" (https://claude.ai/artifact/WbHpfc9RzNBEofa3NAAidd), to the right of the last image in the row, unless the person asks for a separate canvas. Title each artboard by its headline (for example "Tiny bird. Mighty dreams."). Use one `<svg>` for the artwork and HTML text for the caption, so the caption stays editable.
3. Read `drawings.md` and the matching section of `settings.md`. Paste the cockatiel group (and any people) from `drawings.md`, then build the scene around it using the palette.
4. Deliver the link to the artboard, then offer exports:
   - PNG: render the artboard's HTML at device scale factor 2 (2160x2160) with Playwright. Load the fonts locally from `npm pack @fontsource/space-grotesk @fontsource/inter` (the latin-700 and latin-400 woff2 files) with `@font-face`.
   - SVG: the same `<svg>`, a background rect, the caption as `<text text-anchor="end">` (baselines y=866, 919, 964 and 992 at x=1024), and both fonts embedded as base64 `@font-face`. Render it once to check it, then send it.
5. Name files after the image's title (its headline), in lower case with hyphens, for example `tiny-bird-mighty-dreams.png`, `.svg` and `.md`. The `.md` is a description of how the image was made, written when the image becomes canonical.
6. When the person approves an image (and later its animation), add it to the showcase canvas as well (see "Showcase canvas"). When the person approves an image, make it canonical: export the PNG (2160x2160), SVG and `.md` into the project's `images/<title>/` folder; add a full record to `canonical-images.md`, a row to the index above, and any new setting to `settings.md`; then propose this skill's update (index row, ideas list, new rules). Keep the reference files in step with the skill. Then add the new and changed files to the thread's GitHub branch (see "GitHub repo" below).

## Animations

A canonical image can be turned into a short animated clip (all twelve canonical images are animated; the list is in `animation.md`). The animation reuses the still's exact drawing, so it looks identical, just moving. In short: a square 1080 × 1080 MP4 at 30 fps, 5–10 seconds, with a silent copy and an `-animation.md` description; propose the beats in one short list first (action, payoff, reaction, caption fade-in); keep the camera still; synthesize the sound and ask the person to listen. When a person is in the scene, use the recurring "Huh?" gag: they stay busy and unaware, notice just before she finishes (a "?" and the "Huh?" sound), and then she finishes the job right in front of them. When she is alone, build the action up and then deflate it (the eagle's mighty cry comes out as a tiny "peep"). The storyboard patterns for each kind of scene (alone, intruder, affection, tender, countdown, pretending) are in `animation.md`. When the caption names a time or a count, make the animation's timing match it. General rules for every animation (from "Clean freak"; details in `animation.md`): (1) eyes tell who knows: anyone who must stay unaware has their eyes shut or lowered to their own business, and looks up only when the story says so; (2) give the notice a cause: her own sound or move sets off the "Huh?"; (3) when she's proud of a finished job: pop up, chirp with a visibly open beak, then the sparkles; (4) keep her in one piece: never stretch a neck or slide the head off the body; she reaches by tipping her whole body and moving her feet (`wipe_pose()` in `scripts/anim11/frames.py`); (5) background life (a butterfly outside the window) is welcome if it passes behind the glass and frame and is gone before the still; (6) give each person in the scene their own steady activity and sound. When a canonical image is redrawn in a new setting, reuse its animation instead of making a new one: copy its scripts, swap in the new still and keep the timeline and sound (see "Re-staging an animation" in `animation.md`). Read `animation.md` for the full method and the approved sound recipes before planning one.

The flat style described here is the series' only style.

## Conversation history

The project keeps a record of every prompt and reply in `tiny-bird-project/tiny-bird-conversation-history.md` in the project files. **Every thread** adds its own conversation when its work is final, before it opens its pull request and resolves. That includes threads with no image in them, such as README edits, repo or logo tasks, skill changes and ideas (threads like these were missed before, so don't skip them):

1. Read the whole thread in order (oldest first). Keep the person's messages verbatim and Claude's replies verbatim, trimming only internal status cards, routing notices and the full text of skill proposals (note a proposal in one italic line, for example "*[2026-12-02 20:15 UTC] Claude proposed a skill update (cockatiel-series).*"). Leave out thinking and tool calls.
2. Format it like the existing sections: a `## <Title> (<date>)` header (for example "## Image #11: <headline> (Dec 3)"), then each message as `**Aaron** · YYYY-MM-DD HH:MM UTC` or `**Claude** · YYYY-MM-DD HH:MM UTC`, a blank line and the text. Under the first prompt, list the files the thread delivered in one italic line, "_Files delivered in this thread: `a.png`, `b.svg`_".
3. Read the file again just before changing it, since other threads write to it too. Insert the section in date order, before "## Project chat", and add its header to the Contents list. If the thread's section is already there (the thread was reopened, or an earlier section was marked "in progress"), replace it rather than adding a second one.
4. Bring the "## Project chat" section at the end of the file up to date too: read the project chat (`read_project_chat`) and append every message after its last entry, in the same format, leaving out messages that only announce a new thread and status cards.
5. Save, re-read it about ten seconds later to check the write, add it to the thread's GitHub branch, and remind the person to add the updated file to the project.

Chats held outside the project (like the first one, "Tiny Bird: Images 1–6") can't be read from a thread; they need the person's Claude data export (`conversations.json`).

## GitHub repo

The canonical bundle (the contents of `tiny-bird-project/`) is also kept in a private GitHub repo, `AaronGreenhouse/tiny-bird`, on the `main` branch, with the same folder layout. Drafts and update zips stay out of it. No Git LFS: plain Git is fine while files stay small (the largest is about 1.3 MB).

Each thread works on its own branch, and its files reach `main` only through a pull request that the person merges. Never commit straight to `main`.

1. **When the thread starts work:** clone the repo shallowly (attach it with `add_repo` first if the thread doesn't have it) and create a branch from the latest `main`, named `thread/<short-slug>` after the thread's goal (for example `thread/image-11-clearing-the-table`). Push the empty branch right away so it exists on GitHub.
2. **During the thread:** keep working in the project files as usual. Nothing needs committing until the end.
3. **When the thread is about to be resolved** (its work is final and approved): first add this thread's conversation to the history file (see "Conversation history" above); every thread does this, so every thread has at least that file to commit. Then copy every new and changed bundle file into the clone at the same paths, keeping the bundle layout (`images/<title>/`, `animation/`, `scripts/<folder>/`, `canvas/`, `skill/reference/`, README, restore.sh, the conversation history). Commit to the thread's branch with a short message naming the work (for example "Add canonical image #11: Tiny bird. <Headline>."), push, and open a pull request into `main`. Title it after the work, and list the files it adds or changes in the body.
4. Send the person the pull request link in the thread, then resolve the thread. The person reviews and merges it.
5. Because the conversation history always changes, every thread ends with a pull request; never delete a thread's branch without one.

The repo is the backup and history; the project files stay the working copy, so still remind the person to add the files to the project.