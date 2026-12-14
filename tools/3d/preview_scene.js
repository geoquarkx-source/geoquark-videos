// Vista previa de una escena en tiempos sueltos: node preview_scene.js <modelo> <W> <H> <out.jpg> '<params-json>' t1 t2 ...
// Arma una hoja con los cuadros (lado a lado) para revisar un modelo antes de usarlo.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [model, w, h, out, pj, ...ts] = process.argv.slice(2); const W = +w, H = +h; const ROOT = __dirname;
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.route('http://g3d/**', r => { const f = path.join(ROOT, r.request().url().replace('http://g3d/', '').split('?')[0]); r.fulfill({ body: fs.readFileSync(f), contentType: f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); });
  p.on('pageerror', e => console.log('[err]', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('[page]', m.text()); });
  await p.goto('http://g3d/scene.html');
  await p.evaluate(async ([m, W, H, pj]) => await window.boot(m, W, H, pj ? JSON.parse(pj) : {}), [model, W, H, pj || '']);
  for (const [i, t] of ts.entries()) { const r = await p.evaluate(t => window.frame(t), +t); fs.writeFileSync(out.replace('.jpg', `_${i}.jpg`), Buffer.from(r.img.split(',')[1], 'base64')); }
  await b.close();
})();
