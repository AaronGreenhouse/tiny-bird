# Confirms build(STILL) draws the same picture as the still (pixel diff against gen10's render).
import sys; sys.path.insert(0, '/home/claude/anim10')
import ascene, subprocess
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
subprocess.run(['python3', '/home/claude/gen10/render.py', '/tmp/_still.png', '1'], check=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1080})
    pg.goto('file:///home/claude/anim10/page.html'); pg.wait_for_timeout(500)
    pg.evaluate('(s) => { document.querySelector("svg").innerHTML = s; }', ascene.build(ascene.STILL))
    pg.wait_for_timeout(200); pg.screenshot(path='/tmp/_anim_still.png'); b.close()
d = ImageChops.difference(Image.open('/tmp/_still.png').convert('RGB'), Image.open('/tmp/_anim_still.png').convert('RGB'))
n = sum(1 for px in d.getdata() if max(px) > 24)
print('pixels different:', n, 'bbox', d.getbbox())
