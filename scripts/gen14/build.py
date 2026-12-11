# Writes the canvas artboard for #14 from gen14/body.html (made by render.js)
body = open('/home/claude/gen14/body.html').read()
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Tiny bird. Crumb detective.</title>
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
open('/home/claude/canvasout/project/CrumbDetective.dc.html', 'w').write(html)
