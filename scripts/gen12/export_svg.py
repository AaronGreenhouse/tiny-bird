# Writes the SVG export of "Stealth master" (fonts embedded, caption as <text>). Run scene.py first.
import base64, re, sys
E = '/home/claude/export/'
inner = open('/home/claude/gen12/inner.svg').read()
aria = re.search(r'aria-label="([^"]*)"', open('/home/claude/gen12/caption.html').read()).group(1)
f = lambda n: base64.b64encode(open(E + n, 'rb').read()).decode()
svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="1080" height="1080" viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{aria}">
<style>
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url(data:font/woff2;base64,{f('sg700.woff2')}) format('woff2')}}
@font-face{{font-family:'Inter';font-weight:400;src:url(data:font/woff2;base64,{f('inter400.woff2')}) format('woff2')}}
</style>
<rect x="0" y="0" width="1080" height="1080" fill="#a9b9c9"></rect>
{inner}
<g text-anchor="end">
<text x="1024" y="768" font-family="'Space Grotesk', sans-serif" font-weight="700" font-size="52" fill="#262b40">Tiny bird.</text>
<text x="1024" y="821" font-family="'Space Grotesk', sans-serif" font-weight="700" font-size="52" fill="#262b40">Stealth master.</text>
<text x="1024" y="866" font-family="Inter, sans-serif" font-size="20" fill="#3d4463">If she can't see you, you can't see her.</text>
</g>
</svg>
'''
open(sys.argv[1], 'w').write(svg)
