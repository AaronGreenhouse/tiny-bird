# One-time setup for the "Pure dinosaur" animation: cuts the still's scene script (gen5/scene2.py + room2.py)
# into the static layers the animation needs, and writes page.html from gen5's render page.
#   room.svg  - wall, skirting, floor, sun patch and rug (room2.py without the T. rex)
#   props.svg - the fossil print, the box with its confetti, the toys and the loose confetti
import os, re, subprocess
room = open('/home/claude/gen5/room2.py').read().split('# ---- the T. rex shadow')[0]
ns = {}; exec(room, ns)
open('/home/claude/anim5/room.svg', 'w').write("\n".join(ns['P']))
src = open('/home/claude/gen5/scene2.py').read()
props = src.split("exec(open('/home/claude/gen5/room2.py').read())")[1].split('# ---- the cockatiel, head-on')[0]
ns2 = {'P': [], 'a': None}; ns2['a'] = ns2['P'].append
exec(props, ns2)
open('/home/claude/anim5/props.svg', 'w').write("\n".join(ns2['P']))
if not os.path.exists('/home/claude/gen5/page2.html'):
    subprocess.run(['python3', '/home/claude/gen5/scene2.py'], check=True)
    subprocess.run(['python3', '/home/claude/gen5/render2.py', '/tmp/_g5.png', '1'], check=True)
page = open('/home/claude/gen5/page2.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: the cockatiel stands calmly in front of her box until the girl\'s hand reaches for it. She rears up head-on, wings raised, and shrieks SKREEE while her wall shadow swells into a T. rex. The hand retreats and she settles, pleased."', page)
open('/home/claude/anim5/page.html', 'w').write(page)
print('room.svg', len(ns['P']), 'props.svg', len(ns2['P']), 'page.html written')
