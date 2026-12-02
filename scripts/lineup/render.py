import sys, os
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
E = '/home/claude/export/'
inner = open(os.path.join(HERE, 'inner.svg')).read()
body = f'<div style="width:1920px;height:1080px;position:relative;overflow:hidden;background:#dfe6ee"><svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" style="position:absolute;left:0;top:0">{inner}</svg></div>'
open(os.path.join(HERE, 'body.html'), 'w').write(body)
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url({E}sg700.woff2)}}
@font-face{{font-family:'Inter';font-weight:400;src:url({E}inter400.woff2)}}
body{{margin:0}}</style></head><body>{body}</body></html>"""
open(os.path.join(HERE, 'page.html'), 'w').write(page)
out = sys.argv[1]; scale = float(sys.argv[2]) if len(sys.argv) > 2 else 1
clip = None
if len(sys.argv) > 3:
    x, y, w, h = map(int, sys.argv[3].split(',')); clip = {'x': x, 'y': y, 'width': w, 'height': h}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg = b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=scale)
    pg.goto('file://' + os.path.join(HERE, 'page.html')); pg.wait_for_timeout(400)
    pg.screenshot(path=out, clip=clip); b.close()
