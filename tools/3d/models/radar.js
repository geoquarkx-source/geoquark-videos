// Radar de alerta temprana tipo AN/FPS-132 (Pituffik): edificio piramidal truncado con dos caras de antena
// octogonales que brillan, sobre una base nevada con montañas de hielo; un haz de barrido sale de la antena.
// params: {spin, beam}
import { noiseTex } from './_util.js';
export function build(T, scene, cam, p) {
  const g = new T.Group(); scene.add(g);
  const snowN = noiseTex(T, 256, 0.6, 11);
  const snow = new T.MeshStandardMaterial({ color: 0x9fb4cc, roughness: 1.0, metalness: 0, bumpMap: snowN, bumpScale: 1.5 });
  const ice = new T.MeshStandardMaterial({ color: 0xa9dcf5, roughness: 0.15, metalness: 0.1, transparent: true, opacity: 0.92, bumpMap: snowN, bumpScale: 0.8 });
  // base: disco nevado
  const ground = new T.Mesh(new T.CylinderGeometry(3.2, 3.4, 0.35, 64, 1), snow); ground.position.y = -0.95; g.add(ground);
  // montañitas de hielo
  let s = 5; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 9; i++) {
    const a = r() * Math.PI * 2, d = 2.0 + r() * 0.9, h = 0.4 + r() * 0.9;
    const m = new T.Mesh(new T.ConeGeometry(0.35 + r() * 0.35, h, 5 + (i % 3)), i % 2 ? ice : snow);
    m.position.set(Math.cos(a) * d, -0.78 + h / 2, Math.sin(a) * d); m.rotation.y = r() * 3; if (Math.sin(a) < -0.15) g.add(m);
  }
  // edificio: pirámide truncada de 4 caras (dos con antena)
  const wall = new T.MeshStandardMaterial({ color: 0xc8ced8, roughness: 0.55, metalness: 0.25, bumpMap: noiseTex(T, 128, 0.3, 3), bumpScale: 0.6 });
  const bld = new T.Mesh(new T.CylinderGeometry(0.75, 1.25, 1.4, 4, 1), wall); bld.rotation.y = Math.PI / 4; bld.position.y = -0.08; g.add(bld);
  const roof = new T.Mesh(new T.BoxGeometry(1.08, 0.06, 1.08), wall); roof.position.y = 0.64; g.add(roof);
  // caras de antena: octógonos con rejilla emisiva
  const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d');
  x.fillStyle = '#06222e'; x.fillRect(0, 0, 256, 256); x.fillStyle = '#5ff0ff';
  for (let i = 0; i < 24; i++) for (let j = 0; j < 24; j++) x.fillRect(4 + i * 10.4, 4 + j * 10.4, 5, 5);
  const tex = new T.CanvasTexture(c); tex.colorSpace = T.SRGBColorSpace;
  const arrM = new T.MeshStandardMaterial({ map: tex, emissiveMap: tex, emissive: 0x44e0ff, emissiveIntensity: 0.9, metalness: 0.6, roughness: 0.3 });
  const tilt = Math.atan2(0.354, 1.4);
  for (const ang of [0, Math.PI / 2]) {
    const f = new T.Mesh(new T.CircleGeometry(0.46, 8), arrM);
    const piv = new T.Group(); piv.rotation.y = ang; g.add(piv);
    f.position.set(0, -0.12, 0.735); f.rotation.x = -tilt; f.rotation.z = Math.PI / 8;
    piv.add(f);
  }
  // ondas de radar: anillos que salen de la cara frontal
  const rings = [];
  const rp = new T.Group(); rp.position.set(0, -0.12, 0.74); rp.rotation.x = -tilt; g.add(rp);
  for (let i = 0; i < 4; i++) {
    const m = new T.MeshBasicMaterial({ color: 0x7ff7ff, transparent: true, opacity: 0, blending: T.AdditiveBlending, depthWrite: false });
    const ring = new T.Mesh(new T.TorusGeometry(1, 0.025, 8, 64), m); rp.add(ring); rings.push(ring);
  }
  // luz fría
  const pl = new T.PointLight(0x66eeff, 6, 6); pl.position.set(0, 0.5, 1.8); g.add(pl);
  cam.position.set(0, 3.0, 10.2); cam.lookAt(0, -0.2, 0);
  const spin = p.spin ?? 0.25, beamOn = p.beam ?? 1;
  return { seek(t) {
    g.rotation.y = -0.3 + t * spin;
    arrM.emissiveIntensity = 0.7 + 0.5 * Math.abs(Math.sin(t * 3));
    rings.forEach((r, i) => { const ph = ((t * 0.6 + i / 4) % 1); r.scale.setScalar(0.4 + ph * 2.6); r.position.z = ph * 2.2; r.material.opacity = beamOn * 0.9 * (1 - ph) * Math.min(1, t * 2); });
  } };
}
