# Checks that build(STILL settings) matches the still: renders both and compares pixels.
import sys; sys.path.insert(0, '/home/claude/anim3')
import ascene
from playwright.sync_api import sync_playwright
import numpy as np, io
from PIL import Image
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1080})
    pg.goto('file:///home/claude/gen3/page.html'); pg.wait_for_timeout(500)
    a = np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert('RGB')).astype(int)
    pg.evaluate('s => document.querySelector("svg").innerHTML = s', ascene.build(dict(ascene.STILL)))
    c = np.asarray(Image.open(io.BytesIO(pg.screenshot())).convert('RGB')).astype(int)
    d = np.abs(a - c).max(axis=2); print('pixels differing >8:', int((d > 8).sum()), 'max', d.max())
    b.close()
