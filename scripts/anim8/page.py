# Writes page.html: the Mighty dreams artboard with local fonts, an empty <svg> and the caption (id="cap").
E = '/home/claude/export/'
body = '''<div style="width: 1080px; height: 1080px; position: relative; overflow: hidden; background: #262b40; font-family: Inter, sans-serif">
<svg width="1080" height="1080" viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg" style="position: absolute; left: 0; top: 0"></svg>
<div id="cap" style="position: absolute; right: 56px; bottom: 106px; width: 420px; display: flex; flex-direction: column; gap: 14px; text-align: right">
<h1 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 52px; line-height: 1.02; color: #eef1f7">Tiny bird.<br>Mighty dreams.</h1>
<p style="margin: 0; font-size: 20px; line-height: 1.4; color: #c9d1ea">Somewhere between naps, every cockatiel is a bald eagle.</p>
</div>
</div>'''
page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Space Grotesk';font-weight:700;src:url({E}sg700.woff2)}}
@font-face{{font-family:'Inter';font-weight:400;src:url({E}inter400.woff2)}}
body{{margin:0}}</style></head><body>{body}</body></html>"""
open('/home/claude/anim8/page.html', 'w').write(page)
