// Satélite: cuerpo con aislante dorado arrugado, paneles con celdas, antena parabólica. params: {spin}
import { noiseTex, gridTex } from './_util.js';
export function build(T, scene, cam, p) {
  const g = new T.Group(); scene.add(g);
  const crinkle = noiseTex(T, 256, 1.0, 7);
  const gold = new T.MeshStandardMaterial({ color: 0xe0a83a, metalness: 1, roughness: 0.28, bumpMap: crinkle, bumpScale: 2.5 });
  g.add(new T.Mesh(new T.BoxGeometry(1.0, 1.2, 1.0, 1, 1, 1), gold));
  const cells = new T.MeshStandardMaterial({ map: gridTex(T, 256, 6), metalness: 0.5, roughness: 0.2, emissive: 0x061436 });
  const frame = new T.MeshStandardMaterial({ color: 0xd5dce6, metalness: 0.9, roughness: 0.3 });
  for (const s of [-1, 1]) {
    const arm = new T.Mesh(new T.CylinderGeometry(0.04, 0.04, 0.6, 12), frame); arm.rotation.z = Math.PI / 2; arm.position.x = s * 0.8; g.add(arm);
    for (let k = 0; k < 3; k++) { const pan = new T.Mesh(new T.BoxGeometry(0.62, 1.1, 0.04), cells); pan.position.x = s * (1.45 + k * 0.66); g.add(pan); }
  }
  const dish = new T.Mesh(new T.SphereGeometry(0.45, 40, 16, 0, Math.PI * 2, 0, Math.PI / 3.2), new T.MeshStandardMaterial({ color: 0xf2f2f2, metalness: 0.2, roughness: 0.35, side: T.DoubleSide }));
  dish.rotation.x = Math.PI; dish.position.y = 1.0; g.add(dish);
  const ant = new T.Mesh(new T.CylinderGeometry(0.02, 0.02, 0.5, 8), frame); ant.position.y = 0.85; g.add(ant);
  cam.position.set(0, 0.6, 10); cam.lookAt(0, 0, 0);
  const spin = p.spin ?? 0.6;
  return { seek(t) { g.rotation.y = 0.5 + t * spin; g.rotation.x = 0.35 + 0.1 * Math.sin(t * 0.8); g.rotation.z = 0.15 * Math.sin(t * 0.5); } };
}
