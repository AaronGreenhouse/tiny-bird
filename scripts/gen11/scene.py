# Tiny bird #11 (draft): Beak cleaning. The kitchen at lunch (from "Snack burglar"). The man sits at the
# left end of the table over his spaghetti, the sister sits on the far side of the table with a mug of tea,
# and the bird, her beak sauced from the noodle she burgled, has just wiped it clean on the table: she
# stands proud and spotless beside streaky smears of tomato sauce and crumbs. Both people notice.
import os, math, random
P = []; a = P.append
E = lambda k, d: float(os.environ.get(k, d))
D = os.path.dirname(os.path.abspath(__file__))
# people code (girlish_head, person) from the family lineup
_src = open('/home/claude/lineup/scene.py').read().split("\na(f'<rect x=\"0\" y=\"0\" width=\"{W}\"")[0]
LN = {'__file__': '/home/claude/lineup/scene.py'}; exec(_src, LN)

# ---------- the kitchen (gen6/gen10), clock just after noon ----------
WALL = "#b9c8d6"
a('<defs><clipPath id="kDoor"><rect x="438" y="98" width="504" height="600"></rect></clipPath>'
  '<clipPath id="sisClip"><rect x="0" y="0" width="1080" height="686"></rect></clipPath></defs>')
a(f'<rect x="0" y="0" width="1080" height="700" fill="{WALL}"></rect>')
a('<rect x="0" y="692" width="1080" height="12" fill="#e6dfd2"></rect>')
a('<rect x="0" y="704" width="1080" height="376" fill="#b08a66"></rect>')
a('<rect x="0" y="760" width="1080" height="3" fill="#a37e5c"></rect>')
a('<rect x="420" y="80" width="540" height="624" rx="6" fill="#f4f1ea"></rect>')
a('<g clip-path="url(#kDoor)">')
a('<rect x="438" y="98" width="504" height="600" fill="#8fc7ee"></rect>')
for (x, w) in [(480, 16), (600, 18), (760, 16), (900, 18)]:
    a(f'<rect x="{x-w//2}" y="330" width="{w}" height="300" fill="#6b5240"></rect>')
for (x, y, r, c) in [(450, 300, 86, "#5e8a5a"), (540, 240, 96, "#6f9a6a"), (650, 300, 100, "#5e8a5a"),
                     (740, 230, 90, "#7fae74"), (830, 290, 96, "#6f9a6a"), (940, 250, 88, "#5e8a5a"),
                     (500, 380, 80, "#7fae74"), (700, 400, 84, "#6f9a6a"), (880, 400, 80, "#7fae74"),
                     (600, 190, 60, "#7fae74"), (810, 200, 56, "#5e8a5a")]:
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"></circle>')
a('<rect x="438" y="540" width="504" height="160" fill="#8db86e"></rect>')
a('<rect x="438" y="520" width="504" height="22" fill="#d8cfc0"></rect>')
for x in range(446, 942, 26):
    a(f'<rect x="{x}" y="508" width="14" height="34" rx="3" fill="#e6dfd2"></rect>')
a('<path d="M 470 98 L 520 98 L 450 240 L 438 240 L 438 160 Z" fill="#ffffff" opacity="0.22"></path>')
a('<path d="M 740 98 L 770 98 L 700 240 L 690 240 Z" fill="#ffffff" opacity="0.18"></path>')
a('</g>')
a('<rect x="680" y="90" width="22" height="614" fill="#f4f1ea"></rect>')
a('<rect x="702" y="90" width="8" height="614" fill="#e6dfd2"></rect>')
a('<rect x="716" y="360" width="8" height="90" rx="4" fill="#a7abb3"></rect>')
a('<rect x="420" y="80" width="540" height="18" fill="#e6dfd2"></rect>')
a('<rect x="438" y="96" width="504" height="58" fill="#e6dfd2"></rect>')
a('<rect x="438" y="148" width="504" height="8" fill="#d8cfc0"></rect>')
a('<rect x="404" y="60" width="572" height="38" rx="14" fill="#eef1f7"></rect>')
a('<rect x="404" y="88" width="572" height="8" rx="4" fill="#dfe3ec"></rect>')
# clock: about ten past twelve (lunch, just after the burglary)
a('<circle cx="180" cy="200" r="66" fill="#f4f1ea"></circle>')
a('<circle cx="180" cy="200" r="66" fill="none" stroke="#c9673f" stroke-width="10"></circle>')
for i in range(12):
    ang = math.radians(i * 30)
    a(f'<circle cx="{180+50*math.sin(ang):.1f}" cy="{200-50*math.cos(ang):.1f}" r="3.2" fill="#3d4463"></circle>')
def hand(deg, L, w):
    t = math.radians(deg); return f'<path d="M 180 200 L {180+L*math.sin(t):.1f} {200-L*math.cos(t):.1f}" stroke="#262b40" stroke-width="{w}" stroke-linecap="round"></path>'
a(hand(5, 28, 6)); a(hand(60, 44, 4))
a('<circle cx="180" cy="200" r="6" fill="#262b40"></circle>')
# counter
a('<rect x="0" y="560" width="392" height="144" fill="#f4f1ea"></rect>')
for x0 in (8, 136, 264):
    a(f'<rect x="{x0}" y="584" width="120" height="112" rx="4" fill="#ebe5da"></rect>')
    a(f'<rect x="{x0+52}" y="596" width="16" height="5" rx="2.5" fill="#a7abb3"></rect>')
a('<rect x="0" y="696" width="392" height="8" fill="#d8cfc0"></rect>')
a('<rect x="0" y="546" width="402" height="16" rx="3" fill="#6b7fa8"></rect>')
# on the worktop this time (they change between pictures): a wooden cutting board leaning on the wall, a
# terracotta utensil crock with wooden spoons, a sage toaster and a bowl of fruit (bananas, apples, a lemon)
a('<rect x="92" y="456" width="62" height="92" rx="10" fill="#c9a45c" transform="rotate(-6 123 546)"></rect>')
a('<circle cx="116" cy="470" r="6" fill="#b9cbd8" transform="rotate(-6 123 546)"></circle>')
a('<path d="M 30 478 C 26 470, 28 460, 34 458 C 40 460, 40 470, 36 478 Z" fill="#c4935f"></path>')
a('<path d="M 32 478 L 30 520" stroke="#c4935f" stroke-width="4" stroke-linecap="round"></path>')
a('<rect x="40" y="456" width="10" height="20" rx="3" fill="#9a6a44"></rect><path d="M 45 476 L 44 520" stroke="#9a6a44" stroke-width="4" stroke-linecap="round"></path>')
a('<path d="M 54 470 C 52 462, 60 456, 64 462 L 58 520" stroke="#c4935f" stroke-width="4" fill="none" stroke-linecap="round"></path>')
a('<path d="M 20 496 L 68 496 L 64 546 L 24 546 Z" fill="#b5694e"></path><rect x="18" y="492" width="52" height="8" rx="3" fill="#9a5940"></rect>')
# toaster: rounded sage body, two slots, a lever and a dial
a('<rect x="96" y="494" width="78" height="52" rx="14" fill="#4f6b5c"></rect>')
a('<rect x="108" y="492" width="24" height="5" rx="2.5" fill="#2b2e35"></rect><rect x="140" y="492" width="24" height="5" rx="2.5" fill="#2b2e35"></rect>')
a('<rect x="172" y="508" width="8" height="12" rx="3" fill="#a7abb3"></rect><circle cx="135" cy="524" r="5" fill="#eef1f7"></circle>')
# fruit bowl
a('<path d="M 186 520 C 190 500, 214 496, 224 508 C 214 504, 198 506, 192 522 Z" fill="#f2c94c"></path>')
a('<path d="M 184 522 C 186 504, 206 496, 214 500 C 204 504, 194 512, 190 524 Z" fill="#e8b93a"></path>')
a('<circle cx="194" cy="522" r="9" fill="#c9473a"></circle><circle cx="212" cy="522" r="9" fill="#e0525a"></circle>')
a('<ellipse cx="203" cy="514" rx="9" ry="7" fill="#f2b632"></ellipse>')
a('<path d="M 178 530 L 228 530 C 226 540, 218 546, 203 546 C 188 546, 180 540, 178 530 Z" fill="#6b7fa8"></path>')


FLOWERS = E('FLOWERS', 0)
if FLOWERS:
    # ---------- vase of flowers, far right end (behind the sister's shoulder line) ----------
    VX = E('VX', 1004)
    FLW = [(-30, 556, "#f2b632"), (-6, 528, "#e0525a"), (20, 546, "#eef1f7"), (-40, 590, "#f2a7a0"), (10, 576, "#6b7fa8")]
    for (x2, y2, c) in FLW:
        a(f'<path d="M {VX} 640 Q {VX+x2*0.4:.0f} {(640+y2)/2:.0f}, {VX+x2} {y2}" stroke="#4f6b5c" stroke-width="4" fill="none"></path>')
    def flower(x, y, c, r=13):
        out = []
        for t in range(5):
            ang = math.radians(t * 72 - 90)
            out.append(f'<circle cx="{x+r*0.8*math.cos(ang):.1f}" cy="{y+r*0.8*math.sin(ang):.1f}" r="{r*0.62:.1f}" fill="{c}"></circle>')
        out.append(f'<circle cx="{x}" cy="{y}" r="{r*0.45:.1f}" fill="{"#c9673f" if c=="#f2b632" else "#f2b632"}"></circle>')
        return "".join(out)
    for (x2, y2, c) in FLW:
        a(flower(VX+x2, y2, c))
    # a squat yellow jug this time
    a(f'<path d="M {VX-22} 636 C {VX-40} 660, {VX-40} 704, {VX-26} 716 L {VX+26} 716 C {VX+40} 704, {VX+40} 660, {VX+22} 636 Z" fill="#f2b632"></path>')
    a(f'<rect x="{VX-24}" y="630" width="48" height="10" rx="4" fill="#d9a12a"></rect>')
    a(f'<path d="M {VX-34} 682 L {VX+34} 682" stroke="#fbfaf6" stroke-width="4" opacity="0.8"></path>')

# ---------- the sister, seated on the far side of the table, facing right toward the bird ----------
SX, SHY = E('SX', 562), E('SHY', 552)          # her head centre
SH = 697
svg, (shx, shy, sys_, ss) = LN['person']('sister', SH, 47, {'top': '#8c6b8f'})
cut = svg.rfind('<path d="M -3.5')                # drop her hanging arm; her arms rest on the table instead
if cut > 0: svg = svg[:cut]
OY = SHY - shy
TXs = SX - shx                                     # her frame origin (x)
HIPX = TXs                                         # her seat is under her hips, hidden by the table top
FLOOR = E('SFLOOR', 874)                           # her feet: on the floor beyond the table, so higher than the man's
# her kitchen chair (side view): back post behind her, seat hidden by the table, legs showing under the table
CB = HIPX - 96
a(f'<rect x="{CB}" y="574" width="16" height="{FLOOR-574}" rx="4" fill="#6b5240"></rect>')
a(f'<rect x="{HIPX+88}" y="780" width="13" height="{FLOOR-780}" fill="#5b4636"></rect>')
# her lower legs: knees tucked under the table edge, shins slanting back a little, white sneakers (far leg darker)
KX = HIPX + E('KNEE', 96)          # knees forward of the hips, as the man sits; shins hang straight down
for (dx, pant, shoe) in [(-12, "#6b7790", "#c9d1ea"), (0, "#7d8aa6", "#eef1f7")]:
    k = KX + dx
    fx = k
    a(f'<path d="M {k-18} 770 L {k+18} 770 L {fx+17} {FLOOR-16} L {fx-17} {FLOOR-16} Z" fill="{pant}"></path>')
    a(f'<path d="M {fx-18} {FLOOR-17} L {fx+22} {FLOOR-17} C {fx+40} {FLOOR-17}, {fx+46} {FLOOR}, {fx+34} {FLOOR} L {fx-18} {FLOOR} Z" fill="{shoe}"></path>')
SHT = E('SHT', 10)       # her head tilts down toward the bird
svg = svg.replace(f'translate({shx:.1f} {shy:.1f}) scale(', f'translate({shx:.1f} {shy:.1f}) rotate({SHT}) scale(')
a(f'<g clip-path="url(#sisClip)"><g transform="translate({TXs:.1f} {OY:.1f})">{svg}</g></g>')

# ---------- kitchen table (extends off the right edge) ----------
TL = 360
a(f'<path d="M {TL+10} 680 L 1080 680 L 1080 770 L {TL} 770 Z" fill="#c4935f"></path>')
a(f'<rect x="{TL}" y="770" width="{1080-TL}" height="30" fill="#9a6a44"></rect>')
a(f'<rect x="{TL+60}" y="800" width="26" height="214" fill="#8a5f3e"></rect>')

# ---------- the sister's arms resting on the table, sleeves over her hands, round a mug of tea ----------
shx_g = TXs + (-4 * ss); shy_g = OY + sys_ + 20 * ss
ex, ey = shx_g - 4, 700
hx_, hy_ = shx_g + E('SARM', 50), 704
a(f'<path d="M {shx_g:.1f} {shy_g:.1f} L {ex:.1f} {ey} L {hx_:.1f} {hy_}" stroke="#775a7a" stroke-width="{40*ss:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
MGX = hx_ + 30          # her mug of tea (sage green), handle toward her
a(f'<path d="M {MGX+20} 674 C {MGX+36} 674, {MGX+36} 698, {MGX+19} 698" stroke="#4f6b5c" stroke-width="6" fill="none"></path>')
a(f'<path d="M {MGX-22} 664 L {MGX+22} 664 L {MGX+20} 708 C {MGX+19} 714, {MGX-19} 714, {MGX-20} 708 Z" fill="#4f6b5c"></path>')
a(f'<ellipse cx="{MGX}" cy="664" rx="22" ry="5" fill="#435c4f"></ellipse><ellipse cx="{MGX}" cy="665" rx="18" ry="3.4" fill="#b5835a"></ellipse>')
# ribbed cuff, the sleeve pulled over her hand, hugging the mug's side
a(f'<ellipse cx="{hx_+4:.1f}" cy="{hy_-6}" rx="{20*ss:.1f}" ry="{22*ss:.1f}" fill="#7a5c7d"></ellipse>')
a(f'<path d="M {hx_+14:.1f} {hy_-22} L {hx_+14:.1f} {hy_+10}" stroke="#6a4d6d" stroke-width="2.4" stroke-linecap="round"></path>')

# ---------- the man, seated at the left end, fork paused, looking down at the mess ----------
M = []; m = M.append
m('<rect x="322" y="560" width="16" height="404" rx="4" fill="#6b5240"></rect>')
m('<rect x="322" y="836" width="226" height="16" rx="4" fill="#6b5240"></rect>')
m('<rect x="526" y="852" width="14" height="112" fill="#5b4636"></rect>')
m('<rect x="330" y="852" width="14" height="112" fill="#5b4636"></rect>')
m('<path d="M 350 798 L 498 802 C 520 804, 530 820, 528 842 L 350 842 C 340 842, 338 798, 350 798 Z" fill="#3d4463"></path>')
m('<path d="M 494 830 L 528 830 L 526 962 L 496 962 Z" fill="#3d4463"></path>')
m('<path d="M 490 958 L 544 958 C 558 958, 562 976, 550 978 L 490 978 Z" fill="#2b2e35"></path>')
m('<path d="M 398 560 L 432 560 L 434 600 L 396 600 Z" fill="#d9a27c"></path>')
m('<path d="M 350 814 L 356 630 C 356 608, 370 596, 390 596 L 414 596 C 436 598, 446 612, 448 634 L 452 740 L 446 814 Z" fill="#4f6b5c"></path>')
m('<path d="M 392 592 C 402 602, 426 604, 440 594 L 438 600 C 426 610, 404 608, 392 600 Z" fill="#eef1f7"></path>')
HT = E('HT', 20)
m(f'<g transform="translate(428 524) rotate({HT} -10 40)">')
m('''<circle cx="0" cy="0" r="54" fill="#d9a27c"></circle>
<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="#d9a27c"></path>
<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#b9805c" stroke-width="2.5" fill="none" stroke-linecap="round"></path>
<path d="M 46 -24 C 40 -56, -10 -68, -42 -48 C -62 -32, -62 14, -50 36 C -44 46, -30 46, -24 36 C -20 20, -18 6, -14 -8 C -6 -22, 18 -26, 46 -24 Z" fill="#3a2a22"></path>
<path d="M -40 -44 Q -49 -60 -43 -69 Q -33 -63 -24 -58 Q -24 -74 -12 -81 Q -5 -71 -2 -62 Q 8 -76 22 -77 Q 21 -67 20 -58 Q 34 -64 44 -61 Q 43 -51 40 -44 Q 48 -40 50 -38 Q 46 -32 40 -30 Z" fill="#3a2a22"></path>
<path d="M -54 -24 Q -66 -29 -70 -23 Q -65 -13 -60 -6 Q -69 4 -66 11 Q -58 14 -54 16 Z" fill="#3a2a22"></path>
<ellipse cx="0" cy="6" rx="9" ry="13" fill="#c98f6a"></ellipse>
<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#a86f50" stroke-width="2" fill="none" stroke-linecap="round"></path>
<path d="M 30 -22 Q 40 -31 52 -25" stroke="#3a2a22" stroke-width="3.5" fill="none" stroke-linecap="round"></path>
<circle cx="43" cy="0" r="3.8" fill="#2b2e35"></circle><circle cx="44.3" cy="-1.3" r="1.2" fill="#ffffff"></circle>
<ellipse cx="47" cy="33" rx="3.6" ry="4.4" fill="#8a4f3a"></ellipse>''')
m('</g>')
m('<path d="M 398 618 L 410 720 L 516 668" stroke="#435c4f" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
m('<g transform="translate(26 38) rotate(-14 494 628)">')
m('<rect x="491" y="560" width="6" height="74" rx="3" fill="#a7abb3"></rect>')
m('<path d="M 484 540 L 484 566 C 484 572, 504 572, 504 566 L 504 540 L 500 540 L 500 560 L 496 560 L 496 538 L 492 538 L 492 560 L 488 560 L 488 540 Z" fill="#a7abb3"></path>')
m('</g>')
m('<ellipse cx="520" cy="666" rx="15" ry="13" fill="#d9a27c"></ellipse>')
a('<g transform="translate(-150 0)">' + "\n".join(M) + '</g>')

# ---------- his spaghetti (as in #6, a little less of it) and a glass of water ----------
PX, PY, PS = E('PX', 500), 726, 0.8
GX = E('GX', 452)
a(f'<path d="M {GX-22} 612 L {GX+22} 612 L {GX+18} 688 L {GX-18} 688 Z" fill="#d3e3f0"></path>')
a(f'<path d="M {GX-20} 636 L {GX+20} 636 L {GX+18} 688 L {GX-18} 688 Z" fill="#c6dbea"></path>')
a(f'<ellipse cx="{GX}" cy="688" rx="18" ry="4" fill="#b7cde0"></ellipse>')
a(f'<g transform="translate({PX} {PY}) scale({PS}) translate({-PX} {-PY})">')
a(f'<ellipse cx="{PX}" cy="{PY+9}" rx="96" ry="22" fill="#b9ab97"></ellipse>')
a(f'<path d="M {PX-112} {PY-2} L {PX-112} {PY+5} A 112 31 0 0 0 {PX+112} {PY+5} L {PX+112} {PY-2} Z" fill="#d8cfc0"></path>')
a(f'<ellipse cx="{PX}" cy="{PY-2}" rx="112" ry="31" fill="#fbfaf6"></ellipse>')
a(f'<ellipse cx="{PX}" cy="{PY}" rx="80" ry="20" fill="#ece6da"></ellipse>')
a(f'<ellipse cx="{PX}" cy="{PY+1}" rx="74" ry="17" fill="#f4f0e8"></ellipse>')
a(f'<defs><clipPath id="kPasta"><path d="M {PX-72} {PY+2} C {PX-70} {PY-62}, {PX+64} {PY-66}, {PX+74} {PY} C {PX+30} {PY+10}, {PX-30} {PY+10}, {PX-72} {PY+2} Z"></path></clipPath></defs>')
a(f'<path d="M {PX-72} {PY+2} C {PX-70} {PY-62}, {PX+64} {PY-66}, {PX+74} {PY} C {PX+30} {PY+10}, {PX-30} {PY+10}, {PX-72} {PY+2} Z" fill="#ecd081"></path>')
a('<g clip-path="url(#kPasta)" fill="none" stroke-linecap="round">')
rp = random.Random(11)
for k in range(70):
    x0 = PX + rp.uniform(-80, 70); y0 = PY + rp.uniform(-58, 8)
    c1 = (x0 + rp.uniform(-10, 40), y0 + rp.uniform(-20, 20)); c2 = (x0 + rp.uniform(10, 60), y0 + rp.uniform(-20, 20))
    e = (x0 + rp.uniform(30, 80), y0 + rp.uniform(-12, 12))
    col = rp.choice(["#f6e2a4", "#dcbb68", "#f3da92", "#e4c574"])
    a(f'<path d="M {x0:.0f} {y0:.0f} C {c1[0]:.0f} {c1[1]:.0f}, {c2[0]:.0f} {c2[1]:.0f}, {e[0]:.0f} {e[1]:.0f}" stroke="{col}" stroke-width="3.2"></path>')
a('</g>')
for (x1, y1, x2, y2) in [(-70, 0, -88, 10), (-50, 6, -60, 16), (60, 2, 82, 8)]:
    a(f'<path d="M {PX+x1} {PY+y1} Q {PX+(x1+x2)/2} {PY+y1+10}, {PX+x2} {PY+y2}" stroke="#ecd081" stroke-width="3.2" fill="none" stroke-linecap="round"></path>')
a(f'<path d="M {PX-42} {PY-38} C {PX-44} {PY-50}, {PX-26} {PY-58}, {PX-10} {PY-54} C {PX+2} {PY-62}, {PX+24} {PY-58}, {PX+30} {PY-48} C {PX+44} {PY-46}, {PX+42} {PY-34}, {PX+32} {PY-32} C {PX+30} {PY-24}, {PX+20} {PY-22}, {PX+14} {PY-28} C {PX+6} {PY-22}, {PX-6} {PY-24}, {PX-10} {PY-30} C {PX-18} {PY-24}, {PX-30} {PY-26}, {PX-30} {PY-32} C {PX-40} {PY-30}, {PX-46} {PY-34}, {PX-42} {PY-38} Z" fill="#c9473a"></path>')
for (dx, dy, r) in [(-20, -44, 4), (4, -48, 5), (20, -42, 3.5), (-6, -36, 3)]:
    a(f'<circle cx="{PX+dx}" cy="{PY+dy}" r="{r}" fill="#a8362c"></circle>')
for (dx, dy) in [(-12, -50), (10, -54), (-28, -44), (24, -46), (0, -42), (-18, -36)]:
    a(f'<rect x="{PX+dx}" y="{PY+dy}" width="4" height="2.4" fill="#fff8e6"></rect>')
a(f'<ellipse cx="{PX+2}" cy="{PY-58}" rx="9" ry="4.5" fill="#6f9a6a" transform="rotate(-20 {PX+2} {PY-58})"></ellipse>')
a('</g>')

# ---------- the mess: streaky wipe marks of tomato sauce, side to side, plus crumbs ----------
POSE = os.environ.get('POSE', 'proud')
FX, FY, S = (E('FX', 900), E('FY', 728), 0.5) if POSE == 'proud' else (E('FX', 930), E('FY', 736), 0.5)
WX, WY = E('WX', 776), E('WY', 746)     # centre of the wiping patch, in front of her
rs = random.Random(7)
# each wipe: a curved swipe made of several thin, broken drag lines (the beak's streaks), thick and dark where
# the beak first pressed down, thinning and fading out along the swipe; swipes alternate left and right
for i, (dx, dy, L, bend, w) in enumerate([(-8, -12, 96, -6, 12), (10, -2, 104, 5, 13), (-12, 8, 90, -5, 11), (6, 18, 100, 4, 12),
                                          (-2, -22, 62, 3, 8), (20, 28, 70, -3, 9)]):
    sgn = 1 if i % 2 else -1
    x0, y0 = WX + dx + sgn * L / 2, WY + dy            # start (heavy end)
    x1, y1 = WX + dx - sgn * L / 2, WY + dy + rs.uniform(-3, 3)
    a(f'<ellipse cx="{x0:.1f}" cy="{y0:.1f}" rx="{w*0.55:.1f}" ry="{w*0.42:.1f}" fill="#b23c30" opacity="0.85"></ellipse>')
    n = 5
    for k in range(n):
        off = (k - (n-1)/2) / ((n-1)/2) * w / 2
        frac = rs.uniform(0.55, 1.0)                        # each streak gives out at its own point
        ex, ey = x0 + (x1 - x0) * frac, y0 + (y1 - y0) * frac + off * 0.4
        cx_, cy_ = (x0 + ex) / 2, (y0 + ey) / 2 + bend + off
        a(f'<path d="M {x0:.1f} {y0+off:.1f} Q {cx_:.1f} {cy_:.1f} {ex:.1f} {ey:.1f}" stroke="{rs.choice(["#c9473a", "#b23c30", "#d0584a"])}" stroke-width="{rs.uniform(1.8, 3.4):.1f}" fill="none" stroke-linecap="round" opacity="{rs.uniform(0.55, 0.9):.2f}"></path>')
# blobs of sauce where the wipes started, and crumbs: noodle bits, cheese flecks, a basil scrap
for (dx, dy, r) in [(-40, -6, 4.5), (38, 4, 5), (-34, 18, 3.5), (44, 22, 3)]:
    a(f'<ellipse cx="{WX+dx}" cy="{WY+dy}" rx="{r}" ry="{r*0.7:.1f}" fill="#a8362c"></ellipse>')
for k in range(9):
    x = WX + rs.uniform(-90, 80); y = WY + rs.uniform(-18, 26)
    a(f'<path d="M {x:.1f} {y:.1f} q 4 -4 9 {rs.uniform(-2, 2):.1f}" stroke="{rs.choice(["#ecd081", "#dcbb68", "#f3da92"])}" stroke-width="3" fill="none" stroke-linecap="round"></path>')
for k in range(10):
    x = WX + rs.uniform(-80, 80); y = WY + rs.uniform(-18, 28)
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="3.6" height="2.4" fill="#fff8e6"></rect>')
a(f'<ellipse cx="{WX-58}" cy="{WY+14}" rx="6" ry="3" fill="#6f9a6a" transform="rotate(-20 {WX-58} {WY+14})"></ellipse>')
# the old giveaway: a few tomato footprints coming from his plate
for i, x in enumerate(range(int(PX + 96*PS), int(WX - 60), 28)):
    y = 754 + (5 if i % 2 else 0)
    for dx, dy in ((10, -5), (11, 4), (-7, 0)):
        a(f'<path d="M {x} {y} L {x+dx} {y+dy}" stroke="#c9473a" stroke-width="3.2" stroke-linecap="round" opacity="0.8"></path>')

# ---------- the bird: spotless, chest out, eyes happily shut, facing the man (mirrored) ----------
def bird(lean, hr, crest=0.0):
    B = []; b = B.append
    b(f'<g transform="rotate({lean} 276 905)">')
    b('<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>')
    b('<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>')
    b('<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>')
    b('<ellipse cx="294" cy="796" rx="58" ry="98" fill="#a7abb3" transform="rotate(-15 294 796)"></ellipse>')   # chest puffed a touch
    b('<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>')
    b('<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>')
    b(f'<g transform="rotate({hr} 310 645)">')
    b(f'<g transform="rotate({crest} 310 645)">')
    b('<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>')
    b('<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>')
    b('<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>')
    b('</g>')
    b('<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>')
    b('<ellipse cx="344" cy="664" rx="15" ry="9" fill="#f2a7a0" opacity="0.7"></ellipse>')            # blush
    b('<path d="M 318 640 Q 330 626 342 640" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"></path>')  # happy shut eye
    b('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>')   # clean beak
    b('<path d="M 358 664 Q 352 662 349 655" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')  # smile crease
    # a tiny shine on the freshly wiped beak
    b('<path d="M 372 656 Q 378 657 382 662" stroke="#d9d2cf" stroke-width="3" fill="none" stroke-linecap="round"></path>')
    b('</g></g>')
    b('<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
    b('<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
    return "".join(B)

if POSE == 'proud':
    LEAN, HR = E('LEAN', 6), E('HR', -24)
    a(f'<g transform="translate({FX} {FY}) scale({-S} {S}) translate(-276 -905)">' + bird(LEAN, HR, E('CR', 0)) + '</g>')
    # two little sparkles by her beak: spotless
    def spark(x, y, r, c="#fbfaf6"):
        return f'<path d="M {x} {y-r} Q {x+r*0.18} {y-r*0.18} {x+r} {y} Q {x+r*0.18} {y+r*0.18} {x} {y+r} Q {x-r*0.18} {y+r*0.18} {x-r} {y} Q {x-r*0.18} {y-r*0.18} {x} {y-r} Z" fill="{c}"></path>'
    def W(x, y):  # bird frame -> global (mirrored)
        t = math.radians(LEAN); u = math.radians(HR)
        # head rotation then body lean
        def rot(p, ang, cx, cy):
            x0, y0 = p[0]-cx, p[1]-cy
            return (cx + x0*math.cos(ang) - y0*math.sin(ang), cy + x0*math.sin(ang) + y0*math.cos(ang))
        p = rot((x, y), u, 310, 645); p = rot(p, t, 276, 905)
        return (FX - (p[0]-276)*S, FY + (p[1]-905)*S)
    bx, by = W(392, 640)
    a(spark(round(bx-6), round(by-10), 11)); a(spark(round(bx-20), round(by+12), 6))

else:
    # mid-wipe: tipped right forward, tail up in the air, head turned down so the side of her beak presses on the
    # table; pale ghost heads either side show the side-to-side swipe (the series' shake motif). A last smudge of
    # sauce is still on her beak.
    WL, WH = E('WL', 38), E('WH', 30)                 # body lean, head turn (beak down)
    WHX, WHY = E('WHX', 0), E('WHY', 140)              # head pushed down to the table
    SWING = E('SWING', 56)                            # ghost offset, in bird units
    th = math.radians(WL)
    hcx = 276 + 34*math.cos(th) + 260*math.sin(th) + WHX
    hcy = 905 + 34*math.sin(th) - 260*math.cos(th) + WHY
    def head(extra_rot=0, dx=0, ghost=False):
        o = [f'<g transform="translate({hcx-310+dx:.1f} {hcy-645:.1f}) rotate({WH+extra_rot} 310 645)">']
        if ghost:
            o.append('<g opacity="0.32" fill="#eef1f7">')
            o.append('<g transform="rotate(-10 310 645)"><path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z"></path><path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z"></path></g>')
            o.append('<circle cx="310" cy="645" r="62"></circle><path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z"></path></g></g>')
            return "".join(o)
        o.append('<g transform="rotate(-10 310 645)">')     # crest pressed back by the effort
        o.append('<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>')
        o.append('<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>')
        o.append('<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>')
        o.append('</g>')
        o.append('<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>')
        o.append('<path d="M 318 640 Q 330 626 342 640" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"></path>')   # eye happily shut (arch): she enjoys this
        o.append('<path d="M 316 618 Q 330 610 344 616" stroke="#c3c6cb" stroke-width="4" fill="none" stroke-linecap="round"></path>')   # raised, curved brow
        o.append('<path d="M 352 668 C 366 674, 380 682, 390 688 C 380 696, 364 690, 350 680 Z" fill="#8a807c"></path>')
        o.append('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>')
        o.append('<path d="M 372 660 C 382 664, 386 672, 380 680 C 374 676, 370 668, 368 664 Z" fill="#c9473a" opacity="0.9"></path>')  # last smudge of sauce
        o.append('</g>')
        return "".join(o)
    B = []; b = B.append
    b(f'<g transform="rotate({WL} 276 905)">')
    b('<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>')
    b('<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>')
    b('<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>')
    b('<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"></ellipse>')
    b('</g>')
    # neck: from the shoulders down into the lowered head
    tx = 276 + (291-276)*math.cos(th) - (664-905)*math.sin(th); ty = 905 + (291-276)*math.sin(th) + (664-905)*math.cos(th)
    mx, my = (tx + hcx) / 2, (ty + hcy) / 2
    ang = math.degrees(math.atan2(hcy - ty, hcx - tx)); nl = math.hypot(hcx - tx, hcy - ty)
    b(f'<ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{nl/2+34:.1f}" ry="50" fill="#8a8f98" transform="rotate({ang:.1f} {mx:.1f} {my:.1f})"></ellipse>')
    b(f'<ellipse cx="{mx+4:.1f}" cy="{my+16:.1f}" rx="{nl/2+12:.1f}" ry="30" fill="#a7abb3" transform="rotate({ang:.1f} {mx:.1f} {my:.1f})"></ellipse>')
    b(f'<g transform="rotate({WL} 276 905)">')
    b('<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>')
    b('<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>')
    b('</g>')
    pass
    b('<ellipse cx="252" cy="902" rx="16" ry="8" fill="#b9a7a0"></ellipse><ellipse cx="302" cy="902" rx="16" ry="8" fill="#b9a7a0"></ellipse>')
    # ghosts of her head at the two ends of the swipe (drawn under the real head)
    b(head(-8, -SWING, True))
    b(head())
    a(f'<g transform="translate({FX} {FY}) scale({-S} {S}) translate(-276 -905)">' + "".join(B) + '</g>')
    # swish marks: nested arcs either side of her head, as in the shake motif
    gx, gy = FX - (hcx - 276) * S, FY + (hcy - 905) * S
    for side in (-1, 1):
        for r in (40, 52):
            x0 = gx + side * r
            a(f'<path d="M {x0:.1f} {gy-22:.1f} Q {x0 + side*10:.1f} {gy-4:.1f} {x0:.1f} {gy+14:.1f}" stroke="#3d4463" stroke-width="3.4" fill="none" stroke-linecap="round" opacity="0.6"></path>')
    print("head", round(gx), round(gy))

open(os.path.join(D, 'inner.svg'), 'w').write("\n".join(P))
print("ok")
