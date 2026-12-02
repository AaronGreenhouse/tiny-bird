# One-time setup for the "Big heart" animation: writes page.html from the still's render page (gen4).
import os, re, subprocess
if not os.path.exists('/home/claude/gen4/page.html'):
    subprocess.run(['python3', '/home/claude/gen4/scene.py'], check=True)
    subprocess.run(['python3', '/home/claude/gen4/render.py', '/tmp/_g4.png', '1'], check=True)
page = open('/home/claude/gen4/page.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: on a rainy day the sad girl sits in her beanbag; the cockatiel on her knee leans in and presses her head to the girl&#39;s forehead, and one big red heart pops up and beats above them."', page)
open('/home/claude/anim4/page.html', 'w').write(page)
print('page.html written')
