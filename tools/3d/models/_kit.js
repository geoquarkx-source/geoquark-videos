// Kit para escenas 3D estilo "dibujo animado" (sombreado por tonos + contorno), sin descargar nada.
export function toon(T, color, opts = {}) {
  const g = new Uint8Array([90, 160, 225, 255]); const gm = new T.DataTexture(g, 4, 1, T.RedFormat); gm.needsUpdate = true;
  gm.minFilter = gm.magFilter = T.NearestFilter;
  return new T.MeshToonMaterial({ color, gradientMap: gm, ...opts });
}
export function lights(T, scene, { sun = [6, 12, 8], intensity = 2.4, sky = 0xbfe3ff, ground = 0xd9c7a8 } = {}) {
  scene.add(new T.HemisphereLight(sky, ground, 1.3));
  const d = new T.DirectionalLight(0xfff4e0, intensity); d.position.set(...sun); d.castShadow = true;
  d.shadow.mapSize.set(1024, 1024); const s = d.shadow.camera; s.left = s.bottom = -14; s.right = s.top = 14; s.far = 60;
  d.shadow.bias = -0.0008; scene.add(d); return d;
}
export function sky(T, scene, top = 0x6fb6ff, bottom = 0xdff1ff) {
  const c = document.createElement('canvas'); c.width = 4; c.height = 256; const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, '#' + top.toString(16).padStart(6, '0')); g.addColorStop(1, '#' + bottom.toString(16).padStart(6, '0'));
  x.fillStyle = g; x.fillRect(0, 0, 4, 256); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; scene.background = t;
}
function rnd(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
export function tree(T, x, z, s = 1, seed = 1) {
  const g = new T.Group(); const r = rnd(seed);
  const trunk = new T.Mesh(new T.CylinderGeometry(0.12 * s, 0.16 * s, 1.4 * s, 8), toon(T, 0x8a5a33)); trunk.position.y = 0.7 * s; g.add(trunk);
  const leaf = toon(T, [0x5fb548, 0x6cc24f, 0x52a63f][Math.floor(r() * 3)]);
  for (let i = 0; i < 4; i++) { const b = new T.Mesh(new T.IcosahedronGeometry((0.6 + r() * 0.35) * s, 1), leaf); b.position.set((r() - .5) * .8 * s, (1.7 + r() * .6) * s, (r() - .5) * .8 * s); b.castShadow = true; g.add(b); }
  g.position.set(x, 0, z); trunk.castShadow = true; return g;
}
// Mundo: "parking" (patio con líneas amarillas, pasto, árboles), "desert" (arena y dunas), "ocean" (mar), "base" (hangar/pista)
export function world(T, scene, kind = 'parking', { size = 80, seed = 3 } = {}) {
  const r = rnd(seed); const grp = new T.Group(); scene.add(grp);
  const pal = { parking: [0xd8d2c6, 0x8fcf6a], desert: [0xe3c48c, 0xd9b574], ocean: [0x2f7fc4, 0x2a6fb0], base: [0x9aa1a8, 0x8fcf6a] }[kind] || [0xd8d2c6, 0x8fcf6a];
  const ground = new T.Mesh(new T.PlaneGeometry(size, size), toon(T, pal[0])); ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; grp.add(ground);
  if (kind === 'parking' || kind === 'base') {
    const lineM = new T.MeshBasicMaterial({ color: 0xf2c230 });
    for (let i = -3; i <= 3; i++) { const l = new T.Mesh(new T.PlaneGeometry(0.12, 14), lineM); l.rotation.x = -Math.PI / 2; l.position.set(i * 3.2, 0.01, -1); grp.add(l); }
    const grass = new T.Mesh(new T.PlaneGeometry(size, size / 2), toon(T, pal[1])); grass.rotation.x = -Math.PI / 2; grass.position.set(0, 0.005, -12 - size / 4); grp.add(grass);
    for (let i = 0; i < 14; i++) grp.add(tree(T, -26 + i * 4 + (r() - .5) * 1.5, -13 - r() * 3, 1.3 + r() * .5, seed + i));
    for (let i = 0; i < 26; i++) { const b = new T.Mesh(new T.IcosahedronGeometry(0.45, 1), toon(T, 0x63b84b)); b.position.set(-26 + i * 2, 0.35, -10.5); b.castShadow = true; grp.add(b); }
  }
  if (kind === 'desert') for (let i = 0; i < 12; i++) { const d = new T.Mesh(new T.SphereGeometry(3 + r() * 4, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), toon(T, pal[1])); d.scale.y = 0.35; d.position.set(-30 + r() * 60, 0, -14 - r() * 20); grp.add(d); }
  return grp;
}
// Cámara que orbita alrededor de un punto: orbit(cam, t, {target, radius, height, angle0, speed})
export function orbit(T, cam, t, { target = [0, 1, 0], radius = 7, height = 3, angle0 = 0.6, speed = 0.15 } = {}) {
  const a = angle0 + t * speed; cam.position.set(target[0] + Math.sin(a) * radius, height, target[2] + Math.cos(a) * radius); cam.lookAt(...target);
}
export function ease(u) { u = Math.min(1, Math.max(0, u)); return u * u * (3 - 2 * u); }
export { reveal } from './_util.js';
