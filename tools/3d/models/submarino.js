// Submarino de juguete en una pecera gigante: tanques de lastre que se llenan/vacían, sube y baja, burbujas.
// params (segundos): build0, fill0, fill1, blow0, blow1, fins0, end; cam: lista de [t, radio, altura, ángulo, objetivoY]
export function build(T, scene, cam, p, K) {
  K.sky(T, scene, 0x7cc0ff, 0xe8f6ff); K.lights(T, scene, { sun: [7, 14, 9] }); K.world(T, scene, 'parking', { seed: 5 });
  cam.fov = 62; cam.updateProjectionMatrix();
  const P = Object.assign({ build0: 3, fill0: 12, fill1: 17, blow0: 19, blow1: 24, fins0: 26, end: 40 }, p);
  // pecera
  const tank = new T.Group(); scene.add(tank);
  const frameM = K.toon(T, 0x3b4452);
  const W = 7, H = 4.2, D = 3.2;
  for (const [x, z] of [[-W/2, -D/2], [W/2, -D/2], [-W/2, D/2], [W/2, D/2]]) { const c = new T.Mesh(new T.BoxGeometry(0.16, H, 0.16), frameM); c.position.set(x, H/2, z); c.castShadow = true; tank.add(c); }
  for (const y of [0.08, H]) for (const [w, d, x, z] of [[W, 0.16, 0, -D/2], [W, 0.16, 0, D/2], [0.16, D, -W/2, 0], [0.16, D, W/2, 0]]) { const b = new T.Mesh(new T.BoxGeometry(w, 0.16, d), frameM); b.position.set(x, y, z); tank.add(b); }
  const sand = new T.Mesh(new T.BoxGeometry(W, 0.25, D), K.toon(T, 0xe8d09a)); sand.position.y = 0.12; tank.add(sand);
  const WL = 3.6; // nivel del agua
  const water = new T.Mesh(new T.BoxGeometry(W - 0.1, WL - 0.25, D - 0.1), new T.MeshBasicMaterial({ color: 0x5ec8ff, transparent: true, opacity: 0.2, depthWrite: false }));
  water.position.y = 0.25 + (WL - 0.25) / 2; water.userData.noOutline = true; tank.add(water);
  const surf = new T.Mesh(new T.PlaneGeometry(W - 0.1, D - 0.1), new T.MeshBasicMaterial({ color: 0xbfe6ff, transparent: true, opacity: 0.45, side: T.DoubleSide, depthWrite: false })); surf.rotation.x = -Math.PI / 2; surf.position.y = WL; tank.add(surf);
  for (let i = 0; i < 6; i++) { const w = new T.Mesh(new T.ConeGeometry(0.12, 0.9 + (i % 3) * 0.3, 6), K.toon(T, 0x4caf50)); w.position.set(-3 + i * 1.1, 0.6, -1.1 + (i % 2) * 0.4); tank.add(w); }
  // submarino
  const sub = new T.Group(); scene.add(sub);
  const yellow = K.toon(T, 0xf2b632), grey = K.toon(T, 0x59606b), red = K.toon(T, 0xd9483b);
  const hull = new T.Mesh(new T.CapsuleGeometry(0.42, 2.2, 8, 24), yellow); hull.rotation.z = Math.PI / 2; hull.castShadow = true; sub.add(hull);
  const sail = new T.Mesh(new T.BoxGeometry(0.7, 0.55, 0.28), yellow); sail.position.set(0.25, 0.6, 0); sub.add(sail);
  const peri = new T.Mesh(new T.CylinderGeometry(0.04, 0.04, 0.5, 8), grey); peri.position.set(0.35, 1.05, 0); sub.add(peri);
  const prop = new T.Group(); prop.position.set(-1.72, 0, 0); sub.add(prop);
  for (let i = 0; i < 3; i++) { const b = new T.Mesh(new T.BoxGeometry(0.05, 0.42, 0.12), grey); b.rotation.x = i * 2.094; prop.add(b); }
  const fins = new T.Group(); sub.add(fins);
  for (const s of [-1, 1]) { const f = new T.Mesh(new T.BoxGeometry(0.35, 0.04, 0.45), red); f.position.set(0.7, 0.05, s * 0.6); fins.add(f); const g = f.clone(); g.position.set(-1.3, 0, s * 0.55); fins.add(g); }
  // tanques de lastre (a los costados) con agua adentro
  const tanks = [], fills = [];
  for (const s of [-1, 1]) {
    const tg = new T.Mesh(new T.CylinderGeometry(0.24, 0.24, 1.7, 20, 1, true), new T.MeshToonMaterial({ color: 0x9fd8ff, transparent: true, opacity: 0.75, side: T.DoubleSide }));
    tg.rotation.z = Math.PI / 2; tg.position.set(-0.1, -0.15, s * 0.5); sub.add(tg); tanks.push(tg);
    const fl = new T.Mesh(new T.BoxGeometry(1.66, 0.44, 0.44), new T.MeshToonMaterial({ color: 0x1f7fd6 })); fl.position.set(-0.1, -0.15, s * 0.5); sub.add(fl); fills.push(fl);
  }
  const air = new T.Mesh(new T.CylinderGeometry(0.13, 0.13, 0.7, 14), red); air.rotation.z = Math.PI / 2; air.position.set(0.1, 0.42, 0); sub.add(air);
  // burbujas
  const bubM = new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.85 });
  const bubs = []; for (let i = 0; i < 40; i++) { const b = new T.Mesh(new T.SphereGeometry(0.05 + (i % 4) * 0.02, 8, 6), bubM); b.visible = false; scene.add(b); bubs.push(b); }
  // marcadores para etiquetas
  const aT = new T.Object3D(); aT.position.set(-0.1, -0.15, 0.75); sub.add(aT);
  const aH = new T.Object3D(); aH.position.set(0.6, 0.25, 0.42); sub.add(aH);
  const aA = new T.Object3D(); aA.position.set(0.1, 0.55, 0.15); sub.add(aA);
  const aF = new T.Object3D(); aF.position.set(0.75, 0.05, 0.8); sub.add(aF);
  const parts = [{ obj: hull, t: P.build0 }, { obj: sail, t: P.build0 + 0.5 }, { obj: peri, t: P.build0 + 0.8 },
    { obj: tanks[0], t: P.build0 + 2.0, from: [0, 0, 1.2] }, { obj: tanks[1], t: P.build0 + 2.2, from: [0, 0, -1.2] },
    { obj: prop, t: P.build0 + 3.2 }, { obj: air, t: P.blow0 - 1.2 }, { obj: fins, t: P.fins0 }];
  const cams = P.cam || [[0, 16, 7, 0.9, 2.2], [P.build0, 7.5, 3.6, 0.5, 2.9], [P.fill0, 10, 4.2, 0.25, 2.2], [P.blow0, 8.5, 3.4, -0.3, 2], [P.fins0, 7, 3.4, 0.7, 2.6], [P.end, 13, 6, 1.3, 2.2]];
  function camAt(t) { let a = cams[0], b = cams[cams.length - 1];
    for (let i = 0; i < cams.length - 1; i++) if (t >= cams[i][0] && t < cams[i + 1][0]) { a = cams[i]; b = cams[i + 1]; break; }
    const u = K.ease((t - a[0]) / Math.max(0.01, b[0] - a[0])), L = (x, y) => x + (y - x) * u;
    const ang = L(a[3], b[3]) + t * 0.03, r = L(a[1], b[1]); cam.position.set(Math.sin(ang) * r, L(a[2], b[2]), Math.cos(ang) * r); cam.lookAt(0, L(a[4], b[4]), 0); }
  return {
    anchors: { tanque: aT, casco: aH, aire: aA, aletas: aF },
    seek(t) {
      K.reveal(parts, t);
      const fill = K.ease((t - P.fill0) / (P.fill1 - P.fill0)) * (1 - K.ease((t - P.blow0) / (P.blow1 - P.blow0)));
      for (const f of fills) { f.scale.y = Math.max(0.001, fill); f.position.y = -0.15 - 0.22 * (1 - fill); f.visible = fill > 0.01; }
      const yTop = WL - 0.25, yBot = 0.95; const sinkU = K.ease((t - P.fill0 - 1.5) / (P.fill1 - P.fill0 + 1.5));
      const riseU = K.ease((t - P.blow0 - 1.0) / (P.blow1 - P.blow0 + 1.0));
      let y = yTop + (yBot - yTop) * sinkU * (1 - riseU);
      if (t > P.fins0) y = yTop - 0.9 + 0.5 * Math.sin((t - P.fins0) * 1.4);
      sub.position.set(0.2 * Math.sin(t * 0.4), y + 0.03 * Math.sin(t * 2.1), 0); sub.rotation.z = (t > P.fins0 ? 0.12 * Math.cos((t - P.fins0) * 1.4) : 0.03 * Math.sin(t * 1.3));
      fins.children.forEach((f, i) => { if (i % 2 === 0) f.rotation.z = t > P.fins0 ? 0.35 * Math.cos((t - P.fins0) * 1.4) : 0; });
      prop.rotation.x = t * 12;
      const blowing = t > P.blow0 && t < P.blow1 + 0.6;
      bubs.forEach((b, i) => { const ph = ((t * 0.9 + i * 0.137) % 1); b.visible = blowing || (t > P.fill0 && t < P.fill1 && i % 3 === 0);
        b.position.set(sub.position.x - 0.8 + (i % 9) * 0.2, sub.position.y - 0.1 + ph * (WL - sub.position.y), (i % 2 ? 0.5 : -0.5) + 0.1 * Math.sin(i + t * 3)); });
      camAt(t);
    } };
}
