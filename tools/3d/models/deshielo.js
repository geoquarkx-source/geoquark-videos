// Deshielo: ciudad costera de juguete al atardecer donde el mar sube (regla de nivel, torre de 20 pisos, barquito que flota)
// + un vaso con cubitos de hielo que se derriten SIN que suba el agua (lejos, en x=80).
// params (segundos): rise: [[t0, t1, y0, y1], ...] nivel del mar (1 unidad = 10 m; 0 = nivel actual);
//   melt: [a, b] cubitos que se derriten; cam: [[t, px,py,pz, tx,ty,tz, 'cut'?], ...]
export function build(T, scene, cam, p, K) {
  const P = Object.assign({ rise: [[0.3, 6, 0, 6.5]], melt: [30, 36], cam: null, sky: [0x2b2a6e, 0xff9f7a] }, p);
  K.sky(T, scene, P.sky[0], P.sky[1]);
  K.lights(T, scene, { sun: [-10, 9, 12], intensity: 2.5, sky: 0xffd9c4, ground: 0x6c5aa0 });
  cam.fov = 58; cam.updateProjectionMatrix();
  const toon = (c, o) => K.toon(T, c, o);
  function rnd(seed) { let s = seed; return () => (s = (s * 16807) % 2147483647) / 2147483647; }
  // textura de ventanas
  function winTex(floors, cols, base, seed) {
    const c = document.createElement('canvas'); c.width = 64 * cols; c.height = 48 * floors; const x = c.getContext('2d'); const r = rnd(seed);
    x.fillStyle = base; x.fillRect(0, 0, c.width, c.height);
    for (let f = 0; f < floors; f++) for (let k = 0; k < cols; k++) {
      x.fillStyle = r() < 0.45 ? '#ffd27a' : '#3b4a78'; x.fillRect(k * 64 + 12, f * 48 + 10, 40, 26);
    }
    x.fillStyle = 'rgba(0,0,0,0.18)'; for (let f = 0; f <= floors; f++) x.fillRect(0, f * 48 - 2, c.width, 4);
    const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t;
  }
  const FL = 0.3;
  function building(x, z, w, d, floors, color, seed, roof = 0x5b4f7a) {
    const g = new T.Group(); const h = floors * FL;
    const tex = winTex(floors, Math.max(2, Math.round(w / 0.45)), color, seed);
    const side = new T.MeshToonMaterial({ map: tex, gradientMap: toon(0xffffff).gradientMap });
    const b = new T.Mesh(new T.BoxGeometry(w, h, d), side); b.position.y = 0.2 + h / 2; b.castShadow = b.receiveShadow = true; g.add(b);
    const r = new T.Mesh(new T.BoxGeometry(w + 0.08, 0.12, d + 0.08), toon(roof)); r.position.y = 0.2 + h + 0.06; g.add(r);
    g.position.set(x, 0, z); scene.add(g); return { g, h };
  }
  // --- tierra (plataforma de la ciudad) y mar
  const land = new T.Mesh(new T.BoxGeometry(40, 2.2, 22), toon(0x7fbf6a)); land.position.set(0, -0.9, -9); land.receiveShadow = true; scene.add(land);
  const road = new T.Mesh(new T.PlaneGeometry(40, 1.2), toon(0x4a4a5a)); road.rotation.x = -Math.PI / 2; road.position.set(0, 0.215, 0.6); scene.add(road);
  const road2 = new T.Mesh(new T.PlaneGeometry(1.2, 22), toon(0x4a4a5a)); road2.rotation.x = -Math.PI / 2; road2.position.set(-2.2, 0.214, -9); scene.add(road2);
  for (let i = -18; i < 18; i += 1.4) { const l = new T.Mesh(new T.PlaneGeometry(0.6, 0.08), new T.MeshBasicMaterial({ color: 0xffe08a })); l.rotation.x = -Math.PI / 2; l.position.set(i, 0.22, 0.6); scene.add(l); }
  const quay = new T.Mesh(new T.BoxGeometry(40, 0.5, 0.6), toon(0xd8cfc0)); quay.position.set(0, -0.03, 1.75); scene.add(quay);
  const dock = new T.Mesh(new T.BoxGeometry(0.8, 0.12, 3), toon(0x9a6b45)); dock.position.set(-5.5, 0.12, 3.4); scene.add(dock);
  for (const zz of [2.4, 3.4, 4.6]) for (const xx of [-5.85, -5.15]) { const pl = new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 1.2, 6), toon(0x6b4a2e)); pl.position.set(xx, -0.4, zz); scene.add(pl); }
  // edificios (la torre de 20 pisos en el centro)
  const tower = building(0.6, -1.6, 1.7, 1.7, 20, '#f3e6d0', 11, 0xff6b5b);
  const ant = new T.Mesh(new T.CylinderGeometry(0.04, 0.06, 0.9, 6), toon(0xdddddd)); ant.position.set(0.6, 0.2 + 6 + 0.55, -1.6); scene.add(ant);
  const tip = new T.Mesh(new T.SphereGeometry(0.09, 8, 6), new T.MeshBasicMaterial({ color: 0xff4040 })); tip.position.set(0.6, 0.2 + 6 + 1.02, -1.6); scene.add(tip);
  const cols = ['#ffb4a2', '#b8c0ff', '#9ad1d4', '#ffe0a3', '#e5989b', '#cdb4db'];
  const bl = [[-4.2, -1.8, 1.6, 1.4, 9], [-6.4, -2.2, 1.4, 1.6, 5], [-8.6, -1.6, 1.8, 1.4, 12], [3.4, -1.8, 1.6, 1.6, 7], [5.6, -2.4, 1.4, 1.4, 14],
    [7.8, -1.7, 1.6, 1.3, 4], [-3.2, -5.2, 1.8, 1.6, 16], [2.4, -5.6, 1.6, 1.6, 11], [-0.6, -8.5, 2.0, 1.8, 18], [5.0, -7.0, 1.6, 1.6, 8],
    [-7.0, -6.5, 1.6, 1.6, 10], [9.6, -4.5, 1.6, 1.6, 13], [-10.4, -4.0, 1.6, 1.6, 6], [11.5, -1.8, 1.4, 1.4, 3], [-11.8, -1.5, 1.4, 1.4, 4]];
  bl.forEach(([x, z, w, d, f], i) => building(x, z, w, d, f, cols[i % cols.length], 30 + i));
  // casitas y árboles en la costanera
  for (let i = 0; i < 10; i++) { const tr = K.tree(T, -13 + i * 2.9, -0.4 - (i % 2) * 0.3, 0.45, 50 + i); tr.position.y = 0.2; scene.add(tr); }
  // regla de nivel gigante (franjas cada 10 m)
  const ruler = new T.Group(); ruler.position.set(2.9, 0, 1.75); scene.add(ruler);
  for (let i = 0; i < 8; i++) { const s = new T.Mesh(new T.BoxGeometry(0.22, 1, 0.22), toon(i % 2 ? 0xffffff : 0xff6b5b)); s.position.y = i + 0.5 - 0.2; s.castShadow = true; ruler.add(s);
    const tk = new T.Mesh(new T.BoxGeometry(0.5, 0.05, 0.05), toon(0x222233)); tk.position.set(0.3, i, 0.08); ruler.add(tk); }
  // barquito que flota
  const boat = new T.Group(); scene.add(boat);
  const hull = new T.Mesh(new T.BoxGeometry(1.4, 0.32, 0.6), toon(0xff6b5b)); hull.position.y = 0.06; hull.castShadow = true; boat.add(hull);
  const cab = new T.Mesh(new T.BoxGeometry(0.5, 0.32, 0.44), toon(0xfff4e6)); cab.position.set(-0.25, 0.38, 0); boat.add(cab);
  const mast = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 0.7, 6), toon(0xeeeeee)); mast.position.set(0.25, 0.5, 0); boat.add(mast);
  // mar (caja grande cuyo techo es el nivel)
  const seaM = toon(0x2a9fd0, { transparent: true, opacity: 0.8 });
  const sea = new T.Mesh(new T.BoxGeometry(130, 1, 300), seaM); sea.userData.noOutline = true; scene.add(sea);
  const SEA_BOT = -2.5;
  // olitas/espuma sobre el agua
  const foamM = new T.MeshBasicMaterial({ color: 0xe9fbff, transparent: true, opacity: 0.55 });
  const foams = []; for (let i = 0; i < 40; i++) { const f = new T.Mesh(new T.PlaneGeometry(0.9 + (i % 4) * 0.3, 0.06), foamM); f.rotation.x = -Math.PI / 2; f.userData.noOutline = true; scene.add(f); foams.push({ f, x: -16 + (i * 7.3) % 32, z: 2.5 + ((i * 3.7) % 9) - (i % 3) * 4 }); }
  // montañas al fondo
  for (let i = 0; i < 7; i++) { const m = new T.Mesh(new T.ConeGeometry(5 + (i % 3) * 2, 8 + (i % 2) * 5, 5), toon([0x6c5aa0, 0x7d6bb3, 0x5a4a8c][i % 3])); m.position.set(-30 + i * 10, 2, -32 - (i % 2) * 6); scene.add(m); }

  // --- cocina con el vaso (x = 80)
  const KX = 80;
  const wall = new T.Mesh(new T.PlaneGeometry(40, 40), toon(0xcdb4db)); wall.position.set(KX, 10, -4); scene.add(wall);
  { const c = document.createElement('canvas'); c.width = 256; c.height = 256; const x = c.getContext('2d'); x.fillStyle = '#efe7f5'; x.fillRect(0, 0, 256, 256); x.strokeStyle = '#c9b6d9'; x.lineWidth = 6; for (let i = 0; i <= 256; i += 64) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, 256); x.stroke(); x.beginPath(); x.moveTo(0, i); x.lineTo(256, i); x.stroke(); }
    const tx = new T.CanvasTexture(c); tx.wrapS = tx.wrapT = T.RepeatWrapping; tx.repeat.set(6, 4); tx.colorSpace = T.SRGBColorSpace;
    wall.material = new T.MeshToonMaterial({ map: tx, gradientMap: toon(0xffffff).gradientMap }); }
    const tbl = new T.Mesh(new T.BoxGeometry(16, 0.5, 8), toon(0xc98a55)); tbl.position.set(KX, -0.25, 0); tbl.receiveShadow = true; scene.add(tbl);
  const GH = 2.8, GR = 1.0, WL = 1.7;
  const glass = new T.Mesh(new T.CylinderGeometry(GR, GR * 0.9, GH, 40, 1, true), new T.MeshToonMaterial({ color: 0xdff6ff, transparent: true, opacity: 0.28, side: T.DoubleSide, gradientMap: toon(0xffffff).gradientMap }));
  glass.position.set(KX, GH / 2, 0); scene.add(glass);
  const gbot = new T.Mesh(new T.CylinderGeometry(GR * 0.9, GR * 0.9, 0.12, 40), new T.MeshToonMaterial({ color: 0xdff6ff, transparent: true, opacity: 0.5, gradientMap: toon(0xffffff).gradientMap })); gbot.position.set(KX, 0.06, 0); scene.add(gbot);
  const water = new T.Mesh(new T.CylinderGeometry(GR * 0.97, GR * 0.88, WL - 0.12, 40), toon(0x5cc8ef, { transparent: true, opacity: 0.6 })); water.position.set(KX, 0.12 + (WL - 0.12) / 2, 0); water.userData.noOutline = true; scene.add(water);
  const ring = new T.Mesh(new T.TorusGeometry(GR * 0.985, 0.03, 8, 60), new T.MeshBasicMaterial({ color: 0xff3d3d })); ring.rotation.x = Math.PI / 2; ring.position.set(KX, WL, 0); scene.add(ring);
  const iceM = toon(0xe8fbff);
  const cubes = [[-0.38, 0.1, 0.3], [0.36, -0.15, -0.5], [0.0, -0.05, 1.1]].map(([dx, dz, ry], i) => { const c = new T.Mesh(new T.BoxGeometry(0.55, 0.55, 0.55), iceM); c.rotation.set(0.12 * i, ry, 0.08); scene.add(c); return { c, dx, dz, i }; });
  const straw = new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 3.6, 8), toon(0xff6b5b)); straw.position.set(KX + 0.5, 1.8, -0.3); straw.rotation.z = -0.25; scene.add(straw);


  // --- anchors
  const aLvl = new T.Object3D(); scene.add(aLvl);
  const aTop = new T.Object3D(); aTop.position.set(0.6, 6.2, -1.6); scene.add(aTop);
  const aTower = new T.Object3D(); scene.add(aTower);
  const aRing = new T.Object3D(); aRing.position.set(KX - GR, WL, 0.2); scene.add(aRing);
  const aIce = new T.Object3D(); aIce.position.set(KX + 0.3, WL + 0.4, 0); scene.add(aIce);
  const aBoat = new T.Object3D(); aBoat.position.set(0, 0.8, 0); boat.add(aBoat);

  const ease = K.ease, cl = (u) => Math.min(1, Math.max(0, u));
  function level(t) {
    let y = 0;
    for (const [a, b, y0, y1] of P.rise) { if (t >= a) y = y0 + (y1 - y0) * ease((t - a) / Math.max(0.01, b - a)); }
    return y;
  }
  const cams = P.cam || [[0, 9, 3, 12, 0, 2, -2]];
  function camAt(t) {
    let a = cams[0], b = cams[cams.length - 1];
    if (t < a[0]) b = a; else for (let i = 0; i < cams.length - 1; i++) if (t >= cams[i][0] && t < cams[i + 1][0]) { a = cams[i]; b = cams[i + 1]; break; }
    const cut = b.length > 7 && b[7] === 'cut';
    const u = cut ? 0 : ease((t - a[0]) / Math.max(0.01, b[0] - a[0])), Lr = (i) => a[i] + (b[i] - a[i]) * u;
    cam.position.set(Lr(1), Lr(2), Lr(3)); cam.lookAt(Lr(4), Lr(5), Lr(6));
  }
  return {
    anchors: { nivel: aLvl, torre: aTop, piso: aTower, vaso: aRing, hielo: aIce, barco: aBoat },
    seek(t) {
      const y = level(t) + 0.03 * Math.sin(t * 2.1);
      sea.scale.y = y - SEA_BOT; sea.position.set(-25, SEA_BOT + (y - SEA_BOT) / 2, 0);
      foams.forEach(({ f, x, z }, i) => { f.position.set(x + Math.sin(t * 0.7 + i) * 0.4, y + 0.02, z); f.material.opacity = 0.55; });
      aLvl.position.set(2.9, y, 1.75);
      aTower.position.set(0.6 - 0.85, Math.min(6.2, Math.max(0.3, y)), -1.6 + 0.85);
      const by = Math.max(-0.05, y);
      boat.position.set(-4.2 + Math.sin(t * 0.4) * 0.3, by + 0.05 * Math.sin(t * 2.3), 3.6); boat.rotation.z = 0.05 * Math.sin(t * 1.9); boat.rotation.y = 0.3;
      // cubitos: flotan con ~90 % abajo del agua; se derriten sin que suba el nivel
      const m = cl((t - P.melt[0]) / (P.melt[1] - P.melt[0]));
      cubes.forEach(({ c, dx, dz, i }) => { const s = Math.max(0.02, 1 - ease(cl(m * 1.25 - i * 0.12))); c.scale.setScalar(s); const hh = 0.55 * s; const dyc = i === 2 ? 0.25 : 0;
        c.position.set(KX + dx + Math.sin(t * 1.3 + i) * 0.03, WL - hh * 0.32 + dyc * s + 0.02 * Math.sin(t * 1.7 + i), dz); c.visible = s > 0.04; });
      camAt(t);
    } };
}
