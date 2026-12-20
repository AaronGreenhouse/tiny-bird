// node render.js out.png [scale]  : renders inner.svg at 1080 x scale
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const inner=fs.readFileSync(path.join(__dirname,'inner.svg'),'utf8');
const f=b=>fs.readFileSync('/home/claude/export/'+b).toString('base64');
const html=`<html><head><style>@font-face{font-family:"Space Grotesk";font-weight:700;src:url(data:font/woff2;base64,${f('sg700.woff2')})}
body{margin:0}</style></head><body><svg width="1080" height="1080" viewBox="0 0 1080 1080" xmlns="http://www.w3.org/2000/svg">${inner}</svg></body></html>`;
fs.writeFileSync(path.join(__dirname,'page.html'),html);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080},deviceScaleFactor:+(process.argv[3]||1)});
await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
await p.screenshot({path:process.argv[2]});await b.close();})();
