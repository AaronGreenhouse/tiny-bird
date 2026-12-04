# One-time setup for the "Clean freak" animation: writes page.html from the still's render page (gen11).
import os, re, subprocess
G = '/home/claude/gen11/'
if not os.path.exists(G + 'page.html'):
    subprocess.run(['python3', G + 'scene.py'], check=True)
    subprocess.run(['python3', G + 'render.py', '/tmp/_g11.png', '1'], check=True)
page = open(G + 'page.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: at the kitchen table the cockatiel tips down and wipes her sauce-covered beak on the table, side to side, while the sister sips her tea with her eyes on her mug and the man eats, and a butterfly flutters past outside; she pops up spotless with a proud chirp, the man looks up with a Huh, and she gives one last swipe right in front of him."', page)
open('/home/claude/anim11/page.html', 'w').write(page)
print('page.html written')
