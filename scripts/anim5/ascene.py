# "Tiny bird. Pure dinosaur." (animated): the still's scene with per-frame settings.
# build(p) returns the inner SVG. With build(STILL) it reproduces canonical image #5.
import math
ROOM = open('/home/claude/anim5/room.svg').read()
PROPS = open('/home/claude/anim5/props.svg').read()
WALL, SHADOW = "#b9c8d6", "#93a5b8"
CX, FY = 332, 890                     # her feet (between them), as in the still

STILL = dict(W=1, HL=1, PUFF=1, CREST=1, BEAK=1, EYE='dot', PUP=0, JIT=0, LINES=1, BURST=1, SH=1, HAND=None, BLUSH=0)

TREX = '''<g fill="SH">
<path d="M 952 270 C 932 232, 906 206, 878 194 C 910 204, 938 232, 962 264 Z"></path>
<path d="M 962 262 C 948 222, 930 192, 908 172 C 940 190, 962 222, 974 258 Z"></path>
<path d="M 942 274 C 916 246, 886 230, 858 226 C 892 228, 924 244, 950 268 Z"></path>
<path d="M 566 372 C 640 334, 700 322, 760 330 C 820 300, 860 272, 900 262 C 940 254, 990 262, 1012 282 L 1014 300 L 960 306 L 1006 332 C 992 348, 952 350, 926 342 C 906 362, 882 376, 870 392 L 886 406 L 880 414 L 866 404 C 860 432, 850 452, 832 464 L 846 540 L 872 584 L 828 588 L 812 556 L 792 470 L 760 470 L 774 540 L 792 586 L 748 588 L 734 546 L 716 470 C 680 442, 620 402, 566 372 Z"></path>
</g>
<circle cx="962" cy="280" r="6" fill="WALL"></circle>
<path d="M 970 306 L 976 314 L 982 306 Z M 986 305 L 992 313 L 998 305 Z M 972 326 L 978 318 L 984 326 Z M 988 330 L 994 322 L 1000 330 Z" fill="WALL"></path>'''.replace('SH', SHADOW).replace('WALL', WALL)

# her side-view drawing (drawings.md), as a flat silhouette: her ordinary shadow before she rears up
BIRD_SIL = '''<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z"/><path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z"/>
<ellipse cx="260" cy="780" rx="85" ry="120" transform="rotate(-15 260 780)"/><path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z"/>
<ellipse cx="258" cy="902" rx="15" ry="8"/><ellipse cx="294" cy="902" rx="15" ry="8"/>
<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z"/><path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z"/>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z"/><circle cx="310" cy="645" r="62"/>
<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z"/>'''

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

def shadow(sh):
    # sh 0: her small side-view shadow; 1: the roaring T. rex. In between, one swells as the other fades.
    out = ['<clipPath id="wallclip"><rect x="0" y="0" width="1080" height="592"></rect></clipPath><g clip-path="url(#wallclip)">']
    ob = 1 - ease((sh - 0.25) / 0.35)
    if ob > 0:
        s = 0.42 * (1 + 0.9 * ease(sh / 0.6))
        out.append(f'<g opacity="{ob:.3f}" fill="{SHADOW}" transform="translate(792 590) scale({s:.4f}) translate(-276 -905)">{BIRD_SIL}</g>')
    ot = ease((sh - 0.2) / 0.4)
    if ot > 0:
        s = 0.45 + 0.55 * ease(sh)
        out.append(f'<g opacity="{ot:.3f}" transform="translate(800 588) scale({s:.4f}) translate(-800 -588)">{TREX}</g>')
    out.append('</g>')
    return "\n".join(out)

def hand(x):
    # the girl's hand reaching in from the right (slate-blue sleeve, fair skin); x is the wrist
    if x is None or x > 1275: return ''
    return f'''<g transform="translate({x:.1f} 646) rotate(-10) scale(1.5)">
<path d="M 18 -30 L 420 -46 L 420 40 L 18 30 C 8 10, 8 -10, 18 -30 Z" fill="#6b7fa8"></path>
<rect x="10" y="-32" width="22" height="64" rx="8" fill="#5a6d95"></rect>
<path d="M 4 -20 C -16 -28, -34 -38, -50 -46" stroke="#f1c7a5" stroke-width="15" fill="none" stroke-linecap="round"></path>
<path d="M -50 -13 L -116 -15 M -52 -2 L -124 -1 M -52 9 L -118 12 M -50 19 L -104 23" stroke="#f1c7a5" stroke-width="11.5" fill="none" stroke-linecap="round"></path>
<path d="M 14 -24 C -10 -26, -34 -22, -56 -19 C -60 -6, -60 10, -54 25 C -30 30, -8 30, 14 26 Z" fill="#f1c7a5"></path>
<path d="M -2 -16 C -14 -20, -24 -26, -32 -32" stroke="#e2ae8c" stroke-width="3" fill="none" stroke-linecap="round"></path>
<path d="M -60 -13 L -70 -13.5 M -62 -2 L -72 -2 M -61 9 L -71 9.5 M -58 19 L -66 20" stroke="#e2ae8c" stroke-width="2.5" fill="none" stroke-linecap="round"></path>
</g>'''

def bird(p):
    W, HL, PUFF, B = p['W'], p['HL'], p['PUFF'], p['BEAK']
    out = []
    o = out.append
    # wings: raised in the heart/V at W=1; folded down beside the body at W=0 (flipped and shrunk about the shoulder)
    sy = -0.5 + 1.5 * W
    sx = 0.62 + 0.38 * W
    for side, fill, lines, lc in ((1, '#62666f', 'M 120 -290 C 138 -360, 122 -430, 84 -480 M 92 -270 C 104 -340, 92 -410, 60 -460', '#51555d'),
                                  (-1, '#6e737c', 'M -120 -290 C -138 -360, -122 -430, -84 -480 M -92 -270 C -104 -340, -92 -410, -60 -460', '#5a5e66')):
        px, py = side * 40, -230
        wing = (f'<path d="M {side*40} -230 C {side*150} -230, {side*190} -380, {side*110} -480 C {side*70} -530, {side*20} -565, {-side*25} -582 '
                f'C {-side*(-10)} -540, {side*40} -470, {side*40} -380 C {side*40} -320, {side*30} -270, {side*10} -240 Z" fill="{fill}"></path>')
        o(f'<g transform="translate({px} {py}) scale({sx:.4f} {sy:.4f}) translate({-px} {-py})">{wing}'
          f'<path d="{lines}" stroke="{lc}" stroke-width="4" fill="none" stroke-linecap="round"></path></g>')
    # body: sleeker when calm, full size when puffed
    bx, by = 0.9 + 0.1 * PUFF, 0.95 + 0.05 * PUFF
    o(f'<g transform="scale({bx:.4f} {by:.4f})">')
    o('<ellipse cx="0" cy="-150" rx="124" ry="150" fill="#8a8f98"></ellipse>')
    o('<ellipse cx="0" cy="-118" rx="78" ry="112" fill="#a7abb3"></ellipse>')
    o('</g>')
    for sx_ in (-1, 1):
        o(f'<rect x="{sx_*62-7}" y="-26" width="14" height="22" fill="#b9a7a0"></rect>')
        o(f'<ellipse cx="{sx_*62}" cy="-4" rx="30" ry="10" fill="#b9a7a0"></ellipse>')
        o(f'<path d="M {sx_*62-22} -2 L {sx_*62-30} 8 M {sx_*62} 0 L {sx_*62} 10 M {sx_*62+22} -2 L {sx_*62+30} 8" stroke="#8f7d77" stroke-width="5" stroke-linecap="round"></path>')
    # head group: raised at HL=0, low and thrust forward at HL=1
    dy = (1 - HL) * -112
    o(f'<g transform="translate({p["JIT"]:.2f} {dy:.2f})">')
    cs = 0.72 + 0.28 * p['CREST']      # crest height, scaled up from its base
    o(f'<g transform="translate(0 -190) scale({0.9 + 0.1 * p["CREST"]:.4f} {cs:.4f}) translate(0 190)">')
    o('<path d="M -14 -186 C -26 -230, -40 -270, -60 -300 C -32 -276, -12 -240, 0 -190 Z" fill="#c3c6cb"></path>')
    o('<path d="M 14 -186 C 26 -230, 40 -270, 58 -296 C 30 -274, 12 -240, 0 -190 Z" fill="#d4d6d9"></path>')
    o('<path d="M -9 -190 C -8 -240, -4 -290, 0 -330 C 6 -290, 10 -240, 9 -190 Z" fill="#ecece8"></path>')
    o('</g>')
    o('<circle cx="0" cy="-95" r="100" fill="#f4f4f2"></circle>')
    e, px = p['EYE'], p['PUP'] * 7
    for s in (-1, 1):
        ex = s * 50
        if e == 'dot':
            o(f'<circle cx="{ex+px:.1f}" cy="-118" r="12" fill="#2b2e35"></circle>')
            o(f'<circle cx="{ex+px+5:.1f}" cy="-122" r="4" fill="#ffffff"></circle>')
        elif e == 'shut':
            o(f'<path d="M {ex-13} -118 Q {ex} -112 {ex+13} -118" stroke="#2b2e35" stroke-width="4.5" fill="none" stroke-linecap="round"></path>')
        elif e == 'happy':
            o(f'<path d="M {ex-13} -114 Q {ex} -130 {ex+13} -114" stroke="#2b2e35" stroke-width="4.5" fill="none" stroke-linecap="round"></path>')
    if p['BLUSH'] > 0:
        for s in (-1, 1):
            o(f'<ellipse cx="{s*52}" cy="-84" rx="17" ry="10" fill="#f2a7a0" opacity="{0.7*p["BLUSH"]:.3f}"></ellipse>')
    # beak: B=0 closed (upper beak only); B=1 wide open as in the still
    if B > 0.03:
        o(f'<g transform="translate(0 -62) scale({0.7 + 0.3 * B:.4f} {B:.4f}) translate(0 62)">')
        o('<ellipse cx="0" cy="-26" rx="30" ry="38" fill="#4a2f35"></ellipse>')
        o('<ellipse cx="0" cy="-8" rx="14" ry="10" fill="#d98b95"></ellipse>')
        o('<path d="M -28 -14 C -24 18, 24 18, 28 -14 C 14 2, -14 2, -28 -14 Z" fill="#8a807c"></path>')
        o('</g>')
    if p['BLUSH'] > 0 and B < 0.05:
        for s in (-1, 1):   # beak-corner smile creases
            o(f'<path d="M {s*24} -52 Q {s*34} -54 {s*38} -64" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round" opacity="{p["BLUSH"]:.3f}"></path>')
    o('<path d="M -30 -92 C -28 -70, -15 -48, 0 -36 C 15 -48, 28 -70, 30 -92 C 15 -101, -15 -101, -30 -92 Z" fill="#9a8f8c"></path>')
    o('<circle cx="-8" cy="-88" r="2.6" fill="#6e6460"></circle><circle cx="8" cy="-88" r="2.6" fill="#6e6460"></circle>')
    o('</g>')
    return f'<g transform="translate({CX} {FY})">' + "\n".join(out) + '</g>', dy

def build(p):
    P = [ROOM, shadow(p['SH']), PROPS, hand(p['HAND'])]
    b, dy = bird(p)
    P.append(b)
    if p['LINES'] > 0:
        L = p['LINES']
        # shriek lines, grown out from their inner ends; they follow the head
        segs = [(273, 727, 245, 708), (467, 727, 495, 708), (254, 775, 220, 769), (486, 775, 520, 769), (256, 826, 223, 834), (484, 826, 517, 834)]
        d = " ".join(f'M {x0} {y0} L {x0 + (x1-x0)*L:.1f} {y0 + (y1-y0)*L:.1f}' for x0, y0, x1, y1 in segs)
        P.append(f'<g transform="translate({-38 + p["JIT"]:.2f} {dy:.2f})"><path d="{d}" stroke="#f2b632" stroke-width="9" stroke-linecap="round"></path></g>')
    if p['BURST'] > 0:
        s = p['BURST']
        P.append(f'<g transform="translate(178 190) scale({s:.4f}) translate(-178 -190)">')
        P.append('<path d="M 60 150 L 104 128 L 120 92 L 150 124 L 196 100 L 206 136 L 262 120 L 252 152 L 300 160 L 262 186 L 292 216 L 240 216 L 238 256 L 196 232 L 160 262 L 146 226 L 96 240 L 108 206 L 54 196 L 88 174 Z" fill="#f2b632"></path>')
        P.append('<text x="178" y="194" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="46" fill="#262b40" transform="rotate(-8 178 180)">SKREEE!</text>')
        P.append('<path d="M 222 236 L 268 222 L 330 318 Z" fill="#f2b632"></path>')
        P.append('</g>')
    return "\n".join(x for x in P if x)
