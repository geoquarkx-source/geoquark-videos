"""GeoQuark — video largo: Si la Tierra dejara de girar (se sube el 20/12/2026).
IDENTIDAD VISUAL: "VELOCÍMETRO DEL PLANETA"
- Hilo: arriba a la derecha, la VELOCIDAD DE GIRO de la Tierra y el reloj del experimento (SEGUNDO 0 → AÑO 30); abajo, una Tierrita que gira (o no) sobre la línea del video.
- Paleta: cobalto noche, rosa eléctrico, limón, celeste y blanco. Títulos en Anton con reloj que se frena.
- 3D: globo REAL (texturas NASA + nivel del mar calculado por nosotros) + ciudad, mar y objetos de dibujo (gir_*.js).
Claves de escena: "clave" = línea del guion; ("clave", "palabra", d) = toma que empieza en esa palabra."""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cv2, cairocffi as cairo
os.environ["GQ_LANG"] = "es-419"
import gq, longform2 as l2, longform3 as l3
from dibujos import *
from guion import G, parse
SEED = 811
PAL = dict(ink=INK, deep=DARK, sand=SAND, teal=TEAL, mirror=CREAM, coral=RED, gold=YEL, white=WH, dim=DIM, glass=h(0x121a52), sea=SEA, land=SAND, green=GREEN, rust=RED, peach=YEL, ice=SKY, cap=(1.0, 0.88, 0.30))
FT = "Anton"; MONO = "Inter Display Black"
COVERS = ["agujas", "viento", "disco", "agua", "sol", "casillas", "noche", "disco", "agua", "casillas", "viento", "agujas", "sol", "noche", "disco"]
ID = {g[0]: i for i, g in enumerate(G)}
NG = [(a, b, c) for a, b, c in G]

class Frena(l3.Video):
    def background(self, kind, t):
        top, bot, dot = {"noche": (INK, h(0x2a2f8f), SKY), "rosa": (h(0x7a1f6a), h(0xff5d94), YEL), "limon": (h(0xffe77a), h(0xffc23d), ORG), "cielo": (h(0x2f8fe8), h(0xbfe9ff), WH), "menta": (h(0x0f5a6a), h(0x3fc79a), WH)}[kind]
        if kind not in self._bg:
            arr = np.zeros((l3.OH, l3.OW, 4), np.uint8); sf, c = self.ctx_of(arr); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint(); sf.flush(); arr[..., 3] = 255; self._bg[kind] = arr
        out = self._bg[kind].copy(); sf, c = self.ctx_of(out); c.save(); c.translate(W / 2, H / 2); c.rotate(t * .03)  # meridianos que giran despacio
        for q in range(1, 7): c.new_path(); c.arc(0, 0, q * 190, q, q + 4.4); c.set_source_rgba(*dot, .07); c.set_line_width(26 if q % 2 else 8); c.stroke()
        c.restore(); r = np.random.default_rng(8)
        for i in range(26): a, b_, q = r.random(3); disc(c, (a * W + t * (16 + 40 * q)) % W, b_ * 950 + 12 * math.sin(t * .8 + i), 2 + 4 * q, dot, .10 + .18 * abs(math.sin(t * .8 + i)))
        sf.flush(); return out
    def cover(self, c, kind, p):
        a = 1 - abs(p - .5) * 2; e = ease(min(1, a * 1.12)); up = p < .5; D_ = math.hypot(W, H) / 2 + 30
        if e <= 0: return
        if kind == "agujas":
            g = PI2 * ease(p * 2) if up else PI2 * ease((p - .5) * 2); t0 = -math.pi / 2
            for q, col in enumerate((YEL, RED, INK)): gg = clamp(g * 1.25 - q * .45, 0, PI2) if up else clamp(g * 1.25 - (2 - q) * .45, 0, PI2); c.new_path(); c.move_to(W / 2, H / 2); (c.arc(W / 2, H / 2, D_, t0, t0 + gg + .001) if up else c.arc(W / 2, H / 2, D_, t0 + gg, t0 + PI2)); c.close_path(); c.set_source_rgb(*col); c.fill()
        elif kind == "viento":
            n = 18; hh = H / n; r = np.random.default_rng(3).random(n)
            for i in range(n):
                k = ease(clamp(p * 2 * 1.7 - r[i] * .7)) if up else ease(clamp((p - .5) * 2 * 1.7 - r[i] * .7)); x0, x1 = (-60, (W + 200) * k) if up else ((W + 200) * k - 60, W + 200)
                rr(c, x0, i * hh - 1, max(1, x1 - x0), hh + 3, hh / 2, [INK, RED, SKY, YEL, VIO, WH][i % 6]) if x1 - x0 > 2 else None
        elif kind == "disco":
            for q, col in enumerate((VIO, SKY, INK, RED, INK)): R_ = D_ * clamp(e * 1.5 - q * .12); disc(c, W / 2, H / 2, R_, col) if R_ > 1 else None
            if e > .6:
                for q in range(9): c.new_path(); c.arc(W / 2, H / 2, 120 + q * 100, p * 20 + q, p * 20 + q + 1.2); c.set_source_rgba(*WH, .25 * (e - .6) / .4); c.set_line_width(5); c.stroke()
        elif kind == "agua":
            for q, col in enumerate((ICE, SKY, SEA, INK)):
                top = H + 160 - (H + 460) * clamp(e * 1.3 - q * .1); c.move_to(0, H)
                for x in range(0, W + 30, 24): c.line_to(x, top + 60 * math.sin(x / 210 + p * 10 + q * 1.5) + 24 * math.sin(x / 70 + p * 16))
                c.line_to(W, H); c.close_path(); c.set_source_rgb(*col); c.fill()
        elif kind == "sol":
            x = W * (1.1 - 1.2 * p) if 0 else W / 2; R_ = 1250 * e; c.save(); c.translate(x, H / 2); c.rotate(p * 2)
            for i in range(16): c.save(); c.rotate(i * PI2 / 16); poly(c, [(-R_ * .12, -R_ * .9), (R_ * .12, -R_ * .9), (0, -R_ * 1.5)], ORG); c.restore()
            c.restore(); disc(c, x, H / 2, R_, YEL); disc(c, x, H / 2, R_ * .97 * clamp((e - .25) / .6), RED)
        elif kind == "casillas":
            nx, ny = 10, 6
            for j in range(ny):
                for i in range(nx):
                    k = ease(clamp(a * 2.1 - (i + j) * .07))
                    if k > .01: x, y, w_, h_ = i * W / nx, j * H / ny, W / nx, H / ny; c.save(); c.translate(x + w_ / 2, y + h_ / 2); c.scale(1.01, k * 1.01); c.rectangle(-w_ / 2, -h_ / 2, w_, h_); c.set_source_rgb(*[CREAM, ICE][(i + j) % 2]); c.fill(); c.rectangle(-w_ / 2, -h_ / 2, w_, 34); c.set_source_rgb(*RED); c.fill(); txt(c, str((i + j * nx) % 31 + 1), 0, 60, 90, INK, 1, anchor="c", font=FT, shadow=False); c.restore()
        else:  # noche: el terminador barre
            x = -500 + (W + 1000) * ease(p * 2) if up else -500 + (W + 1000) * ease((p - .5) * 2); r = np.random.default_rng(5)
            c.new_path()
            if up: c.rectangle(-10, -10, x + 10, H + 20); c.set_source_rgb(*INK); c.fill(); c.save(); c.translate(x, H / 2); c.scale(.32, 1); disc(c, 0, 0, H * .75, INK); c.restore()
            else: c.rectangle(x, -10, W + 900, H + 20); c.set_source_rgb(*INK); c.fill()
            for i in range(60): u, v, q = r.random(3); sx = u * W; (disc(c, sx, v * H, 2 + 3 * q, WH, .9) if (sx < x - 20 if up else sx > x + 20) else None)
    def chapter(self, c, t):
        for n, i in enumerate(self.chap[1:], 1):
            ts = self.S[i] - self.lead + .15; u = t - ts
            if -.5 < u < .5: self.cover(c, COVERS[(n - 1) % len(COVERS)], u + .5)
            if not (-.2 < u < 2.35): continue
            kin = eout(prog(u, -.2, .3)); ko = ease(prog(u, 1.8, 2.3)); c.save(); c.set_source_rgba(*INK, .80 * kin * (1 - ko)); c.paint(); name = self.G[i][1].upper()
            cx, cy = 480, 500; R = 290; sp = 9 * (1 - math.exp(-u * 2.6)) + n * .7; reloj(c, cx, cy, R, sp, back(prog(u, -.2, .45)) * (1 - ko))  # la aguja gira rápido y se frena
            if 1 - ko > .02: c.save(); c.translate(cx, cy); q = back(prog(u, .1, .55)) * (1 - ko) + .001; c.scale(q, q); disc(c, 0, 0, 118, INK); disc(c, 0, 0, 106, YEL); txt(c, f"{n}", 0, 62, 168, INK, 1, anchor="c", font=FT, shadow=False); c.restore()
            x0 = 880; sz = 170; W_ = wrap(c, name, sz, 960, FT)
            while len(W_) > 2 or max(tw_(c, q, sz, FT) for q in W_) > 960: sz -= 4; W_ = wrap(c, name, sz, 960, FT)
            y0 = 500 - (len(W_) - 1) * sz * .6 + sz * .3
            for q, L in enumerate(W_):
                k = eout(prog(u, q * .12, .45 + q * .12)); c.save(); c.rectangle(x0 - 20, y0 + q * sz * 1.2 - sz * 1.12, 1200, sz * 1.36); c.clip(); txt(c, L, x0 + (1 - k) * 700, y0 + q * sz * 1.2 - ko * sz * 1.4, sz, WH if q % 2 == 0 else YEL, 1, font=FT, shadow=False); c.restore()
            k = eout(prog(u, .2, .6)) * (1 - ko); yb = y0 + (len(W_) - 1) * sz * 1.2 + 50; c.rectangle(x0, yb, 860 * k, 14); c.set_source_rgba(*RED, k); c.fill(); c.restore()
    def stamp(self, c, s_, x, y, k, col, size=100, rot=-0.1):
        if k <= 0: return
        sc = 1 + 1.4 * (1 - eout(k)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); w_ = tw_(c, s_, size, l2.FA) + size * .6; rr(c, -w_ / 2, -size * 1.0, w_, size * 1.34, 14, INK, .93 * k, col, size * .07); txt(c, s_, 0, size * .10, size, col, k, anchor="c", font=l2.FA, shadow=False); c.restore()
    def card(self, c, x, y, w_, hh, lab, val, col, k, unit=None, vs=60):
        """tarjeta con rótulo grande (legible en el celular) y valor en Anton"""
        if k <= 0: return
        x -= 60 * (1 - back(k)); a = min(1, k * 1.5); rr(c, x, y, w_, hh, 18, h(0x121a52), .92 * a, CREAM, 3); c.rectangle(x, y + 16, 10, hh - 32); c.set_source_rgba(*col, a); c.fill()
        def fit(s_, q, f, m):
            while tw_(c, s_, q, f) > w_ - 50 and q > m: q -= 1
            return q
        q = fit(lab.upper(), 33, l2.FB, 20); txt(c, lab.upper(), x + 28, y + 46, q, DIM, a, shadow=False); av = hh - 56 - (50 if unit else 18); v = fit(val, min(vs, av / .86), FT, 24); txt(c, val, x + 26, y + 56 + (av + .86 * v) / 2, v, col, a, font=FT, shadow=False)
        if unit: q = fit(unit, 32, l2.FB, 20); txt(c, unit, x + 28, y + hh - 18, q, WH, a, shadow=False)
    def state(self, t):
        v, lab = VEL[0][1], VEL[0][2]; v0 = v; t0 = -9
        for q in VEL:
            if t >= q[0]: v0 = v; v, lab, t0 = q[1], q[2], q[0]; d = q[3] if len(q) > 3 else .5
        return (v0 + (v - v0) * ease((t - t0) / d) if t0 > 0 else v), lab, t - t0
    def overlay(self, c, t):
        last = self.S[ID["z3"]]
        if t > last or t < 4.5: return
        u = min([abs(t - (self.S[i] - self.lead + .15) - .9) for i in self.chap[1:]] + [9]); k = K(t, 4.5, .5) * ease(clamp((u - 1.5) / .3)) * (1 - K(t, last - .4, .3)); v, lab, dt = self.state(t)
        if k > 0:
            s_ = f"{int(round(v)):,}".replace(",", ".") + " km/h"; w1 = 190; w2 = tw_(c, lab, 24, MONO); ww = 84 + w1 + 34 + w2 + 26; x = W - 40 - ww; c.save(); c.translate(0, -120 * (1 - k)); rr(c, x, 34, ww, 62, 31, h(0x121a52), .92, CREAM, 3); gx, gy = x + 44, 72
            c.new_path(); c.arc(gx, gy, 25, math.pi, 0); c.set_source_rgba(*DIM, .8); c.set_line_width(7); c.stroke(); f = clamp(v / 1670); c.new_path(); c.arc(gx, gy, 25, math.pi, math.pi + math.pi * max(.001, f)); c.set_source_rgba(*(RED if f < .05 else YEL)); c.set_line_width(7); c.stroke(); g = math.pi + math.pi * f + (.05 * math.sin(t * 23) if f > .1 else 0); line(c, [(gx, gy), (gx + 21 * math.cos(g), gy + 21 * math.sin(g))], WH, 5); txt(c, s_, x + 84, 76, 30, RED if v < 1 else WH, 1, font=MONO, shadow=False); line(c, [(x + 84 + w1 + 10, 48), (x + 84 + w1 + 10, 82)], CREAM, 3, .5)
            pu = 1 + .25 * (1 - clamp(dt / .4)) if dt < .4 else 1; c.save(); c.translate(x + 84 + w1 + 34, 74); c.scale(pu, pu); txt(c, lab, 0, 0, 24, YEL, 1, font=MONO, shadow=False); c.restore(); c.restore()
        f = t / last; x = 60 + (W - 120) * f; line(c, [(60, 1064), (W - 60, 1064)], CREAM, 3, .28); line(c, [(60, 1064), (x, 1064)], RED, 6, .95)
        for i in self.chap[1:]: disc(c, 60 + (W - 120) * self.S[i] / last, 1064, 4, CREAM, .8)
        self._rot = getattr(self, "_rot", None); tierra(c, x, 1056, 22, (-70 - rot_at(t) * 360) % 360)

V = Frena(NG, parse, HERE, PAL, fonts=FT, lead=2.4, gap=.86, seed=SEED, covers=COVERS)
S = lambda k: V.S[ID[k]] if k in ID else V.total
E = lambda k: V.E(ID[k])
w = lambda k, word, n=0, d=0.0: V.w(ID[k], word, n, d)
T, card, chip, tag, stamp = txt, V.card, V.chipx, V.tag, V.stamp
OUT = lambda t, a, d=.4: 1 - K(t, a, d)
VEL = sorted([(0, 1670, "HOY"), (S("f2") , 1670, "T − 10 s"), (w("f3", "Cero"), 0, "SEGUNDO 0", .15), (S("w1"), 0, "MINUTO 1"), (S("o1"), 0, "HORA 1"), (S("d1"), 0, "DÍA 1"), (S("s1"), 1670, "REBOBINANDO…", 2.5), (w("s1", "despacio"), 1650, "AÑO 0"), (S("s2"), 1614, "AÑO 1", 1), (w("s2", "quince") - .2, 835, "AÑO 15", 1.5), (w("s6", "cien") - .3, 458, "AÑO 22", .8), (w("s6", "diez") - .3, 46, "AÑO 29", .8), (S("s5"), 0, "AÑO 30", 2), (S("l1"), 0, "UN DÍA = UN AÑO"), (S("p1"), 1670, "HOY", 1), (w("p3", "Si"), 0, "SIN GIRO", 1), (S("m1"), 1670, "HOY", 1), (S("m2"), 1670, "AÑO 0"), (S("m3"), 560, "AÑO 20", 5), (S("m4"), 0, "AÑO 30", 3), (S("h5"), 0, "MILES DE AÑOS"), (S("e1"), 1670, "HOY", 1.5), (S("e4"), 0, "SIN GIRO", 4), (S("b1"), 1670, "HOY", 1), (S("r1"), 0, "DESPUÉS DEL FRENO"), (S("r3"), 420, "MILLONES DE AÑOS", 8), (S("r4"), 1670, "HOY", 1), (S("z1"), 1670, "RESUMEN")], key=lambda q: q[0])
_R = [0.0]
for _i in range(int(V.total * 10) + 20): _R.append(_R[-1] + .1 * .22 * V.state(_i / 10)[0] / 1670)
rot_at = lambda t: float(np.interp(t * 10, range(len(_R)), _R))
SC = {}; _sub = {}
def put(key, d):
    if isinstance(key, tuple): k, word = key[0], key[1]; off = key[2] if len(key) > 2 else -.25; n = _sub.get(k, 0) + 1; _sub[k] = n; d["at"] = (w(k, word) if isinstance(word, str) else S(k) + word) + off; SC[ID[k] + n * .01] = d
    else: SC[ID[key]] = d
def sc3(key, m, p=None, o=None, **k): put(key, dict(m="gir_" + m, p=p or (lambda r: {}), o=o, **k))
def sc2(key, bg="noche", **k):
    def dec(f): put(key, dict(d=f, bg=bg, **k)); return f
    return dec
def num(v, dec=0): return f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def big(c, s_, x, y, size, col, k, sub=None, bg=True):
    if k <= 0: return
    c.save(); c.translate(x, y); q = back(k); c.scale(q, q); ww = max(tw_(c, s_, size, FT), tw_(c, sub, max(32, size * .25), l2.FB) if sub else 0) + size * .5
    if bg: rr(c, -ww / 2, -size * 1.08, ww, size * (1.95 if sub else 1.36), 24, h(0x121a52), .88 * min(1, k), col, 5)
    T(c, s_, 0, 0, size, col, min(1, k * 2), anchor="c", font=FT, shadow=not bg)
    if sub: T(c, sub, 0, size * .55, max(32, size * .25), WH, min(1, k * 2), anchor="c", shadow=False)
    c.restore()
def cnt(c, t, x, y, size, val, t0, d, col, pre="", suf="", lab=None, v0=0, dec=0):
    k = K(t, t0, .4)
    if k <= 0: return
    v = v0 + (val - v0) * eout(prog(t, t0, t0 + d)); s_ = pre + num(v, dec) + suf; f = pre + num(val, dec) + suf; ww = max(tw_(c, f, size, FT), tw_(c, lab, 32, l2.FB) if lab else 0) + 70; rr(c, x - ww / 2, y - size * 1.1, ww, size * 1.36 + (54 if lab else 0), 24, h(0x121a52), .9 * k, col, 5); T(c, s_, x, y, size, col, k, anchor="c", font=FT, shadow=False)
    if lab: T(c, lab, x, y + size * .22 + 34, 32, WH, k, anchor="c", shadow=False)
def nota(c, s_, k=1): T(c, s_, 60, 905, 25, DIM, .95 * k)
def both(*f):
    def g(c, t, A): [q(c, t, A) for q in f]
    return g
exec(open(os.path.join(HERE, "escenas.py"), encoding="utf8").read())
V.set_scenes(SC)

if __name__ == "__main__":
    mode = sys.argv[1]; JF = os.path.join(HERE, "jobs.json")
    OUT_ = os.path.join(HERE, "GeoQuark - Tierra sin giro.mp4"); bounds = [0.0] + [round(s["ts"] * 30) / 30 for s in V.scenes[1:]] + [V.total]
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
        hits = [w("f3", "Cero"), w("i3", "segundo"), w("v5", "frenazo"), w("f4", "clava"), w("w2", "cuatro"), w("o2", "frena"), w("o4", "entero"), w("b2", "millón"), w("b3", "energía")]
        sfx = [("boom", V.S[i] - V.lead + .15, .45) for i in ch] + [("riser", V.S[i] - V.lead - 1.45, .14) for i in ch] + [("boom", t_, .42) for t_ in hits] + [("ding", t_, .10) for t_ in (w("i4", "frenando"), w("l7", "caminando"), w("a3", "roto"), w("p3", "gramos"), w("r3", "girar"), w("t5", "diecinueve"))] + [("tick", w("f3", q), .5) for q in ("Tres", "Dos", "Uno")] + [("pop", s["ts"] + .3, .12) for s in V.scenes if "m" not in s]
        styles = ["electro", "lofi", "trap", "cinematic", "synthwave", "cinematic", "afro", "lofi", "trap", "cinematic", "synthwave", "afro", "electro", "trap", "lofi", "cinematic"]
        gq.mix_audio(V.tl, os.path.join(HERE, "aud"), os.path.join(HERE, "mix.wav"), sfx=sfx, seed=SEED, style="electro", section_styles=styles, chapter_starts=[V.S[i] - (V.lead - .15 if i else 0) for i in V.chap])
        if mode == "audio": sys.exit()
        gq.assemble(files, os.path.join(HERE, "mix.wav"), OUT_); (sys.exit() if "raw" in sys.argv else None); print("MB", gq.fit_size(OUT_, 95, two_pass=True, preset="slow", abr=112))
        cs = [f"{int((0 if n == 0 else V.S[i] - 2) // 60):d}:{int((0 if n == 0 else V.S[i] - 2) % 60):02d} {G[i][1]}" for n, i in enumerate(V.chap)]; json.dump(cs, open(os.path.join(HERE, "chapters.json"), "w"), ensure_ascii=False, indent=0); print("\n".join(cs))
    elif mode == "trans":
        ts = [V.S[i] - V.lead + .15 + d for i in V.chap[1:][int(sys.argv[3]):int(sys.argv[4])] for d in (-.25, -.05, .2, 1.0, 1.95)]; V.jobs(JF + ".s", ts); V.render3d(JF + ".s")
        ims = [cv2.resize(V.frame(float(x))[..., :3], (384, 216), interpolation=cv2.INTER_AREA) for x in ts]; cv2.imwrite(sys.argv[2], np.vstack([np.hstack(ims[i:i + 5]) for i in range(0, len(ims), 5)]))
