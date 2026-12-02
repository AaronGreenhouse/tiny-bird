# One-time setup for the "Total bliss" animation: writes page.html from the still's render page (gen3/page.html).
import re
page = open('/home/claude/gen3/page.html').read()
page = page.replace('<div style="position: absolute; right: 56px', '<div id="cap" style="position: absolute; right: 56px')
page = re.sub(r'aria-label="[^"]*"', 'aria-label="Animated: the girl scratches the cockatiel\'s head on her forearm; the bird melts into a bow, demands more when the girl stops, and sinks into total bliss as hearts rise."', page, count=1)
open('/home/claude/anim3/page.html', 'w').write(page)
print('page.html written', 'id="cap"' in page)
