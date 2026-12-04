import sys
from playwright.sync_api import sync_playwright
inner = open('/home/claude/gen11/inner.svg').read()
E = '/home/claude/export/'
body = f'''<div style="width: 1080px; height: 1080px; position: relative; overflow: hidden; background: #b9c8d6; font-family: Inter, sans-serif">
<svg width="1080" height="1080" viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="In the sunny kitchen at lunchtime, the man sits at the left end of the table over his plate of spaghetti, fork paused, looking down in puzzlement. The sister, in a plum sweatshirt with the sleeves over her hands, sits on a kitchen chair on the far side of the table, her legs and sneakers showing under it, holding a mug and smiling at the bird. On the right of the table, the grey and white cockatiel stands tall and proud, eyes happily shut, her beak sparkling clean, beside a mess of streaky tomato-sauce wipe marks, noodle bits and cheese crumbs where she wiped her beak side to side." style="position: absolute; left: 0; top: 0">
{inner}
</svg>
<div style="position: absolute; right: 56px; bottom: 106px; width: 420px; display: flex; flex-direction: column; gap: 14px; text-align: right">
<h1 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 52px; line-height: 1.02; color: #262b40">Tiny bird.<br>Clean freak.</h1>
<p style="margin: 0; font-size: 20px; line-height: 1.4; color: #3d4463">She wiped her beak on the table. A lot.</p>
</div>
</div>'''
open('/home/claude/gen11/body.html', 'w').write(body)
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url({E}sg700.woff2)}}
@font-face{{font-family:'Inter';font-weight:400;src:url({E}inter400.woff2)}}
body{{margin:0}}</style></head><body>{body}</body></html>"""
open('/home/claude/gen11/page.html', 'w').write(page)
out = sys.argv[1]
scale = float(sys.argv[2]) if len(sys.argv) > 2 else 1
clip = None
if len(sys.argv) > 3:
    x, y, w, h = map(int, sys.argv[3].split(','))
    clip = {'x': x, 'y': y, 'width': w, 'height': h}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1080}, device_scale_factor=scale)
    pg.goto('file:///home/claude/gen11/page.html'); pg.wait_for_timeout(400)
    pg.screenshot(path=out, clip=clip); b.close()
