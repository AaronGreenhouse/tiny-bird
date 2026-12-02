# Tiny bird. Whole flock. (title card)

**Final, approved November 29, 2026.** The series title card: a wide web page header built on the series logo, showing all seven characters. It isn't a canonical image (it's 3:1, not square, and its caption sits top-left), but it follows the series style.

Files: `tiny-bird-whole-flock.svg` (2400 × 800; every word, the logo's included, is drawn as outlines, so no fonts are needed), `tiny-bird-whole-flock.png` (4800 × 1600, for sharp screens) and `tiny-bird-whole-flock-2400.png` (2400 × 800). Canvas artboard: "Tiny bird. Whole flock. (title card)" (`canvas/TitleCard.dc.html`).

## What it shows

- **The logo** hangs in the centre from a terracotta-brown cord (#9a5940) running to the top edge. It's the final series logo at 0.84 of its S = 400 size (764 × 628).
- **The family** peeks up from below the bottom edge. They're drawn from the lineup at 1.45 × the series scale, with the floor 770 px below the card, so we see them from the chest up, to scale with each other. Five of them face the sign and the bird:
  - Left (facing right): the man, then the mother, nearest the sign.
  - Right (mirrored, facing left): the girl (her owner) nearest the sign, then the sister, then the boy at the far right. The boy is on tiptoe (lifted 30 px), though the crop hides his feet.
- **The older brother** stands at the far left, the only one turned away from her, wearing dark headphones with slate-blue ear cups. He ignores the bird, as his character rule says.
- **The wall** is the light day wall #dfe6ee, with two soft, paler sun shafts (#e8eef4) at the edges.
- **Caption,** top-left: "Tiny bird. / Whole flock." in Space Grotesk 700, 84 px, #3d4463, and the subline "Six people, one cockatiel. Guess who's in charge." in Inter 400, 30 px, #4a5068. It fits the series headline form, because to a cockatiel her family is her flock.

## How it was made

`scripts/titlecard/tc.py` (after `restore.sh`) imports `logo()` from `scripts/logo/logo5.py` and `person()` from `scripts/lineup/scene.py`, and outlines the caption with HarfBuzz and fontTools. Run it with the settings in `scripts/titlecard/settings.txt`:

```
PS=1.45 FY=1570 EX=150 MX=410 WX=665 GX=1815 SX=2055 BX=2285 python3 titlecard/tc.py
```

It writes `card.svg`, the inner elements of the 2400 × 800 SVG. `PS` is the people scale, `FY` the off-card floor line, `*X` each person's x position, `TIP` the boy's tiptoe lift, `LS` and `LY` the logo's scale and top, and `HX` and `HY` the caption position.

## How we got there

There were three written ideas: the family lined up beside the logo, peeking up around the sign, or walking across a yard. Aaron chose "peeking", with the headline. The first sketch had five people. The work was paused while the older brother was added to the family, then resumed with him turned away in headphones, and the subline changed from "Five people" to "Six people". Approved as drawn.
