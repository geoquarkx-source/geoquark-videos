// Escena 3D completa (fondo incluido, estilo dibujo con contorno) cuadro a cuadro a JPEG.
// uso: node render_scene.js <modelo> <segundos> <W> <H> <carpeta_salida> [params-json]
// Escribe <carpeta>/f00000.jpg ... y <carpeta>/anchors.json (posición en pantalla de cada punto con nombre, para etiquetas).
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [model, secs, w, h, out, pj] = process.argv.slice(2); const W = +w, H = +h, FPS = 30, N = Math.round(+secs * FPS);
const ROOT = __dirname; fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.route('http://g3d/**', r => { const f = path.join(ROOT, r.request().url().replace('http://g3d/', '').split('?')[0]); r.fulfill({ body: fs.readFileSync(f), contentType: f.endsWith('.js') ? 'text/javascript' : f.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); });
  p.on('pageerror', e => console.log('[err]', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('[page]', m.text()); });
  await p.goto('http://g3d/scene.html');
  await p.evaluate(async ([m, W, H, pj]) => await window.boot(m, W, H, pj ? JSON.parse(pj) : {}), [model, W, H, pj || '']);
  // RANGE=a,b (cuadros): vuelve a renderizar solo ese tramo en una carpeta ya completa (copiar la caché anterior a la carpeta nueva)
  const [fa, fb] = (process.env.RANGE || `0,${N}`).split(',').map(Number); const af = path.join(out, 'anchors.json');
  const anchors = process.env.RANGE ? JSON.parse(fs.readFileSync(af)) : []; const t0 = Date.now();
  for (let i = fa; i < fb; i++) {
    const r = await p.evaluate(t => window.frame(t), i / FPS);
    fs.writeFileSync(path.join(out, `f${String(i).padStart(5, '0')}.jpg`), Buffer.from(r.img.split(',')[1], 'base64'));
    anchors[i] = r.anchors;
  }
  fs.writeFileSync(path.join(out, 'anchors.json'), JSON.stringify(anchors));
  console.log('frames', N, 'ms/frame', ((Date.now() - t0) / (fb - fa)).toFixed(0)); await b.close();
})();
