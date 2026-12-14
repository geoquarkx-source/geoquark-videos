// Campus de centros de datos de IA en la costa (NEOM): tres naves, una abierta (sin techo) con filas de racks y LEDs
// parpadeantes; refrigeración con agua de mar (tuberías azules de ida, coral de retorno, flujo animado), campo solar,
// subestación y línea de alta tensión.
// params: {shot: 'orbit' (por defecto) | 'inside' (dolly por un pasillo de racks) | 'cooling' (plano de las tuberías al mar)}
import { rng, ctex, water, slab, sandMat, flowPipe, ease, clamp } from './_neom.js';

function rackTex(T, emissive) {
  return ctex(T, 64, 256, (x, w, h) => {
    x.fillStyle = emissive ? '#000' : '#1b2127'; x.fillRect(0, 0, w, h);
    const r = rng(emissive ? 4 : 4);
    for (let j = 0; j < 16; j++) {
      const y = 6 + j * 15.5;
      if (!emissive) { x.fillStyle = '#2a323a'; x.fillRect(3, y, w - 6, 12); x.fillStyle = '#11161a'; for (let i = 8; i < w - 18; i += 4) x.fillRect(i, y + 3, 2, 6); x.fillStyle = '#9aa6b0'; x.fillRect(3, y, w - 6, 1); }
      const cols = ['#4dff9a', '#5fe3ff', '#4dff9a', '#ffcc59', '#5fe3ff'];
      for (let k = 0; k < 4; k++) { x.fillStyle = emissive ? cols[Math.floor(r() * cols.length)] : '#334'; x.fillRect(w - 16 + (k % 2) * 6, y + 2 + Math.floor(k / 2) * 5, 3, 3); }
    }
    if (!emissive) { x.fillStyle = '#0b0f12'; x.fillRect(0, 0, 3, h); x.fillRect(w - 3, 0, 3, h); }
  });
}
function wallTex(T) {
  return ctex(T, 512, 128, (x, w, h) => {
    x.fillStyle = '#dfe5e8'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < w; i += 24) { x.fillStyle = 'rgba(0,0,0,0.07)'; x.fillRect(i, 0, 2, h); }
    x.fillStyle = '#0e2a33'; x.fillRect(0, h * 0.78, w, h * 0.06);
    x.fillStyle = '#168fa8'; x.fillRect(0, h * 0.84, w, h * 0.04);
    for (let i = 40; i < w; i += 120) { x.fillStyle = '#9aa4aa'; x.fillRect(i, h * 0.35, 46, h * 0.43); x.fillStyle = '#6d777d'; for (let k = 0; k < 8; k++) x.fillRect(i + 2, h * 0.37 + k * 6, 42, 2); }
  });
}
function roofTex(T) {
  return ctex(T, 256, 256, (x, w, h) => { x.fillStyle = '#c5ccd0'; x.fillRect(0, 0, w, h); for (let i = 0; i < w; i += 8) { x.fillStyle = 'rgba(0,0,0,0.08)'; x.fillRect(i, 0, 2, h); } x.strokeStyle = 'rgba(0,0,0,0.25)'; x.lineWidth = 3; x.strokeRect(2, 2, w - 4, h - 4); });
}
function panelTex(T) {
  return ctex(T, 128, 128, (x, w, h) => {
    x.fillStyle = '#c9d2da'; x.fillRect(0, 0, w, h); x.fillStyle = '#0d2a5e'; x.fillRect(4, 4, w - 8, h - 8);
    x.strokeStyle = 'rgba(170,200,240,0.5)'; x.lineWidth = 1.2;
    for (let i = 1; i < 6; i++) { x.beginPath(); x.moveTo(4 + i * (w - 8) / 6, 4); x.lineTo(4 + i * (w - 8) / 6, h - 4); x.stroke(); }
    for (let j = 1; j < 10; j++) { x.beginPath(); x.moveTo(4, 4 + j * (h - 8) / 10); x.lineTo(w - 4, 4 + j * (h - 8) / 10); x.stroke(); }
  });
}

export async function build(T, scene, cam, p) {
  const shot = p.shot || 'orbit';
  scene.add(new T.HemisphereLight(0xd6ecff, 0x9a7448, 0.45));
  const g = new T.Group(); scene.add(g);
  const r = rng(77), M4 = new T.Matrix4(), V = new T.Vector3(), Q = new T.Quaternion(), S1 = new T.Vector3(1, 1, 1);
  const uT = { value: 0 };
  // ---- base
  const land = slab(T, 16, 0.9, 8, [[0, '#e2b57c'], [0.25, '#c48e55'], [0.6, '#9a6a40'], [1, '#5a3a22']], sandMat(T, 10)); land.position.set(0, -0.45, -1.8); g.add(land);
  const sea = slab(T, 16, 0.8, 2.8, [[0, '#2aa9c2'], [0.25, '#168fa8'], [1, '#0e2a33']]); sea.position.set(0, -0.48, 3.6); g.add(sea);
  const wat = water(T, 16, 2.8, { amp: 0.015, seg: 110 }); wat.mesh.position.set(0, -0.08, 3.6); g.add(wat.mesh);
  const shore = new T.Mesh(new T.BoxGeometry(16, 0.12, 0.3), sandMat(T, 4)); shore.position.set(0, -0.06, 2.25); shore.rotation.x = 0.35; g.add(shore);
  // explanada de hormigón del campus
  const padT = ctex(T, 512, 256, (x, w, h) => { x.fillStyle = '#a9a7a2'; x.fillRect(0, 0, w, h); const rr = rng(9); for (let i = 0; i < 1500; i++) { x.fillStyle = `rgba(0,0,0,${rr() * 0.05})`; x.fillRect(rr() * w, rr() * h, 3, 3); } x.strokeStyle = 'rgba(255,255,255,0.5)'; x.lineWidth = 2; for (let i = 0; i < w; i += 32) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, h); x.stroke(); } });
  const pad = new T.Mesh(new T.BoxGeometry(11.6, 0.04, 4.6), new T.MeshStandardMaterial({ map: padT, roughness: 0.85 })); pad.position.set(2.1, 0.02, -2.3); g.add(pad);

  // ---- naves
  const wT = wallTex(T); wT.repeat.set(3, 1); const wallM = new T.MeshStandardMaterial({ map: wT, roughness: 0.55, metalness: 0.15 });
  const wT2 = wallTex(T); wT2.repeat.set(1.6, 1); const wallM2 = new T.MeshStandardMaterial({ map: wT2, roughness: 0.55, metalness: 0.15 });
  const rfT = roofTex(T); rfT.repeat.set(3, 2); const roofM = new T.MeshStandardMaterial({ map: rfT, roughness: 0.5, metalness: 0.4 });
  const H = 0.62, Z0 = -3.9, Z1 = -1.1, ZC = (Z0 + Z1) / 2, D = Z1 - Z0;
  const halls = [[-3.6, -0.4], [0.2, 4.2], [4.6, 7.6]];
  const fans = [];
  const fanBlade = new T.BoxGeometry(0.2, 0.006, 0.04), fanM = new T.MeshStandardMaterial({ color: 0x30363a, roughness: 0.5, metalness: 0.5 });
  const chM = new T.MeshStandardMaterial({ color: 0xe6eaec, roughness: 0.45, metalness: 0.4 });
  const ringM = new T.MeshStandardMaterial({ color: 0x9aa4aa, roughness: 0.4, metalness: 0.6, side: T.DoubleSide });
  halls.forEach(([a, b], hi) => {
    const W = b - a, cx = (a + b) / 2;
    if (hi === 1) { const H = 0.42; // nave abierta: muros perimetrales sin techo
      const th = 0.06;
      for (const [w, d, x, z] of [[W, th, cx, Z0 + th / 2], [W, th, cx, Z1 - th / 2], [th, D, a + th / 2, ZC], [th, D, b - th / 2, ZC]]) {
        const m = new T.Mesh(new T.BoxGeometry(w, H, d), w > d ? wallM : wallM2); m.position.set(x, H / 2, z); g.add(m);
      }
      const cap = new T.MeshStandardMaterial({ color: 0xff7361, roughness: 0.5, emissive: 0xff7361, emissiveIntensity: 0.2 });
      for (const [w, d, x, z] of [[W + 0.02, 0.08, cx, Z0 + 0.03], [W + 0.02, 0.08, cx, Z1 - 0.03], [0.08, D, a + 0.03, ZC], [0.08, D, b - 0.03, ZC]]) { const m = new T.Mesh(new T.BoxGeometry(w, 0.025, d), cap); m.position.set(x, H + 0.012, z); g.add(m); }
      const floorT = ctex(T, 256, 256, (x, w, h) => { x.fillStyle = '#3a4248'; x.fillRect(0, 0, w, h); x.strokeStyle = '#2b3136'; x.lineWidth = 2; for (let i = 0; i < w; i += 16) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, h); x.stroke(); x.beginPath(); x.moveTo(0, i); x.lineTo(w, i); x.stroke(); } });
      floorT.repeat.set(W * 2, D * 2);
      const fl = new T.Mesh(new T.PlaneGeometry(W - 0.1, D - 0.1), new T.MeshLambertMaterial({ map: floorT })); fl.rotation.x = -Math.PI / 2; fl.position.set(cx, 0.045, ZC); g.add(fl);
    } else {
      const m = new T.Mesh(new T.BoxGeometry(W, H, D), [wallM2, wallM2, roofM, roofM, wallM, wallM]); m.position.set(cx, H / 2, ZC); g.add(m);
      // enfriadoras de techo con ventiladores que giran
      for (let i = 0; i < Math.floor(W / 0.5); i++) for (const z of [ZC - 0.7, ZC + 0.7]) {
        const x = a + 0.3 + i * 0.5; const box = new T.Mesh(new T.BoxGeometry(0.42, 0.08, 0.5), chM); box.position.set(x, H + 0.04, z); g.add(box);
        for (const dz of [-0.12, 0.12]) {
          const ring = new T.Mesh(new T.CylinderGeometry(0.1, 0.1, 0.03, 16, 1, true), ringM); ring.position.set(x, H + 0.095, z + dz); g.add(ring);
          const f = new T.Group(); f.position.set(x, H + 0.1, z + dz); g.add(f);
          for (let k = 0; k < 3; k++) { const bl = new T.Mesh(fanBlade, fanM); bl.rotation.y = k * Math.PI / 3; f.add(bl); } fans.push(f);
        }
      }
      // paneles solares en el techo, franja central
      const pv = new T.Mesh(new T.BoxGeometry(W - 0.3, 0.02, 0.5), new T.MeshStandardMaterial({ map: (() => { const t = panelTex(T); t.repeat.set(W * 2, 1); return t; })(), roughness: 0.3, metalness: 0.35 })); pv.position.set(cx, H + 0.02, ZC); g.add(pv);
    }
    // generadores de respaldo detrás
    for (let i = 0; i < 3; i++) { const gen = new T.Mesh(new T.BoxGeometry(0.4, 0.2, 0.22), new T.MeshStandardMaterial({ color: 0xd8dde0, roughness: 0.5 })); gen.position.set(a + 0.4 + i * (W - 0.8) / 2, 0.1, Z0 - 0.3); g.add(gen); }
  });
  // ---- interior de la nave abierta: racks
  const [ha, hb] = halls[1];
  const rkW = 0.085, rkH = 0.27, rkD = 0.13;
  const rkGeo = new T.BoxGeometry(rkW, rkH, rkD); // grupos: 0 +x,1 -x,2 +y,3 -y,4 +z,5 -z
  const front = new T.MeshLambertMaterial({ map: rackTex(T, false), emissiveMap: rackTex(T, true), emissive: 0xffffff, emissiveIntensity: 1.6 });
  front.onBeforeCompile = sh => {
    sh.uniforms.uT = uT;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nflat out float vPh;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvPh = fract(sin(float(gl_InstanceID) * 12.9898) * 43758.5453);');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uT; flat in float vPh;')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        float rw = floor(vEmissiveMapUv.y * 16.0), cl = floor(vEmissiveMapUv.x * 8.0);
        float sp = 2.0 + floor(fract(vPh * 7.0 + rw * 0.13) * 4.0) * 2.5;
        float hh = fract(sin(rw * 17.13 + cl * 3.71 + vPh * 91.7 + floor(uT * sp + vPh * 13.0) * 1.37) * 43758.5453);
        totalEmissiveRadiance *= 0.15 + 1.4 * step(0.42, hh);`);
  };
  const side = new T.MeshLambertMaterial({ color: 0x2a3238 });
  const rkMats = [side, side, new T.MeshLambertMaterial({ color: 0x2c343a }), side, front, front];
  const racks = []; const aisles = [];
  const nRow = Math.floor((hb - ha - 0.5) / rkW);
  const rowZ = []; { let z = Z0 + 0.36; for (let k = 0; k < 5; k++) { rowZ.push(z, z + rkD); if (k < 4) aisles.push(z + rkD * 2 + 0.11); z += rkD * 2 + 0.22; } }
  for (const z of rowZ) for (let i = 0; i < nRow; i++) { if (i === Math.floor(nRow / 2)) continue; racks.push([ha + 0.25 + rkW / 2 + i * rkW, rkH / 2 + 0.045, z + rkD / 2]); }
  if (shot === 'inside') { // solo las filas junto al pasillo de la cámara, de cerca a lejos (menos sobre-dibujado)
    const az = aisles[2]; const keep = racks.filter(q => Math.abs(q[2] - az) < 0.42); keep.sort((u, v) => (Math.abs(u[2] - az) - Math.abs(v[2] - az)) || (u[0] - v[0])); racks.length = 0; racks.push(...keep);
  }
  const rackIM = new T.InstancedMesh(rkGeo, rkMats, racks.length);
  racks.forEach((q, i) => { M4.makeTranslation(...q); rackIM.setMatrixAt(i, M4); }); g.add(rackIM);
  // pasillos fríos iluminados (franjas azul) y bandejas de cable
  const stripM = new T.MeshBasicMaterial({ color: 0x5fe3ff, transparent: true, opacity: 0.3, blending: T.AdditiveBlending, depthWrite: false });
  const trayM = new T.MeshStandardMaterial({ color: 0xffcc59, roughness: 0.5, metalness: 0.5 });
  const lightM = new T.MeshBasicMaterial({ color: 0xeaf8ff });
  for (const z of aisles) {
    const s = new T.Mesh(new T.PlaneGeometry(hb - ha - 0.5, 0.05), stripM); s.rotation.x = -Math.PI / 2; s.position.set((ha + hb) / 2, 0.05, z); g.add(s);
    const lb = new T.Mesh(new T.BoxGeometry(hb - ha - 0.6, 0.012, 0.025), lightM); lb.position.set((ha + hb) / 2, 0.47, z - 0.07); g.add(lb);
  }
  for (let k = 0; k < rowZ.length; k += 2) { const tr = new T.Mesh(new T.BoxGeometry(hb - ha - 0.5, 0.015, 0.08), trayM); tr.position.set((ha + hb) / 2, rkH + 0.11, rowZ[k] + rkD); g.add(tr); }

  // ---- refrigeración con agua de mar
  const pump = new T.Mesh(new T.BoxGeometry(1.0, 0.36, 0.6), [wallM2, wallM2, roofM, roofM, wallM2, wallM2]); pump.position.set(2.2, 0.18, 1.4); g.add(pump);
  const intake = new T.Mesh(new T.BoxGeometry(0.5, 0.25, 0.35), new T.MeshStandardMaterial({ color: 0xbdb8ae, roughness: 0.8 })); intake.position.set(1.2, -0.05, 3.3); g.add(intake);
  const outfall = new T.Mesh(new T.BoxGeometry(0.4, 0.2, 0.3), new T.MeshStandardMaterial({ color: 0xbdb8ae, roughness: 0.8 })); outfall.position.set(5.6, -0.07, 3.0); g.add(outfall);
  const cold = 0x4fd8ff, warm = 0xff7361, PY = 0.14;
  const pipes = [
    // toma de mar → bomba
    flowPipe(T, [[1.1, -0.02, 3.3], [1.1, PY, 2.6], [1.1, PY, 1.4], [1.7, PY, 1.4]], { color: cold, r: 0.07, speed: 0.9, corner: 0.2 }),
    flowPipe(T, [[1.35, -0.02, 3.3], [1.35, PY, 2.6], [1.35, PY, 1.6], [1.7, PY, 1.6]], { color: cold, r: 0.07, speed: 0.9, corner: 0.2 }),
    // bomba → colector frío → naves
    flowPipe(T, [[2.2, PY, 1.1], [2.2, PY, -0.55], [-2.0, PY, -0.55], [-2.0, PY, -1.1]], { color: cold, r: 0.065, speed: 1.1 }),
    flowPipe(T, [[2.2, PY, -0.55], [6.1, PY, -0.55], [6.1, PY, -1.1]], { color: cold, r: 0.065, speed: 1.1 }),
    flowPipe(T, [[2.2, PY, -0.55], [2.2, PY, -1.05], [2.2, 0.5, -1.25], [2.2, 0.5, -3.5]], { color: cold, r: 0.05, speed: 1.1, corner: 0.15 }),
    // dentro de la nave abierta: ramales sobre los pasillos fríos
    ...aisles.map(z => flowPipe(T, [[0.45, 0.5, z + 0.07], [3.95, 0.5, z + 0.07]], { color: cold, r: 0.022, speed: 0.8, spacing: 0.35 })),
    // retornos calientes → desagüe al mar
    flowPipe(T, [[-1.4, 0.26, -1.1], [-1.4, 0.26, -0.3], [4.9, 0.26, -0.3], [4.9, 0.26, 2.0], [5.5, 0.0, 2.9]], { color: warm, r: 0.065, speed: 1.1, corner: 0.2 }),
    flowPipe(T, [[5.4, 0.26, -1.1], [5.4, 0.26, -0.3]], { color: warm, r: 0.06, speed: 1.1 }),
    flowPipe(T, [[3.6, 0.26, -1.1], [3.6, 0.26, -0.3]], { color: warm, r: 0.06, speed: 1.1 }),
    flowPipe(T, [[5.0, 0.0, 2.9], [5.65, 0.0, 2.9]], { color: warm, r: 0.06, speed: 1.1 }),
  ];
  pipes.forEach(pp => g.add(pp.group));
  // pluma térmica tibia en el desagüe (anillos que se expanden)
  const plumes = [];
  for (let k = 0; k < 3; k++) { const m = new T.Mesh(new T.RingGeometry(0.85, 1, 48), new T.MeshBasicMaterial({ color: 0xff8a70, transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending })); m.rotation.x = -Math.PI / 2; m.position.set(5.6, -0.05, 3.25); g.add(m); plumes.push(m); }
  // soportes de tubería
  const supM = new T.MeshStandardMaterial({ color: 0x7d8a94, metalness: 0.6, roughness: 0.4 });
  const sup = new T.InstancedMesh(new T.BoxGeometry(0.04, 0.3, 0.04), supM, 80); let ns = 0;
  for (const pp of pipes) { if (pp.len < 1) continue; const n = Math.floor(pp.len / 0.55); for (let k = 1; k < n && ns < 80; k++) { const pt = pp.curve.getPointAt(k / n); if (pt.y < 0.08 || pt.y > 0.3 || pt.z > 2.2) continue; M4.compose(V.set(pt.x, pt.y / 2, pt.z), Q.identity(), new T.Vector3(1, pt.y / 0.3, 1)); sup.setMatrixAt(ns++, M4); } }
  sup.count = ns; g.add(sup);

  // ---- campo solar (izquierda, delante)
  const pMat = new T.MeshStandardMaterial({ map: panelTex(T), roughness: 0.3, metalness: 0.35, envMapIntensity: 0.7, emissive: 0x0a1a3a, emissiveIntensity: 0.4 });
  pMat.onBeforeCompile = sh => {
    sh.uniforms.uT = uT;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWp;').replace('#include <worldpos_vertex>', '#include <worldpos_vertex>\nvWp = (modelMatrix * instanceMatrix * vec4(transformed,1.0)).xyz;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uT; varying vec3 vWp;')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\nfloat band = vWp.x * 0.6 + vWp.z * 0.4 - (mod(uT * 1.4, 12.0) - 10.0);\ntotalEmissiveRadiance += vec3(1.0, 0.85, 0.5) * 0.8 * exp(-band * band * 6.0);');
  };
  const tilt = new T.Quaternion().setFromEuler(new T.Euler(0.55, 0, 0));
  const pList = []; for (let j = 0; j < 8; j++) for (let i = 0; i < 9; i++) pList.push([-7.4 + i * 0.44, 0.16, -1.0 + j * 0.42]);
  const pIM = new T.InstancedMesh(new T.BoxGeometry(0.42, 0.018, 0.34), pMat, pList.length); pList.forEach((q, i) => { M4.compose(V.set(...q), tilt, S1); pIM.setMatrixAt(i, M4); }); g.add(pIM);
  const lIM = new T.InstancedMesh(new T.BoxGeometry(0.025, 0.14, 0.025), supM, pList.length); pList.forEach((q, i) => { M4.makeTranslation(q[0], 0.07, q[2]); lIM.setMatrixAt(i, M4); }); g.add(lIM);
  pipes.push(flowPipe(T, [[-3.7, 0.06, 1.8], [-3.3, 0.06, 1.8], [-3.3, 0.06, -0.8], [-2.6, 0.06, -0.8], [-2.6, 0.06, -1.1]], { color: 0xffcc59, r: 0.035, speed: 1.4 })); g.add(pipes.at(-1).group);

  // ---- subestación y línea de alta tensión
  const trM = new T.MeshStandardMaterial({ color: 0x8e9aa2, roughness: 0.5, metalness: 0.5 });
  for (let i = 0; i < 4; i++) { const tr = new T.Mesh(new T.BoxGeometry(0.3, 0.26, 0.24), trM); tr.position.set(-6.6 + i * 0.5, 0.13, -4.6); g.add(tr); const fin = new T.Mesh(new T.BoxGeometry(0.34, 0.18, 0.04), new T.MeshStandardMaterial({ color: 0x5c666d })); fin.position.set(-6.6 + i * 0.5, 0.13, -4.46); g.add(fin); }
  const fence = new T.Mesh(new T.BoxGeometry(2.4, 0.12, 1.2), new T.MeshStandardMaterial({ color: 0x9aa4aa, wireframe: true })); fence.position.set(-5.85, 0.06, -4.6); g.add(fence);
  const steel = new T.MeshStandardMaterial({ color: 0xb8c0c6, roughness: 0.4, metalness: 0.7 });
  const pylonPos = [[-7.4, -5.4], [-4.6, -5.4], [-1.8, -5.4]];
  const arms = [];
  for (const [x, z] of pylonPos) {
    const pg = new T.Group(); pg.position.set(x, 0, z); g.add(pg);
    const hgt = 1.9;
    for (const [sx, sz] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { const a = new T.Vector3(sx * 0.16, 0, sz * 0.16), b = new T.Vector3(sx * 0.04, hgt, sz * 0.04); const l = new T.Mesh(new T.CylinderGeometry(0.012, 0.016, a.distanceTo(b), 5), steel); l.position.copy(a).add(b).multiplyScalar(0.5); l.lookAt(b); l.rotateX(Math.PI / 2); pg.add(l); }
    for (const y of [1.3, 1.7]) { const arm = new T.Mesh(new T.BoxGeometry(0.03, 0.03, 0.8), steel); arm.position.y = y; pg.add(arm); }
    for (let k = 0; k < 5; k++) { const y = 0.25 + k * 0.32; const w = 0.16 - y / hgt * 0.12; const xb = new T.Mesh(new T.BoxGeometry(w * 2, 0.01, 0.01), steel); xb.position.set(0, y, w); pg.add(xb); const xb2 = xb.clone(); xb2.position.z = -w; pg.add(xb2); }
    arms.push([x, z]);
  }
  const wireM = new T.MeshStandardMaterial({ color: 0x2a2f33, roughness: 0.6, metalness: 0.5 });
  for (const [y, dz] of [[1.3, -0.38], [1.3, 0.38], [1.7, -0.38], [1.7, 0.38]]) {
    const pts = [];
    const xs = [...pylonPos.map(q => q[0]), -0.6];
    for (let s = 0; s < xs.length - 1; s++) for (let k = 0; k <= 10; k++) { const u = k / 10; const yEnd = s === xs.length - 2 ? 0.62 + 0.1 : y; const yy = y + (yEnd - y) * u - Math.sin(u * Math.PI) * 0.15; pts.push(new T.Vector3(xs[s] + (xs[s + 1] - xs[s]) * u, yy, -5.4 + dz * (s === xs.length - 2 ? 1 - u * 0.6 : 1) + (s === xs.length - 2 ? u * 1.3 : 0))); }
    const w = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts), 80, 0.008, 4), wireM); g.add(w);
  }
  // luces de balizamiento
  const beacons = [];
  for (const [x, z] of [[-3.5, -3.8], [-0.5, -3.8], [7.5, -3.8], [7.5, -1.2], [-3.5, -1.2]]) { const b = new T.Mesh(new T.SphereGeometry(0.03, 8, 6), new T.MeshBasicMaterial({ color: 0xff4030 })); b.position.set(x, H + 0.06, z); g.add(b); beacons.push(b); }

  // ---- cámara
  const tgt = new T.Vector3();
  return { seek(t) {
    uT.value = t; wat.update(t);
    for (const pp of pipes) pp.update(t);
    fans.forEach((f, i) => f.rotation.y = t * (7 + (i % 4)));
    beacons.forEach((b, i) => b.visible = ((t * 0.9 + i * 0.17) % 1) < 0.45);
    plumes.forEach((m, k) => { const ph = (t * 0.25 + k / 3) % 1; m.scale.setScalar(0.2 + ph * 0.9); m.material.opacity = 0.45 * (1 - ph); });
    if (shot === 'inside') {
      const z = aisles[2]; const x = ha + 0.35 + t * 0.2;
      cam.position.set(x, 0.24 + Math.sin(t * 0.5) * 0.01, z); tgt.set(x + 1.2, 0.16, z + Math.sin(t * 0.3) * 0.04); cam.lookAt(tgt);
      cam.fov = 55; cam.updateProjectionMatrix();
    } else if (shot === 'cooling') {
      const a = 0.25 + t * 0.03; cam.position.set(3.0 + Math.sin(a) * 7, 3.6 - t * 0.04, 1.0 + Math.cos(a) * 7); cam.lookAt(2.6, 0.1, 0.2);
    } else {
      const a = -0.36 + t * 0.022, R = 15.2;
      cam.position.set(Math.sin(a) * R + 0.3, 8.8 - t * 0.04, Math.cos(a) * R - 1.4); cam.lookAt(0.3, 0.0, -1.3);
    }
  } };
}
