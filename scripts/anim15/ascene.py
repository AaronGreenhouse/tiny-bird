# "Tiny bird. Fluffy potato." (animated): the still's own code (gen15/scene.py), executed in segments. The room,
# counter, props and bowl are drawn once; the pan's wedges, the steam, the bird and the girl are redrawn per frame
# from a parameter dict p. build(STILL) reproduces the still exactly.
import math, random, re

SRC = open('/home/claude/gen15/scene.py').read()
def cut(a, b=None):
    i = SRC.index(a); j = SRC.index(b) if b else len(SRC)
    return SRC[i:j]

NS = {'__file__': '/home/claude/gen15/scene.py'}
P0 = []
NS['P'] = P0; NS['a'] = P0.append
NS['E'] = lambda k, d: float(d)
exec(compile(SRC[:SRC.index("PX0, PY0 = E('PANX'")], 'scene-head', 'exec'), NS)     # wall, clock, counter, board, crock
exec(compile(cut("PX0, PY0 = E('PANX'", "# fried potato wedges, heaped"), 'pan', 'exec'), NS)
STATIC_A = "\n".join(NS["P"])
P1 = []; NS['a'] = P1.append
exec(compile(cut("# ---------- the bowl of potatoes", "# ---------- the bird, fluffed up"), 'bowl-back', 'exec'), NS)
STATIC_BOWL_BACK = "\n".join(P1)
P2 = []; NS['a'] = P2.append
exec(compile(cut("# front row of potatoes, in front", "# ---------- the girl, at the left"), 'bowl-front', 'exec'), NS)
STATIC_BOWL_FRONT = "\n".join(P2)
LN = NS['LN']; PX0, PY0 = NS['PX0'], NS['PY0']
WEDGES = [(-50, 0, -14), (-22, 4, 12), (8, 2, -6), (38, 0, 18), (54, 4, -20), (-38, -8, 26), (-8, -10, -24),
          (22, -9, 8), (46, -6, -4), (-20, -18, 4), (12, -20, 20), (-2, -6, 40)]
EXTRA = (-44, -20, -30)       # the one she steals: on top of the pile at the pan's left side
exec(compile(cut("# fried potato wedges, heaped", "for (dx, dy, rot) in [(-50"), 'wedge', 'exec'), NS)
wedge = NS['wedge']

STILL = dict(
    # bird
    FX=604, FY=600, S=0.72, FACE=-1,       # FACE -1: facing left (mirrored), as in the still
    PUFF=1.0, HD=44, HTILT=-6, CR=-8, TR=88, TS=1.15, LEAN=0, HR=0,
    EYE='happy', BLUSH=1.0, FRY=1.0, LAYER='in', FEET=0, TUCK=0, WIG=0,
    # pan
    EXTRA=0, STEAM=0.0,
    # girl
    GFACE=1, GT=6, GEXP='surprise', ELX=276, ELY=550, HX=412, HY=456, HA=45, Q=1.0,
)

def lerp(a, b, u): return a + (b - a) * u

# ---------- the bird ----------
REF_WING = [222, 690, 168, 740, 168, 850, 214, 902, 252, 880, 282, 800, 272, 720]
FLF_WING = [212, 700, 150, 750, 150, 860, 200, 912, 248, 890, 282, 806, 270, 726]
REF_PATCH = [206, 760, 196, 800, 206, 842, 220, 862, 236, 832, 242, 792, 236, 760]
FLF_PATCH = [194, 772, 182, 812, 192, 852, 206, 872, 224, 842, 232, 802, 226, 770]
def blob(nums, fill):
    n = nums
    return (f'<path d="M {n[0]:g} {n[1]:g} C {n[2]:g} {n[3]:g}, {n[4]:g} {n[5]:g}, {n[6]:g} {n[7]:g} '
            f'C {n[8]:g} {n[9]:g}, {n[10]:g} {n[11]:g}, {n[12]:g} {n[13]:g} Z" fill="{fill}"></path>')
def r1(x): return round(x, 1)

def bird(p):
    u = p['PUFF']; B = []; b = B.append
    still_like = (u == 1.0)
    b(f'<g transform="rotate({r1(p["LEAN"]) if p["LEAN"] else 0} 276 905)">') if p['LEAN'] else None
    # tail
    if still_like and p['TR'] == 88 and p['TS'] == 1.15:
        b('<g transform="rotate(88.0 262 874) translate(262 874) scale(1.15) translate(-262 -874)">')
    else:
        b(f'<g transform="rotate({r1(p["TR"])} 262 874) translate(262 874) scale({p["TS"]:.3f}) translate(-262 -874)">')
    b('<path d="M 232 868 L 140 1046 Q 138 1074 166 1062 L 270 880 Z" fill="#7b8089"></path>')
    b('<path d="M 250 872 L 186 1056 Q 186 1082 210 1066 L 284 880 Z" fill="#9ba0a8"></path>')
    b('</g>')
    if p['FEET']:       # legs/feet when she stands on the worktop (TUCK lifts them during a hop)
        ty = -10 * p['TUCK']
        b(f'<ellipse cx="258" cy="{902+ty:g}" rx="15" ry="8" fill="#b9a7a0"></ellipse><ellipse cx="294" cy="{902+ty:g}" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
    if still_like:
        b('<ellipse cx="262" cy="790" rx="114" ry="116" fill="#8a8f98" transform="rotate(-24 262 790)"></ellipse>')
        b('<ellipse cx="300" cy="806" rx="76" ry="96" fill="#a7abb3" transform="rotate(-24 304 806)"></ellipse>')
        b('<path d="M 212 700 C 150 750, 150 860, 200 912 C 248 890, 282 806, 270 726 Z" fill="#6e737c"></path>')
        b('<path d="M 194 772 C 182 812, 192 852, 206 872 C 224 842, 232 802, 226 770 Z" fill="#f1f1ee"></path>')
    else:
        L = lambda a_, b_: r1(lerp(a_, b_, u))
        b(f'<ellipse cx="{L(260, 262)}" cy="{L(780, 790)}" rx="{L(85, 114)}" ry="{L(120, 116)}" fill="#8a8f98" transform="rotate({L(-15, -24)} {L(260, 262)} {L(780, 790)})"></ellipse>')
        b(f'<ellipse cx="{L(292, 300)}" cy="{L(800, 806)}" rx="{L(55, 76)}" ry="{L(95, 96)}" fill="#a7abb3" transform="rotate({L(-15, -24)} {L(292, 304)} {L(800, 806)})"></ellipse>')
        b(blob([L(x, y) for x, y in zip(REF_WING, FLF_WING)], "#6e737c"))
        b(blob([L(x, y) for x, y in zip(REF_PATCH, FLF_PATCH)], "#f1f1ee"))
    # head group
    if still_like and p['HD'] == 44 and p['HTILT'] == -6 and p['HR'] == 0:
        b('<g transform="translate(6 44) rotate(-6 310 645)">')
    else:
        b(f'<g transform="translate({r1(6*u)} {r1(p["HD"])}) rotate({r1(p["HTILT"] + p["HR"])} 310 645)">')
    b(f'<g transform="rotate({r1(p["CR"]) if p["CR"] != -8 else -8} 310 645)">')
    b('<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>')
    b('<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>')
    b('<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>')
    b('</g>')
    b('<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>')
    if p['BLUSH'] == 1.0:
        b('<ellipse cx="344" cy="664" rx="15" ry="9" fill="#f2a7a0" opacity="0.7"></ellipse>')
    elif p['BLUSH'] > 0:
        b(f'<ellipse cx="344" cy="664" rx="15" ry="9" fill="#f2a7a0" opacity="{0.7*p["BLUSH"]:.2f}"></ellipse>')
    if p['EYE'] == 'happy':
        b('<path d="M 318 640 Q 330 626 342 640" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"></path>')
    elif p['EYE'] == 'half':
        b('<path d="M 320 640 Q 330 636 340 640" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round"></path>')
    else:   # awake dot eye under a raised, curved brow
        b('<circle cx="336" cy="640" r="6" fill="#2b2e35"></circle><circle cx="338" cy="637.5" r="2" fill="#ffffff"></circle>')
        b('<path d="M 320 620 Q 332 611 346 617" stroke="#c3c6cb" stroke-width="4" fill="none" stroke-linecap="round"></path>')
    b('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>')
    if p['EYE'] == 'happy':
        b('<path d="M 358 664 Q 352 662 349 655" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')
    f = p['FRY']
    if f > 0:
        if f == 1.0:
            b('<g transform="translate(384 690) rotate(72) scale(1.45)"><path d="M -34 6 Q -34 -12 -24 -14 L 36 -3 Q 40 5 34 10 Z" fill="#c9873a"></path>'
              '<path d="M -30 2 Q -29 -8 -21 -9 L 31 -1 Q 32 4 28 6 Z" fill="#f2b632"></path></g>')
        else:   # being slurped in: the hanging end shortens toward the beak
            X = lambda x: r1(-34 + (x + 34) * f)
            b(f'<g transform="translate(384 690) rotate(72) scale(1.45)"><path d="M -34 6 Q -34 -12 -24 -14 L {X(36)} -3 Q {X(40)} 5 {X(34)} 10 Z" fill="#c9873a"></path>'
              f'<path d="M -30 2 Q -29 -8 -21 -9 L {X(31)} -1 Q {X(32)} 4 {X(28)} 6 Z" fill="#f2b632"></path></g>')
        b('<path d="M 364 648 C 386 650, 394 668, 378 682 C 374 678, 370 674, 366 670 Z" fill="#9a8f8c"></path>')
    b('</g>')
    if p['LEAN']: b('</g>')
    sx = p['S'] * (1 if p['FACE'] > 0 else -1)
    wig = f' rotate({r1(p["WIG"])} 276 905)' if p['WIG'] else ''
    if sx == -0.72 and not wig:
        return f'<g transform="translate({p["FX"]:g} {p["FY"]:g}) scale(-0.72 0.72) translate(-276 -905)">' + "".join(B) + '</g>'
    return f'<g transform="translate({r1(p["FX"])} {r1(p["FY"])}) scale({sx:g} {p["S"]:g}) translate(-276 -905){wig}">' + "".join(B) + '</g>'

def beak_tip(p):
    """global position of her beak tip (bird frame 384,690), for aiming the pluck"""
    x, y = 384 - 6 + 6 * p['PUFF'], 690 + p['HD']
    def rot(x, y, ang, cx, cy):
        t = math.radians(ang); x0, y0 = x - cx, y - cy
        return cx + x0 * math.cos(t) - y0 * math.sin(t), cy + x0 * math.sin(t) + y0 * math.cos(t)
    x, y = 384, 690
    x, y = rot(x, y, p['HTILT'] + p['HR'], 310, 645); x, y = x + 6 * p['PUFF'], y + p['HD']
    if p['LEAN']: x, y = rot(x, y, p['LEAN'], 276, 905)
    sx = p['S'] * (1 if p['FACE'] > 0 else -1)
    return p['FX'] + (x - 276) * sx, p['FY'] + (y - 905) * p['S']

# ---------- the pan's wedges and steam ----------
def pan(p):
    o = []
    rf = random.Random(21)
    for (dx, dy, rot) in WEDGES:
        o.append(wedge(PX0+dx, PY0+dy, rf.uniform(30, 38), rot))
    if p['EXTRA']:
        o.append(wedge(PX0+EXTRA[0], PY0+EXTRA[1], 36, EXTRA[2]))
    st = p['STEAM']
    for (dx, ph) in [(-58, 0), (-28, 1)]:
        if st == 0:
            o.append(f'<path d="M {PX0+dx} {PY0-34} q -8 -14 0 -26 q 8 -12 0 -26" stroke="#eef1f7" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.7"></path>')
        else:
            w = 8 * math.cos(st * 2 * math.pi + ph * 2.1); up = 6 * math.sin(st * 2 * math.pi + ph)
            o.append(f'<path d="M {PX0+dx} {PY0-34+up:.1f} q {-w:.1f} -14 0 -26 q {w:.1f} -12 0 -26" stroke="#eef1f7" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.7"></path>')
    return "\n".join(o)

# ---------- the girl ----------
k = 1.3; H, R = 731 * k, 49 * k; GX, FLOOR = 196, 1190
o_ = {'top': '#4f6b5c', 'topd': '#435c4f'}
G_SVG, (hx, hy, ys, s) = LN['person']('girl', H, R, o_)
G_SVG = G_SVG.replace(LN['arm'](-2*s, ys+18*s, H, s, o_['topd'], 26*s), '')
def girl_face(svg, exp):
    if exp == 'surprise':
        svg = svg.replace('<path d="M 462 284 Q 472 278 484 283"', '<path d="M 460 276 Q 472 266 485 274"')
        svg = svg.replace('<circle cx="474" cy="302" r="4.5"', '<circle cx="474" cy="302" r="5.6"').replace('<circle cx="475" cy="304" r="2.2"', '<circle cx="475" cy="303" r="2.8"')
        svg = svg.replace('<path d="M 468 298 Q 474 295 480 298"', '<path d="M 467 295 Q 474 291 481 295"')
        svg = svg.replace('<path d="M 474 331 Q 481 337 489 330" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"/>',
                          '<ellipse cx="480" cy="330" rx="3.6" ry="4.6" fill="#a84d45"/>')
    else:   # 'hum': eyes shut, humming with a small closed smile
        svg = re.sub(r'<circle cx="474" cy="302" r="4.5"[^>]*/><circle cx="475" cy="304" r="2.2"[^>]*/><circle cx="476" cy="302.6" r="1.1"[^>]*/>', '', svg)
        svg = svg.replace('<path d="M 468 298 Q 474 295 480 298" stroke="#2b2e35" stroke-width="2"', '<path d="M 467 302 Q 474 307 481 302" stroke="#2b2e35" stroke-width="2.6"')
        svg = svg.replace('<path d="M 474 331 Q 481 337 489 330"', '<path d="M 476 331 Q 482 335 488 331"')
    return svg
G_FACES = {e: girl_face(G_SVG, e) for e in ('surprise', 'hum')}
SHX, SHY = GX - 2*s, FLOOR + ys + 18*s

HAND = ('<path d="M 4 -20 C -16 -28, -34 -38, -50 -46" stroke="#f1c7a5" stroke-width="15" fill="none" stroke-linecap="round"></path>'
        '<path d="M -50 -13 L -116 -15 M -52 -2 L -124 -1 M -52 9 L -118 12 M -50 19 L -104 23" stroke="#f1c7a5" stroke-width="11.5" fill="none" stroke-linecap="round"></path>'
        '<path d="M 14 -24 C -10 -26, -34 -22, -56 -19 C -60 -6, -60 10, -54 25 C -30 30, -8 30, 14 26 Z" fill="#f1c7a5"></path>'
        '<path d="M -2 -16 C -14 -20, -24 -26, -32 -32" stroke="#e2ae8c" stroke-width="3" fill="none" stroke-linecap="round"></path>'
        '<path d="M -60 -13 L -70 -13.5 M -62 -2 L -72 -2 M -61 9 L -71 9.5 M -58 19 L -66 20" stroke="#e2ae8c" stroke-width="2.5" fill="none" stroke-linecap="round"></path>')

def girl(p):
    svg = G_FACES[p['GEXP']]
    gt = p['GT']
    svg = svg.replace(f'<g transform="translate({hx:.1f} {hy:.1f}) scale(', f'<g transform="translate({hx:.1f} {hy:.1f}) rotate({gt if gt == 6 else r1(gt)}) scale(')
    o = [f'<g transform="translate({GX} {FLOOR})">{svg}</g>']
    ELX, ELY, HX_, HY_ = p['ELX'], p['ELY'], p['HX'], p['HY']
    o.append(f'<path d="M {SHX:.1f} {SHY:.1f} L {ELX:g} {ELY:g} L {HX_:g} {HY_:g}" stroke="#435c4f" stroke-width="{26*s:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>'
             if (ELX, ELY, HX_, HY_) == (276, 550, 412, 456) else
             f'<path d="M {SHX:.1f} {SHY:.1f} L {r1(ELX)} {r1(ELY)} L {r1(HX_)} {r1(HY_)}" stroke="#435c4f" stroke-width="{26*s:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
    ang = math.degrees(math.atan2(HY_-ELY, HX_-ELX))
    o.append(f'<g transform="translate({HX_ if HX_ == 412 else r1(HX_)} {HY_ if HY_ == 456 else r1(HY_)}) rotate({ang+p["HA"]:.1f}) scale(-0.62 0.62)">' + HAND + '</g>')
    g = "\n".join(o)
    if p['GFACE'] < 0:      # facing left (mirrored about her feet)
        g = f'<g transform="translate({2*GX} 0) scale(-1 1)">{g}</g>'
    if p['Q'] > 0:
        QX, QY = GX + hx + 30, FLOOR + hy - R - 30
        op = '' if p['Q'] >= 1 else f' opacity="{p["Q"]:.2f}"'
        sc = 1 if p['Q'] >= 1 else 0.6 + 0.4 * p['Q']
        tr = f'rotate(10 {QX:.0f} {QY:.0f})' if sc == 1 else f'rotate(10 {QX:.0f} {QY:.0f}) translate({QX:.0f} {QY:.0f}) scale({sc:.3f}) translate({-QX:.0f} {-QY:.0f})'
        g += f'\n<text x="{QX:.0f}" y="{QY:.0f}" font-family="\'Space Grotesk\', sans-serif" font-weight="700" font-size="64" fill="#262b40" transform="{tr}"{op}>?</text>'
    return g

def build(p):
    q = dict(STILL); q.update(p)
    parts = [STATIC_A, pan(q), STATIC_BOWL_BACK]
    if q['LAYER'] == 'in':
        parts += [bird(q), STATIC_BOWL_FRONT]
    else:
        parts += [STATIC_BOWL_FRONT, bird(q)]
    parts.append(girl(q))
    return "\n".join(parts)
