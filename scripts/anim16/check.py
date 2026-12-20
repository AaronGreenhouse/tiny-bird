# Checks that build(STILL) renders identically to the still (gen16 inner.svg).
import sys, json; sys.path.insert(0, '/home/claude/anim16'); import ascene
open('/home/claude/anim16/check.jsonl', 'w').write(json.dumps({'t': 'still', 's': open('/home/claude/gen16/inner.svg').read(), 'c': 1}) + '\n' + json.dumps({'t': 'build', 's': ascene.build(ascene.STILL), 'c': 1}) + '\n')
