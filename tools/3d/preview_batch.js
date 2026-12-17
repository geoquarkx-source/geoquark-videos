// Hojas de vista previa de muchas tomas en una sola corrida: node preview_batch.js <trabajos.json> <carpeta> [W H]
// trabajos: [[nombre, modelo, params, [t1, t2, ...]], ...] -> <carpeta>/<nombre>.jpg (cuadros lado a lado, 3 por fila) y ms/cuadro.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const [jf, outd, w, h] = process.argv.slice(2); const W = +(w || 640), H = +(h || 360), ROOT = __dirname; fs.mkdirSync(outd, { recursive: true });
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  for (const [name, model, params, ts] of JSON.parse(fs.readFileSync(jf))) {
    const p = await b.newPage({ viewport: { width: W, height: H } });
    await p.route('http://g3d/**', r => { const f = path.join(ROOT, r.request().url().replace('http://g3d/', '').split('?')[0]); r.fulfill({ body: fs.readFileSync(f), contentType: f.endsWith('.js') ? 'text/javascript' : 'text/html' }); });
    p.on('pageerror', e => console.log('[err]', name, e.message)); p.on('console', m => { if (m.type() === 'error') console.log('[page]', name, m.text()); });
    try {
      await p.goto('http://g3d/scene.html'); await p.evaluate(async ([m, W, H, pj]) => await window.boot(m, W, H, pj), [model, W, H, params]);
      await p.evaluate(t => window.frame(t), ts[0]); const t0 = Date.now(); const ims = [];
      for (const t of ts) ims.push((await p.evaluate(t => window.frame(t), +t)).img);
      const ms = ((Date.now() - t0) / ts.length).toFixed(0);
      const url = await p.evaluate(async ([ims, ts, W, H]) => { const c = document.createElement('canvas'); c.width = W * 3; c.height = H * Math.ceil(ims.length / 3); const x = c.getContext('2d'); x.font = '22px sans-serif'; for (let i = 0; i < ims.length; i++) { const im = new Image(); im.src = ims[i]; await im.decode(); x.drawImage(im, (i % 3) * W, Math.floor(i / 3) * H); x.fillStyle = '#ff0'; x.fillText('t=' + ts[i], (i % 3) * W + 8, Math.floor(i / 3) * H + 24); } return c.toDataURL('image/jpeg', 0.85); }, [ims, ts, W, H]);
      fs.writeFileSync(path.join(outd, name + '.jpg'), Buffer.from(url.split(',')[1], 'base64')); console.log(name, ms + ' ms/cuadro');
    } catch (e) { console.log('[FALLO]', name, e.message.slice(0, 200)); }
    await p.close();
  }
  await b.close();
})();
