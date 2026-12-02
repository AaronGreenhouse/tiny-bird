import sys
from playwright.sync_api import sync_playwright
inner = open('/home/claude/gen9/sheet_inner.svg').read()
E = '/home/claude/export/'
body = f'''<div style="width: 1920px; height: 1080px; position: relative; overflow: hidden; background: #b9c8d6">
<svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Four body sketches of the sneezing, shaking cockatiel for Fluff storm." style="position: absolute; left: 0; top: 0">
{inner}
</svg>
</div>'''
open('/home/claude/gen9/sheet_body.html', 'w').write(body)
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url({E}sg700.woff2)}}
@font-face{{font-family:'Inter';font-weight:400;src:url({E}inter400.woff2)}}
body{{margin:0}}</style></head><body>{body}</body></html>"""
open('/home/claude/gen9/sheet_page.html', 'w').write(page)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=float(sys.argv[2]) if len(sys.argv) > 2 else 1)
    pg.goto('file:///home/claude/gen9/sheet_page.html'); pg.wait_for_timeout(400)
    pg.screenshot(path=sys.argv[1]); b.close()
