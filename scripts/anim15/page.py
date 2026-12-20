# One-time setup: page.html from the still's render page (gen15), with the caption given an id.
import re, os, subprocess
G = '/home/claude/gen15/'
subprocess.run(['python3', G + 'scene.py'], check=True)
subprocess.run(['node', G + 'render.js', '/tmp/_g15.png', '1'], check=True, cwd=G)
page = open(G + 'page.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: at the kitchen counter, the girl hums at the stove with her back turned while the cockatiel, fluffed up in a bowl of potatoes, opens an eye, hops out, plucks a fried potato wedge from the pan, hops back in and fluffs up like a potato. The girl turns and reaches into the bowl, finds the bird and freezes; the bird slurps the wedge down."', page)
open('/home/claude/anim15/page.html', 'w').write(page)
print('page.html written')
