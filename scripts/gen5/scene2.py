exec(open('/home/claude/gen5/room2.py').read())
import os

# ---- framed Archaeopteryx fossil print, upper centre ----
a('<g transform="translate(372 46) scale(1.32) translate(-612 -56)">')
a('<rect x="612" y="56" width="236" height="168" rx="4" fill="#5b4636"></rect>')
a('<rect x="626" y="70" width="208" height="140" fill="#e9e2d2"></rect>')
a('<g stroke="#a8823e" stroke-linecap="round" stroke-linejoin="round" fill="none">')
a('<path d="M 668 150 C 690 140, 714 138, 736 142 C 756 146, 772 150, 800 160 C 812 164, 822 170, 826 176" stroke-width="4"></path>')
a('<path d="M 700 141 L 704 156 M 712 140 L 716 156 M 724 140 L 726 156 M 736 142 L 736 157" stroke-width="3"></path>')
a('<path d="M 668 150 C 660 140, 656 128, 664 120 C 672 114, 684 118, 686 128" stroke-width="3"></path>')
a('<path d="M 708 140 L 690 108 L 716 92 M 690 108 L 676 96" stroke-width="4"></path>')
a('<path d="M 716 92 L 760 84 M 712 98 L 758 94 M 708 104 L 750 104 M 700 108 L 744 114" stroke-width="2" opacity="0.7"></path>')
a('<path d="M 742 146 L 748 172 L 740 190 M 754 148 L 764 172 L 758 190" stroke-width="3"></path>')
a('<path d="M 738 192 L 732 196 M 738 192 L 742 198 M 756 192 L 750 196 M 756 192 L 762 198" stroke-width="2"></path>')
a('</g>')
a('<g fill="#a8823e">')
for i in range(8):
    a(f'<circle cx="{770 + i*7}" cy="{156 + i*2.6:.1f}" r="2.6"></circle>')
a('</g>')
a('<path d="M 790 164 L 830 150 M 794 168 L 832 160 M 798 172 L 830 172" stroke="#a8823e" stroke-width="2" opacity="0.6" stroke-linecap="round"></path>')
a('<circle cx="660" cy="122" r="2.2" fill="#a8823e"></circle>')
a('</g>')

# ---- the box, lying on its side with the opening facing out (toward the bird and viewer) ----
BX = -78
a(f'<g transform="translate({BX} 0) translate(410 916) scale(1.18) translate(-410 -916)">')
a('<path d="M 210 548 L 250 496 L 650 496 L 610 548 Z" fill="#d8b878"></path>')            # top flap tipped back
a('<rect x="200" y="548" width="420" height="312" fill="#c9a45c"></rect>')                 # box rim
a('<rect x="220" y="566" width="380" height="276" fill="#4a3420"></rect>')                 # dark inside
a('<path d="M 220 566 L 600 566 L 560 600 L 260 600 Z" fill="#3c2a18"></path>')             # inner top
a('<path d="M 260 600 L 560 600 L 560 800 L 260 800 Z" fill="#5a4022"></path>')             # back wall of the box
a('<path d="M 200 548 L 200 860 L 136 904 L 146 590 Z" fill="#b8954f"></path>')             # left flap swung out
a('<path d="M 620 548 L 620 860 L 676 900 L 668 590 Z" fill="#b8954f"></path>')             # right flap swung out
a('<path d="M 200 860 L 620 860 L 652 916 L 168 916 Z" fill="#d8b878"></path>')             # bottom flap on the floor
import random as _r
_r.seed(5)
CONF = ["#e0525a", "#f2b632", "#4f8ed0", "#6f9a6a", "#f2a7a0", "#8c6b8f", "#ffffff"]
for _ in range(34):
    x = _r.uniform(240, 590); y = _r.uniform(790, 905); c = _r.choice(CONF); k = _r.random()
    if k < 0.5:
        a(f'<rect x="{x:.0f}" y="{y:.0f}" width="9" height="9" fill="{c}" transform="rotate({_r.uniform(0,90):.0f} {x:.0f} {y:.0f})"></rect>')
    else:
        a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4.5" fill="{c}"></circle>')
a('</g>')

# ---- toys on the floor: sola ball, cork, crocodile chew toy, loose confetti ----
SX, SY, SR = 112, 958, 52
a(f'<circle cx="{SX}" cy="{SY}" r="{SR}" fill="#e9e2d2"></circle>')
for (dx, dy, r) in [(-26,-28,15),(2,-34,14),(28,-22,15),(-36,0,14),(-8,-6,16),(22,6,15),(-24,26,14),(6,30,15),(36,-2,11),(-44,-20,9),(44,22,10)]:
    a(f'<circle cx="{SX+dx}" cy="{SY+dy}" r="{r}" fill="#f6f1e6"></circle>')
    a(f'<circle cx="{SX+dx+1}" cy="{SY+dy+1}" r="{max(3, r*0.3):.1f}" fill="#8a6a3e"></circle>')
# cork lying on its side
a('<rect x="236" y="992" width="66" height="40" rx="6" fill="#c9965a"></rect>')
a('<ellipse cx="302" cy="1012" rx="11" ry="20" fill="#b07c44"></ellipse>')
for (x, y) in [(250, 1002), (266, 1018), (282, 1004), (258, 1024), (288, 1022), (274, 998)]:
    a(f'<circle cx="{x}" cy="{y}" r="2.4" fill="#8a5f32"></circle>')
# small rubber clog chew toy (no logo): low heel, foot opening, tall rounded toe box with holes, heel strap
a('<g transform="translate(372 1004)">')
a('<path d="M 0 26 L 0 8 C 0 -2, 10 -6, 24 -6 C 42 -6, 54 -14, 72 -24 C 102 -36, 130 -20, 132 4 C 134 18, 128 26, 118 26 Z" fill="#4f8ed0"></path>')
a('<path d="M 0 24 L 126 24 C 130 28, 126 32, 118 32 L 6 32 C 0 32, -2 28, 0 24 Z" fill="#3b6fb0"></path>')
a('<ellipse cx="34" cy="-6" rx="22" ry="5" fill="#2f5c94"></ellipse>')
for (x, y) in [(76, -16), (92, -20), (108, -16), (84, -4), (100, -6), (116, -2), (68, -4)]:
    a(f'<circle cx="{x}" cy="{y}" r="3.6" fill="#3b6fb0"></circle>')
a('<path d="M 14 -4 C -2 -10, -10 4, 2 16" stroke="#3b6fb0" stroke-width="7" fill="none" stroke-linecap="round"></path>')
a('<circle cx="14" cy="-4" r="5" fill="#3b6fb0"></circle>')
a('</g>')
import random as _r2
_r2.seed(9)
for _ in range(16):
    x = _r2.uniform(170, 470); y = _r2.uniform(930, 1060); c = _r2.choice(["#e0525a", "#f2b632", "#4f8ed0", "#6f9a6a", "#f2a7a0", "#8c6b8f"])
    a(f'<rect x="{x:.0f}" y="{y:.0f}" width="9" height="9" fill="{c}" transform="rotate({_r2.uniform(0,90):.0f} {x:.0f} {y:.0f})"></rect>')

# ---- the cockatiel, head-on: wings up in a V, head low and thrust forward, beak open ----
CX, FY, S = float(os.environ.get('CX', '332')), float(os.environ.get('FY', '890')), float(os.environ.get('S', '1.0'))
B = []
b = B.append
# wings (behind the body): broad at the shoulders, tips crossing at the top
b('<path d="M 40 -230 C 150 -230, 190 -380, 110 -480 C 70 -530, 20 -565, -25 -582 C 10 -540, 40 -470, 40 -380 C 40 -320, 30 -270, 10 -240 Z" fill="#62666f"></path>')
b('<path d="M -40 -230 C -150 -230, -190 -380, -110 -480 C -70 -530, -20 -565, 25 -582 C -10 -540, -40 -470, -40 -380 C -40 -320, -30 -270, -10 -240 Z" fill="#6e737c"></path>')
b('<path d="M -120 -290 C -138 -360, -122 -430, -84 -480 M -92 -270 C -104 -340, -92 -410, -60 -460" stroke="#5a5e66" stroke-width="4" fill="none" stroke-linecap="round"></path>')
b('<path d="M 120 -290 C 138 -360, 122 -430, 84 -480 M 92 -270 C 104 -340, 92 -410, 60 -460" stroke="#51555d" stroke-width="4" fill="none" stroke-linecap="round"></path>')
# body
b('<ellipse cx="0" cy="-150" rx="124" ry="150" fill="#8a8f98"></ellipse>')
b('<ellipse cx="0" cy="-118" rx="78" ry="112" fill="#a7abb3"></ellipse>')
# feet, planted wide
for sx in (-1, 1):
    b(f'<rect x="{sx*62-7}" y="-26" width="14" height="22" fill="#b9a7a0"></rect>')
    b(f'<ellipse cx="{sx*62}" cy="-4" rx="30" ry="10" fill="#b9a7a0"></ellipse>')
    b(f'<path d="M {sx*62-22} -2 L {sx*62-30} 8 M {sx*62} 0 L {sx*62} 10 M {sx*62+22} -2 L {sx*62+30} 8" stroke="#8f7d77" stroke-width="5" stroke-linecap="round"></path>')
# crest, standing straight up (drawn before the head)
b('<path d="M -14 -186 C -26 -230, -40 -270, -60 -300 C -32 -276, -12 -240, 0 -190 Z" fill="#c3c6cb"></path>')
b('<path d="M 14 -186 C 26 -230, 40 -270, 58 -296 C 30 -274, 12 -240, 0 -190 Z" fill="#d4d6d9"></path>')
b('<path d="M -9 -190 C -8 -240, -4 -290, 0 -330 C 6 -290, 10 -240, 9 -190 Z" fill="#ecece8"></path>')
# head, low and forward
b('<circle cx="0" cy="-95" r="100" fill="#f4f4f2"></circle>')
# eyes: wide and fixed on you
for sx in (-1, 1):
    b(f'<circle cx="{sx*50}" cy="-118" r="12" fill="#2b2e35"></circle>')
    b(f'<circle cx="{sx*50+5}" cy="-122" r="4" fill="#ffffff"></circle>')
# open beak: mouth, tongue, lower mandible, upper mandible
b('<ellipse cx="0" cy="-26" rx="30" ry="38" fill="#4a2f35"></ellipse>')
b('<ellipse cx="0" cy="-8" rx="14" ry="10" fill="#d98b95"></ellipse>')
b('<path d="M -28 -14 C -24 18, 24 18, 28 -14 C 14 2, -14 2, -28 -14 Z" fill="#8a807c"></path>')
b('<path d="M -30 -92 C -28 -70, -15 -48, 0 -36 C 15 -48, 28 -70, 30 -92 C 15 -101, -15 -101, -30 -92 Z" fill="#9a8f8c"></path>')
b('<circle cx="-8" cy="-88" r="2.6" fill="#6e6460"></circle><circle cx="8" cy="-88" r="2.6" fill="#6e6460"></circle>')
a(f'<g transform="translate({CX} {FY}) scale({S})">' + "\n".join(B) + '</g>')
# shriek: jagged sound bursts on both sides of the beak, and a big SKREEE!
a('<g transform="translate(-38 0)">')
a('<path d="M 273 727 L 245 708 M 467 727 L 495 708 M 254 775 L 220 769 M 486 775 L 520 769 M 256 826 L 223 834 M 484 826 L 517 834" stroke="#f2b632" stroke-width="9" stroke-linecap="round"></path>')
a('</g>')
a('<path d="M 60 150 L 104 128 L 120 92 L 150 124 L 196 100 L 206 136 L 262 120 L 252 152 L 300 160 L 262 186 L 292 216 L 240 216 L 238 256 L 196 232 L 160 262 L 146 226 L 96 240 L 108 206 L 54 196 L 88 174 Z" fill="#f2b632"></path>')
a('<text x="178" y="194" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="46" fill="#262b40" transform="rotate(-8 178 180)">SKREEE!</text>')
a('<path d="M 222 236 L 268 222 L 330 318 Z" fill="#f2b632"></path>')

open('/home/claude/gen5/inner.svg', 'w').write("\n".join(P))
