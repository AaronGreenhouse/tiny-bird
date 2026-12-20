"""Write showcase.html at the repo root: a standalone copy of the Tiny Bird
Showcase canvas that opens from a local clone by double-clicking, with no
server or build step. It points at the repo's own files by relative path.

Run from anywhere:  python3 scripts/showcase/local.py
To add a new finished image, add a line to ITEMS (series order) and run it.
"""
import html, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'showcase.html')

# (folder/slug, headline, animation length, alt text after "The cockatiel ")
ITEMS = [
    ("mighty-dreams", "Mighty dreams.", "9 s", "asleep on the chair back, dreaming she is a bald eagle"),
    ("senior-reviewer", "Senior reviewer.", "9 s", "in reading glasses, reviewing the man's code"),
    ("total-bliss", "Total bliss.", "9 s", "getting head scritches on the girl's forearm"),
    ("big-heart", "Big heart.", "9.5 s", "comforting the sad girl on a rainy day"),
    ("pure-dinosaur", "Pure dinosaur.", "9.5 s", "shrieking to guard her box, a T. rex shadow behind her"),
    ("snack-burglar", "Snack burglar.", "9 s", "in a burglar mask, stealing the man's spaghetti noodle"),
    ("chief-inspector", "Chief inspector.", "8 s", "inspecting the man's manuscript, a torn corner in her beak"),
    ("mighty-dreams-revisited", "Mighty dreams. (revisited)", "9 s", "asleep on the office chair, dreaming she is a bald eagle"),
    ("fluff-factory", "Fluff factory.", "9.8 s", "molting, sneezing in a cloud of tiny feathers"),
    ("kitchen-timer", "Kitchen timer.", "9.8 s", "shrieking for the girl after four seconds alone at breakfast"),
    ("clean-freak", "Clean freak.", "9.6 s", "spotless and proud after wiping her saucy beak all over the kitchen table"),
    ("stealth-master", "Stealth master.", "9 s", "dressed as a ninja, face pressed to the wall, pretending not to see the boy waving at her"),
    ("living-hat", "Living hat.", "9.2 s", "in a nightcap, fluffed up and fast asleep on top of the girl's head while she reads on her beanbag"),
    ("crumb-detective", "Crumb detective.", "9.5 s", "in a deerstalker under the kitchen table, holding a magnifying glass over the crumb she is about to eat, while the man's and the girl's legs show at lunch"),
    ("fluffy-potato", "Fluffy potato.", "9.6 s", "fluffed up like a potato in a bowl of potatoes on the kitchen counter, a stolen fried potato wedge hanging from her beak, as the girl reaches in and freezes"),
    ("flock-leader", "Flock leader.", "9.5 s", "pecking happily in a plant-stand pot of wood chips, eyes closed, daydreaming that she leads her flock across a sunny lawn: the family, as cockatiels with their own human heads, and she in a little gold crown"),
]

# Promos, shown in their own section below the grid: (folder/slug, title after "Tiny bird. ", alt text after "The cockatiel ")
PROMOS = [
    ("happy-hanukkah", "Happy Hanukkah.", "sits on a night window sill beside a brass menorah with all nine candles lit, in a bronze helmet and cape, daydreaming that she is a Maccabee before the Temple; the Tiny Bird logo hangs in the window"),
    ("happy-new-year", "Happy New Year.", "stands on the party table at midnight in a party hat, blowing a party horn, while the family in party hats cheers and raises glasses around her (the older brother, in headphones, faces away); fireworks burst in the window and the Tiny Bird logo hangs from a cord"),
]

TITLE_CARD = "images/title-card/tiny-bird-whole-flock.png"
TITLE_ALT = ("Tiny bird. Whole flock. The series title card: the Tiny Bird logo with the "
             "cockatiel on her branch perch, and all six family members peeking up at her.")

CSS = """
@font-face{font-family:"Space Grotesk";font-weight:700;src:url("fonts/sg700.woff2") format("woff2")}
@font-face{font-family:"Inter";font-weight:400;src:url("fonts/inter400.woff2") format("woff2")}
*{box-sizing:border-box}
html{background:#1d2133}
body{margin:0;padding:40px;color:#e9e4d8;font:400 15px/1.4 Inter,system-ui,sans-serif}
main{max-width:2000px;margin:0 auto;background:#262b40;padding:24px;border-radius:6px}
.title img{display:block;width:100%;height:auto}
.grid,.promos{display:grid;grid-template-columns:repeat(4,1fr);gap:28px 28px;margin-top:28px}
.promos{margin-top:16px}
figure{margin:0}
.thumb{display:block}
.thumb img{display:block;width:100%;aspect-ratio:1/1;height:auto;background:#262b40;transition:opacity .15s}
.thumb:hover img{opacity:.85}
.links{margin-top:6px;font-size:14px}
.links a{margin-right:16px;white-space:nowrap}
figcaption{margin-top:8px;font:700 17px/1.3 "Space Grotesk",system-ui,sans-serif;color:#f2b632}
figcaption span{font:400 13px Inter,system-ui,sans-serif;color:#a9acbd;margin-left:6px}
footer{max-width:2000px;margin:16px auto 0;color:#8a8ea3;font-size:13px}
a{color:#f2b632}a:hover{color:#ffd27a}
h2{margin:44px 0 0;font:700 28px/1.2 "Space Grotesk",system-ui,sans-serif;color:#eef1f7}
@media (max-width:1400px){.grid,.promos{grid-template-columns:repeat(3,1fr)}}
@media (max-width:1000px){.grid,.promos{grid-template-columns:repeat(2,1fr)}}
@media (max-width:560px){body{padding:12px}.grid,.promos{grid-template-columns:1fr}}
"""


def esc(s):
    return html.escape(s, quote=True)


def main():
    missing = []
    cards = []
    for slug, headline, length, desc in ITEMS:
        png = f"images/{slug}/tiny-bird-{slug}.png"
        mp4 = f"animation/tiny-bird-{slug}.mp4"
        for p in (png, mp4):
            if not os.path.exists(os.path.join(ROOT, p)):
                missing.append(p)
        title = f"Tiny bird. {headline}"
        cards.append(f"""<figure>
<a class="thumb" href="{esc(png)}"><img src="{esc(png)}" alt="{esc(title)} The cockatiel {esc(desc)}." loading="lazy"></a>
<figcaption>{esc(title)}</figcaption>
<div class="links"><a href="{esc(png)}">Full-size image</a><a href="{esc(mp4)}">Animation ({esc(length)}, with sound)</a></div>
</figure>""")
    promos = []
    for slug, title_tail, desc in PROMOS:
        png = f"promos/{slug}/tiny-bird-{slug}.png"
        if not os.path.exists(os.path.join(ROOT, png)):
            missing.append(png)
        title = f"Tiny bird. {title_tail}"
        promos.append(f"""<figure>
<a class="thumb" href="{esc(png)}"><img src="{esc(png)}" alt="{esc(title)} The cockatiel {esc(desc)}." loading="lazy"></a>
<figcaption>{esc(title)}<span>promo</span></figcaption>
<div class="links"><a href="{esc(png)}">Full-size image</a></div>
</figure>""")
    if not os.path.exists(os.path.join(ROOT, TITLE_CARD)):
        missing.append(TITLE_CARD)
    if missing:
        sys.exit("Missing files: " + ", ".join(missing))

    page = f"""<!doctype html>
<!-- Generated by scripts/showcase/local.py. Edit that script, not this file. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tiny Bird Showcase</title>
<style>{CSS}</style>
</head>
<body>
<main>
<div class="title"><img src="{TITLE_CARD}" alt="{esc(TITLE_ALT)}"></div>
<div class="grid">
{chr(10).join(cards)}
</div>
<h2>Promos</h2>
<div class="promos">
{chr(10).join(promos)}
</div>
</main>
<footer>The Tiny Bird Showcase: {len(ITEMS)} canonical images, each with links to the full-size image and its animation (with sound), and {len(PROMOS)} promo{'' if len(PROMOS) == 1 else 's'}. Click a picture to see it full size. On the web at <a href="https://aarongreenhouse.github.io/tiny-bird/">aarongreenhouse.github.io/tiny-bird</a>; the source, scripts and style guide are in the <a href="https://github.com/AaronGreenhouse/tiny-bird">GitHub repo</a>.</footer>
</body>
</html>
"""
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Wrote {OUT} ({len(ITEMS)} images, {len(PROMOS)} promos)")


if __name__ == "__main__":
    main()
