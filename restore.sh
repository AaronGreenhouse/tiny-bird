#!/bin/sh
# Put the Tiny bird scripts, fonts and canvas source back where the scripts expect them.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p /home/claude/export /home/claude/canvas/project
for d in gen3 gen4 gen5 gen6 gen7 gen8 gen9 gen10 gen11 gen12 gen13 gen14 gen15 gen16 anim anim7 anim1 anim8 anim9 anim2 anim3 anim4 anim5 anim10 anim11 anim12 anim13 anim14 anim15 anim16 lineup logo titlecard social showcase promo-hanukkah promo-new-year; do
  mkdir -p "/home/claude/$d"
  cp -r "$HERE/scripts/$d/." "/home/claude/$d/"
done
cp "$HERE/fonts/"*.woff2 /home/claude/export/
cp "$HERE/canvas/"* /home/claude/canvas/project/
echo "Restored to /home/claude (gen3, gen4, gen5, gen6, gen7, gen8, gen9, gen10, gen11, gen12, gen13, gen14, gen15, gen16, anim, anim7, anim1, anim8, anim9, anim2, anim3, anim4, anim5, anim10, anim11, anim12, anim13, anim14, anim15, anim16, lineup, logo, titlecard, social, showcase, promo-hanukkah, promo-new-year, export fonts, canvas/project)."
echo "Rendering needs: pip install playwright --break-system-packages && python3 -m playwright install chromium; plus numpy, scipy and ffmpeg for the animation; fonttools, brotli and uharfbuzz for the logo; Node Playwright for gen12, gen13, gen14, gen15 and gen16 render.js and the promos' render.js."
