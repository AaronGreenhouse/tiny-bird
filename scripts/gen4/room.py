import random
random.seed(3)
P = []
a = P.append

def heart(cx, cy, s, col="#e0525a"):
    return (f'<path d="M {cx} {cy+8*s:.1f} C {cx-14*s:.1f} {cy-2*s:.1f}, {cx-10*s:.1f} {cy-16*s:.1f}, {cx} {cy-7*s:.1f} '
            f'C {cx+10*s:.1f} {cy-16*s:.1f}, {cx+14*s:.1f} {cy-2*s:.1f}, {cx} {cy+8*s:.1f} Z" fill="{col}"></path>')

a('<defs><radialGradient id="gGlow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd98a" stop-opacity="0.24"></stop><stop offset="1" stop-color="#ffd98a" stop-opacity="0"></stop></radialGradient>'
  '<clipPath id="gWin"><rect x="196" y="86" width="668" height="458"></rect></clipPath></defs>')

# floor
a('<rect x="0" y="990" width="1080" height="90" fill="#b08a66"></rect>')
a('<rect x="0" y="984" width="1080" height="8" fill="#e6dfd2"></rect>')
a('<ellipse cx="500" cy="1000" rx="250" ry="22" fill="#8c6b8f"></ellipse>')
a('<ellipse cx="500" cy="1000" rx="210" ry="15" fill="#a383a6"></ellipse>')

# big window
a('<rect x="180" y="70" width="700" height="490" rx="8" fill="#f4f1ea"></rect>')
a('<g clip-path="url(#gWin)">')
a('<rect x="196" y="86" width="668" height="458" fill="#a9b8c8"></rect>')
for (x, w) in [(260, 16), (420, 18), (600, 16), (770, 18)]:
    a(f'<rect x="{x-w//2}" y="300" width="{w}" height="250" fill="#6b5240"></rect>')
for (x, y, r, c) in [(230, 300, 80, "#4f7a50"), (330, 250, 90, "#5f8a5c"), (450, 290, 96, "#4f7a50"), (560, 240, 84, "#5f8a5c"), (680, 280, 100, "#4f7a50"), (800, 230, 86, "#5f8a5c"), (870, 320, 80, "#4f7a50"),
                     (260, 410, 90, "#5f8a5c"), (400, 420, 96, "#6c9a66"), (560, 400, 100, "#5f8a5c"), (720, 420, 96, "#6c9a66"), (860, 430, 90, "#5f8a5c")]:
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"></circle>')
a('<rect x="196" y="500" width="668" height="44" fill="#4f7a50"></rect>')
import random as _r
_r.seed(11)
_d=[]
for _ in range(70):
    x=_r.uniform(196,864); y=_r.uniform(90,540); L=_r.uniform(14,26)
    _d.append(f"M {x:.0f} {y:.0f} l {-L*0.25:.1f} {L:.1f}")
a('<path d="'+" ".join(_d)+'" stroke="#e6edf5" stroke-width="2.5" stroke-linecap="round" opacity="0.75"></path>')
a('</g>')
a('<rect x="524" y="86" width="12" height="458" fill="#f4f1ea"></rect>')
a('<rect x="196" y="86" width="668" height="22" fill="#e6dfd2"></rect>')
a('<rect x="196" y="104" width="668" height="6" rx="3" fill="#c9c0b2"></rect>')
a('<rect x="166" y="46" width="728" height="34" rx="17" fill="#eef1f7"></rect>')
a('<rect x="166" y="72" width="728" height="8" rx="4" fill="#d8d2c6"></rect>')
a('<path d="M 846 110 L 846 170" stroke="#a7abb3" stroke-width="2"></path>')
a('<circle cx="846" cy="178" r="7" fill="none" stroke="#a7abb3" stroke-width="3"></circle>')
a('<rect x="196" y="310" width="668" height="10" fill="#f4f1ea"></rect>')
a('<rect x="166" y="556" width="728" height="16" rx="4" fill="#e6dfd2"></rect>')
# posters
a('<rect x="972" y="250" width="90" height="120" fill="#4f6b5c"></rect><circle cx="1017" cy="300" r="24" fill="#f2b632"></circle><path d="M 980 360 L 1010 322 L 1030 344 L 1044 330 L 1056 360 Z" fill="#3a5546"></path>')
a('<rect x="972" y="400" width="90" height="70" fill="#b5694e"></rect><rect x="984" y="414" width="66" height="8" rx="4" fill="#eef1f7"></rect><rect x="984" y="430" width="44" height="8" rx="4" fill="#eef1f7"></rect>')

# warm glow (lamp off-frame) around girl and bird


# cage on a stand, in front of the window (left)
cx0, cy0, cw, ch = 40, 300, 250, 410
a(f'<rect x="{cx0+105}" y="{cy0+ch+20}" width="40" height="{985-(cy0+ch+20)-18}" fill="#2b2e35"></rect>')
a(f'<path d="M {cx0+40} 985 L {cx0+210} 985 L {cx0+190} 965 L {cx0+60} 965 Z" fill="#2b2e35"></path>')
a(f'<rect x="{cx0-6}" y="{cy0+ch}" width="{cw+12}" height="28" rx="6" fill="#4a5275"></rect>')
a(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" fill="#ffffff" opacity="0.18"></rect>')
# perches (behind bars)
for (x1, x2, y) in [(cx0+10, cx0+150, cy0+110), (cx0+100, cx0+cw-10, cy0+210), (cx0+10, cx0+170, cy0+320)]:
    a(f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="10" rx="5" fill="#a8693f"></rect>')
# food and water cups
a(f'<path d="M {cx0+cw-62} {cy0+ch-56} L {cx0+cw-14} {cy0+ch-56} L {cx0+cw-20} {cy0+ch-30} L {cx0+cw-56} {cy0+ch-30} Z" fill="#c9673f"></path>')
a(f'<path d="M {cx0+14} {cy0+ch-56} L {cx0+62} {cy0+ch-56} L {cx0+56} {cy0+ch-30} L {cx0+20} {cy0+ch-30} Z" fill="#6b7fa8"></path>')
# hanging ring and bell
a(f'<path d="M {cx0+190} {cy0+12} L {cx0+190} {cy0+50}" stroke="#4a5275" stroke-width="2"></path>')
a(f'<circle cx="{cx0+190}" cy="{cy0+78}" r="26" stroke="#f2b632" stroke-width="5" fill="none"></circle>')
a(f'<path d="M {cx0+180} {cy0+112} C {cx0+180} {cy0+96}, {cx0+200} {cy0+96}, {cx0+200} {cy0+112} Z" fill="#f2b632"></path>')
# bars
bars = "".join(f'<rect x="{x}" y="{cy0}" width="3" height="{ch}"></rect>' for x in range(cx0, cx0 + cw + 1, 18))
a(f'<g fill="#4a5275">{bars}</g>')
a(f'<rect x="{cx0}" y="{cy0+ch/2-2}" width="{cw}" height="4" fill="#4a5275"></rect>')
# solid top
a(f'<path d="M {cx0-8} {cy0+6} L {cx0+cw+8} {cy0+6} L {cx0+cw+8} {cy0-10} C {cx0+cw-20} {cy0-40}, {cx0+28} {cy0-40}, {cx0-8} {cy0-10} Z" fill="#6b7fa8"></path>')
a(f'<rect x="{cx0+cw/2-6}" y="{cy0-62}" width="12" height="30" rx="6" fill="#6b7fa8"></rect>')
# open door, swung out on the right side
a(f'<rect x="{cx0+cw-70}" y="{cy0+250}" width="60" height="70" fill="#ffffff" opacity="0.25"></rect>')
a(f'<path d="M {cx0+cw-10} {cy0+250} L {cx0+cw+24} {cy0+240} L {cx0+cw+24} {cy0+330} L {cx0+cw-10} {cy0+320} Z" fill="none" stroke="#4a5275" stroke-width="3"></path>')
for k in range(1, 3):
    x = cx0 + cw - 10 + k * 11
    a(f'<path d="M {x} {cy0+250-k*3.3:.1f} L {x} {cy0+320+k*3.3:.1f}" stroke="#4a5275" stroke-width="3"></path>')

