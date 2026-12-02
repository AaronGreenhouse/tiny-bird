# One-time setup for the "Kitchen timer" animation: cuts the still's static scene (everything drawn
# before the bird) out of gen10/scene.py into room.svg, and writes page.html from gen10's render page.
import os, re, subprocess
G = '/home/claude/gen10/'
src = open(G + 'scene.py').read()
room_src = src.split('# ---------- the bird, alone on the table')[0]
ns = {'__file__': G + 'scene.py'}; exec(room_src, ns)
open('/home/claude/anim10/room.svg', 'w').write("\n".join(ns['P']))
if not os.path.exists(G + 'page.html'):
    subprocess.run(['python3', G + 'scene.py'], check=True)
    subprocess.run(['python3', G + 'render.py', '/tmp/_g10.png', '1'], check=True)
page = open(G + 'page.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: the girl leaves the breakfast table; the cockatiel waits, getting more anxious with every tick of the clock, then screams WHEEEP just as the girl walks back in with her scrambled eggs."', page)
open('/home/claude/anim10/page.html', 'w').write(page)
print('room.svg', len(ns['P']), 'elements; page.html written')
