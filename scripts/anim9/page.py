# One-time setup for the "Fluff factory" animation: cuts the room out of the still's scene script
# (everything drawn before the fluff) into room.svg, and writes page.html from gen9's render page.
import os, re, subprocess
src = open('/home/claude/gen9/scene.py').read()
room_src = src.split('# ---------- fluff ----------')[0]
ns = {}; exec(room_src, ns)
open('/home/claude/anim9/room.svg', 'w').write("\n".join(ns['P']))
if not os.path.exists('/home/claude/gen9/page.html'):
    subprocess.run(['python3', '/home/claude/gen9/scene.py'], check=True)
    subprocess.run(['python3', '/home/claude/gen9/render.py', '/tmp/_g9.png', '1'], check=True)
page = open('/home/claude/gen9/page.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: the grey and white cockatiel puffs up on her cage play top, shakes off a cloud of tiny feathers, and sneezes ACHOO when one lands on her beak."', page)
open('/home/claude/anim9/page.html', 'w').write(page)
print('room.svg', len(ns['P']), 'elements; page.html written')
