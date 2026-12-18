"""Motor de videos largos v3 (GeoQuark): escenas 3D completas (SceneClip) y 2D mezcladas, a 1280x720, con sincronía por PALABRA.
Diferencias con longform2: (1) w(i, "palabra") da el segundo en que se dice esa palabra → cada etiqueta/acción 3D entra justo ahí;
(2) las tomas 3D se renderizan en lote con tools/3d/render_jobs.js (reanudable; los cuadros de prueba se reusan en el final);
(3) el título del capítulo va ANTES de que arranque la voz, sobre una transición que tapa toda la pantalla;
(4) cortes con movimiento entre escenas (barrido, empuje, zoom, círculo, diagonal). Ver produccion/2026-12-16-marte/make.py.
Se dibuja en coordenadas 1920x1080; el lienzo real es OW x OH."""
import os, math, json, hashlib, subprocess, sys
import numpy as np, cairocffi as cairo, cv2
import gq, longform as lf, longform2 as l2
from gq import ease, eout, prog, clamp, glow
from longform2 import txt, tw_, wrap, back
W, H = 1920, 1080; OW, OH = 1280, 720; FPS = 30; PI2 = 2 * math.pi
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.environ.get("GQ_3D_CACHE", "/tmp/gq3d_cache")

class Video(l2.Long2):
    def __init__(self, G, parse, outdir, P, fonts=None, lead=2.0, gap=0.55, seed=1, covers=(), cuts=("whip", "fade", "zoom", "up", "circle", "diag")):
        self.P, self.G, self.out, self.seed, self.lead = P, G, outdir, seed, lead
        if fonts: l2.FA = fonts
        self.parsed = [parse(g[2]) for g in G]; say = [p[0] for p in self.parsed]
        ad = os.path.join(outdir, "aud"); self.dry = os.environ.get("DRY") or not os.path.exists(os.path.join(ad, f"l{len(G) - 1}.wav"))
        durs = [len(s) / 14.6 for s in say] if self.dry else gq.tts(say, ad)
        gaps = [gap + (lead if i + 1 < len(G) and G[i + 1][1] else 0) for i in range(len(G))]
        self.tl = gq.Timeline(durs, lead=0.5, gap=gap, tail=5.0, gaps=gaps); self.S = self.tl.starts; self.total = self.tl.total
        hl = set(w.strip("¿?¡!.,…:“”") for p in self.parsed for w in p[2])
        self.caps = gq.Captions(self.tl, [lf.chunks_of(p[1]) for p in self.parsed], [], size=54, y=1000, maxw=1560, box=P["cap"], upper=False)
        # resaltado por frase (no global): una palabra solo se colorea donde está marcada en el guion
        self.hlset = [set(w.strip("¿?¡!.,…:“”") for w in p[2]) for p in self.parsed]
        self.chap = [i for i, g in enumerate(G) if g[1]]; self.covers = covers; self.cuts = cuts; self.scenes = []; self._bg = {}; self._last = {}
        yy, xx = np.mgrid[0:OH, 0:OW].astype(np.float32); r = np.sqrt(((xx - OW / 2) / (OW / 2)) ** 2 + ((yy - OH / 2) / (OH / 2)) ** 2)
        self.vig = cv2.merge([(np.clip(1 - 0.30 * np.clip(r - 0.6, 0, 1) ** 1.5, 0, 1) * 255).astype(np.uint8)] * 3)
    # ---- tiempos
    def w(self, i, word, n=0, d=0.0):
        k = 0
        for (a, b, ws, wt, li) in self.caps.items:
            if li != i: continue
            for q, x in enumerate(ws):
                if x.strip("¿?¡!.,…:;“”").lower() == word.lower():
                    if k == n: return wt[q] + d
                    k += 1
        raise KeyError(f"línea {i}: no está «{word}» en «{self.parsed[i][1]}»")
    def E(self, i): return self.tl.E(i)
    # ---- escenas: {i: dict(m=modelo, p=fn(r)->params, o=fn(ctx,t,A), bg=..., d=fn(ctx,t)) }
    def set_scenes(self, sc):
        ks = sorted(sc); out = []
        for n, i in enumerate(ks):
            s = dict(sc[i]); sub = isinstance(i, float); i = int(i); s["i"] = i; s["chap"] = bool(self.G[i][1]) and i > 0 and not sub  # clave 12.5 = segunda escena de la línea 12; su comienzo va en "at"
            s["ts"] = s["at"] if sub else 0.0 if i == 0 else self.S[i] - (self.lead - 0.15 if s["chap"] else 0.28); out.append(s)
        for n, s in enumerate(out):
            s["te"] = out[n + 1]["ts"] if n + 1 < len(out) else self.total
            s["cut"] = s.get("cut") or self.cuts[(n * 7 + self.seed) % len(self.cuts)]
            if "m" in s:
                off = s.get("off", 0); s["nf"] = int((s["te"] - s["ts"] + 0.5) * FPS) + 1
                prm = s["p"](lambda x, s=s, off=off: round(x - s["ts"] + off, 3)); prm["off"] = off
                src = "".join(open(os.path.join(HERE, "3d", "models", f)).read() for f in self._deps(s["m"]))
                key = hashlib.md5(json.dumps([s["m"], OW, OH, prm, src]).encode()).hexdigest()[:12]
                s["prm"] = prm; s["dir"] = os.path.join(CACHE, f"v3_{s['i']:03d}_{s['m']}_{key}")
        self.scenes = out
    def _deps(self, m):  # el modelo + los kits _*.js que importa (entran en la clave de caché)
        import re; L = [m + ".js", "_kit.js"]
        for f in L:
            for q in re.findall(r"from '\./(_\w+\.js)'", open(os.path.join(HERE, "3d", "models", f)).read()):
                if q not in L: L.append(q)
        return L
    def jobs(self, path, frames=None, rev=False):
        J = []
        for s in self.scenes:
            if "m" not in s: continue
            fr = list(range(s["nf"])) if frames is None else sorted({self._fi(s, t) for t in frames if s["ts"] <= t < s["te"] + 0.45})
            if fr: J.append(dict(name=f"{s['i']} {s['m']} {s['prm'].get('shot', '')}", dir=s["dir"], model=s["m"], params=s["prm"], W=OW, H=OH, frames=fr))
        if rev: J = J[::-1]
        json.dump(J, open(path, "w")); return J
    def render3d(self, path, part="0/1"):
        subprocess.run(["node", os.path.join(HERE, "3d", "render_jobs.js"), path, part], check=True, cwd=os.path.join(HERE, "3d"))
    def _fi(self, s, t): return int(clamp(round((t - s["ts"]) * FPS), 0, s["nf"] - 1))
    # ---- dibujo de una escena a un lienzo propio
    def ctx_of(self, arr):
        sf = gq.surface(arr); c = cairo.Context(sf); c.scale(OW / W, OH / H); fo = cairo.FontOptions(); fo.set_antialias(cairo.ANTIALIAS_GRAY); c.set_font_options(fo); return sf, c
    def draw_scene(self, s, t):
        if "m" in s:
            n = self._fi(s, t); f = os.path.join(s["dir"], f"f{n:05d}.jpg"); im = cv2.imread(f) if os.path.exists(f) else None
            if im is None: im = np.full((OH, OW, 3), 70, np.uint8); A = {}
            else: A = json.load(open(os.path.join(s["dir"], f"a{n:05d}.json")))
            # empuje suave de cámara en cada frase
            z = 1.0
            for i in range(s["i"], len(self.S)):
                if self.S[i] > t: break
                if 0 <= t - self.S[i] < 0.7 and self.S[i] > s["ts"] + 0.5: z += 0.03 * (1 - ease((t - self.S[i]) / 0.7))
            if z > 1.001: im = cv2.warpAffine(im, np.float32([[z, 0, (1 - z) * OW / 2], [0, z, (1 - z) * OH / 2]]), (OW, OH))
            arr = cv2.cvtColor(cv2.multiply(im, self.vig, scale=1 / 255), cv2.COLOR_BGR2BGRA)
            pos = lambda name: (A[name][0] * W / OW, A[name][1] * H / OH, bool(A[name][2])) if name in A else (W / 2, H / 2, False)
        else:
            arr = self.background(s.get("bg", "noche"), t); pos = None
        sf, c = self.ctx_of(arr)
        if s.get("d"): s["d"](c, t)
        if s.get("o"): s["o"](c, t, pos)
        sf.flush(); return arr
    def background(self, kind, t): raise NotImplementedError
    def compose(self, a, b, p, kind):
        e = ease(p)
        if kind == "whip":
            x = int(OW * e); out = np.empty_like(a); out[:, :OW - x] = a[:, x:]; out[:, OW - x:] = b[:, :x]
            k = int(90 * math.sin(math.pi * p)); return cv2.blur(out, (k, 1)) if k > 2 else out
        if kind == "up":
            y = int(OH * e); out = np.empty_like(a); out[:OH - y] = a[y:]; out[OH - y:] = b[:y]
            k = int(60 * math.sin(math.pi * p)); return cv2.blur(out, (1, k)) if k > 2 else out
        if kind == "zoom":
            z = 1 + 0.9 * e; a2 = cv2.warpAffine(a, np.float32([[z, 0, (1 - z) * OW / 2], [0, z, (1 - z) * OH / 2]]), (OW, OH)); return cv2.addWeighted(a2, 1 - e, b, e, 0)
        if kind == "circle":
            m = np.zeros((OH, OW), np.uint8); r = int(760 * e); cv2.circle(m, (OW // 2, OH // 2), r, 255, -1, cv2.LINE_AA); out = np.where(m[..., None] > 127, b, a)
            if 4 < r: out = np.ascontiguousarray(out); cv2.circle(out, (OW // 2, OH // 2), r, tuple(int(255 * v) for v in self.P["peach"][::-1]) + (255,), 10, cv2.LINE_AA)
            return out
        if kind == "diag":
            x = -400 + e * (OW + 800); pts = lambda q: np.array([[q + 180, 0], [q - 180, OH], [-900, OH], [-900, 0]], np.int32)
            m = np.zeros((OH, OW), np.uint8); cv2.fillPoly(m, [pts(int(x))], 255); out = np.ascontiguousarray(np.where(m[..., None] > 0, b, a))
            for dx, col in ((0, "rust"), (34, "peach"), (58, "ice")):
                q = int(x) + dx; cv2.fillPoly(out, [np.array([[q + 180, 0], [q + 180 + 26, 0], [q - 180 + 26, OH], [q - 180, OH]], np.int32)], tuple(int(255 * v) for v in self.P[col][::-1]) + (255,), cv2.LINE_AA)
            return out
        return cv2.addWeighted(a, 1 - e, b, e, 0)
    def captions(self, ctx, t):
        for it in self.caps.items:
            if it[0] <= t < it[1] + 0.4: self.caps.hl = self.hlset[it[4]]; break
        self.caps.draw(ctx, t, W)
    def overlay(self, ctx, t): pass
    def chapter(self, ctx, t): pass
    def frame(self, t):
        cur = None
        for n, s in enumerate(self.scenes):
            if s["ts"] <= t: cur = n
        s = self.scenes[cur]; arr = self.draw_scene(s, t); d = t - s["ts"]
        if cur > 0 and d < 0.42 and not s["chap"]: arr = self.compose(self.draw_scene(self.scenes[cur - 1], t), arr, d / 0.42, s["cut"])
        arr = np.ascontiguousarray(arr); sf, ctx = self.ctx_of(arr)
        self.chapter(ctx, t)
        g = cairo.LinearGradient(0, 860, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.62); ctx.set_source(g); ctx.rectangle(0, 860, W, 220); ctx.fill()
        self.overlay(ctx, t)
        if t < self.S[-1] + self.tl.durs[-1] + 0.4: self.captions(ctx, t)
        fo = 1 - prog(t, self.total - 0.8, self.total)  # sin fundido inicial: el primer cuadro ya muestra el gancho
        if fo < 1: ctx.set_source_rgba(0, 0, 0, 1 - fo); ctx.paint()
        sf.flush(); arr[..., 3] = 255; return arr
    def stamp(self, ctx, s_, x, y, k, col, size=100, rot=-0.1):
        if k <= 0: return
        sc = 1 + 1.4 * (1 - eout(k)); ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc); w_ = tw_(ctx, s_, size, l2.FA) + size * .6
        gq.rrect(ctx, -w_ / 2, -size * .8, w_, size * 1.16, 12); ctx.set_source_rgba(0.06, 0.03, 0.06, 0.55 * k); ctx.fill_preserve(); ctx.set_source_rgba(*col, k); ctx.set_line_width(size * .08); ctx.stroke()
        txt(ctx, s_, 0, size * .16, size, col, k, anchor="c", font=l2.FA, shadow=False); ctx.restore()
    def card(self, ctx, x, y, w, h, lab, val, col, k, unit=None, vs=60):
        if k <= 0: return
        x -= 60 * (1 - back(k)); a = min(1, k * 1.5); gq.rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*self.P["glass"], 0.86 * a); ctx.fill_preserve(); ctx.set_source_rgba(*self.P["mirror"], 0.55 * a); ctx.set_line_width(2.5); ctx.stroke()
        ctx.rectangle(x, y + 16, 9, h - 32); ctx.set_source_rgba(*col, a); ctx.fill()
        def fit(s_, q, f, m):
            while tw_(ctx, s_, q, f) > w - 48 and q > m: q -= 1
            return q
        q = fit(lab.upper(), 27, l2.FB, 17); txt(ctx, lab.upper(), x + 28, y + 41, q, self.P["dim"], a, shadow=False); v = fit(val, vs, l2.FA, 24); base = y + h - (54 if unit else 34) ; txt(ctx, val, x + 26, (y + 50 + base) / 2 + v * .37, v, col, a, font=l2.FA, shadow=False)
        if unit: q = fit(unit, 27, l2.FB, 17); txt(ctx, unit, x + 28, y + h - 17, q, self.P["white"], a, shadow=False)
    def tag(self, ctx, s_, x, y, k, col, dx=70, dy=-70, size=32):
        """etiqueta con línea a un punto de la escena; se da vuelta sola si se sale de la pantalla"""
        if k <= 0: return
        w_ = tw_(ctx, s_, size, l2.FB) + size * 1.1; x = clamp(x, 40, W - 40); y = clamp(y, 150, 850)
        if x + dx + w_ > W - 50: dx = -abs(dx)
        if x + dx - (w_ if dx < 0 else 0) < 40: dx = abs(dx)
        yy = clamp(y + dy, 170, 850); ctx.set_source_rgba(*col, k); ctx.new_path(); ctx.arc(x, y, 9 + 2 * math.sin(k * 3), 0, PI2); ctx.fill()
        ctx.set_line_width(4); ctx.move_to(x, y); ctx.line_to(x + dx * k, y + (yy - y) * k); ctx.stroke()
        self.chipx(ctx, s_, x + dx, yy, size, col, k, anchor="l" if dx > 0 else "r")
