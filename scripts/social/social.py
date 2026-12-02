# GitHub social preview (1280 x 640): the final logo hanging by a cord on the day wall,
# as on the title card. Usage: python3 social.py <logo.svg> <out.svg> [H=520] [TOP=58]
import re, sys
logo_path, out = sys.argv[1], sys.argv[2]
H = float(sys.argv[3]) if len(sys.argv) > 3 else 520   # logo height on the card
TOP = float(sys.argv[4]) if len(sys.argv) > 4 else 58  # gap above the logo
W, CH = 1280, 640
src = open(logo_path).read()
inner = re.search(r'<svg[^>]*>(.*)</svg>', src, re.S).group(1)
inner = re.sub(r'<title>.*?</title>|<metadata>.*?</metadata>', '', inner, flags=re.S)
VX, VY, VW, VH = 10, 34, 910, 748          # the logo's viewBox
s = H / VH
lx = W / 2 - 478 * s                       # centre the sign (x 52..904)
ly = TOP - VY * s
ring_x = lx + 465 * s                       # hanging ring, from titlecard/tc.py
ring_y = ly + 60 * s
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{CH}" viewBox="0 0 {W} {CH}" role="img" aria-label="Tiny Bird">
<title>Tiny Bird</title>
<rect width="{W}" height="{CH}" fill="#dfe6ee"/>
<path d="M {ring_x:.1f} 0 L {ring_x:.1f} {ring_y:.1f}" stroke="#9a5940" stroke-width="{5*s/1.0:.1f}"/>
<g transform="translate({lx:.2f} {ly:.2f}) scale({s:.5f})">{inner}</g>
</svg>
'''
open(out, 'w').write(svg)
