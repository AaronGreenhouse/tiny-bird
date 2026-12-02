# Render "Tiny bird. Kitchen timer." (animated). Run page.py once first.
#   python3 anim10/film.py keys 0.75 1.2 2.3 4.65 5.5 6.1 7.1 7.8 9.7   -> key_<t>.png check frames
#   python3 anim10/film.py full video.mp4                         -> silent 1080 x 1080 MP4, 30 fps
import os, sys, subprocess
sys.path.insert(0, '/home/claude/anim10')
from frames import params, FPS, DUR
import ascene
from playwright.sync_api import sync_playwright
mode = sys.argv[1]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1080})
    pg.goto('file:///home/claude/anim10/page.html'); pg.wait_for_timeout(500)
    def show(t):
        p, cap = params(t)
        pg.evaluate('([s, c]) => { document.querySelector("svg").innerHTML = s; document.getElementById("cap").style.opacity = c; }', [ascene.build(p), cap])
    if mode == 'keys':
        for t in map(float, sys.argv[2:]):
            show(t); pg.screenshot(path=f'/home/claude/anim10/key_{t}.png')
    else:
        out = sys.argv[2]; tmp = out.replace('.mp4', '.tmp.mp4')
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        n = int(round(DUR * FPS))
        for i in range(n):
            show(i / FPS); ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close(); rc = ff.wait()
        if rc == 0: os.replace(tmp, out)
        print('rc', rc, n, 'frames')
    b.close()
