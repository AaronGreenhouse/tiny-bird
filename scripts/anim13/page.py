# One-time setup: page.html from the still's render page (gen13), with the caption given an id.
import re
page = open('/home/claude/gen13/page.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: the girl reads on her beanbag with the cockatiel asleep on her head in a nightcap. She turns a page and the bird sways and re-grips; as she reads down the page the bird slides forward, opens one sleepy eye and shuffles back up, fluffs, gets two absent-minded pats from the girl&#39;s hand and sinks contentedly into her hair."', page)
open('/home/claude/anim13/page.html', 'w').write(page)
print('page.html written')
