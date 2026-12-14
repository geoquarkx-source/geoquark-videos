"""Objetos 3D (three.js) dentro de los videos de GeoQuark.
   clip = gq3d.Clip("satelite", secs=8, size=720, params={"spin": 0.5})   # cuadrado, renderiza una vez (cache)
   clip = gq3d.Clip("theline", secs=8, size=(1600, 900), params={...})   # toma 16:9 (fondo completo o recuadro)
   clip.draw(arr, t - t0, cx, cy, scale=1.0, alpha=k)                     # compone sobre el frame BGRA de cairo
   clip.full(arr, t - t0, alpha=k)                                        # ocupa todo el cuadro (escala al tamaño del video)
Modelos en tools/3d/models/*.js (cada uno exporta build(THREE, scene, cam, params) -> {seek(t)}; window.R es el renderer).
Para un tema nuevo, copiar un modelo parecido y armar uno nuevo con primitivas + texturas procedurales."""
import os, subprocess, hashlib, json
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
D3 = os.environ.get("GQ_3D", os.path.join(HERE, "3d") if os.path.isdir(os.path.join(HERE, "3d")) else "/home/claude/g3d")
CACHE = os.environ.get("GQ_3D_CACHE", "/tmp/gq3d_cache"); FPS = 30

class Clip:
    def __init__(self, model, secs, size=720, params=None):
        os.makedirs(CACHE, exist_ok=True)
        self.w, self.h = (size, size) if isinstance(size, int) else tuple(size)
        src = open(os.path.join(D3, "models", model + ".js")).read()
        util = open(os.path.join(D3, "models", "_util.js")).read()
        key = hashlib.md5(json.dumps([model, secs, [self.w, self.h], params, src, util]).encode()).hexdigest()[:12]
        # cuadros como .webp con alfa en una carpeta (≈40 KB por cuadro en vez de 3,7 MB en crudo)
        self.path = os.path.join(CACHE, f"{model}_{key}") + "/"; self.S = self.w
        self.n = n = round(secs * FPS)
        if not (os.path.isdir(self.path) and len([f for f in os.listdir(self.path) if f.endswith(".webp")]) >= n):
            subprocess.run(["node", os.path.join(D3, "render3d.js"), model, str(secs), f"{self.w}x{self.h}", self.path, json.dumps(params or {})],
                           check=True, cwd=D3, stdout=subprocess.DEVNULL)
        self._last = (None, None)

    def get(self, t):
        i = int(np.clip(t * FPS, 0, self.n - 1))
        if self._last[0] != i:
            im = cv2.imread(os.path.join(self.path, f"f{i:05d}.webp"), cv2.IMREAD_UNCHANGED)
            if im.ndim == 3 and im.shape[2] == 3: im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
            self._last = (i, im[..., [2, 1, 0, 3]])  # BGRA -> RGBA (como el formato crudo anterior)
        return self._last[1]

    def draw(self, arr, t, cx, cy, scale=1.0, alpha=1.0):
        if alpha <= 0.003: return
        f = self.get(t)
        sw, sh = max(2, int(self.w * scale)), max(2, int(self.h * scale))
        img = cv2.resize(np.asarray(f), (sw, sh), interpolation=cv2.INTER_LINEAR) if (sw, sh) != (self.w, self.h) else np.asarray(f)
        H, W = arr.shape[:2]; x0, y0 = int(cx - sw / 2), int(cy - sh / 2)
        ax0, ay0, ax1, ay1 = max(0, x0), max(0, y0), min(W, x0 + sw), min(H, y0 + sh)
        if ax1 <= ax0 or ay1 <= ay0: return
        sub = img[ay0 - y0:ay1 - y0, ax0 - x0:ax1 - x0]
        a = (sub[..., 3:4].astype(np.float32) / 255.0) * alpha
        dst = arr[ay0:ay1, ax0:ax1, :3].astype(np.float32)
        rgb = sub[..., 2::-1].astype(np.float32)   # RGBA -> BGR
        arr[ay0:ay1, ax0:ax1, :3] = (rgb * a + dst * (1 - a)).astype(np.uint8)

    def full(self, arr, t, alpha=1.0, zoom=1.0):
        H, W = arr.shape[:2]
        self.draw(arr, t, W / 2, H / 2, scale=W / self.w * zoom, alpha=alpha)

class SceneClip:
    """Escena 3D COMPLETA (fondo incluido, estilo dibujo animado con contorno) renderizada con three.js.
       sc = gq3d.SceneClip("submarino", secs=40, W=1080, H=1920, params={...})
       arr = sc.frame_bgra(t)          # cuadro BGRA uint8 listo para cairo (gq.surface(arr))
       x, y, visible = sc.anchor(t, "lastre")   # posición en pantalla de un punto con nombre (para etiquetas)
    Modelos de escena: tools/3d/models/<nombre>.js con build(T, scene, cam, params, K) que usa K (models/_kit.js:
    toon, sky, lights, world, tree, orbit, reveal) y devuelve {seek(t), anchors:{nombre: Object3D}, outline?}."""
    def __init__(self, model, secs, W=1080, H=1920, params=None):
        os.makedirs(CACHE, exist_ok=True)
        src = open(os.path.join(D3, "models", model + ".js")).read() + open(os.path.join(D3, "models", "_kit.js")).read()
        key = hashlib.md5(json.dumps([model, secs, W, H, params, src]).encode()).hexdigest()[:12]
        self.dir = os.path.join(CACHE, f"scene_{model}_{key}"); n = round(secs * FPS)
        ok = os.path.exists(os.path.join(self.dir, "anchors.json"))
        if not ok:
            subprocess.run(["node", os.path.join(D3, "render_scene.js"), model, str(secs), str(W), str(H), self.dir, json.dumps(params or {})],
                           check=True, cwd=D3)
        self.anchors = json.load(open(os.path.join(self.dir, "anchors.json"))); self.n = len(self.anchors); self.W, self.H = W, H
        self._last = (None, None)

    def _i(self, t): return int(np.clip(round(t * FPS), 0, self.n - 1))

    def frame_bgra(self, t):
        i = self._i(t)
        if self._last[0] != i:
            img = cv2.imread(os.path.join(self.dir, f"f{i:05d}.jpg"))
            self._last = (i, cv2.cvtColor(img, cv2.COLOR_BGR2BGRA))
        return self._last[1].copy()

    def anchor(self, t, name):
        a = self.anchors[self._i(t)].get(name)
        return (a[0], a[1], bool(a[2])) if a else (0, 0, False)
