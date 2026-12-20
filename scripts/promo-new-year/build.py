# Writes the canvas artboard for the Happy New Year promo from inner.svg
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'PromoHappyNewYear.dc.html')
import re
inner = open(os.path.join(HERE, 'inner.svg')).read()
inner = re.sub(r'<([a-zA-Z]+)([^<>]*?)\s*/>', r'<\1\2></\1>', inner)
alt = ("A New Year's Eve party indoors at midnight. The family, in striped party hats and seen from the waist up behind the party "
       "table, is celebrating round the cockatiel: the man and the mother raise glasses of something sparkling, the girl waves her arm "
       "in the air, the boy blows a party horn and the sister raises her glass, all grinning. In the middle, on the table, the grey and "
       "white cockatiel in her own party hat blows a red and white horn as confetti flies. At the far left the older brother, in headphones, "
       "faces the other way, in a party hat of his own. Behind them fireworks burst in the window, the wall clock shows midnight, and the Tiny Bird logo sign hangs "
       "from a cord. On the table front: Happy New Year 2027.")
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Tiny bird. Happy New Year. (promo)</title>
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
