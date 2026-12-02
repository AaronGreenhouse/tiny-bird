import sys, os
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); E = '/home/claude/export/'
name, out = sys.argv[1], sys.argv[2]; scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1
inner = open(os.path.join(HERE, f'var_{name}.svg')).read()
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url({E}sg700.woff2)}}
@font-face{{font-family:'Inter';font-weight:400;src:url({E}inter400.woff2)}}
body{{margin:0}}</style></head><body><svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{inner}</svg></body></html>"""
p = os.path.join(HERE, f'page_{name}.html'); open(p, 'w').write(page)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1920, 'height': 1080}, device_scale_factor=scale)
    pg.goto('file://' + p); pg.wait_for_timeout(400); pg.screenshot(path=out); b.close()
