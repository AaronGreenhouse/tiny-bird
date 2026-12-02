# Cut the still's artwork out of canvas/ReviewerDay.dc.html into still_inner.svg and write page.html (caption with id="cap").
import re
src = open('/home/claude/canvas/project/ReviewerDay.dc.html').read()
svg = re.search(r'<svg[^>]*>(.*)</svg>', src, re.S).group(1)
open('/home/claude/anim2/still_inner.svg', 'w').write(svg)
cap = re.search(r'(<div style="position: absolute; right: 56px.*?</div>)', src, re.S).group(1)
cap = cap.replace('<div style=', '<div id="cap" style=', 1)
E = '/home/claude/export/'
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url({E}sg700.woff2)}}
@font-face{{font-family:'Inter';font-weight:400;src:url({E}inter400.woff2)}}
body{{margin:0}}</style></head><body>
<div style="width: 1080px; height: 1080px; position: relative; overflow: hidden; background: #b9c8d6; font-family: Inter, sans-serif">
<svg width="1080" height="1080" viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg" style="position: absolute; left: 0; top: 0">{svg}</svg>
{cap}
</div></body></html>"""
open('/home/claude/anim2/page.html', 'w').write(page)
print('ok', len(svg))
