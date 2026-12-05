// node render.js out.png [scale] : renders gen12/inner.svg with the caption
const { chromium } = require('playwright'); const fs = require('fs');
const inner = fs.readFileSync('/home/claude/gen12/inner.svg', 'utf8');
const E = '/home/claude/export/';
const body = fs.readFileSync('/home/claude/gen12/caption.html', 'utf8').replace('{INNER}', inner);
fs.writeFileSync('/home/claude/gen12/body.html', body);
const page = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'Space Grotesk';font-weight:700;src:url(${E}sg700.woff2)}
@font-face{font-family:'Inter';font-weight:400;src:url(${E}inter400.woff2)}
body{margin:0}</style></head><body>${body}</body></html>`;
fs.writeFileSync('/home/claude/gen12/page.html', page);
(async () => { const b = await chromium.launch(); const pg = await b.newPage({viewport:{width:1080,height:1080}, deviceScaleFactor: +(process.argv[3]||1)});
 await pg.goto('file:///home/claude/gen12/page.html'); await pg.waitForTimeout(400);
 await pg.screenshot({path: process.argv[2]}); await b.close(); })();
