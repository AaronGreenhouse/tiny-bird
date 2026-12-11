# One-time setup: page.html from the still's render page (gen14), with the caption given an id.
import re, os, subprocess
G = '/home/claude/gen14/'
if not os.path.exists(G + 'page.html'):
    subprocess.run(['python3', G + 'scene.py'], check=True)
    subprocess.run(['node', G + 'render.js', '/tmp/_g14.png', '1'], check=True, cwd=G)
page = open(G + 'page.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: under the kitchen table at lunch, the cockatiel in a deerstalker inspects crumbs on the floor through a magnifying glass held in her wing and pecks them up one by one, while the man&#39;s fork clinks above and the girl swings her foot. A crumb drops past the girl&#39;s knee; the bird&#39;s crest flicks up, she scuttles over, puts the glass over it and opens her beak."', page)
open('/home/claude/anim14/page.html', 'w').write(page)
print('page.html written')
