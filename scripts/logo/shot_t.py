import sys
from playwright.sync_api import sync_playwright
svg=open(sys.argv[1]).read(); out=sys.argv[2]; W=int(float(sys.argv[3])); H=int(float(sys.argv[4])); sc=float(sys.argv[5]); vb=sys.argv[6] if len(sys.argv)>6 else f"0 0 {W} {H}"
page=f"""<!doctype html><html><head><meta charset="utf-8"><style>body{{margin:0;background:transparent}}</style></head><body><svg width="{W}" height="{H}" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg">{svg}</svg></body></html>"""
open('/tmp/tiny-bird-logo-page.html','w').write(page)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':W,'height':H},device_scale_factor=sc)
    pg.goto('file:///tmp/tiny-bird-logo-page.html'); pg.wait_for_timeout(300); pg.screenshot(path=out,omit_background=True); b.close()
