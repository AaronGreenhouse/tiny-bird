# Writes the SVG export of "Flock leader" (fonts embedded, caption as <text>). Run scene.py first.
import base64, re, sys
E = '/home/claude/export/'
inner = open('/home/claude/gen16/inner.svg').read()
aria = re.search(r'aria-label="([^"]*)"', open('/home/claude/gen16/caption.html').read()).group(1)
f = lambda n: base64.b64encode(open(E + n, 'rb').read()).decode()
svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="1080" height="1080" viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{aria}">
<style>
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url(data:font/woff2;base64,{f('sg700.woff2')}) format('woff2')}}
@font-face{{font-family:'Inter';font-weight:400;src:url(data:font/woff2;base64,{f('inter400.woff2')}) format('woff2')}}
</style>
<rect x="0" y="0" width="1080" height="1080" fill="#b9c8d6"></rect>
{inner}
<g text-anchor="end">
<text x="1024" y="891" font-family="'Space Grotesk', sans-serif" font-weight="700" font-size="52" fill="#262b40">Tiny bird.</text>
<text x="1024" y="944" font-family="'Space Grotesk', sans-serif" font-weight="700" font-size="52" fill="#262b40">Flock leader.</text>
<text x="1024" y="992" font-family="Inter, sans-serif" font-size="20" fill="#3d4463">In her mind, the whole family has feathers.</text>
</g>
</svg>
'''
open(sys.argv[1], 'w').write(svg)
