// Microchip con patitas y circuito brillante sobre placa. params: {}
export function build(T, scene, cam, p) {
  const g = new T.Group(); scene.add(g);
  const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d');
  x.fillStyle = '#0b5a3a'; x.fillRect(0, 0, 512, 512); x.strokeStyle = '#d9b44a'; x.lineWidth = 4;
  let s = 5; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < 70; i++) { let px = r() * 512, py = r() * 512; x.beginPath(); x.moveTo(px, py); for (let k = 0; k < 4; k++) { if (r() < .5) px += (r() - .5) * 200; else py += (r() - .5) * 200; x.lineTo(px, py); } x.stroke(); x.beginPath(); x.arc(px, py, 6, 0, 7); x.fillStyle = '#d9b44a'; x.fill(); }
  const pcbT = new T.CanvasTexture(c); pcbT.colorSpace = T.SRGBColorSpace;
  const pcb = new T.Mesh(new T.BoxGeometry(5, 0.12, 5), new T.MeshStandardMaterial({ map: pcbT, roughness: 0.5, metalness: 0.2 })); pcb.position.y = -0.2; g.add(pcb);
  const die = new T.Mesh(new T.BoxGeometry(1.8, 0.25, 1.8), new T.MeshStandardMaterial({ color: 0x15171c, roughness: 0.35, metalness: 0.3 })); g.add(die);
  const lid = new T.Mesh(new T.BoxGeometry(1.2, 0.03, 1.2), new T.MeshStandardMaterial({ color: 0xbfc6cf, metalness: 1, roughness: 0.15 })); lid.position.y = 0.14; g.add(lid);
  const pin = new T.MeshStandardMaterial({ color: 0xd8dde3, metalness: 1, roughness: 0.25 });
  for (let i = 0; i < 9; i++) for (const sd of [-1, 1]) { const o = -0.8 + i * 0.2;
    const a = new T.Mesh(new T.BoxGeometry(0.08, 0.05, 0.3), pin); a.position.set(o, -0.08, sd * 1.05); g.add(a);
    const b = new T.Mesh(new T.BoxGeometry(0.3, 0.05, 0.08), pin); b.position.set(sd * 1.05, -0.08, o); g.add(b); }
  const ring = new T.Mesh(new T.TorusGeometry(1.6, 0.025, 8, 96), new T.MeshBasicMaterial({ color: 0x55e6ff, transparent: true, opacity: 0.8, blending: T.AdditiveBlending })); ring.rotation.x = Math.PI / 2; g.add(ring);
  cam.position.set(0, 4.2, 6.2); cam.lookAt(0, -0.2, 0);
  return { seek(t) { g.rotation.y = 0.6 + t * 0.4; ring.scale.setScalar(1 + 0.25 * ((t * 0.8) % 1)); ring.material.opacity = 0.8 * (1 - (t * 0.8) % 1); } };
}
