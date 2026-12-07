# Writes the canvas artboard for the Hanukkah promo from inner.svg
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'PromoHanukkah.dc.html')
import re
inner = open(os.path.join(HERE, 'inner.svg')).read()
inner = re.sub(r'<([a-zA-Z]+)([^<>]*?)\s*/>', r'<\1\2></\1>', inner)
alt = ("Night. Through a window onto a quiet street, the Tiny Bird logo sign hangs from a cord. On the sill a brass menorah "
       "burns all nine candles, blue and white, for the eighth night. Beside it the grey and white cockatiel, in a little bronze "
       "helmet with her crest poking through and a terracotta cape, gazes up dreamily at a thought bubble: in it she is a Maccabee, "
       "shield on her chest and hammer raised, standing on a rock before the Temple, its seven-branched menorah lit in the doorway. "
       "Below the sill: Happy Hanukkah.")
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Tiny bird. Happy Hanukkah. (promo)</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&amp;family=Inter:wght@400;500&amp;display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 1080px; height: 1080px; position: relative; overflow: hidden; background: #262b40; font-family: Inter, sans-serif">
<svg width="1080" height="1080" viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{alt}" style="position: absolute; left: 0; top: 0">
{inner}
</svg>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1080}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
open(out, 'w').write(html)
