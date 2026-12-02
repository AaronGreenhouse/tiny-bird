# Body sketches for "Fluff storm": the same sneezing bird with four body treatments.
import subprocess
labels = {"C": ("1. Draft 3", "Oval, feathers all round"), "A": ("2. Her normal shape", "A little fuller, a few stray feathers"),
          "P": ("3. Pear", "Slim shoulders, puffed out low down"), "L": ("4. Layered", "Normal outline, lifted feathers in rows")}
P = ['<rect width="1920" height="1080" fill="#b9c8d6"></rect>',
     '<text x="80" y="120" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="56" fill="#262b40">Fluff storm: body sketches</text>',
     '<text x="80" y="164" font-family="Inter, sans-serif" font-size="24" fill="#3d4463">Same sneeze, same shake. Only her body changes.</text>']
for i, k in enumerate(["C", "A", "P", "L"]):
    ox = 40 + i * 465 - 180
    P.append(f'<g transform="translate({ox} 250)">')
    P.append('<rect x="250" y="416" width="300" height="13" rx="6.5" fill="#a8693f"></rect>')
    parts = open(f'/home/claude/gen9/bird_{k}.svg').read().split('\n')
    P.append('\n'.join(parts[:3] + parts[6:]))
    P.append('</g>')
    t, sub = labels[k]
    cx = ox + 420
    P.append(f'<text x="{cx}" y="930" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="34" fill="#262b40">{t}</text>')
    P.append(f'<text x="{cx}" y="968" text-anchor="middle" font-family="Inter, sans-serif" font-size="22" fill="#3d4463">{sub}</text>')
open('/home/claude/gen9/sheet_inner.svg', 'w').write("\n".join(P))
