// node film.js keys            -> key_<t>.png from keys.jsonl
// node film.js full out.mp4    -> silent 1080x1080 30 fps MP4 from full.jsonl
const { chromium } = require('playwright'); const fs = require('fs'); const { spawn } = require('child_process');
const D = '/home/claude/anim14/'; const mode = process.argv[2];
const frames = fs.readFileSync(D + mode + '.jsonl', 'utf8').trim().split('\n').map(JSON.parse);
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1080 } });
  await pg.goto('file://' + D + 'page.html'); await pg.waitForTimeout(500);
  const show = f => pg.evaluate(([s, c]) => { document.querySelector('svg').innerHTML = s; document.getElementById('cap').style.opacity = c; }, [f.s, f.c]);
  if (mode === 'keys') {
    for (const f of frames) { await show(f); await pg.screenshot({ path: D + `key_${f.t}.png` }); }
  } else {
    const out = process.argv[3], tmp = out.replace('.mp4', '.tmp.mp4');
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (const f of frames) { await show(f); const buf = await pg.screenshot({ type: 'jpeg', quality: 92 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); const rc = await new Promise(r => ff.on('close', r));
    if (rc === 0) fs.renameSync(tmp, out); console.log('rc', rc, frames.length, 'frames');
  }
  await b.close();
})();
