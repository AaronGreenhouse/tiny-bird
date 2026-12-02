# Tiny bird #10: Where'd you go?! The kitchen (from "Snack burglar"), early morning.
# The girl stepped away from her coffee and tablet; the bird, alone on the kitchen table, screams
# after her, and the girl is just walking back in from the left (only the front of her face in frame).
import os, math, random
P = []; a = P.append
E = lambda k, d: float(os.environ.get(k, d))
D = os.path.dirname(os.path.abspath(__file__))
FX, FY, S = E('FX', 816), E('FY', 736), E('S', 0.5)       # bird's feet and scale (she faces left)
LEAN, HR = E('LEAN', 28), E('HR', -14)
HXo, HYo = E('HXo', 10), E('HYo', 2)
exec(open(os.path.join(D, 'birdfn.py')).read())

# ---------- the kitchen: lifted from gen6/scene.py (image #6), clock reset to 8 o'clock ----------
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

# ---- wall clock: early morning, coffee time (8 o'clock) ----
a('<circle cx="180" cy="200" r="66" fill="#f4f1ea"></circle>')
a('<circle cx="180" cy="200" r="66" fill="none" stroke="#c9673f" stroke-width="10"></circle>')
for i in range(12):
    ang = math.radians(i * 30)
    a(f'<circle cx="{180+50*math.sin(ang):.1f}" cy="{200-50*math.cos(ang):.1f}" r="3.2" fill="#3d4463"></circle>')
a('<path d="M 180 200 L 154 215" stroke="#262b40" stroke-width="6" stroke-linecap="round"></path>')
a('<path d="M 180 200 L 180 156" stroke="#262b40" stroke-width="4" stroke-linecap="round"></path>')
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


# ---------- her empty chair at the left end of the table, pushed back a little ----------
CXo = E('CXo', -176)
a(f'<g transform="translate({CXo} 0)">')
a('<rect x="322" y="560" width="16" height="404" rx="4" fill="#6b5240"></rect>')
a('<rect x="322" y="836" width="226" height="16" rx="4" fill="#6b5240"></rect>')
a('<rect x="526" y="852" width="14" height="112" fill="#5b4636"></rect>')
a('<rect x="330" y="852" width="14" height="112" fill="#5b4636"></rect>')
a('</g>')

# ---------- kitchen table (extends off the right edge) ----------
TL = 360
a(f'<path d="M {TL+10} 680 L 1080 680 L 1080 770 L {TL} 770 Z" fill="#c4935f"></path>')
a(f'<rect x="{TL}" y="770" width="{1080-TL}" height="30" fill="#9a6a44"></rect>')
a(f'<rect x="{TL+60}" y="800" width="26" height="214" fill="#8a5f3e"></rect>')

# ---------- in front of the empty chair: her tablet on its stand, and her coffee mug ----------
TX = E('TX', -196)
a(f'<g transform="translate({TX} 10)">')
a('<path d="M 624 642 L 672 712 L 612 712 Z" fill="#3d4463"></path>')
a('<g transform="translate(54 0) rotate(14 541 704)"><rect x="508" y="604" width="66" height="94" rx="7" fill="#2b2e35"></rect>'
  '<rect x="514" y="610" width="54" height="82" rx="3" fill="#c9d1ea"></rect>')
for i, w in enumerate([40, 30, 36, 24, 38, 28]):
    a(f'<rect x="519" y="{618+i*11}" width="{w}" height="4" rx="2" fill="#6b7fa8"></rect>')
a('</g></g>')
# mugs: cream, with the "Tiny bird" logo printed on the side, handle on the right
LOGO = open(os.path.join(D, 'logo_inner.svg')).read()
def mug(X, Y1, W, H, drink, n):
    o = []
    o.append(f'<path d="M {X+W-3} {Y1-H+H*0.22:.1f} C {X+W+W*0.38:.1f} {Y1-H+H*0.2:.1f}, {X+W+W*0.38:.1f} {Y1-H*0.25:.1f}, {X+W-3} {Y1-H*0.22:.1f}" stroke="#ebe5da" stroke-width="{max(4, W*0.12):.1f}" fill="none"></path>')
    o.append(f'<path d="M {X} {Y1-H} L {X+W} {Y1-H} L {X+W-2} {Y1-6} C {X+W-3} {Y1}, {X+3} {Y1}, {X+2} {Y1-6} Z" fill="#f4f1ea"></path>')
    o.append(f'<ellipse cx="{X+W/2}" cy="{Y1-H}" rx="{W/2}" ry="{max(3, W*0.08):.1f}" fill="#ebe5da"></ellipse>')
    o.append(f'<ellipse cx="{X+W/2}" cy="{Y1-H+1}" rx="{W/2-4}" ry="{max(2, W*0.055):.1f}" fill="{drink}"></ellipse>')
    o.append(f'<svg x="{X+W*0.07:.1f}" y="{Y1-H+H*0.16:.1f}" width="{W*0.86:.1f}" height="{W*0.86*748/910:.1f}" viewBox="10 34 910 748">' + LOGO.replace('id="mug-', f'id="mug{n}-').replace('#mug-', f'#mug{n}-') + '</svg>')
    return "".join(o)
a(mug(E('MUGX', 480), 714, 72, 76, "#6b4a32", 1))           # the girl's coffee
a(mug(E('BCX', 584), 732, 38, 36, "#c6dbea", 2))            # the bird's own little cup (water)

# ---------- vase of flowers at the far end of the table (as in #6) ----------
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

# ---------- her breakfast: a small plate of millet sprays, in front of her on the table ----------
def millet(x0, y0, x1, y1, W, seed):
    # one spray (as in the reference photo): a golden spike, fullest near the stem end and tapering
    # to a soft tip, its surface all little round seed clusters; a thin straw stem trails off the base
    rnd = random.Random(seed); o = []
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -uy, ux
    o.append(f'<path d="M {x1:.1f} {y1:.1f} q {ux*30:.1f} {uy*30-6:.1f} {ux*56:.1f} {uy*56-14:.1f}" stroke="#c9a45c" stroke-width="2.2" fill="none" stroke-linecap="round"></path>')
    wid = lambda t: W * (min(1, 0.3 + t / 0.4 * 0.7) if t < 0.4 else 1 - 0.35 * (t - 0.4) / 0.6)
    N = 24
    up = [(x0 + ux*L*t + nx*wid(t), y0 + uy*L*t + ny*wid(t)) for t in [i/N for i in range(N+1)]]
    dn = [(x0 + ux*L*t - nx*wid(t), y0 + uy*L*t - ny*wid(t)) for t in [i/N for i in range(N+1)]]
    o.append('<path d="M ' + " L ".join(f"{x:.1f} {y:.1f}" for x, y in up + dn[::-1]) + ' Z" fill="#a8823e"></path>')
    for i in range(int(L / 6)):
        t = (i + 0.5) / int(L / 6)
        for k in (-0.78, -0.26, 0.26, 0.78):
            off = (k + rnd.uniform(-0.2, 0.2)) * wid(t)
            x, y = x0 + ux*L*t + nx*off, y0 + uy*L*t + ny*off
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(2.4, wid(t)*0.42):.1f}" fill="{rnd.choice(["#c9a45c", "#d8b878", "#c39a52", "#e0c48a"])}"></circle>')
    return "".join(o)
PLX, PLY = E('PLX', 696), E('PLY', 742)
a(f'<ellipse cx="{PLX}" cy="{PLY+5}" rx="80" ry="17" fill="#d8cfc0"></ellipse>')
a(f'<ellipse cx="{PLX}" cy="{PLY}" rx="80" ry="17" fill="#fbfaf6"></ellipse>')
a(f'<ellipse cx="{PLX}" cy="{PLY+1}" rx="60" ry="11" fill="#ece6da"></ellipse>')
for (x0, y0, x1, y1, w, sd) in [(PLX-84, PLY-2, PLX+14, PLY-20, 10, 1), (PLX-60, PLY+16, PLX+36, PLY-2, 11, 2), (PLX-30, PLY-18, PLX+52, PLY-22, 8, 3)]:
    a(millet(x0, y0, x1, y1, w, sd))

# ---------- the bird, alone on the table, screaming toward the doorway on the left ----------
BIRD, (HX, HY) = bird()
a(f'<g transform="translate({FX} {FY}) scale({-S} {S}) translate(-276 -905)">' + BIRD + '</g>')
def W(x, y): return (FX - (x - 276) * S, FY + (y - 905) * S)
bk = W(HX + 100, HY + 10)

# ---------- the girl, walking back in from the left edge: only the front of her face in frame ----------
GX, GY, GS = E('GX', -10), E('GY', 1016), E('GS', 1.0)
GIRL_HEAD = open(os.path.join(D, 'girl_head.svg')).read()
o = [f'<g transform="translate({GX} {GY}) scale({GS})">']
o.append('<g transform="rotate(10 -10 -343)"><path d="M -36.3 -343.5 L 1.8 -343.5 L -3.6 -10.9 L -27.2 -10.9 Z" fill="#323856"></path>'
         '<path d="M -30.9 -14.5 L -2.1 -14.5 C 13.6 -14.5, 17.1 0, 8.3 0 L -30.9 0 Z" fill="#ad8a46"></path></g>')            # back leg
o.append('<g transform="rotate(-14 10 -343)"><path d="M -14.5 -343.5 L 38.1 -343.5 L 21.8 -10.9 L -1.8 -10.9 Z" fill="#3d4463"></path>'
         '<g transform="rotate(14 4 -10)"><path d="M -3.6 -14.5 L 25.1 -14.5 C 40.8 -14.5, 44.3 0, 35.6 0 L -3.6 0 Z" fill="#c9a45c"></path></g></g>')  # front leg, stepping in
o.append('<path d="M -39.9 -374.3 C -43.6 -352.5, -39.9 -325.3, -29.0 -321.7 L 36.3 -325.3 L 39.9 -374.3 Z" fill="#3d4463"></path>')
o.append('<rect x="-13.6" y="-654.5" width="27.2" height="41.7" fill="#e2ae8c"></rect>')
o.append('<path d="M -38.1 -370.7 C -34.5 -416.1, -45.4 -452.4, -45.4 -580.1 C -45.4 -609.2, -30.9 -616.4, -12.7 -616.4 L 12.7 -616.4 C 30.9 -614.6, 39.9 -598.3, 41.7 -571.1 C 41.7 -534.8, 34.5 -425.1, 38.1 -370.7 Z" fill="#6b7fa8"></path>')
o.append('<path d="M -11.8 -618.3 C -2.7 -605.5, 10.0 -605.5, 15.4 -615.5" stroke="#5b6e96" stroke-width="3.6" fill="none" stroke-linecap="round"></path>')
o.append('<rect x="-39.9" y="-379.8" width="79.9" height="10.9" rx="4" fill="#c9a45c"></rect>')
o.append('<rect x="16.3" y="-381.6" width="12.7" height="14.5" rx="3" fill="none" stroke="#e9d9a8" stroke-width="2.7"></rect>')
o.append(f'<g transform="translate(7.3 -681.8) rotate({E("GHR", 4)} 0 0)"><g transform="translate(-440 -300)">' + GIRL_HEAD + '</g></g>')
# near arm: elbow at her side, forearm forward, carrying her breakfast plate of scrambled eggs
PX_, PY_ = 92, -486                 # plate centre, in her frame
o.append('<path d="M -1.8 -600 L 4 -478 L 70 -470" stroke="#5b6e96" stroke-width="23.6" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
o.append(f'<ellipse cx="{PX_}" cy="{PY_+5}" rx="66" ry="12" fill="#d8cfc0"></ellipse>')
o.append(f'<ellipse cx="{PX_}" cy="{PY_}" rx="66" ry="12" fill="#fbfaf6"></ellipse>')
o.append(f'<ellipse cx="{PX_}" cy="{PY_+1}" rx="48" ry="8" fill="#ece6da"></ellipse>')
# scrambled eggs: a low, lumpy mound of soft curds (an irregular outline, not balls), lighter folds on top
mound = [(-46, 2), (-44, -8), (-34, -14), (-24, -20), (-12, -19), (-4, -27), (8, -24), (18, -26), (28, -18), (38, -16), (46, -6), (48, 2)]
d = f"M {PX_-50} {PY_+2} " + " ".join(f"Q {PX_+x-6} {PY_+y-6} {PX_+x} {PY_+y}" for x, y in mound) + " Z"
o.append(f'<path d="{d}" fill="#f2c94c"></path>')
for pts in [[(-34, -6), (-24, -14), (-12, -10), (-20, -4)], [(-2, -20), (10, -20), (16, -12), (2, -10)], [(22, -12), (34, -10), (38, -4), (24, -4)], [(-10, -4), (4, -6), (8, -1), (-6, 0)]]:
    o.append('<path d="M ' + " Q ".join(f"{PX_+x} {PY_+y}" for x, y in pts[:1]) + "".join(f" Q {PX_+(pts[i][0]+pts[i+1][0])/2+2} {PX_ and PY_+(pts[i][1]+pts[i+1][1])/2-3} {PX_+pts[i+1][0]} {PY_+pts[i+1][1]}" for i in range(len(pts)-1)) + ' Z" fill="#f8e39a"></path>')
for (dx, dy) in [(-6, -26), (20, -20), (-28, -16)]:
    o.append(f'<path d="M {PX_+dx} {PY_+dy} l 4 -3 M {PX_+dx+3} {PY_+dy+2} l 3 -4" stroke="#6f9a6a" stroke-width="2.2" stroke-linecap="round"></path>')   # chives
o.append(f'<ellipse cx="{PX_-22}" cy="{PY_+12}" rx="12" ry="9" fill="#f1c7a5"></ellipse>')                                        # hand under the plate
o.append('</g>')
a("".join(o))

# ---------- the call: a jagged burst on the wall, pointer aimed at her beak ----------
cx, cy = E('BXc', 590), E('BYc', 420)
random.seed(10)
pts = []
for i in range(22):
    t = math.radians(i * (360/22) - 90)
    rr = 1.0 if i % 2 == 0 else 0.76
    pts.append((cx + 128 * rr * math.cos(t) * random.uniform(0.94, 1.06), cy + 72 * rr * math.sin(t) * random.uniform(0.94, 1.06)))
a('<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts) + ' Z" fill="#f2b632"></path>')
a(f'<path d="M {cx+80} {cy+20} L {cx+40} {cy+46} L {bk[0]+4:.0f} {bk[1]-12:.0f} Z" fill="#f2b632"></path>')
TXT = os.environ.get('TXT', 'WHEEEP?!')
a(f'<text x="{cx}" y="{cy+14}" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="38" fill="#262b40" transform="rotate(-5 {cx} {cy})">{TXT}</text>')
open(os.path.join(D, 'inner.svg'), 'w').write("\n".join(P))
print("ok beak", [round(v) for v in bk])
