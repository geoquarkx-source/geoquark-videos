// Kit de Marte (estilo dibujo con contorno) para escenas completas con SceneClip: terreno, cielo, rocas, astronauta, nave,
// módulos, rover, reactor, paneles, polvo. Uso: const M = kit(T, K, scene); ver marte_suelo.js.
// OJO: este archivo no entra en la clave de caché de SceneClip; si se cambia, borrar la caché de los clips afectados.
export const COL = { rust: 0xc8623a, rust2: 0xa84a2c, dark: 0x6e2f22, peach: 0xf2b48a, white: 0xf3f1ec, ice: 0x8fd3ff, blue: 0x3f8fd6, steel: 0xc3c9d1, black: 0x23242c, lime: 0xc9f26b, red: 0xe2483d, gold: 0xe9a93a, green: 0x5fb548, violet: 0xb06bff, grey: 0x8c9099 };
export const ease = u => { u = Math.min(1, Math.max(0, u)); return u * u * (3 - 2 * u); };
export const eout = u => { u = Math.min(1, Math.max(0, u)); return 1 - Math.pow(1 - u, 3); };
export const back = u => { u = Math.min(1, Math.max(0, u)) - 1; return u * u * (2.7 * u + 1.7) + 1; };
export const pr = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
export const mix = (a, b, u) => a + (b - a) * u;
export function rng(seed) { let s = seed * 7919 + 13; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
// cámara por claves: cam(t, [[t, [px,py,pz], [lx,ly,lz], fov?], ...]) con suavizado (Catmull)
export function camPath(cam, t, K) {
  let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++;
  const a = K[i], b = K[Math.min(i + 1, K.length - 1)], p0 = K[Math.max(0, i - 1)], p3 = K[Math.min(K.length - 1, i + 2)];
  const u = b[0] > a[0] ? Math.min(1, Math.max(0, (t - a[0]) / (b[0] - a[0]))) : 1;
  const e = K.length === 2 ? ease(u) * 0.5 + u * 0.5 : u;
  const cr = (q, j) => { const w = k => k[q][j]; const A = w(p0), B = w(a), C = w(b), D = w(p3); return 0.5 * (2 * B + (C - A) * e + (2 * A - 5 * B + 4 * C - D) * e * e + (3 * B - A - 3 * C + D) * e * e * e); };
  const n = Math.sin(t * 0.8) * 0.012, m = Math.sin(t * 0.53 + 1) * 0.012; const d = Math.hypot(cr(1, 0) - cr(2, 0), cr(1, 1) - cr(2, 1), cr(1, 2) - cr(2, 2));
  cam.position.set(cr(1, 0) + n * d, cr(1, 1) + m * d, cr(1, 2)); cam.lookAt(cr(2, 0), cr(2, 1), cr(2, 2));
  const f = mix(a[3] || 45, b[3] || 45, ease(u)); if (Math.abs(cam.fov - f) > 1e-3) { cam.fov = f; cam.updateProjectionMatrix(); }
}
export const SKY = {
  dia: { top: 0xb9745a, mid: 0xe9a981, low: 0xf8d5b4, fog: 0xf0bf98, sun: 0xfff0dc, si: 2.5, hs: 0xffd9bd, hg: 0x9a5136, hi: 1.25, n: 60, f: 420 },
  ocaso: { top: 0x2a1d33, mid: 0x7a5060, low: 0x9fd0f2, fog: 0x86707c, sun: 0xbfe2ff, si: 1.3, hs: 0x9aa7d0, hg: 0x5a3038, hi: 0.95, n: 40, f: 300 },
  noche: { top: 0x070712, mid: 0x12111f, low: 0x2a2233, fog: 0x1a1724, sun: 0x9fb6ff, si: 0.75, hs: 0x56609a, hg: 0x2d1a1e, hi: 0.8, n: 40, f: 260 },
  tormenta: { top: 0x5a2c1c, mid: 0x86452a, low: 0x9c5432, fog: 0x8a482c, sun: 0xffb27a, si: 1.0, hs: 0xc07a52, hg: 0x5a2c1c, hi: 0.9, n: 8, f: 80 },
};
export function kit(T, K, scene) {
  const M = {}; const cache = {};
  M.toon = (c, o) => { if (o) return K.toon(T, c, o); return cache[c] || (cache[c] = K.toon(T, c)); };
  M.no = m => { m.userData.outlineParameters = { visible: false }; return m; };
  M.basic = (c, o = {}) => M.no(new T.MeshBasicMaterial({ color: c, ...o }));
  M.add = (c, op = 0.5, o = {}) => M.no(new T.MeshBasicMaterial({ color: c, transparent: true, opacity: op, blending: T.AdditiveBlending, depthWrite: false, fog: false, ...o }));
  M.glass = (c = 0x9fd8ff, op = 0.25) => M.no(new T.MeshBasicMaterial({ color: c, transparent: true, opacity: op, depthWrite: false, side: T.DoubleSide }));
  const mat = c => (c && c.isMaterial) ? c : M.toon(c);
  M.mesh = (g, c, x = 0, y = 0, z = 0, par = scene, sh = true) => { const m = new T.Mesh(g, mat(c)); m.position.set(x, y, z); m.castShadow = sh; m.receiveShadow = sh; par.add(m); return m; };
  M.box = (w, h, d, c, x, y, z, p, sh) => M.mesh(new T.BoxGeometry(w, h, d), c, x, y, z, p, sh);
  M.cyl = (a, b, h, c, x, y, z, p, s = 20, sh) => M.mesh(new T.CylinderGeometry(a, b, h, s), c, x, y, z, p, sh);
  M.sph = (r, c, x, y, z, p, s = 20, sh) => M.mesh(new T.SphereGeometry(r, s, Math.round(s * 0.7)), c, x, y, z, p, sh);
  M.cap = (r, l, c, x, y, z, p, sh) => M.mesh(new T.CapsuleGeometry(r, l, 5, 12), c, x, y, z, p, sh);
  M.tor = (R, r, c, x, y, z, p, sh) => M.mesh(new T.TorusGeometry(R, r, 8, 28), c, x, y, z, p, sh);
  M.grp = (x = 0, y = 0, z = 0, p = scene) => { const g = new T.Group(); g.position.set(x, y, z); p.add(g); return g; };
  M.tex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return t; };
  // une muchas geometrías (con matriz) en una sola malla
  M.merge = (list, c, par = scene, sh = true) => {
    let n = 0; const L = list.map(([g, m]) => { const q = (g.index ? g.toNonIndexed() : g.clone()); q.applyMatrix4(m); n += q.attributes.position.count; return q; });
    const P = new Float32Array(n * 3), N = new Float32Array(n * 3); let o = 0;
    for (const q of L) { P.set(q.attributes.position.array, o); N.set(q.attributes.normal.array, o); o += q.attributes.position.count * 3; }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setAttribute('normal', new T.BufferAttribute(N, 3));
    return M.mesh(g, c, 0, 0, 0, par, sh);
  };
  M.mx = (x, y, z, sx = 1, sy = sx, sz = sx, rx = 0, ry = 0, rz = 0) => new T.Matrix4().compose(new T.Vector3(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(rx, ry, rz)), new T.Vector3(sx, sy, sz));

  // ---------- cielo + luz + niebla. Devuelve {sun, set(a, b, u)} para mezclar dos cielos
  M.sky = (name = 'dia', sunDir = [0.5, 0.75, 0.35]) => {
    const u = { top: { value: new T.Color() }, mid: { value: new T.Color() }, low: { value: new T.Color() }, sd: { value: new T.Vector3(...sunDir).normalize() }, sg: { value: 0.5 }, sc: { value: new T.Color(0xfff4e6) } };
    const dome = new T.Mesh(new T.SphereGeometry(450, 24, 16), M.no(new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, fog: false, uniforms: u,
      vertexShader: 'varying vec3 d; void main(){ d=normalize(position); gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0); }',
      fragmentShader: `uniform vec3 top,mid,low,sd,sc; uniform float sg; varying vec3 d; void main(){ vec3 n=normalize(d); float h=max(n.y,0.0);
        vec3 c=mix(low,mid,smoothstep(0.0,0.22,h)); c=mix(c,top,smoothstep(0.18,0.75,h)); float s=max(dot(n,sd),0.0);
        c+=sc*sg*(0.30*pow(s,10.0)+0.35*pow(s,70.0)); c=mix(c,vec3(1.0),smoothstep(0.9990,0.9993,s)*step(0.01,sg));
        gl_FragColor=vec4(c,1.0); gl_FragColor=linearToOutputTexel(gl_FragColor); }` })));
    dome.frustumCulled = false; dome.renderOrder = -10; scene.add(dome);
    const hemi = new T.HemisphereLight(0xffffff, 0x884433, 1); scene.add(hemi);
    const sun = new T.DirectionalLight(0xffffff, 2); sun.position.set(...sunDir).normalize().multiplyScalar(60); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024);
    const sc = sun.shadow.camera; sc.left = sc.bottom = -22; sc.right = sc.top = 22; sc.near = 1; sc.far = 140; sun.shadow.bias = -0.0012; scene.add(sun); scene.add(sun.target);
    scene.fog = new T.Fog(0xffffff, 60, 400); const A = new T.Color(), B = new T.Color();
    const S = { dome, sun, hemi, u, aim(x, y, z, r) { sun.target.position.set(x, y, z); sun.position.set(...sunDir).normalize().multiplyScalar(60).add(sun.target.position); if (r && r !== sc.right) { sc.left = sc.bottom = -r; sc.right = sc.top = r; sc.updateProjectionMatrix(); } },
      dir(d) { sunDir = d; u.sd.value.set(...d).normalize(); },
      set(a, b, k) { const p = SKY[a], q = SKY[b || a]; k = k || 0; const m = (x, y) => A.setHex(x).lerp(B.setHex(y), k);
        u.top.value.copy(m(p.top, q.top)); u.mid.value.copy(m(p.mid, q.mid)); u.low.value.copy(m(p.low, q.low)); scene.fog.color.copy(m(p.fog, q.fog)); scene.fog.near = mix(p.n, q.n, k); scene.fog.far = mix(p.f, q.f, k);
        sun.color.copy(m(p.sun, q.sun)); sun.intensity = mix(p.si, q.si, k); hemi.color.copy(m(p.hs, q.hs)); hemi.groundColor.copy(m(p.hg, q.hg)); hemi.intensity = mix(p.hi, q.hi, k);
        const g = { dia: 0.35, ocaso: 0.9, noche: 0, tormenta: 0 }; u.sg.value = mix(g[a], g[b || a], k); const w = { dia: 0xfff0dc, ocaso: 0x9fd4ff, noche: 0, tormenta: 0xffa060 }; u.sc.value.copy(m(w[a], w[b || a])); } };
    S.set(name); return S;
  };
  // ---------- terreno: plano en el centro (radio flat), lomas alrededor, mesetas al fondo, rocas. height(x,z)
  M.ground = (o = {}) => {
    const { size = 460, seg = 120, flat = 26, amp = 5, seed = 2, rocks = 130, mesas = 9, color = COL.rust, color2 = COL.rust2, crater = null } = o; const r = rng(seed);
    const W = []; for (let i = 0; i < 7; i++) { const a = r() * 6.28, f = 0.018 * (1 + i * 0.75); W.push([Math.cos(a) * f, Math.sin(a) * f, r() * 6.28, 1 / (1 + i * 0.8)]); }
    const H = (x, z) => { let v = 0; for (const [a, b, p, k] of W) v += Math.sin(x * a + z * b + p + 0.6 * Math.sin(x * b - z * a)) * k; const d = Math.hypot(x, z); const m = ease((d - flat) / (flat * 2.2));
      let y = (v * 0.55 + 0.55) * amp * m + 0.12 * Math.sin(x * 0.9 + 1) * Math.sin(z * 0.8) * 0.5;
      if (crater) for (const [cx, cz, cr, cd] of crater) { const q = Math.hypot(x - cx, z - cz) / cr; if (q < 2.2) y += q < 1 ? -cd * (1 - q * q) + cd * 0.28 * q * q : cd * 0.28 * Math.exp(-(q - 1) * 3.2); } return y; };
    const g = new T.PlaneGeometry(size, size, seg, seg); g.rotateX(-Math.PI / 2); const p = g.attributes.position, C = new Float32Array(p.count * 3); const c1 = new T.Color(color), c2 = new T.Color(color2), c = new T.Color();
    for (let i = 0; i < p.count; i++) { // más resolución cerca del centro
      let x = p.getX(i), z = p.getZ(i); const s = size / 2; x = Math.sign(x) * Math.pow(Math.abs(x) / s, 1.7) * s; z = Math.sign(z) * Math.pow(Math.abs(z) / s, 1.7) * s; p.setX(i, x); p.setZ(i, z); p.setY(i, H(x, z));
      const n = 0.5 + 0.5 * Math.sin(x * 0.21 + 2 * Math.sin(z * 0.13)) * Math.sin(z * 0.17 + 1.5 * Math.sin(x * 0.11)); c.copy(c1).lerp(c2, n * 0.75); C.set([c.r, c.g, c.b], i * 3); }
    g.setAttribute('color', new T.BufferAttribute(C, 3)); g.computeVertexNormals();
    const m = M.mesh(g, M.no(K.toon(T, 0xffffff, { vertexColors: true })), 0, 0, 0, scene, true); m.castShadow = false;
    if (rocks) { const L = []; const ic = new T.IcosahedronGeometry(1, 0); for (let i = 0; i < rocks; i++) { const a = r() * 6.28, d = (o.rmin || 6) + Math.pow(r(), 1.6) * 90; const x = Math.cos(a) * d, z = Math.sin(a) * d, s = 0.12 + Math.pow(r(), 4) * 1.5 * (0.5 + d / 60); if (o.clear && o.clear(x, z)) continue; L.push([ic, M.mx(x, H(x, z) + s * 0.2, z, s * (0.8 + r() * 0.6), s * (0.5 + r() * 0.4), s, r(), r() * 6, r())]); } M.merge(L, COL.rust2); }
    for (let i = 0; i < mesas; i++) { const a = (i + r() * 0.7) / mesas * 6.28, d = 150 + r() * 110; const hh = 16 + r() * 30, rr = 18 + r() * 34; const me = M.grp(Math.cos(a) * d, -2, Math.sin(a) * d);
      const cs = [0xb0583a, 0xc46a45, 0x9c4a30]; let y = 0, q = rr * 1.5; for (let k = 0; k < 4; k++) { const h = hh * [0.4, 0.18, 0.3, 0.12][k]; const b = M.mesh(new T.CylinderGeometry(q * [0.72, 0.97, 0.94, 0.98][k], q, h, 11), M.no(K.toon(T, cs[k % 3])), 0, y + h / 2, 0, me, false); b.scale.z = 0.6 + r() * 0.1; y += h; q *= [0.72, 0.97, 0.94, 0.98][k]; } me.rotation.y = r() * 3; }
    return { mesh: m, H };
  };
  // ---------- polvo en el aire
  M.dust = (n = 160, box = [40, 10, 40], size = 0.09, color = 0xffd9b8, op = 0.7) => {
    const r = rng(5), P = new Float32Array(n * 3), S = []; for (let i = 0; i < n; i++) S.push([r() * box[0], r() * box[1], r() * box[2], 0.4 + r()]);
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 3)); const ct = M.tex(32, 32, c => { c.fillStyle = '#fff'; c.beginPath(); c.arc(16, 16, 14, 0, 7); c.fill(); }); const m = new T.Points(g, new T.PointsMaterial({ color, size, map: ct, transparent: true, opacity: op, depthWrite: false })); m.frustumCulled = false; scene.add(m);
    return { m, update(t, wind = 1, c = [0, 0, 0]) { for (let i = 0; i < n; i++) { const [x, y, z, s] = S[i]; P[i * 3] = c[0] - box[0] / 2 + (x + t * wind * s * 2.2) % box[0]; P[i * 3 + 1] = c[1] + (y + Math.sin(t * s + i) * 0.5 + box[1]) % box[1]; P[i * 3 + 2] = c[2] - box[2] / 2 + (z + t * wind * 0.3) % box[2]; } for (let i = 0; i < n; i++) { const dx = P[i*3]-c[0], dz = P[i*3+2]-c[2]; if (dx*dx+dz*dz < 14) P[i*3+1] = -50; } g.attributes.position.needsUpdate = true; } };
  };
  // nube de polvo/humo: bolitas que crecen. puff(k 0..1)
  M.puffs = (n = 26, color = 0xd98a62, par = scene, seed = 3) => { const r = rng(seed), g = M.grp(0, 0, 0, par), L = []; const ic = new T.SphereGeometry(1, 14, 10); const mt = M.no(K.toon(T, color, { transparent: true, opacity: 0.85 }));
    for (let i = 0; i < n; i++) { const m = M.mesh(ic, mt, 0, 0, 0, g, false); L.push([m, r() * 6.28, 0.6 + r() * 0.8, r() * 0.35, 0.6 + r() * 0.7]); }
    g.visible = false; return { g, mt, update(k, R = 8, S = 1.2) { g.visible = k > 0 && k < 1; mt.opacity = 0.85 * (1 - ease((k - 0.45) / 0.55)); for (const [m, a, d, dl, s] of L) { const q = eout((k - dl * 0.5) / (1 - dl * 0.5)); m.position.set(Math.cos(a) * d * R * q, s * S * (0.4 + q * 0.9), Math.sin(a) * d * R * q); m.scale.setScalar(Math.max(0.001, S * s * (0.3 + q))); } } }; };
  // ---------- estrellas
  M.stars = (n = 900, R = 400, size = 1.6) => { const r = rng(11), P = []; for (let i = 0; i < n; i++) { const u = r() * 2 - 1, a = r() * 6.28, s = Math.sqrt(1 - u * u); P.push(R * s * Math.cos(a), R * u, R * s * Math.sin(a)); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); const m = new T.Points(g, new T.PointsMaterial({ color: 0xffffff, size, sizeAttenuation: false, fog: false, transparent: true })); m.frustumCulled = false; scene.add(m); return m; };
  // planeta de dibujo: 'marte' | 'tierra' | 'fobos'
  M.planet = (kind, R, x, y, z, par = scene, seed = 4) => {
    const r = rng(seed); const tx = M.tex(1024, 512, (c, w, h) => {
      const blob = (n, cols, a, b, al = 1) => { for (let i = 0; i < n; i++) { c.globalAlpha = al; c.fillStyle = cols[Math.floor(r() * cols.length)]; const X = r() * w, Y = h * (0.12 + r() * 0.76), q = a + r() * b; for (let k = 0; k < 9; k++) for (const o of [-w, 0, w]) { c.beginPath(); c.ellipse(X + o + (r() - .5) * q * 2.6, Y + (r() - .5) * q * 1.1, q * (0.4 + r() * 0.5), q * (0.25 + r() * 0.35), r(), 0, 7); c.fill(); } } c.globalAlpha = 1; };
      if (kind === 'tierra') { c.fillStyle = '#2f7fd0'; c.fillRect(0, 0, w, h); blob(13, ['#58b05a', '#6fbf5f', '#c9b56a'], 34, 46); c.fillStyle = '#f4f9ff'; c.fillRect(0, 0, w, 26); c.fillRect(0, h - 34, w, 34); blob(16, ['#ffffff'], 14, 30, 0.8); }
      else if (kind === 'marte') { c.fillStyle = '#cf6b42'; c.fillRect(0, 0, w, h); blob(16, ['#b85734', '#dd8358', '#a84c30'], 40, 60, 0.8); blob(9, ['#8a3c2a'], 24, 34, 0.75); for (let i = 0; i < 60; i++) { c.strokeStyle = 'rgba(110,45,30,.55)'; c.lineWidth = 2; c.beginPath(); c.arc(r() * w, 40 + r() * (h - 80), 3 + r() * 9, 0, 7); c.stroke(); } c.strokeStyle = '#7c3324'; c.lineWidth = 9; c.beginPath(); c.moveTo(380, 270); c.bezierCurveTo(450, 250, 520, 300, 640, 276); c.stroke(); c.fillStyle = '#fbf3ea'; c.fillRect(0, 0, w, 24); for (let i = 0; i < 40; i++) { c.beginPath(); c.arc(i * 26, 24 + r() * 8, 14, 0, 7); c.fill(); c.beginPath(); c.arc(i * 26, h - 14, 12, 0, 7); c.fill(); } }
      else { c.fillStyle = '#8d7a70'; c.fillRect(0, 0, w, h); for (let i = 0; i < 130; i++) { const X = r() * w, Y = r() * h, q = 4 + r() * r() * 46; c.fillStyle = '#74645c'; c.beginPath(); c.arc(X, Y, q, 0, 7); c.fill(); c.fillStyle = '#9d8a7f'; c.beginPath(); c.arc(X + q * .15, Y + q * .15, q * .75, 0, 7); c.fill(); } }
    }); const g = new T.SphereGeometry(R, 48, 32); if (kind === 'fobos') { const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const X = p.getX(i) / R, Y = p.getY(i) / R, Z = p.getZ(i) / R; const s = 1 + 0.09 * Math.sin(X * 4 + 1) * Math.sin(Y * 3.3) + 0.06 * Math.sin(Z * 7 + X * 3); p.setXYZ(i, X * R * s * 1.25, Y * R * s * 0.95, Z * R * s); } g.computeVertexNormals(); }
    const m = M.mesh(g, M.toon(0xffffff, { map: tx, fog: false }), x, y, z, par, false); return m; };
  M.halo = (R, color, x, y, z, par = scene, op = 0.5) => { const t = M.tex(256, 256, c => { const g = c.createRadialGradient(128, 128, 60, 128, 128, 128); g.addColorStop(0, 'rgba(255,255,255,.9)'); g.addColorStop(1, 'rgba(255,255,255,0)'); c.fillStyle = g; c.fillRect(0, 0, 256, 256); }); const s = new T.Sprite(new T.SpriteMaterial({ map: t, color, transparent: true, opacity: op, blending: T.AdditiveBlending, depthWrite: false, fog: false })); s.scale.setScalar(R * 2); s.position.set(x, y, z); par.add(s); return s; };

  // ---------- astronauta (1,9 m). walk(fase, amp), arm(l, r)
  M.astro = (x = 0, y = 0, z = 0, accent = COL.ice, par = scene) => {
    const g = M.grp(x, y, z, par), b = M.grp(0, 0, 0, g); const w = COL.white; const A = {};
    const torso = M.cap(0.3, 0.34, w, 0, 1.18, 0, b); torso.scale.set(1.05, 1, 0.85); M.box(0.3, 0.2, 0.09, 0xb9c0c8, 0, 1.22, 0.27, b); M.box(0.07, 0.05, 0.03, COL.red, -0.07, 1.25, 0.32, b); M.box(0.07, 0.05, 0.03, COL.lime, 0.06, 1.25, 0.32, b);
    M.tor(0.27, 0.035, accent, 0, 0.98, 0, b).rotation.x = Math.PI / 2; M.box(0.5, 0.62, 0.24, 0xdcdfe2, 0, 1.28, -0.34, b); M.box(0.36, 0.06, 0.26, accent, 0, 1.44, -0.34, b);
    const head = M.grp(0, 1.72, 0, b); M.sph(0.27, w, 0, 0, 0, head, 22); const v = M.sph(0.235, COL.gold, 0, 0.0, 0.075, head, 20); v.scale.set(1, 0.82, 1); M.box(0.1, 0.04, 0.02, 0xfff1c8, -0.07, 0.08, 0.3, head, false); M.tor(0.21, 0.03, accent, 0, -0.2, 0, head).rotation.x = Math.PI / 2;
    const limb = (sx, y0, up, lo, r, hand) => { const s = M.grp(sx, y0, 0, b); M.cap(r, up - r, w, 0, -up / 2, 0, s); M.tor(r * 1.02, 0.025, accent, 0, -up * 0.45, 0, s).rotation.x = Math.PI / 2; const e = M.grp(0, -up, 0, s); M.cap(r * 0.92, lo - r, w, 0, -lo / 2, 0, e); hand(e, lo); return [s, e]; };
    const glove = (e, l) => M.sph(0.095, accent, 0, -l - 0.04, 0, e, 12), boot = (e, l) => { M.box(0.19, 0.15, 0.32, 0x9aa1aa, 0, -l - 0.0, 0.05, e); };
    A.al = limb(-0.38, 1.46, 0.32, 0.3, 0.1, glove); A.ar = limb(0.38, 1.46, 0.32, 0.3, 0.1, glove); A.ll = limb(-0.155, 0.84, 0.4, 0.36, 0.125, boot); A.lr = limb(0.155, 0.84, 0.4, 0.36, 0.125, boot);
    A.al[0].rotation.z = -0.18; A.ar[0].rotation.z = 0.18; A.g = g; A.b = b; A.head = head;
    A.walk = (f, a = 0.5) => { const s = Math.sin(f), c = Math.sin(f + Math.PI); A.ll[0].rotation.x = -s * a; A.lr[0].rotation.x = -c * a; A.ll[1].rotation.x = Math.max(0, Math.cos(f)) * a * 1.3; A.lr[1].rotation.x = Math.max(0, -Math.cos(f)) * a * 1.3; A.al[0].rotation.x = s * a * 0.8; A.ar[0].rotation.x = c * a * 0.8; A.al[1].rotation.x = A.ar[1].rotation.x = -0.35; b.position.y = Math.abs(Math.cos(f)) * 0.06 * a; b.rotation.x = 0.05 + a * 0.06; };
    return A;
  };
  // ---------- persona sin traje (interior), 1,75 m
  M.person = (x, y, z, shirt = COL.blue, skin = 0xd9a07a, hair = 0x3a2a22, par = scene) => {
    const g = M.grp(x, y, z, par), A = { g }; const b = M.grp(0, 0, 0, g); A.b = b; M.cap(0.21, 0.36, shirt, 0, 1.08, 0, b).scale.z = 0.75; const h = M.grp(0, 1.58, 0, b); A.head = h; M.sph(0.185, skin, 0, 0, 0, h, 18); const hh = M.sph(0.197, hair, 0, 0.045, -0.035, h, 16); hh.scale.y = 0.92; for (const s of [-1, 1]) M.sph(0.022, 0x22222a, s * 0.065, 0.0, 0.178, h, 8, false);
    const limb = (sx, y0, up, lo, r, c1, c2) => { const s = M.grp(sx, y0, 0, b); M.cap(r, up - r, c1, 0, -up / 2, 0, s); const e = M.grp(0, -up, 0, s); M.cap(r * 0.9, lo - r, c2, 0, -lo / 2, 0, e); return [s, e]; };
    A.al = limb(-0.27, 1.34, 0.28, 0.28, 0.065, shirt, skin); A.ar = limb(0.27, 1.34, 0.28, 0.28, 0.065, shirt, skin); A.ll = limb(-0.11, 0.8, 0.38, 0.36, 0.09, 0x3b4252, 0x3b4252); A.lr = limb(0.11, 0.8, 0.38, 0.36, 0.09, 0x3b4252, 0x3b4252);
    for (const q of [A.ll, A.lr]) M.box(0.13, 0.08, 0.26, 0xf0eee8, 0, -0.38, 0.05, q[1]); A.al[0].rotation.z = -0.12; A.ar[0].rotation.z = 0.12;
    A.walk = (f, a = 0.5) => { const s = Math.sin(f); A.ll[0].rotation.x = -s * a; A.lr[0].rotation.x = s * a; A.ll[1].rotation.x = Math.max(0, Math.cos(f)) * a * 1.4; A.lr[1].rotation.x = Math.max(0, -Math.cos(f)) * a * 1.4; A.al[0].rotation.x = s * a * 0.9; A.ar[0].rotation.x = -s * a * 0.9; A.al[1].rotation.x = A.ar[1].rotation.x = -0.6 * Math.min(1, a * 2); b.position.y = Math.abs(Math.cos(f)) * 0.05 * a; };
    A.sit = () => { for (const q of [A.ll, A.lr]) { q[0].rotation.x = -1.5; q[1].rotation.x = 1.5; } b.position.y = -0.36; }; return A;
  };
  // ---------- nave tipo Starship (acero + losetas negras). alto ~ L. Base en y=0
  M.ship = (L = 20, par = scene, o = {}) => {
    const g = M.grp(0, 0, 0, par), R = L * 0.09; const pts = []; for (let i = 0; i <= 14; i++) { const u = i / 14; pts.push(new T.Vector2(R * Math.sqrt(1 - Math.pow(u, 2.1)), L * 0.72 + L * 0.28 * u)); }
    const prof = [new T.Vector2(R * 0.9, 0), new T.Vector2(R, L * 0.015), new T.Vector2(R, L * 0.36), ...pts];
    M.mesh(new T.LatheGeometry(prof, 30, -Math.PI / 2, Math.PI), M.toon(COL.steel, { side: T.DoubleSide }), 0, 0, 0, g); M.mesh(new T.LatheGeometry(prof.map(p => new T.Vector2(p.x * 1.006, p.y)), 30, Math.PI / 2, Math.PI), M.toon(0x2c2d36, { side: T.DoubleSide }), 0, 0, 0, g);
    for (const y of [0.14, 0.27, 0.4, 0.53, 0.66]) M.mesh(new T.TorusGeometry(R * 1.004, L * 0.0022, 5, 28, Math.PI), M.no(K.toon(T, 0x9aa1ab)), 0, L * y, 0, g, false).rotation.set(Math.PI / 2, 0, Math.PI * 0);
    const flap = (w, h, y, s) => { const f = M.grp(s * R * 0.97, L * y, 0, g); const sh = new T.Shape(); sh.moveTo(0, 0); sh.lineTo(w * s, h * 0.12); sh.lineTo(w * s, h * 0.7); sh.lineTo(0, h); const m = M.mesh(new T.ExtrudeGeometry(sh, { depth: L * 0.012, bevelEnabled: false }), 0x3a3b45, 0, 0, -L * 0.006, f); return f; };
    g.userData.flaps = [flap(L * 0.085, L * 0.2, 0.02, 1), flap(L * 0.085, L * 0.2, 0.02, -1), flap(L * 0.055, L * 0.12, 0.74, 1), flap(L * 0.055, L * 0.12, 0.74, -1)];
    const win = M.no(new T.MeshBasicMaterial({ color: o.lit === false ? 0x5b6b80 : 0xffe9a8 })); for (let r = 0; r < 2; r++) for (let i = -2; i <= 2; i++) { const a = Math.PI + i * 0.26; const rr = R * 1.01; M.mesh(new T.CircleGeometry(L * 0.0085, 10), win, Math.sin(a) * rr, L * (0.7 - r * 0.05), Math.cos(a) * rr, g, false).rotation.y = a; }
    for (let i = 0; i < 3; i++) { const a = i * 2.094; M.cyl(R * 0.12, R * 0.24, L * 0.035, 0x4a4b55, Math.cos(a) * R * 0.42, -L * 0.012, Math.sin(a) * R * 0.42, g, 14); }
    const fl = M.grp(0, -L * 0.03, 0, g); const f1 = M.mesh(new T.ConeGeometry(R * 0.62, L * 0.5, 18, 1, true), M.add(0xff8a3a, 0.75, { side: T.DoubleSide }), 0, -L * 0.25, 0, fl, false); f1.rotation.x = Math.PI; const f2 = M.mesh(new T.ConeGeometry(R * 0.36, L * 0.34, 16, 1, true), M.add(0xbfe8ff, 0.95, { side: T.DoubleSide }), 0, -L * 0.17, 0, fl, false); f2.rotation.x = Math.PI; const hl = M.halo(R * 2.6, 0xffb066, 0, -L * 0.04, 0, fl, 0.7); fl.visible = false;
    const legs = M.grp(0, 0, 0, g); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3 + 0.5; const q = M.box(L * 0.012, L * 0.07, L * 0.012, 0x55565f, Math.cos(a) * R * 0.9, -L * 0.03, Math.sin(a) * R * 0.9, legs); q.rotation.set(Math.sin(a) * -0.35, 0, Math.cos(a) * 0.35); M.cyl(L * 0.016, L * 0.02, L * 0.008, 0x55565f, Math.cos(a) * R * 1.05, -L * 0.062, Math.sin(a) * R * 1.05, legs, 10); } legs.visible = !!o.legs;
    g.userData.fire = (t, k = 1) => { fl.visible = k > 0.01; const f = 1 + 0.1 * Math.sin(t * 47) + 0.07 * Math.sin(t * 71); fl.scale.set(k * (0.9 + 0.1 * f), k * f, k * (0.9 + 0.1 * f)); }; g.userData.legs = legs; g.userData.R = R; return g;
  };
  // ---------- módulo habitable (cilindro acostado), largo L, radio R
  M.module = (L = 7, R = 1.7, x = 0, z = 0, ry = 0, o = {}) => {
    const g = M.grp(x, 0, z, o.par || scene); g.rotation.y = ry; const c = M.grp(0, R * 0.82, 0, g);
    const body = M.cyl(R, R, L, COL.white, 0, 0, 0, c, 26); body.rotation.z = Math.PI / 2; for (const s of [-1, 1]) { const e = M.mesh(new T.SphereGeometry(R, 22, 12, 0, 6.29, 0, Math.PI / 2), 0xdfe3e6, s * L / 2, 0, 0, c); e.rotation.z = -s * Math.PI / 2; e.scale.y = 0.42; }
    for (const u of [-0.42, 0, 0.42]) { const q = M.tor(R * 1.015, 0.07, o.accent || COL.ice, u * L, 0, 0, c); q.rotation.y = Math.PI / 2; }
    const win = M.no(new T.MeshBasicMaterial({ color: 0xffe2a0 })); for (const s of [1, -1]) for (const u of [-0.28, -0.14, 0.14, 0.28]) { const a = 0.35; const w = M.mesh(new T.CircleGeometry(0.24, 16), win, u * L, Math.sin(a) * R * 1.01, s * Math.cos(a) * R * 1.012, c, false); w.rotation.set(s > 0 ? -a : a, s > 0 ? 0 : Math.PI, 0); const rr = M.tor(0.26, 0.045, 0x8d949c, u * L, Math.sin(a) * R * 1.01, s * Math.cos(a) * R * 1.012, c, false); rr.rotation.copy(w.rotation); }
    for (const s of [-0.35, 0.35]) M.box(0.35, 0.5, R * 1.7, 0x7c838c, s * L, 0.2, 0, g); return g;
  };
  // montículo de regolito que tapa un módulo. k 0..1
  M.mound = (L, R, x, z, ry, par = scene) => { const g = M.grp(x, 0, z, par); g.rotation.y = ry; const geo = new T.SphereGeometry(1, 26, 12, 0, 6.29, 0, Math.PI / 2); const p = geo.attributes.position, r = rng(9); for (let i = 0; i < p.count; i++) { const f = 1 + (Math.sin(p.getX(i) * 9) * Math.sin(p.getZ(i) * 8 + 1)) * 0.035; p.setXYZ(i, p.getX(i) * f, p.getY(i) * f, p.getZ(i) * f); } geo.computeVertexNormals(); const m = M.mesh(geo, 0xb4552f, 0, 0, 0, g); m.scale.set(L * 0.66, R * 2.05, R * 1.75); g.userData.set = k => { m.visible = k > 0.01; m.scale.y = R * 2.05 * Math.max(0.01, k); }; return g; };
  M.airlock = (x, z, ry = 0, par = scene) => { const g = M.grp(x, 0, z, par); g.rotation.y = ry; M.box(2.2, 2.6, 1.8, COL.white, 0, 1.3, 0, g); M.box(2.34, 0.16, 1.94, COL.ice, 0, 2.62, 0, g); const d = M.box(1.15, 2.0, 0.12, 0x5a626c, 0, 1.05, 0.93, g); M.box(0.6, 0.35, 0.06, M.no(new T.MeshBasicMaterial({ color: 0xffe2a0 })), 0, 0.45, 0.07, d, false); M.box(1.1, 1.95, 0.04, M.no(new T.MeshBasicMaterial({ color: 0x2a2024 })), 0, 1.05, 0.895, g, false); const l = M.sph(0.09, M.no(new T.MeshBasicMaterial({ color: 0xc9f26b })), 0.85, 2.2, 0.95, g, 10, false); g.userData.door = d; g.userData.lamp = l; M.box(1.5, 0.12, 1.2, 0x7c838c, 0, 0.06, 1.5, g); return g; };
  // paneles solares: fila de n
  M.panels = (n, x, z, ry = 0, par = scene) => { const g = M.grp(x, 0, z, par); g.rotation.y = ry; const tx = M.tex(128, 128, (c, w, h) => { c.fillStyle = '#24407e'; c.fillRect(0, 0, w, h); c.strokeStyle = '#8fb4ee'; c.lineWidth = 3; for (let i = 0; i <= 4; i++) { c.beginPath(); c.moveTo(i * 32, 0); c.lineTo(i * 32, h); c.moveTo(0, i * 32); c.lineTo(w, i * 32); c.stroke(); } }); const pm = M.toon(0xffffff, { map: tx }); const dm = M.no(K.toon(T, 0xc07048, { transparent: true, opacity: 0 })); g.userData.dustMat = dm;
    for (let i = 0; i < n; i++) { const q = M.grp((i - (n - 1) / 2) * 2.5, 0, 0, g); M.cyl(0.06, 0.08, 1.1, 0x7c838c, 0, 0.55, 0, q, 8); const t = M.grp(0, 1.15, 0, q); t.rotation.x = 0.5; M.box(2.25, 0.08, 1.5, [0xd7dbe0, 0xd7dbe0, 0xd7dbe0, 0xd7dbe0, 0xd7dbe0, 0xd7dbe0].length ? 0xd7dbe0 : 0, 0, 0, 0, t); const f = M.mesh(new T.PlaneGeometry(2.1, 1.36), pm, 0, 0.05, 0, t, false); f.rotation.x = -Math.PI / 2; const f2 = M.mesh(new T.PlaneGeometry(2.12, 1.38), dm, 0, 0.06, 0, t, false); f2.rotation.x = -Math.PI / 2; } return g; };
  M.antenna = (x, z, s = 1, par = scene) => { const g = M.grp(x, 0, z, par); g.scale.setScalar(s); M.cyl(0.09, 0.16, 3, 0x8d949c, 0, 1.5, 0, g, 8); const d = M.grp(0, 3.1, 0, g); d.rotation.x = 0.8; const b = M.mesh(new T.SphereGeometry(1.1, 22, 10, 0, 6.29, 0, 1.05), M.toon(COL.white, { side: T.DoubleSide }), 0, -0.45, 0, d); b.rotation.x = Math.PI; b.position.y = 0.75; M.cyl(0.03, 0.03, 1, 0x8d949c, 0, 0.6, 0, d, 6); M.sph(0.1, COL.red, 0, 1.1, 0, d, 10); g.userData.dish = d; return g; };
  M.reactor = (x, z, s = 1, par = scene) => { const g = M.grp(x, 0, z, par); g.scale.setScalar(s); M.cyl(1.0, 1.2, 0.5, 0x7c838c, 0, 0.25, 0, g); M.cyl(0.62, 0.72, 2.0, COL.white, 0, 1.4, 0, g); const gl = M.mesh(new T.CylinderGeometry(0.66, 0.66, 0.34, 24), M.no(new T.MeshBasicMaterial({ color: 0x8dfcff })), 0, 1.2, 0, g, false); M.cyl(0.3, 0.5, 0.6, 0x5a626c, 0, 2.7, 0, g); M.cyl(0.12, 0.12, 1.2, 0x8d949c, 0, 3.4, 0, g, 10); const um = M.grp(0, 3.9, 0, g); const L = []; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; const q = M.box(0.62, 0.05, 2.1, i % 2 ? 0xdfe3e6 : 0xf3f1ec, 0, 0, 0, um); q.rotation.y = a; q.position.set(Math.sin(a) * 1.35, 0.12, Math.cos(a) * 1.35); q.rotation.order = 'YXZ'; q.rotation.x = 0.12; } const sg = M.mesh(new T.CircleGeometry(0.28, 20), M.no(new T.MeshBasicMaterial({ map: M.tex(128, 128, c => { c.fillStyle = '#ffd23d'; c.fillRect(0, 0, 128, 128); c.fillStyle = '#222'; for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(64, 64); c.arc(64, 64, 52, i * 2.094 - 0.52, i * 2.094 + 0.52); c.fill(); } c.fillStyle = '#ffd23d'; c.beginPath(); c.arc(64, 64, 16, 0, 7); c.fill(); c.fillStyle = '#222'; c.beginPath(); c.arc(64, 64, 10, 0, 7); c.fill(); }) })), 0, 1.85, 0.68, g, false); g.userData.core = gl; g.userData.top = um; return g; };
  // ---------- rover: kind 'percy' (robot con mástil) | 'oppy' (con alas solares)
  M.rover = (kind = 'percy', par = scene) => {
    const g = M.grp(0, 0, 0, par), A = { g, wheels: [] }; const bc = kind === 'oppy' ? 0xd9b36a : COL.white; const b = M.grp(0, 0, 0, g); A.b = b;
    M.box(1.5, 0.45, 2.1, bc, 0, 1.0, 0, b); for (const s of [-1, 1]) { const ar = M.box(0.09, 0.09, 2.3, 0x9aa1aa, s * 0.95, 0.72, 0, g); for (const z of [-1.1, 0, 1.1]) { const w = M.grp(s * 1.08, 0.33, z, g); const c = M.cyl(0.33, 0.33, 0.28, 0x3c3e48, 0, 0, 0, w, 16); c.rotation.z = Math.PI / 2; const hb = M.cyl(0.13, 0.13, 0.3, 0xc3c9d1, 0, 0, 0, w, 8); hb.rotation.z = Math.PI / 2; for (let i = 0; i < 6; i++) { const a = i * 1.047; M.box(0.3, 0.05, 0.06, 0x8c9099, 0, Math.sin(a) * 0.33, Math.cos(a) * 0.33, w, false).rotation.x = -a; } A.wheels.push(w); M.box(0.07, 0.42, 0.07, 0x9aa1aa, s * 0.95, 0.53, z, g); } }
    const ms = M.grp(0.4, 1.2, 0.75, b); M.cyl(0.07, 0.09, 1.0, 0xd5dade, 0, 0.5, 0, ms, 10); const h = M.grp(0, 1.12, 0, ms); A.head = h; M.box(0.62, 0.3, 0.32, bc, 0, 0, 0, h); A.eyes = []; for (const s of [-1, 1]) { const e = M.cyl(0.1, 0.1, 0.06, 0x23242c, s * 0.16, 0.02, 0.17, h, 16); e.rotation.x = Math.PI / 2; const p = M.sph(0.04, M.no(new T.MeshBasicMaterial({ color: 0x9fe3ff })), s * 0.16, 0.04, 0.2, h, 8, false); A.eyes.push(p); }
    if (kind === 'percy') { const rt = M.grp(0, 1.15, -1.25, b); rt.rotation.x = 0.7; M.cyl(0.3, 0.3, 0.8, 0x4a4b55, 0, 0, 0, rt, 12); for (let i = 0; i < 8; i++) M.box(0.04, 0.8, 0.16, 0x6a6c77, Math.cos(i * 0.785) * 0.36, 0, Math.sin(i * 0.785) * 0.36, rt, false).rotation.y = -i * 0.785 + 1.57; const arm = M.grp(-0.5, 1.05, 1.1, b); M.box(0.1, 0.1, 0.9, 0xc3c9d1, 0, 0.1, 0.4, arm).rotation.x = -0.3; M.box(0.1, 0.1, 0.7, 0xc3c9d1, 0, -0.02, 1.05, arm).rotation.x = 0.75; M.cyl(0.17, 0.17, 0.4, 0x8c9099, 0, -0.32, 1.35, arm, 12); A.box = M.box(0.5, 0.2, 0.5, COL.gold, -0.35, 1.3, 0.15, b); }
    else { const tx = M.tex(128, 128, (c, w, h) => { c.fillStyle = '#27365f'; c.fillRect(0, 0, w, h); c.strokeStyle = '#8fa8d8'; c.lineWidth = 2; for (let i = 0; i <= 8; i++) { c.beginPath(); c.moveTo(i * 16, 0); c.lineTo(i * 16, h); c.moveTo(0, i * 16); c.lineTo(w, i * 16); c.stroke(); } }); const pm = M.toon(0xffffff, { map: tx }); A.dust = M.no(K.toon(T, 0xb9683f, { transparent: true, opacity: 0 })); const wing = (w, d, x, z, ry) => { const q = M.grp(x, 1.27, z, b); q.rotation.y = ry; M.box(w, 0.06, d, 0xe2d2a8, 0, 0, 0, q); const f = M.mesh(new T.PlaneGeometry(w * 0.94, d * 0.92), pm, 0, 0.035, 0, q, false); f.rotation.x = -1.5708; const e = M.mesh(new T.PlaneGeometry(w * 0.96, d * 0.94), A.dust, 0, 0.045, 0, q, false); e.rotation.x = -1.5708; }; wing(1.5, 1.4, 0, -0.2, 0); wing(1.35, 1.3, -1.45, -0.2, 0); wing(1.35, 1.3, 1.45, -0.2, 0); wing(1.2, 1.0, 0, -1.45, 0); }
    A.roll = d => { for (const w of A.wheels) w.rotation.x = d / 0.33; }; return A;
  };
  M.heli = (par = scene) => { const g = M.grp(0, 0, 0, par), A = { g }; M.box(0.4, 0.34, 0.4, 0xd9b36a, 0, 0.85, 0, g); M.cyl(0.04, 0.04, 0.7, 0x8c9099, 0, 1.3, 0, g, 8); A.r = [M.grp(0, 1.25, 0, g), M.grp(0, 1.45, 0, g)]; for (const r of A.r) { M.box(2.6, 0.025, 0.17, 0x3a3b45, 0, 0, 0, r); } M.box(0.5, 0.04, 0.3, 0x27365f, 0, 1.68, 0, g); for (let i = 0; i < 4; i++) { const a = i * 1.571 + 0.785; const l = M.cyl(0.02, 0.02, 0.9, 0x8c9099, Math.cos(a) * 0.38, 0.45, Math.sin(a) * 0.38, g, 6); l.rotation.set(Math.sin(a) * -0.45, 0, Math.cos(a) * 0.45); } A.spin = t => { A.r[0].rotation.y = t * 31; A.r[1].rotation.y = -t * 31; }; return A; };
  return M;
}
