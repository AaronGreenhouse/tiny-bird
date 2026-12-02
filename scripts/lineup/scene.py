# Tiny bird: family character lineup (to scale). Writes inner.svg next to itself.
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
W, HT = 1920, 1080
FY = 900              # floor line (feet)
PXCM = 810 / 183      # px per cm (the man is 6 ft = 810 px)
P = []; a = P.append

SK, SKD = "#f1c7a5", "#e2ae8c"

def pts(path, fn):
    """apply fn(x,y)->(x,y) to every coordinate pair in a path string"""
    nums = re.findall(r'-?\d+\.?\d*', path)
    toks = re.split(r'(-?\d+\.?\d*)', path)
    out = []; buf = []
    vals = iter([float(n) for n in nums])
    res = []; pair = []
    for t in toks:
        if re.fullmatch(r'-?\d+\.?\d*', t):
            pair.append(float(t))
            if len(pair) == 2:
                x, y = fn(*pair); res.append(f'{x:.1f} {y:.1f}'); pair = []
        else:
            res.append(t.replace(',', ', ') if False else t)
    return ''.join(res).replace(' ,', ',')

# ---------- heads ----------
GIRL_HAIR = "M 470 258 C 446 238, 404 240, 388 268 C 376 290, 382 318, 376 346 C 370 372, 386 388, 374 412 C 364 434, 380 452, 394 444 C 400 462, 420 462, 424 446 C 436 456, 450 446, 444 430 C 438 410, 430 392, 432 370 C 432 350, 426 330, 430 310 C 436 290, 452 278, 474 276 Z"
STR_D = "M 398 300 C 392 330, 402 360, 392 390 C 386 410, 396 424, 404 430"
STR_L = "M 414 286 C 410 316, 420 346, 414 376 C 410 396, 420 410, 426 420"
FRINGE = "M 404 268 C 420 246, 466 244, 486 272 C 476 268, 466 270, 458 278 C 452 270, 436 272, 426 284 C 420 278, 412 276, 404 280 Z"

def long_hair(f):
    # stretch everything below y=330 (girl head frame) by factor f
    return lambda x, y: (x, y if y < 330 else 330 + (y - 330) * f)

def girlish_head(hair, hairl, haird, eye, brow, stretch=1.0, round_face=False, glasses=None, clip=None, volume=0):
    """the girl's head group in her own frame (centre 440,300), returns svg"""
    fn = long_hair(stretch)
    hp = pts(GIRL_HAIR, fn) if stretch != 1 else GIRL_HAIR
    if volume:
        hp = pts(hp, lambda x, y: (x - volume * max(0, (440 - x)) / 60 if y > 300 else x, y))
    g = []
    g.append(f'<circle cx="440" cy="300" r="49" fill="{SK}"/>')
    if round_face:
        g.append(f'<ellipse cx="452" cy="314" rx="42" ry="38" fill="{SK}"/>')
    g.append(f'<path d="{hp}" fill="{hair}"/>')
    g.append(f'<path d="{pts(STR_D, fn) if stretch!=1 else STR_D}" stroke="{haird}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    g.append(f'<path d="{pts(STR_L, fn) if stretch!=1 else STR_L}" stroke="{hairl}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    g.append(f'<path d="{FRINGE}" fill="{hair}"/>')
    g.append(f'<path d="M 430 262 C 448 254, 468 258, 480 270" stroke="{hairl}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    if clip:
        g.append(f'<rect x="420" y="262" width="18" height="7" rx="3.5" fill="{clip}" transform="rotate(-28 429 265)"/>')
    g.append(f'<path d="M 486 294 C 496 302, 500 312, 494 318 C 491 321, 486 321, 483 318 Z" fill="{SK}"/>')
    g.append(f'<path d="M 462 284 Q 472 278 484 283" stroke="{brow}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    g.append(f'<circle cx="474" cy="302" r="4.5" fill="{eye}"/><circle cx="475" cy="304" r="2.2" fill="#2b2e35"/><circle cx="476" cy="302.6" r="1.1" fill="#ffffff"/>')
    g.append('<path d="M 468 298 Q 474 295 480 298" stroke="#2b2e35" stroke-width="2" fill="none" stroke-linecap="round"/>')
    if round_face:
        g.append('<ellipse cx="464" cy="322" rx="10" ry="6" fill="#f2a7a0" opacity="0.6"/>')
    else:
        g.append('<ellipse cx="466" cy="318" rx="8" ry="4.5" fill="#f2a7a0" opacity="0.55"/>')
    g.append('<path d="M 474 331 Q 481 337 489 330" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"/>')
    if glasses:
        # contemporary rectangular frame, seen from the side: one soft-cornered rectangular lens and a straight temple
        g.append(f'<path d="M 465 297 L 434 293" stroke="{glasses}" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
        g.append(f'<rect x="463" y="292" width="27" height="17" rx="3.5" fill="#ffffff" fill-opacity="0.22" stroke="{glasses}" stroke-width="3.2"/>')
        g.append(f'<path d="M 463.5 292.5 L 489.5 292.5" stroke="{glasses}" stroke-width="5" stroke-linecap="round"/>')
    return '<g transform="translate(-440 -300)">' + ''.join(g) + '</g>'

MAN_HEAD = '''<circle cx="0" cy="0" r="54" fill="#d9a27c"/>
<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="#d9a27c"/>
<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#b9805c" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<path d="M 46 -24 C 40 -56, -10 -68, -42 -48 C -62 -32, -62 14, -50 36 C -44 46, -30 46, -24 36 C -20 20, -18 6, -14 -8 C -6 -22, 18 -26, 46 -24 Z" fill="#3a2a22"/>
<path d="M -40 -44 Q -49 -60 -43 -69 Q -33 -63 -24 -58 Q -24 -74 -12 -81 Q -5 -71 -2 -62 Q 8 -76 22 -77 Q 21 -67 20 -58 Q 34 -64 44 -61 Q 43 -51 40 -44 Q 48 -40 50 -38 Q 46 -32 40 -30 Z" fill="#3a2a22"/>
<path d="M -54 -24 Q -66 -29 -70 -23 Q -65 -13 -60 -6 Q -69 4 -66 11 Q -58 14 -54 16 Z" fill="#3a2a22"/>
<ellipse cx="0" cy="6" rx="9" ry="13" fill="#c98f6a"/>
<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#a86f50" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M 30 -16 Q 40 -23 51 -19" stroke="#3a2a22" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<circle cx="42" cy="-2" r="3.5" fill="#2b2e35"/>
<path d="M 38 32 Q 45 37 52 32" stroke="#a86f50" stroke-width="3" fill="none" stroke-linecap="round"/>'''

def boy_head():
    """the brother: man-style head (ear shows), fair skin, sandy buzz cut, big smile. Frame: centre 0,0, r 54 (scale it)."""
    BUZZ, BUZZL = "#b8925e", "#cfae7a"
    return f'''<defs><clipPath id="buzzClip"><circle cx="0" cy="0" r="56.5"/></clipPath></defs>
<circle cx="0" cy="0" r="54" fill="{SK}"/>
<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="{SK}"/>
<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#d6967a" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<g clip-path="url(#buzzClip)">
<path d="M 42 -38 C 30 -42, 18 -38, 12 -28 C 8 -22, 8 -16, 4 -12 C -6 -10, -14 -6, -15 6 C -16 22, -22 34, -34 46 L -90 60 L -90 -90 L 70 -90 Z" fill="{BUZZ}"/>
<path d="M 30 -50 C 6 -58, -24 -52, -42 -30" stroke="{BUZZL}" stroke-width="4" fill="none" stroke-linecap="round"/>
</g>
<ellipse cx="0" cy="6" rx="9" ry="13" fill="{SKD}"/>
<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#d6967a" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M 30 -18 Q 40 -25 51 -21" stroke="#a37e4e" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<circle cx="41" cy="-3" r="4" fill="#2e2420"/><circle cx="42.5" cy="-4.5" r="1.3" fill="#ffffff"/>
<path d="M 36 -8 Q 41 -11 47 -8" stroke="#2b2e35" stroke-width="1.8" fill="none" stroke-linecap="round"/>
<ellipse cx="30" cy="16" rx="9" ry="5.5" fill="#f2a7a0" opacity="0.6"/>
<path d="M 26 24 Q 36 40 46 25 Q 36 28.5 26 24 Z" fill="#a84d45"/>
<path d="M 27.5 24.8 Q 36 28.2 44.6 25.6 L 43.6 28.2 Q 36 31 28.6 27.4 Z" fill="#ffffff"/>
<path d="M 23 22 Q 24 26 27 26" stroke="#d6967a" stroke-width="2" fill="none" stroke-linecap="round"/>'''


def elder_head():
    """the older brother: man-style head (ear shows), the family's fair skin, brown curly hair, black eyes,
    five o'clock shadow. Frame: centre 0,0, r 54."""
    CUR, CURL, CURD = "#6b4a32", "#86603f", "#523826"
    import math
    curls = []
    # ring of curls over the top and back of the head, from the forehead round to the nape
    for i, (ang, rr, cr) in enumerate([(54, 47, 10), (72, 50, 11), (90, 51, 12), (110, 51, 12), (130, 50, 12),
                                        (150, 49, 12), (170, 48, 11), (190, 47, 11), (208, 45, 10), (224, 41, 9)]):
        t = math.radians(ang)
        x, y = rr*math.cos(t), -rr*math.sin(t)
        curls.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{cr}" fill="{CUR}"/>')
    # a loose curl falling onto the forehead
    curls.append(f'<circle cx="39" cy="-33" r="8" fill="{CUR}"/>')
    hi = []
    for ang, rr in [(72, 52), (100, 54), (128, 53), (156, 52), (184, 49), (212, 45)]:
        t = math.radians(ang)
        x, y = rr*math.cos(t), -rr*math.sin(t)
        hi.append(f'<path d="M {x-6:.1f} {y+2:.1f} q 6 -9 12 0" stroke="{CURL}" stroke-width="3.2" fill="none" stroke-linecap="round"/>')
    for x, y in [(-20, -30), (6, -36), (-34, -8), (24, -40)]:
        hi.append(f'<path d="M {x-5} {y+2} q 5 -8 10 0" stroke="{CURD}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    return f'''<defs><clipPath id="elderFace"><circle cx="0" cy="0" r="54"/></clipPath></defs>
<circle cx="0" cy="0" r="54" fill="{SK}"/>
<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="{SK}"/>
<g clip-path="url(#elderFace)">
<path d="M 6 16 C 8 30, 8 44, 4 60 L 70 60 L 70 21 C 62 19, 56 19, 50 22 C 44 24, 34 22, 26 18 C 18 15, 12 14, 6 16 Z" fill="#7a5a48" opacity="0.24"/>
</g>
<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#d6967a" stroke-width="2.5" fill="none" stroke-linecap="round"/>
<path d="M 46 -26 C 40 -56, -10 -68, -42 -48 C -62 -32, -64 14, -52 38 C -46 46, -30 44, -24 34 C -20 20, -18 6, -14 -8 C -6 -22, 18 -28, 46 -26 Z" fill="{CUR}"/>
{''.join(curls)}
{''.join(hi)}
<ellipse cx="0" cy="6" rx="9" ry="13" fill="{SKD}"/>
<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#d6967a" stroke-width="2" fill="none" stroke-linecap="round"/>
<path d="M 29 -17 Q 40 -25 52 -20" stroke="{CURD}" stroke-width="4.5" fill="none" stroke-linecap="round"/>
<circle cx="42" cy="-2" r="4" fill="#141212"/><circle cx="43.4" cy="-3.4" r="1.3" fill="#ffffff"/>
<path d="M 37 31 Q 45 37 53 31" stroke="#b5705a" stroke-width="3" fill="none" stroke-linecap="round"/>'''

# ---------- bodies (feet at 0,0, facing right, s = head radius / 54) ----------
def arm(x0, y0, H, s, sleeve, w, hand=SK, short=False, cuff=None, sleeve_end=None):
    ex, ey = -8*s, -0.615*H
    wx, wy = 8*s, -0.485*H
    g = []
    if short:
        # short sleeve then bare arm
        g.append(f'<path d="M {x0} {y0} L {ex} {ey} L {wx} {wy}" stroke="{hand}" stroke-width="{w*0.78:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        mx, my = x0 + (ex - x0)*0.42, y0 + (ey - y0)*0.42
        g.append(f'<path d="M {x0} {y0} L {mx:.1f} {my:.1f}" stroke="{sleeve}" stroke-width="{w*1.12:.1f}" fill="none" stroke-linecap="butt"/>')
        g.append(f'<circle cx="{x0}" cy="{y0}" r="{w*0.56:.1f}" fill="{sleeve}"/>')
    else:
        g.append(f'<path d="M {x0} {y0} L {ex} {ey} L {wx} {wy}" stroke="{sleeve}" stroke-width="{w:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        if cuff:
            g.append(f'<path d="M {wx-6*s:.1f} {wy-2*s:.1f} L {wx+2*s:.1f} {wy+6*s:.1f}" stroke="{cuff}" stroke-width="{w*1.05:.1f}" stroke-linecap="round"/>')
    hy = wy + (14 if not cuff else 18)*s
    g.append(f'<ellipse cx="{wx+3*s:.1f}" cy="{hy:.1f}" rx="{10*s:.1f}" ry="{15*s:.1f}" fill="{hand}"/>')
    return ''.join(g)

def shoe(x, s, col, h=14, long=48):
    return f'<path d="M {x:.1f} {-h*s:.1f} L {x+long*0.66*s:.1f} {-h*s:.1f} C {x+long*1.02*s:.1f} {-h*s:.1f}, {x+long*1.1*s:.1f} 0, {x+long*0.9*s:.1f} 0 L {x:.1f} 0 Z" fill="{col}"/>'

def person(kind, H, r, o=None):
    o = o or {}
    s = r / 54
    hx, hy = 8*s, -(H - r)
    ys = hy + 72*s
    hip = -0.47*H
    g = []
    if kind == 'man':
        top, sleeve, pants, pantsd, shoes = "#4f6b5c", "#435c4f", "#3d4463", "#323856", "#2b2e35"
        top = o.get('top', top)
        sleeve = o.get('sleeve', sleeve)
        pants = o.get('pants', pants)
        pantsd = o.get('pantsd', pantsd)
        shoes = o.get('shoes', shoes)
        g.append(f'<path d="M {-46*s:.1f} {hip-10:.1f} L {4*s:.1f} {hip-10:.1f} L {-2*s:.1f} {-12*s:.1f} L {-34*s:.1f} {-12*s:.1f} Z" fill="{pantsd}"/>')
        g.append(f'<path d="M {-20*s:.1f} {hip-10:.1f} L {46*s:.1f} {hip-10:.1f} L {30*s:.1f} {-12*s:.1f} L {-2*s:.1f} {-12*s:.1f} Z" fill="{pants}"/>')
        g.append(shoe(-38*s, s, o.get("shoesd", "#24272d"))); g.append(shoe(-6*s, s, shoes))
        g.append(f'<rect x="{-15*s:.1f}" y="{hy+30*s:.1f}" width="{34*s:.1f}" height="{46*s:.1f}" fill="#d9a27c"/>')
        g.append(f'<path d="M {-46*s:.1f} {hip+20:.1f} C {-48*s:.1f} {hip-60*s:.1f}, {-54*s:.1f} {ys+130*s:.1f}, {-52*s:.1f} {ys+60*s:.1f} C {-51*s:.1f} {ys+30*s:.1f}, {-46*s:.1f} {ys+14*s:.1f}, {-34*s:.1f} {ys+8*s:.1f} C {-24*s:.1f} {ys+3*s:.1f}, {-16*s:.1f} {ys:.1f}, {-8*s:.1f} {ys:.1f} L {12*s:.1f} {ys:.1f} C {22*s:.1f} {ys+1*s:.1f}, {34*s:.1f} {ys+6*s:.1f}, {42*s:.1f} {ys+14*s:.1f} C {52*s:.1f} {ys+26*s:.1f}, {56*s:.1f} {ys+60*s:.1f}, {54*s:.1f} {ys+96*s:.1f} C {52*s:.1f} {ys+140*s:.1f}, {44*s:.1f} {hip-50*s:.1f}, {46*s:.1f} {hip+20:.1f} Z" fill="{top}"/>')
        g.append(f'<rect x="{-48*s:.1f}" y="{hip+8:.1f}" width="{96*s:.1f}" height="{14*s:.1f}" rx="5" fill="{sleeve}"/>')
        g.append(f'<path d="M {-16*s:.1f} {ys-4*s:.1f} C {-6*s:.1f} {ys+6*s:.1f}, {12*s:.1f} {ys+6*s:.1f}, {20*s:.1f} {ys-2*s:.1f} L {18*s:.1f} {ys+4*s:.1f} C {8*s:.1f} {ys+12*s:.1f}, {-8*s:.1f} {ys+10*s:.1f}, {-16*s:.1f} {ys+3*s:.1f} Z" fill="{o.get('collar', '#eef1f7')}"/>')
        g.append(f'<g transform="translate({hx:.1f} {hy:.1f}) scale({s:.3f})">{MAN_HEAD}</g>')
        g.append(arm(0, ys+16*s, H, s, sleeve, 28*s, hand="#d9a27c", short=o.get('short', False)))
    elif kind == 'girl':
        # nicely matched: slate-blue fitted top, navy slim jeans, tan belt, tan shoes, tan hair clip
        top, topd, jean, jeand, tan, tand = "#6b7fa8", "#5b6e96", "#3d4463", "#323856", "#c9a45c", "#ad8a46"
        top = o.get('top', top)
        topd = o.get('topd', topd)
        jean = o.get('jean', jean)
        jeand = o.get('jeand', jeand)
        tan = o.get('tan', tan)
        tand = o.get('tand', tand)
        g.append(f'<path d="M {-40*s:.1f} {hip:.1f} L {2*s:.1f} {hip:.1f} L {-4*s:.1f} {-12*s:.1f} L {-30*s:.1f} {-12*s:.1f} Z" fill="{jeand}"/>')
        g.append(f'<path d="M {-16*s:.1f} {hip:.1f} L {42*s:.1f} {hip:.1f} L {24*s:.1f} {-12*s:.1f} L {-2*s:.1f} {-12*s:.1f} Z" fill="{jean}"/>')
        g.append(f'<path d="M {-44*s:.1f} {hip-34*s:.1f} C {-48*s:.1f} {hip-10*s:.1f}, {-44*s:.1f} {hip+20*s:.1f}, {-32*s:.1f} {hip+24*s:.1f} L {40*s:.1f} {hip+20*s:.1f} L {44*s:.1f} {hip-34*s:.1f} Z" fill="{jean}"/>')
        g.append(shoe(-34*s, s, tand, h=16)); g.append(shoe(-4*s, s, tan, h=16))
        g.append(f'<rect x="{-15*s:.1f}" y="{hy+30*s:.1f}" width="{30*s:.1f}" height="{46*s:.1f}" fill="{SKD}"/>')
        g.append(f'<path d="M {-42*s:.1f} {hip-30*s:.1f} C {-38*s:.1f} {hip-80*s:.1f}, {-50*s:.1f} {hip-120*s:.1f}, {-50*s:.1f} {ys+40*s:.1f} C {-50*s:.1f} {ys+8*s:.1f}, {-34*s:.1f} {ys:.1f}, {-14*s:.1f} {ys:.1f} L {14*s:.1f} {ys:.1f} C {34*s:.1f} {ys+2*s:.1f}, {44*s:.1f} {ys+20*s:.1f}, {46*s:.1f} {ys+50*s:.1f} C {46*s:.1f} {ys+90*s:.1f}, {38*s:.1f} {hip-90*s:.1f}, {42*s:.1f} {hip-30*s:.1f} Z" fill="{top}"/>')
        g.append(f'<path d="M {-13*s:.1f} {ys-2*s:.1f} C {-3*s:.1f} {ys+12*s:.1f}, {11*s:.1f} {ys+12*s:.1f}, {17*s:.1f} {ys+1*s:.1f}" stroke="{topd}" stroke-width="{4*s:.1f}" fill="none" stroke-linecap="round"/>')
        g.append(f'<rect x="{-44*s:.1f}" y="{hip-40*s:.1f}" width="{88*s:.1f}" height="{12*s:.1f}" rx="4" fill="{tan}"/>')
        g.append(f'<rect x="{18*s:.1f}" y="{hip-42*s:.1f}" width="{14*s:.1f}" height="{16*s:.1f}" rx="3" fill="none" stroke="#e9d9a8" stroke-width="{3*s:.1f}"/>')
        g.append(f'<g transform="translate({hx:.1f} {hy:.1f}) scale({s/ (49/54):.3f})">{girlish_head("#e8c77a", "#f3dc9a", "#c9a45c", "#4f8ed0", "#c9a45c", clip=tan)}</g>')
        g.append(arm(-2*s, ys+18*s, H, s, topd, 26*s))
    elif kind == 'sister':
        # loose: oversized plum sweatshirt over the hands, baggy grey-blue joggers, white sneakers
        top, topd, rib, pant, pantd = "#8c6b8f", "#775a7a", "#7a5c7d", "#7d8aa6", "#6b7790"
        top = o.get('top', top)
        topd = o.get('topd', topd)
        rib = o.get('rib', rib)
        pant = o.get('pant', pant)
        pantd = o.get('pantd', pantd)
        g.append(f'<path d="M {-50*s:.1f} {hip:.1f} L {4*s:.1f} {hip:.1f} L {0*s:.1f} {-10*s:.1f} C {-10*s:.1f} {-24*s:.1f}, {-40*s:.1f} {-24*s:.1f}, {-46*s:.1f} {-10*s:.1f} Z" fill="{pantd}"/>')
        g.append(f'<path d="M {-20*s:.1f} {hip:.1f} L {50*s:.1f} {hip:.1f} L {40*s:.1f} {-10*s:.1f} C {30*s:.1f} {-24*s:.1f}, {-4*s:.1f} {-24*s:.1f}, {-12*s:.1f} {-10*s:.1f} Z" fill="{pant}"/>')
        g.append(f'<path d="M {14*s:.1f} {-0.22*H:.1f} Q {24*s:.1f} {-0.2*H:.1f} {30*s:.1f} {-0.24*H:.1f}" stroke="{pantd}" stroke-width="{3*s:.1f}" fill="none" stroke-linecap="round"/>')
        g.append(f'<path d="M {6*s:.1f} {-0.12*H:.1f} Q {18*s:.1f} {-0.10*H:.1f} {28*s:.1f} {-0.13*H:.1f}" stroke="{pantd}" stroke-width="{3*s:.1f}" fill="none" stroke-linecap="round"/>')
        g.append(shoe(-42*s, s, o.get("shoesd", "#c9d1ea"), h=18, long=52)); g.append(shoe(-8*s, s, o.get("shoes", "#eef1f7"), h=18, long=52))
        g.append(f'<rect x="{-15*s:.1f}" y="{hy+30*s:.1f}" width="{32*s:.1f}" height="{46*s:.1f}" fill="{SKD}"/>')
        g.append(f'<path d="M {-62*s:.1f} {hip+44*s:.1f} C {-68*s:.1f} {hip-60*s:.1f}, {-66*s:.1f} {ys+90*s:.1f}, {-62*s:.1f} {ys+36*s:.1f} C {-58*s:.1f} {ys+4*s:.1f}, {-40*s:.1f} {ys-4*s:.1f}, {-16*s:.1f} {ys-4*s:.1f} L {16*s:.1f} {ys-4*s:.1f} C {42*s:.1f} {ys-2*s:.1f}, {56*s:.1f} {ys+20*s:.1f}, {60*s:.1f} {ys+50*s:.1f} C {64*s:.1f} {ys+110*s:.1f}, {66*s:.1f} {hip-40*s:.1f}, {62*s:.1f} {hip+44*s:.1f} Z" fill="{top}"/>')
        g.append(f'<rect x="{-62*s:.1f}" y="{hip+30*s:.1f}" width="{124*s:.1f}" height="{18*s:.1f}" rx="7" fill="{rib}"/>')
        g.append(f'<path d="M {-17*s:.1f} {ys-6*s:.1f} C {-5*s:.1f} {ys+8*s:.1f}, {13*s:.1f} {ys+8*s:.1f}, {21*s:.1f} {ys-4*s:.1f}" stroke="{rib}" stroke-width="{7*s:.1f}" fill="none" stroke-linecap="round"/>')
        g.append(f'<g transform="translate({hx:.1f} {hy:.1f}) scale({s/(49/54):.3f})">{girlish_head("#7a5236", "#9a6e4c", "#5a3c27", "#7a4e2c", "#5a3c27", round_face=True)}</g>')
        g.append(arm(-4*s, ys+20*s, H, s, topd, 40*s, cuff=rib))
    elif kind == 'mother':
        # slim-fit charcoal pants, terracotta sweater, soft curvy figure, flats
        top, topd, pant, pantd, flat = "#b5694e", "#9a5940", "#2f3347", "#262a3b", "#5b4636"
        top = o.get('top', top)
        topd = o.get('topd', topd)
        pant = o.get('pant', pant)
        pantd = o.get('pantd', pantd)
        flat = o.get('flat', flat)
        g.append(f'<path d="M {-46*s:.1f} {hip-6:.1f} L {0*s:.1f} {hip-6:.1f} L {-8*s:.1f} {-10*s:.1f} L {-28*s:.1f} {-10*s:.1f} Z" fill="{pantd}"/>')
        g.append(f'<path d="M {-14*s:.1f} {hip-6:.1f} L {40*s:.1f} {hip-6:.1f} L {20*s:.1f} {-10*s:.1f} L {-2*s:.1f} {-10*s:.1f} Z" fill="{pant}"/>')
        # rounded seat and hip
        g.append(f'<path d="M {-30*s:.1f} {hip-70*s:.1f} C {-76*s:.1f} {hip-50*s:.1f}, {-84*s:.1f} {hip+20*s:.1f}, {-46*s:.1f} {hip+46*s:.1f} L {0*s:.1f} {hip+50*s:.1f} C {30*s:.1f} {hip+40*s:.1f}, {50*s:.1f} {hip+16*s:.1f}, {46*s:.1f} {hip-10*s:.1f} L {28*s:.1f} {hip-60*s:.1f} Z" fill="{pant}"/>')
        g.append(shoe(-30*s, s, o.get("flatd", "#4a3a30"), h=11, long=44)); g.append(shoe(-4*s, s, flat, h=11, long=44))
        g.append(f'<rect x="{-15*s:.1f}" y="{hy+30*s:.1f}" width="{30*s:.1f}" height="{46*s:.1f}" fill="{SKD}"/>')
        # sweater: fuller bust, defined waist, rounder hips
        g.append(f'<path d="M {-66*s:.1f} {hip-4*s:.1f} C {-72*s:.1f} {hip-40*s:.1f}, {-40*s:.1f} {hip-70*s:.1f}, {-38*s:.1f} {ys+112*s:.1f} C {-42*s:.1f} {ys+74*s:.1f}, {-52*s:.1f} {ys+24*s:.1f}, {-44*s:.1f} {ys+8*s:.1f} C {-38*s:.1f} {ys:.1f}, {-30*s:.1f} {ys:.1f}, {-22*s:.1f} {ys:.1f} L {20*s:.1f} {ys:.1f} C {34*s:.1f} {ys+2*s:.1f}, {40*s:.1f} {ys+16*s:.1f}, {42*s:.1f} {ys+34*s:.1f} C {80*s:.1f} {ys+46*s:.1f}, {88*s:.1f} {ys+104*s:.1f}, {48*s:.1f} {ys+124*s:.1f} C {30*s:.1f} {ys+134*s:.1f}, {28*s:.1f} {hip-56*s:.1f}, {48*s:.1f} {hip-4*s:.1f} Z" fill="{top}"/>')
        g.append(f'<path d="M {-67*s:.1f} {hip-16*s:.1f} L {49*s:.1f} {hip-16*s:.1f} L {49*s:.1f} {hip-2*s:.1f} L {-66*s:.1f} {hip-2*s:.1f} Z" fill="{topd}"/>')
        g.append(f'<path d="M {-15*s:.1f} {ys-2*s:.1f} C {-5*s:.1f} {ys+14*s:.1f}, {11*s:.1f} {ys+14*s:.1f}, {17*s:.1f} {ys+2*s:.1f}" stroke="{topd}" stroke-width="{5*s:.1f}" fill="none" stroke-linecap="round"/>')
        g.append(f'<g transform="translate({hx:.1f} {hy:.1f}) scale({s/(49/54):.3f})">{girlish_head("#6e4a30", "#8f6646", "#523622", "#8a7d3c", "#523622", stretch=1.3, glasses="#3b2a24", volume=6)}</g>')
        g.append(arm(-4*s, ys+20*s, H, s, topd, 27*s))
    elif kind == 'brother':
        # T-shirt and shorts (colours vary between pictures), white socks, red sneakers
        tee, teed, shorts, shortsd = "#f2b632", "#d99e22", "#6b7fa8", "#5b6e96"
        tee = o.get('tee', tee)
        teed = o.get('teed', teed)
        shorts = o.get('shorts', shorts)
        shortsd = o.get('shortsd', shortsd)
        knee = -0.29*H
        g.append(f'<path d="M {-30*s:.1f} {knee:.1f} L {-8*s:.1f} {knee:.1f} L {-10*s:.1f} {-12*s:.1f} L {-28*s:.1f} {-12*s:.1f} Z" fill="{SKD}"/>')
        g.append(f'<path d="M {2*s:.1f} {knee:.1f} L {24*s:.1f} {knee:.1f} L {18*s:.1f} {-12*s:.1f} L {0*s:.1f} {-12*s:.1f} Z" fill="{SK}"/>')
        g.append(f'<rect x="{-30*s:.1f}" y="{-58*s:.1f}" width="{22*s:.1f}" height="{46*s:.1f}" fill="#d8dde8"/>')
        g.append(f'<rect x="{-1*s:.1f}" y="{-58*s:.1f}" width="{21*s:.1f}" height="{46*s:.1f}" fill="#ffffff"/>')
        g.append(shoe(-36*s, s, o.get("shoesd", "#a83a33"), h=18, long=50)); g.append(shoe(-6*s, s, o.get("shoes", "#c9473a"), h=18, long=50))
        g.append(f'<path d="M {-4*s:.1f} {-17*s:.1f} L {30*s:.1f} {-17*s:.1f}" stroke="#eef1f7" stroke-width="{4*s:.1f}"/>')
        g.append(f'<path d="M {-44*s:.1f} {hip+10:.1f} L {-42*s:.1f} {knee-6*s:.1f} L {-4*s:.1f} {knee-4*s:.1f} L {-2*s:.1f} {hip+10:.1f} Z" fill="{shortsd}"/>')
        g.append(f'<path d="M {-24*s:.1f} {hip-30*s:.1f} L {-18*s:.1f} {knee-4*s:.1f} L {32*s:.1f} {knee-6*s:.1f} L {42*s:.1f} {hip-30*s:.1f} Z" fill="{shorts}"/>')
        g.append(f'<path d="M {-44*s:.1f} {hip-30*s:.1f} L {42*s:.1f} {hip-30*s:.1f} L {42*s:.1f} {hip+20*s:.1f} L {-44*s:.1f} {hip+20*s:.1f} Z" fill="{shorts}"/>')
        g.append(f'<rect x="{-15*s:.1f}" y="{hy+30*s:.1f}" width="{30*s:.1f}" height="{46*s:.1f}" fill="{SKD}"/>')
        g.append(f'<path d="M {-44*s:.1f} {hip+4*s:.1f} C {-46*s:.1f} {hip-60*s:.1f}, {-50*s:.1f} {ys+120*s:.1f}, {-48*s:.1f} {ys+56*s:.1f} C {-47*s:.1f} {ys+28*s:.1f}, {-42*s:.1f} {ys+14*s:.1f}, {-32*s:.1f} {ys+8*s:.1f} C {-22*s:.1f} {ys+3*s:.1f}, {-14*s:.1f} {ys:.1f}, {-8*s:.1f} {ys:.1f} L {12*s:.1f} {ys:.1f} C {22*s:.1f} {ys+1*s:.1f}, {32*s:.1f} {ys+6*s:.1f}, {38*s:.1f} {ys+14*s:.1f} C {46*s:.1f} {ys+26*s:.1f}, {50*s:.1f} {ys+56*s:.1f}, {48*s:.1f} {ys+90*s:.1f} C {46*s:.1f} {ys+130*s:.1f}, {42*s:.1f} {hip-50*s:.1f}, {44*s:.1f} {hip+4*s:.1f} Z" fill="{tee}"/>')
        g.append(f'<path d="M {-47*s:.1f} {ys+110*s:.1f} L {45*s:.1f} {ys+110*s:.1f}" stroke="{o.get('stripe', '#eef1f7')}" stroke-width="{12*s:.1f}"/>')
        g.append(f'<path d="M {-15*s:.1f} {ys-2*s:.1f} C {-5*s:.1f} {ys+12*s:.1f}, {11*s:.1f} {ys+12*s:.1f}, {17*s:.1f} {ys+1*s:.1f}" stroke="{teed}" stroke-width="{6*s:.1f}" fill="none" stroke-linecap="round"/>')
        g.append(f'<g transform="translate({hx:.1f} {hy:.1f}) scale({s:.3f})">{boy_head()}</g>')
        g.append(arm(0, ys+16*s, H, s, teed, 26*s, short=True))

    elif kind == 'elder':
        # 19, the man's height, muscular: broad shoulders, deep chest, V taper; fitted T-shirt, jeans, boots
        tee, teed, jean, jeand, boot = "#c9673f", "#b0582f", "#4c5d82", "#3f4e70", "#5b4636"
        tee = o.get('tee', tee); teed = o.get('teed', teed)
        jean = o.get('jean', jean); jeand = o.get('jeand', jeand); boot = o.get('boot', boot)
        g.append(f'<path d="M {-44*s:.1f} {hip-10:.1f} L {6*s:.1f} {hip-10:.1f} L {0*s:.1f} {-16*s:.1f} L {-36*s:.1f} {-16*s:.1f} Z" fill="{jeand}"/>')
        g.append(f'<path d="M {-20*s:.1f} {hip-10:.1f} L {46*s:.1f} {hip-10:.1f} L {32*s:.1f} {-16*s:.1f} L {-2*s:.1f} {-16*s:.1f} Z" fill="{jean}"/>')
        g.append(f'<path d="M {-46*s:.1f} {hip-40*s:.1f} L {46*s:.1f} {hip-40*s:.1f} L {48*s:.1f} {hip+16*s:.1f} L {-46*s:.1f} {hip+16*s:.1f} Z" fill="{jean}"/>')
        g.append(shoe(-40*s, s, o.get("bootd", "#4a3a30"), h=22, long=50)); g.append(shoe(-6*s, s, boot, h=22, long=50))
        # thick neck
        g.append(f'<rect x="{-17*s:.1f}" y="{hy+28*s:.1f}" width="{36*s:.1f}" height="{48*s:.1f}" fill="{SKD}"/>')
        # torso: straight sides like the man, slightly broader shoulders
        g.append(f'<path d="M {-43*s:.1f} {hip-36*s:.1f} C {-45*s:.1f} {hip-90*s:.1f}, {-55*s:.1f} {ys+140*s:.1f}, {-55*s:.1f} {ys+62*s:.1f} C {-54*s:.1f} {ys+30*s:.1f}, {-49*s:.1f} {ys+14*s:.1f}, {-37*s:.1f} {ys+8*s:.1f} C {-27*s:.1f} {ys+3*s:.1f}, {-18*s:.1f} {ys:.1f}, {-10*s:.1f} {ys:.1f} L {14*s:.1f} {ys:.1f} C {24*s:.1f} {ys+1*s:.1f}, {37*s:.1f} {ys+6*s:.1f}, {45*s:.1f} {ys+14*s:.1f} C {55*s:.1f} {ys+26*s:.1f}, {58*s:.1f} {ys+60*s:.1f}, {57*s:.1f} {ys+96*s:.1f} C {55*s:.1f} {ys+140*s:.1f}, {44*s:.1f} {hip-90*s:.1f}, {45*s:.1f} {hip-36*s:.1f} Z" fill="{tee}"/>')
        # hem
        g.append(f'<path d="M {-43*s:.1f} {hip-38*s:.1f} L {45*s:.1f} {hip-38*s:.1f}" stroke="{teed}" stroke-width="{6*s:.1f}"/>')
        # belt
        g.append(f'<rect x="{-46*s:.1f}" y="{hip-34*s:.1f}" width="{94*s:.1f}" height="{11*s:.1f}" rx="4" fill="#3b2a24"/>')
        # crew neck
        g.append(f'<path d="M {-18*s:.1f} {ys-4*s:.1f} C {-6*s:.1f} {ys+10*s:.1f}, {14*s:.1f} {ys+10*s:.1f}, {22*s:.1f} {ys-2*s:.1f}" stroke="{teed}" stroke-width="{6*s:.1f}" fill="none" stroke-linecap="round"/>')
        g.append(f'<g transform="translate({hx:.1f} {hy:.1f}) scale({s:.3f})">{elder_head()}</g>')
        # muscular arm: bare, thick, with a rounded shoulder cap in the T-shirt sleeve
        ax, ay = -2*s, ys+30*s
        ex, ey = -10*s, -0.615*H
        wx, wy = 8*s, -0.485*H
        g.append(f'<path d="M {ax:.1f} {ay:.1f} L {ex:.1f} {ey:.1f} L {wx:.1f} {wy:.1f}" stroke="{SK}" stroke-width="{29*s:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        # biceps bulge
        mx, my = ax + (ex-ax)*0.55, ay + (ey-ay)*0.55
        g.append(f'<ellipse cx="{mx+4*s:.1f}" cy="{my:.1f}" rx="{16*s:.1f}" ry="{36*s:.1f}" fill="{SK}"/>')
        sx, sy = ax + (ex-ax)*0.36, ay + (ey-ay)*0.36
        g.append(f'<path d="M {ax:.1f} {ay:.1f} L {sx:.1f} {sy:.1f}" stroke="{teed}" stroke-width="{39*s:.1f}" fill="none" stroke-linecap="butt"/>')
        g.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="{19.5*s:.1f}" fill="{teed}"/>')
        g.append(f'<path d="M {sx-22*s:.1f} {sy+1*s:.1f} L {sx+22*s:.1f} {sy-1*s:.1f}" stroke="{tee}" stroke-width="{5*s:.1f}"/>')
        g.append(f'<ellipse cx="{wx+3*s:.1f}" cy="{wy+16*s:.1f}" rx="{12*s:.1f}" ry="{16*s:.1f}" fill="{SK}"/>')
    if o.get('scarf'):
        c, cd = o['scarf'], o.get('scarfd', '#00000033')
        sc = (f'<rect x="{-24*s:.1f}" y="{hy+60*s:.1f}" width="{50*s:.1f}" height="{24*s:.1f}" rx="{11*s:.1f}" fill="{c}"/>'
              f'<path d="M {8*s:.1f} {hy+74*s:.1f} L {28*s:.1f} {hy+74*s:.1f} L {32*s:.1f} {hy+170*s:.1f} L {12*s:.1f} {hy+172*s:.1f} Z" fill="{c}"/>'
              f'<path d="M {10*s:.1f} {hy+120*s:.1f} L {30*s:.1f} {hy+119*s:.1f} M {11*s:.1f} {hy+136*s:.1f} L {31*s:.1f} {hy+135*s:.1f}" stroke="{cd}" stroke-width="{5*s:.1f}"/>'
              f'<path d="M {14*s:.1f} {hy+172*s:.1f} L {14*s:.1f} {hy+182*s:.1f} M {22*s:.1f} {hy+171*s:.1f} L {22*s:.1f} {hy+181*s:.1f} M {30*s:.1f} {hy+170*s:.1f} L {30*s:.1f} {hy+180*s:.1f}" stroke="{c}" stroke-width="{3*s:.1f}" stroke-linecap="round"/>')
        key = f'<g transform="translate({hx:.1f} {hy:.1f})'
        for i, el in enumerate(g):
            if el.startswith(key):
                g.insert(i, sc); break
    return ''.join(g), (hx, hy, ys, s)

BIRD = '''<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"/>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"/>
<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"/>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"/>
<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"/>
<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"/>
<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/>
<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/>
<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"/>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"/>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"/>
<circle cx="310" cy="645" r="62" fill="#f4f4f2"/>
<circle cx="336" cy="640" r="6" fill="#2b2e35"/><circle cx="338" cy="637.5" r="2" fill="#ffffff"/>
<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"/>'''

# ---------- scene ----------
a(f'<rect x="0" y="0" width="{W}" height="{HT}" fill="#dfe6ee"/>')
a(f'<rect x="0" y="{FY}" width="{W}" height="{HT-FY}" fill="#efe9de"/>')
a(f'<rect x="0" y="{FY-2}" width="{W}" height="6" fill="#d8cfc0"/>')
# height guides
for ft, inch in [(5, 0), (5, 2), (5, 5), (6, 0)]:
    h = (ft*12 + inch) * 2.54 * PXCM
    y = FY - h
    a(f'<path d="M 440 {y:.1f} L {W-24} {y:.1f}" stroke="#b9c4d2" stroke-width="2" stroke-dasharray="8 10"/>')
    a(f'<text x="428" y="{y+6:.1f}" text-anchor="end" font-family="Inter" font-size="18" fill="#7d8aa6">{ft}′ {inch}″</text>')

cast = [  # kind, x, height (in), label, sub
    ('man',     520, 72, 'The man', 'Dad · 6′ 0″'),
    ('mother',  770, 60, 'The mother', 'the wife, the woman · 5′ 0″'),
    ('elder',  1030, 72, 'The older brother', '19 · 6′ 0″ · the eldest'),
    ('girl',   1290, 65, 'The girl', '16 · 5′ 5″ · the bird’s owner'),
    ('sister', 1540, 62, 'The sister', '18 · 5′ 2″'),
    ('brother',1775, 62, 'The boy', '13 · the little brother · 5′ 2″'),
]
RAD = {'elder': 54, 'man': 54, 'mother': 46, 'girl': 49, 'sister': 47, 'brother': 49}
for kind, x, inch, label, sub in cast:
    Hp = inch * 2.54 * PXCM
    svg, (hx, hy, ys, s) = person(kind, Hp, RAD[kind])
    a(f'<g id="{kind}" transform="translate({x} {FY})">{svg}')
    if kind == 'girl':
        # the cockatiel on her shoulder, at the series' person scale (0.5 of the reference)
        a(f'<g transform="translate({-36*s:.1f} {ys+6:.1f}) scale(0.5) translate(-276 -905)">{BIRD}</g>')
    a('</g>')
    a(f'<text x="{x}" y="{FY+70}" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="30" fill="#262b40">{label}</text>')
    a(f'<text x="{x}" y="{FY+102}" text-anchor="middle" font-family="Inter" font-size="19" fill="#3d4463">{sub}</text>')

a('<text x="64" y="520" font-family="Space Grotesk" font-weight="700" font-size="52" fill="#262b40">Tiny bird.</text>')
a('<text x="64" y="573" font-family="Space Grotesk" font-weight="700" font-size="52" fill="#262b40">The family.</text>')
a('<text x="66" y="618" font-family="Inter" font-size="20" fill="#3d4463">Character lineup, to scale.</text>')
a('<text x="66" y="646" font-family="Inter" font-size="20" fill="#3d4463">6 ft = 810 px. For approval.</text>')

open(os.path.join(HERE, 'inner.svg'), 'w').write('\n'.join(P))
print('ok')
