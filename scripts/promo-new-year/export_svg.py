# python3 export_svg.py out.svg : the promo as one SVG (1080 x 1080), Space Grotesk embedded
import base64, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
inner = open(os.path.join(HERE, 'inner.svg')).read()
sg = base64.b64encode(open('/home/claude/export/sg700.woff2', 'rb').read()).decode()
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080" role="img" aria-label="Tiny bird. Happy New Year 2027.">
<title>Tiny bird. Happy New Year 2027.</title>
<style>@font-face{{font-family:"Space Grotesk";font-weight:700;src:url(data:font/woff2;base64,{sg}) format("woff2")}}</style>
{inner}
</svg>
'''
open(sys.argv[1], 'w').write(svg)
