# Tiny bird: the series logo

**Final, approved November 29, 2026; corrected December 6, 2026 (her tail now passes behind the perch).** The series logo, for headers, title cards, avatars and anywhere the series needs a mark. It is not a canonical image: it has no caption and no story. The title card (a web page header with the whole family) is built from it.

Files: `tiny-bird-logo.svg` (910 × 748, transparent, no fonts needed because the lettering is drawn as outlines) and `tiny-bird-logo.png` (2160 × 1775, transparent). Canvas artboard: "Tiny bird. Logo." (`canvas/Logo.dc.html`), at full, 60 %, 27 % and 15 % size.

## What it shows

A sand-coloured sign shaped like a bird cage: straight sides, a shallow arched top like a cage roof, and a small hanging ring at the top of the arch. Inside, "Tiny" over "Bird" fills an invisible square on the left. The cockatiel stands to the right of the words, exactly as tall as the square, facing them. Both the letters and the bird stand on a natural wooden cage perch that runs across the bottom of the sign. Her feet grip the top of the perch, and her two long tail feathers pass BEHIND it and hang down past the bottom border.

## Design rules

- **Lettering:** Space Grotesk 700, the font of every image headline, with capital T and B. Each word is sized so its inked width equals the square's side (tracking −0.03 em). "Tiny" is about 0.53 S and "Bird" about 0.57 S in font size, where S is the side of the square. "Tiny"'s ink top meets the top of the square, and "Bird"'s baseline meets the bottom. The words are converted to outlines (HarfBuzz shaping plus fontTools), so the logo looks the same everywhere.
- **The bird:** the side-view drawing from `drawings.md`, mirrored to face left. She is awake (dot eye with a highlight), with the happy blush and beak crease. Her height from crest tip to feet equals S (scale S/440). She stands 0.08 S to the right of the square.
- **The perch:** a natural branch, 0.085 S thick, tapering to 0.06 S. It's shaped like a lazy ~: it dips where it's bolted on, runs almost level under the letters, rises a little under her feet, then dips again. Near the right end, a tapered side branch grows out of its top and curves up and to the right. Both ends are cut, showing pale wood (#e3cba0) with a growth ring (#c9a477). It has bark #7a5a44, a highlight #9a7658, the underside and streaks in #5b4636, and two small knots. At the left it's bolted through the border with a threaded rod (#9aa0a8, threads #7d838c), a washer (#c3c8cf) and a wing nut (#b0b6be) on the outside, like a real cage perch.
- **Layering:** the tail is drawn before any wood (`TAIL` from `birdparts.py`), and the rest of her (`BODY`) after the branch, so the perch covers the base of her tail while her feet sit on top of it. Until December 6, 2026 the whole bird was drawn last, so the tail lay in front of the branch; that was corrected, and every use of the logo (title card, social preview, the "Kitchen timer" mugs and its animation, the canvas boards) was re-rendered.
- **The sign:** the fill is warm sand #e8cfa8, chosen so her white head stands out (it was cream at first, and the head disappeared). The inner border is terracotta #c9673f, about 0.016 S wide, inset 0.035 S. The arch rises 0.24 S above the sides, and the ring hangs from its top.
- **Colours:** "Tiny" is terracotta #c9673f and "Bird" is slate blue #6b7fa8.

## Where the logo is used

If the logo changes, update every use: `images/logo/` (SVG, PNG, this file); the title card (`scripts/titlecard/tc.py`, both PNGs and the SVG in `images/title-card/`); the GitHub social preview (`scripts/social/`, then re-upload the PNG in the repo settings); the logo mugs in "Kitchen timer" (`scripts/gen10/logo_inner.svg`, cut from the logo SVG with its `clf` id renamed `mug-clf`, then the still and its animation); the series canvas boards `Logo`, `TitleCard` and `WhereDidYouGo`; the showcase's title card and "Kitchen timer" pair (new assets, ids in `scripts/showcase/build.py`); and any promo that embeds it.

## How it was made

`scripts/logo/`: `final.py out.svg 400` writes the logo (S = 400) as SVG elements. `logo5.py` holds `logo(X, Y, S, bg, c1, c2, line, uid, style='arch')`, which draws the whole sign with the square's top-left at (X, Y). `outline.py` turns text into Space Grotesk outlines, and `birdparts.py` holds the bird (`TAIL` and `BODY` separately, and `BIRD` = both). `shot_t.py` renders an SVG to a transparent PNG. The export uses the viewBox `10 34 910 748` for S = 400.

## How we got there

1. Three written ideas (a crest dotting the "i", the bird perched on the "b", a night badge), then rough sketches of each. All three were rejected: Aaron wanted "Tiny Bird" on two lines with capitals, filling a square, the bird beside it at the same height, and brighter, daytime colours.
2. Take two: the stacked square on four bright cards (cream, sky, yellow, white) with a shelf. Cream with terracotta and slate (option A) was liked.
3. Take three: the shelf became a branch perch like a cage perch (from a reference photo of natural wood perches with wing-nut mounts).
4. Take four: a thicker, wavy branch with a fork, a strip of cage bars on the left, and the sand background. Sand was approved. The cage strip and the fork didn't work.
5. Take five: the fork was redrawn as a side branch that grows out of the main one, with three border treatments. The arched top with a hanging ring (option 3) was chosen and finalized.
6. December 6, 2026: Aaron noticed that her tail was drawn in front of the stick perch. It now goes behind it; nothing else changed.
