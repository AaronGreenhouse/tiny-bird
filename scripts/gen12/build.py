# Writes the canvas artboard for #12 from gen12/body.html (made by render.js)
body = open('/home/claude/gen12/body.html').read()
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Tiny bird. Stealth master.</title>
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
{body}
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
open('/home/claude/canvasout/project/HidingInPlainSight.dc.html', 'w').write(html)
