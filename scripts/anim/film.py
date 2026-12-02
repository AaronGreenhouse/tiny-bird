import os, sys, subprocess, re
sys.path.insert(0, '/home/claude/anim')
from frames import params, FPS, DUR
from playwright.sync_api import sync_playwright
src = open('/home/claude/anim/ascene.py').read()
page_html = open('/home/claude/gen6/page.html').read()
page_html = page_html.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page_html = re.sub(r'(<svg[^>]*>)', r'\1', page_html, count=1)
open('/home/claude/anim/page.html', 'w').write(page_html)
def frame(t):
    p, cap = params(t); os.environ.update(p); ns = {}; exec(src, ns); return "\n".join(ns['P']), cap
mode = sys.argv[1]
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1080})
    pg.goto('file:///home/claude/anim/page.html'); pg.wait_for_timeout(500)
    def show(t):
        svg, cap = frame(t)
        pg.evaluate('([s, c]) => { document.querySelector("svg").innerHTML = s; document.getElementById("cap").style.opacity = c; }', [svg, cap])
    if mode == 'keys':
        for t in map(float, sys.argv[2:]):
            show(t); pg.screenshot(path=f'/home/claude/anim/key_{t}.png')
    else:
        out = sys.argv[2]; tmp = out.replace('.mp4', '.tmp.mp4')
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        n = int(DUR * FPS)
        for i in range(n):
            show(i / FPS); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); rc = ff.wait()
        if rc == 0: os.replace(tmp, out)
        print('rc', rc, n, 'frames')
    b.close()
