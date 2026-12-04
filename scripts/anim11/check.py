# Confirms build(STILL) reproduces the still: renders both and counts differing pixels.
import sys
sys.path.insert(0, '/home/claude/anim11')
import ascene
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
still = open('/home/claude/gen11/inner.svg').read()
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1080})
    pg.goto('file:///home/claude/anim11/page.html'); pg.wait_for_timeout(500)
    for name, s in (('a', still), ('b', ascene.build())):
        pg.evaluate('s => { document.querySelector("svg").innerHTML = s; }', s); pg.screenshot(path=f'/tmp/chk_{name}.png')
    b.close()
A, B = Image.open('/tmp/chk_a.png').convert('RGB'), Image.open('/tmp/chk_b.png').convert('RGB')
d = ImageChops.difference(A, B)
n = sum(1 for px in d.getdata() if max(px) > 0)
print('pixels different:', n, 'bbox', d.getbbox(), 'max', max(max(px) for px in d.getdata()))
