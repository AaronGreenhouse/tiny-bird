# Writes frames.jsonl: one {"s": svg inner, "c": caption opacity} per line, for film.js.
#   python3 anim13/dump.py keys 0.7 2.0 2.8 4.4 5.2      (writes keys.jsonl)
#   python3 anim13/dump.py full                          (all 276 frames)
import sys, json
sys.path.insert(0, '/home/claude/anim13')
from frames import params, FPS, DUR
import ascene
ts = list(map(float, sys.argv[2:])) if sys.argv[1] == 'keys' else [i / FPS for i in range(int(round(DUR * FPS)))]
with open(f'/home/claude/anim13/{sys.argv[1]}.jsonl', 'w') as f:
    for t in ts:
        p, c = params(t); f.write(json.dumps({'t': t, 's': ascene.build(p), 'c': c}) + '\n')
print(len(ts), 'frames')
