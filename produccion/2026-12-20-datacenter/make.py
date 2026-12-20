"""GeoQuark — video largo: Centros de datos de IA, el viaje de tu pregunta (se sube el 21/12/2026).
IDENTIDAD VISUAL: "MAQUETA Y MENSAJE"
- Protagonista: la Pregunta, un globito de chat amarillo con patas que viaja del celular al chip; cuando vuelve es verde (la Respuesta).
- Fondo CLARO de maqueta (marfil, menta, durazno), verde circuito, naranja calor, azul agua, amarillo. Títulos en Space Grotesk.
- Arriba a la derecha: contador real de kWh usados por los centros de datos del mundo desde el play. Abajo: un cable por el que avanza la Pregunta.
- Títulos de capítulo como mensajes de chat (primero "escribiendo…", después el texto).
Claves de escena: "clave" = línea del guion; ("clave", "palabra", d) = toma que empieza en esa palabra."""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cv2, cairocffi as cairo
os.environ["GQ_LANG"] = "es-419"
import gq, longform2 as l2, longform3 as l3
from dibujos import *
from guion import G, parse
SEED = 947
PAL = dict(ink=INK, deep=DARK, sand=SAND, teal=TEAL, mirror=CREAM, coral=RED, gold=YEL, white=WH, dim=DIM, glass=WH, sea=SEA, land=SAND, green=GREEN, rust=RED, peach=YEL, ice=SKY, cap=YEL)
FT = "Space Grotesk"; MONO = "Space Grotesk"
COVERS = ["cable", "leds", "puertas", "globos", "calor", "agua", "cable", "leds", "puertas", "globos", "calor", "agua", "leds", "cable"]
ID = {g[0]: i for i, g in enumerate(G)}
NG = [(a, b, c) for a, b, c in G]

class Datos(l3.Video):
    def background(self, kind, t):
        top, bot, dot = {"marfil": (h(0xfff9ec), h(0xf0e4cb), GRD), "menta": (h(0xe6f7ee), h(0xb4e2cb), GRD), "calor": (h(0xffd9a0), h(0xff9a5f), RED), "agua": (h(0xdff3fb), h(0x9ed6f0), SEA), "noche": (h(0x0f2026), h(0x17403c), TEAL)}[kind]
        if kind not in self._bg:
            arr = np.zeros((l3.OH, l3.OW, 4), np.uint8); sf, c = self.ctx_of(arr); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint(); r = np.random.default_rng(4)
            self._tr = getattr(self, "_tr", {}); L = []
            for i in range(26):  # pistas de circuito
                x, y = r.integers(0, 33) * 60, r.integers(0, 19) * 60; pts = [(x, y)]
                for q in range(4):
                    d = int(r.integers(1, 5)) * 60 * (1 if r.random() < .5 else -1); x, y = (x + d, y) if q % 2 == 0 else (x, y + d); pts.append((x, y))
                line(c, pts, dot, 5, .10); disc(c, *pts[0], 9, dot, .14); disc(c, *pts[-1], 9, dot, .14); L.append(pts)
            self._tr[kind] = L; sf.flush(); arr[..., 3] = 255; self._bg[kind] = arr
        out = self._bg[kind].copy(); sf, c = self.ctx_of(out)
        for i, pts in enumerate(self._tr[kind][:16]):  # pulsos que corren por las pistas
            u = (t * .22 + i * .31) % 1 * (len(pts) - 1); q = int(u); a, b = pts[q], pts[min(q + 1, len(pts) - 1)]; disc(c, a[0] + (b[0] - a[0]) * (u - q), a[1] + (b[1] - a[1]) * (u - q), 8, YEL if i % 3 else dot, .75)
        sf.flush(); return out
    def cover(self, c, kind, p):
        a = 1 - abs(p - .5) * 2; e = ease(min(1, a * 1.12)); up = p < .5
        if e <= 0: return
        u = ease(p * 2) if up else ease((p - .5) * 2)
        if kind == "cable":  # cables gruesos que cruzan
            n = 9; hh = H / n; cs = [YEL, TEAL, ORG, GRA, BLUE, YEL, GRD, ORG, GRA]
            for i in range(n):
                k = clamp(u * 1.6 - (i % 4) * .15); s = i % 2
                x0, x1 = (0, W * k) if up else (W * k, W)
                if s: x0, x1 = W - x1, W - x0
                if x1 - x0 > 1: rr(c, x0 - (30 if x0 <= 0 else 0), i * hh - 1, x1 - x0 + 60, hh + 3, 24, cs[i]); line(c, [(x0, (i + .3) * hh), (x1, (i + .3) * hh)], WH, 8, .25)
        elif kind == "leds":
            nx, ny = 24, 14; r = np.random.default_rng(6).random((ny, nx)); cw, ch = W / nx, H / ny
            for j in range(ny):
                for i in range(nx):
                    if e * 1.15 > r[j, i]: c.rectangle(i * cw - 1, j * ch - 1, cw + 2, ch + 2); c.set_source_rgb(*GRA); c.fill(); rr(c, i * cw + 22, j * ch + 22, cw - 44, ch - 44, 8, [TEAL, TEAL, YEL, BLUE][(i * 7 + j * 3) % 4], .95 if (i * 5 + j * 3 + int(p * 18)) % 4 else .25)
        elif kind == "puertas":  # puertas de armario que se cierran y se abren
            q = e * W / 2
            for s in (0, 1):
                c.save(); (c.translate(W, 0), c.scale(-1, 1)) if s else None; c.rectangle(0, 0, q + 1, H); c.clip(); c.translate(q - W / 2, 0); c.rectangle(0, 0, W / 2 + 2, H); c.set_source_rgb(*GRA); c.fill()
                for i in range(15): rr(c, 60, 24 + i * 70, W / 2 - 120, 52, 8, h(0x3c4653)); [c.rectangle(170 + j * 44, 38 + i * 70, 28, 24) for j in range(14)]; c.set_source_rgb(*INK); c.fill(); rr(c, 84, 36 + i * 70, 26, 28, 5, TEAL if (i + int(p * 20)) % 4 else YEL)
                rr(c, W / 2 - 40, H / 2 - 90, 16, 180, 8, YEL); c.restore()
        elif kind == "globos":  # lluvia de globitos de chat
            r = np.random.default_rng(9)
            for i in range(46):
                x, y, q = r.random(3); k = ease(clamp(a * 1.9 - q * .8)); s = 330 * k
                if s > 2: X, Y = (i % 9 + .5) * W / 9, (i // 9 + .5) * H / 5.2; rr(c, X - s / 2, Y - s * .4, s, s * .8, s * .2, [YEL, TEAL, ORG, WH, BLUE][i % 5]); poly(c, [(X - s * .3, Y + s * .36), (X - s * .36, Y + s * .56), (X - s * .08, Y + s * .38)], [YEL, TEAL, ORG, WH, BLUE][i % 5])
            if a > .93: c.set_source_rgb(*YEL); c.paint_with_alpha(min(1, (a - .93) / .05))
        elif kind == "calor":
            for q, col in enumerate((YEL, h(0xff9a3a), ORG, RED)):
                top = H + 200 - (H + 520) * clamp(e * 1.3 - q * .1); c.move_to(0, H)
                for x in range(0, W + 30, 24): c.line_to(x, top - 130 * abs(math.sin(x / 150 + q * 1.1 + p * 9)) + 60 * math.sin(x / 60 + p * 14))
                c.line_to(W, H); c.close_path(); c.set_source_rgb(*col); c.fill()
        else:
            for q, col in enumerate((ICE, BLUE, SEA, h(0x0c4a78))):
                top = H + 160 - (H + 460) * clamp(e * 1.3 - q * .1); c.move_to(0, H)
                for x in range(0, W + 30, 24): c.line_to(x, top + 60 * math.sin(x / 210 + p * 10 + q * 1.5) + 24 * math.sin(x / 70 + p * 16))
                c.line_to(W, H); c.close_path(); c.set_source_rgb(*col); c.fill()
    def chapter(self, c, t):
        """título como mensaje de chat: puntitos de 'escribiendo' y después el texto"""
        for n, i in enumerate(self.chap[1:], 1):
            ts = self.S[i] - self.lead + .15; u = t - ts
            if -.5 < u < .5: self.cover(c, COVERS[(n - 1) % len(COVERS)], u + .5)
            if not (-.2 < u < 2.35): continue
            kin = eout(prog(u, -.2, .2)); ko = ease(prog(u, 1.85, 2.3)); c.save(); c.set_source_rgba(*CREAM, .90 * kin * (1 - ko)); c.paint(); name = self.G[i][1]
            for q in range(9): line(c, [(-40, 130 + q * 120), (W + 40, 130 + q * 120)], GRD, 3, .10 * kin * (1 - ko))
            col = [YEL, TEAL, ORG, BLUE][(n - 1) % 4]; fg = fgof(col) if col != TEAL else WH; dy = 1300 * ko * ko
            k = back(prog(u, -.15, .25)); c.translate(0, -dy); c.save(); c.translate(330, 520); c.scale(k + .001, k + .001); disc(c, 8, 12, 172, INK, .18); disc(c, 0, 0, 170, INK); disc(c, 0, 0, 154, WH); txt(c, f"{n}", 0, 72, 200, INK, 1, anchor="c", font=FT, shadow=False); c.restore()
            sz = 150; W_ = wrap(c, name, sz, 1080, FT)
            while len(W_) > 2 or max(tw_(c, q, sz, FT) for q in W_) > 1080: sz -= 4; W_ = wrap(c, name, sz, 1080, FT)
            tw = max(tw_(c, q, sz, FT) for q in W_); g = ease(prog(u, .5, .8)); k = back(prog(u, .05, .4)); bw, bh = 330 + (tw + 150 - 330) * g, 190 + (len(W_) * sz * 1.14 + 110 - 190) * g; x0, y0 = 590, 520 - bh / 2
            c.save(); c.translate(x0, 520); c.scale(k + .001, k + .001); c.translate(-x0, -520); rr(c, x0 + 10, y0 + 14, bw, bh, 56, INK, .18); poly(c, [(x0 + 20, y0 + bh - 90), (x0 - 46, y0 + bh + 6), (x0 + 90, y0 + bh - 20)], col); rr(c, x0, y0, bw, bh, 56, col)
            if g < .5: [disc(c, x0 + 95 + q * 70, 520 - 18 * max(0, math.sin(u * 12 - q * .9)), 20, fg, 1 - 2 * g) for q in range(3)]
            else:
                for q, L in enumerate(W_): txt(c, L, x0 + 75, 520 + (q - (len(W_) - 1) / 2) * sz * 1.14 + sz * .35 + 24 * (1 - eout(prog(u, .66 + q * .1, .95 + q * .1))), sz, fg, eout(prog(u, .62 + q * .1, .9 + q * .1)), font=FT, shadow=False)
            c.restore(); c.restore()
    def stamp(self, c, s_, x, y, k, col, size=100, rot=-0.05):
        if k <= 0: return
        sc = 1 + 1.4 * (1 - eout(k)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); w_ = tw_(c, s_, size, FT) + size * .7; rr(c, -w_ / 2 + 9, -size * .95 + 11, w_, size * 1.34, 20, INK, .22 * k); rr(c, -w_ / 2, -size * .95, w_, size * 1.34, 20, WH, k, col, size * .09); txt(c, s_, 0, size * .10, size, col if col != YEL else INK, k, anchor="c", font=FT, shadow=False); c.restore()
    def chipx(self, c, s, x, y, size, col, k, anchor="l", fg=None):
        if k <= 0: return
        w_ = tw_(c, s, size, l2.FB) + size * 1.2; hh = size * 1.7; x0 = x if anchor == "l" else x - w_ / 2 if anchor == "c" else x - w_; q = back(k)
        c.save(); c.translate(x0 + w_ / 2, y); c.scale(q, q); rr(c, -w_ / 2 + 5, -hh / 2 + 7, w_, hh, hh * .3, INK, .22 * min(1, k * 2)); rr(c, -w_ / 2, -hh / 2, w_, hh, hh * .3, col, min(1, k * 2)); txt(c, s, 0, size * .36, size, fg or fgof(col), min(1, k * 2), anchor="c", font=l2.FB, shadow=False); c.restore()
    def card(self, c, x, y, w_, hh, lab, val, col, k, unit=None, vs=60):
        if k <= 0: return
        x -= 60 * (1 - back(k)); a = min(1, k * 1.5); rr(c, x + 8, y + 10, w_, hh, 24, INK, .20 * a); rr(c, x, y, w_, hh, 24, WH, .97 * a); rr(c, x, y, 16, hh, 8, col, a)
        def fit(s_, q, f, m):
            while tw_(c, s_, q, f) > w_ - 62 and q > m: q -= 1
            return q
        q = fit(lab, 34, l2.FB, 20); txt(c, lab, x + 38, y + 48, q, DIM, a, shadow=False); av = hh - 58 - (50 if unit else 18); v = fit(val, min(vs, av / .86), FT, 24); txt(c, val, x + 36, y + 56 + (av + .72 * v) / 2, v, INK if col == YEL else col, a, font=FT, shadow=False)
        if unit: q = fit(unit, 32, l2.FB, 20); txt(c, unit, x + 38, y + hh - 18, q, INK, a, shadow=False)
    def frame(self, t):
        cur = max(n for n, s in enumerate(self.scenes) if s["ts"] <= t or n == 0); s = self.scenes[cur]; arr = self.draw_scene(s, t); d = t - s["ts"]
        if cur > 0 and d < .42 and not s["chap"]: arr = self.compose(self.draw_scene(self.scenes[cur - 1], t), arr, d / .42, s["cut"])
        arr = np.ascontiguousarray(arr); sf, c = self.ctx_of(arr); self.chapter(c, t); g = cairo.LinearGradient(0, 900, 0, H); g.add_color_stop_rgba(0, .05, .08, .10, 0); g.add_color_stop_rgba(1, .05, .08, .10, .46); c.set_source(g); c.rectangle(0, 900, W, 180); c.fill()
        self.overlay(c, t)
        if t < self.S[-1] + self.tl.durs[-1] + .4: self.captions(c, t)
        fo = 1 - prog(t, self.total - .8, self.total)
        if fo < 1: c.set_source_rgba(0, 0, 0, 1 - fo); c.paint()
        sf.flush(); arr[..., 3] = 255; return arr
    def overlay(self, c, t):
        last = self.S[ID["z4"]]
        if t > last: return
        u = min([abs(t - (self.S[i] - self.lead + .15) - .9) for i in self.chap[1:]] + [9]); k = K(t, S("i5") - .1, .5) * ease(clamp((u - 1.5) / .3)) * (1 - K(t, last - .4, .3))
        hot = t < E("i5") or S("z1") < t < E("z1")
        if k > 0:  # contador real
            s_ = num(KWS * t) + " kWh"; z = 34 * (1.5 if hot else 1); w1 = tw_(c, num(KWS * 999) + " kWh", z, FT); ww = w1 + z * 2.6; x = W - 40 - ww; hh = z * 1.75; c.save(); c.translate(0, -160 * (1 - k)); rr(c, x + 5, 39, ww, hh, hh / 2, INK, .22); rr(c, x, 32, ww, hh, hh / 2, WH, .97, GRD, 4); cx, cy = x + z * .95, 32 + hh / 2; disc(c, cx, cy, z * .62, YEL); q = z / 34; poly(c, [(cx + 3 * q, cy - 15 * q), (cx - 9 * q, cy + 3 * q), (cx - 1 * q, cy + 3 * q), (cx - 4 * q, cy + 15 * q), (cx + 9 * q, cy - 4 * q), (cx + 1 * q, cy - 4 * q)], INK); txt(c, s_, W - 40 - z * .7, 32 + hh / 2 + z * .35, z, INK, 1, anchor="r", font=FT, shadow=False)
            if hot: self.chipx(c, "centros de datos del mundo, desde el play", W - 44, 32 + hh + 44, 30, GRD, 1, "r")
            c.restore()
        f = t / last; x = 60 + (W - 120) * f; line(c, [(60, 1062), (W - 60, 1062)], WH, 9, .35); line(c, [(60, 1062), (x, 1062)], TEAL if t > S("z0") else YEL, 9, .98)
        for i in self.chap[1:]: disc(c, 60 + (W - 120) * self.S[i] / last, 1062, 8, WH, .95); disc(c, 60 + (W - 120) * self.S[i] / last, 1062, 4.5, GRD if self.S[i] > t else ORG)
        y = 1046 - 6 * abs(math.sin(t * 7)); col = TEAL if t > S("z0") else YEL; rr(c, x - 26, y - 21, 52, 38, 13, INK); rr(c, x - 22, y - 17, 44, 30, 10, col); poly(c, [(x - 14, y + 12), (x - 18, y + 24), (x - 2, y + 13)], col); disc(c, x - 8, y - 3, 4, INK); disc(c, x + 8, y - 3, 4, INK)

KWS = 485e9 / (365 * 86400)  # kWh por segundo (AIE, 2025)
V = Datos(NG, parse, HERE, PAL, fonts=FT, lead=2.4, gap=.86, seed=SEED, covers=COVERS)
S = lambda k: V.S[ID[k]] if k in ID else V.total
E = lambda k: V.E(ID[k])
w = lambda k, word, n=0, d=0.0: V.w(ID[k], word, n, d)
T, card, chip, tag, stamp = txt, V.card, V.chipx, V.tag, V.stamp
OUT = lambda t, a, d=.4: 1 - K(t, a, d)
SC = {}; _sub = {}
def put(key, d):
    if isinstance(key, tuple): k, word = key[0], key[1]; off = key[2] if len(key) > 2 else -.25; n = _sub.get(k, 0) + 1; _sub[k] = n; d["at"] = (w(k, word) if isinstance(word, str) else S(k) + word) + off; SC[ID[k] + n * .01] = d
    else: SC[ID[key]] = d
def sc3(key, m, p=None, o=None, **k): put(key, dict(m="dc_" + m, p=p or (lambda r: {}), o=o, **k))
def sc2(key, bg="marfil", **k):
    def dec(f): put(key, dict(d=f, bg=bg, **k)); return f
    return dec
def num(v, dec=0): return f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def big(c, s_, x, y, size, col, k, sub=None, bg=True):
    if k <= 0: return
    while tw_(c, s_, size, FT) > 1500: size -= 4
    c.save(); c.translate(x, y); q = back(k); c.scale(q, q); zs = max(34, size * .28); ww = max(tw_(c, s_, size, FT), tw_(c, sub, zs, l2.FB) if sub else 0) + size * .7; fg = fgof(col); a = min(1, k * 2)
    if bg: hh = size * 1.4 + (zs * 1.5 if sub else 0); rr(c, -ww / 2 + 9, -size * 1.0 + 12, ww, hh, size * .24, INK, .22 * a); rr(c, -ww / 2, -size * 1.0, ww, hh, size * .24, col, a)
    T(c, s_, 0, size * .06, size, fg if bg else col, a, anchor="c", font=FT, shadow=False)
    if sub: T(c, sub, 0, size * .34 + zs * 1.05, zs, fg if bg else INK, a, anchor="c", shadow=False)
    c.restore()
def cnt(c, t, x, y, size, val, t0, d, col, pre="", suf="", lab=None, v0=0, dec=0):
    k = K(t, t0, .4)
    if k <= 0: return
    v = v0 + (val - v0) * eout(prog(t, t0, t0 + d)); s_ = pre + num(v, dec) + suf; f = pre + num(val, dec) + suf
    while tw_(c, f, size, FT) > 1500: size -= 4
    ww = max(tw_(c, f, size, FT), tw_(c, lab, 36, l2.FB) if lab else 0) + size * .7; hh = size * 1.36 + (56 if lab else 0); x = clamp(x, ww / 2 + 40, W - ww / 2 - 40); rr(c, x - ww / 2 + 9, y - size * 1.0 + 12, ww, hh, size * .22, INK, .22 * k); rr(c, x - ww / 2, y - size * 1.0, ww, hh, size * .22, col, k); T(c, s_, x, y + size * .04, size, fgof(col), k, anchor="c", font=FT, shadow=False)
    if lab: T(c, lab, x, y + size * .28 + 40, 36, fgof(col), k, anchor="c", shadow=False)
def nota(c, s_, k=1): w_ = tw_(c, s_, 25, l2.FB); rr(c, 46, 876, w_ + 30, 42, 10, WH, .80 * k); T(c, s_, 60, 905, 25, GRA, k, shadow=False)
def ov(*L, f=None):
    """superposición a partir de una lista: ("big"|"stamp", texto, t0, color, {x,y,size,sub,hasta}) ("tag", ancla, texto, t0, color, {dx,dy,size,hasta}) ("cnt", valor, t0, color, {...}) ("chip", ...) ("nota", texto) ("card", rótulo, valor, t0, color, {x,y,w,h,unit,vs})"""
    def g(c, t, A):
        for q in L:
            d = q[-1] if isinstance(q[-1], dict) else {}; z = OUT(t, d["hasta"], .25) if "hasta" in d else 1
            if z <= 0: continue
            if q[0] == "big": big(c, q[1], d.get("x", W / 2), d.get("y", 230), d.get("size", 120), q[3], K(t, q[2] - .12, .4) * z, d.get("sub"))
            elif q[0] == "stamp": stamp(c, q[1], d.get("x", W / 2), d.get("y", 260), prog(t, q[2] - .1, q[2] + .2) * z, q[3], d.get("size", 120), d.get("rot", -.04))
            elif q[0] == "chip": chip(c, q[1], d.get("x", W / 2), d.get("y", 200), d.get("size", 52), q[3], K(t, q[2] - .12, .4) * z, d.get("an", "c"))
            elif q[0] == "cnt": cnt(c, t, d.get("x", W / 2), d.get("y", 260), d.get("size", 130), q[1], q[2] - .5, d.get("d", .9), q[3], d.get("pre", ""), d.get("suf", ""), d.get("lab"), d.get("v0", 0), d.get("dec", 0)) if z > .5 else None
            elif q[0] == "card": card(c, d.get("x", 90), d.get("y", 170), d.get("w", 520), d.get("h", 190), q[1], q[2], q[4], K(t, q[3] - .15, .45) * z, d.get("unit"), d.get("vs", 80))
            elif q[0] == "nota": nota(c, q[1], z)
            elif q[0] == "tag" and A:
                x, y, v = A(q[1])
                if v: tag(c, q[2], x, y, K(t, q[3] - .12, .4) * z, q[4], d.get("dx", 90), d.get("dy", -90), d.get("size", 44))
        if f: f(c, t, A)
    return g
def both(*f):
    def g(c, t, A): [q(c, t, A) for q in f]
    return g
exec(open(os.path.join(HERE, "escenas.py"), encoding="utf8").read())
V.set_scenes(SC)

if __name__ == "__main__":
    mode = sys.argv[1]; JF = os.path.join(HERE, "jobs.json")
    OUT_ = os.path.join(HERE, "GeoQuark - Centros de datos.mp4"); bounds = [0.0] + [round(s["ts"] * 30) / 30 for s in V.scenes[1:]] + [V.total]
    if mode == "info":
        print("dry" if V.dry else "voz", round(V.total / 60, 2), "min", "3D:", round(sum(s["nf"] for s in V.scenes if "m" in s) / 1800, 2), "min", len(V.scenes), "escenas")
        for s in V.scenes: print(G[s["i"]][0], s.get("m", "2d"), s.get("prm", {}).get("shot", ""), round(s["ts"], 1), round(s["te"] - s["ts"], 1))
    elif mode == "sheet":  # sheet salida.jpg clave_a clave_b n | sheet salida.jpg 12.5 30.0 …
        out = sys.argv[2]; a = sys.argv[3:]; n = 4
        if a[0] in ID: lo, hi = ID[a[0]], ID[a[1]]; n = int(a[2]) if len(a) > 2 else 4; ts = [s["ts"] + (s["te"] - s["ts"]) * (q + .8) / (n + .05) for s in V.scenes if lo <= s["i"] <= hi for q in range(n)]
        else: ts = [float(x) for x in a]
        V.jobs(JF + ".s", ts); V.render3d(JF + ".s"); ims = []
        for t in ts: im = cv2.resize(V.frame(t)[..., :3], (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{t:.1f}", (6, 350), 0, .6, (0, 255, 255), 2); ims.append(im)
        n = max(4, n) if n != 3 else 6
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        v = np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]); q = min(1, 2000 / v.shape[0], 1900 / v.shape[1]); cv2.imwrite(out, cv2.resize(v, None, fx=q, fy=q, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 85])
    elif mode == "3d": V.jobs(JF + sys.argv[2].replace("/", "_")); V.render3d(JF + sys.argv[2].replace("/", "_"), sys.argv[2])
    elif mode == "chk":  # dibuja cada escena 2D/superposición en muchos puntos para encontrar errores
        bad = set()
        for n, s in enumerate(V.scenes):
            f = round(s["ts"] * 30)
            while f < s["te"] * 30 + 13:
                try:
                    if "m" in s and s.get("o"): V.ctx_of(np.zeros((l3.OH, l3.OW, 4), np.uint8)); arr = np.zeros((l3.OH, l3.OW, 4), np.uint8); sf, c = V.ctx_of(arr); s["o"](c, f / 30, lambda nm: (W / 2, H / 2, True))
                    elif "m" not in s: V.draw_scene(s, f / 30)
                except Exception as e:
                    if n not in bad: print(G[s["i"]][0], s.get("m"), round(f / 30 - s["ts"], 2), repr(e)[:120]); bad.add(n)
                f += 2
        print("chk listo", len(bad))
    elif mode == "render":
        gq.FX = None; only = set(int(x) for x in sys.argv[2].split(",")); gq.render(V.frame, l3.OW, l3.OH, V.total, bounds, HERE, "long", only=only, crf=17, maxrate="9M")
    elif mode in ("final", "audio"):
        files = [os.path.join(HERE, "scenes", f"s{i:02d}.mp4") for i in range(len(bounds) - 1)]; ch = V.chap[1:]
        hits = [w("n2", "toneladas"), w("c1", "armario"), w("r6", "desconectaron"), w("r7", "golpe"), w("v6", "cuarenta"), w("s3", "millón"), w("m4", "800.000"), w("s6", "uno")]
        sfx = [("boom", V.S[i] - V.lead + .15, .40) for i in ch] + [("pop", V.S[i] - V.lead + .75, .22) for i in ch] + [("boom", t_, .40) for t_ in hits] + [("ding", t_, .12) for t_ in (w("i1", "enviar"), w("n6", "Listo"), w("p4", "Tortilla"), w("a3", "sésamo"), w("t2", "veintisiete"), w("z0", "tortilla"), w("z1", "contador"))] + [("pop", s["ts"] + .3, .12) for s in V.scenes if "m" not in s]
        styles = ["electro", "lofi", "synthwave", "trap", "electro", "cinematic", "lofi", "afro", "cinematic", "trap", "afro", "synthwave", "cinematic", "lofi", "electro"]
        gq.mix_audio(V.tl, os.path.join(HERE, "aud"), os.path.join(HERE, "mix.wav"), sfx=sfx, seed=SEED, style="electro", section_styles=styles, chapter_starts=[V.S[i] - (V.lead - .15 if i else 0) for i in V.chap])
        if mode == "audio": sys.exit()
        gq.assemble(files, os.path.join(HERE, "mix.wav"), OUT_); (sys.exit() if "raw" in sys.argv else None); print("MB", gq.fit_size(OUT_, 95, two_pass=True, preset="slow", abr=112))
        cs = [f"{int((0 if n == 0 else V.S[i] - 2) // 60):d}:{int((0 if n == 0 else V.S[i] - 2) % 60):02d} {G[i][1]}" for n, i in enumerate(V.chap)]; json.dump(cs, open(os.path.join(HERE, "chapters.json"), "w"), ensure_ascii=False, indent=0); print("\n".join(cs))
    elif mode == "trans":
        ts = [V.S[i] - V.lead + .15 + d for i in V.chap[1:][int(sys.argv[3]):int(sys.argv[4])] for d in (-.25, -.05, .2, 1.0, 1.95)]; V.jobs(JF + ".s", ts); V.render3d(JF + ".s")
        ims = [cv2.resize(V.frame(float(x))[..., :3], (384, 216), interpolation=cv2.INTER_AREA) for x in ts]; cv2.imwrite(sys.argv[2], np.vstack([np.hstack(ims[i:i + 5]) for i in range(0, len(ims), 5)]))
