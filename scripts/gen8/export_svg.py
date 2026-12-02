# Writes the SVG export of "Mighty dreams revisited" (fonts embedded, caption as <text>).
import base64, re, sys
E = '/home/claude/export/'
inner = open('/home/claude/gen8/inner.svg').read()
aria = re.search(r'aria-label="([^"]*)"', open('/home/claude/gen8/render.py').read()).group(1)
f = lambda n: base64.b64encode(open(E + n, 'rb').read()).decode()
svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg width="1080" height="1080" viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{aria}">
<style>
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url(data:font/woff2;base64,{f('sg700.woff2')}) format('woff2')}}
@font-face{{font-family:'Inter';font-weight:400;src:url(data:font/woff2;base64,{f('inter400.woff2')}) format('woff2')}}
</style>
<rect x="0" y="0" width="1080" height="1080" fill="#262b40"></rect>
{inner}
<g text-anchor="end">
<text x="1024" y="840" font-family="'Space Grotesk', sans-serif" font-weight="700" font-size="52" fill="#eef1f7">Tiny bird.</text>
<text x="1024" y="893" font-family="'Space Grotesk', sans-serif" font-weight="700" font-size="52" fill="#eef1f7">Mighty dreams.</text>
<text x="1024" y="938" font-family="Inter, sans-serif" font-size="20" fill="#c9d1ea">Somewhere between naps, every cockatiel</text>
<text x="1024" y="966" font-family="Inter, sans-serif" font-size="20" fill="#c9d1ea">is a bald eagle.</text>
</g>
</svg>
'''
open(sys.argv[1], 'w').write(svg)
