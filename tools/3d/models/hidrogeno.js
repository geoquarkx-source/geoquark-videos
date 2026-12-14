// Planta de hidrógeno verde de NEOM: campo solar, aerogeneradores, nave de electrolizadores, esferas/tanques de
// almacenamiento, síntesis de amoníaco y un pequeño buque amoniaquero en un pantalán. Flujos luminosos animados:
// electricidad (oro) → electrolizador → hidrógeno (cian) → tanques → amoníaco (coral) → buque.
// params: {shot: 'orbit' (por defecto) | 'build' (todo aparece pieza a pieza en ~6 s) | 'flow' (plano bajo siguiendo las tuberías)}
import { rng, ctex, water, slab, sandMat, flowPipe, hullGeo, shapeTop, ease, clamp } from './_neom.js';
import { reveal } from './_util.js';

function panelTex(T) {
  return ctex(T, 128, 128, (x, w, h) => {
    x.fillStyle = '#c9d2da'; x.fillRect(0, 0, w, h);
    x.fillStyle = '#0d2a5e'; x.fillRect(4, 4, w - 8, h - 8);
    const g = x.createLinearGradient(0, 0, w, h); g.addColorStop(0, 'rgba(90,140,220,0.35)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(4, 4, w - 8, h - 8);
    x.strokeStyle = 'rgba(170,200,240,0.55)'; x.lineWidth = 1.2;
    for (let i = 1; i < 6; i++) { x.beginPath(); x.moveTo(4 + i * (w - 8) / 6, 4); x.lineTo(4 + i * (w - 8) / 6, h - 4); x.stroke(); }
    for (let j = 1; j < 10; j++) { x.beginPath(); x.moveTo(4, 4 + j * (h - 8) / 10); x.lineTo(w - 4, 4 + j * (h - 8) / 10); x.stroke(); }
  });
}
function facadeTex(T) {
  return ctex(T, 512, 128, (x, w, h) => {
    x.fillStyle = '#eef1f2'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < w; i += 16) { x.fillStyle = 'rgba(0,0,0,0.06)'; x.fillRect(i, 0, 1, h); }
    x.fillStyle = '#168fa8'; x.fillRect(0, h * 0.62, w, h * 0.1);
    x.fillStyle = '#20343d'; for (let i = 8; i < w; i += 32) x.fillRect(i, h * 0.2, 20, h * 0.28);
    x.fillStyle = '#ffcc59'; x.fillRect(0, h * 0.72, w, 3);
  });
}
function roofTex(T) {
  return ctex(T, 256, 64, (x, w, h) => { x.fillStyle = '#b9c0c4'; x.fillRect(0, 0, w, h); for (let i = 0; i < w; i += 6) { x.fillStyle = 'rgba(0,0,0,0.13)'; x.fillRect(i, 0, 2, h); x.fillStyle = 'rgba(255,255,255,0.2)'; x.fillRect(i + 3, 0, 1, h); } });
}

export async function build(T, scene, cam, p) {
  const shot = p.shot || 'orbit';
  scene.add(new T.HemisphereLight(0xd6ecff, 0x9a7448, 0.45));
  const g = new T.Group(); scene.add(g);
  const r = rng(31), M4 = new T.Matrix4(), Q = new T.Quaternion(), V = new T.Vector3(), S1 = new T.Vector3(1, 1, 1);
  const parts = [];
  // ---- base: arena + franja de mar al frente
  const land = slab(T, 16, 0.9, 8, [[0, '#e2b57c'], [0.25, '#c48e55'], [0.6, '#9a6a40'], [1, '#5a3a22']], sandMat(T, 10)); land.position.set(0, -0.45, -1.5); g.add(land);
  const sea = slab(T, 16, 0.8, 2.6, [[0, '#2aa9c2'], [0.25, '#168fa8'], [1, '#0e2a33']]); sea.position.set(0, -0.48, 3.8); g.add(sea);
  const wat = water(T, 16, 2.6, { amp: 0.015, seg: 110 }); wat.mesh.position.set(0, -0.08, 3.8); g.add(wat.mesh);
  // orilla: talud de arena hacia el agua
  const shore = new T.Mesh(new T.BoxGeometry(16, 0.12, 0.3), sandMat(T, 4)); shore.position.set(0, -0.06, 2.55); shore.rotation.x = 0.35; g.add(shore);

  // ---- campo solar: filas de paneles inclinados (una InstancedMesh por fila → aparecen fila a fila)
  const pTex = panelTex(T); pTex.repeat.set(1, 1);
  const pMat = new T.MeshStandardMaterial({ map: pTex, roughness: 0.3, metalness: 0.35, envMapIntensity: 0.7, emissive: 0x0a1a3a, emissiveIntensity: 0.4 });
  const uT = { value: 0 };
  pMat.onBeforeCompile = sh => { // destello del sol que barre el campo
    sh.uniforms.uT = uT;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;').replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\nvWp = (modelMatrix * instanceMatrix * vec4(transformed,1.0)).xyz;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uT; varying vec3 vWp;')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\nfloat band = vWp.x * 0.55 + vWp.z * 0.35 - (mod(uT * 1.6, 14.0) - 9.0);\ntotalEmissiveRadiance += vec3(1.0, 0.85, 0.5) * 0.9 * exp(-band * band * 6.0);');
  };
  const legMat = new T.MeshStandardMaterial({ color: 0x8b949a, metalness: 0.6, roughness: 0.4 });
  const pGeo = new T.BoxGeometry(0.43, 0.018, 0.36), lGeo = new T.BoxGeometry(0.025, 0.14, 0.025);
  const tilt = new T.Quaternion().setFromEuler(new T.Euler(0.55, 0, 0));
  const rows = [], NR = 11, NP = 14;
  for (let j = 0; j < NR; j++) {
    const z = -5.1 + j * 0.46, rg = new T.Group(); rg.position.set(-4.3, 0, z); g.add(rg);
    const pm = new T.InstancedMesh(pGeo, pMat, NP), lm = new T.InstancedMesh(lGeo, legMat, NP);
    for (let i = 0; i < NP; i++) { const x = -2.925 + i * 0.45; M4.compose(V.set(x, 0.17, 0), tilt, S1); pm.setMatrixAt(i, M4); M4.makeTranslation(x, 0.07, 0); lm.setMatrixAt(i, M4); }
    rg.add(pm, lm); rows.push(rg); parts.push({ obj: rg, t: 0.15 + j * 0.16, from: [0, 0.8, 0] });
  }
  // inversores / cajas de conexión
  const invM = new T.MeshStandardMaterial({ color: 0xf2f2ee, roughness: 0.5 });
  for (let j = 0; j < 4; j++) { const b = new T.Mesh(new T.BoxGeometry(0.22, 0.16, 0.16), invM); b.position.set(-0.9, 0.08, -4.9 + j * 1.3); g.add(b); parts.push({ obj: b, t: 2.0 + j * 0.05 }); }

  // ---- aerogeneradores
  const towM = new T.MeshStandardMaterial({ color: 0xf4f6f7, roughness: 0.35, metalness: 0.2 });
  const bladeGeo = new T.BoxGeometry(0.075, 1.45, 0.018); { const pa = bladeGeo.attributes.position; for (let i = 0; i < pa.count; i++) { const y = pa.getY(i) + 0.725; const k = 1 - 0.7 * (y / 1.45); pa.setX(i, pa.getX(i) * k + (y < 0.25 ? 0.015 : 0)); pa.setY(i, y); } bladeGeo.computeVertexNormals(); }
  const rotors = [];
  for (const [x, z, s] of [[1.0, -4.8, 1.0], [3.2, -5.1, 1.05], [5.4, -4.8, 1.0], [7.4, -5.1, 0.95]]) {
    const tg = new T.Group(); tg.position.set(x, 0, z); tg.scale.setScalar(s); g.add(tg);
    const base = new T.Mesh(new T.CylinderGeometry(0.16, 0.18, 0.06, 16), new T.MeshStandardMaterial({ color: 0x9a9a96, roughness: 0.8 })); base.position.y = 0.03; tg.add(base);
    const tow = new T.Mesh(new T.CylinderGeometry(0.035, 0.07, 3.0, 16), towM); tow.position.y = 1.5; tg.add(tow);
    const nac = new T.Mesh(new T.BoxGeometry(0.11, 0.1, 0.3), towM); nac.position.set(0, 3.02, -0.02); tg.add(nac);
    const rot = new T.Group(); rot.position.set(0, 3.02, 0.15); tg.add(rot);
    const hub = new T.Mesh(new T.SphereGeometry(0.055, 12, 10), towM); hub.scale.z = 1.5; rot.add(hub);
    for (let k = 0; k < 3; k++) { const b = new T.Mesh(bladeGeo, towM); b.rotation.z = k * Math.PI * 2 / 3; rot.add(b); }
    const tip = new T.Mesh(new T.SphereGeometry(0.02, 6, 5), new T.MeshBasicMaterial({ color: 0xff5040 })); tip.position.set(0, 3.09, -0.02); tg.add(tip);
    rotors.push({ rot, ph: x * 0.7, tip }); parts.push({ obj: tg, t: 2.2 + rotors.length * 0.25, from: [0, 2.0, 0] });
  }

  // ---- nave de electrolizadores
  const hall = new T.Group(); hall.position.set(3.2, 0, -2.0); g.add(hall);
  const fT = facadeTex(T); fT.repeat.set(2, 1); const fM = new T.MeshStandardMaterial({ map: fT, roughness: 0.5, metalness: 0.1 });
  const fS = facadeTex(T); fS.repeat.set(0.6, 1); const fMs = new T.MeshStandardMaterial({ map: fS, roughness: 0.5 });
  const rT = roofTex(T); rT.repeat.set(6, 1); const rM = new T.MeshStandardMaterial({ map: rT, roughness: 0.35, metalness: 0.7 });
  const body = new T.Mesh(new T.BoxGeometry(5.0, 0.7, 1.4), [fMs, fMs, rM, rM, fM, fM]); body.position.y = 0.35; hall.add(body);
  const lab = ctex(T, 512, 96, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = '#0e2a33'; x.font = 'bold 50px sans-serif'; x.textAlign = 'center'; x.fillText('H₂ ELECTROLYSIS', w / 2, 66); });
  const label = new T.Mesh(new T.PlaneGeometry(1.8, 0.34), new T.MeshBasicMaterial({ map: lab, transparent: true, depthWrite: false })); label.position.set(-1.2, 0.58, 0.705); hall.add(label);
  // monitor de techo (lucernario) y ventiladores
  const ridge = new T.Mesh(new T.BoxGeometry(4.6, 0.12, 0.4), [fMs, fMs, rM, rM, new T.MeshStandardMaterial({ color: 0x9fd8e6, roughness: 0.05, metalness: 0.9, emissive: 0x2a5a66, emissiveIntensity: 0.6 }), fMs]); ridge.position.y = 0.76; hall.add(ridge);
  const fans = [];
  const fanM = new T.MeshStandardMaterial({ color: 0x40484c, roughness: 0.5, metalness: 0.5 });
  for (let i = 0; i < 8; i++) {
    const x = -2.1 + i * 0.6; const ring = new T.Mesh(new T.CylinderGeometry(0.13, 0.13, 0.08, 16, 1, true), new T.MeshStandardMaterial({ color: 0xd0d6da, metalness: 0.6, roughness: 0.3, side: T.DoubleSide })); ring.position.set(x, 0.74, -0.48); hall.add(ring);
    const fan = new T.Group(); fan.position.set(x, 0.76, -0.48); hall.add(fan);
    for (let k = 0; k < 3; k++) { const b = new T.Mesh(new T.BoxGeometry(0.22, 0.008, 0.05), fanM); b.rotation.y = k * Math.PI / 3; fan.add(b); }
    fans.push(fan);
  }
  // pila de electrolizadores bajo marquesina (frente)
  const canopy = new T.Mesh(new T.BoxGeometry(4.4, 0.03, 0.55), rM); canopy.position.set(0.1, 0.45, 0.98); hall.add(canopy);
  for (const x of [-2.0, 2.2]) for (const z of [0.75, 1.22]) { const c = new T.Mesh(new T.BoxGeometry(0.04, 0.45, 0.04), legMat); c.position.set(x, 0.22, z); hall.add(c); }
  const stackM = new T.MeshStandardMaterial({ color: 0xd8e0e4, metalness: 0.85, roughness: 0.25 });
  const capM = new T.MeshStandardMaterial({ color: 0xff7361, roughness: 0.4, metalness: 0.3, emissive: 0xff7361, emissiveIntensity: 0.15 });
  const stacks = [];
  for (let i = 0; i < 9; i++) {
    const x = -1.85 + i * 0.47; const st = new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 0.42, 16), stackM); st.rotation.x = Math.PI / 2; st.position.set(x, 0.14, 0.98); hall.add(st);
    for (const dz of [-0.22, 0.22]) { const cp = new T.Mesh(new T.CylinderGeometry(0.105, 0.105, 0.04, 16), capM); cp.rotation.x = Math.PI / 2; cp.position.set(x, 0.14, 0.98 + dz); hall.add(cp); }
    const led = new T.Mesh(new T.SphereGeometry(0.018, 6, 5), new T.MeshBasicMaterial({ color: 0x5fe3ff })); led.position.set(x, 0.26, 1.21); hall.add(led); stacks.push(led);
  }
  // chimeneas de venteo de O2
  for (const x of [-2.3, 2.3]) { const v = new T.Mesh(new T.CylinderGeometry(0.035, 0.035, 0.6, 10), stackM); v.position.set(x, 1.0, -0.55); hall.add(v); }
  parts.push({ obj: hall, t: 3.4, from: [0, 1.5, 0] });

  // ---- tanques de hidrógeno (esferas) y amoníaco (cilindros) + torre de síntesis
  const tankM = new T.MeshStandardMaterial({ color: 0xf7f8f8, roughness: 0.28, metalness: 0.25, envMapIntensity: 1.1 });
  const bandM = new T.MeshStandardMaterial({ color: 0x168fa8, roughness: 0.4 });
  const tanks = [];
  for (const [x, z] of [[-0.3, 0.7], [0.8, 0.85], [1.9, 0.7]]) {
    const tg = new T.Group(); tg.position.set(x, 0, z); g.add(tg);
    const sph = new T.Mesh(new T.SphereGeometry(0.42, 32, 24), tankM); sph.position.y = 0.62; tg.add(sph);
    const bd = new T.Mesh(new T.TorusGeometry(0.42, 0.018, 8, 48), bandM); bd.rotation.x = Math.PI / 2; bd.position.y = 0.62; tg.add(bd);
    for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2; const l = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 0.62, 6), legMat); l.position.set(Math.cos(a) * 0.36, 0.31, Math.sin(a) * 0.36); tg.add(l); }
    const stair = new T.Mesh(new T.TorusGeometry(0.43, 0.008, 4, 40, Math.PI * 0.8), new T.MeshStandardMaterial({ color: 0xffcc59 })); stair.position.y = 0.62; stair.rotation.set(0.6, 0, 0.3); tg.add(stair);
    tanks.push(tg); parts.push({ obj: tg, t: 4.2 + tanks.length * 0.2 });
  }
  for (const [x, z] of [[4.0, 0.5], [4.0, 1.1]]) {
    const tg = new T.Group(); tg.position.set(x, 0, z); g.add(tg);
    const cyl = new T.Mesh(new T.CapsuleGeometry(0.2, 1.4, 8, 20), tankM); cyl.rotation.z = Math.PI / 2; cyl.position.y = 0.32; tg.add(cyl);
    for (const dx of [-0.5, 0, 0.5]) { const s = new T.Mesh(new T.BoxGeometry(0.06, 0.18, 0.3), legMat); s.position.set(dx, 0.09, 0); tg.add(s); }
    const bd = new T.Mesh(new T.CylinderGeometry(0.205, 0.205, 0.08, 20, 1, true), new T.MeshStandardMaterial({ color: 0xff7361, roughness: 0.4 })); bd.rotation.z = Math.PI / 2; bd.position.set(0.5, 0.32, 0); tg.add(bd);
    tanks.push(tg); parts.push({ obj: tg, t: 4.2 + tanks.length * 0.2 });
  }
  const tower = new T.Group(); tower.position.set(6.0, 0, 0.2); g.add(tower);
  { const t1 = new T.Mesh(new T.CylinderGeometry(0.16, 0.18, 1.6, 20), tankM); t1.position.y = 0.8; tower.add(t1);
    const t2 = new T.Mesh(new T.CylinderGeometry(0.1, 0.1, 1.1, 16), tankM); t2.position.set(0.38, 0.55, 0.1); tower.add(t2);
    for (let k = 0; k < 4; k++) { const ring = new T.Mesh(new T.TorusGeometry(0.2, 0.012, 6, 30), new T.MeshStandardMaterial({ color: 0xffcc59 })); ring.rotation.x = Math.PI / 2; ring.position.y = 0.35 + k * 0.38; tower.add(ring); }
    const lbl = ctex(T, 256, 64, (x, w, h) => { x.fillStyle = '#ff7361'; x.fillRect(0, 0, w, h); x.fillStyle = '#fff'; x.font = 'bold 44px sans-serif'; x.textAlign = 'center'; x.fillText('NH₃', w / 2, 48); });
    const lb = new T.Mesh(new T.CylinderGeometry(0.165, 0.165, 0.22, 20, 1, true), new T.MeshStandardMaterial({ map: lbl, roughness: 0.4 })); lb.position.y = 1.2; lb.rotation.y = -Math.PI / 2; tower.add(lb); }
  parts.push({ obj: tower, t: 5.0 });

  // ---- pantalán y buque amoniaquero
  const conc = new T.MeshStandardMaterial({ color: 0xbdb8ae, roughness: 0.8 });
  const jetty = new T.Group(); g.add(jetty);
  { const deck = new T.Mesh(new T.BoxGeometry(0.35, 0.06, 1.55), conc); deck.position.set(6.0, 0.06, 3.0); jetty.add(deck);
    const head = new T.Mesh(new T.BoxGeometry(1.4, 0.07, 0.35), conc); head.position.set(6.0, 0.065, 3.65); jetty.add(head);
    for (let k = 0; k < 6; k++) { const pl = new T.Mesh(new T.CylinderGeometry(0.025, 0.025, 0.5, 6), legMat); pl.position.set(6.0 + (k % 2 ? 0.12 : -0.12), -0.2, 2.7 + Math.floor(k / 2) * 0.45); jetty.add(pl); }
    const arm = new T.Mesh(new T.BoxGeometry(0.04, 0.45, 0.04), new T.MeshStandardMaterial({ color: 0xffcc59 })); arm.position.set(6.0, 0.3, 3.65); jetty.add(arm);
    const arm2 = new T.Mesh(new T.BoxGeometry(0.04, 0.04, 0.35), new T.MeshStandardMaterial({ color: 0xffcc59 })); arm2.position.set(6.0, 0.52, 3.8); jetty.add(arm2); }
  parts.push({ obj: jetty, t: 5.3 });
  const ship = new T.Group(); ship.position.set(5.0, -0.08, 4.3); g.add(ship);
  { const L = 4.4, B = 0.7;
    const lo = new T.Mesh(hullGeo(T, L, B, 0.16).geo, new T.MeshStandardMaterial({ color: 0xa3302a, roughness: 0.6 })); lo.position.y = -0.1; ship.add(lo);
    const up = hullGeo(T, L, B, 0.26); const hm = new T.Mesh(up.geo, new T.MeshStandardMaterial({ color: 0x1e5f74, roughness: 0.45, metalness: 0.3 })); hm.position.y = 0.06; ship.add(hm);
    const dk = new T.Mesh(shapeTop(T, up.shape), new T.MeshStandardMaterial({ color: 0x6f7a7e, roughness: 0.8 })); dk.position.y = 0.321; ship.add(dk);
    const sup = new T.Mesh(new T.BoxGeometry(0.3, 0.38, 0.6), tankM); sup.position.set(-L / 2 + 0.3, 0.51, 0); ship.add(sup);
    const win = new T.Mesh(new T.BoxGeometry(0.31, 0.05, 0.62), new T.MeshStandardMaterial({ color: 0x1c2b33, metalness: 0.6, roughness: 0.1 })); win.position.set(-L / 2 + 0.3, 0.64, 0); ship.add(win);
    const fun = new T.Mesh(new T.BoxGeometry(0.12, 0.2, 0.14), new T.MeshStandardMaterial({ color: 0xff7361 })); fun.position.set(-L / 2 + 0.12, 0.78, 0); ship.add(fun);
    for (let k = 0; k < 4; k++) { const tk = new T.Mesh(new T.CapsuleGeometry(0.17, 0.38, 6, 16), tankM); tk.rotation.z = Math.PI / 2; tk.position.set(-0.9 + k * 0.72, 0.45, 0); ship.add(tk); }
    const pipe = new T.Mesh(new T.BoxGeometry(L * 0.7, 0.03, 0.03), new T.MeshStandardMaterial({ color: 0xffcc59 })); pipe.position.set(0.25, 0.36, -0.22); ship.add(pipe);
    const manifold = new T.Mesh(new T.BoxGeometry(0.1, 0.12, 0.25), new T.MeshStandardMaterial({ color: 0xffcc59 })); manifold.position.set(0.2, 0.4, -0.25); ship.add(manifold); }
  parts.push({ obj: ship, t: 5.5, from: [-3, 0, 0] });

  // ---- carretera costera con camiones cisterna
  const roadT = ctex(T, 512, 32, (x, w, h) => { x.fillStyle = '#4a4744'; x.fillRect(0, 0, w, h); x.fillStyle = '#ffffff'; for (let i = 0; i < w; i += 32) x.fillRect(i, h / 2 - 1, 16, 2); x.fillStyle = '#ffcc59'; x.fillRect(0, 1, w, 1.5); x.fillRect(0, h - 2.5, w, 1.5); });
  roadT.repeat.set(4, 1);
  const road = new T.Mesh(new T.PlaneGeometry(16, 0.36), new T.MeshStandardMaterial({ map: roadT, roughness: 0.9 })); road.rotation.x = -Math.PI / 2; road.position.set(0, 0.006, 1.85); g.add(road);
  const trucks = [];
  for (let i = 0; i < 4; i++) {
    const tg = new T.Group(); const dir = i % 2 ? 1 : -1;
    const cab = new T.Mesh(new T.BoxGeometry(0.1, 0.09, 0.1), new T.MeshStandardMaterial({ color: i % 2 ? 0x168fa8 : 0xff7361, roughness: 0.4 })); cab.position.set(0.2, 0.07, 0); tg.add(cab);
    const tank = new T.Mesh(new T.CapsuleGeometry(0.045, 0.24, 4, 12), tankM); tank.rotation.z = Math.PI / 2; tank.position.set(-0.03, 0.08, 0); tg.add(tank);
    tg.rotation.y = dir > 0 ? 0 : Math.PI; tg.position.set(0, 0, 1.85 + (dir > 0 ? 0.09 : -0.09)); g.add(tg); trucks.push({ tg, dir, ph: i / 4 });
    parts.push({ obj: tg, t: 5.8 + i * 0.1 });
  }
  parts.push({ obj: road, t: 5.6, from: [0, 0.3, 0] });
  // ---- tuberías con flujo
  const Y = 0.09;
  const pipes = [
    // electricidad (oro): campo solar y aerogeneradores → nave
    flowPipe(T, [[-0.9, Y, -5.0], [-0.9, Y, -2.3], [0.6, Y, -2.3]], { color: 0xffcc59, r: 0.05, speed: 1.4 }),
    flowPipe(T, [[-0.9, Y, -0.4], [-0.9, Y, -1.8], [0.6, Y, -1.8]], { color: 0xffcc59, r: 0.05, speed: 1.4 }),
    flowPipe(T, [[1.0, Y, -4.7], [1.0, Y, -3.6], [7.4, Y, -3.6], [7.4, Y, -5.0]], { color: 0xffcc59, r: 0.045, speed: 1.4 }),
    flowPipe(T, [[3.2, Y, -3.6], [3.2, Y, -5.0]], { color: 0xffcc59, r: 0.045, speed: -1.4 }),
    flowPipe(T, [[5.4, Y, -3.6], [5.4, Y, -4.7]], { color: 0xffcc59, r: 0.045, speed: -1.4 }),
    flowPipe(T, [[4.2, Y, -3.6], [4.2, Y, -2.75]], { color: 0xffcc59, r: 0.055, speed: 1.4 }),
    // hidrógeno (cian): nave → esferas → síntesis
    flowPipe(T, [[1.2, 0.12, -0.45], [1.2, 0.12, 0.0], [-0.3, 0.12, 0.0], [-0.3, 0.12, 0.3]], { color: 0x5fe3ff, r: 0.055, speed: 1.0 }),
    flowPipe(T, [[0.8, 0.12, 0.0], [0.8, 0.12, 0.45]], { color: 0x5fe3ff, r: 0.045, speed: 1.0 }),
    flowPipe(T, [[1.9, 0.12, 0.0], [1.9, 0.12, 0.3]], { color: 0x5fe3ff, r: 0.045, speed: 1.0 }),
    flowPipe(T, [[1.2, 0.2, 0.0], [5.6, 0.2, 0.0], [5.6, 0.2, 0.2], [5.85, 0.2, 0.2]], { color: 0x5fe3ff, r: 0.05, speed: 1.0 }),
    // amoníaco (coral): síntesis → tanques → pantalán → buque
    flowPipe(T, [[6.0, 0.14, 0.4], [6.0, 0.14, 0.8], [4.85, 0.14, 0.8]], { color: 0xff7361, r: 0.05, speed: 1.0 }),
    flowPipe(T, [[4.85, 0.24, 1.1], [6.15, 0.24, 1.1], [6.15, 0.24, 2.25], [6.15, 0.13, 2.4], [6.15, 0.13, 3.6], [6.0, 0.52, 3.85]], { color: 0xff7361, r: 0.05, speed: 1.0, corner: 0.08 }),
  ];
  pipes.forEach((pp, i) => { g.add(pp.group); pp.pos = pp.base.geometry.index.count; });
  // soportes de tubería
  const sup = new T.InstancedMesh(new T.BoxGeometry(0.03, 0.1, 0.16), legMat, 60); let ns = 0;
  for (const pp of pipes) { const n = Math.floor(pp.len / 0.6); for (let k = 1; k < n && ns < 60; k++) { const pt = pp.curve.getPointAt(k / n); if (pt.y > 0.15) continue; M4.makeTranslation(pt.x, 0.05, pt.z); sup.setMatrixAt(ns++, M4); } }
  sup.count = ns; g.add(sup); const supT = 5.6;

  const build = shot === 'build';
  return { seek(t) {
    uT.value = t; wat.update(t);
    for (const ro of rotors) ro.rot.rotation.z = -(t * 1.6 + ro.ph);
    rotors.forEach((ro, i) => ro.tip.visible = ((t * 1.2 + i * 0.3) % 1) < 0.5);
    fans.forEach((f, i) => f.rotation.y = t * (6 + i % 3));
    stacks.forEach((s, i) => s.material.color.setHSL(0.53, 1, 0.45 + 0.25 * Math.max(0, Math.sin(t * 4 - i * 0.7))));
    ship.position.y = -0.08 + Math.sin(t * 0.9) * 0.008; ship.rotation.x = Math.sin(t * 0.7) * 0.01;
    for (const pp of pipes) pp.update(t);
    if (build) {
      reveal(parts, t, 0.55); sup.visible = t > supT + 0.6;
      // las tuberías se "dibujan" a lo largo de su recorrido
      pipes.forEach((pp, i) => { const u = ease(clamp((t - 5.6 - i * 0.08) / 1.2)); const n = Math.floor(pp.pos * u / 3) * 3; pp.base.geometry.setDrawRange(0, n); pp.flow.geometry.setDrawRange(0, n); pp.group.visible = n > 0; });
    }
    for (const tr of trucks) { const u = (tr.ph + t * 0.03) % 1; tr.tg.position.x = tr.dir > 0 ? -7.8 + u * 15.6 : 7.8 - u * 15.6; }
    // cámara
    if (shot === 'flow') {
      const u = t * 0.035; cam.position.set(-4.2 + t * 0.32, 3.8 + Math.sin(u) * 0.2, 7.0 - t * 0.04); cam.lookAt(0.2 + t * 0.36, 0.3, -1.4);
    } else {
      const a = (build ? -0.3 : -0.42) + t * 0.022, R = build ? 17.5 - t * 0.1 : 17;
      cam.position.set(Math.sin(a) * R, 8.6 - t * 0.04, Math.cos(a) * R - 0.6); cam.lookAt(0, 0.3, -1.1);
    }
  } };
}
