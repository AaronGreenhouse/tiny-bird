import os, math, random
P = []; a = P.append
E = lambda k, d: float(os.environ.get(k, d))

WALL = "#b9c8d6"
a('<defs><clipPath id="kDoor"><rect x="438" y="98" width="504" height="600"></rect></clipPath></defs>')
# wall, floor
a(f'<rect x="0" y="0" width="1080" height="700" fill="{WALL}"></rect>')
a('<rect x="0" y="692" width="1080" height="12" fill="#e6dfd2"></rect>')
a('<rect x="0" y="704" width="1080" height="376" fill="#b08a66"></rect>')
for y in (760,):
    a(f'<rect x="0" y="{y}" width="1080" height="3" fill="#a37e5c"></rect>')

# ---- sliding glass door to the backyard ----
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
# lawn and a low fence line
a('<rect x="438" y="540" width="504" height="160" fill="#8db86e"></rect>')
a('<rect x="438" y="520" width="504" height="22" fill="#d8cfc0"></rect>')
for x in range(446, 942, 26):
    a(f'<rect x="{x}" y="508" width="14" height="34" rx="3" fill="#e6dfd2"></rect>')
# glass glints
a('<path d="M 470 98 L 520 98 L 450 240 L 438 240 L 438 160 Z" fill="#ffffff" opacity="0.22"></path>')
a('<path d="M 740 98 L 770 98 L 700 240 L 690 240 Z" fill="#ffffff" opacity="0.18"></path>')
a('</g>')
# frames: two panels, overlapping centre stile, handle
a('<rect x="680" y="90" width="22" height="614" fill="#f4f1ea"></rect>')
a('<rect x="702" y="90" width="8" height="614" fill="#e6dfd2"></rect>')
a('<rect x="716" y="360" width="8" height="90" rx="4" fill="#a7abb3"></rect>')
a('<rect x="420" y="80" width="540" height="18" fill="#e6dfd2"></rect>')

# roller shade above the sliding door: housing, fabric pulled down a little, pull cord with a ring
a('<rect x="438" y="96" width="504" height="58" fill="#e6dfd2"></rect>')
a('<rect x="438" y="148" width="504" height="8" fill="#d8cfc0"></rect>')
a('<rect x="404" y="60" width="572" height="38" rx="14" fill="#eef1f7"></rect>')
a('<rect x="404" y="88" width="572" height="8" rx="4" fill="#dfe3ec"></rect>')

# ---- wall clock: lunchtime ----
a('<circle cx="180" cy="200" r="66" fill="#f4f1ea"></circle>')
a('<circle cx="180" cy="200" r="66" fill="none" stroke="#c9673f" stroke-width="10"></circle>')
for i in range(12):
    ang = math.radians(i * 30)
    a(f'<circle cx="{180+50*math.sin(ang):.1f}" cy="{200-50*math.cos(ang):.1f}" r="3.2" fill="#3d4463"></circle>')
a('<path d="M 180 200 L 180 158" stroke="#262b40" stroke-width="6" stroke-linecap="round"></path>')
a('<path d="M 180 200 L 186 162" stroke="#262b40" stroke-width="4" stroke-linecap="round"></path>')
a('<circle cx="180" cy="200" r="6" fill="#262b40"></circle>')

# ---- kitchen counter along the left wall, under the clock and behind the man ----
a('<rect x="0" y="560" width="392" height="144" fill="#f4f1ea"></rect>')           # base cabinets
for x0 in (8, 136, 264):
    a(f'<rect x="{x0}" y="584" width="120" height="112" rx="4" fill="#ebe5da"></rect>')
    a(f'<rect x="{x0+52}" y="596" width="16" height="5" rx="2.5" fill="#a7abb3"></rect>')
a('<rect x="0" y="696" width="392" height="8" fill="#d8cfc0"></rect>')              # toe kick
a('<rect x="0" y="546" width="402" height="16" rx="3" fill="#6b7fa8"></rect>')      # worktop
# on the worktop: three canisters, a kettle, a pot of herbs
for (x, w, h, c) in [(14, 32, 56, "#c9a45c"), (52, 28, 46, "#b5694e"), (86, 24, 38, "#4f6b5c")]:
    a(f'<rect x="{x}" y="{546-h}" width="{w}" height="{h}" rx="5" fill="{c}"></rect>')
    a(f'<rect x="{x-2}" y="{546-h-6}" width="{w+4}" height="8" rx="3" fill="#5b4636"></rect>')
KX = -36
a(f'<path d="M {160+KX} 546 C {154+KX} 520, {162+KX} 498, {188+KX} 496 L {206+KX} 496 C {230+KX} 498, {238+KX} 520, {232+KX} 546 Z" fill="#c9673f"></path>')
a(f'<path d="M {230+KX} 512 C {246+KX} 508, {252+KX} 498, {256+KX} 488" stroke="#c9673f" stroke-width="7" fill="none" stroke-linecap="round"></path>')
a(f'<path d="M {174+KX} 492 C {180+KX} 476, {214+KX} 476, {220+KX} 492" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round"></path>')

# ---- the man, seated at the left end of the table, reading, fork paused near his mouth ----
M = []; m = M.append
# chair (kitchen chair, side view)
m('<rect x="322" y="560" width="16" height="404" rx="4" fill="#6b5240"></rect>')
m('<rect x="322" y="836" width="226" height="16" rx="4" fill="#6b5240"></rect>')
m('<rect x="526" y="852" width="14" height="112" fill="#5b4636"></rect>')
m('<rect x="330" y="852" width="14" height="112" fill="#5b4636"></rect>')
# trousers and shoes
m('<path d="M 350 798 L 498 802 C 520 804, 530 820, 528 842 L 350 842 C 340 842, 338 798, 350 798 Z" fill="#3d4463"></path>')
m('<path d="M 494 830 L 528 830 L 526 962 L 496 962 Z" fill="#3d4463"></path>')
m('<path d="M 490 958 L 544 958 C 558 958, 562 976, 550 978 L 490 978 Z" fill="#2b2e35"></path>')
# far arm (holding the tablet), drawn behind the torso
# neck, torso, collar
m('<path d="M 398 560 L 432 560 L 434 600 L 396 600 Z" fill="#d9a27c"></path>')
m('<path d="M 350 814 L 356 630 C 356 608, 370 596, 390 596 L 414 596 C 436 598, 446 612, 448 634 L 452 740 L 446 814 Z" fill="#4f6b5c"></path>')
m('<path d="M 392 592 C 402 602, 426 604, 440 594 L 438 600 C 426 610, 404 608, 392 600 Z" fill="#eef1f7"></path>')
HT = E('HT', '9')
m(f'<g transform="translate(428 524) rotate({HT} -10 40)">')
m('''<circle cx="0" cy="0" r="54" fill="#d9a27c"></circle>
<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="#d9a27c"></path>
<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#b9805c" stroke-width="2.5" fill="none" stroke-linecap="round"></path>
<path d="M 46 -24 C 40 -56, -10 -68, -42 -48 C -62 -32, -62 14, -50 36 C -44 46, -30 46, -24 36 C -20 20, -18 6, -14 -8 C -6 -22, 18 -26, 46 -24 Z" fill="#3a2a22"></path>
<path d="M -40 -44 Q -49 -60 -43 -69 Q -33 -63 -24 -58 Q -24 -74 -12 -81 Q -5 -71 -2 -62 Q 8 -76 22 -77 Q 21 -67 20 -58 Q 34 -64 44 -61 Q 43 -51 40 -44 Q 48 -40 50 -38 Q 46 -32 40 -30 Z" fill="#3a2a22"></path>
<path d="M -54 -24 Q -66 -29 -70 -23 Q -65 -13 -60 -6 Q -69 4 -66 11 Q -58 14 -54 16 Z" fill="#3a2a22"></path>
<ellipse cx="0" cy="6" rx="9" ry="13" fill="#c98f6a"></ellipse>
<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#a86f50" stroke-width="2" fill="none" stroke-linecap="round"></path>
<path d="M 30 -16 Q 40 -23 51 -19" stroke="#3a2a22" stroke-width="3.5" fill="none" stroke-linecap="round"></path>
<path d="M 37 0 Q 42 3 47 0" stroke="#2b2e35" stroke-width="3" fill="none" stroke-linecap="round"></path>
<path d="M 42 31 Q 47 33 51 31" stroke="#a86f50" stroke-width="3" fill="none" stroke-linecap="round"></path>''')
m('</g>')
# near arm: upper arm down, forearm up, fork paused (empty) halfway to his mouth
m('<path d="M 398 618 L 410 720 L 516 668" stroke="#435c4f" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
m('<g transform="translate(26 38) rotate(-14 494 628)">')
m('<rect x="491" y="560" width="6" height="74" rx="3" fill="#a7abb3"></rect>')
m('<path d="M 484 540 L 484 566 C 484 572, 504 572, 504 566 L 504 540 L 500 540 L 500 560 L 496 560 L 496 538 L 492 538 L 492 560 L 488 560 L 488 540 Z" fill="#a7abb3"></path>')
m('</g>')
m('<ellipse cx="520" cy="666" rx="15" ry="13" fill="#d9a27c"></ellipse>')
MX = E('MX', '-150')
a(f'<g transform="translate({MX} 0)">' + "\n".join(M) + '</g>')

# ---- kitchen table (extends off the right edge) ----
TL = 360
a(f'<path d="M {TL+10} 680 L 1080 680 L 1080 770 L {TL} 770 Z" fill="#c4935f"></path>')
a(f'<rect x="{TL}" y="770" width="{1080-TL}" height="30" fill="#9a6a44"></rect>')
a(f'<rect x="{TL+60}" y="800" width="26" height="214" fill="#8a5f3e"></rect>')
# ---- tablet standing on the table on its own folding stand, leaning back, behind the plate ----
T = []
# folding triangle stand behind the tablet (tablet leans back toward him)
T.append('<path d="M 624 ST L 672 SB L 612 SB Z" fill="#3d4463"></path>')
# tablet in the far hand, tilted toward his face
T.append('<g transform="translate(54 TY) rotate(14 541 704)">')
T.append('<rect x="508" y="604" width="66" height="94" rx="7" fill="#2b2e35"></rect>')
T.append('<rect x="514" y="610" width="54" height="82" rx="3" fill="#c9d1ea"></rect>')
for i, w in enumerate([40, 30, 36, 24, 38, 28]):
    T.append(f'<rect x="519" y="{618+i*11}" width="{w}" height="4" rx="2" fill="#6b7fa8"></rect>')
T.append('</g>')
TY = E('TY', '10')
a(f'<g transform="translate({MX} 0)">' + "\n".join(T).replace("TY", f"{TY:.0f}").replace("SB", f"{684+TY+14:.0f}").replace("ST", f"{628+TY+14:.0f}") + '</g>')
# placemat, plate of spaghetti, glass of water
PX, PY = E('PX', '540'), 726
PS = E('PS', '0.8')
a(f'<g transform="translate({PX} {PY}) scale({PS}) translate({-PX} {-PY})">')
# plate with visible thickness: a darker side band, a raised rim, a slightly lower well
a(f'<ellipse cx="{PX}" cy="{PY+9}" rx="96" ry="22" fill="#b9ab97"></ellipse>')
a(f'<path d="M {PX-112} {PY-2} L {PX-112} {PY+5} A 112 31 0 0 0 {PX+112} {PY+5} L {PX+112} {PY-2} Z" fill="#d8cfc0"></path>')
a(f'<ellipse cx="{PX}" cy="{PY-2}" rx="112" ry="31" fill="#fbfaf6"></ellipse>')
a(f'<ellipse cx="{PX}" cy="{PY}" rx="80" ry="20" fill="#ece6da"></ellipse>')
a(f'<ellipse cx="{PX}" cy="{PY+1}" rx="74" ry="17" fill="#f4f0e8"></ellipse>')
# spaghetti: a low mound of tangled noodles, sauce spooned over the middle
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
# noodle ends spilling over the edge of the mound
for (x1, y1, x2, y2) in [(-70, 0, -88, 10), (-50, 6, -60, 16), (60, 2, 82, 8)]:
    a(f'<path d="M {PX+x1} {PY+y1} Q {PX+(x1+x2)/2} {PY+y1+10}, {PX+x2} {PY+y2}" stroke="#ecd081" stroke-width="3.2" fill="none" stroke-linecap="round"></path>')
# sauce: an irregular, lumpy splash over the top of the noodles
a(f'<path d="M {PX-42} {PY-38} C {PX-44} {PY-50}, {PX-26} {PY-58}, {PX-10} {PY-54} C {PX+2} {PY-62}, {PX+24} {PY-58}, {PX+30} {PY-48} C {PX+44} {PY-46}, {PX+42} {PY-34}, {PX+32} {PY-32} C {PX+30} {PY-24}, {PX+20} {PY-22}, {PX+14} {PY-28} C {PX+6} {PY-22}, {PX-6} {PY-24}, {PX-10} {PY-30} C {PX-18} {PY-24}, {PX-30} {PY-26}, {PX-30} {PY-32} C {PX-40} {PY-30}, {PX-46} {PY-34}, {PX-42} {PY-38} Z" fill="#c9473a"></path>')
for (dx, dy, r) in [(-20, -44, 4), (4, -48, 5), (20, -42, 3.5), (-6, -36, 3)]:
    a(f'<circle cx="{PX+dx}" cy="{PY+dy}" r="{r}" fill="#a8362c"></circle>')
# a few noodle strands crossing over the sauce, and grated cheese
for (x0, y0, x1, y1) in [(-36, -40, 6, -46), (-4, -32, 30, -40)]:
    a(f'<path d="M {PX+x0} {PY+y0} Q {PX+(x0+x1)/2} {PY+y0-8}, {PX+x1} {PY+y1}" stroke="#f3da92" stroke-width="3" fill="none" stroke-linecap="round"></path>')
for (dx, dy) in [(-12, -50), (10, -54), (-28, -44), (24, -46), (0, -42), (-18, -36)]:
    a(f'<rect x="{PX+dx}" y="{PY+dy}" width="4" height="2.4" fill="#fff8e6"></rect>')
a(f'<ellipse cx="{PX+2}" cy="{PY-58}" rx="9" ry="4.5" fill="#6f9a6a" transform="rotate(-20 {PX+2} {PY-58})"></ellipse>')
a('</g>')
GX = E('GX', '632')
a(f'<path d="M {GX-22} 612 L {GX+22} 612 L {GX+18} 688 L {GX-18} 688 Z" fill="#d3e3f0"></path>')
a(f'<path d="M {GX-20} 636 L {GX+20} 636 L {GX+18} 688 L {GX-18} 688 Z" fill="#c6dbea"></path>')
a(f'<ellipse cx="{GX}" cy="688" rx="18" ry="4" fill="#b7cde0"></ellipse>')

# ---- vase of flowers at the far end of the table ----
VX = E('VX', '985')
for (x2, y2, c) in [(-34, 548, "#f2b632"), (-8, 520, "#e0525a"), (20, 540, "#eef1f7"), (40, 566, "#f2b632"), (-44, 584, "#f2a7a0"), (8, 572, "#8c6b8f")]:
    a(f'<path d="M {VX} 640 Q {VX+x2*0.4:.0f} {(640+y2)/2:.0f}, {VX+x2} {y2}" stroke="#4f6b5c" stroke-width="4" fill="none"></path>')
for (dx, dy) in [(-22, 600), (24, 604), (-4, 590)]:
    a(f'<ellipse cx="{VX+dx}" cy="{dy}" rx="12" ry="6" fill="#6f9a6a" transform="rotate({-30 if dx<0 else 30} {VX+dx} {dy})"></ellipse>')
def flower(x, y, c, r=13):
    out = []
    for t in range(5):
        ang = math.radians(t * 72 - 90)
        out.append(f'<circle cx="{x+r*0.8*math.cos(ang):.1f}" cy="{y+r*0.8*math.sin(ang):.1f}" r="{r*0.62:.1f}" fill="{c}"></circle>')
    out.append(f'<circle cx="{x}" cy="{y}" r="{r*0.45:.1f}" fill="#f2b632" ></circle>' if c != "#f2b632" else f'<circle cx="{x}" cy="{y}" r="{r*0.45:.1f}" fill="#c9673f"></circle>')
    return "".join(out)
for (x2, y2, c) in [(-34, 548, "#f2b632"), (-8, 520, "#e0525a"), (20, 540, "#eef1f7"), (40, 566, "#f2b632"), (-44, 584, "#f2a7a0"), (8, 572, "#8c6b8f")]:
    a(flower(VX+x2, y2, c))
a(f'<path d="M {VX-26} 632 C {VX-34} 660, {VX-38} 700, {VX-24} 724 L {VX+24} 724 C {VX+38} 700, {VX+34} 660, {VX+26} 632 Z" fill="#6b7fa8"></path>')
a(f'<rect x="{VX-28}" y="628" width="56" height="10" rx="4" fill="#5a6c94"></rect>')
a(f'<path d="M {VX-30} 676 L {VX+30} 676" stroke="#eef1f7" stroke-width="4" opacity="0.7"></path>')

# tomato-sauce footprints from the plate to her feet (two toes forward, one back)
for i, x in enumerate(range(int(PX+104*PS), int(min(E('BX', '820')+20, E('FPX', '5000'))), 30)):
    y = 749 + (5 if i % 2 else 0)
    for dx, dy in ((10, -5), (11, 4), (-7, 0)):
        a(f'<path d="M {x} {y} L {x+dx} {y+dy}" stroke="#c9473a" stroke-width="3.2" stroke-linecap="round" opacity="0.85"></path>')

# ---- the bird: tiptoeing away to the right with a noodle, wearing a burglar's mask ----
def rot(p, ang, cx, cy):
    t = math.radians(ang); x, y = p[0]-cx, p[1]-cy
    return (cx + x*math.cos(t) - y*math.sin(t), cy + x*math.sin(t) + y*math.cos(t))
BXf, BYf, S = E('BX', '820'), E('BY', '742'), 0.5
L = E('L', '34'); H = E('H', '-26'); LIFT = E('LIFT', '50')
TX, TY = BXf - 276*S, BYf - 905*S
G = lambda p: (TX + p[0]*S, TY + p[1]*S)
def head_pt(p):  # head frame -> global
    q = rot(p, H, 310, 645); q = rot(q, L, 276, 905); q = (q[0], q[1]-LIFT); return G(q)
B = []; b = B.append
# legs/feet in the un-rotated frame: one planted, one lifted mid-tiptoe
FL = E('FL', '60')
if E('STEP', '0') < 0.5:
    b(f'<path d="M {300+FL} 830 L {318+FL} 900" stroke="#b9a7a0" stroke-width="12" stroke-linecap="round"></path>')
    b(f'<ellipse cx="{328+FL}" cy="903" rx="20" ry="7" fill="#b9a7a0"></ellipse>')
    b(f'<path d="M {276+FL} 830 L {236+FL} 878" stroke="#b9a7a0" stroke-width="12" stroke-linecap="round"></path>')
    b(f'<path d="M {238+FL} 878 L {216+FL} 888 M {238+FL} 878 L {226+FL} 894 M {238+FL} 878 L {242+FL} 894" stroke="#b9a7a0" stroke-width="8" stroke-linecap="round"></path>')
else:
    b(f'<path d="M {276+FL} 830 L {262+FL} 900" stroke="#b9a7a0" stroke-width="12" stroke-linecap="round"></path>')
    b(f'<ellipse cx="{272+FL}" cy="903" rx="20" ry="7" fill="#b9a7a0"></ellipse>')
    b(f'<path d="M {300+FL} 830 L {340+FL} 874" stroke="#b9a7a0" stroke-width="12" stroke-linecap="round"></path>')
    b(f'<path d="M {340+FL} 874 L {362+FL} 880 M {340+FL} 874 L {356+FL} 890 M {340+FL} 874 L {334+FL} 890" stroke="#b9a7a0" stroke-width="8" stroke-linecap="round"></path>')
b(f'<g transform="translate(0 -{LIFT}) rotate({L} 276 905)">')
b('''<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>
<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"></ellipse>
<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>
<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>''')
b(f'<g transform="rotate({H} 310 645)">')
b('''<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>
<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>''')
# burglar mask: band with ties fluttering behind the head
b('<path d="M 262 632 C 236 618, 214 624, 200 616 C 210 634, 232 640, 254 644 Z" fill="#2b2e35"></path>')
b('<path d="M 262 646 C 238 650, 220 664, 204 664 C 216 674, 240 666, 258 656 Z" fill="#2b2e35"></path>')
b('<path d="M 258 628 C 290 616, 340 614, 368 626 C 372 640, 366 654, 352 658 C 330 662, 290 662, 262 656 C 252 648, 252 636, 258 628 Z" fill="#2b2e35"></path>')
b('<circle cx="334" cy="640" r="12" fill="#f4f4f2"></circle>')
b('<circle cx="336" cy="640" r="6.5" fill="#2b2e35"></circle><circle cx="338.5" cy="637.5" r="2.2" fill="#ffffff"></circle>')
b('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>')
b('</g></g>')
a(f'<g transform="translate({TX:.1f} {TY:.1f}) scale({S})">' + "\n".join(B) + '</g>')

# noodle from her beak back to the plate, sagging onto the table
bk = head_pt((378, 676))
NT = E('NT', '0')
end0 = (PX+66*PS, PY-8*PS)
end = (end0[0] + (bk[0]-end0[0])*NT, end0[1] + (bk[1]+6-end0[1])*NT)
mid = ((bk[0]+end[0])/2, max(bk[1], end[1]) + 26*(1-NT) + 4)
def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u**3*p0[k] + 3*u*u*t*p1[k] + 3*u*t*t*p2[k] + t**3*p3[k] for k in (0, 1))
k = 1 - NT
seg1 = (bk, (bk[0]-20*k, bk[1]+40*k), (mid[0]+40*k, mid[1]), mid)
seg2 = (mid, (mid[0]-40*k, mid[1]), (end[0]+20*k, end[1]+6*k), end)
if NT < 0.97:
    a(f'<path d="M {bk[0]:.1f} {bk[1]:.1f} C {seg1[1][0]:.1f} {seg1[1][1]:.1f}, {seg1[2][0]:.1f} {seg1[2][1]:.1f}, {mid[0]:.1f} {mid[1]:.1f} C {seg2[1][0]:.1f} {seg2[1][1]:.1f}, {seg2[2][0]:.1f} {seg2[2][1]:.1f}, {end[0]:.1f} {end[1]:.1f}" stroke="#f0d58a" stroke-width="5" fill="none" stroke-linecap="round"></path>')
    for (seg, t, rx, ry, dy) in [(seg1, 0.08, 3.6, 2.6, 1), (seg1, 0.14, 2.2, 2.0, -1), (seg1, 0.46, 3.0, 2.2, 1.5), (seg1, 0.86, 2.0, 1.8, -1),
                                 (seg2, 0.22, 4.2, 2.4, 1), (seg2, 0.3, 2.2, 1.8, -1.5), (seg2, 0.64, 3.2, 2.2, 1), (seg2, 0.86, 3.8, 2.6, 0.5), (seg2, 0.93, 2.4, 2.0, -1)]:
        x, y = bez(*seg, t)
        a(f'<ellipse cx="{x:.1f}" cy="{y+dy:.1f}" rx="{rx}" ry="{ry}" fill="#c9473a"></ellipse>')
a(f'<circle cx="{bk[0]-4:.1f}" cy="{bk[1]+8:.1f}" r="3" fill="#c9473a"></circle>')
DR = E('DRIP', '0')
if DR > 0:
    a(f'<ellipse cx="{DR:.1f}" cy="{E("DRY", "760"):.1f}" rx="5" ry="2.4" fill="#c9473a" opacity="0.85"></ellipse>')



QM = E('QM', '0')
if QM > 0:
    a(f'<text x="300" y="430" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="64" fill="#262b40" opacity="{QM:.2f}" transform="rotate(8 300 410)">?</text>')
