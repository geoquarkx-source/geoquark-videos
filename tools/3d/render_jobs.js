// Muchas tomas SceneClip en un solo Chrome, reanudable, con cuadros sueltos o completos.
// node render_jobs.js <trabajos.json> [parte/total]   trabajos: [{dir, model, params, W, H, frames:[...]}]  -> dir/fNNNNN.jpg + aNNNNN.json (anclas)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const ROOT = __dirname;
const [jf, part] = process.argv.slice(2); const [pi, pn] = (part || '0/1').split('/').map(Number); const FPS = 30;
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const J = JSON.parse(fs.readFileSync(jf));
  for (const [ji, j] of J.entries()) {
    if (ji % pn !== pi) continue; fs.mkdirSync(j.dir, { recursive: true });
    const todo = j.frames.filter(i => !fs.existsSync(path.join(j.dir, `a${String(i).padStart(5, '0')}.json`))); if (!todo.length) continue;
    const p = await b.newPage({ viewport: { width: j.W, height: j.H } });
    await p.route('http://g3d/**', r => { const f = path.join(ROOT, r.request().url().replace('http://g3d/', '').split('?')[0]); r.fulfill({ body: fs.readFileSync(f), contentType: f.endsWith('.js') ? 'text/javascript' : 'text/html' }); });
    p.on('pageerror', e => console.log('[err]', j.name, e.message)); p.on('console', m => { if (m.type() === 'error') console.log('[page]', j.name, m.text()); });
    try {
      await p.goto('http://g3d/scene.html'); await p.evaluate(async ([m, W, H, pj]) => await window.boot(m, W, H, pj), [j.model, j.W, j.H, j.params]);
      const off = j.params.off || 0, t0 = Date.now();
      for (const i of todo) { const r = await p.evaluate(t => window.frame(t), i / FPS + off); const n = String(i).padStart(5, '0'); fs.writeFileSync(path.join(j.dir, `f${n}.jpg`), Buffer.from(r.img.split(',')[1], 'base64')); fs.writeFileSync(path.join(j.dir, `a${n}.json`), JSON.stringify(r.anchors)); }
      console.log(new Date().toISOString().slice(11, 19), j.name, todo.length, 'cuadros', ((Date.now() - t0) / todo.length).toFixed(0), 'ms');
    } catch (e) { console.log('[FALLO]', j.name, e.message.slice(0, 300)); }
    await p.close();
  }
  await b.close();
})();
