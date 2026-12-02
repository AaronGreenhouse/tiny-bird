# Export the family lineup as a standalone SVG (1920x1080) with both caption fonts embedded.
import sys, os, base64
HERE = os.path.dirname(os.path.abspath(__file__))
E = '/home/claude/export/'
inner = open(os.path.join(HERE, 'inner.svg')).read()
f = lambda n: base64.b64encode(open(E + n, 'rb').read()).decode()
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">
<title>Tiny bird. The family. (character lineup)</title>
<style>
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url(data:font/woff2;base64,{f('sg700.woff2')}) format('woff2')}}
@font-face{{font-family:'Inter';font-weight:400;src:url(data:font/woff2;base64,{f('inter400.woff2')}) format('woff2')}}
</style>
{inner}
</svg>
'''
open(sys.argv[1], 'w').write(svg)
