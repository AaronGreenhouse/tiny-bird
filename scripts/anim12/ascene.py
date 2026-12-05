# Animated "Tiny bird. Stealth master.": the still's scene (gen12/scene.py) with the bird and the boy redrawn per frame.
# build(p) returns the SVG inner for one frame; build() with no settings reproduces gen12/inner.svg.
# Static part copied verbatim from gen12/scene.py:
# Dressed as a ninja, the bird sits on the top rail of the landing's balustrade, at the end where it
# runs into the wall, her face pressed to the wall, pretending not to see the boy, who stands right
# there waving at her. Needs lineup/scene.py (person(), arm(), BIRD) restored to /home/claude/lineup.
import math, os, sys, contextlib, io, importlib.util as _u
E = lambda k, d: float(os.environ.get(k, d))
FL = E('FL', 905)                       # floor line (balustrade base)
WALLX = E('WALLX', 596)                 # where the near wall's side face begins
RY = E('RY', 512)                       # top of the handrail
BS = E('BS', 0.6)                      # bird scale
BLEAN = E('BLEAN', 6)                   # bird leans into the wall (deg)
GX, GY = E('GX', 250), E('GY', 940)     # boy's feet
P = []; a = P.append
with contextlib.redirect_stdout(io.StringIO()):
    _sp = _u.spec_from_file_location('lineup_scene', '/home/claude/lineup/scene.py')
    L = _u.module_from_spec(_sp); _sp.loader.exec_module(L)

RET = 34                                # width of the wall's side face
# ---------- walls ----------
a('<rect x="0" y="0" width="1080" height="1080" fill="#a9b9c9"></rect>')          # stairwell wall (farther back)
# a big picture window spanning most of the back wall (the front of the house, second floor):
# sky, treetops and the upper floors and roofs of the houses across the street
WX0, WY0, WX1, WY1 = 26, 70, 570, 468
a(f'<defs><clipPath id="sWin"><rect x="{WX0+14}" y="{WY0+14}" width="{WX1-WX0-28}" height="{WY1-WY0-28}"></rect></clipPath></defs>')
a(f'<rect x="{WX0}" y="{WY0}" width="{WX1-WX0}" height="{WY1-WY0}" rx="6" fill="#f4f1ea"></rect>')
a('<g clip-path="url(#sWin)">')
a(f'<rect x="{WX0}" y="{WY0}" width="{WX1-WX0}" height="{WY1-WY0}" fill="#8fc7ee"></rect>')
a('<circle cx="104" cy="214" r="24" fill="#fff3c4"></circle>')
a('<ellipse cx="470" cy="216" rx="40" ry="12" fill="#ffffff" opacity="0.85"></ellipse><ellipse cx="490" cy="206" rx="22" ry="11" fill="#ffffff" opacity="0.85"></ellipse>')
# far treetops
for (x, y, r, c) in [(30, 330, 60, "#6f9a6a"), (250, 318, 56, "#5e8a5a"), (420, 326, 62, "#6f9a6a"), (590, 320, 60, "#5e8a5a")]:
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"></circle>')
def house(x, w, eave, wall, roof, roofd, chim=None, wins=2):
    peak = eave - w * 0.42
    o = [f'<rect x="{x}" y="{eave}" width="{w}" height="{500-eave}" fill="{wall}"></rect>']
    if chim:
        o.append(f'<rect x="{chim}" y="{peak+w*0.14:.0f}" width="22" height="{w*0.3:.0f}" fill="#9a5940"></rect><rect x="{chim-3}" y="{peak+w*0.14-6:.0f}" width="28" height="8" fill="#7a4632"></rect>')
    o.append(f'<path d="M {x-14} {eave+4} L {x+w/2:.0f} {peak:.0f} L {x+w+14} {eave+4} Z" fill="{roof}"></path>')
    o.append(f'<path d="M {x-14} {eave+4} L {x+w+14} {eave+4} L {x+w+14} {eave+12} L {x-14} {eave+12} Z" fill="{roofd}"></path>')
    for k in range(wins):
        wx = x + w * (k + 1) / (wins + 1) - 16
        o.append(f'<rect x="{wx:.0f}" y="{eave+30}" width="32" height="40" fill="#f4f1ea"></rect><rect x="{wx+4:.0f}" y="{eave+34}" width="24" height="32" fill="#6b7fa8"></rect><rect x="{wx+15:.0f}" y="{eave+34}" width="2" height="32" fill="#f4f1ea"></rect>')
    return "".join(o)
a(house(60, 170, 350, "#efe0b0", "#b5694e", "#9a5940", chim=170))
a(house(300, 150, 372, "#c9d6e3", "#4a5275", "#3d4463", wins=1))
a(house(470, 180, 342, "#e9e2d2", "#8c6b8f", "#775a7a", chim=500))
# near treetops between the houses
for (x, y, r, c) in [(-6, 430, 60, "#5e8a5a"), (262, 424, 48, "#7fae74"), (448, 440, 46, "#5e8a5a"), (575, 436, 50, "#7fae74")]:
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"></circle>')
a('</g>')
# roller shade, as in the kitchen: white housing above the frame, fabric pulled a short way down
SH = (WY1 - WY0 - 28) / 4                      # shade covers the top quarter of the glass
a(f'<rect x="{WX0+14}" y="{WY0+8}" width="{WX1-WX0-28}" height="{SH+6:.0f}" fill="#e6dfd2"></rect>')
a(f'<rect x="{WX0+14}" y="{WY0+14+SH-6:.0f}" width="{WX1-WX0-28}" height="10" rx="3" fill="#d8cfc0"></rect>')
a(f'<rect x="{WX0-14}" y="{WY0-30}" width="{WX1-WX0+28}" height="38" rx="19" fill="#eef1f7"></rect>')
a(f'<rect x="{WX0-14}" y="{WY0}" width="{WX1-WX0+28}" height="8" rx="4" fill="#dfe3ec"></rect>')
a(f'<rect x="{WX0-10}" y="{WY1-4}" width="{WX1-WX0+20}" height="16" rx="4" fill="#e6dfd2"></rect>')
# near wall (the hallway wall the rail runs into), its side face, skirting
a(f'<rect x="{WALLX}" y="0" width="{RET}" height="{FL}" fill="#93a5b8"></rect>')
a(f'<rect x="{WALLX+RET}" y="0" width="{1080-WALLX-RET}" height="{FL}" fill="#b9c8d6"></rect>')
a(f'<rect x="{WALLX+RET}" y="{FL-14}" width="{1080-WALLX-RET}" height="14" fill="#e6dfd2"></rect>')
a(f'<rect x="{WALLX}" y="{FL-14}" width="{RET}" height="14" fill="#d8cfc0"></rect>')
# the children's school photos, framed in a 2 x 2 grid on the near wall, in age order:
# the older brother (high school graduation: cap and gown), the sister, the girl, the boy.
# Head and shoulders in profile, facing the stairs, each on its own portrait backdrop.
def portrait(x0, y0, w, h, kind, H, r, o, bg, bg2, k, pid, extra='', away=False):
    o_ = []
    o_.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#5b4636"></rect>')
    o_.append(f'<rect x="{x0+8}" y="{y0+8}" width="{w-16}" height="{h-16}" fill="#e9e2d2"></rect>')
    ix0, iy0, iw, ih = x0+20, y0+20, w-40, h-40
    o_.append(f'<defs><clipPath id="{pid}"><rect x="{ix0}" y="{iy0}" width="{iw}" height="{ih}"></rect></clipPath></defs>')
    o_.append(f'<g clip-path="url(#{pid})"><rect x="{ix0}" y="{iy0}" width="{iw}" height="{ih}" fill="{bg}"></rect>')
    o_.append(f'<ellipse cx="{ix0+iw/2+8:.0f}" cy="{iy0+ih*0.36:.0f}" rx="{iw*0.5:.0f}" ry="{ih*0.36:.0f}" fill="{bg2}"></ellipse>')
    gp, (phx, phy, pys, ps) = L.person(kind, H, r, o)
    gp = gp.replace('buzzClip', 'buzzClip_' + pid).replace('elderFace', 'elderFace_' + pid)
    o_.append(f'<g transform="translate({ix0+iw/2+(-6 if away else 6):.0f} {iy0+ih*0.40:.0f}) scale({k if away else -k} {k}) translate({-phx:.1f} {-phy:.1f})">{gp}{extra}</g>')
    o_.append('</g>')
    return "".join(o_), (phx, phy, ps)
FW, FH, GAP = 150, 190, 18
GX0, GY0 = 696, 168
# graduation cap and gown for the older brother (cap drawn in his own frame, over the head)
_, (ehx, ehy, es) = portrait(0, 0, FW, FH, 'elder', 810, 54, {}, '#000', '#000', 1, 'tmp')
r_ = 54 * es
CAP = (f'<path d="M {ehx-r_*0.92:.1f} {ehy-r_*0.42:.1f} C {ehx-r_*0.9:.1f} {ehy-r_*1.02:.1f}, {ehx+r_*0.9:.1f} {ehy-r_*1.02:.1f}, {ehx+r_*0.92:.1f} {ehy-r_*0.42:.1f} Z" fill="#262b40"></path>'
       f'<path d="M {ehx-r_*1.45:.1f} {ehy-r_*0.86:.1f} L {ehx+r_*1.25:.1f} {ehy-r_*1.02:.1f} L {ehx+r_*1.35:.1f} {ehy-r_*0.86:.1f} L {ehx-r_*1.35:.1f} {ehy-r_*0.72:.1f} Z" fill="#2b2e35"></path>'
       f'<circle cx="{ehx:.1f}" cy="{ehy-r_*0.92:.1f}" r="{r_*0.08:.1f}" fill="#f2b632"></circle>'
       f'<path d="M {ehx:.1f} {ehy-r_*0.92:.1f} L {ehx-r_*1.1:.1f} {ehy-r_*0.8:.1f} L {ehx-r_*1.12:.1f} {ehy-r_*0.2:.1f}" stroke="#f2b632" stroke-width="{r_*0.06:.1f}" fill="none" stroke-linecap="round"></path>'
       f'<rect x="{ehx-r_*1.18:.1f}" y="{ehy-r_*0.24:.1f}" width="{r_*0.13:.1f}" height="{r_*0.34:.1f}" rx="{r_*0.05:.1f}" fill="#f2b632"></rect>')
# gown: navy with a gold stole down the front and a white collar
GOWN = {'tee': '#262b40', 'teed': '#3d4463'}
STOLE = (f'<path d="M {ehx+r_*0.1:.1f} {ehy+r_*1.3:.1f} L {ehx+r_*0.62:.1f} {ehy+r_*1.36:.1f} L {ehx+r_*0.5:.1f} {ehy+r_*3.2:.1f} L {ehx+r_*0.02:.1f} {ehy+r_*3.2:.1f} Z" fill="#f2b632"></path>')
cells = [
    ('elder',   810, 54, GOWN, '#c9b79a', '#d8c9ae', 0.58, CAP + STOLE),
    ('sister',  697, 47, {},   '#8fae9a', '#a3bfac', 0.62, ''),
    ('girl',    731, 49, {'top': '#c9673f', 'topd': '#b0582f'}, '#7d8aa6', '#8f9cb8', 0.60, ''),
    ('brother', 697, 49, {},   '#9a86a0', '#ad9bb2', 0.60, ''),
]
for n, (kind, H_, r__, o, bg, bg2, k, extra) in enumerate(cells):
    x0 = GX0 + (n % 2) * (FW + GAP); y0 = GY0 + (n // 2) * (FH + GAP)
    svg, _ = portrait(x0, y0, FW, FH, kind, H_, r__, o, bg, bg2, k, f'ph{n}', extra, away=(kind == 'elder'))
    a(svg)
# floor (the landing), with a sun patch from the stairwell window
a(f'<rect x="0" y="{FL}" width="1080" height="{1080-FL}" fill="#b08a66"></rect>')
a(f'<path d="M 0 {FL+40} L 1080 {FL+40}" stroke="#a37e5c" stroke-width="3"></path>')
a(f'<path d="M 40 {FL} L 300 {FL} L 360 1080 L 20 1080 Z" fill="#fff3d6" opacity="0.3"></path>')
# a long striped runner rug along the landing, running off to the right
RX0, RY0, RY1 = 330, 960, 1046
a(f'<rect x="{RX0}" y="{RY0}" width="{1090-RX0}" height="{RY1-RY0}" rx="6" fill="#4f6b5c"></rect>')
a(f'<rect x="{RX0+10}" y="{RY0+10}" width="{1090-RX0}" height="{RY1-RY0-20}" fill="#c9a45c"></rect>')
a(f'<rect x="{RX0+18}" y="{RY0+18}" width="{1090-RX0}" height="{RY1-RY0-36}" fill="#b5694e"></rect>')
for x in range(RX0+60, 1080, 92):
    a(f'<path d="M {x} {RY0+43} L {x+22} {RY0+26} L {x+44} {RY0+43} L {x+22} {RY0+60} Z" fill="#e9e2d2"></path>')
a(f'<path d="M {RX0} {RY0+6} ' + " ".join(f"M {RX0} {y} l -12 0" for y in range(RY0+8, RY1-4, 9)) + '" stroke="#e9e2d2" stroke-width="3" stroke-linecap="round"></path>')


BAL_AT = len(P)
# ---------- balustrade: newel post at the left, white spindles, wooden handrail into the wall ----------
BOT = FL - 20
a(f'<rect x="20" y="{BOT}" width="{WALLX-20}" height="20" fill="#e6dfd2"></rect>')     # base rail
sp = "".join(f'<rect x="{x}" y="{RY+16}" width="12" height="{BOT-RY-16}" rx="3"></rect>' for x in range(92, int(WALLX) - 10, 42))
a(f'<g fill="#f4f1ea">{sp}</g>')
a(f'<rect x="20" y="{RY+12}" width="{WALLX-20}" height="8" fill="#e6dfd2"></rect>')    # under-rail
a(f'<rect x="20" y="{RY}" width="{WALLX-20}" height="18" rx="4" fill="#8a5f3e"></rect>') # handrail
a(f'<rect x="20" y="{RY}" width="{WALLX-20}" height="6" rx="3" fill="#a8693f"></rect>')
a(f'<rect x="22" y="{RY-26}" width="50" height="{FL-RY+26}" fill="#8a5f3e"></rect>')     # newel post
a(f'<rect x="16" y="{RY-38}" width="62" height="16" rx="4" fill="#a8693f"></rect>')
a(f'<rect x="28" y="{RY+40}" width="38" height="{FL-RY-80}" fill="#7a5236"></rect>')


ROOM = P[:BAL_AT]; BALU = P[BAL_AT:]
_W = ROOM.index('<g clip-path="url(#sWin)">'); WINEND = ROOM.index('</g>', _W)

# ---------- the bird (as in the still), with per-frame hooks ----------
EYE0 = '<circle cx="340" cy="640" r="6.5" fill="#2b2e35"/><circle cx="342" cy="637.5" r="2.2" fill="#ffffff"/>'
BIRD0 = L.BIRD.replace('<circle cx="336" cy="640" r="6" fill="#2b2e35"/><circle cx="338" cy="637.5" r="2" fill="#ffffff"/>', EYE0)
NJ, NJD = "#2b2e35", "#3d4463"
TIES = (f'<path d="M 262 622 C 226 596, 196 640, 140 614 C 160 648, 212 632, 260 642 Z" fill="{NJ}"/>'
        f'<path d="M 258 636 C 222 662, 196 706, 150 706 C 184 728, 232 690, 264 650 Z" fill="{NJD}"/>')
NINJA = ('<defs><clipPath id="hoodClip"><circle cx="310" cy="645" r="63"/></clipPath></defs>'
         + TIES +
         f'<circle cx="262" cy="632" r="13" fill="{NJ}"/>'
         f'<g clip-path="url(#hoodClip)"><path d="M 240 570 L 380 570 L 380 624 C 350 618, 318 620, 290 628 L 240 640 Z" fill="{NJ}"/>'
         f'<path d="M 240 652 L 292 652 C 318 658, 350 660, 380 656 L 380 720 L 240 720 Z" fill="{NJ}"/></g>'
         f'<path d="M 340 650 C 384 640, 402 664, 392 688 C 378 698, 356 694, 336 684 Z" fill="{NJ}"/>'
         f'<path d="M 300 636 C 324 630, 352 632, 372 640" stroke="{NJD}" stroke-width="0" fill="none"/>')
SUIT = ('<defs><clipPath id="bodyClip"><ellipse cx="260" cy="780" rx="85" ry="120" transform="rotate(-15 260 780)"/></clipPath></defs>'
        f'<g clip-path="url(#bodyClip)"><ellipse cx="296" cy="796" rx="66" ry="112" fill="{NJ}" transform="rotate(-15 296 796)"/>'
        f'<path d="M 318 700 C 304 740, 296 780, 300 840" stroke="{NJD}" stroke-width="5" fill="none" stroke-linecap="round"/>'
        f'<path d="M 268 712 C 290 740, 304 770, 312 800" stroke="#4a5275" stroke-width="4" fill="none" stroke-linecap="round"/></g>')
SASH = ('<g clip-path="url(#bodyClip)"><path d="M 150 846 L 360 800 L 366 828 L 156 874 Z" fill="#c9473a"/>'
        '<path d="M 150 862 L 362 816" stroke="#a8362c" stroke-width="3"/></g>'
        '<circle cx="338" cy="814" r="10" fill="#a8362c"/>'
        '<path d="M 336 818 C 352 836, 356 856, 372 868 C 352 870, 340 850, 330 824 Z" fill="#c9473a"/>'
        '<path d="M 340 816 C 362 820, 376 836, 392 836 C 378 850, 356 838, 338 824 Z" fill="#b5694e"/>')
TABI = (f'<ellipse cx="258" cy="902" rx="15" ry="8" fill="{NJ}"/><ellipse cx="294" cy="902" rx="15" ry="8" fill="{NJ}"/>')
_k = BIRD0.index('<path d="M 222 690'); BIRD0 = BIRD0[:_k] + SUIT + SASH + BIRD0[_k:]
BIRD0 = BIRD0.replace('<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/>', '').replace('<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/>', TABI)
BIRD0 = BIRD0 + NINJA
TAIL = "".join(l for l in L.BIRD.split("\n") if l.startswith('<path d="M 232 868') or l.startswith('<path d="M 250 872'))
for l in TAIL.split('/>'):
    if l: BIRD0 = BIRD0.replace(l + '/>', '')
_th = math.radians(BLEAN)
FX0 = WALLX - ((392 - 276)*math.cos(_th) - (662 - 905)*math.sin(_th))*BS + 3

# ---------- the boy (as in the still), wave arm split at the elbow ----------
H = 697
BOY, (hx, hy, ys, s) = L.person('brother', H, 49, {'stripe': '#c9473a'})
_armd = L.arm(0, ys+16*s, H, s, "#d99e22", 26*s, short=True)
assert _armd in BOY; BOY = BOY.replace(_armd, '')
sx_, sy_ = 0, ys + 16*s
ex_, ey_ = 62*s, ys + 96*s
wx_, wy_ = 118*s, hy - 4*s
SK = "#f1c7a5"

STILL = dict(DX=0.0, BOB=0.0, LEAN=BLEAN, SQ=0.0, EYE=0.0, LIFT0=0.0, LIFT1=0.0, TA=0.0, TI=0.0,
             W=0.0, BL=0.0, BFV=0.0, BFX=0.0, BFY=0.0, BFF=1.0, BFR=0.0)

def bird(q):
    b = BIRD0
    if q['EYE']:
        d = -20 * q['EYE']
        b = b.replace(EYE0, f'<circle cx="{340+d:.1f}" cy="640" r="6.5" fill="#2b2e35"/><circle cx="{342+d:.1f}" cy="637.5" r="2.2" fill="#ffffff"/>')
    if q['TI']:
        b = b.replace(TIES, f'<g transform="rotate({q["TI"]:.2f} 262 632)">{TIES}</g>')
    if q['LIFT0'] or q['LIFT1']:
        b = b.replace(TABI, f'<ellipse cx="258" cy="{902-q["LIFT0"]:.1f}" rx="15" ry="8" fill="{NJ}"/><ellipse cx="294" cy="{902-q["LIFT1"]:.1f}" rx="15" ry="8" fill="{NJ}"/>')
    fx = FX0 - q['DX']
    lean = q['LEAN']
    sq = f' scale({1-q["SQ"]:.4f} 1)' if q['SQ'] else ''
    lean_s = f'{lean}' if lean == BLEAN else f'{lean:.2f}'
    BT = f'translate({fx:.1f} {RY+6-q["BOB"]:.10g}) scale({BS}) rotate({lean_s}){sq} translate(-276 -905)' if q['BOB'] else \
         f'translate({fx:.1f} {RY+6}) scale({BS}) rotate({lean_s}){sq} translate(-276 -905)'
    tail = TAIL if not q['TA'] else f'<g transform="rotate({q["TA"]:.2f} 252 872)">{TAIL}</g>'
    toes = []
    for n, dx in enumerate((-12, 12)):
        if (q['LIFT0'], q['LIFT1'])[n] > 0.5: continue
        tx = fx + dx*BS*1.6
        toes.append(f'<path d="M {tx-9:.1f} {RY+2} q 9 -8 18 0 q 2 8 -2 12" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round"></path>')
    return f'<g transform="{BT}">{tail}</g>', [f'<g transform="{BT}">{b}</g>'] + toes

def boy(q):
    W = q['W']
    if W:
        c, sn = math.cos(math.radians(W)), math.sin(math.radians(W))
        rx_, ry_ = ex_ + (wx_-ex_)*c - (wy_-ey_)*sn, ey_ + (wx_-ex_)*sn + (wy_-ey_)*c
    else:
        rx_, ry_ = wx_, wy_
    hand = (f'<ellipse cx="{wx_:.1f}" cy="{wy_-10*s:.1f}" rx="{12*s:.1f}" ry="{15*s:.1f}" fill="{SK}"></ellipse>'
        + "".join(f'<path d="M {wx_+dx*s:.1f} {wy_-18*s:.1f} L {wx_+dx*1.35*s:.1f} {wy_-34*s:.1f}" stroke="{SK}" stroke-width="{6*s:.1f}" stroke-linecap="round"></path>' for dx in (-8, -2.5, 3, 8.5))
        + f'<path d="M {wx_-12*s:.1f} {wy_-8*s:.1f} L {wx_-20*s:.1f} {wy_-20*s:.1f}" stroke="{SK}" stroke-width="{6*s:.1f}" stroke-linecap="round"></path>')
    if W: hand = f'<g transform="rotate({W:.2f} {ex_:.1f} {ey_:.1f})">{hand}</g>'
    wave = (f'<path d="M {sx_:.1f} {sy_:.1f} L {ex_:.1f} {ey_:.1f} L {rx_:.1f} {ry_:.1f}" stroke="{SK}" stroke-width="{20*s:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>'
        f'<path d="M {sx_:.1f} {sy_:.1f} L {sx_+(ex_-sx_)*0.4:.1f} {sy_+(ey_-sy_)*0.4:.1f}" stroke="#d99e22" stroke-width="{29*s:.1f}" fill="none"></path>'
        f'<circle cx="{sx_:.1f}" cy="{sy_:.1f}" r="{14.5*s:.1f}" fill="#d99e22"></circle>' + hand)
    tr = f'translate({GX} {GY})' + (f' rotate({q["BL"]:.2f})' if q['BL'] else '')
    return f'<g transform="{tr}">{BOY}{wave}</g>'

def butterfly(p):
    x, y, f, r = p['BFX'], p['BFY'], p['BFF'], p['BFR']
    w = (f'<path d="M 0 -2 C 6 -20, 24 -22, 22 -8 C 21 -2, 10 2, 0 0 Z" fill="#f2b632"></path>'
         f'<path d="M 0 0 C 10 2, 18 8, 14 16 C 10 20, 2 14, 0 4 Z" fill="#c9673f"></path>'
         f'<circle cx="16" cy="-12" r="2.6" fill="#eef1f7"></circle>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale(1.4)" opacity="{min(1, p["BFV"]):.2f}">'
            f'<g transform="scale({f:.3f} 1)">{w}</g><g transform="scale({-f:.3f} 1)">{w}</g>'
            '<ellipse cx="0" cy="2" rx="2.4" ry="10" fill="#3a2a22"></ellipse>'
            '<path d="M -1 -7 Q -4 -15 -8 -17 M 1 -7 Q 4 -15 8 -17" stroke="#3a2a22" stroke-width="1.4" fill="none" stroke-linecap="round"></path></g>')

def build(p=None):
    q = dict(STILL); q.update(p or {})
    room = ROOM if q['BFV'] <= 0 else ROOM[:WINEND] + [butterfly(q)] + ROOM[WINEND:]
    tail, front = bird(q)
    return "\n".join(room + [tail] + BALU + front + [boy(q)])

if __name__ == '__main__':
    s = build(); still = open('/home/claude/gen12/inner.svg').read()
    print('identical text' if s == still else f'text differs ({len(s)} vs {len(still)})')
