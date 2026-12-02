# "Tiny bird. Mighty dreams." (home office version): image #1 redrawn in the established home office.
# Reuses the bird, the dream bubble and the eagle exactly from canvas/Main.dc.html, and the room and computer from ReviewerDay.dc.html.
import os, re
P = '/home/claude/canvas/project/'
main = open(P + 'Main.dc.html').read()
rev = open(P + 'ReviewerDay.dc.html').read()
S = float(os.environ.get('S', 0.6))      # bird scale
FX, FY = float(os.environ.get('FX', 265)), float(os.environ.get('FY', 528))  # her feet (top of the chair back)
CX, CY = float(os.environ.get('CX', 664)), float(os.environ.get('CY', 236))  # dream centre
BS = float(os.environ.get('BS', 0.72))   # dream scale

def cut(s, a, b):
    i = s.index(a); j = s.index(b, i); return s[i:j]

bird = cut(main, '<path d="M 232 868', '<g fill="#c9d1ea"')
dream = cut(main, '<g clip-path="url(#dream)">', '<path d="M 232 868')
ring = re.findall(r'<circle cx="\d+" cy="\d+" r="5[5-9]"></circle>|<circle cx="\d+" cy="\d+" r="60"></circle>', main)
computer = cut(rev, '<path d="M 760 668', '<rect x="560" y="706"')
computer = re.sub(r'<rect x="666" y="501"[^>]*></rect>\n', '', computer)   # no highlighted bug line tonight
computer = re.sub(r'<rect x="732" y="512"[^>]*></rect>\n', '', computer)   # no cursor
shelf = cut(rev, '<rect x="760" y="250"', '\n\n\n\n<path d="M 230 560')
shelf = shelf.replace('#5b4636', '#5b4636')
chair = cut(rev, '<path d="M 230 560', '<path d="M 350 798')

hx, hy = FX - 276 * S + 310 * S, FY - 905 * S + 645 * S   # her head centre

svg = f'''<defs>
<clipPath id="dream"><ellipse cx="700" cy="320" rx="300" ry="220"></ellipse></clipPath>
<linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#8fb3e0"></stop><stop offset="0.6" stop-color="#f6c99a"></stop><stop offset="1" stop-color="#f3a77a"></stop>
</linearGradient>
<radialGradient id="lampglow" cx="0.5" cy="0.5" r="0.5">
<stop offset="0" stop-color="#ffd98a" stop-opacity="0.32"></stop><stop offset="1" stop-color="#ffd98a" stop-opacity="0"></stop>
</radialGradient>
<clipPath id="nWin"><rect x="56" y="76" width="258" height="238"></rect></clipPath>
</defs>

<rect x="0" y="990" width="1080" height="90" fill="#2e2633"></rect>
<rect x="0" y="984" width="1080" height="8" fill="#3a3346"></rect>

<g transform="translate(0 -40)">
<rect x="40" y="60" width="290" height="270" rx="6" fill="#3d4463"></rect>
<g clip-path="url(#nWin)">
<rect x="56" y="76" width="258" height="238" fill="#151a33"></rect>
<g fill="#f3eed8">
<circle cx="84" cy="100" r="1.8"></circle><circle cx="150" cy="128" r="2.2"></circle><circle cx="110" cy="170" r="1.6"></circle>
<circle cx="292" cy="170" r="1.8"></circle><circle cx="222" cy="268" r="2"></circle><circle cx="86" cy="246" r="1.6"></circle><circle cx="150" cy="292" r="1.8"></circle>
</g>
<circle cx="252" cy="122" r="30" fill="#f3eed8"></circle>
<circle cx="267" cy="112" r="27" fill="#151a33"></circle>
<circle cx="90" cy="320" r="40" fill="#1f2a3a"></circle><circle cx="140" cy="312" r="34" fill="#1b2433"></circle><circle cx="282" cy="318" r="38" fill="#1f2a3a"></circle><circle cx="236" cy="326" r="26" fill="#1b2433"></circle>
</g>
<rect x="181" y="76" width="8" height="238" fill="#3d4463"></rect>
<rect x="56" y="191" width="258" height="8" fill="#3d4463"></rect>
<rect x="30" y="326" width="310" height="14" rx="3" fill="#4a5275"></rect>
</g>

{shelf}

<circle cx="528" cy="640" r="220" fill="url(#lampglow)"></circle>

{chair}
<rect x="470" y="714" width="610" height="18" rx="3" fill="#6b5240"></rect>
<rect x="476" y="732" width="604" height="56" fill="#4a3a30"></rect>
<rect x="482" y="788" width="16" height="198" fill="#4a3a30"></rect>
<rect x="1050" y="788" width="16" height="198" fill="#4a3a30"></rect>

{computer}
<rect x="602" y="392" width="376" height="216" rx="3" fill="#1b1f30" opacity="0.72"></rect>
<rect x="560" y="706" width="150" height="9" rx="3" fill="#eef1f7"></rect>
<ellipse cx="880" cy="710" rx="14" ry="6" fill="#eef1f7"></ellipse>
<path d="M 940 714 L 940 676 C 940 668, 948 666, 956 666 L 972 666 C 980 666, 984 670, 984 678 L 984 714 Z" fill="#e8e2d6"></path>
<path d="M 984 680 C 998 680, 998 702, 984 702" stroke="#e8e2d6" stroke-width="5" fill="none"></path>

<g transform="translate(-12 -94)">
<ellipse cx="500" cy="806" rx="34" ry="7" fill="#2b2e35"></ellipse>
<path d="M 500 802 L 470 740 L 520 690" stroke="#2b2e35" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>
<path d="M 506 676 L 566 702 L 548 742 L 492 712 Z" fill="#c9673f"></path>
<ellipse cx="540" cy="738" rx="18" ry="8" fill="#ffe3a3" transform="rotate(25 540 738)"></ellipse>
</g>

<g transform="translate({CX} {CY}) scale({BS}) translate(-700 -320)">
<g fill="#eef1f7">
{"".join(ring)}
</g>
{dream}
</g>
<g fill="#eef1f7">
<circle cx="{hx+48:.0f}" cy="{hy-52:.0f}" r="6"></circle><circle cx="{hx+72:.0f}" cy="{hy-80:.0f}" r="9.5"></circle><circle cx="{hx+104:.0f}" cy="{hy-112:.0f}" r="14"></circle>
</g>

<g transform="translate({FX - 276*S:.1f} {FY - 905*S:.1f}) scale({S})">
{bird}</g>

<g fill="#c9d1ea" font-family="Space Grotesk, sans-serif" font-weight="700">
<text x="{hx-86:.0f}" y="{hy-36:.0f}" font-size="24">z</text>
<text x="{hx-128:.0f}" y="{hy-114:.0f}" font-size="31">z</text>
<text x="{hx-186:.0f}" y="{hy-162:.0f}" font-size="40">Z</text>
</g>
'''
open('/home/claude/gen8/inner.svg', 'w').write(svg)
print('head', hx, hy)
