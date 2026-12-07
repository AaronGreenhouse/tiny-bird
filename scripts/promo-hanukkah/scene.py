# Happy Hanukkah promo (1080 x 1080), final: a clear night window, the menorah on the sill
# (8th night), the bird in a Maccabee helmet and cape daydreaming about the Maccabees:
# in her cloud bubble she stands guard as a Maccabee (helmet, cape, shield, hammer raised)
# before the rededicated Temple, its seven-branched menorah lit. Logo hangs top left.
# Usage: python3 scene.py  -> writes inner.svg next to itself
import os, re, sys, math, random
E = os.environ.get
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = E('LOGO', '/mnt/project-files/tiny-bird-project/images/logo/tiny-bird-logo.svg')
LW = float(E('LW', 290)); LCX = float(E('LCX', 282)); LTOP = float(E('LTOP', 96))
SILL = float(E('SILL', 772))
BX = float(E('BX', 812)); BS = float(E('BS', 0.6))
MX = float(E('MX', 330))
DCX, DCY, DRX, DRY = float(E('DCX', 714)), float(E('DCY', 272)), float(E('DRX', 232)), float(E('DRY', 160))
HEADTILT = float(E('TILT', -14))

CREST = '''<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"/>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"/>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"/>'''
BR, BD = '#d9b25c', '#a8823e'          # brass / bronze
CAPE, CAPED = '#b5694e', '#9a5940'

def bird(dream=False, tilt=0.0):
    """The side-view bird (facing right, drawings.md coordinates) as a Maccabee:
    bronze helmet with her crest through the top, terracotta cape behind her.
    dream=True: wing raised with a hammer, a round shield, a flying cape, eyes wide and proud."""
    p = []
    if dream:   # cape flying out behind
        p.append(f'<path d="M 246 700 C 170 720, 110 790, 60 850 C 100 846, 120 870, 150 880 C 150 900, 180 916, 206 920 C 220 860, 246 780, 268 714 Z" fill="{CAPE}"/>')
        p.append(f'<path d="M 246 700 C 200 730, 160 790, 140 840 C 160 830, 175 840, 186 850 C 206 800, 236 750, 262 712 Z" fill="{CAPED}"/>')
    else:       # cape hanging down her back
        p.append(f'<path d="M 240 700 C 186 750, 158 840, 140 930 C 170 920, 196 930, 214 926 C 220 860, 244 780, 266 712 Z" fill="{CAPE}"/>')
    p.append('''<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"/>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"/>
<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"/>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"/>''')
    if dream:   # wing raised up and back, gripping the hammer
        p.append('<path d="M 150 548 L 112 452" stroke="#6b5240" stroke-width="12" stroke-linecap="round"/>')
        p.append('<g transform="rotate(-22 112 452)"><rect x="80" y="434" width="64" height="34" rx="5" fill="#5f646d"/><rect x="80" y="434" width="64" height="10" rx="4" fill="#7b8089"/></g>')
        p.append('<path d="M 228 700 C 200 650, 170 600, 140 540 C 168 552, 196 590, 268 690 C 262 730, 244 740, 228 700 Z" fill="#6e737c"/>')
        p.append('<path d="M 196 628 C 186 610, 172 588, 162 570 C 178 582, 196 604, 210 626 Z" fill="#f1f1ee"/>')
    else:
        p.append('<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"/>')
        p.append('<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"/>')
    p.append('<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/><ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/>')
    if dream:   # round bronze shield on her chest
        p.append(f'<circle cx="322" cy="804" r="54" fill="{BD}"/><circle cx="322" cy="804" r="46" fill="{BR}"/>'
                 f'<circle cx="322" cy="804" r="30" fill="none" stroke="{BD}" stroke-width="4"/><circle cx="322" cy="804" r="10" fill="{BD}"/>')
    # head group (turns as one)
    h = [CREST, '<circle cx="310" cy="645" r="62" fill="#f4f4f2"/>']
    # bronze helmet: dome over the top of the head, brim, cheek guard; crest pokes out through the top
    h.append(f'<path d="M 250 628 C 250 590, 278 572, 310 572 C 344 572, 370 592, 370 626 Z" fill="{BR}"/>')
    h.append(f'<path d="M 246 622 L 374 620 L 374 632 L 246 634 Z" fill="{BD}"/>')
    h.append(f'<path d="M 250 632 L 276 632 L 274 676 C 266 682, 254 680, 250 672 Z" fill="{BR}"/>')
    h.append(f'<path d="M 300 588 C 302 580, 318 578, 324 588 Z" fill="{BD}"/>')
    h.append(CREST)
    if dream:   # wide, proud eye under a raised brow
        h.append('<circle cx="336" cy="648" r="7" fill="#2b2e35"/><circle cx="338.5" cy="645.5" r="2.2" fill="#ffffff"/>')
    else:       # dreamy: dot eye with a heavy lid
        h.append('<circle cx="336" cy="648" r="7" fill="#2b2e35"/><circle cx="338.5" cy="647" r="2" fill="#ffffff"/>'
                 '<path d="M 327 646 C 328 638, 344 638, 345 646 Z" fill="#f4f4f2"/>'
                 '<path d="M 327 646 Q 336 641 345 646" stroke="#2b2e35" stroke-width="3" fill="none" stroke-linecap="round"/>')
    h.append('<ellipse cx="346" cy="666" rx="13" ry="8" fill="#f2a7a0" fill-opacity="0.7"/>')
    h.append('<path d="M 357 662 Q 352 668 344 666" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    h.append('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"/>')
    p.append(f'<g transform="rotate({tilt} 310 645)">' + ''.join(h) + '</g>')
    return ''.join(p)

o = []; a = o.append
a('<defs><radialGradient id="hglow" cx="0.5" cy="0.5" r="0.5">'
  '<stop offset="0" stop-color="#ffd98a" stop-opacity="0.5"/><stop offset="0.55" stop-color="#ffd98a" stop-opacity="0.14"/>'
  '<stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>'
  '<linearGradient id="hdawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb3e0"/>'
  '<stop offset="0.6" stop-color="#f6c99a"/><stop offset="1" stop-color="#f3a77a"/></linearGradient>'
  '<clipPath id="hwin"><rect x="120" y="96" width="840" height="660"/></clipPath>'
  f'<clipPath id="hdream"><ellipse cx="{DCX}" cy="{DCY}" rx="{DRX}" ry="{DRY}"/></clipPath></defs>')
a('<rect width="1080" height="1080" fill="#262b40"/>')
# window: clear night, the street across the way
a('<rect x="104" y="80" width="872" height="692" fill="#3d4463"/><rect x="120" y="96" width="840" height="660" fill="#151a33"/>')
a('<g clip-path="url(#hwin)">')
rnd = random.Random(7)
for _ in range(40):
    x, y = rnd.uniform(130, 950), rnd.uniform(110, 520)
    a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([1.6,2.2,2.6])}" fill="#f3eed8" opacity="{rnd.uniform(.5,.95):.2f}"/>')
for (x, y, w, h) in [(110, 560, 190, 110), (300, 590, 150, 90), (450, 548, 210, 120), (660, 584, 150, 95), (810, 556, 190, 115)]:
    a(f'<rect x="{x}" y="{y}" width="{w}" height="300" fill="#232a4a"/>')
    a(f'<path d="M {x-14} {y} L {x+w/2} {y-h*0.62} L {x+w+14} {y} Z" fill="#2d3558"/>')
    for k in range(2):
        a(f'<rect x="{x + w*0.22 + k*w*0.4:.0f}" y="{y+26}" width="{w*0.18:.0f}" height="30" fill="#ffd98a" opacity="0.85"/>')
for (tx, ty, tr) in [(300, 640, 46), (640, 650, 40), (1000, 630, 50)]:
    a(f'<rect x="{tx-5}" y="{ty}" width="10" height="80" fill="#1b2038"/><circle cx="{tx}" cy="{ty-10}" r="{tr}" fill="#1f2642"/>')
a('<path d="M 120 690 C 340 680, 700 686, 960 676 L 960 760 L 120 760 Z" fill="#1d2238"/>')
a('</g>')
a('<rect x="533" y="96" width="14" height="660" fill="#3d4463"/><rect x="120" y="420" width="840" height="12" fill="#3d4463"/>')
a(f'<ellipse cx="{MX}" cy="{SILL-210}" rx="300" ry="280" fill="url(#hglow)"/>')

# logo, hanging from a cord
src = open(LOGO).read()
inner = re.search(r'<svg[^>]*>(.*)</svg>', src, re.S).group(1)
inner = re.sub(r'<title>.*?</title>|<metadata>.*?</metadata>', '', inner, flags=re.S)
inner = inner.replace('id="', 'id="hl_').replace('url(#', 'url(#hl_')
s = LW / 852; lx = LCX - 478 * s; ly = LTOP - 40 * s
rx_, ry_ = lx + 465 * s, ly + 60 * s
a(f'<path d="M {rx_:.1f} 0 L {rx_:.1f} {ry_:.1f}" stroke="#9a5940" stroke-width="4"/>')
a(f'<g transform="translate({lx:.2f} {ly:.2f}) scale({s:.5f})">{inner}</g>')

# sill
a(f'<rect x="76" y="{SILL}" width="928" height="22" rx="4" fill="#6b5240"/><rect x="88" y="{SILL+22}" width="904" height="18" fill="#4a3a30"/>')

# hanukkiah: 8 candles and the raised shamash, all lit
cy = SILL - 176
a(f'<path d="M {MX-70} {SILL} C {MX-60} {SILL-22}, {MX-22} {SILL-28}, {MX-12} {SILL-40} L {MX+12} {SILL-40} C {MX+22} {SILL-28}, {MX+60} {SILL-22}, {MX+70} {SILL} Z" fill="{BD}"/>')
a(f'<rect x="{MX-9}" y="{cy-6}" width="18" height="{SILL-40-cy+6}" fill="{BR}"/>')
for r in (40, 80, 120, 160):
    a(f'<path d="M {MX-r} {cy} A {r} {r*0.92} 0 0 0 {MX+r} {cy}" stroke="{BR}" stroke-width="10" fill="none"/>')
a(f'<ellipse cx="{MX}" cy="{cy+60}" rx="14" ry="10" fill="{BD}"/>')
def candle(x, top, h, col, stripe, k=1.0):
    a(f'<rect x="{x-8*k}" y="{top}" width="{16*k}" height="{h}" rx="2" fill="{col}"/>')
    if stripe:
        a(f'<path d="M {x-8*k} {top+h*0.35} L {x+8*k} {top+h*0.25} L {x+8*k} {top+h*0.4} L {x-8*k} {top+h*0.5} Z" fill="{stripe}"/>')
    a(f'<path d="M {x} {top-44*k} C {x+10*k} {top-28*k}, {x+11*k} {top-14*k}, {x} {top-8*k} C {x-11*k} {top-14*k}, {x-10*k} {top-28*k}, {x} {top-44*k} Z" fill="#f2b632"/>')
    a(f'<path d="M {x} {top-30*k} C {x+5*k} {top-22*k}, {x+5*k} {top-14*k}, {x} {top-11*k} C {x-5*k} {top-14*k}, {x-5*k} {top-22*k}, {x} {top-30*k} Z" fill="#ffe3a3"/>')
for i, x in enumerate([MX + d for d in (-160, -120, -80, -40, 40, 80, 120, 160)]):
    a(f'<rect x="{x-14}" y="{cy-12}" width="28" height="12" rx="3" fill="{BD}"/>')
    blue = i % 2 == 0
    candle(x, cy-76, 64, '#6b7fa8' if blue else '#eef1f7', '#eef1f7' if blue else '#6b7fa8')
a(f'<rect x="{MX-16}" y="{cy-52}" width="32" height="14" rx="3" fill="{BD}"/><rect x="{MX-6}" y="{cy-40}" width="12" height="40" fill="{BR}"/>')
candle(MX, cy-116, 64, '#eef1f7', '#c9a45c')

# the daydream bubble: ring of pale circles, trail of three to her head
ring = []
for k in range(14):
    t = 2 * math.pi * k / 14
    ring.append(f'<circle cx="{DCX + DRX*math.cos(t):.0f}" cy="{DCY + DRY*math.sin(t):.0f}" r="{44 if k % 2 else 48}"/>')
headx, heady = BX - (310-276)*BS, SILL - (908-645)*BS
tr = [(0.25, 16), (0.55, 11), (0.8, 7)]
bx0, by0 = DCX + 40, DCY + DRY + 30
for f, r in tr:
    ring.append(f'<circle cx="{bx0 + (headx-40-bx0)*f:.0f}" cy="{by0 + (heady-70-by0)*f:.0f}" r="{r}"/>')
a('<g fill="#eef1f7">' + ''.join(ring) + f'<ellipse cx="{DCX}" cy="{DCY}" rx="{DRX}" ry="{DRY}"/></g>')

# the dream: dawn over the Temple hill, the Temple's seven-branched menorah lit in its doorway,
# and her, a Maccabee, hammer raised
L, T = DCX - DRX, DCY - DRY
a('<g clip-path="url(#hdream)">')
a(f'<rect x="{L}" y="{T}" width="{2*DRX}" height="{2*DRY}" fill="url(#hdawn)"/>')
a(f'<circle cx="{DCX+40}" cy="{DCY+70}" r="40" fill="#fff0c9"/>')
a(f'<path d="M {L} {DCY+80} L {L+90} {DCY+20} L {L+150} {DCY+60} L {L+260} {DCY-10} L {L+360} {DCY+70} L {L+464} {DCY+30} L {L+464} {DCY+200} L {L} {DCY+200} Z" fill="#7d8aa6"/>')
a(f'<path d="M {L} {DCY+120} C {L+120} {DCY+70}, {L+260} {DCY+80}, {L+464} {DCY+110} L {L+464} {DCY+200} L {L} {DCY+200} Z" fill="#c9a477"/>')
# the Temple (cream stone): platform, building, columns, a tall doorway glowing gold
tx0 = L + 60
a(f'<rect x="{tx0-14}" y="{DCY+62}" width="196" height="16" fill="#d8cfc0"/>')
a(f'<rect x="{tx0}" y="{DCY-58}" width="168" height="122" fill="#e9e2d2"/>')
a(f'<rect x="{tx0+44}" y="{DCY-96}" width="80" height="40" fill="#e9e2d2"/>')
a(f'<rect x="{tx0-6}" y="{DCY-64}" width="180" height="10" fill="#d8cfc0"/><rect x="{tx0+38}" y="{DCY-102}" width="92" height="10" fill="#d8cfc0"/>')
for cx_ in (tx0+14, tx0+34, tx0+134, tx0+154):
    a(f'<rect x="{cx_-5}" y="{DCY-48}" width="10" height="110" fill="#d8cfc0"/>')
a(f'<path d="M {tx0+56} {DCY+62} L {tx0+56} {DCY-10} C {tx0+56} {DCY-34}, {tx0+112} {DCY-34}, {tx0+112} {DCY-10} L {tx0+112} {DCY+62} Z" fill="#f2b632"/>')
mx2, my2 = tx0 + 84, DCY + 52     # seven-branched menorah in the doorway
a(f'<rect x="{mx2-12}" y="{my2}" width="24" height="8" fill="{BD}"/><rect x="{mx2-2}" y="{my2-40}" width="4" height="40" fill="{BD}"/>')
for r in (8, 16, 24):
    a(f'<path d="M {mx2-r} {my2-40} A {r} {r} 0 0 0 {mx2+r} {my2-40}" stroke="{BD}" stroke-width="3.5" fill="none"/>')
for d in (-24, -16, -8, 0, 8, 16, 24):
    a(f'<path d="M {mx2+d} {my2-54} C {mx2+d+3.5} {my2-48}, {mx2+d+3} {my2-43}, {mx2+d} {my2-41} C {mx2+d-3} {my2-43}, {mx2+d-3.5} {my2-48}, {mx2+d} {my2-54} Z" fill="#fff6d8"/>')
# her rock and her
rx0 = DCX + 100
a(f'<path d="M {rx0-70} {DCY+130} C {rx0-60} {DCY+92}, {rx0-20} {DCY+100}, {rx0+10} {DCY+104} C {rx0+50} {DCY+100}, {rx0+80} {DCY+120}, {rx0+86} {DCY+130} Z" fill="#9a7658"/>')
DS = 0.36
a(f'<g transform="translate({rx0} {DCY+104}) scale({-DS} {DS}) translate(-276 -908)">{bird(dream=True, tilt=-6)}</g>')
a('</g>')

# the real bird on the sill, facing the candles, head lifted toward her daydream
a(f'<g transform="translate({BX} {SILL}) scale({-BS} {BS}) translate(-276 -908)">{bird(dream=False, tilt=HEADTILT)}</g>')

a('<text x="540" y="962" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="96" letter-spacing="-1.5">'
  '<tspan fill="#eef1f7">Happy </tspan><tspan fill="#f2b632">Hanukkah</tspan></text>')
open(os.path.join(HERE, 'inner.svg'), 'w').write('\n'.join(o))
print('ok')
