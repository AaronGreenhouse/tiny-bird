# One-time setup: page.html from the still's render page (gen12), with the caption given an id.
import re
page = open('/home/claude/gen12/page.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: on the upstairs landing the cockatiel, dressed as a ninja, tiptoes along the handrail to the wall while the boy waves and says hi; she presses her face to the wall, sneaks one peek back at him and snaps her eyes front, but her tail wags behind the rail and the boy chuckles."', page)
open('/home/claude/anim12/page.html', 'w').write(page)
print('page.html written')
