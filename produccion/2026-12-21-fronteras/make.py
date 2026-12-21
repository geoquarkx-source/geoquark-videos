"""GeoQuark — video largo: Las 12 fronteras más absurdas de América Latina (se sube el 22/12/2026).
IDENTIDAD VISUAL: "PAPEL DE ATLAS"
- Formato RANKING: cuenta regresiva del 12 al 1. Protagonista: HITO, un mojón de cemento con ojos y patas (tools/3d/models/fr.js), con la franja pintada de los colores de cada frontera.
- Fondo de pergamino con meridianos y fronteras punteadas rojas que avanzan; tinta azul prusia, rojo frontera, mostaza, oliva, lila. Títulos en Bitter Atlas (slab serif negra, nueva).
- Títulos de capítulo: un mojón gigante con el número que cae y rebota, una línea punteada que se dibuja y una tijera que la corta. Transición distinta en cada capítulo.
- Arriba a la derecha: medalla del ranking (#12 … #1) con los dos países. Abajo: la frontera punteada con 12 mojones; Hito camina por ella.
Claves de escena: "clave" = línea del guion; ("clave", "palabra", d) = toma que empieza en esa palabra."""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cv2, cairocffi as cairo
os.environ["GQ_LANG"] = "es-419"
import gq, longform2 as l2, longform3 as l3, reuse
from dibujos import *
from guion import G, parse
SEED = 1222
PAL = dict(ink=INK, deep=DARK, sand=SAND, teal=TEAL, mirror=CREAM, coral=RED, gold=YEL, white=WH, dim=DIM, glass=WH, sea=SEA, land=SAND, green=GREEN, rust=RED, peach=YEL, ice=ICE, cap=YEL)
FT = "Bitter Atlas"
COVERS = ["punteada", "hitos", "teselas", "sellos", "rio", "brujula", "pliegue", "lupa", "cinta", "banderas", "punteada2", "nieve", "papeles"]
RANK = {12: ("FRANCIA", "BRASIL"), 11: ("ARGENTINA", "URUGUAY"), 10: ("URUGUAY", "BRASIL"), 9: ("PERÚ", "COLOMBIA"), 8: ("CHILE", "ARGENTINA"), 7: ("COSTA RICA", "NICARAGUA"), 6: ("BOLIVIA", "CHILE"), 5: ("ECUADOR", "PERÚ"), 4: ("ARGENTINA", "CHILE"), 3: ("COLOMBIA", "NICARAGUA"), 2: ("GUATEMALA · BELICE", "VENEZUELA · GUYANA"), 1: ("ARGENTINA", "CHILE")}
ID = {g[0]: i for i, g in enumerate(G)}
NG = [(a, b, c) for a, b, c in G]
def chapnum(n): return 13 - n if 1 <= n <= 12 else None

class Atlas(l3.Video):
    def background(self, kind, t):
        top, bot, ln = {"papel": (h(0xf8f0dc), h(0xeadbb8), INK), "kraft": (h(0xe6d2a8), h(0xcfb483), INK), "mar": (h(0xd8ecf2), h(0xa9d2e3), SEA), "noche": (h(0x14213d), h(0x23395b), CREAM)}[kind]
        if kind not in self._bg:
            arr = np.zeros((l3.OH, l3.OW, 4), np.uint8); sf, c = self.ctx_of(arr); g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); c.set_source(g); c.paint(); r = np.random.default_rng(5)
            for i in range(-2, 22): line(c, [(i * 100 + 40, -20), (i * 100 - 60, H + 20)], ln, 2, .07)  # meridianos
            for j in range(12): c.new_path(); [c.line_to(x, j * 100 + 20 + 14 * math.sin(x / 300 + j)) for x in range(-20, W + 40, 40)]; c.set_source_rgba(*ln, .07); c.set_line_width(2); c.stroke()
            for i in range(900): x, y = r.random(2) * (W, H); disc(c, x, y, r.random() * 2.2, ln, .05)  # grano de papel
            sf.flush(); arr[..., 3] = 255; self._bg[kind] = arr
        out = self._bg[kind].copy(); sf, c = self.ctx_of(out)
        for j in range(3):  # fronteras punteadas que avanzan
            y0 = 200 + j * 330; pts = [(x, y0 + 60 * math.sin(x / 240 + j * 2) + 30 * math.sin(x / 90 + j)) for x in range(-40, W + 60, 30)]
            c.new_path(); [c.line_to(*p) for p in pts]; c.set_dash([22, 16], -t * 60 * (1 if j % 2 else -1)); c.set_source_rgba(*RED, .18); c.set_line_width(6); c.stroke(); c.set_dash([])
        sf.flush(); return out
    def cover(self, c, kind, p):
        a = 1 - abs(p - .5) * 2; e = ease(min(1, a * 1.12)); up = p < .5
        if e <= 0: return
        if kind in ("punteada", "punteada2"):  # franjas de papel con línea punteada que cruzan
            n = 7; hh = H / n
            for i in range(n):
                k = clamp(e * 1.5 - (i % 3) * .12); s = (i % 2) ^ (kind == "punteada2"); x0, x1 = (0, W * k)
                if s: x0, x1 = W - x1, W
                if x1 - x0 > 1: rr(c, x0 - 30, i * hh - 1, x1 - x0 + 60, hh + 3, 0, [CREAM, h(0xf1e2bf)][i % 2]); c.set_dash([30, 20]); line(c, [(x0, (i + .5) * hh), (x1, (i + .5) * hh)], RED if i % 2 else INK, 9); c.set_dash([])
        elif kind == "hitos":  # mojones que suben desde abajo
            n = 10; w_ = W / n
            for i in range(n):
                k = clamp(e * 1.6 - abs(i - 4.5) * .07); y = H - (H + 160) * k; x = i * w_
                rr(c, x - 2, y, w_ + 4, H + 200, 0, [h(0xe8e4da), h(0xd9d3c4)][i % 2]); poly(c, [(x - 2, y), (x + w_ / 2, y - 90), (x + w_ + 2, y)], h(0xc9c3b4)); rr(c, x - 2, y + 40, w_ + 4, 60, 0, RED); rr(c, x - 2, y + 100, w_ + 4, 60, 0, WH)
        elif kind == "teselas":  # baldosas de colores de países
            nx, ny = 12, 7; rg = np.random.default_rng(3).random((ny, nx)); cw, ch = W / nx, H / ny; cols = [YEL, RED, TEAL, VIO, BLUE, ORG, PINK]
            for j in range(ny):
                for i in range(nx):
                    if e * 1.15 > rg[j, i]: poly(c, [(i * cw - 2, j * ch - 2 + 8 * (i % 2)), ((i + 1) * cw + 2, j * ch - 2), ((i + 1) * cw + 2, (j + 1) * ch + 2 + 8 * (i % 2)), (i * cw - 2, (j + 1) * ch + 2)], cols[(i * 3 + j * 5) % 7], 1, INK, 4)
        elif kind == "sellos":  # sellos de pasaporte que caen
            rg = np.random.default_rng(8)
            c.set_source_rgba(*CREAM, min(1, e * 1.4)); c.paint()
            for i in range(26):
                x, y, q = rg.random(3); k = clamp(e * 2 - q); s = 260 * (1.6 - .6 * eout(k))
                if k > 0: c.save(); c.translate(x * W, y * H); c.rotate((q - .5) * .8); col = [RED, INK, TEAL, VIO][i % 4]; rr(c, -s / 2, -s * .32, s, s * .64, 18, col, .0, col, 10 * k); c.set_source_rgba(*col, k); c.set_line_width(10); gq.rrect(c, -s / 2, -s * .32, s, s * .64, 18); c.stroke(); txt(c, ["ENTRADA", "SALIDA", "FRONTERA", "ADUANA"][i % 4], 0, 16, 46, col, k, anchor="c", font=FT, shadow=False); c.restore()
        elif kind == "rio":
            for q, col in enumerate((ICE, h(0x7fc8f8), SEA, INK)):
                top = H + 160 - (H + 460) * clamp(e * 1.3 - q * .1); c.move_to(0, H)
                for x in range(0, W + 30, 24): c.line_to(x, top + 60 * math.sin(x / 210 + p * 10 + q * 1.5) + 24 * math.sin(x / 70 + p * 16))
                c.line_to(W, H); c.close_path(); c.set_source_rgb(*col); c.fill()
        elif kind == "brujula":  # sectores de rosa de los vientos que giran
            c.save(); c.translate(W / 2, H / 2); c.rotate(p * 2.5)
            for i in range(16):
                g0 = i * PI2 / 16; g1 = g0 + PI2 / 16 * e; poly(c, [(0, 0), (1500 * math.cos(g0), 1500 * math.sin(g0)), (1500 * math.cos(g1), 1500 * math.sin(g1))], [INK, CREAM, RED, CREAM][i % 4])
            c.restore()
        elif kind == "pliegue":  # mapa que se dobla en acordeón
            n = 6; w_ = W / n
            for i in range(n):
                k = e; x = i * w_; sk = (1 if i % 2 else -1) * 40 * k; poly(c, [(x, -10 + sk), (x + w_ * k + 2, -10 - sk), (x + w_ * k + 2, H + 10 - sk), (x, H + 10 + sk)], [h(0xf1e2bf), h(0xe2cfa3)][i % 2]); c.set_dash([20, 14]); line(c, [(x, H * .5 + sk), (x + w_ * k, H * .5 - sk)], RED, 7); c.set_dash([])
        elif kind == "lupa":  # círculo con grilla de coordenadas
            r = 1250 * e; c.new_path(); c.arc(W / 2, H / 2, r, 0, PI2); c.set_source_rgb(*h(0xf1e2bf)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke()
            c.save(); c.arc(W / 2, H / 2, r, 0, PI2); c.clip()
            for i in range(-10, 11): line(c, [(W / 2 + i * 110, 0), (W / 2 + i * 110, H)], INK, 2, .2); line(c, [(0, H / 2 + i * 110), (W, H / 2 + i * 110)], INK, 2, .2)
            c.restore()
        elif kind == "cinta":  # cintas de peligro / aduana en diagonal
            for i in range(9):
                k = clamp(e * 1.4 - i * .04); y = -400 + i * 260; c.save(); c.translate(W / 2, y + 400); c.rotate(-.35 + .7 * (i % 2)); ww = 3200 * k; rr(c, -1600, -70, ww, 140, 0, YEL); c.rectangle(-1600, -70, ww, 140); c.clip()
                for q in range(-30, 40): poly(c, [(q * 110 - 1600, -70), (q * 110 - 1545, -70), (q * 110 - 1645, 70), (q * 110 - 1700, 70)], INK)
                c.restore()
        elif kind == "banderas":  # franjas de colores de banderas
            cols = [h(0x75aadb), WH, h(0x75aadb), RED, WH, h(0x0039a6)]
            for i, col in enumerate(cols):
                k = clamp(e * 1.5 - i * .08); y0 = i * H / len(cols); x = W * (1 - k) if i % 2 else 0; rr(c, x - 2, y0 - 2, W * k + 4, H / len(cols) + 4, 0, col)
        elif kind == "nieve":
            c.set_source_rgba(*h(0xeef4f8), min(1, e * 1.3)); c.paint(); rg = np.random.default_rng(2)
            for i in range(140): x, y, q = rg.random(3); disc(c, x * W, (y * H + p * 900 * (1 + q)) % H, 6 + 18 * q, INK if i % 9 == 0 else WH, e)
        else:  # papeles: hojas que se apilan
            rg = np.random.default_rng(12)
            for i in range(14):
                k = clamp(e * 1.7 - i * .05); x, y, q = rg.random(3)
                if k > 0: c.save(); c.translate(x * W, y * H + (1 - k) * 1200); c.rotate((q - .5) * .9); rr(c, -520, -340, 1040, 680, 14, [CREAM, WH, h(0xf1e2bf)][i % 3], 1, INK, 4); [line(c, [(-440, -240 + j * 70), (440 - 140 * (j % 3), -240 + j * 70)], INK, 6, .25) for j in range(8)]; c.restore()
    def chapter(self, c, t):
        for n, i in enumerate(self.chap[1:], 1):
            ts = self.S[i] - self.lead + .15; u = t - ts
            if -.5 < u < .5: self.cover(c, COVERS[(n - 1) % len(COVERS)], u + .5)
            if not (-.2 < u < 2.55): continue
            kin = eout(prog(u, -.2, .2)); ko = ease(prog(u, 2.05, 2.5)); c.save(); c.set_source_rgba(*CREAM, .93 * kin * (1 - ko)); c.paint()
            for q in range(-2, 22): line(c, [(q * 100 + 40, -20), (q * 100 - 60, H + 20)], INK, 2, .07 * kin * (1 - ko))
            dx = -2200 * ko * ko; c.translate(dx, 0); num = chapnum(n); name = self.G[i][1]
            # mojón con el número que cae y rebota
            k = prog(u, -.1, .35); y = 560 - 900 * (1 - k) ** 2 + (60 * abs(math.sin((u - .35) * 9)) * math.exp(-(u - .35) * 5) if u > .35 else 0)
            mw, mh = 330, 520; x0 = 210; c.save(); c.translate(x0 + mw / 2, y); c.rotate(.04 * math.sin(u * 3))
            rr(c, -mw / 2 + 16, -mh / 2 + 22, mw, mh, 10, INK, .2); poly(c, [(-mw / 2, -mh / 2 + 4), (0, -mh / 2 - 110), (mw / 2, -mh / 2 + 4)], h(0xc9c3b4), 1, INK, 7); rr(c, -mw / 2, -mh / 2, mw, mh, 10, h(0xe8e4da), 1, INK, 7)
            col1, col2 = [(RED, WH), (h(0x75aadb), WH), (YEL, INK), (TEAL, YEL), (BLUE, RED), (VIO, CREAM)][(n - 1) % 6]
            rr(c, -mw / 2 + 4, -mh / 2 + 40, mw - 8, 54, 0, col1); rr(c, -mw / 2 + 4, -mh / 2 + 94, mw - 8, 54, 0, col2)
            s_ = f"{num}" if num else "FIN"; z = 250 if num and num < 10 else 190 if num else 120
            txt(c, s_, 0, mh / 2 - 70, z, INK, 1, anchor="c", font=FT, shadow=False); txt(c, "Nº" if num else "", 0, -mh / 2 + 210, 54, DIM, 1, anchor="c", font=FT, shadow=False); c.restore()
            # nombre del capítulo y línea punteada que se dibuja y se corta
            sz = 118; W_ = wrap(c, name, sz, 1180, FT)
            while len(W_) > 2: sz -= 6; W_ = wrap(c, name, sz, 1180, FT)
            for q, L in enumerate(W_): txt(c, L, 650, 470 + q * sz * 1.12 + 40 * (1 - eout(prog(u, .35 + q * .1, .75 + q * .1))), sz, INK, eout(prog(u, .3 + q * .1, .7 + q * .1)), font=FT, shadow=False)
            yl = 470 + len(W_) * sz * 1.12 + 10; f = eout(prog(u, .5, 1.3)); c.set_dash([34, 22]); line(c, [(650, yl), (650 + 1150 * f, yl)], RED, 12); c.set_dash([])
            if num: chip(c, "FRONTERA ABSURDA" if num != 1 else "LA NÚMERO UNO", 650, 360, 40, RED if num == 1 else INK, K(u, .15, .4), "l")
            sx = 650 + 1150 * f; sc = prog(u, 1.3, 1.7)
            if f > .02: self.scissors(c, sx + 40, yl, u, sc)
            c.restore()
    def scissors(self, c, x, y, u, cut):
        c.save(); c.translate(x, y); o = .35 * abs(math.sin(u * 14)) if cut <= 0 or cut >= 1 else .5 * abs(math.sin(u * 30))
        for s in (-1, 1):
            c.save(); c.rotate(s * o); poly(c, [(-10, -6 * s), (110, -2 * s), (110, 6 * s), (-10, 10 * s)], STEEL, 1, INK, 4); c.restore()
            c.save(); c.rotate(s * o); c.new_path(); c.arc(-46, 22 * s, 26, 0, PI2); c.set_source_rgb(*RED); c.set_line_width(12); c.stroke(); c.restore()
        disc(c, 0, 0, 7, INK); c.restore()
    def stamp(self, c, s_, x, y, k, col, size=100, rot=-0.05):
        if k <= 0: return
        sc = 1 + 1.4 * (1 - eout(k)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); w_ = tw_(c, s_, size, FT) + size * .7; rr(c, -w_ / 2 + 9, -size * .95 + 11, w_, size * 1.34, 12, INK, .22 * k); rr(c, -w_ / 2, -size * .95, w_, size * 1.34, 12, CREAM, k, col, size * .09); c.set_dash([size * .25, size * .15]); rr(c, -w_ / 2 + size * .16, -size * .8, w_ - size * .32, size * 1.04, 8, CREAM, 0, col, size * .03); c.set_dash([]); txt(c, s_, 0, size * .10, size, col if col != YEL else INK, k, anchor="c", font=FT, shadow=False); c.restore()
    def chipx(self, c, s, x, y, size, col, k, anchor="l", fg=None):
        if k <= 0: return
        w_ = tw_(c, s, size, l2.FB) + size * 1.2; hh = size * 1.7; x0 = x if anchor == "l" else x - w_ / 2 if anchor == "c" else x - w_; q = back(k)
        c.save(); c.translate(x0 + w_ / 2, y); c.scale(q, q); rr(c, -w_ / 2 + 5, -hh / 2 + 7, w_, hh, 8, INK, .25 * min(1, k * 2)); rr(c, -w_ / 2, -hh / 2, w_, hh, 8, col, min(1, k * 2)); txt(c, s, 0, size * .36, size, fg or fgof(col), min(1, k * 2), anchor="c", font=l2.FB, shadow=False); c.restore()
    def card(self, c, x, y, w_, hh, lab, val, col, k, unit=None, vs=60):
        if k <= 0: return
        x -= 60 * (1 - back(k)); a = min(1, k * 1.5); rr(c, x + 8, y + 10, w_, hh, 14, INK, .22 * a); rr(c, x, y, w_, hh, 14, CREAM, .97 * a, INK, 4); c.set_dash([16, 10]); line(c, [(x + 24, y + 64), (x + w_ - 24, y + 64)], col, 5, a); c.set_dash([])
        def fit(s_, q, f, m):
            while tw_(c, s_, q, f) > w_ - 62 and q > m: q -= 1
            return q
        q = fit(lab, 34, l2.FB, 20); txt(c, lab, x + 30, y + 46, q, DIM, a, shadow=False); av = hh - 80 - (50 if unit else 18); v = fit(val, min(vs, av / .86), FT, 24); txt(c, val, x + 28, y + 76 + (av + .72 * v) / 2, v, INK if col == YEL else col, a, font=FT, shadow=False)
        if unit: q = fit(unit, 32, l2.FB, 20); txt(c, unit, x + 30, y + hh - 18, q, INK, a, shadow=False)
    def frame(self, t):
        cur = max(n for n, s in enumerate(self.scenes) if s["ts"] <= t or n == 0); s = self.scenes[cur]; arr = self.draw_scene(s, t); d = t - s["ts"]
        if cur > 0 and d < .42 and not s["chap"]: arr = self.compose(self.draw_scene(self.scenes[cur - 1], t), arr, d / .42, s["cut"])
        arr = np.ascontiguousarray(arr); sf, c = self.ctx_of(arr); self.chapter(c, t); g = cairo.LinearGradient(0, 880, 0, H); g.add_color_stop_rgba(0, .07, .1, .2, 0); g.add_color_stop_rgba(1, .07, .1, .2, .5); c.set_source(g); c.rectangle(0, 880, W, 200); c.fill()
        self.overlay(c, t)
        if t < self.S[-1] + self.tl.durs[-1] + .4: self.captions(c, t)
        fo = 1 - prog(t, self.total - .8, self.total)
        if fo < 1: c.set_source_rgba(0, 0, 0, 1 - fo); c.paint()
        sf.flush(); arr[..., 3] = 255; return arr
    def overlay(self, c, t):
        last = self.S[ID["z4"]]
        if t > last: return
        # medalla del ranking (arriba a la derecha) durante cada capítulo numerado
        for n, i in enumerate(self.chap[1:], 1):
            num = chapnum(n)
            if not num: continue
            a0 = self.S[i] - self.lead + .15 + 2.5; a1 = self.S[self.chap[n + 1]] - self.lead + .15 - .2 if n + 1 < len(self.chap) else last
            k = K(t, a0, .5) * (1 - K(t, a1 - .4, .35))
            if k <= 0: continue
            A, B_ = RANK[num]; c.save(); c.translate(0, -180 * (1 - eout(k))); x = W - 50; z = 30; w1 = max(tw_(c, A, z, l2.FB), tw_(c, B_, z, l2.FB)) + 40; ww = 150 + w1
            rr(c, x - ww + 6, 38, ww, 118, 16, INK, .22); rr(c, x - ww, 32, ww, 118, 16, CREAM, .97, INK, 4); rr(c, x - ww, 32, 130, 118, 16, RED if num == 1 else INK); txt(c, f"#{num}", x - ww + 65, 112, 64 if num < 10 else 54, WH, 1, anchor="c", font=FT, shadow=False)
            txt(c, A, x - ww + 150, 82, z, INK, 1, font=l2.FB, shadow=False); c.set_dash([10, 7]); line(c, [(x - ww + 150, 96), (x - 24, 96)], RED, 4); c.set_dash([]); txt(c, B_, x - ww + 150, 134, z, INK, 1, font=l2.FB, shadow=False); c.restore()
        # frontera punteada de progreso con 12 mojones y Hito caminando
        f = t / last; x = 60 + (W - 120) * f; y = 1058; c.set_dash([16, 12]); line(c, [(60, y), (W - 60, y)], WH, 6, .55); line(c, [(60, y), (x, y)], RED, 7, .95); c.set_dash([])
        for i in self.chap[1:-1]:
            xx = 60 + (W - 120) * self.S[i] / last; on = self.S[i] <= t; rr(c, xx - 8, y - 22, 16, 22, 3, h(0xe8e4da) if on else WH, .95, INK, 2); rr(c, xx - 8, y - 18, 16, 5, 0, RED if on else STEEL)
        b = 3 * abs(math.sin(t * 8)); rr(c, x - 13, y - 44 - b, 26, 38, 4, h(0xe8e4da), 1, INK, 3); poly(c, [(x - 13, y - 44 - b), (x, y - 56 - b), (x + 13, y - 44 - b)], h(0xc9c3b4), 1, INK, 3); rr(c, x - 12, y - 38 - b, 24, 6, 0, RED); disc(c, x - 5, y - 26 - b, 4, WH); disc(c, x + 5, y - 26 - b, 4, WH); disc(c, x - 4, y - 26 - b, 2, INK); disc(c, x + 6, y - 26 - b, 2, INK)
        line(c, [(x - 6, y - 6 - b), (x - 6 - 4 * math.sin(t * 16), y)], INK, 4); line(c, [(x + 6, y - 6 - b), (x + 6 + 4 * math.sin(t * 16), y)], INK, 4)

V = Atlas(NG, parse, HERE, PAL, fonts=FT, lead=2.7, gap=.95, seed=SEED, covers=COVERS)
S = lambda k: V.S[ID[k]] if k in ID else V.total
E = lambda k: V.E(ID[k])
w = lambda k, word, n=0, d=0.0: V.w(ID[k], word, n, d)
T, card, chip, tag, stamp = txt, V.card, V.chipx, V.tag, V.stamp
OUT = lambda t, a, d=.4: 1 - K(t, a, d)
SC = {}; _sub = {}
def put(key, d):
    if isinstance(key, tuple): k, word = key[0], key[1]; off = key[2] if len(key) > 2 else -.25; n = _sub.get(k, 0) + 1; _sub[k] = n; d["at"] = (w(k, word) if isinstance(word, str) else S(k) + word) + off; SC[ID[k] + n * .01] = d
    else: SC[ID[key]] = d
def sc3(key, m, p=None, o=None, **k): put(key, dict(m=m, p=p or (lambda r: {}), o=o, **k))
def scr(key, prod, seg, dur, o=None, **k):
    """reusar un tramo de un reel (reuse.py); dur = duración aprox. de la escena en s"""
    m, P = reuse.seg(prod, seg, dur, **{q: k.pop(q) for q in ("push", "tshift", "extra") if q in k}); put(key, dict(m=m, p=lambda r, P=P: dict(P), o=o, off=P["off"], **k))
def sc2(key, bg="papel", **k):
    def dec(f): put(key, dict(d=f, bg=bg, **k)); return f
    return dec
def num(v, dec=0): return f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def big(c, s_, x, y, size, col, k, sub=None, bg=True):
    if k <= 0: return
    while tw_(c, s_, size, FT) > 1500: size -= 4
    c.save(); c.translate(x, y); q = back(k); c.scale(q, q); zs = max(34, size * .28); ww = max(tw_(c, s_, size, FT), tw_(c, sub, zs, l2.FB) if sub else 0) + size * .7; fg = fgof(col); a = min(1, k * 2)
    if bg: hh = size * 1.4 + (zs * 1.5 if sub else 0); rr(c, -ww / 2 + 9, -size * 1.0 + 12, ww, hh, 12, INK, .25 * a); rr(c, -ww / 2, -size * 1.0, ww, hh, 12, col, a, INK if col in (CREAM, WH, YEL) else None, 5)
    T(c, s_, 0, size * .06, size, fg if bg else col, a, anchor="c", font=FT, shadow=False)
    if sub: T(c, sub, 0, size * .34 + zs * 1.05, zs, fg if bg else INK, a, anchor="c", shadow=False)
    c.restore()
def cnt(c, t, x, y, size, val, t0, d, col, pre="", suf="", lab=None, v0=0, dec=0):
    k = K(t, t0, .4)
    if k <= 0: return
    v = v0 + (val - v0) * eout(prog(t, t0, t0 + d)); yr = 1800 <= val <= 2100 and v0 >= 1800; s_ = pre + (str(int(round(v))) if yr else num(v, dec)) + suf; f = pre + (str(int(val)) if yr else num(val, dec)) + suf
    while tw_(c, f, size, FT) > 1500: size -= 4
    ww = max(tw_(c, f, size, FT), tw_(c, lab, 36, l2.FB) if lab else 0) + size * .7; hh = size * 1.36 + (56 if lab else 0); x = clamp(x, ww / 2 + 40, W - ww / 2 - 40); rr(c, x - ww / 2 + 9, y - size * 1.0 + 12, ww, hh, 12, INK, .25 * k); rr(c, x - ww / 2, y - size * 1.0, ww, hh, 12, col, k, INK if col in (CREAM, WH, YEL) else None, 5); T(c, s_, x, y + size * .04, size, fgof(col), k, anchor="c", font=FT, shadow=False)
    if lab: T(c, lab, x, y + size * .28 + 40, 36, fgof(col), k, anchor="c", shadow=False)
def nota(c, s_, k=1): w_ = tw_(c, s_, 25, l2.FB); rr(c, 46, 868, w_ + 30, 42, 8, CREAM, .85 * k); T(c, s_, 60, 897, 25, DARK, k, shadow=False)
def ov(*L, f=None):
    """superposición: ("big"|"stamp", texto, t0, color, {x,y,size,sub,hasta}) ("tag", ancla, texto, t0, color, {dx,dy,size,hasta}) ("cnt", valor, t0, color, {...}) ("chip", ...) ("nota", texto) ("card", rótulo, valor, t0, color, {x,y,w,h,unit,vs})"""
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
    OUT_ = os.path.join(HERE, "GeoQuark - Fronteras absurdas.mp4"); bounds = [0.0] + [round(s["ts"] * 30) / 30 for s in V.scenes[1:]] + [V.total]
    if mode == "info":
        print("dry" if V.dry else "voz", round(V.total / 60, 2), "min", "3D:", round(sum(s["nf"] for s in V.scenes if "m" in s) / 1800, 2), "min", len(V.scenes), "escenas")
        for s in V.scenes: print(G[s["i"]][0], s.get("m", "2d"), s.get("prm", {}).get("shot", ""), round(s["ts"], 1), round(s["te"] - s["ts"], 1))
    elif mode == "sheet":
        out = sys.argv[2]; a = sys.argv[3:]; n = 4
        if a[0] in ID: lo, hi = ID[a[0]], ID[a[1]]; n = int(a[2]) if len(a) > 2 else 4; ts = [s["ts"] + (s["te"] - s["ts"]) * (q + .8) / (n + .05) for s in V.scenes if lo <= s["i"] <= hi for q in range(n)]
        else: ts = [float(x) for x in a]
        V.jobs(JF + ".s", ts); V.render3d(JF + ".s"); ims = []
        for t in ts: im = cv2.resize(V.frame(t)[..., :3], (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{t:.1f}", (6, 350), 0, .6, (0, 255, 255), 2); ims.append(im)
        n = max(4, n) if n != 3 else 6
        while len(ims) % n: ims.append(np.zeros_like(ims[0]))
        v = np.vstack([np.hstack(ims[i:i + n]) for i in range(0, len(ims), n)]); q = min(1, 2000 / v.shape[0], 1900 / v.shape[1]); cv2.imwrite(out, cv2.resize(v, None, fx=q, fy=q, interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 85])
    elif mode == "3d": V.jobs(JF + sys.argv[2].replace("/", "_")); V.render3d(JF + sys.argv[2].replace("/", "_"), sys.argv[2])
    elif mode == "chk":
        bad = set()
        for n, s in enumerate(V.scenes):
            f = round(s["ts"] * 30)
            while f < s["te"] * 30 + 13:
                try:
                    if "m" in s and s.get("o"): arr = np.zeros((l3.OH, l3.OW, 4), np.uint8); sf, c = V.ctx_of(arr); s["o"](c, f / 30, lambda nm: (W / 2, H / 2, True))
                    elif "m" not in s: V.draw_scene(s, f / 30)
                except Exception as e:
                    if n not in bad: print(G[s["i"]][0], s.get("m"), round(f / 30 - s["ts"], 2), repr(e)[:160]); bad.add(n)
                f += 2
        for tt in np.arange(0, V.total, .5):
            try: arr = np.zeros((l3.OH, l3.OW, 4), np.uint8); sf, c = V.ctx_of(arr); V.chapter(c, tt); V.overlay(c, tt)
            except Exception as e: print("capa", tt, repr(e)[:160]); break
        print("chk listo", len(bad))
    elif mode == "render":
        gq.FX = None; only = set(int(x) for x in sys.argv[2].split(",")); gq.render(V.frame, l3.OW, l3.OH, V.total, bounds, HERE, "long", only=only, crf=17, maxrate="9M")
    elif mode in ("final", "audio"):
        files = [os.path.join(HERE, "scenes", f"s{i:02d}.mp4") for i in range(len(bounds) - 1)]; ch = V.chap[1:]
        sfx = [("boom", V.S[i] - V.lead + .15, .40) for i in ch] + [("thump", V.S[i] - V.lead + .55, .30) for i in ch] + [("pop", s["ts"] + .3, .12) for s in V.scenes if "m" not in s] + [(q, t_, v) for q, t_, v in SFX]
        styles = ["cinematic", "afro", "lofi", "synthwave", "afro", "electro", "trap", "afro", "cinematic", "electro", "synthwave", "trap", "cinematic", "lofi"]
        gq.mix_audio(V.tl, os.path.join(HERE, "aud"), os.path.join(HERE, "mix.wav"), sfx=sfx, seed=SEED, style="cinematic", section_styles=styles, chapter_starts=[V.S[i] - (V.lead - .15 if i else 0) for i in V.chap])
        if mode == "audio": sys.exit()
        gq.assemble(files, os.path.join(HERE, "mix.wav"), OUT_); (sys.exit() if "raw" in sys.argv else None); print("MB", gq.fit_size(OUT_, 95, two_pass=True, preset="slow", abr=112))
        cs = [f"{int((0 if n == 0 else V.S[i] - 2.5) // 60):d}:{int((0 if n == 0 else V.S[i] - 2.5) % 60):02d} " + (f"#{chapnum(n)} " if chapnum(n) else "") + G[i][1] for n, i in enumerate(V.chap)]; json.dump(cs, open(os.path.join(HERE, "chapters.json"), "w"), ensure_ascii=False, indent=0); print("\n".join(cs))
    elif mode == "trans":
        ts = [V.S[i] - V.lead + .15 + d for i in V.chap[1:][int(sys.argv[3]):int(sys.argv[4])] for d in (-.25, -.05, .2, 1.0, 1.95)]; V.jobs(JF + ".s", ts); V.render3d(JF + ".s")
        ims = [cv2.resize(V.frame(float(x))[..., :3], (384, 216), interpolation=cv2.INTER_AREA) for x in ts]; cv2.imwrite(sys.argv[2], np.vstack([np.hstack(ims[i:i + 5]) for i in range(0, len(ims), 5)]))
