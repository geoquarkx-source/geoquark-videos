// utilidades compartidas: texturas procedurales (sin descargar nada)
export function noiseTex(T, size = 256, scale = 1, seed = 1) {
  const c = document.createElement('canvas'); c.width = c.height = size; const x = c.getContext('2d');
  let s = seed; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const im = x.createImageData(size, size);
  for (let i = 0; i < size * size; i++) { const v = 128 + (r() - 0.5) * 255 * scale; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
  x.putImageData(im, 0, 0); x.filter = 'blur(1.5px)'; x.drawImage(c, 0, 0);
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; return t;
}
export function gridTex(T, size = 256, n = 8, bg = '#0d2a6e', line = '#9fb8e8') {
  const c = document.createElement('canvas'); c.width = c.height = size; const x = c.getContext('2d');
  x.fillStyle = bg; x.fillRect(0, 0, size, size); x.strokeStyle = line; x.lineWidth = 2;
  for (let i = 0; i <= n; i++) { const p = i * size / n; x.beginPath(); x.moveTo(p, 0); x.lineTo(p, size); x.stroke(); x.beginPath(); x.moveTo(0, p); x.lineTo(size, p); x.stroke(); }
  const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t;
}

// "Construido desde cero": cada pieza entra en su momento (cae desde arriba con rebote y escala).
// parts: [{obj, t: segundo de entrada, from: [dx,dy,dz] opcional}]. Llamar reveal(parts, t) dentro de seek(t).
export function reveal(parts, t, dur = 0.6) {
  for (const p of parts) {
    if (!p.home) p.home = p.obj.position.clone();
    const u = Math.min(1, Math.max(0, (t - p.t) / dur));
    p.obj.visible = u > 0;
    const e = 1 - Math.pow(1 - u, 3), b = u < 1 ? Math.sin(u * Math.PI) * 0.08 : 0;
    const f = p.from || [0, 1.5, 0];
    p.obj.position.set(p.home.x + f[0] * (1 - e), p.home.y + f[1] * (1 - e), p.home.z + f[2] * (1 - e));
    p.obj.scale.setScalar(Math.max(0.001, e + b));
  }
}
