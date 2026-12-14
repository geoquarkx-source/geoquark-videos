// Petrolero VLCC sobre un disco de mar: casco negro/rojo, superestructura blanca a popa, tuberías de cubierta,
// manifold y grúas. 'sail': navega (agua y estela en movimiento), cámara en órbita lenta.
// 'blocked': detenido frente a una barrera de boyas rojas con luz de advertencia pulsante (Ormuz cerrado) y otros
// petroleros esperando detrás.
// params: {shot: 'sail' (por defecto) | 'blocked'}
import { rng, ctex, water, hullGeo, shapeTop, clamp } from './_neom.js';

function buildTanker(T, L, B) {
  const s = new T.Group();
  const black = new T.MeshStandardMaterial({ color: 0x17181c, roughness: 0.45, metalness: 0.3 });
  const red = new T.MeshStandardMaterial({ color: 0x9e2b25, roughness: 0.55, metalness: 0.2 });
  const deckM = new T.MeshStandardMaterial({ color: 0x7a2c26, roughness: 0.75, metalness: 0.1 });
  const white = new T.MeshStandardMaterial({ color: 0xf2f2ee, roughness: 0.4, metalness: 0.1 });
  const lo = new T.Mesh(hullGeo(T, L, B, 0.36, 0.13).geo, red); lo.position.y = -0.3; s.add(lo);
  const up = hullGeo(T, L, B, 0.44, 0.13); const hm = new T.Mesh(up.geo, black); hm.position.y = 0.06; s.add(hm);
  const deck = new T.Mesh(shapeTop(T, up.shape), deckM); deck.position.y = 0.501; s.add(deck);
  // borda blanca fina y marcas de calado
  const rail = new T.Mesh(hullGeo(T, L * 1.001, B * 1.006, 0.025, 0.13).geo, white); rail.position.y = 0.455; s.add(rail);
  // castillo de proa
  const fc = hullGeo(T, L * 0.16, B * 0.98, 0.12, 0.75); const fcm = new T.Mesh(fc.geo, black); fcm.position.set(L * 0.42, 0.5, 0); s.add(fcm);
  const fcd = new T.Mesh(shapeTop(T, fc.shape), deckM); fcd.position.set(L * 0.42, 0.621, 0); s.add(fcd);
  // tuberías longitudinales
  const pipeCols = [0xd9dcdc, 0xd9dcdc, 0x168fa8, 0xd9dcdc, 0xffcc59, 0xd9dcdc];
  const x0 = -L / 2 + 1.45, x1 = L * 0.33;
  pipeCols.forEach((c, i) => { const p = new T.Mesh(new T.CylinderGeometry(0.028, 0.028, x1 - x0, 10), new T.MeshStandardMaterial({ color: c, roughness: 0.35, metalness: 0.5 })); p.rotation.z = Math.PI / 2; p.position.set((x0 + x1) / 2, 0.56, -0.2 + i * 0.075); s.add(p); });
  // pasarela central elevada
  const cw = new T.Mesh(new T.BoxGeometry(x1 - x0, 0.02, 0.1), new T.MeshStandardMaterial({ color: 0x3a8a5a, roughness: 0.6 })); cw.position.set((x0 + x1) / 2, 0.68, 0.32); s.add(cw);
  const posts = new T.InstancedMesh(new T.BoxGeometry(0.02, 0.17, 0.02), white, 40); const M4 = new T.Matrix4();
  for (let i = 0; i < 40; i++) { M4.makeTranslation(x0 + (i % 20) * (x1 - x0) / 19, 0.59, 0.28 + Math.floor(i / 20) * 0.08); posts.setMatrixAt(i, M4); } s.add(posts);
  // tapas de tanques (domos) en cuadrícula
  const domes = new T.InstancedMesh(new T.CylinderGeometry(0.06, 0.07, 0.05, 12), new T.MeshStandardMaterial({ color: 0x8a8d90, roughness: 0.5, metalness: 0.4 }), 36); let k = 0;
  for (let i = 0; i < 12; i++) for (const z of [-0.55, -0.4, 0.55]) { M4.makeTranslation(x0 + 0.2 + i * (x1 - x0 - 0.4) / 11, 0.53, z); domes.setMatrixAt(k++, M4); } s.add(domes);
  // manifold transversal y grúas de mangueras
  const yel = new T.MeshStandardMaterial({ color: 0xffcc59, roughness: 0.4, metalness: 0.4 });
  for (let i = 0; i < 4; i++) { const m = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, B * 0.92, 10), new T.MeshStandardMaterial({ color: 0xd9dcdc, roughness: 0.35, metalness: 0.5 })); m.rotation.x = Math.PI / 2; m.position.set(-0.25 + i * 0.12, 0.6, 0); s.add(m);
    for (const z of [-B * 0.44, B * 0.44]) { const v = new T.Mesh(new T.BoxGeometry(0.06, 0.06, 0.06), yel); v.position.set(-0.25 + i * 0.12, 0.6, z); s.add(v); } }
  for (const z of [-0.55, 0.55]) { const post = new T.Mesh(new T.CylinderGeometry(0.035, 0.04, 0.5, 8), yel); post.position.set(0.35, 0.75, z); s.add(post); const jib = new T.Mesh(new T.BoxGeometry(0.9, 0.04, 0.04), yel); jib.position.set(0.0, 0.97, z); jib.rotation.z = 0.25; s.add(jib); }
  // superestructura a popa
  const winT = ctex(T, 128, 128, (x, w, h) => { x.fillStyle = '#f2f2ee'; x.fillRect(0, 0, w, h); x.fillStyle = '#26343c'; for (let j = 0; j < 5; j++) for (let i = 0; i < 8; i++) x.fillRect(6 + i * 15, 10 + j * 24, 9, 9); x.fillStyle = 'rgba(0,0,0,0.12)'; for (let j = 1; j < 5; j++) x.fillRect(0, j * 24 + 2, w, 2); });
  const winM = new T.MeshStandardMaterial({ map: winT, roughness: 0.45 });
  const sx = -L / 2 + 0.75;
  const blk = new T.Mesh(new T.BoxGeometry(0.85, 0.95, B * 0.78), [winM, winM, white, white, winM, winM]); blk.position.set(sx, 0.5 + 0.475, 0); s.add(blk);
  const brd = new T.Mesh(new T.BoxGeometry(0.62, 0.16, B * 1.02), [white, white, white, white, white, white]); brd.position.set(sx + 0.05, 1.53, 0); s.add(brd);
  const glass = new T.Mesh(new T.BoxGeometry(0.635, 0.07, B * 0.98), new T.MeshStandardMaterial({ color: 0x10202a, roughness: 0.08, metalness: 0.8 })); glass.position.set(sx + 0.05, 1.55, 0); s.add(glass);
  const roof = new T.Mesh(new T.BoxGeometry(0.5, 0.03, B * 0.6), white); roof.position.set(sx + 0.02, 1.625, 0); s.add(roof);
  const mast = new T.Mesh(new T.CylinderGeometry(0.015, 0.02, 0.5, 8), white); mast.position.set(sx, 1.88, 0); s.add(mast);
  const radar = new T.Mesh(new T.BoxGeometry(0.03, 0.02, 0.32), new T.MeshStandardMaterial({ color: 0x222222 })); radar.position.set(sx, 1.97, 0); s.add(radar);
  const fun = new T.Mesh(new T.BoxGeometry(0.32, 0.58, 0.44), white); fun.position.set(sx - 0.45, 1.2, 0); s.add(fun);
  const band = new T.Mesh(new T.BoxGeometry(0.33, 0.1, 0.45), new T.MeshStandardMaterial({ color: 0xff7361, roughness: 0.4 })); band.position.set(sx - 0.45, 1.33, 0); s.add(band);
  const top = new T.Mesh(new T.BoxGeometry(0.33, 0.07, 0.45), black); top.position.set(sx - 0.45, 1.5, 0); s.add(top);
  // botes salvavidas naranjas
  for (const z of [-B * 0.42, B * 0.42]) { const lb = new T.Mesh(new T.CapsuleGeometry(0.05, 0.22, 4, 8), new T.MeshStandardMaterial({ color: 0xff7a1a, roughness: 0.5 })); lb.rotation.z = Math.PI / 2; lb.position.set(sx - 0.1, 0.92, z); s.add(lb); }
  // luces de navegación
  const portL = new T.Mesh(new T.SphereGeometry(0.025, 8, 6), new T.MeshBasicMaterial({ color: 0xff3030 })); portL.position.set(sx + 0.05, 1.58, B * 0.52); s.add(portL);
  const stbL = new T.Mesh(new T.SphereGeometry(0.025, 8, 6), new T.MeshBasicMaterial({ color: 0x30ff70 })); stbL.position.set(sx + 0.05, 1.58, -B * 0.52); s.add(stbL);
  const mastL = new T.Mesh(new T.SphereGeometry(0.025, 8, 6), new T.MeshBasicMaterial({ color: 0xffffff })); mastL.position.set(sx, 2.14, 0); s.add(mastL);
  const fm = new T.Mesh(new T.CylinderGeometry(0.012, 0.015, 0.5, 6), white); fm.position.set(L * 0.44, 0.88, 0); s.add(fm);
  return { group: s, mastL, radar };
}

export async function build(T, scene, cam, p) {
  const shot = p.shot || 'sail', blocked = shot === 'blocked';
  scene.add(new T.HemisphereLight(0xd6ecff, 0x305060, 0.5));
  const g = new T.Group(); scene.add(g);
  const RAD = blocked ? 7.2 : 5.8;
  // ---- disco de mar
  const sideT = ctex(T, 16, 128, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#2aa9c2'); gr.addColorStop(0.2, '#168fa8'); gr.addColorStop(1, '#0e2a33'); x.fillStyle = gr; x.fillRect(0, 0, w, h); });
  sideT.wrapS = sideT.wrapT = T.ClampToEdgeWrapping;
  const disc = new T.Mesh(new T.CylinderGeometry(RAD, RAD, 0.9, 128, 1, false), [new T.MeshStandardMaterial({ map: sideT, roughness: 0.4, metalness: 0.1 }), new T.MeshStandardMaterial({ visible: false }), new T.MeshStandardMaterial({ color: 0x0b1a20 })]);
  disc.position.y = -0.46; g.add(disc);
  const wat = water(T, 0, 0, { radius: RAD, amp: blocked ? 0.02 : 0.03, seg: 90, color: 0x0f6f88, tile: 3.2 }); wat.mesh.position.y = -0.0; g.add(wat.mesh);
  const lip = new T.Mesh(new T.TorusGeometry(RAD, 0.025, 8, 160), new T.MeshStandardMaterial({ color: 0xdfe6ec, metalness: 1, roughness: 0.15 })); lip.rotation.x = Math.PI / 2; lip.position.y = -0.01; g.add(lip);

  // ---- petrolero
  const L = 8.4, B = 1.5;
  const tk = buildTanker(T, L, B); const ship = tk.group; g.add(ship);
  ship.position.x = blocked ? -0.8 : 1.1;
  // estela: máscara en V fija + espuma que se desplaza
  const foam = ctex(T, 256, 256, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = 'rgba(255,255,255,0.3)'; x.fillRect(0, 0, w, h); const r = rng(8); for (let i = 0; i < 1800; i++) { x.fillStyle = `rgba(255,255,255,${0.25 + r() * 0.6})`; x.beginPath(); x.arc(r() * w, r() * h, 0.6 + r() * 2.4, 0, 7); x.fill(); } }, false);
  const mask = ctex(T, 256, 128, (x, w, h) => {
    x.fillStyle = '#000'; x.fillRect(0, 0, w, h);
    for (let i = 0; i < w; i++) { const u = i / w; // u=0 lejos, u=1 junto a la popa
      const spread = 0.06 + (1 - u) * 0.42, a = Math.pow(u, 0.8);
      for (const sgn of [-1, 1]) { const gy = h * (0.5 + sgn * spread); const gr = x.createLinearGradient(0, gy - 10, 0, gy + 10); gr.addColorStop(0, 'rgba(255,255,255,0)'); gr.addColorStop(0.5, `rgba(255,255,255,${Math.min(1, a * 1.3)})`); gr.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = gr; x.fillRect(i, gy - 10, 1, 20); }
      const cg = x.createLinearGradient(0, h * 0.5 - h * spread * 0.45, 0, h * 0.5 + h * spread * 0.45); cg.addColorStop(0, 'rgba(255,255,255,0)'); cg.addColorStop(0.5, `rgba(255,255,255,${a * 0.95})`); cg.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = cg; x.fillRect(i, h * 0.5 - h * spread * 0.45, 1, h * spread * 0.9);
    }
  }, false);
  mask.wrapS = mask.wrapT = T.ClampToEdgeWrapping; foam.repeat.set(3, 1.5);
  const wakeM = new T.MeshBasicMaterial({ color: 0xeafcff, map: foam, alphaMap: mask, transparent: true, depthWrite: false, opacity: 1 });
  const wakeLen = RAD - L / 2 + 1.3;
  const wk = new T.Mesh(new T.PlaneGeometry(wakeLen, 3.6), wakeM); wk.rotation.x = -Math.PI / 2; wk.position.set(ship.position.x - L / 2 - wakeLen / 2 + 0.1, 0.02, 0); g.add(wk);
  // ola de proa y espuma a lo largo del casco
  const bowT = ctex(T, 256, 64, (x, w, h) => { x.clearRect(0, 0, w, h); const r = rng(2); for (let i = 0; i < 900; i++) { const u = r(); x.fillStyle = `rgba(255,255,255,${(1 - u * 0.7) * 0.95})`; x.beginPath(); x.arc(w * (1 - u * u), h * (0.5 + (r() - 0.5) * 0.9 * (0.3 + u)), 1 + r() * 2.4, 0, 7); x.fill(); } });
  const bowM = new T.MeshBasicMaterial({ map: bowT, transparent: true, depthWrite: false, opacity: 0.85 });
  const sideFoam = [];
  for (const sz of [-1, 1]) { const m = new T.Mesh(new T.PlaneGeometry(L * 0.95, 0.4), bowM); m.rotation.x = -Math.PI / 2; m.position.set(ship.position.x + 0.2, 0.015, sz * (B / 2 + 0.12)); if (sz < 0) m.scale.y = -1; g.add(m); sideFoam.push(m); }
  const parts = [wk, ...sideFoam];
  if (blocked) parts.forEach(m => m.visible = false);

  // ---- barrera de boyas (blocked)
  const buoys = [], ropes = []; let warn = null, halo = null, wl = null, others = [];
  if (blocked) {
    const bx = L / 2 + 1.4 - 0.8;
    const redM = new T.MeshStandardMaterial({ color: 0xe0241b, roughness: 0.4, metalness: 0.1, emissive: 0x400000, emissiveIntensity: 0.3 });
    const whM = new T.MeshStandardMaterial({ color: 0xf4f4f4, roughness: 0.4 });
    const N = 13;
    for (let i = 0; i < N; i++) {
      const z = -4.2 + i * 8.4 / (N - 1), big = i === Math.floor(N / 2);
      const b = new T.Group(); b.position.set(bx + Math.sin(i * 0.9) * 0.12, 0, z); g.add(b);
      const sc = big ? 1.8 : 1;
      const body = new T.Mesh(new T.CylinderGeometry(0.13 * sc, 0.16 * sc, 0.26 * sc, 20), redM); body.position.y = 0.06 * sc; b.add(body);
      const bd = new T.Mesh(new T.CylinderGeometry(0.135 * sc, 0.14 * sc, 0.06 * sc, 20), whM); bd.position.y = 0.12 * sc; b.add(bd);
      const cone = new T.Mesh(new T.ConeGeometry(0.1 * sc, 0.16 * sc, 16), redM); cone.position.y = 0.27 * sc; b.add(cone);
      if (big) {
        const mast = new T.Mesh(new T.CylinderGeometry(0.015, 0.015, 0.5, 6), whM); mast.position.y = 0.6; b.add(mast);
        const xm = new T.Mesh(new T.BoxGeometry(0.28, 0.05, 0.05), new T.MeshStandardMaterial({ color: 0xffcc59 })); xm.position.y = 0.78; xm.rotation.y = Math.PI / 2; b.add(xm);
        const xm2 = xm.clone(); xm2.rotation.set(0, Math.PI / 2, Math.PI / 2); b.add(xm2);
        warn = new T.Mesh(new T.SphereGeometry(0.075, 16, 12), new T.MeshBasicMaterial({ color: 0xff2a1a, toneMapped: false })); warn.position.y = 0.9; b.add(warn);
        const hT = ctex(T, 128, 128, (x, w, h) => { const gr = x.createRadialGradient(64, 64, 0, 64, 64, 64); gr.addColorStop(0, 'rgba(255,80,60,1)'); gr.addColorStop(0.25, 'rgba(255,50,30,0.5)'); gr.addColorStop(1, 'rgba(255,0,0,0)'); x.fillStyle = gr; x.fillRect(0, 0, w, h); });
        halo = new T.Sprite(new T.SpriteMaterial({ map: hT, transparent: true, depthWrite: false, blending: T.AdditiveBlending, toneMapped: false })); halo.position.y = 0.9; halo.scale.setScalar(1.4); b.add(halo);
        wl = new T.PointLight(0xff3020, 3, 5, 1.5); wl.position.y = 0.9; b.add(wl);
      } else {
        const lamp = new T.Mesh(new T.SphereGeometry(0.03, 8, 6), new T.MeshBasicMaterial({ color: 0xff5a40, toneMapped: false })); lamp.position.y = 0.36; b.add(lamp); b.userData.lamp = lamp;
      }
      buoys.push({ b, ph: i * 0.7, top: 0.12 * sc });
    }
    const ropeM = new T.MeshStandardMaterial({ color: 0xffcc59, roughness: 0.6 });
    for (let i = 0; i < N - 1; i++) { const c = new T.Mesh(new T.CylinderGeometry(0.018, 0.018, 1, 6), ropeM); g.add(c); ropes.push(c); }
    // otros petroleros esperando
    for (const [x, z, sc, ry] of [[-2.6, -4.6, 0.42, 0.12], [-3.4, 3.9, 0.36, -0.1]]) {
      const o = buildTanker(T, L, B).group; o.scale.setScalar(sc); o.position.set(x, 0, z); o.rotation.y = ry; g.add(o); others.push({ o, ph: x });
    }
  }

  const tgt = new T.Vector3(), A = new T.Vector3(), Bv = new T.Vector3();
  return { seek(t) {
    wat.update(blocked ? t * 0.4 : t);
    if (!blocked) wat.mat.normalMap.offset.x = -t * 0.06; // el agua corre hacia popa: sensación de avance
    // cabeceo y balanceo
    ship.position.y = Math.sin(t * 0.7) * 0.025; ship.rotation.z = Math.sin(t * 0.55) * 0.008; ship.rotation.x = Math.sin(t * 0.43 + 1) * 0.012;
    tk.radar.rotation.y = t * 2.5; tk.mastL.visible = (t % 1.5) < 0.2;
    if (!blocked) { foam.offset.x = -t * 0.35; bowT.offset.x = -t * 0.25; }
    if (blocked) {
      const pulse = 0.5 + 0.5 * Math.sin(t * Math.PI * 1.6); const k = Math.pow(pulse, 2);
      warn.material.color.setRGB(1, 0.16 + 0.2 * k, 0.1); warn.scale.setScalar(0.85 + 0.35 * k); halo.material.opacity = 0.25 + 0.75 * k; halo.scale.setScalar(1.0 + 1.2 * k); wl.intensity = 0.5 + 5 * k;
      buoys.forEach(({ b, ph }) => { b.position.y = Math.sin(t * 1.3 + ph) * 0.03; b.rotation.x = Math.sin(t * 1.1 + ph) * 0.08; b.rotation.z = Math.cos(t * 0.9 + ph) * 0.08; if (b.userData.lamp) b.userData.lamp.visible = ((t * 0.8 + ph * 0.1) % 1) < 0.5; });
      ropes.forEach((c, i) => { const a = buoys[i], bb = buoys[i + 1]; A.copy(a.b.position).y += a.top; Bv.copy(bb.b.position).y += bb.top; c.position.copy(A).add(Bv).multiplyScalar(0.5); c.scale.y = A.distanceTo(Bv); c.lookAt(Bv); c.rotateX(Math.PI / 2); });
      others.forEach(({ o, ph }) => { o.position.y = Math.sin(t * 0.6 + ph) * 0.015; });
      // cámara: delante de la barrera, mirando al petrolero detenido
      const a = 0.6 - t * 0.02; const R = 10.8 - t * 0.06;
      cam.position.set(Math.cos(a) * R + 0.6, 2.1 + t * 0.02, Math.sin(a) * R); tgt.set(0.4, 0.55, -0.2); cam.lookAt(tgt);
    } else {
      const a = 1.1 + t * 0.03, R = 13.4;
      cam.position.set(Math.cos(a) * R + 0.4, 5.5 + Math.sin(t * 0.2) * 0.3, Math.sin(a) * R); cam.lookAt(0.4, -0.25, 0);
    }
  } };
}
