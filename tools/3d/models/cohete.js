// Cohete tipo Starship (acero inoxidable) con llama animada. params: {lift: metros/s de subida visual}
import { noiseTex } from './_util.js';
export function build(T, scene, cam, p) {
  const g = new T.Group(); scene.add(g);
  const steel = new T.MeshStandardMaterial({ color: 0xc9ced6, metalness: 1, roughness: 0.22, bumpMap: noiseTex(T, 256, 0.4, 3), bumpScale: 0.6 });
  const body = new T.Mesh(new T.CylinderGeometry(0.45, 0.45, 4.2, 48), steel); g.add(body);
  const nose = new T.Mesh(new T.SphereGeometry(0.45, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2), steel); nose.scale.y = 2.0; nose.position.y = 2.1; g.add(nose);
  const tile = new T.MeshStandardMaterial({ color: 0x1a1a1f, roughness: 0.8 });
  const heat = new T.Mesh(new T.CylinderGeometry(0.452, 0.452, 4.2, 48, 1, true, Math.PI * 0.35, Math.PI * 0.9), tile); g.add(heat);
  for (const s of [-1, 1]) { const fin = new T.Mesh(new T.BoxGeometry(0.06, 0.9, 0.5), steel); fin.position.set(s * 0.5, 1.6, 0); fin.rotation.z = s * 0.15; g.add(fin);
    const fin2 = fin.clone(); fin2.position.y = -1.6; fin2.scale.set(1, 1.2, 1.4); g.add(fin2); }
  const flameMat = new T.MeshBasicMaterial({ color: 0xff9a2e, transparent: true, opacity: 0.92, depthWrite: false });
  const flame = new T.Mesh(new T.ConeGeometry(0.38, 2.2, 32, 1, true), flameMat); flame.rotation.x = Math.PI; flame.position.y = -3.2; g.add(flame);
  const core = new T.Mesh(new T.ConeGeometry(0.2, 1.3, 24, 1, true), new T.MeshBasicMaterial({ color: 0xfff3c0, transparent: true, opacity: 0.95, depthWrite: false }));
  core.rotation.x = Math.PI; core.position.y = -2.8; g.add(core);
  const glow = new T.PointLight(0xffa040, 30, 8); glow.position.y = -3; g.add(glow);
  cam.position.set(0, -0.6, 13); cam.lookAt(0, 0, 0);
  const lift = p.lift ?? 0.0;
  return { seek(t) { g.rotation.y = t * 0.35; g.rotation.z = 0.12; g.position.y = -0.4 + lift * t;
    const f = 1 + 0.12 * Math.sin(t * 40) + 0.08 * Math.sin(t * 67); flame.scale.set(f, f * (1.1 + 0.1 * Math.sin(t * 23)), f); core.scale.set(1, f, 1); glow.intensity = 25 + 10 * Math.sin(t * 31); } };
}
