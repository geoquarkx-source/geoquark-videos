// Render de clips 3D (three.js) con fondo transparente para componer en los videos de GeoQuark.
// uso: node render3d.js <modelo> <segundos> <tam|ANCHOxALTO> <salida.rgba> [params-json]
// Escribe frames RGBA crudos (tam x tam, 30 fps) uno detrás del otro; gq3d.Clip los lee y los compone.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [model, secs, size, out, pj] = process.argv.slice(2); const [SW, SH] = String(size).includes('x') ? size.split('x').map(Number) : [+size, +size]; const FPS = 30, N = Math.round(+secs * FPS);
const ROOT = __dirname;
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: SW, height: SH } });
  await p.route('http://g3d/**', r => { const f = path.join(ROOT, r.request().url().replace('http://g3d/', '')); r.fulfill({ body: fs.readFileSync(f), contentType: f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); });
  p.on('console', m => console.log('[page]', m.text())); p.on('pageerror', e => console.log('[err]', e.message));
  await p.goto('http://g3d/page.html');
  await p.evaluate(async ([m, s, pj]) => await window.boot(m, s[0], s[1], pj ? JSON.parse(pj) : {}), [model, [SW, SH], pj || '']);
  const t0 = Date.now();
  if (out.endsWith('/')) {   // carpeta: un .webp por cuadro (con alfa), mucho más liviano que RGBA crudo
    fs.mkdirSync(out, { recursive: true });
    for (let i = 0; i < N; i++) {
      const f = path.join(out, `f${String(i).padStart(5, '0')}.webp`); if (fs.existsSync(f)) continue;
      const url = await p.evaluate(t => window.frameImg(t, 0.9), i / FPS);
      fs.writeFileSync(f + '.tmp', Buffer.from(url.split(',')[1], 'base64')); fs.renameSync(f + '.tmp', f);
    }
  } else {
    const fd = fs.openSync(out, 'w');
    for (let i = 0; i < N; i++) {
      const b64 = await p.evaluate(t => window.frame(t), i / FPS);
      fs.writeSync(fd, Buffer.from(b64, 'base64'));
    }
    fs.closeSync(fd);
  } console.log('frames', N, 'ms/frame', ((Date.now() - t0) / N).toFixed(0)); await b.close();
})();
