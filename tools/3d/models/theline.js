// The Line (NEOM): dos muros espejados paralelos que cruzan el desierto, con el interior en capas, tren subterráneo,
// dunas, montañas y el Mar Rojo. 1 unidad = 100 m (alto 5 = 500 m, ancho 2 = 200 m).
// params: {shot: 'fly'|'orbit'|'cut'|'top'|'build'|'shrink'|'sunset'|'abandon', len, sun, bg (true = cielo de fondo), t0}
import { noiseTex } from './_util.js';

function skyTex(T, top, mid, low, sand) {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 0, 512);
  g.addColorStop(0, top); g.addColorStop(0.42, mid); g.addColorStop(0.5, low); g.addColorStop(0.52, sand); g.addColorStop(1, '#3a2a1c');
  x.fillStyle = g; x.fillRect(0, 0, 1024, 512);
  // sol difuso
  const s = x.createRadialGradient(700, 230, 0, 700, 230, 160); s.addColorStop(0, 'rgba(255,236,190,0.95)'); s.addColorStop(1, 'rgba(255,200,120,0)');
  x.fillStyle = s; x.fillRect(0, 0, 1024, 512);
  const t = new T.CanvasTexture(c); t.mapping = T.EquirectangularReflectionMapping; t.colorSpace = T.SRGBColorSpace; return t;
}
function windowsTex(T, seed, lit = 0.28) {
  const c = document.createElement('canvas'); c.width = 256; c.height = 512; const x = c.getContext('2d');
  x.fillStyle = '#10151d'; x.fillRect(0, 0, 256, 512);
  let s = seed; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let j = 0; j < 64; j++) for (let i = 0; i < 16; i++) {
    const on = r() < lit; x.fillStyle = on ? (r() < 0.5 ? '#ffd9a0' : '#bfe8ff') : '#1c2430';
    x.fillRect(i * 16 + 2, j * 8 + 1, 12, 5);
  }
  const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; t.colorSpace = T.SRGBColorSpace; return t;
}

export async function build(T, scene, cam, p) {
  const { Reflector } = await import('three/addons/objects/Reflector.js');
  const shot = p.shot || 'fly';
  const R = window.R; R.shadowMap.enabled = false;
  const dusk = shot === 'sunset' || shot === 'abandon';
  const sky = dusk ? skyTex(T, '#1a1640', '#c8566a', '#ffb070', '#c98a52') : skyTex(T, '#2c64b8', '#8fc0ea', '#f3d9b0', '#d9a36a');
  const pm = new T.PMREMGenerator(R); scene.environment = pm.fromEquirectangular(sky).texture;
  if (p.bg !== false) scene.background = sky;
  scene.fog = new T.Fog(dusk ? 0xd9886a : 0xe9cfa6, 220, dusk ? 1600 : 2600);
  // luces
  scene.children.filter(o => o.isLight).forEach(o => o.intensity *= 0.35);
  const sun = new T.DirectionalLight(dusk ? 0xffa060 : 0xfff0d6, dusk ? 2.4 : 3.2); sun.position.set(300, dusk ? 40 : 120, 260); scene.add(sun);
  scene.add(new T.HemisphereLight(0x9cc8ff, 0xb07840, 0.9));

  const g = new T.Group(); scene.add(g);
  // ---- desierto con dunas
  const W = 2600, D = 1400, terr = new T.PlaneGeometry(W, D, 260, 140); terr.rotateX(-Math.PI / 2);
  const pos = terr.attributes.position;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), z = pos.getZ(i);
    let h = 2.6 * Math.sin(x * 0.045 + z * 0.02) * Math.sin(z * 0.06 - x * 0.01) + 0.8 * Math.sin(x * 0.11 + 1.3) * Math.cos(z * 0.09);
    h *= Math.min(1, Math.abs(z) / 14); // corredor plano donde va la ciudad
    const far = Math.max(0, x - 700) * 0.06; h += far * (0.6 + 0.4 * Math.sin(z * 0.03)) ; // hacia las montañas
    if (x < -700) h = Math.min(h, -0.2 - (-700 - x) * 0.05);
    pos.setY(i, h - 0.2);
  }
  terr.computeVertexNormals();
  const sandBump = noiseTex(T, 256, 0.7, 4); sandBump.repeat.set(80, 40);
  const sand = new T.MeshStandardMaterial({ color: dusk ? 0xc78a5a : 0xd8a86e, roughness: 0.95, metalness: 0, bumpMap: sandBump, bumpScale: 0.6 });
  const ground = new T.Mesh(terr, sand); g.add(ground);
  // montañas del Hejaz al fondo (tierra adentro, +x)
  const rock = new T.MeshStandardMaterial({ color: dusk ? 0x7a4636 : 0x9a6a4a, roughness: 1, flatShading: true });
  let s = 9; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 46; i++) {
    const m = new T.Mesh(new T.ConeGeometry(30 + rnd() * 60, 30 + rnd() * 70, 5 + (i % 3)), rock);
    m.position.set(900 + rnd() * 400, 10, -500 + rnd() * 1000); m.rotation.y = rnd() * 3; g.add(m);
  }
  // Mar Rojo (hacia -x)
  const seaM = new T.MeshStandardMaterial({ color: dusk ? 0x1d4d6a : 0x168fa8, roughness: 0.35, metalness: 0.1 });
  const sea = new T.Mesh(new T.PlaneGeometry(1200, D), seaM); sea.rotation.x = -Math.PI / 2; sea.scale.x = 0.75; sea.position.set(-1150, 0.05, 0); g.add(sea);
  const seaEdge = -W / 2 + 900 - 300; // x donde empieza el mar ≈ -700

  // ---- la ciudad: dos muros espejados desde la costa hacia el interior
  const L = p.len ?? 1700, x0 = -690; // largo en unidades
  const mirror = new T.MeshStandardMaterial({ color: 0xffffff, metalness: 1.0, roughness: 0.04, envMapIntensity: 1.25 });
  const inner = new T.MeshStandardMaterial({ map: windowsTex(T, 3), emissiveMap: windowsTex(T, 3), emissive: 0xffe2b0, emissiveIntensity: dusk ? 1.0 : 0.35, roughness: 0.6 });
  inner.map.repeat.set(L / 3, 1); inner.emissiveMap.repeat.set(L / 3, 1);
  const city = new T.Group(); g.add(city);
  const walls = [];
  for (const zs of [-1, 1]) {
    // muro: caja delgada; las caras exteriores son espejo, la interior con ventanas
    const geo = new T.BoxGeometry(1, 5, 0.25);
    const endM = new T.MeshStandardMaterial({ color: 0x1b2633, metalness: 0.8, roughness: 0.15, emissive: 0x0a1018 });
    const mats = [endM, endM, mirror, mirror, zs < 0 ? inner : mirror, zs < 0 ? mirror : inner];
    const w = new T.Mesh(geo, mats); w.position.set(x0 + L / 2, 2.5, zs * 0.9); w.scale.x = L; city.add(w); walls.push(w);
  }
  // reflejo real en las caras exteriores (espejo plano)
  const refl = [];
  if (p.reflect !== false && shot !== 'abandon') {
    for (const zs of [-1, 1]) {
      const rf = new Reflector(new T.PlaneGeometry(1, 5), { textureWidth: (window._RW || 1280) / 2, textureHeight: (window._RH || 720) / 2, color: 0xa9b8c6, clipBias: 0.003 });
      rf.position.set(x0 + L / 2, 2.5, zs * 1.03); if (zs < 0) rf.rotation.y = Math.PI; rf.scale.x = L; city.add(rf); refl.push(rf);
      // montantes de la fachada (dan escala y textura al espejo)
      const c = document.createElement('canvas'); c.width = 64; c.height = 256; const x = c.getContext('2d');
      x.clearRect(0, 0, 64, 256); x.fillStyle = 'rgba(40,50,65,0.32)'; x.fillRect(0, 0, 2, 256);
      for (let j = 0; j < 16; j++) { x.fillStyle = 'rgba(40,50,65,0.18)'; x.fillRect(0, j * 16, 64, 1); }
      const mt = new T.CanvasTexture(c); mt.wrapS = T.RepeatWrapping; mt.repeat.set(L * 3, 1);
      const mull = new T.Mesh(new T.PlaneGeometry(1, 5), new T.MeshBasicMaterial({ map: mt, transparent: true, depthWrite: false, fog: true }));
      mull.position.set(x0 + L / 2, 2.5, zs * 1.036); if (zs < 0) mull.rotation.y = Math.PI; mull.scale.x = L; city.add(mull); refl.push(mull);
    }
  }
  // sombra falsa del muro sobre la arena (lado contrario al sol)
  const shM = new T.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: dusk ? 0.32 : 0.22, depthWrite: false });
  const shadow = new T.Mesh(new T.PlaneGeometry(1, dusk ? 14 : 6), shM); shadow.rotation.x = -Math.PI / 2; shadow.position.set(x0 + L / 2, 0.02, -1.0 - (dusk ? 7 : 3)); shadow.scale.x = L; city.add(shadow);
  // techo con jardines / paneles
  const roofM = new T.MeshStandardMaterial({ color: 0x2c3a46, metalness: 0.6, roughness: 0.35 });
  const roof = new T.Mesh(new T.BoxGeometry(1, 0.06, 1.8), roofM); roof.position.set(x0 + L / 2, 5.0, 0); roof.scale.x = L; city.add(roof);
  // interior en capas (visible en los cortes): módulos con terrazas verdes y vacíos
  const interior = new T.Group(); city.add(interior);
  const modM = new T.MeshStandardMaterial({ color: 0xe8e2d6, roughness: 0.5, metalness: 0.1, emissive: 0x332211, emissiveIntensity: 0.2 });
  const green = new T.MeshStandardMaterial({ color: 0x3f9a4a, roughness: 0.9 });
  const glass = new T.MeshStandardMaterial({ color: 0x9fd8ff, metalness: 0.2, roughness: 0.05, transparent: true, opacity: 0.55, emissive: 0x335577, emissiveIntensity: 0.4 });
  for (let k = 0; k < 26; k++) {
    const x = -14 + k * 1.1, levels = 7;
    for (let lv = 0; lv < levels; lv++) {
      if (rnd() < 0.28) continue;
      const side = rnd() < 0.5 ? -1 : 1, w = 0.5 + rnd() * 0.5, h = 0.35 + rnd() * 0.3;
      const m = new T.Mesh(new T.BoxGeometry(0.9, h, w), rnd() < 0.25 ? glass : modM); m.position.set(x, 0.4 + lv * 0.64 + h / 2, side * (0.85 - w / 2)); interior.add(m);
      if (rnd() < 0.45) { const t = new T.Mesh(new T.BoxGeometry(0.85, 0.06, w * 0.9), green); t.position.set(x, 0.4 + lv * 0.64 + h + 0.03, m.position.z); interior.add(t);
        const tree = new T.Mesh(new T.SphereGeometry(0.09, 6, 5), green); tree.position.set(x + 0.2, 0.4 + lv * 0.64 + h + 0.12, m.position.z); interior.add(tree); }
    }
    // puentes que cruzan el patio
    if (k % 3 === 0) { const b = new T.Mesh(new T.BoxGeometry(0.15, 0.05, 1.7), modM); b.position.set(x + 0.5, 1 + (k % 5) * 0.7, 0); interior.add(b); }
  }
  // árboles en el piso del patio
  for (let k = 0; k < 60; k++) { const tr = new T.Mesh(new T.SphereGeometry(0.12 + rnd() * 0.08, 6, 5), green); tr.position.set(-14 + rnd() * 28, 0.15, (rnd() - 0.5) * 1.2); interior.add(tr); }
  interior.visible = false;
  // tren subterráneo: tubo + cápsula luminosa
  const tube = new T.Mesh(new T.CylinderGeometry(0.28, 0.28, 1, 20, 1, true), new T.MeshStandardMaterial({ color: 0x7fb7d8, transparent: true, opacity: 0.35, side: T.DoubleSide, metalness: 0.3, roughness: 0.1 }));
  tube.rotation.z = Math.PI / 2; tube.scale.y = L; tube.position.set(x0 + L / 2, -0.9, 0); city.add(tube);
  const train = new T.Mesh(new T.CapsuleGeometry(0.17, 2.2, 6, 14), new T.MeshStandardMaterial({ color: 0xffffff, emissive: 0x66e0ff, emissiveIntensity: 1.6, metalness: 0.5, roughness: 0.2 }));
  train.rotation.z = Math.PI / 2; train.position.set(0, -0.9, 0); city.add(train);
  const ugM = new T.MeshStandardMaterial({ color: 0x5a3c26, roughness: 1, transparent: true, opacity: 0.0 });
  tube.visible = train.visible = false;

  // corte: sacamos un tramo del muro frontal para ver el interior (se arma con dos muros + hueco)
  let cutL = null, cutR = null;
  if (shot === 'cut') {
    walls[1].visible = false; refl.forEach(r => { if (r.position.z > 0) r.visible = false; });
    const gap = [-15, 15];
    for (const [a, b] of [[x0, gap[0]], [gap[1], x0 + L]]) {
      const w = new T.Mesh(new T.BoxGeometry(1, 5, 0.25), [mirror, mirror, mirror, mirror, mirror, inner]);
      w.scale.x = b - a; w.position.set((a + b) / 2, 2.5, 0.9); city.add(w);
    }
    interior.visible = true;
    // cubrimos la parte cortada del suelo con una "sección" de tierra
    const sec = new T.Mesh(new T.BoxGeometry(30, 1.6, 0.05), new T.MeshStandardMaterial({ color: 0x8a5a36, roughness: 1 }));
    sec.position.set(0, -0.8, 0.95); city.add(sec);
  }
  if (shot === 'abandon') {
    // muro a medio hacer: pilotes y una zanja, la ciudad termina de golpe
    walls.forEach(w => { w.visible = false; }); roof.visible = false; shadow.visible = false;
    const conc = new T.MeshStandardMaterial({ color: 0xb9a58c, roughness: 0.9 });
    for (let i = 0; i < 70; i++) {
      for (const zs of [-1, 1]) {
        const h = 0.6 + ((i * 37) % 11) / 11 * (i < 25 ? 3.5 : 0.8);
        const pile = new T.Mesh(new T.CylinderGeometry(0.08, 0.08, h, 8), conc); pile.position.set(-40 + i * 1.2, h / 2 - 0.3, zs * 0.9); city.add(pile);
      }
    }
    const trench = new T.Mesh(new T.BoxGeometry(400, 0.4, 2.6), new T.MeshStandardMaterial({ color: 0x6b4a30, roughness: 1 })); trench.position.set(150, -0.05, 0); city.add(trench);
    // grúas quietas
    const crM = new T.MeshStandardMaterial({ color: 0xf2b134, metalness: 0.4, roughness: 0.5 });
    for (let i = 0; i < 5; i++) {
      const cg = new T.Group(); const mast = new T.Mesh(new T.BoxGeometry(0.12, 6, 0.12), crM); mast.position.y = 3; cg.add(mast);
      const jib = new T.Mesh(new T.BoxGeometry(4, 0.1, 0.1), crM); jib.position.set(1.2, 6, 0); cg.add(jib);
      cg.position.set(-30 + i * 14, -0.3, (i % 2 ? 2.4 : -2.4)); cg.rotation.y = i * 0.9; city.add(cg);
    }
  }

  const st = { x: 0 };
  const grow = p.grow; // [t0, t1] el muro se estira desde la costa
  const shrink = p.shrink; // [t0, t1, lenFinal]
  function setLen(len) {
    for (const w of [...walls, ...refl, shadow]) { w.scale.x = len; w.position.x = x0 + len / 2; }
    roof.scale.x = len; roof.position.x = x0 + len / 2;
  }
  return { seek(t) {
    const e = x => x * x * (3 - 2 * x), cl = x => Math.max(0, Math.min(1, x));
    if (grow) setLen(Math.max(0.5, L * e(cl((t - grow[0]) / (grow[1] - grow[0])))));
    if (shrink) setLen(L + (shrink[2] - L) * e(cl((t - shrink[0]) / (shrink[1] - shrink[0]))));
    if (shot === 'build') { const k = e(cl(t / 5)); [...walls, ...refl].forEach(w => { w.scale.y = Math.max(0.02, k); w.position.y = 2.5 * k; }); roof.position.y = 5 * k; roof.visible = k > 0.95; shadow.scale.y = Math.max(0.02, k); }
    train.position.x = ((t * 9) % 60) - 30;
    if (shot === 'fly') { // vuelo bajo junto al muro, hacia el interior
      const x = -705 + t * 6; cam.position.set(x, 2.0 + Math.sin(t * 0.3) * 0.4 + t * 0.05, 5.2 - t * 0.05); cam.lookAt(x + 30, 2.6, -0.5);
    } else if (shot === 'orbit') {
      const a = 0.5 + t * 0.07, r = 34; cam.position.set(-690 - Math.cos(a) * r, 5 + t * 0.35, Math.sin(a) * r); cam.lookAt(-675, 2.4, 0);
    } else if (shot === 'top') { // altura: la línea recta hasta el horizonte
      cam.position.set(-760 + t * 4, 60 + t * 9, 55 + t * 2); cam.lookAt(-560 + t * 12, 0, 0);
    } else if (shot === 'cut') {
      const u = t; cam.position.set(-8 + u * 0.9, 2.6 + Math.sin(u * 0.4) * 0.3, 9.5 - u * 0.12); cam.lookAt(-2 + u * 0.9, 1.9, 0);
    } else if (shot === 'build') {
      cam.position.set(-712 + t * 1.4, 3.5 + t * 0.35, 24 - t * 0.6); cam.lookAt(-677, 2.2, 0);
    } else if (shot === 'shrink') {
      cam.position.set(-790 - t * 1.5, 45 + t * 1.2, 55); cam.lookAt(-620 - t * 3, 0, 0);
    } else if (shot === 'sunset') {
      const x = -700 + t * 2.5; cam.position.set(x, 1.2, -18 + t * 0.2); cam.lookAt(x + 30, 3.5, 0.5);
    } else if (shot === 'abandon') {
      const a = 0.4 + t * 0.06; cam.position.set(-20 + Math.cos(a) * 30, 9 - t * 0.15, Math.sin(a) * 30); cam.lookAt(-10 + t * 0.6, 0.5, 0);
    }
  } };
}
