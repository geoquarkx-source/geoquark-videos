// Puerto de NEOM en Oxagon: maqueta con muelle, 5 grúas pórtico STS que cargan/descargan un portacontenedores atracado,
// patio de contenedores con grúas RTG, camiones de patio y un segundo buque que llega desde la izquierda.
// 1 unidad ≈ 40 m. Fondo transparente.
// params: {shot: 'orbit' (por defecto) | 'arrive' (la cámara acompaña al buque que llega) | 'cranes' (plano medio de las grúas)}
import { C, rng, ctex, water, slab, hullGeo, shapeTop, containerTex, wake, BOX_COLORS, ease, clamp } from './_neom.js';

function trussTex(T) {
  return ctex(T, 256, 32, (x, w, h) => {
    x.clearRect(0, 0, w, h); x.strokeStyle = '#fff'; x.lineWidth = 3;
    x.strokeRect(1, 2, w - 2, h - 4);
    for (let i = 0; i < w; i += 32) { x.beginPath(); x.moveTo(i, 2); x.lineTo(i + 16, h - 2); x.lineTo(i + 32, 2); x.stroke(); }
  });
}
function paveTex(T) {
  return ctex(T, 1024, 512, (x, w, h) => {
    x.fillStyle = '#6c6a66'; x.fillRect(0, 0, w, h); const r = rng(21);
    for (let i = 0; i < 3000; i++) { x.fillStyle = `rgba(${r() < 0.5 ? '0,0,0' : '255,255,255'},${0.03 + r() * 0.04})`; x.fillRect(r() * w, r() * h, 2 + r() * 6, 2 + r() * 6); }
    // banda de muelle (zona de grúas) más clara y con rieles
    const zq = h * (1 - 1.6 / 6.5);
    x.fillStyle = '#85827b'; x.fillRect(0, zq, w, h - zq);
    x.fillStyle = '#4a4a4a'; for (const zz of [0.25, 1.0]) x.fillRect(0, h - zz / 6.5 * h - 2, w, 4);
    x.fillStyle = '#ffcc59'; x.fillRect(0, h - 3, w, 3); for (let i = 0; i < w; i += 40) x.fillRect(i, h - 1.4 / 6.5 * h, 22, 2);
    // calle de camiones
    x.fillStyle = '#5d5b58'; x.fillRect(0, h - 1.85 / 6.5 * h, w, 0.35 / 6.5 * h);
    x.fillStyle = '#ffffff'; for (let i = 0; i < w; i += 30) x.fillRect(i, h - 1.68 / 6.5 * h, 14, 2);
    // marcas de bloques del patio
    x.strokeStyle = 'rgba(255,255,255,0.55)'; x.lineWidth = 2;
    for (const zb of [2.4, 3.4, 4.4, 5.4]) for (const [a, b] of [[-8.6, -4.6], [-4.3, -0.3], [0.1, 4.1], [4.4, 8.4]]) x.strokeRect((a + 10) / 20 * w, h - (zb + 0.24) / 6.5 * h, (b - a) / 20 * w, 0.48 / 6.5 * h);
  });
}

export async function build(T, scene, cam, p) {
  const shot = p.shot || 'orbit';
  scene.add(new T.HemisphereLight(0xcfe8ff, 0x8a6a48, 0.8));
  const g = new T.Group(); scene.add(g);
  const r = rng(13);
  // ---- base: tierra (muelle + patio) y agua
  const QY = 0.18;
  const land = slab(T, 20, 0.98, 6.5, [[0, '#a7a39b'], [0.12, '#7d7a74'], [0.2, '#c9965e'], [0.7, '#8a5a36'], [1, '#4a3020']], new T.MeshStandardMaterial({ map: paveTex(T), roughness: 0.85, metalness: 0.05 }));
  land.position.set(0, QY - 0.49, -3.25); g.add(land);
  const sea = slab(T, 20, 0.8, 6.5, [[0, '#2aa9c2'], [0.25, '#168fa8'], [1, '#0e2a33']]); sea.position.set(0, -0.4, 3.25); g.add(sea);
  const wat = water(T, 20, 6.5, { amp: 0.018, seg: 90 }); wat.mesh.position.set(0, 0, 3.25); g.add(wat.mesh);
  // defensas y bolardos en el cantil
  const fend = new T.InstancedMesh(new T.BoxGeometry(0.12, 0.14, 0.04), new T.MeshStandardMaterial({ color: 0x1a1a1a, roughness: 0.8 }), 40);
  const bol = new T.InstancedMesh(new T.CylinderGeometry(0.025, 0.03, 0.05, 8), new T.MeshStandardMaterial({ color: 0xffcc59, roughness: 0.5, metalness: 0.4 }), 40);
  const M4 = new T.Matrix4();
  for (let i = 0; i < 40; i++) { const x = -9.75 + i * 0.5; M4.makeTranslation(x, 0.07, 0.02); fend.setMatrixAt(i, M4); M4.makeTranslation(x + 0.25, QY + 0.025, -0.06); bol.setMatrixAt(i, M4); }
  g.add(fend, bol);

  // ---- contenedores (InstancedMesh compartido)
  const ctex_ = containerTex(T);
  const cGeo = new T.BoxGeometry(0.3, 0.065, 0.061);
  const cMat = new T.MeshStandardMaterial({ map: ctex_, roughness: 0.55, metalness: 0.3 });
  const boxes = []; // [x,y,z,colorIdx]
  const pushBox = (x, y, z, ci) => boxes.push([x, y, z, ci]);

  // ---- buque atracado
  function makeShip(L, B, colHull, seed) {
    const s = new T.Group(); const rr = rng(seed);
    const lower = hullGeo(T, L, B, 0.32); const upper = hullGeo(T, L, B, 0.5);
    const red = new T.Mesh(lower.geo, new T.MeshStandardMaterial({ color: 0xa3302a, roughness: 0.6, metalness: 0.2 })); red.position.y = -0.27; s.add(red);
    const hm = new T.MeshStandardMaterial({ color: colHull, roughness: 0.45, metalness: 0.35 });
    const up = new T.Mesh(upper.geo, hm); up.position.y = 0.05; s.add(up);
    const deck = new T.Mesh(shapeTop(T, upper.shape), new T.MeshStandardMaterial({ color: 0x5a6066, roughness: 0.8 })); deck.position.y = 0.551; s.add(deck);
    // franja blanca bajo cubierta
    const stripe = new T.Mesh(hullGeo(T, L * 1.002, B * 1.01, 0.03).geo, new T.MeshStandardMaterial({ color: 0xf2f2f2, roughness: 0.5 })); stripe.position.y = 0.5; s.add(stripe);
    // superestructura (puente) cerca de popa
    const white = new T.MeshStandardMaterial({ color: 0xf4f4f0, roughness: 0.45, metalness: 0.1 });
    const winT = ctex(T, 64, 128, (x, w, h) => { x.fillStyle = '#f4f4f0'; x.fillRect(0, 0, w, h); x.fillStyle = '#21323c'; for (let j = 0; j < 8; j++) x.fillRect(4, 8 + j * 15, w - 8, 6); });
    const bx = -L / 2 + 0.55;
    const br = new T.Mesh(new T.BoxGeometry(0.42, 0.75, B * 0.86), [white, white, white, white, new T.MeshStandardMaterial({ map: winT, roughness: 0.4 }), new T.MeshStandardMaterial({ map: winT, roughness: 0.4 })]);
    br.material[0] = new T.MeshStandardMaterial({ map: winT, roughness: 0.4 }); br.position.set(bx, 0.55 + 0.375, 0); s.add(br);
    const wing = new T.Mesh(new T.BoxGeometry(0.3, 0.06, B * 1.02), white); wing.position.set(bx + 0.02, 1.32, 0); s.add(wing);
    const bridgeW = new T.Mesh(new T.BoxGeometry(0.32, 0.1, B * 0.9), new T.MeshStandardMaterial({ color: 0x1c2b33, roughness: 0.1, metalness: 0.6 })); bridgeW.position.set(bx + 0.02, 1.36, 0); s.add(bridgeW);
    const funnel = new T.Mesh(new T.BoxGeometry(0.18, 0.35, 0.22), new T.MeshStandardMaterial({ color: 0x168fa8, roughness: 0.4 })); funnel.position.set(bx - 0.28, 1.05, 0); s.add(funnel);
    const mast = new T.Mesh(new T.CylinderGeometry(0.01, 0.012, 0.35, 6), white); mast.position.set(bx, 1.55, 0); s.add(mast);
    // contenedores sobre cubierta (posiciones locales; se agregan a una instancia propia)
    const list = [];
    const x0 = bx + 0.38, nb = Math.floor((L / 2 - 0.4 - x0) / 0.32);
    for (let b = 0; b < nb; b++) {
      const x = x0 + 0.16 + b * 0.32; const frac = (x - (L / 2 - L * 0.22)) / (L * 0.22);
      const halfW = B / 2 * (frac > 0 ? Math.max(0.2, 1 - frac * frac * 0.9) : 0.97);
      const rows = Math.floor(halfW * 2 / 0.062); const tiers = 3 + Math.floor(rr() * 4);
      for (let rw = 0; rw < rows; rw++) for (let k = 0; k < tiers; k++) {
        if (k === tiers - 1 && rr() < 0.3) continue;
        list.push([x, 0.555 + 0.0325 + k * 0.066, -halfW + 0.031 + rw * 0.062 + (halfW * 2 - rows * 0.062) / 2, Math.floor(rr() * BOX_COLORS.length)]);
      }
    }
    const im = new T.InstancedMesh(cGeo, cMat, list.length); const col = new T.Color();
    list.forEach((b, i) => { M4.makeTranslation(b[0], b[1], b[2]); im.setMatrixAt(i, M4); im.setColorAt(i, col.setHex(BOX_COLORS[b[3]])); });
    s.add(im);
    return { group: s, list };
  }
  const ship = makeShip(9.2, 1.3, 0x1d2b3a, 5); ship.group.position.set(0.3, 0, 1.08); g.add(ship.group);
  const ship2 = makeShip(6.4, 1.0, 0x2a3a2e, 9); ship2.group.position.set(-5.6, 0, 4.1); g.add(ship2.group);
  const wk = wake(T, 1.6, 1.2); wk.position.set(-3.2, 0.012, 0); ship2.group.add(wk);
  // remolcador
  const tug = new T.Group(); {
    const h = hullGeo(T, 0.7, 0.28, 0.16); const m = new T.Mesh(h.geo, new T.MeshStandardMaterial({ color: 0xff7361, roughness: 0.5 })); m.position.y = -0.04; tug.add(m);
    const cab = new T.Mesh(new T.BoxGeometry(0.22, 0.14, 0.2), new T.MeshStandardMaterial({ color: 0xffffff, roughness: 0.4 })); cab.position.set(0.02, 0.19, 0); tug.add(cab);
    const w2 = wake(T, 1.6, 0.7); w2.position.set(-0.35, 0.011, 0); tug.add(w2);
  } g.add(tug);

  // ---- grúas STS
  const coral = new T.MeshStandardMaterial({ color: 0xff7361, roughness: 0.45, metalness: 0.35 });
  const whiteM = new T.MeshStandardMaterial({ color: 0xf0f0ec, roughness: 0.4, metalness: 0.3 });
  const trussM = new T.MeshStandardMaterial({ map: trussTex(T), color: 0xf0f0ec, alphaTest: 0.5, side: T.DoubleSide, roughness: 0.4, metalness: 0.3 });
  trussM.map.repeat.set(10, 1);
  const spM = new T.MeshStandardMaterial({ color: 0xffcc59, roughness: 0.4, metalness: 0.4 });
  const cableM = new T.MeshBasicMaterial({ color: 0x222222 });
  const lampM = new T.MeshBasicMaterial({ color: 0xffe9a8 });
  const cranes = [];
  const BOOMY = 2.05, Z0 = -2.0, Z1 = 2.5;
  for (let ci = 0; ci < 5; ci++) {
    const cg = new T.Group(); const x = -3.0 + ci * 1.55; cg.position.set(x, QY, 0); g.add(cg);
    const box = (w, h, d, m, px, py, pz) => { const o = new T.Mesh(new T.BoxGeometry(w, h, d), m); o.position.set(px, py, pz); cg.add(o); return o; };
    for (const sx of [-0.28, 0.28]) {
      for (const z of [-0.25, -1.0]) box(0.07, 1.65, 0.07, coral, sx, 0.825, z);
      box(0.08, 0.07, 0.85, coral, sx, 1.62, -0.62); box(0.06, 0.06, 0.8, coral, sx, 0.35, -0.62); box(0.1, 0.06, 0.95, coral, sx, 0.03, -0.62);
      // postes del A-frame
      box(0.06, 1.3, 0.06, coral, sx * 0.85, 2.27, -0.62);
      // tirantes al extremo de la pluma y a la contrapluma
      for (const [zt, yt] of [[Z1 - 0.1, BOOMY + 0.05], [Z0 + 0.15, BOOMY + 0.05]]) {
        const a = new T.Vector3(sx * 0.85, 2.9, -0.62), b = new T.Vector3(sx * 0.72, yt, zt); const len = a.distanceTo(b);
        const st = new T.Mesh(new T.CylinderGeometry(0.012, 0.012, len, 6), whiteM); st.position.copy(a).add(b).multiplyScalar(0.5); st.lookAt(b); st.rotateX(Math.PI / 2); cg.add(st);
      }
      // pluma: cordón superior e inferior + celosía
      box(0.05, 0.035, Z1 - Z0, whiteM, sx * 0.72, BOOMY + 0.07, (Z0 + Z1) / 2); box(0.05, 0.035, Z1 - Z0, whiteM, sx * 0.72, BOOMY - 0.08, (Z0 + Z1) / 2);
      const tp = new T.Mesh(new T.PlaneGeometry(Z1 - Z0, 0.15), trussM); tp.rotation.y = Math.PI / 2; tp.position.set(sx * 0.72, BOOMY, (Z0 + Z1) / 2); cg.add(tp);
    }
    box(0.6, 0.06, 0.06, coral, 0, 1.62, -0.25); box(0.6, 0.06, 0.06, coral, 0, 1.62, -1.0); box(0.52, 0.05, 0.05, coral, 0, 2.9, -0.62);
    box(0.44, 0.03, 0.05, whiteM, 0, BOOMY - 0.08, Z1 - 0.03);
    box(0.5, 0.2, 0.55, whiteM, 0, BOOMY + 0.2, -1.45); // sala de máquinas
    box(0.18, 0.12, 0.16, new T.MeshStandardMaterial({ color: 0x1c2b33, roughness: 0.1, metalness: 0.6 }), 0.12, 1.5, 0.1); // cabina
    const lamp = box(0.04, 0.04, 0.04, lampM, 0, 2.95, -0.62);
    // carro, cables, spreader, contenedor
    const trolley = box(0.42, 0.07, 0.24, whiteM, 0, BOOMY - 0.13, 0.9);
    const spreader = box(0.32, 0.03, 0.08, spM, 0, 1.4, 0.9);
    const cables = []; for (const [dx, dz] of [[-0.12, -0.05], [0.12, -0.05], [-0.12, 0.05], [0.12, 0.05]]) { const c = new T.Mesh(new T.CylinderGeometry(0.004, 0.004, 1, 4), cableM); c.userData.d = [dx, dz]; cg.add(c); cables.push(c); }
    const load = new T.Mesh(cGeo, new T.MeshStandardMaterial({ map: ctex_, color: BOX_COLORS[(ci * 5 + 2) % BOX_COLORS.length], roughness: 0.55, metalness: 0.3 })); load.position.y = -0.05; spreader.add(load);
    cranes.push({ cg, trolley, spreader, cables, load, ph: ci * 1.9 + r() * 0.8, zs: 0.65 + (ci % 3) * 0.3, ys: 1.06 - (ci % 2) * 0.13 });
  }
  // ---- patio de contenedores
  for (const zb of [2.4, 3.4, 4.4, 5.4]) for (const [a, b] of [[-8.6, -4.6], [-4.3, -0.3], [0.1, 4.1], [4.4, 8.4]]) {
    const nb = Math.floor((b - a) / 0.32);
    for (let i = 0; i < nb; i++) { if (r() < 0.06) continue; for (let rw = 0; rw < 6; rw++) { const tiers = 1 + Math.floor(r() * 4); for (let k = 0; k < tiers; k++) pushBox(a + 0.16 + i * 0.32 + 0.02, QY + 0.0325 + k * 0.066, -zb - 0.18 + rw * 0.07, Math.floor(r() * BOX_COLORS.length)); } }
  }
  const yard = new T.InstancedMesh(cGeo, cMat, boxes.length); { const col = new T.Color(); boxes.forEach((b, i) => { M4.makeTranslation(b[0], b[1], b[2]); yard.setMatrixAt(i, M4); yard.setColorAt(i, col.setHex(BOX_COLORS[b[3]])); }); }
  g.add(yard);
  // grúas RTG sobre los bloques
  const rtgs = [];
  const rtgM = new T.MeshStandardMaterial({ color: 0xffcc59, roughness: 0.45, metalness: 0.35 });
  for (let i = 0; i < 6; i++) {
    const rg = new T.Group(); const zb = [2.4, 3.4, 4.4, 5.4][i % 4];
    for (const sx of [-0.1, 0.1]) for (const sz of [-0.27, 0.27]) { const l = new T.Mesh(new T.BoxGeometry(0.035, 0.38, 0.035), rtgM); l.position.set(sx, 0.19, sz); rg.add(l); }
    for (const sx of [-0.1, 0.1]) { const bm = new T.Mesh(new T.BoxGeometry(0.05, 0.05, 0.62), rtgM); bm.position.set(sx, 0.4, 0); rg.add(bm); }
    const cab = new T.Mesh(new T.BoxGeometry(0.12, 0.05, 0.1), whiteM); cab.position.set(0, 0.45, 0.2); rg.add(cab);
    rg.position.set(0, QY, -zb); g.add(rg); rtgs.push({ rg, a: [-8.4, -4.1, 0.3, 4.6][(i * 3) % 4], ph: i * 1.3 });
  }
  // camiones de patio
  const trucks = [];
  for (let i = 0; i < 7; i++) {
    const tg = new T.Group();
    const cab = new T.Mesh(new T.BoxGeometry(0.08, 0.06, 0.07), new T.MeshStandardMaterial({ color: i % 2 ? 0xffffff : 0x168fa8, roughness: 0.4 })); cab.position.set(0.19, 0.05, 0); tg.add(cab);
    const ch = new T.Mesh(new T.BoxGeometry(0.34, 0.02, 0.06), new T.MeshStandardMaterial({ color: 0x222222 })); ch.position.y = 0.025; tg.add(ch);
    if (i % 3 !== 1) { const c = new T.Mesh(cGeo, new T.MeshStandardMaterial({ map: ctex_, color: BOX_COLORS[(i * 4 + 1) % BOX_COLORS.length], roughness: 0.55 })); c.position.y = 0.07; tg.add(c); }
    tg.position.set(0, QY, i % 2 ? -1.6 : -1.75); tg.rotation.y = i % 2 ? 0 : Math.PI; g.add(tg); trucks.push({ tg, ph: i / 7, dir: i % 2 ? 1 : -1 });
  }
  // edificios de terminal y postes de luz
  const glassM = new T.MeshStandardMaterial({ color: 0x9fd8e6, roughness: 0.05, metalness: 0.9, envMapIntensity: 1.3 });
  for (const [x, z, w, d, h] of [[-9.0, -6.0, 1.2, 0.6, 0.5], [-7.4, -6.05, 1.4, 0.5, 0.32], [8.7, -6.0, 1.5, 0.6, 0.65]]) {
    const b = new T.Mesh(new T.BoxGeometry(w, h, d), [whiteM, whiteM, whiteM, whiteM, glassM, whiteM]); b.position.set(x, QY + h / 2, z); g.add(b);
    const pv = new T.Mesh(new T.BoxGeometry(w * 0.9, 0.02, d * 0.85), new T.MeshStandardMaterial({ color: 0x1a2f5a, roughness: 0.25, metalness: 0.6 })); pv.position.set(x, QY + h + 0.01, z); g.add(pv);
  }
  const lamps = [];
  for (let i = 0; i < 9; i++) {
    const x = -8.8 + i * 2.2, z = -1.95; const pole = new T.Mesh(new T.CylinderGeometry(0.012, 0.016, 0.9, 6), whiteM); pole.position.set(x, QY + 0.45, z); g.add(pole);
    const head = new T.Mesh(new T.BoxGeometry(0.1, 0.03, 0.06), new T.MeshStandardMaterial({ color: 0x333333, emissive: 0xffd27a, emissiveIntensity: 2 })); head.position.set(x, QY + 0.9, z); g.add(head); lamps.push(head);
  }

  // ---- cámara
  const tgt = new T.Vector3();
  return { seek(t) {
    wat.update(t);
    // grúas: ciclo de 8 s (bajar al buque, subir con caja, carro a tierra, bajar, subir, volver)
    for (const c of cranes) {
      const u = ((t + c.ph) % 8) / 8 * 8; let z, y, carry;
      const hi = 1.75, ylow = c.ys + 0.05, yq = 0.14 + 0.05; const zS = c.zs, zQ = -0.62;
      if (u < 1.4) { z = zS; y = hi + (ylow - hi) * ease(u / 1.4); carry = false; }
      else if (u < 2.6) { z = zS; y = ylow + (hi - ylow) * ease((u - 1.4) / 1.2); carry = true; }
      else if (u < 4.2) { z = zS + (zQ - zS) * ease((u - 2.6) / 1.6); y = hi; carry = true; }
      else if (u < 5.2) { z = zQ; y = hi + (yq - hi) * ease((u - 4.2) / 1.0); carry = true; }
      else if (u < 6.2) { z = zQ; y = yq + (hi - yq) * ease((u - 5.2) / 1.0); carry = false; }
      else { z = zQ + (zS - zQ) * ease((u - 6.2) / 1.8); y = hi; carry = false; }
      c.trolley.position.z = z; c.spreader.position.set(0, y, z); c.load.visible = carry;
      const top = BOOMY - 0.16; for (const cb of c.cables) { const L = top - y - 0.015; cb.scale.y = Math.max(0.01, L); cb.position.set(cb.userData.d[0], y + 0.015 + L / 2, z + cb.userData.d[1]); }
    }
    for (const rt of rtgs) rt.rg.position.x = rt.a + 1.9 + Math.sin(t * 0.25 + rt.ph) * 1.7;
    for (const tr of trucks) { const u = ((tr.ph + t * 0.035) % 1); tr.tg.position.x = tr.dir > 0 ? -9.6 + u * 19.2 : 9.6 - u * 19.2; }
    lamps.forEach((l, i) => { l.material.emissiveIntensity = 1.6 + 0.4 * Math.sin(t * 2 + i); });
    // buques
    ship.group.position.y = Math.sin(t * 0.8) * 0.008; ship.group.rotation.x = Math.sin(t * 0.6) * 0.003;
    const k = ease(clamp(t / 24)); const x2 = -5.6 + 4.6 * k; ship2.group.position.set(x2, Math.sin(t * 0.9 + 1) * 0.012, 4.1); ship2.group.rotation.x = Math.sin(t * 0.7) * 0.006;
    wk.material.opacity = 0.9 * (1 - k * 0.8);
    tug.position.set(x2 + 3.6, 0.01, 3.25 + Math.sin(t * 0.5) * 0.05); tug.rotation.y = 0.05 * Math.sin(t * 0.4);
    // cámara
    if (shot === 'arrive') {
      cam.position.set(x2 - 1.2 + t * 0.04, 5.2 - t * 0.02, 13.2 - t * 0.06); tgt.set(x2 + 1.6, 0.2, 2.4); cam.lookAt(tgt);
    } else if (shot === 'cranes') {
      const a = 0.25 + t * 0.03; cam.position.set(1.0 + Math.sin(a) * 8.5, 3.6 - t * 0.03, Math.cos(a) * 8.5 + 1); cam.lookAt(0, 1.2, 0.1);
    } else {
      const a = -0.38 + t * 0.02, R = 22; cam.position.set(Math.sin(a) * R, 10.5 - t * 0.05, Math.cos(a) * R + 0.8); cam.lookAt(0, -0.2, 0.2);
    }
  } };
}
