// utilidades para los modelos de NEOM (puerto, hidrógeno, datacenter, petrolero):
// agua animada, base de maqueta, tuberías con flujo luminoso, estela, texturas de canvas.
export const C = { sand: 0xd8a86e, teal: 0x168fa8, ink: 0x0e2a33, coral: 0xff7361, gold: 0xffcc59, silver: 0xdfe6ec };
export function rng(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
export function ctex(T, w, h, draw, srgb = true) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h);
  const t = new T.CanvasTexture(c); if (srgb) t.colorSpace = T.SRGBColorSpace; t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 4; return t;
}
// mapa de normales tileable para ondas pequeñas
function waveNormal(T, n = 256) {
  return ctex(T, n, n, (x) => {
    const im = x.createImageData(n, n), P = Math.PI * 2 / n;
    const r = rng(17), W = []; for (let k = 0; k < 14; k++) { const fx = Math.round((r() - 0.5) * 2 * (2 + k * 1.3)), fy = Math.round((r() - 0.5) * 2 * (2 + k * 1.3)) || 1; W.push([fx, fy, r() * 6.28, 0.5 / (1 + k * 0.45)]); }
    const H = (i, j) => { let v = 0; for (const [fx, fy, ph, a] of W) v += Math.sin((i * fx + j * fy) * P + ph + 0.8 * Math.sin((i * fy - j * fx) * P)) * a; return v; };
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      const dx = (H(i + 1, j) - H(i - 1, j)) * 3, dy = (H(i, j + 1) - H(i, j - 1)) * 3; const l = Math.hypot(dx, dy, 1);
      const k = (j * n + i) * 4; im.data[k] = (-dx / l * 0.5 + 0.5) * 255; im.data[k + 1] = (-dy / l * 0.5 + 0.5) * 255; im.data[k + 2] = (1 / l * 0.5 + 0.5) * 255; im.data[k + 3] = 255;
    }
    x.putImageData(im, 0, 0);
  }, false);
}
// superficie de agua: plano w x d con olas por vértice (shader) + normal map desplazándose. update(t)
export function water(T, w, d, o = {}) {
  const seg = o.seg || 120;
  if (o.radius) w = d = o.radius * 2;
  const geo = o.radius ? new T.RingGeometry(0.0001, o.radius, 160, Math.round(seg / 2)) : new T.PlaneGeometry(w, d, seg, Math.max(8, Math.round(seg * d / w)));
  const nm = waveNormal(T); nm.repeat.set(w / (o.tile || 1.5), d / (o.tile || 1.5));
  const mat = new T.MeshStandardMaterial({ color: o.color ?? 0x0f7a93, roughness: o.rough ?? 0.3, metalness: 0.3, normalMap: nm, normalScale: new T.Vector2(0.12, 0.12), envMapIntensity: 1.1, transparent: !!o.opacity, opacity: o.opacity ?? 1 });
  const uT = { value: 0 }, amp = o.amp ?? 0.03;
  mat.onBeforeCompile = sh => {
    sh.uniforms.uT = uT;
    sh.vertexShader = 'uniform float uT;\n' + sh.vertexShader
      .replace('#include <beginnormal_vertex>', `
        float px = position.x, py = position.y;
        float a1 = 1.1, a2 = 1.7, a3 = 2.9;
        float fe = clamp((${o.radius ? `(${o.radius.toFixed(3)} - length(position.xy))` : `min(${(w/2).toFixed(3)} - abs(px), ${(d/2).toFixed(3)} - abs(py))`}) / 0.6, 0.0, 1.0);
        float dzdx = fe * ${amp.toFixed(4)} * (a1*cos(px*a1 + uT*1.2) + 0.6*a3*cos((px+py)*a3*0.7 + uT*2.1)*0.7);
        float dzdy = fe * ${amp.toFixed(4)} * (0.8*a2*cos(py*a2 - uT*0.9) + 0.6*a3*cos((px+py)*a3*0.7 + uT*2.1)*0.7);
        vec3 objectNormal = normalize(vec3(-dzdx, -dzdy, 1.0));
        #ifdef USE_TANGENT
          vec3 objectTangent = vec3( tangent.xyz );
        #endif`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
        transformed.z += fe * ${amp.toFixed(4)} * (sin(px*a1 + uT*1.2) + 0.8*sin(py*a2 - uT*0.9) + 0.6*sin((px+py)*a3*0.7 + uT*2.1));`);
  };
  const mesh = new T.Mesh(geo, mat); mesh.rotation.x = -Math.PI / 2;
  return { mesh, mat, update(t) { uT.value = t; nm.offset.set(t * 0.02, t * 0.013); } };
}
// bloque de maqueta: caja w x h x d con cara superior opcional y laterales con degradado (estrato)
export function slab(T, w, h, d, side, topMat) {
  const st = ctex(T, 16, 128, (x, W, H) => {
    const g = x.createLinearGradient(0, 0, 0, H);
    for (const [k, c] of side) g.addColorStop(k, c); x.fillStyle = g; x.fillRect(0, 0, W, H);
  });
  st.wrapS = st.wrapT = T.ClampToEdgeWrapping;
  const sm = new T.MeshStandardMaterial({ map: st, roughness: 0.85, metalness: 0.05 });
  const bm = new T.MeshStandardMaterial({ color: 0x111a1e, roughness: 1 });
  const top = topMat || new T.MeshStandardMaterial({ visible: false });
  const m = new T.Mesh(new T.BoxGeometry(w, h, d), [sm, sm, top, bm, sm, sm]); return m;
}
export function sandMat(T, rep = 6, color = 0xd8a86e) {
  const bump = ctex(T, 256, 256, (x, w, h) => {
    const r = rng(7); const im = x.createImageData(w, h);
    for (let i = 0; i < w * h; i++) { const v = 128 + (r() - 0.5) * 120; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
    x.putImageData(im, 0, 0);
  }, false); bump.repeat.set(rep, rep);
  const col = ctex(T, 512, 512, (x, w, h) => {
    x.fillStyle = '#d8a86e'; x.fillRect(0, 0, w, h); const r = rng(3);
    for (let i = 0; i < 260; i++) { const cx = r() * w, cy = r() * h, rad = 20 + r() * 70; const g = x.createRadialGradient(cx, cy, 0, cx, cy, rad);
      const c = r() < 0.5 ? '240,200,140' : '180,128,78'; g.addColorStop(0, `rgba(${c},0.22)`); g.addColorStop(1, `rgba(${c},0)`); x.fillStyle = g; x.fillRect(cx - rad, cy - rad, rad * 2, rad * 2); }
    for (let i = 0; i < 4000; i++) { x.fillStyle = `rgba(${r() < 0.5 ? '255,236,200' : '120,80,40'},0.12)`; x.fillRect(r() * w, r() * h, 1.5, 1.5); }
  });
  return new T.MeshStandardMaterial({ color: 0xf0cfa4, map: col, roughness: 0.95, metalness: 0, bumpMap: bump, bumpScale: 0.4 });
}
// curva por puntos con esquinas redondeadas (para tuberías)
export function polyCurve(T, pts, r = 0.15) {
  const P = pts.map(p => new T.Vector3(...p)); const cp = new T.CurvePath(); let prev = P[0];
  for (let i = 1; i < P.length - 1; i++) {
    const a = P[i - 1], b = P[i], c = P[i + 1];
    const ra = Math.min(r, a.distanceTo(b) / 2), rc = Math.min(r, b.distanceTo(c) / 2);
    const p1 = b.clone().add(a.clone().sub(b).setLength(ra)), p2 = b.clone().add(c.clone().sub(b).setLength(rc));
    if (prev.distanceTo(p1) > 1e-4) cp.add(new T.LineCurve3(prev, p1)); cp.add(new T.QuadraticBezierCurve3(p1, b, p2)); prev = p2;
  }
  cp.add(new T.LineCurve3(prev, P[P.length - 1])); return cp;
}
let dashT = null;
function dashTex(T) {
  if (!dashT) dashT = ctex(T, 128, 8, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, w, 0); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(0.15, 'rgba(255,255,255,0.15)'); g.addColorStop(0.42, 'rgba(255,255,255,1)'); g.addColorStop(0.5, 'rgba(255,255,255,1)'); g.addColorStop(0.56, 'rgba(255,255,255,0.1)'); g.addColorStop(1, 'rgba(255,255,255,0)');
    x.fillStyle = g; x.fillRect(0, 0, w, h);
  });
  return dashT;
}
// tubería con flujo: tubo base + tubo luminoso con guiones que avanzan. update(t)
export function flowPipe(T, pts, o = {}) {
  const curve = o.curve || polyCurve(T, pts, o.corner ?? 0.15); const len = curve.getLength();
  const rad = o.r ?? 0.05, segs = Math.max(16, Math.round(len * 12));
  const g = new T.Group();
  const fc = new T.Color(o.color ?? 0x44ddff), pc = new T.Color(o.pipe ?? 0x6d7a84).lerp(fc, 0.45);
  const base = new T.Mesh(new T.TubeGeometry(curve, segs, rad, 10, false), o.pipeMat || new T.MeshStandardMaterial({ color: pc, metalness: 0.55, roughness: 0.3, emissive: fc, emissiveIntensity: 0.22 }));
  g.add(base);
  const tex = dashTex(T).clone(); tex.needsUpdate = true; const sp = o.spacing ?? 0.5; tex.repeat.set(len / sp, 1);
  const fm = new T.MeshBasicMaterial({ map: tex, color: o.color ?? 0x44ddff, transparent: true, blending: T.AdditiveBlending, depthWrite: false, opacity: o.opacity ?? 0.9, toneMapped: false });
  const flow = new T.Mesh(new T.TubeGeometry(curve, segs, rad * 1.35, 10, false), fm); g.add(flow);
  const speed = o.speed ?? 1.2;
  return { group: g, base, flow, mat: fm, curve, len, update(t) { tex.offset.x = -t * speed / sp; } };
}
// estela en V detrás de un barco (plano transparente con espuma). Se coloca con la popa en x=0 y se extiende hacia -x
export function wake(T, length = 6, width = 2.4) {
  const tex = ctex(T, 256, 128, (x, w, h) => {
    x.clearRect(0, 0, w, h); const r = rng(5);
    for (let i = 0; i < 1400; i++) {
      const u = r(), side = r() < 0.5 ? -1 : 1; const spread = 0.08 + u * 0.42; const v = 0.5 + side * spread * (0.85 + r() * 0.3);
      const a = (1 - u) * 0.55 * (0.5 + r() * 0.5);
      x.fillStyle = `rgba(255,255,255,${a})`; x.beginPath(); x.arc((1 - u) * w, v * h, 0.6 + r() * 2.2 * (1 - u * 0.5), 0, 7); x.fill();
    }
    // turbulencia central de la hélice
    for (let i = 0; i < 600; i++) { const u = r() * r(); const v = 0.5 + (r() - 0.5) * (0.05 + u * 0.25); x.fillStyle = `rgba(230,250,255,${(1 - u) * 0.35})`; x.beginPath(); x.arc((1 - u) * w, v * h, 1 + r() * 2.5, 0, 7); x.fill(); }
  });
  tex.wrapS = tex.wrapT = T.ClampToEdgeWrapping;
  const m = new T.Mesh(new T.PlaneGeometry(length, width), new T.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, opacity: 0.9 }));
  m.geometry.translate(-length / 2, 0, 0); m.rotation.x = -Math.PI / 2; return m;
}
// casco de barco (vista superior: popa recta, proa curva) extruido hacia arriba. Devuelve geometría con base en y=0
export function hullGeo(T, L, B, H, bow = 0.22) {
  const s = new T.Shape(), hb = B / 2, xb = L / 2 - L * bow;
  s.moveTo(-L / 2, -hb * 0.9); s.quadraticCurveTo(-L / 2, -hb, -L / 2 + 0.1 * B, -hb); s.lineTo(xb, -hb);
  s.bezierCurveTo(xb + L * bow * 0.6, -hb, L / 2, -hb * 0.35, L / 2, 0);
  s.bezierCurveTo(L / 2, hb * 0.35, xb + L * bow * 0.6, hb, xb, hb); s.lineTo(-L / 2 + 0.1 * B, hb); s.quadraticCurveTo(-L / 2, hb, -L / 2, hb * 0.9); s.closePath();
  const g = new T.ExtrudeGeometry(s, { depth: H, bevelEnabled: false, curveSegments: 16 }); g.rotateX(-Math.PI / 2); // extrusión hacia +y; shape y -> -z
  return { geo: g, shape: s };
}
export function shapeTop(T, shape) { const g = new T.ShapeGeometry(shape, 16); g.rotateX(-Math.PI / 2); return g; }
// textura de contenedor corrugado (gris; se tiñe con instanceColor)
export function containerTex(T) {
  return ctex(T, 128, 32, (x, w, h) => {
    x.fillStyle = '#e8e8e8'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < w; i += 4) { x.fillStyle = 'rgba(0,0,0,0.16)'; x.fillRect(i, 0, 1.5, h); x.fillStyle = 'rgba(255,255,255,0.25)'; x.fillRect(i + 2, 0, 1, h); }
    x.fillStyle = 'rgba(0,0,0,0.35)'; x.fillRect(0, 0, w, 2); x.fillRect(0, h - 2, w, 2); x.fillRect(0, 0, 3, h); x.fillRect(w - 3, 0, 3, h);
  });
}
export const BOX_COLORS = [0xc0392b, 0x1f6fb2, 0x2e8b57, 0xe67e22, 0xf1c40f, 0x7f8c8d, 0x8e44ad, 0xecf0f1, 0x16a085, 0xd35400, 0x2c3e50, 0xff7361, 0x168fa8, 0x9b2d20];
export const ease = x => x * x * (3 - 2 * x), clamp = x => Math.max(0, Math.min(1, x));
