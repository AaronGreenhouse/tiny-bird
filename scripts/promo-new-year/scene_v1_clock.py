# Happy New Year promo (1080 x 1080), draft 1: midnight on New Year's Eve. The bird, in a party hat,
# perches on top of a big wall clock whose hands both point to twelve, blowing a party horn toward a
# window where fireworks burst over the houses across the street. The logo hangs from a cord top left.
# Usage: python3 scene.py  -> writes inner.svg next to itself
import os, re, math, random
E = os.environ.get
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = E('LOGO', '/mnt/project-files/tiny-bird-project/images/logo/tiny-bird-logo.svg')
LW = float(E('LW', 250)); LCX = float(E('LCX', 170)); LTOP = float(E('LTOP', 70))
CX, CY, CR = float(E('CX', 400)), float(E('CY', 630)), float(E('CR', 180))   # the clock
BS = float(E('BS', 0.64))                                                    # bird scale
WX0, WY0, WX1, WY1 = 640, 90, 1000, 720                                      # window glass

CREST = '''<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"/>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"/>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"/>'''
TAIL = ('<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"/>'
        '<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"/>')

def bird_body():
    """Side-view bird from drawings.md minus the tail (the tail hangs behind the clock)."""
    p = ['<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"/>',
         '<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"/>',
         '<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"/>',
         '<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"/>',
         '<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/><ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/>']
    h = [CREST, '<circle cx="310" cy="645" r="62" fill="#f4f4f2"/>']
    # party hat (from the "Four moods" sheet), tipped forward on her head, crest still in front of it at the back
    h.append('<path d="M 300 596 L 362 610 L 352 506 Z" fill="#6b7fa8"/>'
             '<path d="M 341 532 L 356 548 L 358 568 L 333 552 Z" fill="#eef1f7"/>'
             '<path d="M 326 568 L 359 586 L 361 606 L 318 590 Z" fill="#eef1f7"/>'
             '<path d="M 296 592 L 364 606 L 362 618 L 294 604 Z" fill="#f2b632"/>'
             '<circle cx="352" cy="504" r="12" fill="#f2b632"/>')
    h.append(CREST)
    # happy, squeezed-shut eye and blush: she's blowing hard
    h.append('<path d="M 326 646 Q 336 634 346 646" stroke="#2b2e35" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
             '<ellipse cx="344" cy="668" rx="13" ry="8" fill="#f2a7a0" fill-opacity="0.7"/>')
    h.append('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"/>')
    # party horn: mouthpiece in the beak tip, a striped paper tube blown straight out, ending in a little curl
    h.append('<rect x="380" y="657" width="22" height="13" rx="4" fill="#c9673f"/>')
    x = 398
    for k in range(8):
        col = '#e0525a' if k % 2 == 0 else '#eef1f7'
        h.append(f'<rect x="{x + k*24}" y="{656 - k*0.6:.1f}" width="25" height="{18 + k*0.5:.1f}" fill="{col}"/>')
    h.append('<path d="M 590 652 C 626 646, 640 618, 622 602 C 606 590, 588 606, 600 618 C 608 626, 618 618, 612 612" '
             'stroke="#e0525a" stroke-width="16" fill="none" stroke-linecap="round"/>')
    # a little fringe of tassels at the tube's mouth
    h.append('<path d="M 594 650 L 612 640 M 596 672 L 616 680" stroke="#f2b632" stroke-width="5" stroke-linecap="round"/>')
    return ''.join(p) + f'<g transform="rotate(-8 310 645)">' + ''.join(h) + '</g>'

o = []; a = o.append
a('<defs><radialGradient id="nglow" cx="0.5" cy="0.5" r="0.5">'
  '<stop offset="0" stop-color="#ffd98a" stop-opacity="0.45"/><stop offset="0.5" stop-color="#ffd98a" stop-opacity="0.12"/>'
  '<stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>'
  f'<clipPath id="nwin"><rect x="{WX0}" y="{WY0}" width="{WX1-WX0}" height="{WY1-WY0}"/></clipPath></defs>')
a('<rect width="1080" height="1080" fill="#262b40"/>')

# window: midnight sky, fireworks over the houses across the street
a(f'<rect x="{WX0-16}" y="{WY0-16}" width="{WX1-WX0+32}" height="{WY1-WY0+32}" fill="#3d4463"/>')
a(f'<rect x="{WX0}" y="{WY0}" width="{WX1-WX0}" height="{WY1-WY0}" fill="#151a33"/>')
a('<g clip-path="url(#nwin)">')
rnd = random.Random(11)
for _ in range(22):
    a(f'<circle cx="{rnd.uniform(WX0+10, WX1-10):.0f}" cy="{rnd.uniform(WY0+10, 520):.0f}" r="{rnd.choice([1.6, 2.2])}" fill="#f3eed8" opacity="{rnd.uniform(.4, .8):.2f}"/>')
a('<ellipse cx="830" cy="270" rx="230" ry="230" fill="url(#nglow)"/>')
def burst(x, y, r, col, n=16, tip=None, rot=0.0):
    for k in range(n):
        t = rot + 2 * math.pi * k / n
        c, s = math.cos(t), math.sin(t)
        a(f'<path d="M {x + c*r*0.32:.1f} {y + s*r*0.32:.1f} L {x + c*r*0.82:.1f} {y + s*r*0.82:.1f}" stroke="{col}" stroke-width="{max(3, r/18):.1f}" stroke-linecap="round"/>')
        a(f'<circle cx="{x + c*r:.1f}" cy="{y + s*r:.1f}" r="{max(2.5, r/22):.1f}" fill="{tip or col}"/>')
burst(830, 270, 120, '#f2b632', 18, '#ffe3a3')
burst(706, 180, 62, '#e0525a', 12, rot=0.2)
burst(940, 440, 70, '#8fb3e0', 14, '#eef1f7', rot=0.1)
burst(720, 420, 40, '#eef1f7', 10, rot=0.3)
# a rising trail for the next one
a('<path d="M 900 620 C 896 580, 892 560, 890 540" stroke="#f3eed8" stroke-width="3" stroke-dasharray="6 8" stroke-linecap="round" fill="none" opacity="0.8"/>')
# the three houses across the street
for (x, y, w, h) in [(620, 580, 140, 90), (770, 556, 130, 100), (900, 590, 130, 86)]:
    a(f'<rect x="{x}" y="{y}" width="{w}" height="300" fill="#232a4a"/>')
    a(f'<path d="M {x-12} {y} L {x+w/2} {y-h*0.62} L {x+w+12} {y} Z" fill="#2d3558"/>')
    for k in range(2):
        a(f'<rect x="{x + w*0.2 + k*w*0.42:.0f}" y="{y+28}" width="{w*0.18:.0f}" height="28" fill="#ffd98a" opacity="0.85"/>')
a(f'<path d="M {WX0} 690 C 760 682, 880 688, {WX1} 680 L {WX1} {WY1} L {WX0} {WY1} Z" fill="#1d2238"/>')
a('</g>')
a(f'<rect x="{(WX0+WX1)/2-7}" y="{WY0}" width="14" height="{WY1-WY0}" fill="#3d4463"/>')
a(f'<rect x="{WX0-30}" y="{WY1+16}" width="{WX1-WX0+60}" height="18" rx="4" fill="#6b5240"/>')

# logo, hanging from a cord
src = open(LOGO).read()
inner = re.search(r'<svg[^>]*>(.*)</svg>', src, re.S).group(1)
inner = re.sub(r'<title>.*?</title>|<metadata>.*?</metadata>', '', inner, flags=re.S)
inner = inner.replace('id="', 'id="nl_').replace('url(#', 'url(#nl_')
s = LW / 852; lx = LCX - 478 * s; ly = LTOP - 40 * s
rx_, ry_ = lx + 465 * s, ly + 60 * s
a(f'<path d="M {rx_:.1f} 0 L {rx_:.1f} {ry_:.1f}" stroke="#9a5940" stroke-width="4"/>')
a(f'<g transform="translate({lx:.2f} {ly:.2f}) scale({s:.5f})">{inner}</g>')

# the bird stands on top of the clock; her tail hangs down over the front of its rim
top = CY - CR
BT = f'translate({CX} {top + 6}) scale({BS}) translate(-276 -905)'
# the clock: terracotta rim, cream face, twelve ticks, both hands on twelve
a(f'<circle cx="{CX}" cy="{CY}" r="{CR}" fill="#b5694e"/><circle cx="{CX}" cy="{CY}" r="{CR-20}" fill="#eef1f7"/>')
for k in range(12):
    t = 2 * math.pi * k / 12
    r0, r1, w = (CR-60, CR-34, 9) if k % 3 == 0 else (CR-48, CR-34, 5)
    a(f'<path d="M {CX + math.sin(t)*r0:.1f} {CY - math.cos(t)*r0:.1f} L {CX + math.sin(t)*r1:.1f} {CY - math.cos(t)*r1:.1f}" stroke="#3d4463" stroke-width="{w}" stroke-linecap="round"/>')
a(f'<path d="M {CX} {CY+14} L {CX} {CY-CR+62}" stroke="#262b40" stroke-width="8" stroke-linecap="round"/>')
a(f'<path d="M {CX} {CY+10} L {CX} {CY-CR+92}" stroke="#262b40" stroke-width="16" stroke-linecap="round"/>')
a(f'<circle cx="{CX}" cy="{CY}" r="13" fill="#c9673f"/>')
a(f'<g transform="{BT}">{TAIL}{bird_body()}</g>')

# confetti tumbling from the horn's end
rnd = random.Random(5)
cols = ['#f2b632', '#e0525a', '#6b7fa8', '#6f9a6a', '#c9673f', '#eef1f7']
hx, hy = CX + (600 - 276) * BS, top + 6 + (640 - 905) * BS
for k in range(16):
    while True:   # a loose cloud around the horn's mouth, kept off the window and the bird
        x = hx + rnd.gauss(0, 38); y = hy + rnd.gauss(30, 60)
        if x < WX0 - 40 and x > hx - 50: break
    a(f'<rect x="{x:.0f}" y="{y:.0f}" width="{rnd.choice([10, 12, 14])}" height="7" rx="1.5" fill="{cols[k % len(cols)]}" transform="rotate({rnd.uniform(-60, 60):.0f} {x:.0f} {y:.0f})"/>')

a('<text x="540" y="968" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="96" letter-spacing="-1.5">'
  '<tspan fill="#eef1f7">Happy </tspan><tspan fill="#f2b632">New Year</tspan></text>')
open(os.path.join(HERE, 'inner.svg'), 'w').write('\n'.join(o))
print('ok')
