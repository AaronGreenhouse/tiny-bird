# One-time setup: page.html from the still's render page (gen16), with the caption given an id.
import re, os, subprocess
G = '/home/claude/gen16/'
if not os.path.exists(G + 'page.html'):
    subprocess.run(['python3', G + 'scene.py'], check=True)
    subprocess.run(['node', G + 'render.js', '/tmp/_g16.png', '1'], check=True, cwd=G)
page = open(G + 'page.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: on a plant stand, the cockatiel pecks happily in a terracotta pot of wood chips with her eyes closed, and a daydream bubble opens onto a sunny lawn where she, in a little gold crown, pecks in time with herself among her flock: the family as cockatiels with their human heads, each pecking at their own pace. The man, the girl, the mother and the boy trade flock calls with her; she answers each one, then gives a commanding chirp and the whole flock looks up at her, except the older brother in his headphones."', page)
open('/home/claude/anim16/page.html', 'w').write(page)
print('page.html written')
