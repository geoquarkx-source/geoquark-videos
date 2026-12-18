"""GeoQuark — video largo: Ormuz (se sube el 19/12/2026).
IDENTIDAD VISUAL: "CARTA NÁUTICA NOCTURNA"
- Hilo: UN petrolero cruza el estrecho de noche. Arriba a la derecha, la SEÑAL del barco (ENCENDIDA / APAGADA); abajo, la ruta Golfo → océano como progreso.
- Paleta: petróleo-azul muy oscuro, turquesa radar, naranja casco, amarillo señal, crema de carta. (Marte = berenjena/óxido; The Line = tinta/arena; Luna = azul/amarillo.)
- Títulos en Fira Sans Black: pantalla de RADAR que barre + banderas de señales con el número de capítulo.
- Transiciones que TAPAN la pantalla: ola, casco de barco, petróleo, contenedores, radar, banderas, ondas de sonar, humo.
- 3D estilo dibujo en ~75 % (6 archivos orm_*.js, 35 tomas) + diagramas 2D propios (dibujos.py)."""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cv2, cairocffi as cairo
os.environ["GQ_LANG"] = "es-419"  # pronunciación latina (c/z como s)
import gq, longform2 as l2, longform3 as l3
from dibujos import *
from guion import G, parse
SEED = 733
PAL = dict(ink=INK, deep=DARK, sand=SAND, teal=TEAL, mirror=CREAM, coral=RED, gold=YEL, white=WH, dim=DIM, glass=h(0x0c252d), sea=SEA, land=SAND, green=GREEN, rust=ORG, peach=YEL, ice=TEAL, cap=(1.0, 0.82, 0.25))
FT = "Fira Sans Black"; MONO = "Inter Display Black"
COVERS = ["ola", "casco", "petroleo", "contenedores", "banderas", "sonar", "petroleo", "radar", "ola", "contenedores", "humo", "casco", "sonar", "radar", "ola"]
GEO = json.load(open(os.path.join(HERE, "geo.json"))); LAT = json.load(open(os.path.join(HERE, "latam.json")))
WORLD = [[(float(a), float(b)) for a, b in r] for g in gq._world().geometry for r in gq._rings(g)]

class Ormuz(l3.Video):
    def background(self, kind, t):
        if kind not in self._bg:
            top, bot, grid = {"noche": (h(0x0a1c23), h(0x16424c), TEAL), "carta": (h(0xf7eed8), h(0xe6d3a6), SEA), "mar": (h(0x10505c), h(0x1f8a92), CREAM), "rojo": (h(0x2a1419), h(0x6b2a26), ORG)}[kind]
            arr = np.zeros((l3.OH, l3.OW, 4), np.uint8); sf, c = self.ctx_of(arr); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint()
            for x in range(0, W + 1, 120): line(c, [(x, 0), (x, H)], grid, 2, .10)
            for y in range(0, H + 1, 120): line(c, [(0, y), (W, y)], grid, 2, .10)
            for i in range(9):  # curvas de profundidad
                line(c, [(x, 150 + i * 120 + 46 * math.sin(x / 260 + i * 1.3) + 22 * math.sin(x / 97 + i)) for x in range(-20, W + 40, 30)], grid, 2.5, .09)
            sf.flush(); arr[..., 3] = 255; self._bg[kind] = arr
        out = self._bg[kind].copy(); sf, c = self.ctx_of(out); cx, cy = 1640, 250  # rosa de los vientos que gira despacio
        col = SEA if kind == "carta" else CREAM; c.save(); c.translate(cx, cy); c.rotate(t * .05)
        for i in range(16): L = 210 if i % 4 == 0 else 130 if i % 2 == 0 else 90; c.save(); c.rotate(i * PI2 / 16); poly(c, [(0, -L), (13, -30), (-13, -30)], col, .09); c.restore()
        c.new_path(); c.arc(0, 0, 225, 0, PI2); c.set_source_rgba(*col, .10); c.set_line_width(5); c.stroke(); c.restore(); r = np.random.default_rng(8)
        for i in range(22): a, b_, q = r.random(3); disc(c, (a * W + t * (16 + 40 * q)) % W, b_ * 950 + 12 * math.sin(t * .8 + i), 2 + 3 * q, col, .10 + .16 * abs(math.sin(t * .8 + i)))
        sf.flush(); return out
    def cover(self, c, kind, p):
        """tapa toda la pantalla en p = 0.5"""
        a = 1 - abs(p - .5) * 2; e = ease(min(1, a * 1.12)); up = p < .5
        if e <= 0: return
        if kind == "ola":
            for q, col in enumerate((CREAM, TEAL, SEA, DARK)):
                top = H + 160 - (H + 460) * clamp(e * 1.3 - q * .1); c.move_to(0, H)
                for x in range(0, W + 30, 24): c.line_to(x, top + 70 * math.sin(x / 210 + p * 10 + q * 1.5) + 24 * math.sin(x / 70 + p * 16))
                c.line_to(W, H); c.close_path(); c.set_source_rgb(*col); c.fill()
        elif kind == "casco":
            x = -700 + (W + 1400) * 1.0 * p; w0 = 1 if up else 0; X0, X1 = (-200, -260 + (W + 700) * ease(p * 2)) if up else (-260 + (W + 700) * ease((p - .5) * 2), W + 900)
            c.new_path(); bow = X1 if up else W + 900; c.move_to(X0, -20); c.line_to(bow + (230 if up else 0), -20); c.curve_to(bow + 150, H * .4, bow + 40, H * .7, bow - 60, H + 20) if up else c.line_to(bow, H + 20); c.line_to(X0, H + 20); c.close_path(); c.set_source_rgb(*DARK); c.fill_preserve(); c.save(); c.clip(); c.rectangle(-300, 700, W + 1800, 500); c.set_source_rgb(*RED); c.fill(); c.rectangle(-300, 676, W + 1800, 26); c.set_source_rgb(*CREAM); c.fill()
            for i in range(26): disc(c, 60 + i * 130, 150, 26, YEL if i % 3 else INK)
            for i in range(26): line(c, [(i * 130, 240), (i * 130, 660)], INK, 4, .3)
            c.restore()
        elif kind == "petroleo":
            oil = h(0x130b16); n = 15; ws = W / n + 2
            for i in range(n):
                k = clamp(a * 1.75 - .42 * abs(math.sin(i * 2.3))); L = (H + 160) * ease(k); x = i * W / n
                if up: c.rectangle(x, -10, ws, L); c.set_source_rgb(*oil); c.fill(); disc(c, x + ws / 2, L - 10, ws / 2, oil)
                else: c.rectangle(x, H - L + 60, ws, L + 60); c.set_source_rgb(*oil); c.fill(); disc(c, x + ws / 2, H - L + 60, ws / 2, oil)
                line(c, [(x + ws * .28, 20), (x + ws * .28, max(21, L - 90))] if up else [(x + ws * .28, H - L + 110), (x + ws * .28, H)], h(0x4a3a55), 8, .6)
        elif kind == "contenedores":
            co = [ORG, TEAL, YEL, RED, BLUE, GREEN, CREAM]; nx, ny = 8, 8; cw, ch = W / nx, H / ny
            for j in range(ny):
                for i in range(nx):
                    k = clamp(a * 2.5 - (j if up else j) * .13 - ((i * 5) % 7) * .05); 
                    if k <= 0: continue
                    y = H - (j + 1) * ch; y = y - (1 - ease(k)) * 1300 if up else y + (1 - ease(k)) * 1300; container(c, i * cw - 1, y, cw + 2, ch + 2, co[(i * 3 + j * 5) % 7])
        elif kind == "banderas":
            nx, ny = 10, 7; s = H / ny
            for j in range(ny):
                for i in range(nx):
                    k = ease(clamp(a * 2.1 - (i + j) * .07)); 
                    if k > .01: c.save(); c.translate((i + .5) * W / nx, (j + .5) * s); c.scale(k, 1); flag(c, -W / nx / 2 - 1, -s / 2 - 1, s * 1.34, i * 3 + j * 7); c.restore()
        elif kind == "sonar":
            for q, col in enumerate((TEAL, SEA, DARK, TEAL, INK)): R_ = 1250 * clamp(e * 1.5 - q * .12); disc(c, W / 2, H / 2, R_, col) if R_ > 1 else None
        elif kind == "radar":
            c.new_path(); c.move_to(W / 2, H / 2); t0 = -math.pi / 2; g = PI2 * ease(p * 2) if up else PI2 * ease((p - .5) * 2)
            (c.arc(W / 2, H / 2, 1300, t0, t0 + g + .001) if up else c.arc(W / 2, H / 2, 1300, t0 + g, t0 + PI2)); c.close_path(); c.set_source_rgb(*DARK); c.fill()
            for q in range(10): c.new_path(); c.move_to(W / 2, H / 2); c.arc(W / 2, H / 2, 1300, t0 + g - .06 * (q + 1), t0 + g - .06 * q); c.close_path(); c.set_source_rgba(*TEAL, .7 * (1 - q / 10)); c.fill()
        else:
            r = np.random.default_rng(4)
            for i in range(70): a1, b1, q = r.random(3); disc(c, a1 * W, (b1 * 1.2 - .1) * H + (1 - a) * 500 * (1 if up else -1), 330 * ease(clamp(a * 1.8 - q * .6)), [h(0x2a2e33), h(0x3d444a), h(0x565f63)][i % 3])
            if a > .8: c.set_source_rgba(*h(0x2a2e33), ease((a - .8) / .15)); c.paint()
    def chapter(self, c, t):
        for n, i in enumerate(self.chap[1:], 1):
            ts = self.S[i] - self.lead + .15; u = t - ts
            if -.5 < u < .5: self.cover(c, COVERS[(n - 1) % len(COVERS)], u + .5)
            if not (-.2 < u < 2.35): continue
            kin = eout(prog(u, -.2, .3)); ko = ease(prog(u, 1.8, 2.3)); c.save(); c.set_source_rgba(*INK, .72 * kin * (1 - ko)); c.paint(); name = G[i][1].upper()
            cx, cy, R = 470, 500, 300 * back(prog(u, -.2, .45)) * (1 - ko) + .01; disc(c, cx, cy, R + 16, CREAM); disc(c, cx, cy, R, h(0x06333a)); c.save(); c.new_path(); c.arc(cx, cy, R, 0, PI2); c.clip(); th = u * 3.4 - 1.2
            for q in range(26): c.new_path(); c.move_to(cx, cy); c.arc(cx, cy, R, th - .05 * (q + 1), th - .05 * q); c.close_path(); c.set_source_rgba(*TEAL, .55 * (1 - q / 26) ** 2); c.fill()
            for q in (1, 2, 3): c.new_path(); c.arc(cx, cy, R * q / 3, 0, PI2); c.set_source_rgba(*TEAL, .5); c.set_line_width(3); c.stroke()
            line(c, [(cx - R, cy), (cx + R, cy)], TEAL, 2, .4); line(c, [(cx, cy - R), (cx, cy + R)], TEAL, 2, .4); rg = np.random.default_rng(n)
            for q in range(6): a_, d = rg.random() * PI2, (.25 + .6 * rg.random()) * R; f = ((th - a_) % PI2) / PI2; disc(c, cx + d * math.cos(a_), cy + d * math.sin(a_), 9, YEL, 1 - f)
            c.restore(); T_ = f"{n:02d}"; txt(c, T_, cx, cy + 66, 190, CREAM, kin * (1 - ko), anchor="c", font=FT)
            x0 = 850; sz = 128; W_ = wrap(c, name, sz, 980, FT)
            while len(W_) > 2 or max(tw_(c, q, sz, FT) for q in W_) > 980: sz -= 4; W_ = wrap(c, name, sz, 980, FT)
            y0 = 500 - (len(W_) - 1) * sz * .5 + sz * .2
            for q, L in enumerate(W_):
                k = eout(prog(u, .0 + q * .12, .45 + q * .12)); c.save(); c.rectangle(x0 - 20, y0 + q * sz - sz * 1.12, 1100, sz * 1.36); c.clip(); txt(c, L, x0, y0 + q * sz + (1 - k) * sz * 1.1 - ko * sz * 1.2, sz, CREAM, 1, font=FT); c.restore()
            k = eout(prog(u, .2, .6)) * (1 - ko); line(c, [(x0, y0 + (len(W_) - 1) * sz + 44), (x0 + 900 * k, y0 + (len(W_) - 1) * sz + 44)], ORG, 10, k)
            for q in range(5): kk = eout(prog(u, .15 + q * .06, .5 + q * .06)) * (1 - ko); flag(c, x0 + q * 92, 250 - 260 * (1 - kk) + 8 * math.sin(u * 5 + q), 66, n * 3 + q * 4) if kk > .01 else None
            txt(c, "26° 34′ N  ·  56° 15′ E", x0, y0 + (len(W_) - 1) * sz + 106, 32, TEAL, k, font=MONO, shadow=False); c.restore()
    def overlay(self, c, t):
        n = max([0] + [q for q, i in enumerate(self.chap) if t >= self.S[i] - self.lead + .15]); last = S[91]; off0, on0 = w(0, "señal"), w(87, "señal")
        if t > last: return
        u = min([abs(t - (self.S[i] - self.lead + .15) - .9) for i in self.chap[1:]] + [9]); k = K(t, .8, .5) * ease(clamp((u - 1.5) / .3)) * (1 - K(t, last - .4, .3))
        if k > 0:
            on = t < off0 or t > on0; col = GREEN if on else RED; s_ = "SEÑAL ENCENDIDA" if on else "SEÑAL APAGADA"; nm = "" if n == 0 else f"{n:02d}  {G[self.chap[n]][1].upper()}"; w1 = tw_(c, s_, 22, MONO); w2 = tw_(c, nm, 22, MONO) if nm else 0; ww = w1 + w2 + (130 if nm else 80); x = W - 44 - ww
            c.save(); c.translate(0, -110 * (1 - k)); rr(c, x, 38, ww, 50, 25, h(0x0c252d), .88, CREAM, 2.5); bl = 1 if on else .45 + .55 * (math.sin(t * 5) > 0); disc(c, x + 28, 63, 9, col, bl)
            if on: c.new_path(); c.arc(x + 28, 63, 9 + 14 * (t % 1), 0, PI2); c.set_source_rgba(*col, 1 - t % 1); c.set_line_width(3); c.stroke()
            txt(c, s_, x + 50, 71, 22, col if on else h(0xff8a7a), 1, font=MONO, shadow=False)
            if nm: line(c, [(x + 72 + w1, 48), (x + 72 + w1, 78)], CREAM, 2, .5); txt(c, nm, x + 94 + w1, 71, 22, CREAM, 1, font=MONO, shadow=False)
            c.restore()
        if t > 6:  # ruta: el barco avanza del Golfo al océano
            f = t / last; X = lambda q: 130 + (W - 260) * q; Y = lambda q: 1062 - 9 * math.sin(q * 14); line(c, [(X(q), Y(q)) for q in np.linspace(0, 1, 60)], CREAM, 2, .35, [2, 10]); line(c, [(X(q), Y(q)) for q in np.linspace(0, f, max(2, int(60 * f)))], TEAL, 4, .9)
            txt(c, "GOLFO", 44, 1070, 20, DIM, .9, font=MONO, shadow=False); txt(c, "OCÉANO", W - 34, 1070, 20, DIM, .9, anchor="r", font=MONO, shadow=False); tanker(c, X(f), Y(f), 66, off=False)

V = Ormuz(G, parse, HERE, PAL, fonts=FT, lead=2.4, gap=.88, seed=SEED, covers=COVERS)
# Las frases agregadas después (clave "nuevo") llevan id 200, 201…; el resto conserva su número original.
IDS, _a, _b, _c = {}, 0, 200, 300
for _p, _g in enumerate(G):
    if _g[0] == "nuevo": IDS[_b] = _p; _b += 1
    elif _g[0] == "extra": IDS[_c] = _p; _c += 1
    else: IDS[_a] = _p; _a += 1
class _S:
    def __getitem__(self, i): return V.S[IDS[i]] if i in IDS else V.total
S = _S(); w = lambda i, *a, **k: V.w(IDS[i], *a, **k); E = lambda i: V.E(IDS[i])
T, card, chip, tag, stamp = txt, V.card, V.chipx, V.tag, V.stamp
def cnt(c, ct, t, k=1):
    q = eout(prog(t, ct[7], ct[7] + .4)) * k
    if q > 0:
        ww = max(tw_(c, ct[4] + num(ct[3]) + ct[5], ct[2], FT), tw_(c, ct[6], max(24, ct[2] * .22), l2.FB)) + 70; rr(c, ct[0] - ww / 2, ct[1] - ct[2] * .92, ww, ct[2] * (1.72 if ct[6] else 1.2), 22, h(0x0c252d), .86 * q, ct[9], 4)
    V.counter_draw(c, ct, t, k)
def cards(c, t, L, x=1430, y=170, cw=430, ch=158, gap=20, vs=58):
    for j, (t0, a, b_, u, col) in enumerate(L): card(c, x, y + j * (ch + gap), cw, ch, a, b_, col, K(t, t0, .45), u, vs)
def num(v, dec=0): return f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def big(c, s_, x, y, size, col, k, sub=None):
    if k <= 0: return
    c.save(); c.translate(x, y); q = back(k); c.scale(q, q); ww = max(tw_(c, s_, size, FT), tw_(c, sub, max(30, size * .25), l2.FB) if sub else 0) + size * .5; rr(c, -ww / 2, -size * .95, ww, size * (1.75 if sub else 1.22), 24, h(0x0c252d), .86 * min(1, k), col, 5); T(c, s_, 0, 0, size, col, min(1, k * 2), anchor="c", font=FT)
    if sub: T(c, sub, 0, size * .52, max(30, size * .25), WH, min(1, k * 2), anchor="c")
    c.restore()
def esquema(c, t, s_="esquema, sin escala exacta"): T(c, s_, 60, 900, 24, DIM, .9)
SC = {}
def sc3(i, m, p=None, o=None, **k): SC[i] = dict(m="orm_" + m, p=p or (lambda r: {}), o=o, **k)
def sc2(i, bg="noche", **k):
    def dec(f): SC[i] = dict(d=f, bg=bg, **k); return f
    return dec
OUT = lambda t, a, d=.4: 1 - K(t, a, d)

# ============================================================ INTRO
def o(c, t, A):
    x, y, v = A("medio"); card(c, 110, 190, 470, 170, "largo del barco", "330 metros", YEL, K(t, w(0, "330") - .2), None, 62); u = t - w(0, "señal")
    k = OUT(t, w(0, "señal") + .1, .5)
    for j in range(3):
        q = (t * .7 + j / 3) % 1; x2, y2, _ = A("barco"); c.new_path(); c.arc(x2, y2, 20 + 130 * q, 0, PI2); c.set_source_rgba(*TEAL, .8 * (1 - q) * k); c.set_line_width(6); c.stroke()
    x2, y2, _ = A("barco"); tag(c, "SEÑAL: ACÁ ESTOY", x2, y2, K(t, 1.2) * k, TEAL, 110, -90, 34)
    stamp(c, "SIN SEÑAL", 1330, 330, prog(t, w(0, "desaparece") - .1, w(0, "desaparece") + .25), RED, 110)
sc3(0, "mar", lambda r: dict(shot="apaga", off_=r(w(0, "señal") + .1)), o)
def o(c, t, A): cards(c, t, [(w(1, "2") - .2, "carga", "2 millones", "de barriles de petróleo", ORG)], x=110, y=190, cw=500, ch=180)
sc3(1, "mar", lambda r: dict(shot="apaga", off_=-5, cam=[[0, [-24, 5, 14], [10, 4, -2], 50], [8, [-30, 8, 17], [12, 4, -4], 50]]), o, off=3, cut="zoom")
def o(c, t, A): chip(c, "MINAS", 420, 250, 60, RED, K(t, w(1, "minas") - .1), "c", WH); chip(c, "DRONES", 960, 190, 60, ORG, K(t, w(1, "drones") - .1), "c"); chip(c, "MISILES", 1480, 250, 60, YEL, K(t, w(1, "misiles") - .1), "c")
sc3(1.5, "minas", lambda r: dict(shot="duda"), o, at=w(1, "Adelante") - .2, cut="up")
def o(c, t, A):
    k = K(t, w(2, "Ormuz") - .2, .5)
    if k > 0: c.save(); c.translate(W / 2, 330); q = 1.5 - .5 * k; c.scale(q, q); T(c, "ORMUZ", 0, 60, 250, CREAM, k, anchor="c", font=FT, spacing=30); c.restore()
    chip(c, "MENOS DE 40 KM DE ANCHO", W / 2, 500, 46, YEL, K(t, w(2, "40") - .1), "c"); chip(c, "EL PRECIO DE TODO LO QUE COMPRÁS", W / 2, 850, 40, ORG, K(t, w(2, "precio") - .1), "c")
sc3(2, "mapa", lambda r: dict(shot="corredor", on=1, esc=90, cam=[[0, [3, 22, 20], [0, 0, 0], 46], [10, [5, 13, 12], [1, 0, -2], 46]]), o, cut="circle")
def radar(c, cx, cy, R, t, pts, col=TEAL):
    disc(c, cx, cy, R + 14, CREAM); disc(c, cx, cy, R, h(0x06333a)); c.save(); c.new_path(); c.arc(cx, cy, R, 0, PI2); c.clip(); th = t * 1.9
    sc = R / 1.75; X = lambda lo, la: (cx + (lo - 56.4) * .895 * sc, cy - (la - 26.4) * sc)
    for q in GEO["L"].values(): rings(c, q, X, h(0x0f5a5c), 1, TEAL, 2)
    for q in range(26): c.new_path(); c.move_to(cx, cy); c.arc(cx, cy, R * 1.02, th - .045 * (q + 1), th - .045 * q); c.close_path(); c.set_source_rgba(*col, .45 * (1 - q / 26) ** 2); c.fill()
    for q in (1, 2, 3): c.new_path(); c.arc(cx, cy, R * q / 3, 0, PI2); c.set_source_rgba(*col, .3); c.set_line_width(2); c.stroke()
    pts(X); c.restore()
PATH = [(55.0, 26.05), (55.7, 26.28), (56.2, 26.52), (56.5, 26.6), (56.75, 26.35), (57.0, 25.8), (57.4, 25.1)]
def along(f):
    f = clamp(f) * (len(PATH) - 1); i = min(int(f), len(PATH) - 2); u = f - i; return PATH[i][0] + (PATH[i + 1][0] - PATH[i][0]) * u, PATH[i][1] + (PATH[i + 1][1] - PATH[i][1]) * u
@sc2(3, cut="whip")
def tres(c, t):
    ta = w(3, "Ahora") - .1; kd = prog(t, ta, w(3, "dos") + .3)
    def pts(X):
        r = np.random.default_rng(3); n = int(132 * eout(prog(t, S[3] + .3, S[3] + 2)))
        for i in range(n):
            f0, b = r.random(), r.random(); keep = i < 3; a = 1 if keep else 1 - ease(clamp(kd * 1.6 - b * .6)); lo, la = along((f0 + t * .01) % 1); x, y = X(lo + (r.random() - .5) * .22, la + (r.random() - .5) * .16)
            if a > 0: disc(c, x, y, 7 if not keep else 10, YEL if keep else TEAL, a)
    radar(c, 620, 500, 400, t, pts); card(c, 1150, 190, 640, 190, "antes de la guerra", "más de 130 barcos", TEAL, K(t, w(3, "130") - .2), "por día (dato iraní)", 62); card(c, 1150, 410, 640, 190, "ahora, según Irán", "2 o 3 barcos", RED, K(t, w(3, "dos") - .2), "por día", 70); card(c, 1150, 630, 640, 190, "pero siguen saliendo", "+10 millones", YEL, K(t, w(3, "10") - .2), "de barriles por día", 70)
def o(c, t, A):
    q = prog(t, w(4, "fantasma") - .15, w(4, "fantasma") + .3); stamp(c, "BARCOS FANTASMA", W / 2, 230, q, TEAL, 120, -.04)
sc3(4, "mar", lambda r: dict(shot="convoy", escort=r(w(4, "cruzar"))), o, cut="zoom")

# ============================================================ 1 EL EMBUDO
def o(c, t, A): chip(c, "¿POR QUÉ TODO PASA POR ACÁ?", W / 2, 190, 48, CREAM, K(t, w(5, "Por") - .1), "c")
POP = {"SAU": "Arabia", "IRQ": "Irak", "KWT": "Kuwait", "ARE": "Emiratos", "QAT": "Catar", "IRN": "Irán"}; NM = {"SAU": ("sau", "ARABIA SAUDITA"), "IRQ": ("irq", "IRAK"), "KWT": ("kwt", "KUWAIT"), "ARE": ("are", "EMIRATOS"), "QAT": ("qat", "CATAR"), "IRN": ("irn", "IRÁN")}
def o(c, t, A):
    chip(c, "¿POR QUÉ TODO PASA POR ACÁ?", W / 2, 190, 48, CREAM, K(t, w(5, "Por") - .1) * OUT(t, S[6] - .3), "c")
    for k_, (a, s_) in NM.items(): x, y, v = A(a); chip(c, s_, x, y, 30, YEL if k_ != "IRN" else TEAL, K(t, w(6, POP[k_]) - .1), "c")
    x, y, v = A("hor"); tag(c, "EL ÚNICO DESAGÜE", x, y, K(t, w(6, "solo") - .1), RED, -150, 150, 40)
sc3(5, "mapa", lambda r: dict(shot="golfo", pop={k: r(w(6, v) - .2) for k, v in POP.items()}, flow=r(w(6, "bañera") - .5), ring=r(w(6, "solo") - .2), cam=[[0, [4, 52, 42], [2, 0, 2], 44], [r(S[6]), [4, 44, 34], [3, 0, -2], 44], [r(w(6, "Irán")), [3, 32, 24], [3, 0, -4], 44], [r(S[7]), [14, 18, 14], [13, 0, -4], 44]]), o)
def o(c, t, A):
    x, y, v = A("iran"); chip(c, "IRÁN", x, y, 54, GREEN, K(t, w(7, "Irán") - .1) * OUT(t, S[8] + .5), "c"); x, y, v = A("oman"); chip(c, "OMÁN", x, y, 50, ORG, K(t, w(7, "Omán") - .1) * OUT(t, S[8] - .2), "c"); x, y, v = A("estrecho"); tag(c, "EL ESTRECHO", x, y, K(t, w(7, "estrecho") - .1) * OUT(t, S[8] - .2), RED, -190, 130, 40)
    x, y, v = A("entra"); tag(c, "ENTRAN", x, y, K(t, w(8, "entrar") - .1), CREAM, -150, -120, 38); x, y, v = A("sale"); tag(c, "SALEN", x, y, K(t, w(8, "salir") - .1), YEL, -190, 150, 38); card(c, 1400, 170, 440, 170, "cada carril", "< 4 km", YEL, K(t, w(8, "4") - .2), "de ancho", 70); x, y, v = A("medio"); tag(c, "FRANJA DE SEPARACIÓN", x, y, K(t, w(8, "franja") - .1), RED, 60, -150, 32)
    if t > S[8]: esquema(c, t)
sc3(7, "mapa", lambda r: dict(shot="estrecho", lanes=r(w(8, "dos") - .2), mid=r(w(8, "franja") - .3), cam=[[0, [4, 34, 30], [0, 0, 0], 46], [r(S[8]), [2, 23, 20], [0, 0, -1], 46], [r(w(8, "salir")), [-3, 15, 12], [0, 0, -3], 46], [r(S[9]), [3, 16, 11], [3, 0, -2], 46]]), o)
def o(c, t, A):
    x, y, v = A("torre"); tag(c, "TORRE EIFFEL", x, y, K(t, w(9, "Torre") - .1), CREAM, -160, 40, 38); x, y, v = A("barco"); tag(c, "SUPERPETROLERO", x, y, K(t, w(9, "Torre") - .1), ORG, 170, 40, 38); cnt(c, [1530, 560, 120, 330, "", " m", "los dos", w(9, "330") - .4, .8, YEL], t)
sc3(9, "obj", lambda r: dict(shot="eiffel", lift=r(w(9, "Parado"))), o)
def o(c, t, A):
    for i in range(1, 6): x, y, v = A(f"k{i}"); (T(c, f"{i} km", x, y, 40, CREAM if i < 5 else RED, v * K(t, S[10] + .5 + i * .2), anchor="c", font=FT) if v else None)
    chip(c, "DISTANCIA DE FRENADO: KILÓMETROS", W / 2, 190, 44, YEL, K(t, w(10, "kilómetros") - .2), "c"); L = [("ESQUIVAR", "esquivar"), ("ACELERAR", "acelerar"), ("ESCONDERSE", "esconderse")]
    for j, (a, b_) in enumerate(L):
        k = K(t, w(10, b_) - .1); chip(c, a, 480 + j * 480, 290, 40, CREAM, k, "c"); ok = j == 2 and t > w(10, "casi") ; k2 = K(t, w(10, b_) + .25)
        if k2 > 0: x = 480 + j * 480 + 190; (T(c, "?", x + 8, 306, 60, YEL, k2, font=FT) if ok else [line(c, [(x - 16 * k2, 290 - 16 * s * k2), (x + 16 * k2, 290 + 16 * s * k2)], RED, 10) for s in (-1, 1)])
    T(c, "distancias ilustrativas", 60, 900, 24, DIM, .8)
sc3(10, "mar", lambda r: dict(shot="frena", stop=r(w(10, "detenerse") + 1)), o)

# ============================================================ 2 GEOLOGÍA
def o(c, t, A):
    k0 = OUT(t, S[13] - .2); chip(c, "HACE 35 MILLONES DE AÑOS", W / 2, 190, 46, YEL, K(t, w(11, "35") - .2) * k0, "c"); x, y, v = A("arabia"); chip(c, "PLACA DE ARABIA", max(330, x), 330, 36, ORG, K(t, w(12, "Arabia") - .1) * k0, "c"); x, y, v = A("eurasia"); chip(c, "PLACA DE EURASIA", min(x, 1560), 330, 36, TEAL, K(t, w(12, "Eurasia") - .1) * k0, "c"); card(c, 110, 640, 430, 170, "siguen empujando", "2 cm", RED, K(t, w(12, "2") - .2) * k0, "por año", 76)
    x, y, v = A("montes"); tag(c, "MONTAÑAS", x, y, K(t, w(13, "montañas") - .1) * OUT(t, S[14]), CREAM, 90, -60, 40); x, y, v = A("golfo"); tag(c, "EL GOLFO", x, y, K(t, w(13, "Golfo") - .1) * OUT(t, S[14]), TEAL, -140, -190, 40); x, y, v = A("petroleo"); tag(c, "PETRÓLEO ATRAPADO", x, y, K(t, w(13, "atrapado") - .2), YEL, -230, 60, 38); card(c, 1330, 180, 490, 190, "reservas de petróleo del mundo", "≈ 12 %", YEL, K(t, w(14, "12") - .2), "en esta región", 84)
sc3(11, "geo", lambda r: dict(shot="placas", push=r(S[11] + .6), push2=r(w(13, "hueco") + 1), hide=r(S[13]), oil=r(w(13, "petróleo") - .3), cam=[[0, [-4, 12, 44], [0, 1, 0], 46], [r(S[12] + 3), [2, 11, 40], [1, 1, 0], 46], [r(S[13] + 2), [4, 10, 34], [3, 1, 0], 46], [r(w(13, "petróleo") + 1), [8, 4, 22], [7, -1.2, 0], 46], [r(S[15]), [13, 6, 27], [9, 0, 0], 46]]), o)
def o(c, t, A):
    chip(c, "HACE 20.000 AÑOS", W / 2, 190, 50, YEL, K(t, w(15, "20.000") - .2) * OUT(t, w(15, "futuro") - .3), "c"); x, y, v = A("gente"); tag(c, "CRUZANDO EL GOLFO A PIE", x, y, K(t, w(15, "caminando") - .2) * OUT(t, w(15, "futuro") - 1), CREAM, 100, -130, 36); chip(c, "HOY: BAJO EL AGUA", W / 2, 190, 46, TEAL, K(t, w(15, "futuro") - .2) * OUT(t, w(15, "cerrar") - .2), "c"); card(c, 1290, 190, 520, 190, "el estrecho se cierra solo en", "10 millones", RED, K(t, w(15, "10") - .2), "de años (o más)", 72)
sc3(15, "geo", lambda r: dict(shot="caminar", sube=r(w(15, "futuro") - 1.2), barco=r(w(15, "futuro") + .5)), o)

# ============================================================ 3 UN QUINTO
def o(c, t, A): cnt(c, [W / 2, 300, 150, 20, "", " millones", "de barriles por día (2024)", w(16, "20") - .4, 1.2, YEL], t, OUT(t, w(16, "Uno") - .2)); chip(c, "1 DE CADA 5 DEL MUNDO", W / 2, 220, 60, YEL, K(t, w(16, "cinco") - .2), "c")
sc3(16, "obj", lambda r: dict(shot="barriles", uno=r(w(16, "Uno"))), o)
def o(c, t, A):
    T0 = [w(17, "Una"), w(17, "Diez"), w(17, "Cien"), w(17, "1.200") - .6]; i = sum(t >= q for q in T0) - 1
    if i >= 0: u = t - T0[i]; big(c, ["1", "10", "100", "+1.200"][i], 1500, 360, 190 + (40 if i == 3 else 0), YEL, prog(u, -.05, .3), ["piscina olímpica", "piscinas", "piscinas", "piscinas por día"][i])
sc3(17, "obj", lambda r: dict(shot="piletas", ts=[r(w(17, "Una") - .1), r(w(17, "Diez") - .1), r(w(17, "Cien") - .1), r(w(17, "1.200") - .6)]), o)
@sc2(18, "mar")
def reloj(c, t):
    cx, cy, R = 560, 500, 330; k = B(t, S[18] - .2, .6); disc(c, cx, cy, (R + 22) * k, INK); disc(c, cx, cy, R * k, CREAM); f = prog(t, w(18, "diez") - .6, w(18, "parar") + .3); a = f * PI2 * 2
    for i in range(12): g = i * PI2 / 12; line(c, [(cx + (R - 36) * math.sin(g), cy - (R - 36) * math.cos(g)), (cx + (R - 12) * math.sin(g), cy - (R - 12) * math.cos(g))], INK, 9 if i % 3 == 0 else 5)
    if k > .9: line(c, [(cx, cy), (cx + 170 * math.sin(a), cy - 170 * math.cos(a))], INK, 18); line(c, [(cx, cy), (cx + 265 * math.sin(a * 12), cy - 265 * math.cos(a * 12))], ORG, 10); disc(c, cx, cy, 18, RED)
    n = f * 10
    for i in range(10):
        q = clamp(n - i + .3); x, y = 1130 + (i % 2) * 400, 290 + (i // 2) * 126
        if q > 0: tanker(c, x + 500 * (1 - eout(q)), y, 320, [DARK, h(0x7a3324)][i % 2], min(1, q * 2), t)
    chip(c, "1 BARCO = 2 MILLONES DE BARRILES", 1330, 165, 38, YEL, K(t, w(18, "2") - .2), "c"); T(c, f"{min(10, int(n + .05))}", cx, cy + 200, 130, ORG, K(t, w(18, "diez") - .6), anchor="c", font=FT, shadow=False); chip(c, "UNO CADA 2 HORAS Y MEDIA", 1330, 880, 40, CREAM, K(t, w(18, "dos", 0) - .2), "c")
def o(c, t, A):
    x, y, v = A("a"); chip(c, "1/5 DEL PETRÓLEO", x, y - 20, 38, ORG, K(t, S[19] + .4), "c"); x, y, v = A("b"); chip(c, "1/5 DEL GAS EN BARCO", x, y - 60, 38, TEAL, K(t, w(19, "gas") - .2), "c"); x, y, v = A("c"); chip(c, "1/3 DE LOS FERTILIZANTES", min(x, 1500), y - 60, 38, YEL, K(t, w(19, "tercio") - .2), "c"); chip(c, "= COMIDA", 1430, 165, 54, CREAM, K(t, w(19, "comida") - .1), "c")
sc3(19, "obj", lambda r: dict(shot="bodega", ts=[r(S[19] - .1), r(w(19, "gas") - .3), r(w(19, "tercio") - .3)]), o)
def o(c, t, A):
    chip(c, "LA MAYOR PLANTA DE GAS LICUADO DEL MUNDO · CATAR", W / 2, 190, 38, CREAM, K(t, w(20, "planta") - .2) * OUT(t, w(20, "atacaron") - .3), "c"); x, y, v = A("rota1"); tag(c, "DAÑADA", x, y, K(t, w(20, "unidades") - .2), RED, -120, -170, 36); x, y, v = A("rota2"); tag(c, "DAÑADA", x, y, K(t, w(20, "unidades")), RED, 110, -170, 36); card(c, 110, 180, 480, 180, "tiempo de reparación", "≈ 3 años", YEL, K(t, w(20, "tres") - .2), None, 80)
sc3(20, "obj", lambda r: dict(shot="gnl", hit=r(w(20, "atacaron"))), o)
CAP = {"China": (104, 34), "India": (78, 22), "Japón": (138, 37), "Corea del Sur": (128, 36.5)}
def mapa(c, X, col=SEA, edge=h(0x2fa0a6), a=1):
    rings(c, WORLD, X, col, a, edge, 2)
@sc2(21)
def asia(c, t):
    z = 12.2; X = lambda lo, la: (120 + (lo - 32) * z, 960 - (la + 14) * z * 1.12); c.save(); c.rectangle(0, 0, W, H); c.clip(); mapa(c, X, h(0x1b5c66)); hx, hy = X(56.5, 26.5); glow(c, hx, hy, 0, 90, ORG, .8); disc(c, hx, hy, 14, ORG)
    for j, (n, (lo, la)) in enumerate(CAP.items()):
        t0 = w(21, n.split()[0]) - .3; k = K(t, t0, .9); x1, y1 = X(lo, la); mx, my = (hx + x1) / 2, max(hy, y1) + 210 + j * 45; P = [((1 - u) ** 2 * hx + 2 * u * (1 - u) * mx + u * u * x1, (1 - u) ** 2 * hy + 2 * u * (1 - u) * my + u * u * y1) for u in np.linspace(0, max(.001, k), 40)]
        if k > 0:
            line(c, P, YEL, 9, .85); u = (t * .25 + j * .2) % 1; i = int(u * (len(P) - 1)); tanker(c, *P[i], 96, t=t) if k > .95 else None
            glow(c, x1, y1, 0, 80, TEAL, .6 * k); chip(c, n.upper(), x1 - (90 if j == 3 else 0), y1 + (60 if j == 2 else -50), 34, TEAL, K(t, t0 + .5), "c")
    c.restore(); k = K(t, w(21, "Asia") - .2); card(c, 100, 170, 480, 190, "a Asia iban", "84 %", YEL, k, "de los barriles (2024)", 92); chip(c, "¿QUIÉN LA PASÓ PEOR?", 340, 420, 36, RED, K(t, w(21, "peor") - .5), "c", WH); T(c, "Fuente: EIA. Rutas ilustrativas", 60, 900, 24, DIM, .8)

# ============================================================ 4 HISTORIA
def o(c, t, A): card(c, 110, 190, 440, 170, "llegan los portugueses", "1507", YEL, K(t, w(22, "1507") - .2) * OUT(t, S[23]), None, 96); x, y, v = A("fuerte"); tag(c, "FORTALEZA EN LA ISLA DE ORMUZ", x, y, K(t, w(22, "fortaleza") - .2) * OUT(t, S[23]), CREAM, 120, -90, 36); card(c, 110, 380, 440, 150, "se quedaron hasta", "1622", ORG, K(t, w(22, "siglo") - .6) * OUT(t, S[23]), None, 80); chip(c, "EL QUE CONTROLA LA PUERTA, COBRA", W / 2, 190, 48, YEL, K(t, w(23, "controla") - .1), "c")
sc3(22, "tierra", lambda r: dict(shot="fuerte", cobra=r(w(23, "cobra") - .3)), o)
def o(c, t, A): card(c, 110, 180, 420, 160, "guerra Irán – Irak", "AÑOS 80", ORG, K(t, w(24, "ochenta") - .2) * OUT(t, w(24, "1988") - .4), None, 70); card(c, 110, 180, 420, 160, "fragata de EE.UU.", "1988", YEL, K(t, w(24, "1988") - .2) * OUT(t, S[25] - .1), None, 90)
sc3(24, "minas", lambda r: dict(shot="fragata", hit=r(w(24, "mina") + .1), cam=[[0, [-6, 8.5, 24], [3, 12, 0], 50], [r(w(24, "mina")), [7, 9, 15], [5.6, 11, 1.5], 48], [r(w(24, "mina")) + 2.5, [8, 11, 11], [6.5, 12, 1.5], 46], [r(S[26]), [10, 11, 10], [6.8, 12.2, 1.5], 46]]), lambda c, t, A: (o24(c, t, A), o25(c, t, A)))
o24 = o
def o25(c, t, A):
    x0, y0, _ = A("r1"); x1, y1, _ = A("r2"); k = K(t, w(25, "agujero") - .1)
    if k > 0: line(c, [(x0, y0 + 30), (x0 + (x1 - x0) * k, y1 + 30)], YEL, 9); T(c, "≈ 6 metros", (x0 + x1) / 2, y0 + 92, 52, YEL, k, anchor="c", font=FT)
    card(c, 110, 180, 470, 180, "la mina", "US$ 1.500", TEAL, K(t, w(25, "1.500") - .2), "diseño de 1908", 72); card(c, 110, 385, 470, 180, "el arreglo", "+ US$ 90 M", RED, K(t, w(25, "90") - .2), "60.000 veces más", 72)

# ============================================================ 5 2026
EV = [("28 FEB", "EE.UU. e Israel atacan Irán", RED, lambda: w(26, "28")), ("2–4 MAR", "Irán cierra el estrecho", ORG, lambda: w(26, "cerrado") - .5), ("8 ABR", "Alto el fuego", GREEN, lambda: w(27, "alto")), ("13 ABR", "Bloqueo naval de EE.UU.", ORG, lambda: w(27, "bloqueo")), ("17 JUN", "Acuerdo", GREEN, lambda: w(28, "acuerdo")), ("8–14 JUL", "Vuelven ataques, cierre y bloqueo", RED, lambda: w(28, "julio")), ("DIC", "Así estamos hoy", YEL, lambda: w(28, "diciembre") - .6)]
def linea(c, t, i0, i1):
    cam = 0
    for j, e in enumerate(EV): cam += 400 * ease(prog(t, e[3]() - .4, e[3]() + .5)) if j else 0
    x0 = 620 - cam; y = 560; line(c, [(x0 - 900, y), (x0 + 3600, y)], CREAM, 10, .8)
    for q in range(-20, 80): line(c, [(x0 + q * 50, y - 14), (x0 + q * 50, y + 14)], CREAM, 3, .35)
    for j, (d, s_, col, f) in enumerate(EV):
        t0 = f() - .3; k = B(t, t0, .5); x = x0 + j * 400
        if t < t0: disc(c, x, y, 12, DIM, .5); continue
        up = j % 2 == 0; yy = y - 250 if up else y + 70; glow(c, x, y, 0, 70, col, .7); disc(c, x, y, 24 * k, col); line(c, [(x, y), (x, y - 75 if up else y + 75)], col, 6)
        c.save(); c.translate(x, yy + 90); c.scale(k, k); rr(c, -205, -90, 410, 185, 16, h(0x0c252d), .94, col, 5); T(c, d, 0, -18, 66, col, 1, anchor="c", font=FT, shadow=False); q = 31
        L = wrap(c, s_, q, 370, l2.FB)
        for m, z in enumerate(L[:2]): T(c, z, 0, 28 + m * 36, q, WH, 1, anchor="c", shadow=False)
        c.restore()
    txt(c, "2026", 90, 220, 130, YEL, K(t, S[26]), font=FT); tanker(c, 620, y - 4, 170, t=t) if t > S[26] else None
@sc2(26)
def l1(c, t): linea(c, t, 0, 2); k = K(t, w(26, "nuclear") - .3) * OUT(t, w(26, "responde")); chip(c, "EE.UU. E ISRAEL: “AMENAZA NUCLEAR Y DE MISILES”", W / 2, 875, 34, CREAM, k, "c"); chip(c, "IRÁN: LO NIEGA", W / 2, 875, 38, TEAL, K(t, w(26, "niega") - .3) * K(t, w(26, "responde") - .6) * OUT(t, w(26, "declara")), "c")
def o(c, t, A): x, y, v = A("ca"); tag(c, "CIERRE DE IRÁN", x, y, K(t, S[27] + 1.2), GREEN, 330, -40, 40); x, y, v = A("cb"); tag(c, "BLOQUEO DE EE.UU.", x, y, K(t, w(27, "bloqueo") + .2), ORG, 330, 60, 40); stamp(c, "2 CANDADOS", 470, 270, prog(t, w(27, "dos") - .1, w(27, "dos") + .25), YEL, 96, -.06)
sc3(27, "obj", lambda r: dict(shot="puerta", a=.3, b=r(w(27, "bloqueo") - .2), close=-5), o)
@sc2(28, cut="whip")
def l2_(c, t): linea(c, t, 4, 7); cnt(c, [1500, 250, 110, 3, "", " semanas", "duró el acuerdo", w(28, "tres") - .3, .5, RED], t, OUT(t, w(28, "vuelven")))
def o(c, t, A): x, y, v = A("irn"); chip(c, "IRÁN", x, y, 44, TEAL, K(t, w(29, "Irán") - .1), "c"); x, y, v = A("hor"); tag(c, "CERRADO PARA TODOS", x, y, K(t, w(29, "Todos") - .1), RED, -160, 170, 44); x, y, v = A("golfo"); chip(c, "TODOS QUEDAN ADENTRO", x - 60, y + 60, 34, YEL, K(t, w(29, "adentro") - .2) * OUT(t, w(29, "Irán")), "c")
sc3(29, "mapa", lambda r: dict(shot="golfo", pop={k: -5 for k in POP}, flow=-9, ring=-5, tapon=r(w(29, "puerta") - .2), cam=[[0, [10, 30, 24], [8, 0, -3], 44], [10, [13, 18, 15], [12, 0, -4], 44]]), o)
def o(c, t, A): k = K(t, w(30, "guerra") - .2); card(c, 1190, 200, 620, 200, "muertos en la guerra", "8.000 a 10.600", CREAM, K(t, w(30, "muertos") - .2), "estimaciones, según la fuente", 66); T(c, "La mayoría, en Irán y en el Líbano", 1190, 450, 36, WH, K(t, w(30, "Irán") - .2))
sc3(30, "mar", lambda r: dict(shot="incendio"), o, cut="fade")

# ============================================================ 6 MINAS
def o(c, t, A): x, y, v = A("barco"); chip(c, "¿A QUÉ LE TIENE MIEDO?", W / 2, 190, 50, YEL, K(t, w(31, "miedo") - .4) * OUT(t, w(31, "Primero") + .2), "c"); chip(c, "A LO QUE NO VE", W / 2, 190, 50, RED, K(t, w(31, "Primero") + .5), "c", WH)
sc3(31, "mar", lambda r: dict(shot="apaga", off_=-5, cam=[[0, [10, 22, 34], [0, 2, 0], 50], [7, [26, 3, 14], [4, 2, 0], 50]]), o)
def o(c, t, A): x, y, v = A("anclada"); tag(c, "1 · ANCLADA", x, y, K(t, w(32, "ancladas") - .1) * OUT(t, w(32, "fondo", 1) - .5), YEL, 120, -60, 42); x, y, v = A("fondo"); tag(c, "2 · DE FONDO", x, y, K(t, w(32, "fondo", 1) - .1) * OUT(t, S[33] - .3), TEAL, 150, -150, 42); chip(c, "ESCUCHA RUIDO Y METAL", 420, 250, 36, CREAM, K(t, w(32, "Detectan") - .1) * OUT(t, S[33] - .3), "c"); x, y, v = A("deriva"); tag(c, "3 · A LA DERIVA", x, y, K(t, w(33, "deriva") - .1), RED, -160, 120, 42)
sc3(32, "minas", lambda r: dict(shot="tipos", t1=r(w(32, "ancladas")), t2=r(w(32, "fondo", 1)), t3=r(w(33, "deriva"))), o)
@sc2(34, "mar")
def cuantas(c, t):
    r = np.random.default_rng(5); n = int(320 * eout(prog(t, w(34, "analistas") - .2, w(34, "6.000") + .6)))
    for i in range(n):
        x, y = 90 + r.random() * 1740, 190 + r.random() * 690; s = 10 + 10 * r.random(); y += 5 * math.sin(t * 2 + i); disc(c, x, y, s, INK)
        for q in range(8): g = q * PI2 / 8 + i; disc(c, x + s * 1.25 * math.cos(g), y + s * 1.25 * math.sin(g), s * .22, ORG)
    big(c, "¿CUÁNTAS?", W / 2, 540, 190, CREAM, prog(t, S[34] - .1, S[34] + .4) * OUT(t, w(34, "analistas"))); k = prog(t, w(34, "2.000") - .3, w(34, "2.000") + .3); big(c, "2.000 a 6.000", W / 2, 540, 180, YEL, k * OUT(t, w(34, "pocas") - .6), "arsenal estimado antes de la guerra"); big(c, "con POCAS alcanza", W / 2, 540, 160, RED, prog(t, w(34, "pocas") - .2, w(34, "pocas") + .3))
def o(c, t, A):
    x, y, v = A("dron"); tag(c, "DRON CON SONAR", x, y, K(t, w(35, "dron") - .1) * OUT(t, w(35, "Encuentra")), YEL, 120, -110, 40); x, y, v = A("heladera"); tag(c, "REFRIGERADOR (CON INQUILINO)", x, y, K(t, w(35, "refrigerador") - .1) * OUT(t, w(35, "Si") + .6), CREAM, 130, -130, 38); x, y, v = A("mina"); tag(c, "MINA", x, y, K(t, w(35, "Si") + .1) * OUT(t, w(35, "explotan") + .1), RED, 120, -90, 44)
sc3(35, "minas", lambda r: dict(shot="dron", t1=r(w(35, "Encuentra")), t2=r(w(35, "Si") + .4), boom=r(w(35, "explotan") + .3)), o)
@sc2(36, cut="diag")
def dicen(c, t):
    k1, k2 = K(t, S[36] - .1), K(t, w(36, "Irán") - .2); person(c, 330, 900, 430, BLUE, t=t, ar=1.6, ar2=.5 * math.sin(t * 4), hat=None); person(c, 1590, 900, 430, GREEN, h(0xc99268), INK, t=t + 1, al=-1.6, al2=-.5 * math.sin(t * 4 + 1)) if k2 > 0 else None
    bubble(c, 520, 210, "En agosto: las rutas principales están limpias de minas", k1, CREAM, False, 46, 560); bubble(c, 1400, 430, "17 de diciembre: dos petroleros chocaron con minas. Hay tantas como peces", k2, TEAL, True, 46, 600)
    for j in range(2):  # los dos petroleros
        q = K(t, w(36, "dos") - .2 + j * .25, .5); x = 760 + j * 400
        if q > 0: tanker(c, x, 800, 250 * q, [DARK, h(0x7a3324)][j], 1, t); u = t - w(36, "chocaron"); [disc(c, x + 20 * math.sin(i + t), 770 - (t * 46 + i * 22) % 110, 10 + 3 * (i % 3), h(0x565f63), .85) for i in range(5)] if u > 0 else None; glow(c, x, 790, 0, 70 + 8 * math.sin(t * 11), ORG, .8) if u > 0 else None
    q = K(t, w(36, "peces") - .4, .8)
    for i in range(22 if q > 0 else 0):  # peces y minas
        x = 620 + (i * 83 + t * (60 + 9 * (i % 5))) % 700; y = 870 + (i % 3) * 22 + 5 * math.sin(t * 3 + i); a = q * clamp((x - 620) / 60) * clamp((1320 - x) / 60)
        if i % 2: poly(c, [(x - 22, y - 9), (x - 12, y), (x - 22, y + 9)], TEAL, a); c.save(); c.translate(x, y); c.scale(1.6, .8); disc(c, 0, 0, 9, TEAL, a); c.restore()
        else: disc(c, x, y, 10, RED, a); [disc(c, x + 13 * math.cos(g), y + 13 * math.sin(g), 2.6, RED, a) for g in (0, 1.05, 2.1, 3.14, 4.2, 5.24)]
    chip(c, "EE.UU.", 330, 880, 36, CREAM, k1, "c"); chip(c, "IRÁN", 1590, 880, 36, TEAL, k2, "c"); stamp(c, "SIN CONFIRMAR", W / 2, 780, prog(t, w(36, "independiente") - .6, w(36, "independiente") - .2), RED, 90, -.05)
def o(c, t, A): big(c, "¿Y SI HAY UNA?", W / 2, 320, 130, YEL, prog(t, w(37, "exista") - .2, w(37, "exista") + .3) * OUT(t, w(37, "Alcanza")), "no hace falta que exista"); big(c, "ALCANZA CON LA DUDA", W / 2, 320, 120, TEAL, prog(t, w(37, "dude") - .5, w(37, "dude")))
sc3(37, "minas", lambda r: dict(shot="duda"), o, off=5)
def o(c, t, A): x, y, v = A("dron"); tag(c, "DRONES BARATOS", x, y, K(t, w(38, "Drones") - .1) * OUT(t, w(38, "lanchas")), YEL, 120, -60, 36); x, y, v = A("costa"); tag(c, "MISILES DESDE LA COSTA", x, y, K(t, w(38, "misiles") - .1) * OUT(t, w(38, "parte")), RED, -60, -80, 36); x, y, v = A("lancha"); tag(c, "LANCHAS RÁPIDAS", x, y, K(t, w(38, "lanchas") - .1) * OUT(t, w(38, "parte")), TEAL, 100, 90, 36); card(c, 110, 190, 480, 180, "tiempo para reaccionar", "MINUTOS", RED, K(t, w(38, "minutos") - .2), None, 84)
sc3(38, "mar", lambda r: dict(shot="ataque", drones=r(w(38, "Drones") - .6), lanchas=r(w(38, "lanchas") - .3), misil=r(w(38, "misiles"))), o)

# ============================================================ 7 EL PRECIO DEL MIEDO
def o(c, t, A):
    big(c, "¿CUÁNTO CUESTA DUDAR?", W / 2, 280, 100, YEL, prog(t, w(39, "precio") - .3, w(39, "precio") + .1) * OUT(t, w(39, "Se") - .1)); chip(c, "SEGURO DE GUERRA", W / 2, 190, 54, YEL, K(t, w(39, "seguro") - .2) * OUT(t, S[40] - .1), "c"); x, y, v = A("barco"); tag(c, "BARCO: US$ 100 MILLONES", x, y, K(t, w(40, "100") - .2), CREAM, -120, -110, 38); x, y, v = A("una"); tag(c, "ANTES: US$ 250.000", x, y, K(t, w(40, "250.000") - .2) * OUT(t, w(40, "octubre") - .1), TEAL, 60, -210, 42)
    card(c, 1330, 170, 490, 185, "ahora, por un cruce", "US$ 6–10 M", RED, K(t, w(40, "seis") - .2), "octubre de 2026", 74)
sc3(39, "obj", lambda r: dict(shot="seguro", antes=r(w(40, "250.000") - .4), ahora=r(w(40, "octubre") - .1), cam=[[0, [-20, 4, 10], [-9, 2.4, 0], 46], [r(S[40]), [-9, 5, 15], [-7, 2.4, 0], 46], [r(w(40, "250.000")), [1, 5, 13], [1, 1.6, 0], 46], [r(w(40, "octubre")) + 3, [5, 7, 21], [2.5, 3, 0], 46], [r(S[41]), [-2, 8, 23], [2, 3, 0], 46]]), o)
@sc2(41, "mar")
def grilla(c, t):
    tr = w(41, "treinta", 1) - .6 if False else w(41, "cada") - .5; k0 = K(t, w(41, "treinta") - .2); card(c, 100, 170, 420, 190, "ataques en noviembre", "30", RED, k0, "atribuidos a Irán", 100); card(c, 100, 385, 420, 190, "cruces con ayuda de EE.UU.", "≈ 900", TEAL, K(t, w(41, "novecientos") - .2), "en noviembre", 92)
    for i in range(30):
        x, y = 690 + (i % 6) * 205, 220 + (i // 6) * 142; q = eout(prog(t, S[41] + .8 + i * .05, S[41] + 1.2 + i * .05)); hit = i == 16 and t > tr
        if q > 0:
            if hit: glow(c, x, y - 20, 0, 130, ORG, .7 + .3 * math.sin(t * 9)); [disc(c, x + 10 + 18 * math.sin(t * 2 + j), y - 50 - (t * 60 + j * 30) % 110, 12 + j * 3, h(0x2a2e33), .8) for j in range(4)]
            tanker(c, x, y, 165 * q, RED if hit else DARK, 1, t)
    big(c, "1 DE CADA 30", 310, 770, 92, YEL, prog(t, tr, tr + .4)); T(c, "Datos: Windward, dic. 2026", 60, 900, 24, DIM, .8)
def o(c, t, A): chip(c, "1 DE CADA 30: ¿TE SUBÍS?", W / 2, 180, 52, YEL, K(t, w(42, "treinta") - .3) * OUT(t, w(42, "cerrar") - .2), "c"); stamp(c, "QUE NADIE SE ANIME", W / 2, 260, prog(t, w(42, "nadie") - .2, w(42, "nadie") + .2), RED, 110, -.04)
sc3(42, "obj", lambda r: dict(shot="avion", uno=r(w(42, "uno") - .2), huye=r(w(42, "pared"))), o)
@sc2(43, "mar")
def puerto(c, t):
    c.rectangle(0, 700, W, 400); c.set_source_rgb(*SEA); c.fill()
    for j in range(3): line(c, [(x, 730 + j * 70 + 8 * math.sin(x / 60 + t * 2 + j)) for x in range(0, W + 20, 20)], TEAL, 4, .4)
    rr(c, 1330, 620, 700, 480, 0, h(0x8c9aa0), 1, INK, 6); [container(c, 1400 + (i % 4) * 130, 500 - (i // 4) * 62 + 58, 128, 60, [ORG, TEAL, YEL, RED, BLUE, GREEN, CREAM][i * 3 % 7]) for i in range(12)]
    line(c, [(1370, 620), (1370, 250), (1140, 250)], YEL, 22); line(c, [(1370, 330), (1270, 250)], YEL, 12); x = 420 + 250 * eout(prog(t, S[43], S[43] + 2.5)); tanker(c, x, 760, 760, t=t); k = K(t, w(43, "entrar") - .5); c.save(); c.translate(1330, 640); c.rotate(-1.2 * (1 - k)); [c.rectangle(-60 * i - 60, -16, 60, 32) or c.set_source_rgb(*(RED if i % 2 else CREAM)) or c.fill() for i in range(5)]; c.restore()
    chip(c, "SIN SEGURO", x, 470, 46, RED, K(t, w(43, "Sin") - .1), "c", WH); stamp(c, "PROHIBIDO ENTRAR", 1180, 330, prog(t, w(43, "entrar") - .2, w(43, "entrar") + .2), RED, 80, -.07); k2 = B(t, w(43, "llave") - .5)
    if k2 > 0: c.save(); c.translate(330, 230); c.scale(k2, k2); rr(c, -150, -40, 300, 80, 26, TEAL, 1, INK, 6); rr(c, -80, -90, 170, 60, 20, ICE, 1, INK, 6); disc(c, -85, 42, 34, INK); disc(c, 90, 42, 34, INK); T(c, "= auto sin llave", 0, 130, 40, CREAM, 1, anchor="c"); c.restore()

# ============================================================ 8 FANTASMA
def o(c, t, A): big(c, "HAY BARCOS QUE SE ANIMAN", W / 2, 300, 110, CREAM, prog(t, w(44, "animan") - .4, w(44, "animan") + .1) * OUT(t, S[45] - .1))
sc3(44, "mar", lambda r: dict(shot="convoy", escort=99, cam=[[0, [40, 3, 6], [0, 4, -4], 46], [7, [26, 8, 26], [0, 4, -4], 50]]), o)
def o(c, t, A): cnt(c, [W / 2, 300, 170, 230, "≈ ", "", "petroleros", w(45, "230") - .4, 1.4, YEL], t, OUT(t, S[46] - .2)); chip(c, "CARGAR → CRUZAR → VOLVER", W / 2, 520, 42, TEAL, K(t, w(45, "volver") - .6) * OUT(t, S[46] - .2), "c"); chip(c, "8 DE CADA 10: SUPERPETROLEROS", W / 2, 190, 48, YEL, K(t, w(46, "Ocho") - .1), "c"); card(c, 1290, 290, 530, 190, "de todos los del planeta", "≈ 1 de cada 6", ORG, K(t, w(46, "sexto") - .3), None, 70)
sc3(45, "obj", lambda r: dict(shot="flota", t0=r(S[45] - .5), vlcc=r(w(46, "Ocho"))), o)
@sc2(47)
def ais(c, t):
    toff = w(47, "apagada"); rr(c, 90, 150, 1140, 720, 26, INK, 1, CREAM, 6); c.save(); gq.rrect(c, 100, 160, 1120, 700, 20); c.clip(); X = lambda lo, la: (110 + (lo - 47.2) * 93 * .9, 850 - (la - 23.2) * 98); c.set_source_rgb(*h(0x0f4a55)); c.paint()
    for q in GEO["R"].values(): rings(c, q, X, h(0x9ab08a), 1, INK, 2)
    r = np.random.default_rng(2)
    for i in range(7): x, y = X(50.4 + r.random() * 4, 26.9 - r.random() * .7 + (i % 2) * .5); poly(c, [(x + 14, y), (x - 9, y - 8), (x - 9, y + 8)], [TEAL, CREAM][i % 2], .8)
    f = prog(t, S[47] + 1, toff + 6); lo, la = 50.4 + 3.4 * f, 26.75 - .5 * f; x, y = X(lo, la); on = t < toff; px, py = X(50.4 + 3.4 * prog(toff, S[47] + 1, toff + 6), 26.75 - .5 * prog(toff, S[47] + 1, toff + 6))
    if on: [(c.new_path(), c.arc(x, y, 18 + 60 * ((t * .9 + j / 2) % 1), 0, PI2), c.set_source_rgba(*YEL, 1 - (t * .9 + j / 2) % 1), c.set_line_width(5), c.stroke()) for j in range(2)]; poly(c, [(x + 24, y), (x - 15, y - 14), (x - 15, y + 14)], YEL)
    else:
        k = K(t, toff + .2); c.new_path(); c.arc(px, py, 40, 0, PI2); c.set_dash([10, 10]); c.set_source_rgba(*RED, .5 + .5 * math.sin(t * 5)); c.set_line_width(5); c.stroke(); c.set_dash([]); T(c, "?", px, py + 22, 60, RED, k, anchor="c", font=FT)
        poly(c, [(x + 24, y), (x - 15, y - 14), (x - 15, y + 14)], TEAL, .0, TEAL, 3)
    if t < toff + 3: rr(c, min(x, px if not on else x) - 40, y + 46, 400, 130, 12, h(0x0c252d), .95 * (1 if on else OUT(t, toff + .3)), YEL, 4); a = 1 if on else OUT(t, toff + .3); T(c, "BARCO DE EJEMPLO", (x if on else px) - 20, y + 86, 28, YEL, a, shadow=False); T(c, "330 m · petrolero · 12 nudos", (x if on else px) - 20, y + 126, 25, WH, a, shadow=False); T(c, "destino: Asia", (x if on else px) - 20, y + 160, 25, DIM, a, shadow=False)
    c.restore(); T(c, "MAPA PÚBLICO DE BARCOS", 130, 205, 26, CREAM, .9, font=MONO, shadow=False); chip(c, "PASO 1", 1500, 230, 60, YEL, K(t, w(47, "uno") - .2), "c"); T(c, "Carga con la señal", 1500, 330, 44, WH, K(t, w(47, "carga") - .1), anchor="c"); T(c, "APAGADA", 1500, 410, 80, RED, K(t, toff - .1), anchor="c", font=FT)
    k = B(t, w(47, "aparato") - .3)
    if k > 0: c.save(); c.translate(1500, 590); c.scale(k, k); rr(c, -120, -70, 240, 140, 14, h(0x2a444c), 1, CREAM, 5); rr(c, -95, -48, 130, 70, 6, h(0x06333a), 1, TEAL, 3); disc(c, 75, -20, 20, RED if t > toff else GREEN); line(c, [(90, -70), (110, -150)], CREAM, 8); T(c, "transmisor (AIS)", 0, 125, 36, CREAM, 1, anchor="c"); c.restore()
    chip(c, "EN EL MAPA, NO EXISTE", 1500, 820, 42, RED, K(t, w(47, "existen") - .5), "c", WH)
def o(c, t, A): x, y, v = A("corr"); chip(c, "PASO 2", 220, 200, 60, YEL, K(t, w(48, "dos") - .2), "c"); tag(c, "CORREDOR SUR, PEGADO A OMÁN", x, y, K(t, w(48, "Omán") - .2), TEAL, 130, 120, 38); x, y, v = A("iran"); tag(c, "LEJOS DE IRÁN", x, y, K(t, w(48, "lejos") - .1), RED, -60, 90, 36)
sc3(48, "mapa", lambda r: dict(shot="corredor", on=r(w(48, "pegado") - .6), cam=[[0, [4, 30, 26], [0, 0, 0], 46], [6, [11, 15, 13], [1.5, 0, 0], 46], [12, [9, 10, 6], [1, 0, -2], 48]]), o)
def o(c, t, A): x, y, v = A("escolta"); tag(c, "BUQUE DE EE.UU.", x, y, K(t, w(48, "Estados") - .2), CREAM, 90, -110, 36); x, y, v = A("heli"); tag(c, "HELICÓPTERO", x, y, K(t, w(48, "helicópteros") - .1), YEL, 100, -70, 34)
sc3(48.5, "mar", lambda r: dict(shot="convoy", escort=r(w(48, "barcos") - .3)), o, at=w(48, "Muchas") - .25, cut="circle")
def o(c, t, A): chip(c, "PASO 3", 220, 200, 60, YEL, K(t, w(49, "tres") - .2) * OUT(t, S[50]), "c"); x, y, v = A("manguera"); tag(c, "MANGUERAS", x, y, K(t, w(49, "mangueras") - .1) * OUT(t, w(49, "Uno") - .3), ORG, 130, -150, 40); x, y, v = A("b"); tag(c, "A ASIA", x, y, K(t, w(49, "Asia") - .2), YEL, 70, -90, 42); x, y, v = A("a"); tag(c, "VUELVE AL GOLFO", x, y, K(t, w(49, "vuelta") - .2), TEAL, -120, -90, 38)
sc3(49, "mar", lambda r: dict(shot="sts", join=r(w(49, "costado", 1)), leave=r(w(49, "Uno") + .4), cam=[[0, [30, 13, 40], [0, 2, 6], 50], [r(w(49, "mangueras")), [13, 9, 22], [2, 3.5, 3.5], 46], [r(w(49, "Uno")), [4, 14, 30], [2, 4, 3.4], 50], [r(S[50]), [-4, 24, 46], [0, 2, 3], 54]]), o)
def o(c, t, A): x, y, v = A("dron"); tag(c, "DRON", x, y, K(t, w(50, "drones") - .3), RED, 90, -60, 40); chip(c, "DOS EDIFICIOS FLOTANTES, ATADOS CON SOGAS", W / 2, 190, 40, CREAM, K(t, w(50, "edificios") - .2) * OUT(t, w(50, "drones") - .4), "c")
sc3(50, "mar", lambda r: dict(shot="sts", join=-6, dron=r(w(50, "drones") - 2.5), cam=[[0, [-22, 6, 20], [2, 5, 3.4], 46], [6, [-10, 7, 18], [3, 4.6, 3.4], 44], [13, [14, 8, 25], [-8, 8, -2], 52]]), o, cut="up")
def ventana(c, x, y, ww, hh, tit, col): rr(c, x, y, ww, hh, 22, INK, 1, CREAM, 5); c.save(); gq.rrect(c, x + 8, y + 8, ww - 16, hh - 16, 16); c.clip(); c.set_source_rgb(*h(0x0f4a55)); c.paint(); X = lambda lo, la: (x + ww / 2 + (lo - 56.35) * .895 * 215, y + hh / 2 + 30 - (la - 26.3) * 215); [rings(c, q, X, h(0x9ab08a) if col == TEAL else h(0x4d6b5a), 1, INK, 2) for q in GEO["L"].values()]; return X
@sc2(51, cut="circle")
def doble(c, t):
    X = ventana(c, 80, 170, 840, 660, "", TEAL); r = np.random.default_rng(4)
    for i in range(2): lo, la = along((.3 + i * .4 + t * .01) % 1); poly(c, [(X(lo, la)[0] + 14, X(lo, la)[1]), (X(lo, la)[0] - 9, X(lo, la)[1] - 9), (X(lo, la)[0] - 9, X(lo, la)[1] + 9)], YEL)
    c.restore(); k = K(t, w(51, "satélites") - .4); chip(c, "PANTALLA PÚBLICA", 500, 170, 36, CREAM, K(t, S[51]), "c"); big(c, "VACÍO", 500, 470, 120, CREAM, prog(t, w(51, "vacío") - .2, w(51, "vacío") + .3))
    if k > 0:
        c.save(); c.translate(1000 * (1 - k), 0); X = ventana(c, 1000, 170, 840, 660, "", ORG); COR = [(55.0, 25.7), (55.6, 26.02), (55.98, 26.3), (56.28, 26.5), (56.6, 26.4), (56.65, 26.0), (56.62, 25.7), (56.8, 25.2), (57.1, 24.85)]
        for i in range(24): f = (i / 24 + t * .012) % 1 * (len(COR) - 1); q = min(int(f), 7); u = f - q; x, y = X(COR[q][0] + (COR[q + 1][0] - COR[q][0]) * u + .05 * math.sin(i * 9), COR[q][1] + (COR[q + 1][1] - COR[q][1]) * u + .04 * math.sin(i * 5)); glow(c, x, y, 0, 26, ORG, .7); disc(c, x, y, 7, YEL)
        sx = 1000 + (t * 190) % 840; line(c, [(sx, 180), (sx, 820)], TEAL, 5, .7); c.restore(); chip(c, "DESDE EL SATÉLITE", 1420, 170, 36, ORG, 1, "c"); c.restore()
    card(c, 1130, 640, 580, 170, "cargas en noviembre, sin Irán", "12,8 millones", YEL, K(t, w(51, "13") - .3), "de barriles por día (Windward/Vortexa)", 66); T(c, "ilustrativo", 100, 815, 24, DIM, .9)
@sc2(52)
def barras(c, t):
    T(c, "PETRÓLEO CARGADO EN EL GOLFO (sin Irán)", 120, 200, 46, CREAM, K(t, S[52]), font=FT); T(c, "millones de barriles por día", 122, 245, 30, DIM, K(t, S[52]), shadow=False)
    for j, (n, v, col, t0) in enumerate((("Antes de la guerra", 14.5, TEAL, w(52, "14,5") - .5), ("Mayo", 1.56, RED, w(52, "14,5") + .5), ("Octubre", 13.3, YEL, w(52, "recuperó") - .4), ("Noviembre", 12.8, YEL, w(52, "recuperó") + .1))):
        k = eout(prog(t, t0, t0 + .9)); y = 320 + j * 135; T(c, n, 120, y + 62, 38, WH, K(t, t0)); n_ = v * k
        for q in range(int(math.ceil(n_))):
            f = min(1, n_ - q); x = 520 + q * 78; c.save(); c.rectangle(x, y, 70 * f, 96); c.clip(); rr(c, x, y + 6, 66, 86, 10, col, 1, INK, 4); line(c, [(x + 2, y + 34), (x + 64, y + 34)], INK, 4, .5); line(c, [(x + 2, y + 64), (x + 64, y + 64)], INK, 4, .5); c.restore()
        T(c, num(v * k, 1), 535 + max(1, n_) * 78, y + 72, 64, col, K(t, t0), font=FT)
    k = K(t, w(52, "mitad") - .2); chip(c, "LA MITAD CAMBIA DE BARCO EN EL MAR", W / 2, 878, 38, ORG, k, "c")
def o(c, t, A): big(c, "CERRADO", 560, 330, 150, RED, prog(t, w(53, "cerrado") - .2, w(53, "cerrado") + .2)); big(c, "…Y EL PETRÓLEO PASA", 1180, 480, 96, TEAL, prog(t, w(53, "pasa") - .3, w(53, "pasa") + .1)); [chip(c, a, 560 + j * 400, 800, 42, YEL, K(t, w(53, b_) - .1), "c") for j, (a, b_) in enumerate((("MÁS CARO", "caro"), ("MÁS LENTO", "lento"), ("MÁS PELIGROSO", "jugándose")))]
sc3(53, "mar", lambda r: dict(shot="convoy", escort=-3, cam=[[0, [-40, 16, 24], [4, 3, -8], 52], [10, [-10, 22, 44], [4, 3, -10], 52]]), o)

# ============================================================ 9 TUBO
def o(c, t, A): big(c, "CON UN TUBO", W / 2, 300, 130, YEL, prog(t, w(54, "tubo") - .2, w(54, "tubo") + .3))
sc3(54, "tierra", lambda r: dict(shot="tubo", cut=99, cam=[[0, [-6, 4.5, 12], [14, 2.6, 0], 52], [7, [8, 5, 13], [22, 2.6, 0], 52]]), o)
def o(c, t, A):
    k = OUT(t, S[56] - .2); x, y, v = A("medio"); tag(c, "1.200 KM DE DESIERTO", x, y, K(t, w(55, "1.200") - .2) * k, CREAM, -120, 170, 40); x, y, v = A("yanbu"); tag(c, "MAR ROJO", x, y, K(t, w(55, "Rojo") - .2) * k, TEAL, 60, -160, 38); x, y, v = A("fuj"); tag(c, "EMIRATOS: SALE DESPUÉS DEL ESTRECHO", x, y, K(t, w(55, "Emiratos") - .1) * k, YEL, 60, 170, 34); card(c, 1350, 170, 470, 180, "llevó en octubre", "5,8 millones", TEAL, K(t, w(55, "6") - .2) * k, "de barriles por día", 64)
sc3(55, "mapa", lambda r: dict(shot="tubos", a=r(w(55, "oleoducto") - .3), b=r(w(55, "Emiratos") - .2)), o)
def o(c, t, A): chip(c, "NO SE PUEDE ESCONDER", W / 2, 190, 50, YEL, K(t, w(56, "esconder") - .3) * OUT(t, w(56, "drones") - .3), "c"); card(c, 110, 180, 460, 180, "ataque con drones", "SEPTIEMBRE", RED, K(t, w(56, "drones") - .2), "parado más de una semana", 60); card(c, 110, 385, 460, 170, "el barril, otra vez", "+ US$ 100", ORG, K(t, w(56, "100") - .3), None, 80)
sc3(56, "tierra", lambda r: dict(shot="tubo", cut=-2, hit=r(w(56, "drones") + .3), cam=[[0, [30, 5, 12], [36, 2.4, 0], 50], [r(w(56, "drones")), [48, 7, 20], [60, 3.4, 0], 50], [r(S[57]), [66, 10, 26], [62, 5, 0], 50]]), o)
def o(c, t, A): cards(c, t, [(w(57, "Arabia") - .1, "Arabia Saudita", "7 → 10 M", "barriles por día (plan)", TEAL), (w(57, "Emiratos") - .1, "Emiratos", "× 2 en 2027", "un segundo tubo", YEL), (w(57, "Irak") - .1, "Irak", "US$ 15.000 M", "tubo nuevo al norte", ORG)], x=1350, y=170, cw=470, ch=172, vs=58); stamp(c, "AÑOS", 480, 300, prog(t, w(57, "años") - .1, w(57, "años") + .2), RED, 130)
sc3(57, "tierra", lambda r: dict(shot="tubo", obra=True, cam=[[0, [18, 7, 24], [31, 3.4, 0], 50], [14, [36, 6, 20], [33, 3.4, 0], 50]]), o)
def o(c, t, A): x, y, v = A("yanbu"); tag(c, "ACÁ TERMINA EL TUBO", x, y, K(t, w(58, "Rojo") - .2) * OUT(t, w(58, "embotellamiento") - .7), TEAL, 80, -170, 38); x, y, v = A("hut"); tag(c, "HUTÍES · YEMEN", x, y, K(t, w(58, "hutíes") - .1), RED, 110, -90, 42); chip(c, "SALIR DE UN EMBOTELLAMIENTO… Y ENTRAR EN OTRO", W / 2, 190, 38, YEL, K(t, w(58, "embotellamiento") - .4), "c")
sc3(58, "mapa", lambda r: dict(shot="tubos", a=-5, b=-5, hut=r(w(58, "hutíes") - .2), cam=[[0, [-12, 30, 28], [-12, 0, 2], 44], [12, [-12, 22, 32], [-13, 0, 12], 46]]), o)

# ============================================================ 10 FACTURA
PX = [("ENE", 60.7, 0, lambda: w(59, "60")), ("ABR", 144, 1, lambda: w(59, "144")), ("JUL", 71.6, 0, lambda: w(59, "144") + 1.2), ("SEP", 107.8, 0, lambda: w(59, "octubre") - .6), ("5 OCT", 154, 1, lambda: w(59, "154")), ("NOV", 96, 0, lambda: w(60, "Esta") - .5), ("17 DIC", 88.7, 0, lambda: w(60, "Esta") + .6)]
@sc2(59)
def precio(c, t):
    T(c, "EL PRECIO DEL BARRIL EN 2026", 110, 190, 56, CREAM, K(t, S[59]), font=FT); T(c, "US$ · cada barrilito = US$ 10", 112, 235, 30, DIM, K(t, S[59]), shadow=False); base = 830; line(c, [(100, base), (1820, base)], CREAM, 5, .8)
    for j, (n, v, kd, f) in enumerate(PX):
        t0 = f() - .5; k = eout(prog(t, t0, t0 + 1)); x = 130 + j * 245; col = ORG if kd else TEAL; col = RED if v > 150 else col; T(c, n, x + 85, base + 48, 34, WH, K(t, t0), anchor="c", font=FT, shadow=False); hh = v * 3.0 * k; q = 0
        while q * 30 < hh: z = min(30, hh - q * 30); rr(c, x, base - q * 30 - z, 170, max(2, z - 3), 7, col, 1, INK, 2); q += 1
        if k > 0: T(c, num(v * k), x + 85, base - hh - 22, 66 if v < 150 else 88, col, K(t, t0), anchor="c", font=FT)
    stamp(c, "RÉCORD", 1195, 228, prog(t, w(59, "récord") - .1, w(59, "récord") + .2), RED, 70); rr(c, 1440, 130, 30, 30, 6, ORG); T(c, "entrega inmediata", 1484, 156, 28, WH, 1, shadow=False); rr(c, 1440, 176, 30, 30, 6, TEAL); T(c, "futuros / promedio", 1484, 202, 28, WH, 1, shadow=False)
    big(c, "¿CUÁNTO SUBIÓ?", W / 2, 540, 150, YEL, prog(t, S[59] + .1, S[59] + .6) * OUT(t, w(59, "barril") - .1)); k = K(t, w(60, "400") - .3); card(c, 1330, 330, 500, 190, "reservas liberadas (AIE)", "400 millones", YEL, k * OUT(t, w(60, "Esta") - .2), "de barriles: la mayor de su historia", 76)
def o(c, t, A): x, y, v = A("barril"); chip(c, "PETRÓLEO: UNA SUBASTA MUNDIAL", W / 2, 180, 46, YEL, K(t, w(61, "subasta") - .4) * OUT(t, S[62]), "c"); x, y, v = A("tu"); tag(c, "TU PAÍS", x, y, K(t, w(61, "tuyo") - .5), TEAL, 120, 100, 40); x, y, v = A("otro"); tag(c, "EL QUE PAGA MÁS", x, y, K(t, w(62, "lleva") - .4), ORG, -160, -120, 40)
sc3(61, "tierra", lambda r: dict(shot="subasta", puja=r(w(61, "subasta")), dur=r(w(62, "lleva")) - r(w(61, "subasta")), vende=r(w(62, "lleva") - .3)), o)
@sc2(62.5, "carta", at=w(62, "Por") - .25, cut="diag")
def bus(c, t):
    def bx(x, y, col, s_, sub, k, kn):
        c.save(); c.translate(x + 900 * (1 - k) * (-1 if x < 900 else 1), y); rr(c, -270, -190, 540, 250, 34, col, 1, INK, 8); [rr(c, -240 + i * 125, -160, 105, 90, 10, ICE, 1, INK, 5) for i in range(4)]; b = t * 8; [(disc(c, q, 64, 48, INK), disc(c, q, 64, 22, CREAM), line(c, [(q - 18 * math.cos(b), 64 - 18 * math.sin(b)), (q + 18 * math.cos(b), 64 + 18 * math.sin(b))], INK, 5)) for q in (-160, 160)]; T(c, sub, 0, -18, 40, INK, 1, anchor="c", font=FT, shadow=False); c.restore(); chip(c, s_, x, y - 270, 50, INK, kn, "c", CREAM)
    line(c, [(0, 760), (W, 760)], INK, 10, .8); line(c, [(-(t * 400) % 160 - 160 + i * 160, 820) for i in range(1)] + [(W, 820)], INK, 0, 0); [line(c, [((i * 200 - t * 420) % 2200 - 140, 830), ((i * 200 - t * 420) % 2200 - 30, 830)], INK, 10, .4) for i in range(11)]
    bx(520, 690 + 4 * math.sin(t * 9), YEL, "LIMA", "VIAJE EN AUTOBÚS", K(t, w(62, "Por") - .2, .7), K(t, w(62, "Lima") - .2)); k = K(t, w(62, "pasillo"), .7); bx(1370, 690 + 4 * math.sin(t * 9 + 1), ORG, "BOGOTÁ", "ENVÍO", k, K(t, w(62, "Bogotá") - .2)); [arrow(c, x, 330, x, 190 - 12 * math.sin(t * 5), RED, 14, q) for x, q in ((830, K(t, w(62, "Lima"))), (1690, K(t, w(62, "Bogotá"))))]
def o(c, t, A): L = [("PAKISTÁN Y FILIPINAS", "semana de 4 días", "cuatro", YEL), ("INDIA", "el gas, primero para las casas", "India", TEAL)]; [card(c, 1260, 170 + j * 170, 560, 150, a, b_, col, K(t, w(63, q) - .3) * OUT(t, w(63, "Tailandia") - .3), None, 46) for j, (a, b_, q, col) in enumerate(L)]; x, y, v = A("asc"); tag(c, "ASCENSOR: NO", x, y, K(t, w(63, "Tailandia") + .3), RED, 60, -50, 36); x, y, v = A("ac"); tag(c, "AIRE: 27 °C", x, y, K(t, w(63, "Tailandia")), TEAL, -40, 110, 36); big(c, "¡POR LA ESCALERA!", 900, 250, 100, YEL, prog(t, w(63, "escaleras") - .2, w(63, "escaleras") + .3))
sc3(63, "tierra", lambda r: dict(shot="escalera"), o)
def o(c, t, A): x, y, v = A("bolsas"); tag(c, "UREA: COMIDA PARA PLANTAS", x, y, K(t, w(64, "urea") - .2) * OUT(t, w(64, "doble") - .5), CREAM, 110, -120, 38); card(c, 1310, 180, 500, 185, "urea: pico de abril", "más del doble", RED, K(t, w(64, "doble") - .3), "que en noviembre (Banco Mundial)", 62); chip(c, "A 12.000 KM DEL GOLFO", W / 2, 840, 42, YEL, K(t, w(64, "doce") - .3), "c")
sc3(64, "tierra", lambda r: dict(shot="campo", bolsas=r(w(64, "fertilizantes") - .2), seca=r(w(64, "doble"))), o)

# ============================================================ 11 LATAM
LX = dict(z=13.2, x0=-95.5, y0=13.5); CEN = {"NIC": (-85, 12.8), "HND": (-86.6, 15), "SLV": (-88.9, 13.7), "PRY": (-58.4, -23.4), "CHL": (-71, -32), "GUY": (-58.9, 5), "BRA": (-52, -10), "COL": (-73.2, 4), "ECU": (-78.5, -1.5), "ARG": (-65, -36)}
def lat(c, t, view):
    z, lo0, la0 = view; X = lambda lo, la: (W / 2 + (lo - lo0) * z, 520 - (la - la0) * z * 1.03); lose = {"NIC": w(64 + 2, "Nicaragua"), "HND": w(66, "Honduras"), "SLV": w(66, "Salvador"), "PRY": w(66, "Paraguay"), "CHL": w(66, "Chile")}; win = {"GUY": w(67, "Guyana"), "BRA": w(67, "Brasil"), "COL": w(67, "Colombia"), "ECU": w(67, "Ecuador"), "ARG": w(67, "Argentina")}
    for k_, P in LAT.items():
        a = K(t, lose.get(k_, 1e9) - .2, .4); b_ = K(t, win.get(k_, 1e9) - .2, .4); base = h(0x24707a); col = [base[q] * (1 - max(a, b_)) + (RED if a > 0 else GREEN)[q] * max(a, b_) for q in range(3)]; rings(c, P, X, col, 1, INK, 3)
    return X
@sc2(65)
def la1(c, t):
    X = lat(c, t, (13.5, -62, -17)); k1, k2 = K(t, w(65, "vende") - .2), K(t, w(65, "compra") - .2); k = B(t, w(65, "vende") - .2)
    if k1 > 0: c.save(); c.translate(400, 480); c.scale(k, k); rr(c, -230, -150, 460, 300, 24, h(0x0c252d), .94, GREEN, 6); T(c, "VENDE", 0, -50, 90, GREEN, 1, anchor="c", font=FT); T(c, "sube el precio:", 0, 20, 36, WH, 1, anchor="c"); T(c, "entra dinero", 0, 80, 48, GREEN, 1, anchor="c", font=FT); c.restore()
    k = B(t, w(65, "compra") - .2)
    if k2 > 0: c.save(); c.translate(1520, 480); c.scale(k, k); rr(c, -230, -150, 460, 300, 24, h(0x0c252d), .94, RED, 6); T(c, "COMPRA", 0, -50, 90, RED, 1, anchor="c", font=FT); T(c, "sube el precio:", 0, 20, 36, WH, 1, anchor="c"); T(c, "sale dinero", 0, 80, 48, RED, 1, anchor="c", font=FT); c.restore()
@sc2(66, cut="zoom")
def la2(c, t):
    q = ease(prog(t, w(66, "sur") - .1, w(66, "sur") + 1)); v = (46 + (19 - 46) * q, -83 + (-62 + 83) * q, 13 + (-28 - 13) * q); X = lat(c, t, v)
    for k_, n, s_ in (("NIC", "Nicaragua", "−1,69"), ("HND", "Honduras", "−1,67"), ("SLV", "Salvador", "−1,26"), ("PRY", "Paraguay", "−1,12"), ("CHL", "Chile", "−1,03")):
        x, y = X(*CEN[k_]); sur = k_ in ("PRY", "CHL"); a = K(t, w(66, n) - .1) * (1 if sur else 1 - q); dx = {"NIC": 190, "HND": 60, "SLV": -230, "PRY": 260, "CHL": -260}[k_]; dy = {"NIC": 90, "HND": -150, "SLV": 110, "PRY": -60, "CHL": 40}[k_]
        if a > 0: disc(c, x, y, 10, CREAM, a); line(c, [(x, y), (x + dx * a, y + dy * a)], CREAM, 4, a); card(c, x + dx - 130 + (60 * (1 - a) if 0 else 0), y + dy - 75, 300, 130, {"SLV": "El Salvador"}.get(k_, n), s_, RED, a, None, 62)
    chip(c, "CAMBIO EN LA BALANZA COMERCIAL, EN PUNTOS DEL PIB", W / 2, 170, 32, CREAM, K(t, w(66, "CEPAL") - .1), "c"); T(c, "CEPAL, julio 2026, con el barril a US$ 86", 60, 900, 24, DIM, .9)
@sc2(67, cut="up")
def la3(c, t):
    X = lat(c, t, (16.5, -52, -17)); x, y = X(*CEN["GUY"]); k = K(t, w(67, "Guyana") - .1); tag(c, "GUYANA: +17 PUNTOS DEL PIB", x, y, k, GREEN, 110, -60, 42)
    for k_, n in (("BRA", "Brasil"), ("COL", "Colombia"), ("ECU", "Ecuador")): x, y = X(*CEN[k_]); chip(c, n.upper(), x - (120 if k_ == "ECU" else 0), y, 32, CREAM, K(t, w(67, n) - .1), "c")
    ta = w(67, "Argentina"); x, y = X(*CEN["ARG"]); chip(c, "ARGENTINA", x, y, 32, CREAM, K(t, ta - .1), "c"); card(c, 1290, 440, 530, 180, "Argentina: petróleo exportado", "US$ 8.923 M", GREEN, K(t, w(67, "9.000") - .4), "enero a octubre de 2026", 66); card(c, 1290, 640, 530, 180, "contra el año anterior", "+ 65 %", YEL, K(t, w(67, "65") - .3), None, 92)
@sc2(68, cut="whip")
def la4(c, t):
    X = lambda lo, la: (W / 2 + (lo - 20) * 5.6, 560 - (la - 8) * 5.8); mapa(c, X, h(0x1b5c66))
    for j, (a, n, t0) in enumerate((((-45, -23), "SUDAMÉRICA", w(68, "Sudamérica")), ((-94, 29), "EE.UU.", w(68, "Estados")))):
        x0, y0 = X(*a); x1, y1 = X(118, 28 - j * 8); k = K(t, t0 - .3, 1); mx, my = (x0 + x1) / 2, 900 if j == 0 else 180; P = [((1 - u) ** 2 * x0 + 2 * u * (1 - u) * mx + u * u * x1, (1 - u) ** 2 * y0 + 2 * u * (1 - u) * my + u * u * y1) for u in np.linspace(0, max(.001, k), 50)]
        if k > 0: line(c, P, GREEN if j == 0 else YEL, 10, .9); [tanker(c, *P[int(((t * .12 + q / 3) % 1) * 49)], 100, t=t) for q in range(3)] if k > .97 else None; chip(c, n, x0, y0 - 50, 38, GREEN if j == 0 else YEL, K(t, t0), "c")
    x, y = X(118, 28); glow(c, x, y, 0, 130, TEAL, .6); chip(c, "ASIA BUSCA PETRÓLEO", x, y - 130, 38, TEAL, K(t, w(68, "Asia") - .2), "c"); x, y = X(56.5, 26.5); k = K(t, w(68, "Asia")); [line(c, [(x - 20 * k, y - 20 * s * k), (x + 20 * k, y + 20 * s * k)], RED, 10) for s in (-1, 1)]; chip(c, "MAYO 2026: RÉCORD DE EXPORTACIÓN DE EE.UU.", W / 2, 870, 34, YEL, K(t, w(68, "nunca") - .6), "c"); T(c, "rutas ilustrativas", 60, 900, 24, DIM, .8)
def o(c, t, A): k = K(t, w(69, "país") - .1); chip(c, "QUE GANE EL PAÍS ≠ QUE GANES VOS", W / 2, 180, 48, YEL, K(t, w(69, "vos") - .4), "c"); x, y, v = A("persona"); tag(c, "VOS", x, y, K(t, w(69, "vos")), TEAL, 150, -100, 44)
sc3(69, "tierra", lambda r: dict(shot="surtidor", sube=r(w(69, "sube") - .2), fin=r(w(69, "surtidor") + .6)), o)

# ============================================================ 12 ATRAPADOS
def o(c, t, A): cnt(c, [1480, 290, 120, 20000, "≈ ", "", "marinos atrapados · abril", w(71, "20.000") - .5, 1.4, YEL], t, OUT(t, w(71, "julio") - .2)); cnt(c, [1480, 290, 120, 6000, "+ ", "", "seguían atrapados · julio", w(71, "6.000") - .4, .9, ORG], t); chip(c, "INDIA · FILIPINAS · MUCHOS MÁS", 1440, 480, 34, CREAM, K(t, w(71, "India") - .1), "c")
sc3(70, "mar", lambda r: dict(shot="marino"), o)
def o(c, t, A): card(c, 110, 180, 470, 180, "barcos abandonados", "9", RED, K(t, w(72, "nueve") - .2), "por sus dueños (ONU)", 100); card(c, 110, 380, 470, 170, "tripulantes a bordo", "93", YEL, K(t, w(72, "93") - .2), None, 100); [chip(c, a, 700 + j * 330, 850, 40, CREAM, K(t, w(72, b_) - .1), "c") for j, (a, b_) in enumerate((("CASI SIN COMIDA", "comida"), ("SIN AGUA", "agua"), ("SIN SUELDO", "cobrar"), ("SIN LLAMADAS", "llamar")))]
sc3(72, "mar", lambda r: dict(shot="fila", cam=[[0, [30, 12, 34], [0, 2, -12], 50], [13, [12, 24, 44], [0, 1, -24], 52]]), o)
@sc2(73, "noche", cut="fade")
def velas(c, t):
    n = 24
    for i in range(n):
        k = K(t, S[73] + .2 + i * .07); x, y = 300 + (i % 12) * 120, 480 + (i // 12) * 170 + 8 * math.sin(t * 1.2 + i); glow(c, x, y - 20, 0, 80, YEL, .5 * k); poly(c, [(x - 40, y), (x + 40, y), (x + 26, y + 24), (x - 26, y + 24)], CREAM, k); poly(c, [(x - 22, y), (x + 22, y), (x, y - 40)], WH, k); disc(c, x, y - 12, 6 + 2 * math.sin(t * 9 + i), ORG, k)
    T(c, "24 marinos", W / 2, 290, 120, CREAM, K(t, w(73, "veinte") - .3), anchor="c", font=FT); T(c, "murieron en 2026, según los registros públicos hasta diciembre", W / 2, 350, 34, DIM, K(t, w(73, "veinte")), anchor="c"); T(c, "Estaban trabajando.", W / 2, 840, 60, YEL, K(t, w(73, "trabajando") - .4), anchor="c", font=FT)
def o(c, t, A): pass
sc3(74, "obj", lambda r: dict(shot="cosas", ts=[r(w(74, "teléfono") - .2), r(w(74, "ropa") - .2), r(w(74, "café") - .2)]), lambda c, t, A: chip(c, "Y LO TRAJO GENTE QUE CASI NUNCA VEMOS", W / 2, 180, 42, YEL, K(t, w(74, "gente") - .2), "c"))

# ============================================================ 13 LEY
def o(c, t, A):
    k = OUT(t, S[76] - .2); chip(c, "¿DE QUIÉN ES?", W / 2, 190, 60, YEL, K(t, w(75, "quién") - .2) * k, "c"); x, y, v = A("mi"); tag(c, "MAR DE IRÁN", x, y, K(t, w(76, "Irán") - .1), GREEN, 120, -90, 40); x, y, v = A("mo"); tag(c, "MAR DE OMÁN", x, y, K(t, w(76, "Omán") - .1), ORG, 170, 130, 40); card(c, 110, 180, 430, 170, "mar de cada país", "22 km", CREAM, K(t, w(76, "22") - .2), "desde la costa", 84); chip(c, "SE TOCAN: NO QUEDA AGUA DE NADIE", W / 2, 860, 40, YEL, K(t, w(76, "tocan") - .1), "c"); esquema(c, t, "aproximado")
sc3(75, "mapa", lambda r: dict(shot="aguas", ir=r(w(76, "Irán") - .3), om=r(w(76, "Omán") - .3), pin=r(w(76, "tocan"))), o)
@sc2(77, "carta")
def pasillo(c, t):
    rr(c, 240, 190, 1440, 690, 10, h(0xe3c58e), 1, INK, 8); c.rectangle(244, 780, 1432, 96); c.set_source_rgb(*h(0x9a6a48)); c.fill()
    for i, (x, col, s_) in enumerate(((330, GREEN, "IRÁN"), (1350, ORG, "OMÁN"))): rr(c, x, 340, 240, 440, 8, col, 1, INK, 7); disc(c, x + (205 if i == 0 else 35), 570, 14, YEL); chip(c, s_, x + 120, 290, 38, INK, 1, "c", CREAM)
    for i in range(4): x = (t * 210 + i * 520) % 2080 - 80; c.save(); c.rectangle(244, 190, 1432, 690); c.clip(); person(c, x, 850, 300, [YEL, TEAL, RED, BLUE][i], [h(0xd9a07a), h(0x9a6a48)][i % 2], INK, t=t * 2 + i, al=-.5 * math.sin(t * 6 + i), ar=.5 * math.sin(t * 6 + i)); c.restore()
    chip(c, "PASO EN TRÁNSITO: TODOS PUEDEN PASAR, SIEMPRE", W / 2, 130, 42, TEAL, K(t, w(77, "siempre") - .3), "c"); chip(c, "SIN PEDIR PERMISO", W / 2, 470, 44, YEL, K(t, w(77, "permiso") - .3), "c")
def o(c, t, A): card(c, 1330, 170, 490, 180, "oficina iraní del estrecho", "MAYO 2026", YEL, K(t, w(78, "oficina") - .2) * OUT(t, w(78, "2") - .2), "permisos y tarifas", 62); card(c, 1330, 170, 490, 180, "un barco habría pagado", "US$ 2 millones", RED, K(t, w(78, "2") - .2), "en marzo, según reportes", 62); stamp(c, "ONU MARÍTIMA: NO", 520, 280, prog(t, w(78, "rechazó") - .2, w(78, "rechazó") + .2), RED, 84, -.06)
sc3(78, "obj", lambda r: dict(shot="peaje", paga=r(w(78, "2") - .2), open=r(w(78, "2") + 2)), o)
@sc2(79)
def estrechos(c, t):
    X = lambda lo, la: (W / 2 + (lo - 55) * 9.3, 620 - (la - 12) * 9.6); mapa(c, X, h(0x1b5c66)); L = [("ORMUZ", 56.5, 26.5, w(79, "acá") - .2, RED), ("MALACA", 100.5, 3.2, w(79, "Malaca") - .2, YEL), ("BAB EL-MANDEB", 43.3, 12.6, w(79, "cada") - .5, ORG), ("GIBRALTAR", -5.6, 35.9, w(79, "cada") - .2, ORG), ("DOVER", 1.4, 51, w(79, "cada") + .1, ORG)]
    for n, lo, la, t0, col in L:
        k = B(t, t0, .5)
        if k > .01 and t > t0: x, y = X(lo, la); glow(c, x, y, 0, 80, col, .6); c.save(); c.translate(x, y); c.scale(k, k); disc(c, 0, 0, 12, col); line(c, [(0, 0), (0, -70)], CREAM, 7); [poly(c, [(q * 26, -82), (q * 26 + 26, -82), (q * 26 + 26, -62), (q * 26, -62)], RED if q % 2 == 0 else CREAM) for q in range(5)]; c.restore(); chip(c, n, x, y + 48, 32, col, K(t, t0 + .1), "c")
    big(c, "¿POR QUÉ LE IMPORTA AL RESTO?", W / 2, 540, 96, YEL, prog(t, S[79] - .1, S[79] + .4) * OUT(t, w(79, "acá") - .6)); card(c, 1300, 170, 520, 185, "por Malaca pasa", "todavía más", YEL, K(t, w(79, "más") - .3), "25 M de barriles/día (2025)", 70)
@sc2(80, cut="circle")
def posturas(c, t):
    k1, k2 = K(t, S[80] - .1), K(t, w(80, "Estados") - .2)
    for k, x, col, tit, L in ((k1, 120, GREEN, "IRÁN DICE", [("Nunca aceptó esa regla", "aceptó"), ("Puede controlar y cobrar", "controlar"), ("Lo están atacando y bloqueando", "atacando")]), (k2, 1000, BLUE, "EE.UU. DICE", [("El paso es libre", "libre"), ("El bloqueo es para presionar a Irán", "presionar")])):
        if k <= 0: continue
        c.save(); c.translate(0, 900 * (1 - k)); rr(c, x, 190, 800, 640, 26, h(0x0c252d), .94, col, 6); T(c, tit, x + 50, 300, 76, col, 1, font=FT); line(c, [(x + 50, 335), (x + 750, 335)], col, 5)
        for j, (s_, q) in enumerate(L):
            a = K(t, w(80, q) - .2); y = 430 + j * 130
            if a > 0: disc(c, x + 72, y - 14, 16 * a, col); [T(c, z, x + 112, y + m * 50, 46, WH, a, shadow=False) for m, z in enumerate(wrap(c, s_, 46, 640, l2.FB))]
        c.restore()
@sc2(81, "carta", cut="up")
def tratado(c, t):
    c.save(); paper(c, 560, 150 + 900 * (1 - K(t, S[81] - .1, .6)), 800, 720, 1, -.02); rr(c, 0, 0, 800, 720, 14, WH, 1, INK, 5); T(c, "TRATADO DEL MAR", 400, 110, 64, INK, 1, anchor="c", font=FT, shadow=False); T(c, "1982 · unos 170 países", 400, 165, 38, SEA, K(t, w(81, "1982") - .2), anchor="c", shadow=False); [line(c, [(80, 220 + i * 34), (720 - (i * 73) % 160, 220 + i * 34)], STEEL, 8, .6) for i in range(7)]
    for j, (n, q, col) in enumerate((("IRÁN", "Irán", GREEN), ("EE.UU.", "Estados", BLUE))): x = 90 + j * 350; line(c, [(x, 600), (x + 270, 600)], INK, 5); T(c, n, x + 135, 655, 46, col, 1, anchor="c", font=FT, shadow=False); (c.save(), c.translate(x + 135, 545), c.rotate(-.08), chip(c, "SIN RATIFICAR", 0, 0, 34, RED, K(t, w(81, q) - .1, .3), "c", WH), c.restore())
    c.restore(); person(c, 290, 900, 360, TEAL, t=t, face="o", al=-2.2 * K(t, w(81, "tampoco")), ar=.3); person(c, 1620, 900, 360, ORG, h(0x9a6a48), INK, t=t + 1, face="o", ar=2.2 * K(t, w(81, "tampoco")))

# ============================================================ 14 CÓMO TERMINA
def o(c, t, A): x, y, v = A("izq"); chip(c, "LLAVE DE IRÁN", x, 850, 42, GREEN, K(t, w(82, "llave") - .1), "c"); x, y, v = A("der"); chip(c, "LLAVE DE EE.UU.", x, 850, 42, ORG, K(t, w(82, "uno") - .1), "c")
sc3(82, "obj", lambda r: dict(shot="puerta", a=r(w(82, "dos")) - .3, b=r(w(82, "dos")), keys=r(w(82, "llave") - .3)), o)
@sc2(83)
def demandas(c, t):
    big(c, "2 DÍAS", 420, 330, 150, YEL, prog(t, w(83, "dos") - .3, w(83, "dos") + .1), "y abre, dice Irán"); chip(c, "PERO PIDE 7 COSAS", 420, 510, 44, ORG, K(t, w(83, "siete") - .3), "c"); L = [("Que termine el bloqueo", "bloqueo"), ("Que se levanten las sanciones", "sanciones"), ("Su dinero congelado", "congelado"), ("Fin de los ataques", 0), ("Compensación por los daños", 0), ("Garantías", 0), ("Retiro de tropas de EE.UU.", 0)]
    for j, (s_, q) in enumerate(L):
        t0 = w(83, q) - .4 if q else w(83, "congelado") + .2 + (j - 3) * .16; k = K(t, t0); y = 185 + j * 94
        if k > 0: x = 860 + 120 * (1 - k); rr(c, x, y, 900, 78, 14, h(0x0c252d), .92 * k, ORG if q else STEEL, 4); T(c, str(j + 1), x + 44, y + 56, 52, YEL, k, anchor="c", font=FT, shadow=False); T(c, s_, x + 90, y + 52, 40, WH, k, shadow=False)
    stamp(c, "INACEPTABLE (EE.UU.)", 1250, 520, prog(t, w(83, "inaceptable") - .2, w(83, "inaceptable") + .2), RED, 100, -.08); chip(c, "MEDIADORES: CATAR Y PAKISTÁN", 420, 780, 36, TEAL, K(t, w(83, "mediadores") - .2), "c"); T(c, "lista previa de demandas; no hay texto oficial", 60, 900, 24, DIM, K(t, w(83, "congelado")) * .9)
def camino(c, n, s_, col, k): chip(c, f"CAMINO {n}", 260, 190, 48, YEL, k, "c"); chip(c, s_, W / 2 + 120, 190, 48, col, k, "c")
def o(c, t, A): camino(c, 1, "ACUERDO POR ETAPAS", GREEN, K(t, w(84, "Uno") - .1)); stamp(c, "JUNIO: SE ROMPIÓ", W / 2, 700, prog(t, w(84, "rompió") - .2, w(84, "rompió") + .1), RED, 96)
sc3(84, "obj", lambda r: dict(shot="puerta", a=-5, b=-5, keys=-5, open=r(w(84, "etapas")), reclose=r(w(84, "rompió") - .4), cam=[[0, [8, 9, 30], [0, 6, 0], 50], [12, [-4, 8, 24], [0, 6, 0], 50]]), o)
def o(c, t, A): camino(c, 2, "TODO SIGUE IGUAL", ORG, K(t, w(85, "Dos") - .1))
sc3(85, "mapa", lambda r: dict(shot="corredor", on=-5, esc=-5, cam=[[0, [9, 11, 8], [1, 0, -1], 48], [9, [3, 20, 17], [0, 0, -1], 48]]), o)
def o(c, t, A): camino(c, 3, "UN GOLPE GRANDE", RED, K(t, w(85, "Tres") - .1)); chip(c, "PRECIOS ↑↑", W / 2, 820, 60, RED, K(t, w(85, "precios") - .1), "c", WH)
sc3(85.5, "tierra", lambda r: dict(shot="tubo", cut=99, hit=r(w(85, "golpe") + .5), cam=[[0, [44, 6, 18], [60, 3.4, 0], 50], [9, [68, 10, 27], [62, 6, 0], 50]]), o, at=w(85, "Tres") - .25, cut="diag")
@sc2(86, "mar")
def poder(c, t):
    T(c, "EL PODER DE ORMUZ", W / 2, 200, 70, CREAM, K(t, S[86]), anchor="c", font=FT); f = 1 - .16 * sum(K(t, w(86, q) - .1, .8) for q in ("tubo", "panel", "pozo")); rr(c, 260, 250, 1400, 100, 50, INK, 1, CREAM, 5); rr(c, 270, 260, 1380 * f, 80, 40, [ORG, YEL][0], 1); 
    for j, (q, s_, x) in enumerate((("tubo", "TUBOS", 420), ("panel", "PANELES SOLARES", 960), ("pozo", "OTROS POZOS", 1500))):
        k = B(t, w(86, q) - .2)
        if t < w(86, q) - .2: continue
        c.save(); c.translate(x, 640); c.scale(k, k); disc(c, 0, 0, 175, CREAM); disc(c, 0, 0, 160, DARK)
        if j == 0: rr(c, -130, -28, 260, 56, 10, TEAL, 1, INK, 6); [rr(c, z, -40, 18, 80, 5, CREAM, 1, INK, 4) for z in (-90, 0, 80)]; [disc(c, -120 + ((t * 120 + i * 60) % 240), 0, 9, INK) for i in range(4)]
        elif j == 1: disc(c, 70, -80, 34 + 3 * math.sin(t * 4), YEL); poly(c, [(-110, 60), (40, 60), (90, -30), (-60, -30)], BLUE, 1, CREAM, 6); [line(c, [(-110 + i * 50, 60), (-60 + i * 50, -30)], CREAM, 4) for i in (1, 2)]; line(c, [(-85, 15), (65, 15)], CREAM, 4); line(c, [(-10, 60), (-10, 110)], CREAM, 10)
        else: a = .3 * math.sin(t * 2.5); line(c, [(-60, 90), (0, -30), (60, 90)], CREAM, 12); c.save(); c.translate(0, -30); c.rotate(a); line(c, [(-100, 0), (90, 0)], ORG, 18); rr(c, -125, -10, 34, 60, 8, ORG, 1, INK, 4); c.restore(); line(c, [(-108, -30 + 100 * -math.sin(a) + 40), (-108, 100)], CREAM, 5)
        c.restore(); chip(c, s_, x, 850, 34, YEL, K(t, w(86, q)), "c")

# ============================================================ CIERRE
def o(c, t, A): x, y, v = A("barco"); u = t - w(87, "señal"); [((c.new_path(), c.arc(x, y, 20 + 160 * ((t * .7 + j / 3) % 1), 0, PI2), c.set_source_rgba(*YEL, .9 * (1 - (t * .7 + j / 3) % 1) * K(t, w(87, "señal"))), c.set_line_width(6), c.stroke()) if u > 0 else None) for j in range(3)]; tag(c, "ACÁ ESTOY OTRA VEZ", x, y, K(t, w(87, "señal")), GREEN, 120, -100, 40)
sc3(87, "mar", lambda r: dict(shot="amanece", on=r(w(87, "señal")), dawn=r(w(87, "cruzó") + 1)), o)
@sc2(88, "mar")
def recap(c, t):
    L = [("1", "Un pasillo de menos de 40 km", "por ahí pasaba un quinto del petróleo del mundo", S[88] + .6, YEL), ("2", "No hace falta hundir barcos", "para cerrar un estrecho alcanza con el miedo", w(89, "Dos") - .2, ORG), ("3", "Cerrado… y pasa igual", "pero la cuenta la pagamos todos", w(89, "tres") - .2, TEAL)]
    for j, (n, a, b_, t0, col) in enumerate(L):
        k = K(t, t0, .5); y = 180 + j * 225
        if k > 0: c.save(); c.translate(-1500 * (1 - back(k)) if k < 1 else 0, 0); rr(c, 200, y, 1520, 195, 24, h(0x0c252d), .94, col, 6); flag(c, 240, y + 38, 100, j * 3 + 1); T(c, n, 450, y + 138, 120, col, 1, anchor="c", font=FT); T(c, a, 540, y + 92, 64, WH, 1, font=FT, shadow=False); T(c, b_, 540, y + 148, 40, DIM, 1, shadow=False); c.restore()
@sc2(90)
def preg(c, t):
    X = lambda lo, la: (W / 2 + (lo - 56.4) * .895 * 330, 560 - (la - 26.35) * 330); [rings(c, q, X, h(0x1b5c66), .9, TEAL, 3) for q in GEO["L"].values()]; big(c, "¿DE QUIÉN SON LOS ESTRECHOS?", W / 2, 270, 92, YEL, prog(t, S[90] + .4, S[90] + .9)); k1, k2 = B(t, w(90, "todos") - .3), B(t, w(90, "países") - .3)
    for k, x, s_, col in ((k1 if t > w(90, "todos") - .3 else 0, 560, "DE TODOS", TEAL), (k2 if t > w(90, "países") - .3 else 0, 1360, "DE QUIEN TIENE LA COSTA", ORG)):
        if k > 0: c.save(); c.translate(x, 540); c.scale(k, k); rr(c, -360, -100, 720, 200, 40, col, 1, INK, 8); q = 84; 
        if k > 0:
            while tw_(c, s_, q, FT) > 640: q -= 2
            T(c, s_, 0, q * .35, q, INK, 1, anchor="c", font=FT, shadow=False); c.restore()
    chip(c, "TE LEO Y TE RESPONDO EN LOS COMENTARIOS", W / 2, 800, 42, CREAM, K(t, w(90, "comentarios") - .2), "c"); [tanker(c, (t * 90 + i * 700) % 2300 - 200, 900, 180, t=t) for i in range(3)]
@sc2(91, "noche", cut="up")
def fin(c, t):
    for q, col in enumerate((SEA, DARK)): line(c, [(x, 800 + q * 110 + 14 * math.sin(x / 150 + t * 1.3 + q)) for x in range(-20, W + 40, 20)], TEAL, 5, .25)
    V.sc_endcard(c, {}, t - S[91], 10, K(t, S[91] - .2, .6)); tanker(c, (t - E(91)) * 330 - 150, 985, 240, t=t) if t > E(91) else None
# ============================================================ FRASES AGREGADAS (ids 200+)
def o(c, t, A): x, y, v = A("sau"); card(c, 110, 180, 450, 180, "crudo por Ormuz", "38 % SAUDITA", YEL, K(t, w(200, "4") - .3), "2024 (EIA)", 62); chip(c, "ARABIA SAUDITA", x, y, 36, YEL, K(t, w(200, "Arabia") - .1), "c"); x, y, v = A("irq"); tag(c, "IRAK: ≈ 90 % SALÍA POR ACÁ", x, y, K(t, w(200, "90") - .3), ORG, 130, -110, 40); x, y, v = A("hor"); tag(c, "LA ÚNICA PUERTA", x, y, K(t, w(200, "sin", 1) - .3), RED, -140, 160, 40)
sc3(200, "mapa", lambda r: dict(shot="golfo", pop=dict(SAU=r(w(200, "Arabia") - .3), IRQ=r(w(200, "Irak") - .3), KWT=90, ARE=90, QAT=90, IRN=90), flow=-9, ring=r(w(200, "puerta")), tapon=r(w(200, "cierra") - .1), cam=[[0, [0, 40, 32], [0, 0, 0], 44], [9, [4, 30, 22], [1, 0, -5], 44], [17, [15, 22, 17], [10, 0, -4], 44]]), o)
def o(c, t, A): chip(c, "18 DE ABRIL DE 1988: LA RESPUESTA", W / 2, 180, 46, YEL, K(t, S[201] + .3), "c")
sc3(201, "mar", lambda r: dict(shot="incendio", cam=[[0, [16, 5, 20], [-4, 9, -40], 48], [9, [2, 9, 8], [-4, 9, -40], 48]]), o)
def o(c, t, A): stamp(c, "AÑOS 80: NUNCA CERRADO DEL TODO", W / 2, 250, prog(t, w(201, "nunca") - .2, w(201, "nunca") + .2) * OUT(t, w(201, "Esta") - .2), TEAL, 74, -.03); stamp(c, "2026: SÍ", W / 2, 250, prog(t, w(201, "sí") - .2, w(201, "sí") + .1), RED, 130, -.05); chip(c, "¿LA DIFERENCIA CON AHORA?", W / 2, 180, 46, CREAM, K(t, w(201, "diferencia") - .2) * OUT(t, w(201, "nunca") - .5), "c")
sc3(201.5, "obj", lambda r: dict(shot="puerta", a=r(w(201, "sí")) - .1, b=r(w(201, "sí")) + .3, close=-5, open=-9, reclose=r(w(201, "Esta") - .1), cam=[[0, [-9, 7, 30], [0, 6, 0], 50], [9, [5, 7, 24], [0, 6, 0], 50]]), o, at=w(201, "Pero") - .25, cut="whip")
@sc2(202, "mar", cut="up")
def ducha(c, t):
    q = ease(prog(t, w(202, "marzo") - .4, w(202, "menos") + .2)); fl = 1 - .865 * q; cx = 620; line(c, [(150, 190), (cx, 190), (cx, 260)], STEEL, 44); line(c, [(150, 178), (cx - 8, 178)], WH, 8, .5); poly(c, [(cx - 70, 250), (cx + 70, 250), (cx + 170, 340), (cx - 170, 340)], STEEL, 1, INK, 6); r = np.random.default_rng(6)
    for i in range(150):
        a, b_, e = r.random(3)
        if e > fl ** 1.3: continue
        u = (t * (1.3 + .3 * a) + b_) % 1; x = cx + (a - .5) * 300 * (1 + .25 * u); y = 350 + 470 * u; line(c, [(x, y), (x + (a - .5) * 6, y + 30)], h(0x130b16), 9); 
    rr(c, cx - 280, 830, 560, 40, 16, CREAM, 1, INK, 5); c.save(); c.translate(cx, 830); c.scale(1, .16); disc(c, 0, 0, 230 * (.35 + .65 * fl), h(0x130b16)); c.restore(); v = 20 - 17.3 * q; big(c, num(v, 0 if q == 0 else 1), 1330, 420, 230, YEL if q < .5 else RED, K(t, w(202, "20") - .4), "millones de barriles por día"); chip(c, "MARZO–MAYO DE 2026", 1330, 640, 44, CREAM, K(t, w(202, "marzo") - .2), "c"); stamp(c, "LA MAYOR INTERRUPCIÓN DE LA HISTORIA", 1290, 780, prog(t, w(202, "mayor") - .1, w(202, "mayor") + .25), RED, 52, -.03); T(c, "AIE, 2026", 60, 900, 24, DIM, .8)
def o(c, t, A): x, y, v = A("cebo"); tag(c, "SEÑUELO: “SOY UN PETROLERO”", x, y, K(t, w(203, "imita") - .2) * OUT(t, w(203, "explota") - .1), YEL, 90, -130, 40); x, y, v = A("fondo"); tag(c, "¿UN BARCO?", x, y, K(t, w(203, "cree") - .1) * OUT(t, w(203, "explota")), RED, 120, -90, 40); chip(c, "LA TRAMPA PARA LA TRAMPA", W / 2, 180, 46, CREAM, K(t, w(203, "trampa") - .2) * OUT(t, w(203, "imita") - .3), "c")
sc3(203, "minas", lambda r: dict(shot="senuelo", boom=r(w(203, "explota") + .2)), o)
def o46(c, t): cards(c, t, [(w(204, "12") - .2, "edad promedio", "12 años", "no es chatarra", TEAL), (w(204, "2.000") - .3, "una sola naviera gastó", "≈ US$ 2.000 M", "en tres meses", YEL)], x=110, y=180, cw=520, ch=180, vs=66)
sc3(204, "mar", lambda r: dict(shot="fila", cam=[[0, [34, 5, 22], [2, 4, -8], 48], [7, [20, 10, 34], [4, 3, -14], 50], [15, [-6, 16, 40], [4, 3, -18], 52]]), lambda c, t, A: o46(c, t), cut="diag")
@sc2(205, cut="diag")
def llave_ais(c, t):
    on = t < w(205, "apagarla"); person(c, 420, 900, 560, ORG if 0 else TEAL, h(0xc99268), INK, t=t, ar=1.5 + .15 * math.sin(t * 3), ar2=.3, face="ok" if t < w(205, "peligro") else "o"); rr(c, 330, 285, 180, 50, 12, CREAM, 1, INK, 5); rr(c, 310, 325, 220, 18, 8, INK, 1)
    rr(c, 790, 190, 940, 640, 40, h(0x2a444c), 1, CREAM, 7); T(c, "TRANSMISOR AIS", 1260, 275, 54, CREAM, 1, anchor="c", font=FT, shadow=False); q = eout(prog(t, w(205, "apagarla"), w(205, "apagarla") + .25)); rr(c, 1090, 330, 340, 160, 80, [GREEN, RED][int(q > .5)], 1, INK, 8); disc(c, 1172 + 176 * (1 - q), 410, 66, CREAM); T(c, "ENCENDIDA" if on else "APAGADA", 1260, 575, 62, GREEN if on else RED, 1, anchor="c", font=FT, shadow=False)
    chip(c, "REGLA: SIEMPRE ENCENDIDA", 1260, 670, 40, CREAM, K(t, w(205, "siempre") - .3), "c"); chip(c, "EXCEPCIÓN: SI HAY PELIGRO", 1260, 755, 40, YEL, K(t, w(205, "excepción") - .2), "c")
def o(c, t, A): chip(c, "BARCOS A OSCURAS + PASILLO ANGOSTO + MINAS", W / 2, 180, 40, YEL, K(t, w(206, "oscuras") - .2) * OUT(t, w(206, "agosto") - .2), "c"); card(c, 110, 180, 470, 170, "mancha de petróleo", "AGOSTO 2026", RED, K(t, w(206, "agosto") - .1), None, 62); x, y, v = A("isla"); tag(c, "ISLA DE QESHM", x, y, K(t, w(206, "Qeshm") - .2), CREAM, 90, -80, 42)
sc3(206, "mar", lambda r: dict(shot="derrame", mancha=r(w(206, "agosto") - 1.5)), o)
@sc2(207, "mar")
def suma(c, t):
    def fila(y, n, v, col, t0):
        k = eout(prog(t, t0, t0 + 1)); T(c, n, 140, y - 18, 40, WH, K(t, t0), font=FT)
        for i in range(int(math.ceil(v * k))): f = min(1, v * k - i); c.save(); c.rectangle(140 + i * 80, y, 74 * f, 120); c.clip(); rr(c, 140 + i * 80, y + 5, 70, 108, 10, col, 1, INK, 4); line(c, [(142 + i * 80, y + 40), (208 + i * 80, y + 40)], INK, 4, .5); line(c, [(142 + i * 80, y + 78), (208 + i * 80, y + 78)], INK, 4, .5); c.restore()
    T(c, "HAGAMOS LA SUMA", 140, 190, 60, CREAM, K(t, S[207]) * OUT(t, w(207, "9") - .7), font=FT)
    fila(250, "LOS DOS TUBOS, AL MÁXIMO: 8,8 MILLONES", 8.8, TEAL, w(207, "9") - .6); fila(470, "LO QUE PASABA POR EL ESTRECHO: 20 MILLONES", 20, YEL, w(207, "20") - .5); k = K(t, w(207, "falta") - .2)
    if k > 0: rr(c, 140 + 8.8 * 80, 250, 11.2 * 80 * k, 120, 12, RED, .16, RED, 5); T(c, "FALTA MÁS DE LA MITAD", 140 + 14.4 * 80, 328, 54, RED, k, anchor="c", font=FT)
    k = K(t, w(207, "emergencia") - .3); xs = 960
    if k > 0:
        rr(c, 1500, 655, 130, 200, 8, GREEN, k, INK, 6); T(c, "SALIDA", 1565, 640, 34, GREEN, k, anchor="c", font=FT); r = np.random.default_rng(2)
        for i in range(34): x = 180 + i * 37 + 14 * math.sin(t * 5 + i); y = 800 + (i % 3) * 22 + 6 * abs(math.sin(t * 8 + i)); c.save(); c.translate(x, y); rr(c, -13, -44, 26, 46, 12, [ORG, TEAL, CREAM, BLUE, YEL][i % 5], k, INK, 3); disc(c, 0, -58, 15, [h(0xd9a07a), h(0x9a6a48)][i % 2], k); c.restore()
@sc2(208, "carta", cut="whip")
def taxi(c, t):
    kl = ease(prog(t, w(208, "ahora") - .6, w(208, "ahora") + .2)); 
    if kl > 0: c.rectangle(960 + 960 * (1 - kl), 0, 960, H); c.set_source_rgba(*DARK, .96); c.fill()
    def car(x, y, s):
        c.save(); c.translate(x, y); c.scale(s, s); rr(c, -105, -105, 210, 90, 30, ICE, 1, INK, 7); rr(c, -200, -40, 400, 100, 34, YEL, 1, INK, 7); rr(c, -42, -135, 84, 34, 8, CREAM, 1, INK, 5); T(c, "TAXI", 0, -110, 24, INK, 1, anchor="c", font=FT, shadow=False); [rr(c, -190 + i * 48, 2, 24, 16, 0, INK if i % 2 else CREAM) for i in range(8)]
        for q in (-115, 115): disc(c, q, 64, 42, INK); disc(c, q, 64, 18, CREAM)
        c.restore()
    big(c, "¿DOS PRECIOS?", W / 2, 420, 190, YEL, prog(t, S[208], S[208] + .5) * OUT(t, w(208, "taxi") - .5), "para el mismo barril")
    k = K(t, w(208, "taxi") - .3); car(480 - 700 * (1 - k), 640, 1.25 * 1) if k > 0 else None; chip(c, "RESERVADO PARA EL MES QUE VIENE", 480, 250, 36, INK, K(t, w(208, "reservás") - .2), "c", CREAM); chip(c, "= FUTUROS", 480, 340, 44, TEAL, K(t, w(208, "reservás") + .5), "c")
    if kl > .9:
        r = np.random.default_rng(3)
        for i in range(90): a, b_ = r.random(2); y = ((b_ + t * 1.6) % 1) * 900; x = 980 + a * 940; line(c, [(x, y), (x - 8, y + 34)], ICE, 4, .6)
        car(1440 + 8 * math.sin(t * 20), 700, 1.0); person(c, 1790, 890, 300, RED, t=t, al=-2.4, al2=.4 * math.sin(t * 8), face="o"); poly(c, [(1685, 600), (1895, 600), (1790, 535)], ORG, 1, INK, 5); chip(c, "LO NECESITO AHORA", 1440, 250, 38, CREAM, K(t, w(208, "ahora")), "c"); chip(c, "= ENTREGA INMEDIATA", 1440, 340, 44, ORG, K(t, w(208, "ahora") + .5), "c")
    k = K(t, w(208, "50") - .4); big(c, "+ US$ 50", W / 2, 520, 130, RED, k, "por barril, en octubre")
@sc2(209, cut="zoom")
def mexico(c, t):
    X = lambda lo, la: (W / 2 + (lo + 99) * 40, 560 - (la - 23) * 42); mapa(c, X, h(0x1b5c66)); rings(c, LAT["MEX"], X, GREEN, 1, INK, 4); chip(c, "MÉXICO", *X(-102.5, 23.5), 46, CREAM, K(t, w(209, "México") - .1), "c"); k1, k2 = K(t, w(209, "Vende") - .1, .8), K(t, w(209, "compra") - .1, .8)
    if k1 > 0: arrow(c, 1130, 620, 1130 + 420 * k1, 620, GREEN, 26); chip(c, "VENDE CRUDO", 1420, 540, 42, GREEN, k1, "c"); tanker(c, 1130 + (t * 120 % 400), 690, 170, t=t)
    if k2 > 0: arrow(c, 1400, 250, 1400 - 420 * k2, 330, RED, 26); chip(c, "COMPRA GASOLINA", 1480, 190, 42, RED, k2, "c", WH)
    k = K(t, w(209, "empate") - .2); card(c, 110, 620, 520, 180, "resultado según la CEPAL", "CASI EMPATE", YEL, k, "levemente en contra", 70)
@sc2(210, "mar", cut="circle")
def canal(c, t):
    k1, k2 = K(t, S[210] - .1), K(t, w(210, "estrecho") - .3)
    for k, x, tit, col in ((k1, 90, "CANAL: UNA OBRA", YEL), (k2, 990, "ESTRECHO: NATURAL", TEAL)):
        if k <= 0: continue
        c.save(); c.translate(0, 900 * (1 - k)); rr(c, x, 180, 840, 660, 26, h(0x9fe8ff), 1, CREAM, 8); c.save(); gq.rrect(c, x + 6, 186, 828, 648, 22); c.clip(); c.rectangle(x, 600, 840, 300); c.set_source_rgb(*SEA); c.fill()
        if col == YEL:
            for s, q in ((0, 0), (1, 620)): c.rectangle(x + q, 470, 220, 400); c.set_source_rgb(*h(0x9aa6a6)); c.fill(); [line(c, [(x + q, 520 + i * 60), (x + q + 220, 520 + i * 60)], INK, 4, .35) for i in range(6)]
            tanker(c, x + 420, 700, 380, t=t); a = .35 * math.sin(t * 1.5); c.save(); c.translate(x + 730, 470); rr(c, -60, -70, 110, 60, 10, YEL, 1, INK, 5); c.rotate(-.6 + a); line(c, [(0, -40), (-150, -120)], YEL, 20); c.restore(); line(c, [(x + 590, 340), (x + 590 - 90, 420)], YEL, 16); poly(c, [(x + 470, 410), (x + 530, 410), (x + 515, 455), (x + 480, 455)], INK); c.rectangle(x + 215, 570, 410 * 1, 12); c.set_source_rgba(*RED, 0); c.fill()
        else:
            for s in (-1, 1): q = 26 * ease(clamp((math.sin(t * .9) + 1) / 2)); xx = x + 420 + s * (235 - q); poly(c, [(xx, 900), (xx - s * 30, 560), (xx + s * 40, 420), (xx + s * 130, 470), (xx + s * 220, 350), (xx + s * 460, 420), (xx + s * 460, 900)], h(0xc9703f), 1, INK, 5); arrow(c, x + 420 + s * 390, 760, x + 420 + s * 290, 760, RED, 16)
            tanker(c, x + 420, 700, 260, t=t)
        c.restore(); T(c, tit, x + 420, 262, 58, INK, 1, anchor="c", font=FT, shadow=False); c.restore()
    chip(c, "SÍ COBRA", 510, 330, 44, GREEN, K(t, w(210, "cobran") - .2), "c"); chip(c, "35 MILLONES DE AÑOS DE TRABAJO", 1410, 330, 36, ORG, K(t, w(210, "placa") - .2), "c")
@sc2(211, "carta")
def enero(c, t):
    f = ease(prog(t, w(211, "enero") - .4, w(211, "enero") + .3)); rr(c, 260, 200, 560, 620, 24, WH, 1, INK, 8); c.rectangle(264, 204, 552, 150); c.set_source_rgb(*(RED if f > .5 else SEA)); c.fill(); T(c, "ENERO" if f > .5 else "DICIEMBRE", 540, 310, 84, WH, 1, anchor="c", font=FT, shadow=False); T(c, "2027" if f > .5 else "2026", 540, 600, 200, INK, 1, anchor="c", font=FT, shadow=False); [disc(c, 360 + i * 120, 200, 18, INK) for i in range(4)]
    if 0 < f < 1: c.save(); c.translate(540, 354); c.scale(1, math.cos(f * math.pi)); rr(c, -276, 0, 552, 460, 10, CREAM, 1, INK, 6); c.restore()
    bubble(c, 980, 220, "Nuevo Congreso: varios dirigentes demócratas quieren ponerle límites a la guerra", K(t, w(211, "Congreso") - .2), TEAL, False, 44, 720); bubble(c, 980, 540, "Gobierno de EE.UU.: nuestra posición es sólida, no hay apuro", K(t, w(211, "gobierno") - .2), YEL, False, 44, 720)
@sc2(212, cut="whip")
def pronos(c, t):
    T(c, "PRECIO PROMEDIO DEL BARRIL", 140, 200, 56, CREAM, K(t, S[212]), font=FT); T(c, "US$ · pronóstico de la EIA, diciembre de 2026", 142, 246, 30, DIM, K(t, S[212]), shadow=False); line(c, [(140, 820), (1100, 820)], CREAM, 5, .8)
    for j, (n, v, col, t0) in enumerate((("2026", 96, ORG, w(212, "96") - .5), ("2027", 85, TEAL, w(212, "85") - .5))):
        t0 = S[212] + .9 if j == 0 else t0; k = eout(prog(t, t0, t0 + .9)); x = 220 + j * 440; hh = v * 4.6 * k
        if k > 0: rr(c, x, 820 - hh, 300, max(4, hh), 12, col, 1, INK, 5); [line(c, [(x + 6, 820 - q * 92), (x + 294, 820 - q * 92)], INK, 4, .3) for q in range(1, 5) if q * 92 < hh]; T(c, num(v * k), x + 150, 820 - hh - 26, 100, col, 1, anchor="c", font=FT); T(c, n, x + 150, 875, 46, WH, 1, anchor="c", font=FT)
    k = K(t, w(212, "frágil") - .8)
    if k > 0:
        a = .06 * math.sin(t * 7); c.save(); c.translate(1500, 560); c.rotate(a); rr(c, -230, -170, 460, 340, 20, h(0xc9945c), 1, INK, 8); line(c, [(-230, -60), (230, -60)], h(0xa8763f), 10); T(c, "FRÁGIL", 0, 70, 96, RED, 1, anchor="c", font=FT, shadow=False); poly(c, [(-60, -150), (60, -150), (26, -100), (26, -84), (-26, -84), (-26, -100)], CREAM, 1, INK, 4); c.restore(); chip(c, "DEPENDE DE QUE LOS DESVÍOS SIGAN ABIERTOS", 1440, 820, 34, YEL, K(t, w(212, "caminos") - .2), "c")
@sc2(300, "carta", cut="circle")
def cosas(c, t):
    k = max(1e-3, B(t, S[300] - .1, .6)); cx, cy = 960, 560; c.save(); c.translate(cx, cy); c.scale(k, k); rr(c, -120, -190, 240, 380, 26, ORG, 1, INK, 9); [line(c, [(-118, q), (118, q)], INK, 8) for q in (-70, 70)]; disc(c, 0, 0, 44, CREAM); disc(c, 0, 8, 20, INK); poly(c, [(-17, 0), (17, 0), (0, -32)], INK); c.restore(); chip(c, "1 BARRIL = 159 LITROS", cx, 190, 48, INK, K(t, w(300, "159") - .2), "c", CREAM)
    L = [("GASOLINA", "gasolina", 380, 330, RED), ("PLÁSTICOS", "plásticos", 1540, 330, TEAL), ("ASFALTO", "asfalto", 300, 570, STEEL), ("ROPA DEPORTIVA", "ropa", 1620, 570, BLUE), ("ENVASES", "envases", 600, 740, GREEN), ("JUGUETES", "juguetes", 1320, 740, YEL)]
    for j, (n, q, x, y, col) in enumerate(L):
        t0 = w(300, q) - .25; u = eout(prog(t, t0, t0 + .5))
        if u <= 0: continue
        xx, yy = cx + (x - cx) * u, cy + (y - cy) * u + 8 * math.sin(t * 2 + j); line(c, [(cx + (x - cx) * .22, cy + (y - cy) * .22), (xx, yy)], SEA, 5, .5, [3, 14]); c.save(); c.translate(xx, yy); c.scale(max(.01, back(u)), max(.01, back(u))); disc(c, 0, 0, 92, INK); disc(c, 0, 0, 84, CREAM)
        if j == 0: rr(c, -34, -50, 52, 96, 8, col, 1, INK, 5); rr(c, -24, -40, 32, 26, 4, ICE, 1, INK, 3); line(c, [(18, -20), (42, -10), (42, 30)], INK, 7)
        elif j == 1: rr(c, -22, -34, 44, 84, 14, col, 1, INK, 5); rr(c, -12, -56, 24, 20, 5, RED, 1, INK, 4)
        elif j == 2: poly(c, [(-60, 50), (60, 50), (16, -50), (-16, -50)], INK); [line(c, [(0, q), (0, q + 16)], YEL, 5) for q in (-40, -8, 26)]
        elif j == 3: poly(c, [(-30, -40), (30, -40), (60, -8), (38, 10), (30, 0), (30, 50), (-30, 50), (-30, 0), (-38, 10), (-60, -8)], col, 1, INK, 5); T(c, "10", 0, 24, 40, WH, 1, anchor="c", font=FT, shadow=False)
        elif j == 4: rr(c, -40, -28, 80, 76, 8, col, 1, INK, 5); rr(c, -46, -44, 92, 18, 6, CREAM, 1, INK, 5)
        else: disc(c, -4, 14, 38, INK); disc(c, -4, 14, 33, col); disc(c, 24, -24, 26, INK); disc(c, 24, -24, 21, col); poly(c, [(44, -26), (66, -20), (44, -12)], ORG, 1, INK, 4); disc(c, 28, -30, 4, INK)
        c.restore(); chip(c, n, xx, yy + 118, 32, INK, K(t, t0 + .25), "c", CREAM)
def o(c, t, A): [chip(c, a, 1450, 260 + j * 100, 42, [CREAM, YEL, TEAL, ORG][j], K(t, w(301, b_) - .2), "c") for j, (a, b_) in enumerate((("NO SE PUEDE DEJAR SOLO", "solo"), ("HACE FALTA UN PUERTO", "puerto"), ("PAPELES", "papeles"), ("Y ALGUIEN QUE PAGUE", "pague")))]
sc3(301, "mar", lambda r: dict(shot="marino", sin=0, cam=[[0, [4.4, 3.0, 9.8], [1.4, 2.8, 3], 46], [14, [2.5, 3.1, 8.4], [1.1, 2.8, 3], 44]]), o)
@sc2(14, "mar", cut="circle")
def reservas(c, t):
    f = prog(t, w(14, "12") - .4, w(14, "12") + .9); T(c, "EL PETRÓLEO GUARDADO BAJO TIERRA", 110, 190, 54, CREAM, K(t, S[14]), font=FT)
    for i in range(100):
        q = eout(prog(t, S[14] + i * .012, S[14] + .3 + i * .012)); x, y = 120 + (i % 20) * 56, 250 + (i // 20) * 118; on = i < 12 * f; dy = -10 * abs(math.sin(t * 3 + i)) if on else 0
        if q > 0: rr(c, x, y + dy + 50 * (1 - q), 48, 100 * q, 8, YEL if on else h(0x2c6f78), 1, INK, 4); line(c, [(x + 2, y + dy + 34), (x + 46, y + dy + 34)], INK, 3, .5); line(c, [(x + 2, y + dy + 66), (x + 46, y + dy + 66)], INK, 3, .5)
    card(c, 1330, 260, 490, 200, "reservas del mundo", "≈ 12 %", YEL, K(t, w(14, "12") - .2), "en esta región", 96); k = K(t, w(14, "puerta") - .4); card(c, 1330, 490, 490, 180, "la salida", "ANGOSTA", RED, k, "obra de la misma fuerza", 80)
V.set_scenes({(IDS[int(i)] + i - int(i) if isinstance(i, float) else IDS[i]): q for i, q in SC.items()})

if __name__ == "__main__":
    mode = sys.argv[1]; JF = os.path.join(HERE, "jobs.json")
    OUT_ = os.path.join(HERE, "GeoQuark - Ormuz.mp4"); bounds = [0.0] + [round(s["ts"] * 30) / 30 for s in V.scenes[1:]] + [V.total]
    if mode == "info":
        print("dry" if V.dry else "voz", round(V.total / 60, 2), "min", "3D:", round(sum(s["nf"] for s in V.scenes if "m" in s) / 1800, 2), "min", len(V.scenes), "escenas")
        for s in V.scenes: print(s["i"], s.get("m", "2d"), s.get("prm", {}).get("shot", ""), round(s["ts"], 1), round(s["te"] - s["ts"], 1))
    elif mode == "sheet":  # sheet salida.jpg a b [n por escena] | sheet salida.jpg t t t (con punto)
        out = sys.argv[2]; a = sys.argv[3:]
        if all("." not in x for x in a): lo, hi = int(a[0]), int(a[1]); n = int(a[2]) if len(a) > 2 else 4; ts = [s["ts"] + (s["te"] - s["ts"]) * (q + .75) / (n + .05) for s in V.scenes if lo <= s["i"] <= hi for q in range(n)]
        else: n = 4; ts = [float(x) for x in a]
        V.jobs(JF + ".s", ts); V.render3d(JF + ".s"); ims = []
        for t in ts: im = cv2.resize(V.frame(t)[..., :3], (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{t:.1f}", (6, 350), 0, .6, (0, 255, 255), 2); ims.append(im)
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
    elif mode == "3d": V.jobs(JF + sys.argv[2].replace("/", "_")); V.render3d(JF + sys.argv[2].replace("/", "_"), sys.argv[2])
    elif mode == "render":
        gq.FX = None; only = set(int(x) for x in sys.argv[2].split(",")); gq.render(V.frame, l3.OW, l3.OH, V.total, bounds, HERE, "long", only=only, crf=17, maxrate="9M")
    elif mode in ("final", "audio"):
        files = [os.path.join(HERE, "scenes", f"s{i:02d}.mp4") for i in range(len(bounds) - 1)]; ch = V.chap[1:]; hits = [w(0, "señal"), w(4, "fantasma"), w(20, "atacaron"), w(24, "mina"), w(26, "cerrado"), w(29, "puerta"), w(35, "explotan") + .3, w(47, "apagada"), w(56, "drones") + .3, w(59, "154"), w(83, "inaceptable"), w(84, "rompió"), w(85, "golpe") + .5]
        sfx = [("boom", V.S[i] - V.lead + .15, .5) for i in ch] + [("riser", V.S[i] - V.lead - 1.45, .16) for i in ch] + [("whoosh", V.S[i] - .75, .22) for i in ch] + [("boom", t_, .42) for t_ in hits] + [("ding", t_, .10) for t_ in (w(2, "Ormuz"), w(16, "cinco"), w(35, "refrigerador"), w(40, "250.000"), w(52, "recuperó"), w(87, "señal"))] + [("pop", s["ts"] + .3, .12) for s in V.scenes if "m" not in s]
        styles = ["cinematic", "electro", "lofi", "synthwave", "afro", "trap", "cinematic", "electro", "synthwave", "afro", "trap", "lofi", "cinematic", "electro", "synthwave", "cinematic"]
        gq.mix_audio(V.tl, os.path.join(HERE, "aud"), os.path.join(HERE, "mix.wav"), sfx=sfx, seed=SEED, style="electro", section_styles=styles, chapter_starts=[V.S[i] - (V.lead - .15 if i else 0) for i in V.chap])
        if mode == "audio": sys.exit()
        gq.assemble(files, os.path.join(HERE, "mix.wav"), OUT_); (sys.exit() if "raw" in sys.argv else None); print("MB", gq.fit_size(OUT_, 95, two_pass=True, preset="slow", abr=112))
        cs = [f"{int((0 if n == 0 else V.S[i] - 2) // 60):d}:{int((0 if n == 0 else V.S[i] - 2) % 60):02d} {G[i][1]}" for n, i in enumerate(V.chap)]; json.dump(cs, open(os.path.join(HERE, "chapters.json"), "w"), ensure_ascii=False, indent=0); print("\n".join(cs))
    elif mode == "trans":
        ts = [f"{V.S[i] - V.lead + .15 + d:.2f}" for i in V.chap[1:][int(sys.argv[3]):int(sys.argv[4])] for d in (-.25, -.05, .2, 1.0, 1.95)]
        V.jobs(JF + ".s", [float(x) for x in ts]); V.render3d(JF + ".s")
        ims = [cv2.resize(V.frame(float(x))[..., :3], (512, 288), interpolation=cv2.INTER_AREA) for x in ts]; cv2.imwrite(sys.argv[2], np.vstack([np.hstack(ims[i:i + 5]) for i in range(0, len(ims), 5)]))
