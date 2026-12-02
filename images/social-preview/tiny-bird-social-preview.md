# Tiny bird: GitHub social preview

The image GitHub shows when a link to the `tiny-bird` repository is shared (the repository's "social preview").

- **Size:** 1280 × 640 PNG (GitHub's recommended size, 2:1), about 70 KB (GitHub's limit is 1 MB). An SVG of the same layout is kept alongside it.
- **Background:** the light day wall #dfe6ee from the title card, "Tiny bird. Whole flock.".
- **Logo:** the approved series logo (`images/logo/tiny-bird-logo.svg`), used as-is and not redrawn, scaled to 520 px tall (0.695 ×). The sign is centred horizontally, and the logo sits 58 px below the top edge.
- **Cord:** as on the title card, the sign hangs by its ring from a terracotta cord (#9a5940) that runs up to the top edge.
- **Safe area:** the sign, the lettering and the bird all sit well inside the frame (the sign spans about x 345–935, y 105–530; the tail tip reaches y ≈ 565), so nothing important is lost if a site crops the edges.

## Regenerating

```
python3 scripts/social/social.py images/logo/tiny-bird-logo.svg out.svg [H=520] [TOP=58]
node scripts/social/render.js out.svg out.png
```

`social.py` wraps the logo SVG's elements (dropping its title and metadata) in a 1280 × 640 SVG. `render.js` renders it with Playwright at 1280 × 640.

## Setting it on GitHub

The social preview can't be set through git. On GitHub, open the repository's **Settings → General**, find **Social preview**, click **Edit → Upload an image…** and choose `tiny-bird-social-preview.png`.
