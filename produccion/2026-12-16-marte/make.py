"""GeoQuark — video largo: Cómo sería mudarse a Marte (se sube el 18/12/2026).
IDENTIDAD VISUAL: "PASAJE A MARTE"
- El espectador es el pasajero: cada capítulo es un TALÓN DE EMBARQUE de papel crema (tramo, día del viaje, código de barras) que entra
  girando y se le arranca el talón al irse. Arriba a la derecha, la etiqueta de valija con el capítulo; abajo, la ruta Tierra→Marte como barra de progreso.
- Paleta: berenjena de fondo, óxido, durazno, celeste hielo, verde lima, crema. (The Line = tinta/arena/plata; Luna = azul/amarillo.)
- Títulos en Archivo Black. Apertura: cold open 3D en primera persona (la esclusa que se abre).
- Transiciones de capítulo que TAPAN la pantalla: compuertas, tormenta de polvo, Marte que crece, duna, franjas, hielo, hipervelocidad.
- 3D estilo dibujo en ~70 % del video (10 modelos marte_*.js) + diagramas 2D propios (dibujos.py)."""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cv2, cairocffi as cairo
import gq, longform2 as l2, longform3 as l3
from dibujos import *
from guion import G, parse
SEED = 616
PAL = dict(ink=INK, deep=h(0x3a1d2c), sand=PEACH, teal=ICE, mirror=CREAM, coral=RED, gold=GOLD, white=WH, dim=DIM, glass=h(0x24152a), sea=INK, land=RUST2, green=LIME, rust=RUST, peach=PEACH, ice=ICE, cap=(1.0, 0.76, 0.52))
FT = "Archivo Black"; MONO = "Inter Display Black"
COVERS = ["polvo", "puertas", "marte", "duna", "franjas", "hielo", "puertas", "estrellas", "duna", "polvo", "marte", "franjas", "estrellas", "hielo", "marte"]
DIAS = {"La ventana": "SALIDA 2028-29", "El viaje": "DÍA 1", "Siete minutos": "MES 7", "El primer paso": "MARTE · DÍA 1", "Respirar": "MARTE · DÍA 2", "Agua": "MARTE · DÍA 10", "Tu casa": "MARTE · DÍA 30",
        "Un martes cualquiera": "MARTE · DÍA 100", "Comer": "MARTE · DÍA 150", "La tormenta": "MARTE · DÍA 200", "Tu cuerpo": "MARTE · DÍA 400", "¿De quién es Marte?": "MARTE · AÑO 2", "De base a ciudad": "MARTE · AÑO ¿?", "¿Cuándo?": "HOY · 2026", "Cierre": "ÚLTIMO LLAMADO"}

class Marte(l3.Video):
    def background(self, kind, t):
        if kind not in self._bg:
            top, mid, bot, hills = {"noche": (INK, h(0x2b1730), h(0x5c2a35), [RUST2, h(0x7d3527)]), "oxido": (h(0x4a1f22), h(0x7d3527), h(0xb9583a), [h(0x6e2f22), h(0x57241d)]), "hielo": (h(0x0f1a2e), h(0x1b3550), h(0x3b6a88), [h(0x24455f), h(0x1a3349)]),
                "espacio": (h(0x0b0812), h(0x17102a), h(0x2a1534), None), "verde": (h(0x12241f), h(0x1d4034), h(0x3f7050), [h(0x244c3a), h(0x1a382c)])}[kind]
            arr = np.zeros((l3.OH, l3.OW, 4), np.uint8); sf, c = self.ctx_of(arr); g = cairo.LinearGradient(0, 0, 0, H)
            for q, col in ((0, top), (.55, mid), (1, bot)): g.add_color_stop_rgb(q, *col)
            c.set_source(g); c.paint(); r = np.random.default_rng(3)
            for i in range(170): disc(c, r.random() * W, r.random() * (760 if hills else 1080), .8 + 1.6 * r.random(), WH, .15 + .5 * r.random())
            glow(c, 1500, 160, 0, 900, RUST if kind != "hielo" else ICE, .16)
            for q, col in enumerate(hills or []):
                c.move_to(0, H)
                for x in range(0, W + 20, 20): c.line_to(x, 880 + 70 * q + 26 * math.sin(x / (230 + 60 * q) + q * 2) + 10 * math.sin(x / 71 + q))
                c.line_to(W, H); c.close_path(); c.set_source_rgb(*col); c.fill()
            sf.flush(); arr[..., 3] = 255; self._bg[kind] = arr
        out = self._bg[kind].copy(); sf, c = self.ctx_of(out); r = np.random.default_rng(8)
        for i in range(26):
            a, b_, q = r.random(3); disc(c, (a * W + t * (14 + 40 * q)) % W, b_ * 900 + 10 * math.sin(t * .7 + i), 1.4 + 2 * q, PEACH, .12 + .25 * abs(math.sin(t * .8 + i)))
        sf.flush(); return out
    def cover(self, c, kind, p):
        """tapa toda la pantalla en p = 0.5"""
        a = 1 - abs(p - .5) * 2; e = ease(min(1, a * 1.12))
        if e <= 0: return
        if kind == "puertas":
            for s in (-1, 1):
                x0 = (W / 2) * (1 - e) * -1 if s < 0 else W / 2 + (W / 2) * (1 - e); g = cairo.LinearGradient(x0, 0, x0 + W / 2, 0); g.add_color_stop_rgb(0, .62, .65, .70); g.add_color_stop_rgb(1, .78, .80, .84); c.rectangle(x0, 0, W / 2 + 2, H); c.set_source(g); c.fill()
                ex = x0 + W / 2 - 90 if s < 0 else x0; c.save(); c.rectangle(ex, 0, 90, H); c.clip(); c.set_source_rgb(*INK); c.paint()
                for i in range(-2, 16): poly(c, [(ex, i * 90), (ex + 90, i * 90 - 60), (ex + 90, i * 90 - 15), (ex, i * 90 + 45)], GOLD)
                c.restore()
                for yy in (160, 540, 920): disc(c, x0 + W / 4, yy, 16, (.4, .42, .46))
        elif kind == "polvo":
            r = np.random.default_rng(4); k = p * 1.5
            for i in range(64):
                a1, b1, q = r.random(3); x = -700 + (a1 * 1.15 + 0) * 900 + p * (W + 1500) - 300 * 0; col = [RUST, RUST2, PEACH, h(0xb9583a)][i % 4]; disc(c, x - 60 * (i % 9), b1 * H, 210 + 190 * q, col, .96)
            if a > .55: c.set_source_rgba(*RUST2, ease((a - .55) / .4)); c.paint()
        elif kind == "marte": planet(c, W / 2, H / 2 + 900 * (1 - e) * (1 if p < .5 else -1), 1300 * e + 10, "marte", p * 1.5)
        elif kind == "duna":
            for q, col in enumerate((PEACH, RUST, RUST2)):
                top = H + 120 - (H + 420) * clamp(e * 1.25 - q * .12); c.move_to(0, H)
                for x in range(0, W + 30, 30): c.line_to(x, top + 60 * math.sin(x / 260 + p * 8 + q * 1.4))
                c.line_to(W, H); c.close_path(); c.set_source_rgb(*col); c.fill()
        elif kind == "franjas":
            for i in range(9):
                k = ease(clamp(a * 1.9 - i * .09)); hh = H / 9 + 1; w_ = (W + 20) * k; c.rectangle(0 if i % 2 == 0 else W - w_, i * hh, w_, hh); c.set_source_rgb(*[RUST, CREAM, INK, ICE, RUST2, GOLD, RUST, LIME, INK][i]); c.fill()
        elif kind == "hielo":
            r = np.random.default_rng(9)
            for i in range(46):
                x, y, q = r.random() * W, r.random() * H, r.random(); R_ = 420 * ease(clamp(a * 1.7 - q * .5)); g0 = q * 6
                if R_ > 2: poly(c, [(x + R_ * (.75 + .25 * math.sin(j * 5 + i)) * math.cos(g0 + j * PI2 / 6), y + R_ * (.75 + .25 * math.sin(j * 5 + i)) * math.sin(g0 + j * PI2 / 6)) for j in range(6)], [ICE, h(0xc8ebff), h(0x6db7e6), WH][i % 4], .97, h(0x4f93c0), 3)
            if a > .8: c.set_source_rgba(*ICE, ease((a - .8) / .15)); c.paint()
        else:
            r = np.random.default_rng(6); c.set_source_rgba(*INK, ease(clamp(a * 1.6))); c.paint()
            for i in range(150):
                g0 = r.random() * PI2; d = 60 + r.random() * 1000; L = 40 + 620 * a * r.random(); line(c, [(W / 2 + d * math.cos(g0), H / 2 + d * math.sin(g0)), (W / 2 + (d + L) * math.cos(g0), H / 2 + (d + L) * math.sin(g0))], [WH, ICE, PEACH][i % 3], 2 + 5 * r.random(), .9 * a)
    def chapter(self, c, t):
        for n, i in enumerate(self.chap[1:], 1):
            ts = self.S[i] - self.lead + .15; u = t - ts
            if -.5 < u < .5: self.cover(c, COVERS[(n - 1) % len(COVERS)], u + .5)
            if not (-.22 < u < 2.35): continue
            kin = back(prog(u, -.22, .35)); ko = prog(u, 1.75, 2.3); c.save(); c.set_source_rgba(*INK, .5 * min(1, kin) * (1 - ko)); c.paint()
            w_, hh = 1180, 430; x, y = (W - w_) / 2, 300 + (1 - kin) * 900; name = G[i][1].upper(); rot = -.035 + .5 * (1 - kin) * .4
            c.save(); c.translate(0, -1250 * ease(ko) ** 2); paper(c, x, y, w_, hh, 1, rot); c.rectangle(0, 0, w_ * .74, 74); c.set_source_rgb(*RUST); c.fill()
            txt(c, "PASAJE A MARTE", 34, 52, 34, CREAM, 1, font=FT, shadow=False); txt(c, f"TRAMO {n:02d} / {len(self.chap) - 1}", w_ * .74 - 30, 50, 28, CREAM, 1, anchor="r", font=MONO, shadow=False)
            sz = 112
            while tw_(c, name, sz, FT) > w_ * .74 - 80: sz -= 3
            txt(c, name, 40, 236, sz, INK, 1, font=FT, shadow=False); txt(c, "DE", 42, 312, 20, RUST2, 1, shadow=False); txt(c, "TIERRA", 42, 352, 36, INK, 1, font=FT, shadow=False); txt(c, "A", 420, 312, 20, RUST2, 1, shadow=False); txt(c, "MARTE", 420, 352, 36, RUST, 1, font=FT, shadow=False)
            line(c, [(262, 340), (400, 340)], RUST2, 4, .7, [2, 12]); ship(c, 268 + 116 * ease(prog(u, .1, 1.9)), 340, 70, math.pi / 2); txt(c, "PASAJERO: VOS   ·   EQUIPAJE: 1 VALIJA", 42, 402, 20, h(0x7a5a58), 1, shadow=False); c.restore()
            c.save(); c.translate(520 * ko, 900 * ko * ko); c.translate(x + w_ / 2, y + hh / 2); c.rotate(rot + .5 * ko); c.translate(-w_ / 2, -hh / 2); sx = w_ * .74; rr(c, sx, 0, w_ - sx, hh, 14, CREAM); c.rectangle(sx, 0, w_ - sx, 74); c.set_source_rgb(*INK); c.fill(); line(c, [(sx, 12), (sx, hh - 10)], h(0xb59b90), 4, 1, [2, 14])
            txt(c, f"{n:02d}", sx + (w_ - sx) / 2, 205, 130, RUST, 1, anchor="c", font=FT, shadow=False); s_ = DIAS[G[i][1]]; q = 30
            while tw_(c, s_, q, MONO) > w_ - sx - 30: q -= 1
            txt(c, s_, sx + (w_ - sx) / 2, 258, q, INK, 1, anchor="c", font=MONO, shadow=False); txt(c, "EMBARQUE", sx + (w_ - sx) / 2, 50, 26, CREAM, 1, anchor="c", font=MONO, shadow=False); r = np.random.default_rng(n); bx = sx + 36
            while bx < w_ - 40: bw = 2 + 7 * r.random(); c.rectangle(bx, 292, bw, 100); c.set_source_rgb(*INK); c.fill(); bx += bw + 3 + 6 * r.random()
            c.restore(); c.restore()
    def overlay(self, c, t):
        n = max([0] + [q for q, i in enumerate(self.chap) if t >= self.S[i] - self.lead + .15]); last = self.S[-1]
        if n > 0 and t < last:
            i = self.chap[n]; k = K(t, self.S[i] + .7, .5) * (1 - K(t, self.chap[n + 1:] and self.S[self.chap[n + 1]] - self.lead - .3 or last - .4, .3)); s_ = G[i][1].upper(); w_ = tw_(c, s_, 24, MONO) + 96; x = W - 44 - w_
            if k > 0:
                c.save(); c.translate(0, -120 * (1 - k)); c.new_path(); c.move_to(x, 66); c.line_to(x + 26, 40); c.line_to(W - 44, 40); c.line_to(W - 44, 92); c.line_to(x + 26, 92); c.close_path(); c.set_source_rgba(*CREAM, .95); c.fill(); disc(c, x + 26, 66, 7, INK); txt(c, f"{n:02d}", x + 42, 75, 24, RUST, 1, font=MONO, shadow=False); txt(c, s_, x + 82, 75, 24, INK, 1, font=MONO, shadow=False); c.restore()
        if 6 < t < last: # ruta de progreso
            f = t / last; line(c, [(60, 1062), (W - 60, 1062)], CREAM, 2, .3, [2, 10]); line(c, [(60, 1062), (60 + (W - 120) * f, 1062)], PEACH, 4, .9); disc(c, 60, 1062, 8, BLUE); disc(c, W - 60, 1062, 9, RUST); ship(c, 60 + (W - 120) * f, 1062, 44, math.pi / 2)

V = Marte(G, parse, HERE, PAL, fonts=FT, lead=2.3, gap=.72, seed=SEED, covers=COVERS)
# Las frases agregadas después (clave "nuevo") llevan id 200, 201…; el resto conserva su número original.
IDS, _a, _b = {}, 0, 200
for _p, _g in enumerate(G):
    if _g[0] == "nuevo": IDS[_b] = _p; _b += 1
    else: IDS[_a] = _p; _a += 1
class _S:
    def __getitem__(self, i): return V.S[IDS[i]] if i in IDS else V.total
S = _S(); w = lambda i, *a, **k: V.w(IDS[i], *a, **k); E = lambda i: V.E(IDS[i])
T, card, chip, tag, stamp = txt, V.card, V.chipx, V.tag, V.stamp
def cnt(c, ct, t, k):  # contador con halo oscuro para que se lea sobre el 3D
    q = eout(prog(t, ct[7], ct[7] + .4)) * k
    if q > 0: c.save(); c.translate(ct[0], ct[1]); c.scale(1.7, 1); glow(c, 0, 0, ct[2] * .5, ct[2] * 1.5, INK, .62 * q); c.restore()
    V.counter_draw(c, ct, t, k)
def cards(c, t, L, x=1430, y=170, cw=430, ch=158, gap=20, vs=58):  # L: [(t0, etiqueta, valor, unidad, color)]
    for j, (t0, a, b_, u, col) in enumerate(L): card(c, x, y + j * (ch + gap), cw, ch, a, b_, col, K(t, t0, .45), u, vs)
def num(v, dec=0): return f"{v:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
def big(c, s_, x, y, size, col, k, sub=None):
    if k <= 0: return
    c.save(); c.translate(x, y); q = back(k); c.scale(q, q); glow(c, 0, -size * .35, 0, size * 2, col, .2 * min(1, k)); T(c, s_, 0, 0, size, col, min(1, k * 2), anchor="c", font=FT)
    if sub: T(c, sub, 0, size * .52, max(28, size * .25), WH, min(1, k * 2), anchor="c")
    c.restore()
SC = {}
def sc3(i, m, p=None, o=None, **k): SC[i] = dict(m="marte_" + m, p=p or (lambda r: {}), o=o, **k)
def sc2(i, bg="noche", **k):
    def dec(f): SC[i] = dict(d=f, bg=bg, **k); return f
    return dec

# ============================================================ INTRO
def o(c, t, A): chip(c, "AFUERA: 0 AIRE PARA RESPIRAR", W / 2, 180, 44, RED, K(t, w(0, "nada"), .4), "c", WH)
sc3(0, "suelo", lambda r: dict(shot="puerta", open=r(w(0, "puerta") - .3)), o)
def o(c, t, A):
    k = K(t, w(1, "burbujas") - .6); r = np.random.default_rng(2); x0, y0, _ = A("astro")
    for i in range(60 if k > 0 else 0):
        a, b_, q = r.random(3); u = (t * (.25 + .3 * q) + b_) % 1; x, y = x0 + (a - .5) * 620 + 14 * math.sin(t * 3 + i), y0 + 560 - u * 900; rad = (8 + 26 * q) * k; disc(c, x, y, rad, ICE, .28 * math.sin(u * math.pi)); c.new_path(); c.arc(x, y, rad, 0, PI2); c.set_source_rgba(1, 1, 1, .8 * math.sin(u * math.pi)); c.set_line_width(3); c.stroke()
    cards(c, t, [(w(1, "presión"), "presión del aire en Marte", "0,6 %", "de la que tenés en la Tierra", ICE), (w(1, "segundos"), "tiempo para reaccionar", "SEGUNDOS", "sin traje", RED)], x=110, y=200, cw=520, ch=175)
sc3(1, "suelo", lambda r: dict(shot="llegada", cam=[[0, [0.9, 1.75, 3.6], [-0.35, 1.6, 0], 42], [6, [0.5, 1.8, 2.6], [-0.3, 1.72, 0], 42], [14, [-0.4, 1.85, 2.0], [-0.22, 1.8, 0], 42]]), o, cut="zoom")
def o(c, t, A):
    k = K(t, w(2, "Marte") - .25, .5)
    if k > 0: c.save(); c.translate(W / 2, 400); q = 1.5 - .5 * k; c.scale(q, q); T(c, "MARTE", 0, 60, 250, CREAM, k, anchor="c", font=FT, spacing=40); chip(c, "TU CASA NUEVA", 0, 135, 46, LIME, k, "c"); c.restore()
sc3(2, "suelo", lambda r: dict(shot="llegada"), o, off=4, cut="fade")
def o(c, t, A):
    k = K(t, w(3, "ventana")); chip(c, "VENTANA ABIERTA · NOV–DIC 2026", W / 2, 170, 42, LIME, k, "c"); big(c, "26 MESES", 640, 760, 150, GOLD, prog(t, w(3, "26"), w(3, "26") + .6), "entre una oportunidad y la otra")
sc3(3, "espacio", lambda r: dict(shot="llega", dur=r(S[4] + 1)), o, cut="whip")
@sc2(4, cut="up")
def pasaje(c, t):
    kin = max(.01, B(t, S[4] - .1, .8)); c.save(); paper(c, 260, 210 + (1 - kin) * 900, 1400, 560, 1, -.03 + .01 * math.sin(t * .7)); c.rectangle(0, 0, 1400, 96); c.set_source_rgb(*RUST); c.fill(); T(c, "PASAJE A MARTE", 44, 68, 48, CREAM, 1, font=FT, shadow=False); T(c, "CLASE ÚNICA", 1356, 64, 30, CREAM, 1, anchor="r", font=MONO, shadow=False)
    F = [("PASAJERO", "VOS", 44, 160, w(4, "vos"), RUST), ("DE", "TIERRA", 44, 300, S[4] + .6, INK), ("A", "MARTE", 470, 300, S[4] + .9, RUST), ("EQUIPAJE", "1 VALIJA", 44, 440, w(4, "valija"), INK), ("FECHA", "2028–2029", 470, 440, w(4, "fecha"), INK), ("PROBLEMAS", "TODOS", 900, 440, w(4, "problemas"), RED)]
    for a, b_, x, y, t0, col in F:
        T(c, a, x, y, 24, h(0x9b7a70), 1, shadow=False); k = prog(t, t0, t0 + .35)
        if k > 0: c.save(); c.translate(x, y + 62); q = 1 + .8 * (1 - eout(k)); c.scale(q, q); T(c, b_, 0, 0, 62, col, k, font=FT, shadow=False); c.restore()
    line(c, [(330, 345), (455, 345)], RUST2, 5, .8, [2, 14]); ship(c, 340 + (t * 60 % 110), 343, 70, math.pi / 2); astro(c, 1120, 405, 260, t, al2=.3, ar=.5 + 1.9 * K(t, w(4, "vos")), ar2=.5 * math.sin(t * 6) * K(t, w(4, "vos"))); line(c, [(850, 110), (850, 550)], h(0xb59b90), 4, 1, [2, 16]); c.restore()
def o(c, t, A): cnt(c, [470, 340, 190, 110, "", "", "vecinos", w(5, "110") - .5, 1.2, GOLD], t, 1); chip(c, "¿CUÁNDO PODRÍA PASAR DE VERDAD?", 470, 560, 38, CREAM, K(t, w(5, "cuándo")), "c"); chip(c, "¿POR QUÉ MUSK CAMBIÓ LA FECHA?", 470, 650, 38, ICE, K(t, w(5, "Musk")), "c")
sc3(5, "base", lambda r: dict(shot="ciudad", dur=15), o, cut="circle")

# ============================================================ 1 LA VENTANA
@sc2(6, "espacio")
def orbitas(c, t):
    cx, cy = 660, 520; a0 = t - S[6]; tv = w(8, "26"); al = K(t, w(8, "acomodados") - .8, 1.2); sp = .55
    tE = -2.2 + sp * a0; tM = tE * 0 - .9 + sp * a0 * 365 / 687
    if t > tv - 4:  # alineación didáctica para el viaje
        pass
    glow(c, cx, cy, 20, 230, GOLD, .6); disc(c, cx, cy, 62 + 2 * math.sin(t * 3), GOLD); disc(c, cx, cy, 50, h(0xffe08a))
    k = K(t, S[6], 1.2)
    for R, col, t0 in ((230, ICE, w(7, "adentro") - .3), (385, RUST, w(7, "afuera") - .3)):
        c.new_path(); c.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + PI2 * k); c.set_source_rgba(*col, .35 + .55 * K(t, t0) * (1 - K(t, t0 + 2.5, 1))); c.set_line_width(5 + 22 * K(t, t0) * (1 - K(t, t0 + 2.5, 1))); c.stroke()
    ex, ey, mx, my = cx + 230 * math.cos(tE), cy + 230 * math.sin(tE), cx + 385 * math.cos(tM), cy + 385 * math.sin(tM)
    if t > S[8]:  # viaje: arco de transferencia que acompaña
        u = ease(prog(t, w(8, "viaje"), w(8, "viaje") + 3)); th0 = -2.0; rr0 = lambda f: 230 + 155 * ease(f); pts = [(cx + rr0(f) * math.cos(th0 + math.pi * f), cy + rr0(f) * math.sin(th0 + math.pi * f)) for f in np.linspace(0, max(.001, u), 40)]
        ex, ey = cx + 230 * math.cos(th0 + 1.7 * math.pi * u), cy + 230 * math.sin(th0 + 1.7 * math.pi * u); mx, my = cx + 385 * math.cos(th0 + math.pi * (.5 + .5 * u)), cy + 385 * math.sin(th0 + math.pi * (.5 + .5 * u))
        if t > tv + 2: sh = (t - tv - 2) * .5; ex, ey = cx + 230 * math.cos(th0 + 1.7 * math.pi + sh), cy + 230 * math.sin(th0 + 1.7 * math.pi + sh); mx, my = cx + 385 * math.cos(th0 + math.pi + sh * .53), cy + 385 * math.sin(th0 + math.pi + sh * .53)
        line(c, pts, LIME, 7, 1 - K(t, tv + 2.5, 1)); p1, p0 = pts[-1], pts[-2]
        if t < tv + 2.6: ship(c, *p1, 90, math.atan2(p1[1] - p0[1], p1[0] - p0[0]) + math.pi / 2, 1, t)
    planet(c, ex, ey, 40, "tierra", t); planet(c, mx, my, 34, "marte", t); T(c, "TIERRA", ex, ey + 78, 28, ICE, k, anchor="c", font=FT); T(c, "MARTE", mx, my + 72, 28, PEACH, k, anchor="c", font=FT)
    big(c, "¿CUÁNDO SALE?", 1440, 330, 84, CREAM, prog(t, w(6, "cuándo"), w(6, "cuándo") + .6) * (1 - prog(t, S[7] - .3, S[7])))
    f = 1 - K(t, S[8] - .2, .3)
    if t < S[8] + .2: cards(c, t, [(w(7, "365") - .2, "una vuelta de la Tierra", "365 días", "carril de adentro", ICE), (w(7, "687") - .2, "una vuelta de Marte", "687 días", "carril de afuera", PEACH)], x=1260, y=260, cw=540, ch=190)
    else: cards(c, t, [(w(8, "26") - .2, "una ventana de viaje cada", "26 meses", "más o menos", LIME), (w(8, "dos"), "si la perdés, esperás", "+2 AÑOS", "no el próximo vuelo", RED)], x=1260, y=260, cw=540, ch=190)
    T(c, "esquema sin escala", 60, 80, 22, DIM, .7, shadow=False)
def o(c, t, A):
    x, y, v = A("sonda"); tag(c, "MMX · Japón", x, y, K(t, w(9, "MMX")), GOLD, 110, -110); x, y, v = A("marte"); tag(c, "MARTE", x, y, K(t, S[9] + 2), PEACH, 90, -60)
    cards(c, t, [(w(9, "octubre"), "lanzamiento", "OCT 2026", "despegó desde Japón", CREAM), (w(9, "Fobos"), "destino", "FOBOS", "una de las dos lunas de Marte", GOLD), (w(9, "pedacito"), "objetivo", "Traer rocas", "de regreso en 2031", LIME)], x=90, y=170, vs=50)
sc3(9, "espacio", lambda r: dict(shot="fobos", land=r(w(9, "pedacito"))), o)
def o(c, t, A):
    for n_, s_ in (("a", "ESCAPADE 1"), ("b", "ESCAPADE 2")): x, y, v = A(n_); tag(c, s_, x, y, K(t, w(10, "gemelas")), ICE if n_ == "a" else LIME, 120 if n_ == "a" else -120, -150 if n_ == "a" else -120)
    chip(c, "NOV 2026: impulso con la gravedad de la Tierra", 90, 190, 34, CREAM, K(t, w(10, "noviembre"))); chip(c, "SEP 2027: llegada a Marte", 90, 270, 34, PEACH, K(t, w(10, "septiembre")))
sc3(10, "espacio", lambda r: dict(shot="gemelas"), o)
@sc2(11, "noche")
def tablero(c, t):
    T(c, "SALIDAS", 140, 190, 84, GOLD, K(t, S[11] - .2), font=FT); T(c, "TIERRA → MARTE", 1780, 186, 46, CREAM, K(t, S[11]), anchor="r", font=FT)
    for s_, x in (("MISIÓN", 140), ("DESTINO", 606), ("ESTADO", 998)): T(c, s_, x, 250, 24, DIM, 1, shadow=False)
    board(c, 140, 275, [(S[11] - .1, [("MMX", 12, CREAM), ("FOBOS", 10, CREAM), ("EN VIAJE", 20, LIME)]), (S[11] + .3, [("ESCAPADE X2", 12, CREAM), ("MARTE", 10, CREAM), ("EN VIAJE", 20, LIME)]),
        (w(11, "Starship") - .2, [("STARSHIP", 12, CREAM), ("MARTE", 10, CREAM), ("50% DE CHANCES", 20, GOLD) if t < w(11, "ninguna") - .6 else ("NO SALE", 20, RED)]), (w(12, "2028") - .4, [("TU VUELO", 12, GOLD), ("MARTE", 10, CREAM), ("2028-2029", 20, GOLD) if t < w(12, "confirmado") - .3 else ("CONFIRMADO", 20, LIME)])], t) if t < w(11, "ninguna") - .6 else board(c, 140, 275, [(S[11] - .1, [("MMX", 12, CREAM), ("FOBOS", 10, CREAM), ("EN VIAJE", 20, LIME)]), (S[11] + .3, [("ESCAPADE X2", 12, CREAM), ("MARTE", 10, CREAM), ("EN VIAJE", 20, LIME)]), (w(11, "ninguna") - .7, [("STARSHIP", 12, CREAM), ("MARTE", 10, CREAM), ("NO SALE", 20, RED)])] + ([(w(12, "2028") - .4 if t < w(12, "confirmado") - .5 else w(12, "confirmado") - .6, [("TU VUELO", 12, GOLD), ("MARTE", 10, CREAM), ("2028-2029", 20, GOLD) if t < w(12, "confirmado") - .5 else ("CONFIRMADO", 20, LIME)])] if t > w(12, "2028") - .4 else []), t)
    k = K(t, w(12, "confirmado") - .2); person(c, 1660, 905, 190, RED, t=t, ar=.3 + 2.1 * k, ar2=.4 * math.sin(t * 7) * k); rr(c, 1730, 812, 70, 92, 10, RED, 1, INK, 5); line(c, [(1750, 812), (1750, 780), (1780, 780), (1780, 812)], INK, 6)
    T(c, "“50 %”: declaración de Elon Musk, 2025", 140, 840, 24, DIM, K(t, w(11, "Musk")) * .9, shadow=False)

# ============================================================ 2 EL VIAJE
def o(c, t, A): x, y, v = A("tierra"); tag(c, "LA TIERRA", x, y, K(t, w(13, "Tierra")), ICE, 90, -90); chip(c, "DÍA " + str(1 + int(60 * ease(prog(t, S[13], S[14])))), 90, 190, 50, CREAM, K(t, S[13]))
sc3(13, "espacio", lambda r: dict(shot="viaje", dur=r(S[14] + 1)), o)
@sc2(14, "espacio")
def dias(c, t):
    T(c, "¿CUÁNTO SE TARDA?", 110, 170, 64, CREAM, K(t, S[14]), font=FT); T(c, "cada cuadrito = 1 día", 112, 215, 28, DIM, K(t, S[14] + .4), shadow=False)
    tl = w(14, "Luna") - .3; T(c, "A MARTE", 110, 320, 44, PEACH, K(t, S[14] + .4), font=FT); calendar(c, 110, 345, 270, 45, 31, ease(prog(t, S[14] + .4, w(14, "meses") + .4)), RUST); big(c, num(270 * ease(prog(t, S[14] + .4, w(14, "meses") + .4))), 1690, 440, 96, PEACH, K(t, S[14] + .5), "días (hasta)")
    T(c, "A LA LUNA", 110, 660, 44, ICE, K(t, tl), font=FT); calendar(c, 110, 690, 3, 45, 60, prog(t, tl + .3, tl + 1.2), ICE); planet(c, 1500, 720, 110, "marte", t * .3); planet(c, 1250, 760, 60, "tierra", t * .3); T(c, "3 días, como en las misiones Apolo", 320, 735, 32, ICE, K(t, tl + 1), shadow=False)
def o(c, t, A): card(c, 1400, 190, 440, 180, "densidad de los huesos", "−1 %", RED, K(t, w(15, "1") - .1), "por mes, sin ejercicio", 70); card(c, 1400, 400, 440, 180, "gimnasio obligatorio", "2 horas", LIME, K(t, w(16, "dos")), "por día", 66)
sc3(15, "casa", lambda r: dict(shot="cabina", gym=r(w(15, "ejercicio"))), o)
def o(c, t, A): cnt(c, [W / 2, 300, 150, 10000, "", " kg", "de comida que dura de 3 a 5 años", w(17, "10.000") - .4, 1.6, GOLD], t, 1 - K(t, S[18] - .3, .3)); x, y, v = A("ele"); tag(c, "≈ 2 ELEFANTES", x, y + 30, K(t, w(18, "elefantes")), LIME, -90, -150, 40); chip(c, "SUPERMERCADOS EN EL CAMINO: 0", W / 2, 180, 40, RED, K(t, w(18, "supermercado") - .5), "c", WH)
sc3(17, "objetos", lambda r: dict(shot="elefantes", ele=r(w(18, "dos") - 1)), o)
@sc2(19, "espacio")
def rayos(c, t):
    r = np.random.default_rng(7); k = K(t, w(19, "radiación") - .6)
    for i in range(46):
        u = (t * (.5 + .5 * r.random()) + r.random()) % 1; y = r.random() * 1100 - 200; x = -200 + u * 1300; line(c, [(x, y + u * 300), (x + 90, y + u * 300 + 21)], [VIO, ICE, WH][i % 3], 4, .75 * k * math.sin(u * math.pi))
    astro(c, 470, 860, 560, t, ICE, al=-.35, ar=.35); sy = 300 + 540 * (.5 - .5 * math.cos((t - S[19]) * 1.1)); kk = K(t, w(19, "tomografía") - .8)
    if kk > 0: line(c, [(250, sy), (690, sy)], LIME, 8, kk); glow(c, 470, sy, 0, 260, LIME, .22 * kk)
    card(c, 880, 180, 470, 180, "radiación en el viaje", "1,8 mSv", VIO, K(t, w(19, "1,8") - .2), "por día (medido por Curiosity)", 68)
    k2 = K(t, w(19, "tomografía")); T(c, "1 TOMOGRAFÍA CADA 5–6 DÍAS DE VIAJE", 880, 440, 34, CREAM, k2, font=FT)
    f = prog(t, w(19, "tomografía") + .2, w(19, "tomografía") + 5)
    for i in range(33):
        q = clamp(f * 33 - i)
        if q > 0: x, y = 910 + (i % 11) * 82, 505 + (i // 11) * 84; b_ = back(q); c.new_path(); c.arc(x, y, 30 * b_, 0, PI2); c.set_source_rgba(*CREAM, 1); c.set_line_width(13); c.stroke(); disc(c, x, y, 9 * b_, VIO)
    T(c, "6 meses de ida ≈ 33 tomografías", 880, 770, 34, GOLD, K(t, w(19, "tomografía") + 5), shadow=False); stamp(c, "GUARDATE ESTE DATO", 1280, 600, prog(t, w(20, "dato"), w(20, "dato") + .4), GOLD, 80)

# ============================================================ 3 SIETE MINUTOS
def o(c, t, A): stamp(c, "FRENAR", 620, 420, prog(t, w(21, "frenar") - .35, w(21, "frenar")), RED, 170)
sc3(21, "espacio", lambda r: dict(shot="llega", dur=r(S[22] - .5)), o)
def o(c, t, A):
    f = ease(prog(t, w(22, "cero") - 4.2, w(22, "cero") + .2)); cnt(c, [420, 350, 130, 19500, "", "", "km/h", w(22, "19.500") - .5, 1.0, GOLD if f < .5 else LIME, 0, (0, w(22, "cero") - 4, w(22, "cero") + .4)], t, 1)
    k = K(t, w(22, "siete") - .3); s_ = 420 * (1 - f); chip(c, f"{int(s_ // 60)}:{int(s_ % 60):02d}", 420, 560, 80, RED, k, "c", WH); stamp(c, "7 MINUTOS DE TERROR", 960, 700, prog(t, w(22, "terror") - .2, w(22, "terror") + .2), RED, 90)
sc3(22, "espacio", lambda r: dict(shot="entrada", fuego=r(w(22, "19.500") - 1), dur=r(S[23] + .5)), o)
@sc2(23, "oxido")
def atm(c, t):
    for q, (x0, nm, col, dens, kind) in enumerate(((0, "TIERRA", ICE, 90, "tierra"), (960, "MARTE", PEACH, 7, "marte"))):
        c.save(); c.rectangle(x0, 0, 960, 1080); c.clip(); g = cairo.LinearGradient(0, 0, 0, H); a, b_ = ((h(0x123a66), h(0x8fd3ff)) if q == 0 else (h(0x2a1520), h(0xd98a62))); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b_); c.set_source(g); c.paint(); r = np.random.default_rng(3)
        for i in range(dens * 3): disc(c, x0 + (r.random() * 960 + 10 * math.sin(t * 2 + i)) % 960, (r.random() * 900 + 10 * math.cos(t * 2 + i)), 4.5, WH, .45)
        c.rectangle(x0, 880, 960, 200); c.set_source_rgb(*(GREEN if q == 0 else RUST2)); c.fill(); cx = x0 + 480
        tp = w(23, "paracaídas") - 1.6; u = t - S[23]; fire = K(t, w(23, "quemarte") - .6) * (1 - K(t, w(23, "quemarte") + 1.4)); kp = B(t, tp, .6)
        y = 270 + 150 * prog(t, S[23], tp); v_ = (t - tp) if t > tp else 0; y += (42 if q == 0 else 250) * v_; yg = 800; crash = q == 1 and y > yg; y = min(y, yg)
        if kp > 0 and not crash:
            rad = 150 * kp; c.save(); c.translate(cx, y - 210); c.rotate(.05 * math.sin(t * 2 + q)); 
            for s in range(6): c.new_path(); c.move_to(0, -10); c.arc(0, 0, rad, math.pi + s * math.pi / 6, math.pi + (s + 1) * math.pi / 6); c.close_path(); c.set_source_rgb(*(RED if s % 2 else CREAM)); c.fill()
            for s in range(7): xx = -rad + s * rad / 3; line(c, [(xx, 0), (0, 150)], CREAM, 3)
            c.restore()
        if fire > 0: glow(c, cx, y + 60, 10, 170, GOLD, .9 * fire); glow(c, cx, y + 70, 0, 100, RED, .9 * fire)
        ship(c, cx, y, 170, .12 * math.sin(t * 3) if not crash else 1.25, 0, t)
        if crash: [disc(c, cx + 170 * math.cos(i), yg + 70 - 40 * abs(math.sin(i * 2)), 50, h(0xb9583a), .9) for i in range(12)]; stamp(c, "¡PUM!", cx, 520, prog(t, tp + 1.85, tp + 2.2), RED, 110)
        chip(c, nm, cx, 110, 46, col, 1, "c"); chip(c, "el aire frena" if q == 0 else "casi no hay aire", cx, 925, 34, LIME if q == 0 else RED, K(t, tp + 1), "c", INK if q == 0 else WH); c.restore()
    c.rectangle(955, 0, 10, 1080); c.set_source_rgb(*CREAM); c.fill()
def o(c, t, A): x, y, v = A("robot"); tag(c, "EL RÉCORD: ≈ 1 TONELADA", x, y + 70, K(t, w(24, "tonelada") - .5) * (1 - K(t, S[24] + 12)), GOLD, 80, -130, 38); x, y, v = A("carga"); chip(c, "CON GENTE: 20 A 100 TONELADAS", W / 2, 190, 50, RED, K(t, w(24, "veinte")), "c", WH)
sc3(24, "objetos", lambda r: dict(shot="pesos", b=r(w(24, "bajar") - .3)), o)
def o(c, t, A): chip(c, "1 · CAER DE PANZA", 90, 200, 44, CREAM, K(t, w(25, "panza"))); chip(c, "2 · GIRAR", 90, 290, 44, GOLD, K(t, w(25, "girar"))); chip(c, "3 · ENCENDER MOTORES", 90, 380, 44, RED, K(t, w(25, "encender")), "l", WH)
sc3(25, "base", lambda r: dict(shot="aterriza", gira=r(w(25, "girar") - .3), llega=r(w(25, "girar") - .3) + 4), o)
@sc2(26, "espacio")
def torre(c, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *h(0x0f1a2e)); g.add_color_stop_rgb(.8, *h(0x6a5a8a)); g.add_color_stop_rgb(1, *h(0xf2a27a)); c.set_source(g); c.paint(); r = np.random.default_rng(1)
    for i in range(90): disc(c, r.random() * W, r.random() * 600, 2, WH, .6)
    c.rectangle(0, 890, W, 190); c.set_source_rgb(*h(0x1c2436)); c.fill(); tx = 1180; tc = w(26, "atrapó")
    for yy in range(0, 12): line(c, [(tx, 890 - yy * 66), (tx + 120, 824 - yy * 66)], STEEL, 7); line(c, [(tx + 120, 890 - yy * 66), (tx, 824 - yy * 66)], STEEL, 7)
    line(c, [(tx, 890), (tx, 90)], STEEL, 14); line(c, [(tx + 120, 890), (tx + 120, 90)], STEEL, 14); k = ease(prog(t, tc - .9, tc + .1)); y = -260 + 780 * eout(prog(t, S[26], tc)); sx = 860 + 60 * math.sin(prog(t, S[26], tc) * 3.1)
    ship(c, sx, y, 520, .10 * (1 - prog(t, S[26], tc)), 1 - prog(t, tc, tc + .7), t)
    for s, oy in ((-1, 0), (1, 14)): a = (1 - k) * .55 * s; line(c, [(tx, 372 + oy), (tx - 430 * math.cos(a), 372 + oy + 430 * math.sin(a) * .55)], GOLD if s < 0 else h(0xd99a2b), 24)
    if t > tc: [disc(c, sx + (i - 9) * 70 + 40 * math.sin(i), 900, 40 + 50 * prog(t, tc, tc + 2), WH, .35 * (1 - prog(t, tc + 1, tc + 5))) for i in range(18)]
    card(c, 130, 200, 480, 180, "Starship · vuelo 15", "NOV 2026", GOLD, K(t, w(26, "noviembre")), "primera nave atrapada por la torre", 60); stamp(c, "ATRAPADA", 470, 560, prog(t, tc + .1, tc + .45), LIME, 100)
@sc2(27, "espacio")
def senal(c, t):
    planet(c, 260, 470, 150, "tierra", t * .2); planet(c, 1640, 470, 170, "marte", t * .2); T(c, "CONTROL EN LA TIERRA", 260, 690, 30, ICE, 1, anchor="c", font=FT); T(c, "VOS", 1640, 710, 40, PEACH, 1, anchor="c", font=FT); ta = w(27, "señal"); u = prog(t, ta, w(27, "ellos") + .3); line(c, [(430, 470), (1450, 470)], CREAM, 3, .35, [3, 18])
    if t > ta:
        x = 1450 - 1020 * u
        for j in range(5): c.new_path(); c.arc(x + j * 34 * (1 if u < 1 else 0), 470, 24 + j * 6, math.pi - .8, math.pi + .8); c.set_source_rgba(*LIME, (1 - j * .17) * (1 - prog(t, w(27, "ellos") + .3, w(27, "ellos") + .8))); c.set_line_width(8); c.stroke()
    big(c, "SEÑAL: VARIOS MINUTOS", 950, 330, 60, LIME, prog(t, ta, ta + .5)); chip(c, "SIN TORRE", 820, 620, 36, RED, K(t, w(27, "torre")), "c", WH); chip(c, "SIN PISTA", 1080, 620, 36, RED, K(t, w(27, "pista")), "c", WH); y = 190 + 130 * ease(prog(t, ta, w(27, "ya"))); ship(c, 1640, y, 120, 0, 1 - prog(t, w(27, "ya"), w(27, "ya") + .3), t)
    bubble(c, 330, 170, "¡Empezó a bajar!", K(t, w(27, "bajar"), .4), CREAM, size=40); k = prog(t, w(27, "aterrizaste") - .2, w(27, "aterrizaste") + .2); stamp(c, "YA ATERRIZASTE…", 1100, 800, k * (1 - prog(t, w(27, "no") + .0, w(27, "no") + .05)) if t < E(27) - .7 else 0, LIME, 72); stamp(c, "…O NO", 1100, 800, prog(t, E(27) - .7, E(27) - .35), RED, 100)

# ============================================================ 4 EL PRIMER PASO
def o(c, t, A):
    k = 1 - K(t, w(29, "saltás") + 4); card(c, 1400, 180, 440, 170, "gravedad de Marte", "38 %", GOLD, K(t, w(29, "38") - .2), "de la terrestre", 72); kb = K(t, w(29, "70") - .3); f = ease(prog(t, w(29, "acá", 1) - .2, w(29, "27") + .2))
    if kb > 0: card(c, 1400, 370, 440, 190, "la balanza marcaría", f"{70 - 43 * f:.0f} kg", ICE if f < .5 else LIME, kb, "antes: 70 kg en tu casa", 78)
    chip(c, "SALTO: MÁS DEL DOBLE", 1400, 620, 38, LIME, K(t, w(29, "doble") - .6))
sc3(28, "suelo", lambda r: dict(shot="paseo", jump=r(w(29, "impulso") - .6)), o)
@sc2(30, "oxido")
def temp(c, t):
    tn = w(31, "noche") - .6; n = ease(prog(t, tn, tn + 1.5))
    if n > 0: c.set_source_rgba(.05, .04, .12, .78 * n); c.paint(); r = np.random.default_rng(2); [disc(c, r.random() * W, r.random() * 800, 2, WH, n * .8) for i in range(80)]
    glow(c, 320, 250, 10, 320, GOLD, .7 * (1 - n)); disc(c, 320, 250, 70, h(0xfff0c8), 1 - n); kp, kc = K(t, w(30, "pies") - .4), K(t, w(30, "cero") - .5); x = 900
    for i in range(14): q = i / 13; col = [RED[j] * q + ICE[j] * (1 - q) for j in range(3)]; rr(c, x - 330, 180 + i * 50, 46, 44, 8, col, (.95 if (q > .5 and kp > 0) or kc > 0 else .25) * (1 - n))
    sh = 5 * math.sin(t * 40) * n; person(c, x + sh, 880, 640, BLUE, t=t, hat="lana" if t > w(31, "gorro") - .1 else None, ojotas=True, al=-.25 - .5 * n, ar=.25 + .5 * n, al2=1.6 * n, ar2=-1.6 * n, face="mal" if n > .3 else "ok")
    if n < 1: card(c, 1210, 660, 460, 180, "en los pies", "24 °C", RED, kp * (1 - n), "mediodía, en el ecuador", 80); card(c, 1210, 230, 460, 180, "en la cabeza", "0 °C", ICE, kc * (1 - n), "a menos de dos metros", 80)
    if n > 0: cnt(c, [1440, 480, 170, 153, "−", " °C", "en los lugares más fríos", w(31, "153") - .8, 1.2, ICE], t, 1)
    if n > .5:
        r = np.random.default_rng(5)
        for i in range(40): u = (t * .12 * (1 + r.random()) + r.random()) % 1; T(c, "✻", r.random() * W, u * 900, 26, ICE, .6 * n, font="DejaVu Sans", shadow=False)
@sc2(32, "noche")
def reloj(c, t):
    cx, cy, R = 500, 500, 270; ky = K(t, w(32, "año") - .5); k = K(t, S[32]); disc(c, cx, cy, R + 22, INK, k); disc(c, cx, cy, R, CREAM, k); kq = ease(prog(t, w(32, "40") - .3, w(32, "40") + 1.2))
    for i in range(12): a = i * PI2 / 12; line(c, [(cx + (R - 34) * math.sin(a), cy - (R - 34) * math.cos(a)), (cx + (R - 12) * math.sin(a), cy - (R - 12) * math.cos(a))], INK, 10)
    if kq > 0: c.new_path(); c.move_to(cx, cy); c.arc(cx, cy, R - 44, -math.pi / 2, -math.pi / 2 + kq * PI2 * 40 / 60); c.close_path(); c.set_source_rgba(*RUST, .75); c.fill()
    a = kq * PI2 * 40 / 60; line(c, [(cx, cy), (cx + 200 * math.sin(a), cy - 200 * math.cos(a))], INK, 14); line(c, [(cx, cy), (cx + 130 * math.sin(-1 + a / 12), cy - 130 * math.cos(-1 + a / 12))], INK, 20); disc(c, cx, cy, 20, RED); big(c, "+40 min", cx, 880, 84, GOLD, prog(t, w(32, "40"), w(32, "40") + .5))
    r_ = K(t, w(32, "alarma") - .3)
    if r_ > 0: sh = 8 * math.sin(t * 60) * (1 - prog(t, w(32, "alarma") + .6, w(32, "alarma") + .9)); [disc(c, cx + s * 190 + sh, cy - 270, 60, RED, r_) for s in (-1, 1)]; [T(c, "z", cx + 250 + i * 46, 260 - i * 50 - 10 * math.sin(t * 2 + i), 60 + i * 20, ICE, K(t, w(32, "durmiendo") - .4 + i * .25), font=FT) for i in range(3)]
    x0 = 960; T(c, "TU PRÓXIMO CUMPLEAÑOS", x0, 290, 44, CREAM, ky, font=FT)
    for j, (nm, d, col, t0) in enumerate((("En la Tierra", 365, ICE, w(32, "año")), ("En Marte", 687, PEACH, w(32, "687") - 1))):
        q = ease(prog(t, t0, t0 + 1.4)); y = 350 + j * 190
        if q > 0: T(c, nm, x0, y + 30, 32, col, 1, shadow=False); rr(c, x0, y + 50, max(20, 800 * d / 687 * q), 66, 14, col); T(c, f"{num(d * q)} días", x0 + 20, y + 98, 42, INK, 1, font=FT, shadow=False); cxk = x0 + 800 * d / 687 * q - 40; rr(c, cxk - 30, y + 12, 60, 38, 8, h(0xff9ac0), 1, INK, 4); line(c, [(cxk, y + 10), (cxk, y - 14)], CREAM, 7); glow(c, cxk, y - 24, 2, 26, GOLD, .9 + .1 * math.sin(t * 20))
def o(c, t, A): chip(c, "EN LA TIERRA: cielo azul, atardecer rojo", 90, 190, 36, CREAM, K(t, w(33, "azul")) * (1 - K(t, E(33) + .2))); chip(c, "EN MARTE: cielo rojizo, atardecer AZUL", 90, 270, 36, ICE, K(t, w(33, "rojizo")) * (1 - K(t, E(33) + .2)))
sc3(33, "suelo", lambda r: dict(shot="ocaso", azul=r(w(33, "esconde") - 2), end=r(S[34]) + 2), o)
@sc2(34, "oxido")
def polvo2(c, t):
    glow(c, 230, 430, 30, 360, GOLD, .8); disc(c, 230, 430, 105, h(0xfff3d0)); T(c, "EL SOL", 230, 600, 30, CREAM, 1, anchor="c", font=FT); r = np.random.default_rng(4); G_ = [(720 + 560 * r.random(), 250 + 400 * r.random(), 18 + 26 * r.random()) for i in range(26)]; k = K(t, S[34]); tb = w(34, "dejan")
    for i, (x, y, s) in enumerate(G_): x += 14 * math.sin(t * .8 + i); y += 12 * math.cos(t * .7 + i * 2); poly(c, [(x + s * (.7 + .3 * math.sin(j * 4 + i)) * math.cos(j * PI2 / 6 + i), y + s * (.7 + .3 * math.sin(j * 4 + i)) * math.sin(j * PI2 / 6 + i)) for j in range(6)], RUST, 1, DARK, 4)
    T(c, "GRANITOS DE POLVO EN EL AIRE", 1000, 190, 34, PEACH, K(t, w(34, "granitos") - .2), anchor="c", font=FT)
    for j in range(9):
        y = 290 + j * 38; u = (t * .55 + j * .23) % 1; kk = K(t, S[34] + .4)
        if j % 2 == 0: x = 350 + u * 1250; line(c, [(x - 110, y), (x, y)], h(0x58b4ff), 9, kk); glow(c, x, y, 0, 30, ICE, .8 * kk)
        else:
            x = 350 + u * 1250; bx = 760 + 50 * (j % 3)
            if x < bx or t < tb: line(c, [(x - 110, y), (x, y)], RED, 9, kk)
            else: d = x - bx; s = -1 if j % 4 == 1 else 1; line(c, [(bx + d * .5, y + s * d * .62), (bx + d * .5 + 60, y + s * (d * .62 + 75))], RED, 9, kk * (1 - u))
    person(c, 1690, 870, 380, LIME, t=t, al=-.3, ar=-2.2 if t > w(34, "azul") else .3, ar2=-.5); chip(c, "pasa la luz AZUL", 1640, 250, 36, ICE, K(t, w(34, "azul")), "c"); chip(c, "la ROJA se desparrama", 1000, 770, 36, RED, K(t, w(34, "roja")), "c", WH); big(c, "SERÍAS EL PRIMERO", 900, 560, 110, GOLD, prog(t, w(34, "primero") - .4, w(34, "primero") + .1))
def o(c, t, A):
    k = K(t, w(35, "tanque") - .4); f = 1 - .93 * ease(prog(t, w(35, "tanque"), w(35, "acaba") + .3)); col = LIME if f > .5 else GOLD if f > .25 else RED
    if k > 0:
        x, y = 1620, 250; rr(c, x, y, 150, 480, 60, h(0x24152a), .9 * k, CREAM, 8); rr(c, x + 14, y + 14 + 452 * (1 - f), 122, max(10, 452 * f), 48, col, k); rr(c, x + 48, y - 36, 54, 40, 8, CREAM, k); T(c, "OXÍGENO", x + 75, y + 545, 40, WH, k, anchor="c", font=FT); T(c, f"{f * 100:.0f} %", x - 30, y + 260, 90, col, k, anchor="r", font=FT)
        if f < .25 and math.sin(t * 12) > 0: glow(c, x + 75, y + 400, 0, 300, RED, .5)
sc3(35, "suelo", lambda r: dict(shot="ocaso", azul=2, end=40), o, off=20)

# ============================================================ 5 RESPIRAR
@sc2(36, "oxido")
def co2(c, t):
    k = K(t, S[36] - .6, .9); cx, cy, R = 520, 500, 270; tp = w(37, "95") - .2; f = ease(prog(t, tp, tp + 1.5)); kb = 1 - K(t, w(37, "sea") - .3, .5)
    if kb > 0:
        c.new_path(); c.arc(cx, cy, R * k, 0, PI2); c.set_source_rgba(*PEACH, .35 * kb); c.fill(); c.new_path(); c.move_to(cx, cy); c.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + PI2 * .95 * f); c.close_path(); c.set_source_rgba(*RUST, kb); c.fill(); disc(c, cx, cy, 150, h(0x57241d), kb); T(c, f"{95 * f:.0f} %" if f > 0 else "?", cx, cy + 36, 100, CREAM, kb, anchor="c", font=FT); T(c, "EL AIRE DE MARTE", cx, 170, 40, PEACH, kb, anchor="c", font=FT); T(c, "dióxido de carbono (CO₂)", 860, 480, 50, PEACH, K(t, w(37, "dióxido")) * kb); T(c, "5 % otros gases", 860, 550, 36, DIM, K(t, w(37, "dióxido") + .5) * kb)
    k2 = B(t, w(37, "sea") - .1, .7); ta = w(37, "arrancarlo") - .5; d = ease(prog(t, ta, ta + .8))
    if k2 > 0:
        c.save(); c.translate(960, 460); c.scale(k2, k2); sh = 6 * math.sin(t * 50) * (1 - d) * K(t, ta - 1.2)
        for s in (-1, 1):
            x = s * (230 + 260 * d) + sh
            if d < .5: [line(c, [(0, y), (x, y)], CREAM, 14, 1 - 2 * d) for y in (-24, 24)]
            disc(c, x, 0, 118, INK); disc(c, x, 0, 108, RED); disc(c, x - 34, -38, 22, WH, .5); T(c, "O", x, 40, 110, WH, 1, anchor="c", font=FT, shadow=False)
        disc(c, 0, 0, 108, INK); disc(c, 0, 0, 98, h(0x4a4652)); disc(c, -30, -34, 20, WH, .35); T(c, "C", 0, 38, 100, WH, 1, anchor="c", font=FT, shadow=False); c.restore(); tag(c, "OXÍGENO: está acá", 1190, 400, K(t, w(37, "oxígeno")) * (1 - d), LIME, 110, -160, 40); chip(c, "…pero pegado al carbono", 960, 700, 42, CREAM, K(t, w(37, "pegado")), "c")
def o(c, t, A):
    chip(c, "MOXIE: un poco más grande que una tostadora", 90, 190, 38, GOLD, K(t, w(38, "tostadora")) * (1 - K(t, S[39] - .2)))
    for n_, s_, t0, col, dy in (("filtro", "1 · filtra el polvo", w(39, "aspira"), CREAM, -230), ("comp", "2 · comprime", w(39, "comprime"), ICE, 240), ("celda", "800 °C", w(39, "800"), RED, -260), ("oxi", "OXÍGENO", w(39, "oxígeno"), LIME, -160), ("desc", "gas que se descarta", w(39, "descarta") - .4, STEEL, 170)): x, y, v = A(n_); tag(c, s_, x, y, K(t, t0), col, 60, dy, 36)
    chip(c, "3 · la electricidad separa las moléculas", 90, 800, 38, GOLD, K(t, w(39, "electricidad")))
sc3(38, "moxie", lambda r: dict(abre=r(S[39] - .4), uno=r(w(39, "Uno")), dos=r(w(39, "Dos")), tres=r(w(39, "Tres"))), o)
def o(c, t, A): k = 1 - K(t, S[41] - .2); cnt(c, [1480, 340, 170, 122, "", " g", "de oxígeno en 16 pruebas", w(40, "122") - .4, 1.2, GOLD], t, k); chip(c, "= un perro chico, 10 horas", 1480, 520, 40, LIME, K(t, w(40, "perro")) * k, "c"); big(c, "¡EN OTRO PLANETA!", 1330, 330, 86, LIME, prog(t, w(41, "vez"), w(41, "vez") + .5))
sc3(40, "objetos", lambda r: dict(shot="perro"), o)
def o(c, t, A): k = 1 - K(t, S[43] - .2); x, y, v = A("uno"); tag(c, "RESPIRAR: ≈ 1 tonelada", x, y, K(t, w(42, "tonelada")) * k, ICE, -60, -200, 38); x, y, v = A("muchos"); tag(c, "VOLVER: ≈ 25 toneladas", x, y, K(t, w(42, "veinticinco")) * k, RED, -120, -240, 42); chip(c, "PRIMERO LA FÁBRICA, DESPUÉS LA GENTE", W / 2, 190, 42, LIME, K(t, w(43, "antes")), "c"); chip(c, "TANQUE LLENO ANTES DE QUE LLEGUES", W / 2, 280, 38, CREAM, K(t, w(43, "tanque")), "c")
sc3(42, "objetos", lambda r: dict(shot="tanques", b=r(w(42, "veinticinco") - .4), c=r(w(43, "árboles") - 1.2)), o)

# ============================================================ 6 AGUA
def o(c, t, A): chip(c, "BUENA: HAY AGUA", 90, 200, 48, LIME, K(t, w(44, "agua") - .1)); chip(c, "MALA: CONGELADA Y ENTERRADA", 90, 300, 48, RED, K(t, w(44, "congelada")), "l", WH)
sc3(44, "hielo", lambda r: dict(shot="tesoro", a=99, b=99, c=99, heli=120, cam=[[0, [-3.6, 2.2, 7.5], [0.9, 1.5, 0], 44], [16, [3.2, 2.6, 6.2], [0.4, 1.3, 0], 42]]), o)
def o(c, t, A): k = 1 - K(t, S[46] - .2); chip(c, "24 DIC 2021", 90, 200, 52, CREAM, K(t, w(45, "diciembre")) * k); card(c, 1400, 190, 440, 180, "cráter", "150 m", GOLD, K(t, w(45, "150") - .2) * k, "más largo que una cancha de fútbol", 78); x, y, v = A("hielo"); tag(c, "¡HIELO!", x, y, K(t, w(45, "hielo")) * k, ICE, 90, -180, 52); chip(c, "EL HIELO MÁS CERCA DEL ECUADOR HASTA ESE MOMENTO", W / 2, 190, 36, ICE, K(t, w(46, "ecuador")), "c"); chip(c, "ecuador = la zona menos fría", W / 2, 270, 36, GOLD, K(t, w(46, "menos")), "c")
sc3(45, "hielo", lambda r: dict(shot="impacto", golpe=r(w(45, "chocó") + .2), gente=r(S[46])), o)
def o(c, t, A): k = 1 - K(t, S[48] + .3); x, y, v = A("polvo"); tag(c, "polvo seco", x, y, K(t, S[47] + 4) * k, PEACH, 120, -60, 34); card(c, 1400, 180, 440, 170, "depósitos", "3,7 km", ICE, K(t, w(47, "3,7") - .2), "de espesor, como máximo", 74); card(c, 1400, 370, 440, 170, "si se derritiera", "1,5–2,7 m", h(0x6db7e6), K(t, w(48, "1,5") - .2), "de agua en todo el planeta", 66); stamp(c, "SIN CONFIRMAR", 620, 420, prog(t, w(48, "confirmarlo") - .6, w(48, "confirmarlo") - .25), RED, 92)
sc3(47, "hielo", lambda r: dict(shot="radar", hielo=r(w(47, "depósitos") - .6), mar=r(w(48, "cubrir") - 1)), o)
def o(c, t, A):
    k = 1 - K(t, S[50] - .2)
    for n_, s_, t0, col, dx in (("agua", "TOMAR", w(49, "tomar"), ICE, -80), ("oxi", "RESPIRAR", w(49, "respirar"), CREAM, 70), ("comb", "VOLVER", w(49, "volver"), GOLD, 80)): x, y, v = A(n_); tag(c, s_, x, y, K(t, t0) * k, col, dx, -190, 44)
    chip(c, "SR-1 FREEDOM · fines de 2028 (plan de la NASA)", 90, 190, 38, VIO, K(t, w(50, "SR-1"))); x, y, v = A("heli"); tag(c, "3 helicópteros buscan hielo", x, y, K(t, w(50, "helicópteros")), LIME, 100, -90, 38)
sc3(49, "hielo", lambda r: dict(shot="tesoro", a=r(w(49, "tomar") - .5), b=r(w(49, "respirar") - .5), c=r(w(49, "volver") - .5), heli=r(S[50] + 1)), o)

# ============================================================ 7 TU CASA
def o(c, t, A): stamp(c, "PELÍCULA", 470, 330, prog(t, w(51, "películas") - .2, w(51, "películas") + .2) * (1 - prog(t, S[52], S[52] + .3)), GOLD, 96); chip(c, "PROBLEMA 1: LA PRESIÓN", 90, 200, 46, ICE, K(t, w(52, "presión")) * (1 - K(t, S[53] - .2))); chip(c, "PROBLEMA 2: LA RADIACIÓN", 90, 200, 46, VIO, K(t, w(53, "radiación"))); chip(c, "sin campo magnético global", 90, 290, 38, CREAM, K(t, w(53, "magnético"))); chip(c, "atmósfera muy fina", 90, 370, 38, CREAM, K(t, w(53, "atmósfera")))
sc3(51, "base", lambda r: dict(shot="cupula", globo=r(w(52, "empuja")), boom=r(w(52, "reventar") + .1), rad=r(w(53, "radiación"))), o)
def o(c, t, A): chip(c, "TU BARRIO: CASAS BAJO TIERRA", 90, 190, 44, LIME, K(t, w(54, "montículos") - .6)); chip(c, "más madriguera que palacio", 90, 280, 38, CREAM, K(t, w(54, "madriguera")))
sc3(54, "base", lambda r: dict(shot="base", tapa=r(w(54, "tapados") - 1)), o)
def o(c, t, A): k = 1 - K(t, w(55, "lava") - .6); chip(c, "VOLCÁN ARSIA MONS", 90, 190, 44, GOLD, K(t, w(55, "Arsia")) * k); card(c, 1400, 190, 440, 190, "7 posibles entradas", "100–250 m", ICE, K(t, w(55, "100") - .3) * k, "de ancho", 66); chip(c, "LA MONTAÑA ENTERA TE HACE DE TECHO", W / 2, 190, 46, LIME, K(t, w(56, "entera") - .6), "c")
sc3(55, "hielo", lambda r: dict(shot="cueva", baja=r(w(55, "lava") - .5)), o)
def o(c, t, A):
    kt = 1 - K(t, w(57, "octubre") - .3); [(lambda p: tag(c, s_, p[0], p[1] + 40, K(t, w(57, "vive") + .2 + j * .55) * kt, col, dx, -130, 36))(A(n_)) for j, (n_, s_, col, dx) in enumerate((("cama", "dormitorio", ICE, -60), ("taller", "taller", LIME, -60), ("cocina", "cocina", GOLD, 70), ("gym", "gimnasio", PEACH, 70)))]; chip(c, "31 OCT 2026: se abre la puerta", 90, 190, 40, CREAM, K(t, w(57, "octubre")) * (1 - K(t, S[58]))); k = 1 - K(t, S[59] - .2); cards(c, t, [(w(57, "378") - .2, "simulación CHAPEA, Houston", "378 días", "encerrados, hasta el 31/10/2026", GOLD), (w(58, "158") - .1, "para cuatro personas", "158 m²", "comida y agua racionadas", CREAM), (w(58, "22") - .1, "cada mensaje", "22 min", "de demora, como en Marte", ICE), (w(58, "ventana") - .2, "ventanas", "0", "ni una sola", RED)], x=1450, y=150, cw=410, ch=152, gap=14, vs=50) if k > .5 else None; big(c, "DÍA 300", 1440, 330, 130, RED, prog(t, w(59, "día") - .1, w(59, "día") + .4)); bubble(c, 300, 260, "¿Otra vez me toca a mí?", K(t, w(59, "platos") + .2, .4), CREAM, size=44)
sc3(57, "casa", lambda r: dict(shot="chapea", platos=r(S[59] - .3)), o)

# ============================================================ 8 UN MARTES CUALQUIERA
def hora(c, s_, k): rr(c, 90, 150, 330, 120, 18, INK, .85 * k, CREAM, 5); T(c, s_, 255, 240, 84, LIME, k, anchor="c", font=MONO, shadow=False)
def o(c, t, A): hora(c, "07:00", K(t, w(60, "alarma") - .2)); x, y, v = A("cocina"); chip(c, "MARTES", 90, 320, 44, GOLD, K(t, w(60, "martes"))); chip(c, "CAFÉ", 340, 320, 44, CREAM, K(t, w(60, "Café")))
sc3(60, "casa", lambda r: dict(shot="dia", times=[0, 99, 99, 99], cam=[[0, [6.6, 3.6, 4.2], [3.4, 1.2, -2.6], 46], [14, [3.4, 2.6, 0.9], [2.7, 1.35, -3.6], 44]]), o)
@sc2(61, "hielo")
def ciclo(c, t):
    cx, cy, R = 780, 480, 280; k = K(t, S[61] - .2); kk = ease(prog(t, S[61], S[61] + 1.5)); c.new_path(); c.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + PI2 * kk); c.set_source_rgba(*ICE, .35); c.set_line_width(40); c.stroke()
    for i in range(22): a = i * PI2 / 22 + t * .9; disc(c, cx + R * math.cos(a), cy + R * math.sin(a), 9 + 3 * math.sin(t * 4 + i), ICE if math.sin(a) < .3 else GOLD, kk)
    for s_, a, t0, col in (("AIRE", -2.6, w(61, "aire"), CREAM), ("SUDOR", -.5, w(61, "sudor"), PEACH), ("ORINA", .6, w(61, "orina"), GOLD), ("CAFÉ", 2.5, w(61, "café") - .2, h(0xc08a5a))): q = B(t, t0 - .1); x, y = cx + R * math.cos(a), cy + R * math.sin(a); (disc(c, x, y, 92 * q, INK), disc(c, x, y, 82 * q, col), T(c, s_, x, y + 12, 36, INK, min(1, q), anchor="c", font=FT, shadow=False)) if q > 0 else None
    big(c, f"{98 * ease(prog(t, w(61, '98') - .4, w(61, '98') + .8)):.0f} %", cx, cy + 40, 150, WH, prog(t, w(61, "98") - .4, w(61, "98")), "del agua vuelve"); person(c, 1480, 880, 470, RED, t=t, ar=1.0, ar2=1.5, face="mal" if t > w(61, "ayer") - .3 else "ok"); rr(c, 1573, 498, 70, 76, 10, CREAM, 1, INK, 6); c.new_path(); c.arc(1650, 536, 20, -1.5, 1.5); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); [line(c, [(1590 + j * 20, 480 - (t * 40 + j * 9) % 40), (1596 + j * 20, 462 - (t * 40 + j * 9) % 40)], WH, 6, .6) for j in range(3)]; bubble(c, 1390, 190, "¿…el de ayer?", K(t, w(61, "ayer"), .4), CREAM, True, 44); T(c, "dato de la Estación Espacial Internacional", 60, 80, 22, DIM, .8, shadow=False)
def o(c, t, A): hora(c, "09:30", K(t, w(62, "mañana"))); [chip(c, s_, 90, 330 + j * 78, 36, CREAM, K(t, w(62, s_))) for j, s_ in enumerate(("Filtros", "bombas", "juntas", "cables"))]; x, y, v = A("taller"); chip(c, "IMPRESORA 3D", 1000, 220, 44, LIME, K(t, w(62, "imprimen")), "c")
sc3(62, "casa", lambda r: dict(shot="dia", cam=[[0, [-1.2, 3.6, 5.8], [-5.0, 1.2, 1.0], 46], [12, [-3.2, 2.5, 3.9], [-4.9, 1.2, 0.9], 42]]), o, cut="whip")
def o(c, t, A): k = 1 - K(t, S[64] - .2); hora(c, "11:00", K(t, S[63] + .1)); [chip(c, s_, 90, 330 + j * 78, 36, col, K(t, t0) * k) for j, (s_, t0, col) in enumerate((("1 · traje", w(63, "traje"), CREAM), ("2 · esclusa", w(63, "esclusa"), CREAM), ("3 · sacar el aire", w(63, "sacar"), ICE), ("4 · abrir la puerta", w(63, "puerta"), LIME)))]; chip(c, "EL POLVO: FINÍSIMO, RASPA Y ES TÓXICO", W / 2 + 160, 200, 42, RED, K(t, w(64, "finísimo")), "c", WH)
sc3(63, "suelo", lambda r: dict(shot="esclusa", out=r(w(63, "puerta")), back=r(S[64] + .6)), o, cut="up")
def o(c, t, A): hora(c, "20:00" if t < w(65, "cena") - .2 else "21:30" if t < w(65, "dormir") - .2 else "23:00", 1); bubble(c, 1330, 180, "Hola hijo, ¿todo bien? Mamá", K(t, w(65, "mail"), .4) * (1 - K(t, w(65, "dormir"))), CREAM, size=40); stamp(c, "MIÉRCOLES: SE ROMPIÓ OTRA COSA", 960, 560, prog(t, w(65, "rompe") - .1, w(65, "rompe") + .3), RED, 74)
sc3(65, "casa", lambda r: dict(shot="dia", cam=[[0, [2.2, 2.6, 6.6], [5.2, 1.2, 2.6], 46], [r(w(65, "cena")) - .4, [3.4, 2.8, 6.0], [5.3, 1.2, 2.4], 46], [r(w(65, "dormir")) - .5, [-1.4, 4.4, 3.2], [-3.6, 1, -3], 46], [r(S[200]), [-2.6, 3.4, 1.0], [-4.6, 1, -3.4], 46]]), o, cut="diag")

def o(c, t, A): hora(c, "DOMINGO" if t < 0 else "10:00", 1); chip(c, "DOMINGO: TURISMO", 90, 320, 46, GOLD, K(t, w(200, "turismo") - .3)); big(c, "MONTE OLIMPO", 1330, 220, 92, CREAM, prog(t, w(200, "Olimpo") - .3, w(200, "Olimpo") + .2), "el volcán más alto que se conoce")
sc3(200, "robot", lambda r: dict(shot="percy", dur=r(S[201]) + 2), o, off=6, cut="whip")
@sc2(201, "oxido")
def olimpo(c, t):
    tb = w(201, "ancho") - .5; z = ease(prog(t, tb, tb + 1.6)); base = 860; km = 23.0 * (1 - z) + 2.45 * z; g = cairo.LinearGradient(0, 200, 0, base); g.add_color_stop_rgb(0, *h(0xf0a070)); g.add_color_stop_rgb(1, *h(0x8a3d28)); cx = 1180 * (1 - z) + 960 * z; k = ease(prog(t, S[201] - .2, S[201] + 1.6)); hh = 25 * km * k; half = 300 * km * (.115 * (1 - z) + z)
    if z > .5: T(c, "la misma montaña, con sus proporciones reales", 960, 330, 40, CREAM, K(t, tb + 1.4), anchor="c")
    c.new_path(); c.move_to(cx - half, base); c.curve_to(cx - half * .9, base - hh * .55, cx - half * .4, base - hh, cx - half * .13, base - hh); c.curve_to(cx - half * .05, base - hh * .93, cx + half * .05, base - hh * .93, cx + half * .13, base - hh); c.curve_to(cx + half * .4, base - hh, cx + half * .9, base - hh * .55, cx + half, base); c.close_path(); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    ke = ease(prog(t, w(201, "Everest") - 1.2, w(201, "Everest"))); ex = 470 * (1 - z) + 120 * z
    if ke > 0: e = 8.85 * km * ke; poly(c, [(ex - 12 * km * .9, base), (ex - 3 * km, base - e * .6), (ex, base - e), (ex + 4 * km, base - e * .55), (ex + 12 * km * .9, base)], h(0x6f8fb0), 1, INK, 5); poly(c, [(ex - 1.5 * km, base - e * .8), (ex, base - e), (ex + 1.8 * km, base - e * .78), (ex + .4 * km, base - e * .72)], WH, 1); T(c, "EVEREST · 8,8 km", ex, base - e - 30, 38, ICE, ke * (1 - z), anchor="c", font=FT)
    line(c, [(60, base), (1860, base)], INK, 8); T(c, "MONTE OLIMPO", cx, base - hh - 40, 46, GOLD, (1 - z) * k, anchor="c", font=FT); kn = K(t, w(201, "25") - .2) * (1 - z); line(c, [(1540, base), (1540, base - hh)], GOLD, 7, kn); T(c, "25 km", 1570, 560, 72, GOLD, kn, font=FT)
    kw = K(t, w(201, "600") - .2); arrow(c, cx, 900, cx + 725 * kw, 900, GOLD, 7, kw); arrow(c, cx, 900, cx - 725 * kw, 900, GOLD, 7, kw); T(c, "600 km de ancho", 960, 560, 100, GOLD, kw, anchor="c", font=FT)
    ka = B(t, w(201, "arriba") - .2, .5)
    if ka > 0: astro(c, 960, base - hh + 6, 170 * ka, t, ICE, ar=2.4); bubble(c, 1060, 600, "¿Y la montaña?", K(t, w(201, "cuenta"), .4), CREAM, size=40)
    T(c, "altura y ancho de Olimpo en distinta escala", 60, 80, 22, DIM, .8 * (1 - z), shadow=False)
@sc2(202, "noche")
def canon(c, t):
    V._world = getattr(V, "_world", None); la = -37.5; sp = 82.0; V.sc_map(c, dict(view=[((-52, la), sp * 1.25), ((-52, la), sp)], move=(0, 1.6), overlays=[(["ARG"], ICE)], ov_at=w(202, "Argentina") - S[202] - .5, yoff=-70, paths=[([(-65.6, -22.1), (-68.3, -54.8)], GOLD, w(202, "Quiaca") - S[202] - .2, 1.2, 8)], names=[(-78, -34, "PACÍFICO", 26), (-44, -47, "ATLÁNTICO", 26)]), t - S[202], 10, 1)
    k = ease(prog(t, S[202] + .3, w(202, "largo") + .2)); sc = W / sp / 111.2; L = 3870 * sc; y0 = 470 - L / 2 - 12; pts = [(1330 + 24 * math.sin(i * .33) + 7 * math.sin(i * 1.7), y0 + L * i / 40) for i in range(int(40 * k) + 1)]; wd = [26 + 24 * abs(math.sin(i * .45 + 1)) * math.sin(math.pi * (i + 3) / 46) for i in range(41)]
    if len(pts) > 1: poly(c, [(x - wd[i], y) for i, (x, y) in enumerate(pts)] + [(x + wd[i], y) for i, (x, y) in list(enumerate(pts))[::-1]], RUST, 1, PEACH, 6); poly(c, [(x - wd[i] * .5, y) for i, (x, y) in enumerate(pts)] + [(x + wd[i] * .5, y) for i, (x, y) in list(enumerate(pts))[::-1]], DARK)
    T(c, "VALLES MARINERIS", 1440, 250, 38, PEACH, K(t, w(202, "Marineris")), font=FT); T(c, "casi 4.000 km", 1440, 325, 56, GOLD, K(t, w(202, "4.000") - .2), font=FT); chip(c, "La Quiaca–Ushuaia: ≈ 3.650 km en línea recta", 60, 170, 34, ICE, K(t, w(202, "Ushuaia"))); card(c, 1440, 480, 420, 190, "en lo más profundo", "> 9 km", RED, K(t, w(202, "nueve") - .2), "más que la altura del Everest", 78); T(c, "misma escala", 1440, 380, 28, DIM, K(t, w(202, "Argentina")), shadow=False)
@sc2(203, "oxido", cut="up")
def resena(c, t):
    kin = max(.01, B(t, S[203] - .2, .6)); c.save(); paper(c, 420, 190, 1080, 620, kin, -.02); g = cairo.LinearGradient(0, 0, 0, 330); g.add_color_stop_rgb(0, *h(0xb9745a)); g.add_color_stop_rgb(1, *h(0xf8d5b4)); c.rectangle(40, 40, 1000, 300); c.set_source(g); c.fill(); c.save(); c.rectangle(40, 40, 1000, 300); c.clip(); poly(c, [(40, 340), (40, 250), (260, 190), (420, 250), (640, 150), (900, 260), (1040, 220), (1040, 340)], RUST); astro(c, 300, 350, 230, t, ICE, ar=2.3, ar2=.4 * math.sin(t * 6)); c.restore(); fl = prog(t, w(203, "foto"), w(203, "foto") + .12) * (1 - prog(t, w(203, "foto") + .12, w(203, "foto") + .7)); rr(c, 40, 40, 1000, 300, 0, WH, fl)
    T(c, "MARTE · excursión del domingo", 50, 410, 44, INK, 1, font=FT, shadow=False)
    for j in range(5):
        q = K(t, w(203, "dos") - .3 + j * .12); on = j < 2; R_ = 34; pts = [(90 + j * 84 + (R_ if i % 2 == 0 else R_ * .42) * math.sin(i * math.pi / 5), 475 - (R_ if i % 2 == 0 else R_ * .42) * math.cos(i * math.pi / 5)) for i in range(10)]
        if q > 0: poly(c, pts, GOLD if on else h(0xdccfc2), q, h(0xc08a2a) if on else h(0xb59b90), 4)
    for j, (s_, t0) in enumerate((("Sin hotel.", w(203, "hotel") - .2), ("Sin baño.", w(203, "baño") - .2), ("Aire contado.", w(203, "contado") - .4))): T(c, s_, 50 + j * 320, 570, 42, h(0x5c3a3a), K(t, t0), shadow=False)
    c.restore()

# ============================================================ 9 COMER
def o(c, t, A): [(lambda p: tag(c, s_, p[0], p[1], K(t, w(67, q)), col, dx, -190, 40))(A(n_)) for n_, s_, q, col, dx in (("tomate", "TOMATES", "tomates", RED, -90), ("quinoa", "QUINOA", "quinoa", GOLD, 70), ("rucula", "RÚCULA", "rúcula", LIME, -80), ("berro", "BERRO", "berro", GREEN, 80))]; chip(c, "10 cultivos en suelo que imita al de Marte", 90, 190, 36, CREAM, K(t, w(67, "diez")))
sc3(66, "huerta", lambda r: dict(shot="huerta", dentro=r(S[67]), cam=[[0, [-9, 4.6, 14], [-2, 1.4, 0], 46], [r(S[67]) - 1, [-12, 2.8, 5], [-4, 1.6, -1], 50], [r(w(67, "tomates")) - 2, [-7.8, 2.4, 2.2], [-4.6, 1.5, -2.4], 56], [r(w(67, "berro")) + 1, [0.6, 2.4, 3.0], [2.6, 1.4, -2.4], 60], [r(w(67, "berro")) + 6, [2.4, 2.4, 2.4], [4, 1.4, -2.4], 58]]), o)
def o(c, t, A): k = 1 - K(t, S[69] - .2); stamp(c, "FRACASÓ", 560, 330, prog(t, w(68, "fracasaron"), w(68, "fracasaron") + .35) * (1 if t < S[69] - .2 else 0), RED, 110); x, y, v = A("veneno"); tag(c, "PERCLORATOS", x, y, K(t, w(69, "percloratos")), LIME, 130, -230, 46); chip(c, "OPCIÓN A: lavar la tierra", 1000, 190, 38, ICE, K(t, w(69, "lavar"))); chip(c, "OPCIÓN B: cultivar en agua", 1000, 275, 38, ICE, K(t, w(69, "agua")))
sc3(68, "huerta", lambda r: dict(shot="papa", veneno=r(w(69, "veneno") - .3)), o)
def o(c, t, A): card(c, 1400, 180, 440, 180, "energía del Sol que llega", "43 %", GOLD, K(t, w(70, "43") - .2), "de la que recibe la Tierra", 76); [chip(c, s_, 110 + j * 230, 200, 42, col, K(t, w(71, s_)) * (1 - K(t, w(71, "electricidad") - .2)), "l") for j, (s_, col) in enumerate((("Luces", GOLD), ("aire", CREAM), ("calor", RED), ("agua", ICE)))]; big(c, "TODO NECESITA ELECTRICIDAD", 720, 250, 70, GOLD, prog(t, w(71, "electricidad"), w(71, "electricidad") + .4))
sc3(70, "huerta", lambda r: dict(shot="luz", led=r(w(70, "LED"))), o)

# ============================================================ 10 LA TORMENTA
def o(c, t, A): k = 1 - K(t, S[74] - .2); card(c, 110, 180, 480, 170, "las tormentas globales llegan", "cada 6–8 años", GOLD, K(t, w(73, "seis")) * k, "terrestres", 56); card(c, 110, 370, 480, 170, "y pueden durar", "MESES", RED, K(t, w(73, "meses") - .3) * k, "", 66); chip(c, "¿EL VIENTO? NO TIRA NADA", 110, 200, 44, LIME, K(t, w(74, "viento"))); stamp(c, "SIN SOL", 960, 480, prog(t, E(74) - .5, E(74) - .1), RED, 150)
sc3(72, "base", lambda r: dict(shot="tormenta", tormenta=r(w(73, "entero") - .2)), o)
def o(c, t, A):
    f = 1 - .98 * ease(prog(t, w(75, "oscureció") - .5, w(75, "cargar") + .3)); col = LIME if f > .5 else GOLD if f > .22 else RED; x, y = 1480, 200; rr(c, x, y, 300, 130, 18, INK, .85, CREAM, 8); rr(c, x + 304, y + 40, 18, 50, 5, CREAM); rr(c, x + 14, y + 14, max(8, 272 * f), 102, 10, col); T(c, f"{100 * f:.0f} %", x + 150, y + 185, 46, col, 1, anchor="c", font=FT); chip(c, "OPPORTUNITY", 90, 190, 48, GOLD, K(t, w(75, "Opportunity"))); chip(c, "último contacto: 10 de junio de 2018", 90, 280, 38, CREAM, K(t, w(75, "último")))
sc3(75, "robot", lambda r: dict(shot="oppy", tormenta=r(w(75, "tormenta") - 1.5), apaga=r(w(75, "cargar") + .5)), o)
def o(c, t, A): k = 1 - K(t, S[77] - .2); x, y, v = A("reactor"); tag(c, "REACTOR NUCLEAR", x, y + 60, K(t, w(76, "reactor")) * k, LIME, 120, -200, 44); chip(c, "DE NOCHE", 90, 200, 44, ICE, K(t, w(76, "noche")) * k); chip(c, "CON TORMENTA", 90, 290, 44, PEACH, K(t, w(76, "tormenta")) * k); card(c, 110, 180, 460, 170, "2 personas, visita corta", "≥ 10 kW", ICE, K(t, w(77, "diez")), "", 70); card(c, 110, 370, 460, 170, "vivir y hacer combustible", "CIENTOS de kW", GOLD, K(t, w(77, "cientos") - .2), "", 50); chip(c, "PANELES para los días lindos", 1010, 200, 38, GOLD, K(t, w(77, "paneles"))); chip(c, "ÁTOMOS para los días feos", 1010, 285, 38, LIME, K(t, w(77, "Átomos")))
sc3(76, "base", lambda r: dict(shot="reactor", noche=r(w(76, "noche") - .8), tormenta=r(w(76, "tormenta") - .6)), o)

# ============================================================ 11 TU CUERPO
@sc2(78, "noche")
def dosis(c, t):
    astro(c, 330, 880, 520, t, VIO, al=-.35, ar=.35); q = .5 + .5 * math.sin(t * 5); glow(c, 330, 560, 0, 160, RED, .35 * q); pts = [(90 + x, 300 + (-70 if (x + int(t * 260)) % 160 in range(60, 72) else 45 if (x + int(t * 260)) % 160 in range(72, 84) else 0)) for x in range(0, 480, 6)]; line(c, pts, LIME, 6, K(t, w(78, "médico") - .4)); T(c, "DOSIS DE RADIACIÓN (milisieverts)", 660, 190, 42, CREAM, K(t, S[78] + .8), font=FT)
    x0, y0, u = 660, 560, 1.02; items = [("IDA", 180, 325, VIO, w(79, "180") - .1), ("EN MARTE", 500, 340, RUST, w(79, "Quinientos".lower()) if False else w(79, "500") - .1), ("VUELTA", 180, 335, h(0xd68bff), w(79, "180", 1) - .1)]; x = x0
    for nm, d, v_, col, t0 in items:
        k = ease(prog(t, t0, t0 + .8))
        if k > 0: rr(c, x, y0 - 150, max(4, v_ * u * k), 150, 6, col); T(c, nm, x + 16, y0 - 88, 34, INK, K(t, t0 + .4), font=FT, shadow=False); T(c, f"{d} días", x + 16, y0 - 46, 30, INK, K(t, t0 + .4), shadow=False)
        x += v_ * u
    k = K(t, w(79, "1.000") - .2); arrow(c, x0 + 1020, y0 + 60, x0 + 1020, y0 + 12, GOLD, 8, k) if k > 0 else None; T(c, "≈ 1.000", x0 + 1020, y0 + 130, 70, GOLD, k, anchor="c", font=FT); k = K(t, w(79, "límite") - .2)
    if k > 0: line(c, [(x0 + 612, y0 - 220), (x0 + 612, y0 - 220 + 250 * k)], RED, 10); T(c, "LÍMITE DE CARRERA: 600", x0 + 590, y0 - 235, 36, RED, k, anchor="c", font=FT)
    card(c, 700, 660, 560, 170, "riesgo de cáncer mortal", "+5 %", RED, K(t, w(80, "5") - .2), "asociado a una dosis así", 74)
def o(c, t, A): x, y, v = A("rueda"); tag(c, "gravedad 1/3", x, y, K(t, w(81, "tercio")) * (1 - K(t, w(81, "tamaño"))), ICE, 160, -120, 42); chip(c, "TAMAÑO: igual", 90, 200, 46, LIME, K(t, w(81, "tamaño"))); chip(c, "FUERZA: menos", 90, 290, 46, RED, K(t, w(81, "fuerza") - .2), "l", WH)
sc3(81, "objetos", lambda r: dict(shot="ratones", b=r(w(81, "mantuvieron") - 1)), o)
@sc2(82, "oxido")
def crecer(c, t):
    ks = [(330, 170, GOLD, S[82]), (640, 290, LIME, w(82, "chico") - .5), (980, 420, ICE, w(82, "crece") - .2), (1370, 500, PEACH, w(82, "crece") + .5)]
    for j, (x, s, col, t0) in enumerate(ks):
        q = B(t, t0, .7)
        if q > 0:
            c.save(); c.translate(x, 880); c.scale(q, q); c.translate(-x, -880); person(c, x, 880, s, col, t=t + j, hair=h(0x6a3a22)); c.restore()
        n = K(t, w(82, "nadie") + j * .15); big(c, "?", x, 850 - s * 1.12, 90 + 22 * j, CREAM, n)
        if j < 3 and t > ks[j + 1][3]: arrow(c, x + s * .25, 900, ks[j + 1][0] - ks[j + 1][1] * .22, 900, CREAM, 6, .7)
    chip(c, "EMBARAZO · INFANCIA · CRECIMIENTO CON 38 % DE GRAVEDAD", W / 2, 130, 36, INK, K(t, S[82] + .5), "c", CREAM); stamp(c, "SIN RESPUESTA", 960, 520, prog(t, w(82, "respuesta") - .5, w(82, "respuesta") - .1), RED, 120)
def chat(c, t, i, title):
    planet(c, 150, 620, 250, "marte", t * .05); planet(c, 1770, 620, 250, "tierra", t * .05); person(c, 330, 880, 340, LIME, t=t, al=-.9, al2=1.8); person(c, 1590, 880, 340, h(0xff9ac0), hair=h(0x8d8d95), t=t + 1, ar=.9, ar2=-1.8); T(c, title, W / 2, 130, 36, DIM, 1, anchor="c", font=FT)
@sc2(83, "espacio")
def llamada(c, t):
    chat(c, t, 83, "VOS EN MARTE  ·  TU MAMÁ EN LA TIERRA"); t0, t1 = w(83, "hola") - .1, w(83, "22") + .3; t2 = w(83, "22", 1) + .4; bubble(c, 420, 400, "Hola, ¿todo bien?", K(t, t0, .3), LIME, size=40)
    for a, b_, x0, x1, y, col in ((t0 + .4, t1, 470, 1450, 620, LIME), (t1 + .4, t2, 1450, 470, 720, h(0xff9ac0))):
        u = prog(t, a, b_)
        if t > a: x = x0 + (x1 - x0) * u; line(c, [(x0, y), (x, y)], col, 8, .8, [2, 18]); disc(c, x, y, 16, WH); glow(c, x, y, 4, 70, col, .8); T(c, f"{22 * u:.0f} min", (x0 + x1) / 2, y - 24, 46, col, 1, anchor="c", font=FT)
    bubble(c, 1500, 400, "¡Todo bien!", K(t, t1 + .1, .3), h(0xffc3da), True, 40); big(c, "¾ DE HORA", W / 2, 300, 110, GOLD, prog(t, w(83, "cuartos") - .2, w(83, "cuartos") + .3))
@sc2(84, "espacio")
def conj(c, t):
    e = ease(prog(t, S[84], w(84, "medio") + .2)); cy = 480; r = 130; k = K(t, S[84]); ex, mx = 280, 1640; sy = 480 - 620 * (1 - e); line(c, [(ex + 130, cy), (mx - 140, cy)], LIME, 6, 1 - .9 * e, [3, 18]); u = (t * .5) % 1; x = mx - 140 + (ex - mx + 270) * u
    if not (e > .8 and x < 1080): disc(c, x, cy, 14, LIME)
    glow(c, 960, sy, 60, 520, GOLD, .75); disc(c, 960, sy, 165 + 4 * math.sin(t * 4), GOLD); disc(c, 960, sy, 140, h(0xffe9a8)); planet(c, ex, cy, 120, "tierra", t * .2); planet(c, mx, cy, 130, "marte", t * .2); T(c, "TIERRA", ex, 670, 34, ICE, 1, anchor="c", font=FT); T(c, "VOS", mx, 680, 40, PEACH, 1, anchor="c", font=FT)
    chip(c, "CADA ~2 AÑOS, EL SOL TAPA LA SEÑAL", W / 2, 760, 42, CREAM, K(t, w(84, "comunicación") - .6), "c"); stamp(c, "SIN SEÑAL", 1340, 340, prog(t, w(84, "solo") - .2, w(84, "solo") + .15), RED, 96)
@sc2(85, "noche")
def muela(c, t):
    k = max(.01, B(t, S[85], .7)); x, y = 520, 480; th = 1 + .06 * math.sin(t * 9); c.save(); c.translate(x, y); c.scale(k * th, k * th); glow(c, 0, 0, 60, 360, RED, .35 + .25 * math.sin(t * 9)); c.new_path(); c.move_to(-150, -60); c.curve_to(-160, -190, -50, -190, 0, -140); c.curve_to(50, -190, 160, -190, 150, -60); c.curve_to(145, 30, 110, 60, 95, 190); c.curve_to(85, 240, 40, 240, 35, 180); c.curve_to(25, 90, -25, 90, -35, 180); c.curve_to(-40, 240, -85, 240, -95, 190); c.curve_to(-110, 60, -145, 30, -150, -60); c.close_path(); c.set_source_rgb(*WH); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); disc(c, 60, -70, 26, h(0x5a4038)); [disc(c, s * 45 - 10, -10, 9, INK) for s in (-1, 1)]; c.new_path(); c.arc(-10, 45, 24, math.pi + .3, PI2 - .3); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.restore()
    kk = B(t, w(85, "dentista") - .3, .6)
    if kk > 0: c.save(); paper(c, 960, 230, 780, 480, min(1.05, kk), .03); T(c, "PRÓXIMO TURNO", 50, 90, 50, RUST, 1, font=FT, shadow=False); T(c, "Dentista más cercano: Tierra", 50, 170, 38, INK, 1, shadow=False); T(c, "Viaje: varios meses", 50, 240, 38, INK, K(t, w(85, "meses") - .2), shadow=False); T(c, "Si la ventana está:", 50, 330, 38, INK, K(t, w(85, "ventana") - .2), shadow=False); stamp(c, "CERRADA", 480, 400, prog(t, w(85, "abierta") + .1, w(85, "abierta") + .45), RED, 70, -.05); c.restore()

def o(c, t, A): cards(c, t, [(w(204, "2010") - .2, "simulación Mars-500", "2010–2011", "seis voluntarios en Moscú", CREAM), (w(204, "520") - .2, "encerrados", "520 días", "ida y vuelta, sin salir nunca", GOLD)], x=1400, y=170, cw=470, ch=180)
sc3(204, "casa", lambda r: dict(shot="cabina", cam=[[0, [4.6, 0.6, 8.2], [2.6, 0.0, 0], 46], [12, [0.4, 0.9, 9.6], [0.8, -0.2, 0], 48]]), o, off=20, cut="whip")
@sc2(205, "hielo")
def mars500(c, t):
    tc = w(205, "cuatro") - .2; cols = [BLUE, RED, GOLD, GREEN, VIO, STEEL]; t25 = w(205, "25") - .4
    for i in range(6):
        mal = i in (0, 1, 3, 5) and t > tc + i * .12; x = 250 + i * 200; person(c, x, 660, 330, cols[i], t=t + i * .7, hair=[h(0x3a2a22), h(0x1c1615), h(0xb5713a)][i % 3], face="mal" if mal else "ok", al=-.25 - (.4 * math.sin(t * 2 + i) if not mal else 0))
        if mal: [T(c, "z", x + 40 + j * 26, 300 - j * 34 - 8 * math.sin(t * 2 + j), 40 + 12 * j, ICE, .9, font=FT) for j in range(2)]
    k = K(t, t25); card(c, 1440, 180, 420, 180, "uno vivía en días de", "25 horas", GOLD, k, "", 70); tm = w(205, "movía") - .6; km = K(t, tm)
    if km > 0:
        x0, y0 = 250, 860; T(c, "CUÁNTO SE MOVÍAN", x0, 730, 32, CREAM, km, font=FT); line(c, [(x0, y0), (x0 + 1500, y0)], CREAM, 4, km); f = ease(prog(t, tm, w(205, "salir"))); pts = []
        for i in range(int(90 * f) + 1): q = i / 90; v = 100 - 78 * min(1, q / .86) ** .8 + (80 * ((q - .9) / .1) ** .7 if q > .9 else 0); pts.append((x0 + 1500 * q, y0 - v + 4 * math.sin(i * 1.3)))
        line(c, pts, LIME if f > .9 else RED, 10); disc(c, *pts[-1], 13, WH); T(c, "día 520", x0 + 1500, y0 - 110 - 20, 30, LIME, K(t, w(205, "salir") - .3), anchor="r", shadow=False)
    stamp(c, "NUNCA DESPEGÓ", 900, 470, prog(t, w(206, "despegó") - .2, w(206, "despegó") + .15), RED, 130)

# ============================================================ 12 ¿DE QUIÉN ES MARTE?
@sc2(86, "oxido")
def ley(c, t):
    planet(c, 1380, 620, 330, "marte", t * .08); fx, fy = 1380, 300; col = [BLUE, RED, GREEN, GOLD, VIO, CREAM][int(t * 1.6) % 6] if t < w(87, "1967") else STEEL; kf = 1 - ease(prog(t, w(87, "mío") + .1, w(87, "mío") + .8))
    c.save(); c.translate(fx, fy); c.rotate(1.5 * (1 - kf)); line(c, [(0, 0), (0, -190)], CREAM, 10); c.new_path(); c.move_to(0, -190)
    for i in range(11): c.line_to(i * 17, -190 + 8 * math.sin(t * 6 + i * .7))
    for i in range(10, -1, -1): c.line_to(i * 17, -90 + 8 * math.sin(t * 6 + i * .7))
    c.close_path(); c.set_source_rgb(*col); c.fill(); T(c, "?" if t < w(87, "1967") else "", 85, -115, 70, INK, 1, anchor="c", font=FT, shadow=False); c.restore(); big(c, "¿QUIÉN MANDA?", 560, 420, 100, CREAM, prog(t, w(86, "manda") - .3, w(86, "manda") + .2) * (1 - prog(t, S[87] - .2, S[87] + .1)))
    kk = B(t, S[87] - .1, .7)
    if kk > 0:
        c.save(); paper(c, 130, 190, 760, 620, min(1.04, kk), -.02); T(c, "TRATADO DEL ESPACIO", 50, 90, 48, INK, 1, font=FT, shadow=False); T(c, "1967", 50, 165, 64, RUST, K(t, w(87, "1967")), font=FT, shadow=False)
        for j, (s_, t0, ok) in enumerate((("Ir", w(87, "ir"), 1), ("Investigar", w(87, "investigar"), 1), ("Instalarte", w(87, "instalarte"), 1), ("Apropiarte del planeta", w(87, "clavar") - .2, 0))): q = K(t, t0); T(c, "✓" if ok else "✕", 56, 260 + j * 82, 60, GREEN if ok else RED, q, font="DejaVu Sans", shadow=False); T(c, s_, 130, 256 + j * 82, 44, INK, q, shadow=False)
        c.restore()
    stamp(c, "ES DE TODOS", 1380, 640, prog(t, w(87, "mío") + .2, w(87, "mío") + .6), CREAM, 90)
@sc2(88, "noche")
def claus(c, t):
    sc = ease(prog(t, S[88], w(88, "curiosa"))); c.save(); paper(c, 220, 130, 900, 760, B(t, S[88] - .1, .7) if t < S[88] + 1 else 1, -.01); c.rectangle(0, 0, 900, 760); c.clip(); T(c, "TÉRMINOS DE USO (2020)", 50, 80, 44, INK, 1, font=FT, shadow=False); T(c, "servicio de internet satelital", 50, 122, 26, h(0x9b7a70), 1, shadow=False); r = np.random.default_rng(3); c.rectangle(0, 140, 900, 620); c.clip(); yy = 190 + 900 * (1 - sc)
    for i in range(-30, 24):
        y = yy + i * 34
        if 150 < y < 760 and not 3 <= i <= 11: rr(c, 50, y, 500 + 300 * r.random(), 12, 6, h(0xc9b5aa))
        elif not 3 <= i <= 11: r.random()
    rr(c, 34, yy + 96, 832, 290, 14, GOLD, .55 * K(t, w(88, "curiosa"))); [T(c, s_, 60, yy + 165 + j * 62, 42, INK, K(t, t0), font=FT, shadow=False) for j, (s_, t0) in enumerate((("Marte es un planeta libre.", w(88, "libre") - .5), ("Ningún gobierno de la Tierra", w(88, "gobierno") - .3), ("tiene autoridad ahí.", w(88, "autoridad") - .3)))]; T(c, "(resumen de la cláusula)", 60, yy + 365, 24, h(0x7a5a58), K(t, w(88, "autoridad")), shadow=False); c.restore()
    person(c, 1510, 880, 480, h(0x3a3b55), hair=h(0xc9c9cf), t=t, ar=1.1 + .2 * math.sin(t * 3), ar2=1.2, pants=h(0x23242c)); bubble(c, 1600, 130, "Una empresa no puede inventar su propia ley", K(t, w(89, "empresa") - .2, .4), CREAM, True, 38, 440) if t > S[89] else None; T(c, "DERECHO ESPACIAL", 1510, 925, 30, GOLD, K(t, S[89]), anchor="c", font=FT)
    k = K(t, w(89, "atada") - .2); pts = [(1620, 610), (1700, 560 + 10 * math.sin(t * 2)), (1790, 480)]; (line(c, pts, STEEL, 10, k, [16, 14]), ship(c, 1800, 360 + 10 * math.sin(t * 2), 230, .1, .6, t, k)) if k > 0 else None
@sc2(90, "espacio")
def carrera(c, t):
    T(c, "ROCAS DE MARTE: LA CARRERA", 110, 160, 56, CREAM, K(t, S[90] - .4), font=FT); planet(c, 1830, 520, 240, "marte", t * .1)
    for j, (nm, s_, t0, col, prog_, st, t1, sc_) in enumerate((("CHINA", "Tianwen-3: sale ~2028, vuelve ~2031", w(90, "China"), RED, .30, "EN PREPARACIÓN", w(90, "2031"), GOLD), ("EE. UU.", "traer las muestras de Perseverance", w(90, "Estados"), ICE, .16, "EN DUDA", w(90, "duda"), RED), ("JAPÓN", "MMX, rumbo a Fobos", w(90, "Japón"), CREAM, .62, "YA EN VIAJE", w(90, "viajando"), LIME))):
        y = 240 + j * 205; k = K(t, t0 - .3); rr(c, 110, y, 1440 * k, 170, 24, WH, .07 * k); line(c, [(140, y + 120), (1520, y + 120)], WH, 3, .3 * k, [4, 16]); T(c, nm, 140, y + 66, 52, col, k, font=FT); T(c, s_, 470, y + 62, 34, WH, k, shadow=False); x = 180 + 1300 * prog_ * ease(prog(t, t0, t0 + 2.5)); ship(c, x + (6 * math.sin(t * 20) if j == 1 and t > t1 else 0), y + 120, 110, math.pi / 2, k if j != 1 else k * (1 - prog(t, t1, t1 + .3)), t, k); chip(c, st, 1500, y + 120, 34, sc_, K(t, t1), "r", INK if sc_ != RED else WH)
def o(c, t, A): big(c, "DONDE ESTÉ EL HIELO", 960, 270, 92, ICE, prog(t, w(91, "hielo") - .5, w(91, "hielo"))); chip(c, "LLEGAR PRIMERO NO TE HACE DUEÑO", 90, 190, 42, CREAM, K(t, w(91, "dueño")) * (1 - K(t, w(91, "mejor"))))
sc3(91, "hielo", lambda r: dict(shot="impacto", golpe=-20, gente=-18, cam=[[0, [17, 10, 19], [0, 0, 0], 48], [6, [15, 4.2, 15], [5, 0.6, 4], 44], [14, [13, 3.0, 13], [5, 0.8, 4], 42]]), o)

# ============================================================ 13 DE BASE A CIUDAD
def o(c, t, A): k = 1 - K(t, S[94] - .3); cnt(c, [440, 360, 220, 110, "", "", "personas como mínimo", w(93, "110") - .5, 1.6, GOLD], t, K(t, S[93]) * k); chip(c, "Scientific Reports, 2020 · cálculo aproximado", 440, 540, 30, CREAM, K(t, w(93, "Reports")) * k, "c")
sc3(92, "base", lambda r: dict(shot="ciudad", dur=r(S[94]) * 1.35), o)
def o(c, t, A): [(lambda p: tag(c, s_, p[0], p[1] + 40, K(t, w(94, q) - .1), col, dx, -130, 38))(A(n_)) for n_, s_, q, col, dx in (("taller", "repara el aire", "repara", LIME, -60), ("cocina", "cocina", "cocina", GOLD, 80), ("gym", "cuida la huerta", "huerta", GREEN, 80), ("cama", "duerme", "duerme", ICE, -60))]; big(c, "EL PROBLEMA ES EL TIEMPO", 960, 250, 76, CREAM, prog(t, w(94, "tiempo") - .2, w(94, "tiempo") + .2) * (1 - prog(t, w(94, "repara") - .6, w(94, "repara") - .3)))
sc3(94, "casa", lambda r: dict(shot="chapea", platos=200, cam=[[0, [-6, 10.5, 14], [0, 0.6, 0], 42], [18, [5, 8.6, 13], [0.3, 0.6, -0.3], 42]]), o)
def o(c, t, A): k = 1 - K(t, S[96] - .2); card(c, 1290, 180, 550, 180, "meta de SpaceX", "+1.000.000", PEACH, K(t, w(95, "millón") - .2) * k, "de personas en una ciudad", 66); card(c, 1290, 385, 550, 180, "carga a Marte (desde 2028)", "US$ 100 M", GOLD, K(t, w(95, "cien") - .2) * k, "por tonelada, según su página", 66); cnt(c, [1430, 380, 150, 2, "US$ ", " M", "tu valija de 20 kilos", w(96, "dos") - .3, .8, GOLD], t, 1)
sc3(95, "objetos", lambda r: dict(shot="valija", b=r(w(96, "dos") - .6)), o)
def o(c, t, A): stamp(c, "HOY NO SE PUEDE", 1330, 330, prog(t, w(97, "no") - .1, w(97, "no") + .25), RED, 90); f = ease(prog(t, w(97, "1,2") - .6, w(97, "1,2") + .5)); card(c, 1290, 480, 550, 190, "presión si se derriten los polos", f"{num(.6 + .6 * f, 1)} %", ICE, K(t, w(97, "0,6") - .3), "de la presión de la Tierra", 84)
sc3(97, "espacio", lambda r: dict(shot="terra", falla=r(w(97, "no") - .2)), o)
@sc2(98, "hielo")
def planb(c, t):
    for q, (x0, nm, col) in enumerate(((0, "ANTÁRTIDA", ICE), (960, "MARTE", PEACH))):
        c.save(); c.rectangle(x0, 0, 960, H); c.clip(); g = cairo.LinearGradient(0, 0, 0, H); a, b_ = ((h(0x16304f), h(0xa9d8f2)) if q == 0 else (h(0x3a1d2c), h(0xe09a70))); g.add_color_stop_rgb(0, *a); g.add_color_stop_rgb(1, *b_); c.set_source(g); c.paint(); poly(c, [(x0, 1080), (x0, 850), (x0 + 250, 800), (x0 + 520, 860), (x0 + 760, 810), (x0 + 960, 860), (x0 + 960, 1080)], WH if q == 0 else RUST2); k = K(t, S[98]); T(c, nm, x0 + 480, 180, 70, col, k, anchor="c", font=FT)
        if q == 0:
            px, py = 300, 850; w_ = .08 * math.sin(t * 5); c.save(); c.translate(px, py); c.rotate(w_); c.scale(1.5, 1.5); disc(c, 0, -70, 74, INK); c.save(); c.scale(.75, 1.15); disc(c, 0, -62, 66, WH); c.restore(); disc(c, 0, -165, 46, INK); [disc(c, s * 15, -170, 12, WH) for s in (-1, 1)]; [disc(c, s * 15, -170, 6, INK) for s in (-1, 1)]; poly(c, [(-12, -152), (12, -152), (0, -134)], GOLD); [poly(c, [(s * 10, 2), (s * 52, 2), (s * 30, -12)], GOLD) for s in (-1, 1)]; [line(c, [(s * 66, -105), (s * (92 + 14 * math.sin(t * 9)), -50)], INK, 22) for s in (-1, 1)]; c.restore()
        else: astro(c, 1260, 870, 360, t, GOLD, al2=.2)
        for j, (a, b2) in enumerate(((("aire", 1), ("aire", 0)), (("gravedad normal", 1), ("gravedad normal", 0)), (("agua congelada", 1), ("agua congelada", 1)))): s_, ok = (a, b2)[q]; kk = K(t, w(98, "paraíso") + .2 + j * .35 if j else w(98, "aire") - .3); T(c, "✓" if ok else "✕", x0 + 500, 400 + j * 100, 72, LIME if ok else RED, kk, font="DejaVu Sans"); T(c, s_, x0 + 580, 394 + j * 100, 40, WH, kk)
        c.restore()
    c.rectangle(955, 0, 10, H); c.set_source_rgb(*CREAM); c.fill(); chip(c, "MARTE NO ES UN PLAN B PARA TODOS", W / 2, 80, 42, GOLD, K(t, w(98, "plan") - .2), "c")

# ============================================================ 14 ¿CUÁNDO?
@sc2(99, "noche")
def fechas(c, t):
    big(c, "¿CUÁNDO?", 960, 560, 220, CREAM, prog(t, w(99, "cuándo") - .3, w(99, "cuándo") + .2) * (1 - prog(t, S[100] - .3, S[100])))
    if t < S[100] - .2: return
    x = lambda yr: 170 + (yr - 2016) * 93.0; y = 560; k = ease(prog(t, S[100] - .2, S[100] + .8)); line(c, [(150, y), (150 + 1650 * k, y)], PEACH, 8); T(c, "LA FECHA QUE SE CORRE", 110, 170, 56, CREAM, k, font=FT)
    for yr in range(2016, 2034, 2): kk = K(t, S[100] + (yr - 2016) * .05); line(c, [(x(yr), y - 14), (x(yr), y + 14)], PEACH, 5, kk); T(c, str(yr), x(yr), y + 56, 30, DIM, kk, anchor="c", shadow=False)
    def salto(a, b_, t0, col, s_, up, dy=0):
        u = ease(prog(t, t0, t0 + 1.1))
        if u <= 0: return
        xa, xb = x(a), x(b_); hh = (200 + dy) * (-1 if up else 1); pts = [(xa + (xb - xa) * f, y + hh * math.sin(f * math.pi)) for f in np.linspace(0, u, 40)]; line(c, pts, col, 9); disc(c, xa, y, 14, col); p = pts[-1]
        if u < 1: ship(c, *p, 90, math.pi / 2 - .6 + 1.2 * u if up else math.pi / 2 + .6 - 1.2 * u, 1, t)
        else: disc(c, xb, y, 18, col)
        chip(c, s_, (xa + xb) / 2, y + hh * 1.13, 34, col, K(t, t0 + .7), "c", INK if col != RED else WH)
    salto(2016, 2025, w(100, "2025") - .9, GOLD, "en 2016: tripulación lista en 2025", True, 20); salto(2025.4, 2026.95, w(100, "2026") - 1.5, RED, "en 2025: 50 % para fines de 2026", False, -20); salto(2026.95, 2032.2, w(101, "cinco") - .6, LIME, "dic 2026: en 5 o 6 años, sin gente", True, -50)
    k = K(t, w(100, "Luna") - .2)
    if k > 0: card(c, 60, 720, 365, 150, "feb 2026 · prioridad: la Luna", "< 10 años", ICE, k, "", 60); card(c, 445, 720, 365, 150, "contra Marte", "> 20 años", RUST, K(t, w(100, "veinte") - .2), "", 60)
    xh = x(2026.95); kk = K(t, S[101]); chip(c, "HOY", xh + 80, y + 112, 34, CREAM, kk, "c")
def o(c, t, A): x, y, v = A("cisterna"); tag(c, "cisterna", x, y, K(t, w(102, "pasar")) * (1 - K(t, w(102, "solo"))), ICE, 100, -140, 38); x, y, v = A("tuya"); tag(c, "tu nave", x, y, K(t, w(102, "pasar") + .4) * (1 - K(t, w(102, "solo"))), GOLD, -110, -140, 38); cnt(c, [1500, 800, 130, 10, "≈ ", "", "recargas para un solo viaje", w(102, "diez") - .4, .9, GOLD], t, 1); chip(c, "YA: llegó a la órbita (sep 2026)", 90, 650, 38, LIME, K(t, w(102, "órbita"))); chip(c, "FALTA: pasar combustible", 90, 735, 38, RED, K(t, w(102, "demostrar")), "l", WH)
sc3(102, "espacio", lambda r: dict(shot="recarga", join=r(w(102, "pasar"))), o)
@sc2(103, "noche")
def miradas(c, t):
    e = .05 * math.sin(t * .9) + (-.11 * K(t, w(103, "vale"), .8) * (1 - K(t, S[104], .8)) + .11 * K(t, S[104] + .4, .8) * (1 - K(t, E(104) - .5, .8))); cx, cy = 960, 300; line(c, [(cx, cy), (cx, 860)], STEEL, 18); poly(c, [(cx - 150, 880), (cx + 150, 880), (cx + 60, 840), (cx - 60, 840)], STEEL)
    for s, t0, hd, col, it in ((-1, w(103, "Unos"), "VALE LA PENA", LIME, (("Una segunda casa para la humanidad", w(103, "segunda")), ("Inventos útiles para la Tierra", w(103, "inventan")))), (1, S[104], "ES DEMASIADO", RED, (("Muy caro y peligroso", w(104, "caro")), ("Los robots pueden investigar", w(104, "robots")), ("Esa plata hace falta acá", w(104, "plata"))))):
        px, py = cx + s * 520 * math.cos(e), cy + s * 520 * math.sin(e); k = K(t, t0 - .3); w_ = 780; [line(c, [(px, py), (px + q * 250, py + 110)], STEEL, 5) for q in (-1, 1)]; rr(c, px - w_ / 2, py + 105, w_, 380, 26, h(0x24152a), .95 * k + .12 * (1 - k), col, 6); T(c, hd, px, py + 185, 56, col, k, anchor="c", font=FT)
        for j, (s_, tt) in enumerate(it): kk = K(t, tt - .2); rr(c, px - w_ / 2 + 36, py + 237 + j * 76, 20, 20, 4, col, kk); T(c, s_, px - w_ / 2 + 74, py + 262 + j * 76, 37, WH, kk, shadow=False)
    line(c, [(cx - 520 * math.cos(e), cy - 520 * math.sin(e)), (cx + 520 * math.cos(e), cy + 520 * math.sin(e))], GOLD, 18); disc(c, cx, cy, 26, GOLD)
def o(c, t, A): k = 1 - K(t, S[106] - .2); cnt(c, [430, 400, 160, 45, "", " km", "en 5 años y medio", w(105, "45") - .5, 1.0, GOLD], t, k); chip(c, "RÉCORD EN OTRO MUNDO", 90, 190, 44, LIME, K(t, w(105, "más")) * k); chip(c, "MARS ODYSSEY: 25 años en órbita (2001–2026)", 90, 190, 40, GOLD, K(t, w(106, "Odyssey")))
sc3(105, "robot", lambda r: dict(shot="percy", dur=r(S[106]), lejos=r(S[106] - .2)), o)

# ============================================================ CIERRE
@sc2(108, "oxido")
def recap(c, t):
    T(c, "EN TRES PUNTOS", 110, 160, 60, CREAM, K(t, S[108] - .5), font=FT)
    for j, (a, b_, col, t0, ic) in enumerate((("ES POSIBLE…", "en el papel. Casi todo se probó en chiquito.", LIME, w(108, "Uno"), 0), ("EL LÍMITE SOS VOS", "radiación, gravedad y distancia.", GOLD, w(109, "Dos"), 1), ("PRIMERO, ROBOTS", "para las personas, nadie tiene fecha firme.", ICE, w(110, "tres"), 2))):
        q = B(t, t0 - .2, .7)
        if q <= 0: continue
        c.save(); paper(c, 150 + j * 70, 210 + j * 222 + (1 - q) * 300, 1230, 196, 1, -.012 + .012 * j + .02 * (1 - q)); rr(c, 0, 0, 170, 196, 14, col); T(c, str(j + 1), 85, 142, 130, INK, 1, anchor="c", font=FT, shadow=False); T(c, a, 205, 86, 54, INK, 1, font=FT, shadow=False); T(c, b_, 205, 146, 38, h(0x5c3a3a), 1, shadow=False); c.restore(); x = 1520 + 70 * j + 60; y = 380 + j * 222
        if ic == 0: planet(c, x, y - 70, 80 * q, "marte", t * .3)
        elif ic == 1: astro(c, x, y + 30, 205 * q, t, GOLD)
        else: ship(c, x, y - 70, 190 * q, .2 + .05 * math.sin(t * 2), 1, t)
def o(c, t, A):
    k = B(t, w(111, "Subís") - .2, .5); u = t - w(111, "Subís"); f = 1 + .05 * math.sin(t * 5); k2 = B(t, w(111, "quedás") - .2, .5); stamp(c, "SOLO IDA", 1440, 330, prog(t, w(111, "vuelvas") - .2, w(111, "vuelvas") + .2), RED, 100)
    for x, s_, col, q in ((1260, "SUBO", LIME, k), (1640, "ME QUEDO", ICE, k2)):
        if q > 0: c.save(); c.translate(x, 560); c.scale(q * f, q * f); rr(c, -175, -62, 350, 124, 30, INK); rr(c, -167, -54, 334, 108, 26, col); T(c, s_, 0, 20, 54 if len(s_) < 6 else 46, INK, 1, anchor="c", font=FT, shadow=False); c.restore()
    chip(c, "CONTAME EN LOS COMENTARIOS", 1450, 700, 36, CREAM, K(t, w(111, "comentarios") - .5), "c"); chip(c, "los leo y respondo", 1450, 775, 34, GOLD, K(t, w(111, "leo")), "c")
sc3(111, "suelo", lambda r: dict(shot="final"), o)
@sc2(112, "espacio")
def fin(c, t):
    planet(c, 960, 1750, 950, "marte", t * .03); V.sc_endcard(c, {}, t - S[112], 10, K(t, S[112] - .2, .6)); k = K(t, E(112))
V.set_scenes({IDS[i]: q for i, q in SC.items()})

if __name__ == "__main__":
    mode = sys.argv[1]; JF = os.path.join(HERE, "jobs.json")
    OUT = os.path.join(HERE, "GeoQuark - Como seria mudarse a Marte.mp4"); bounds = [0.0] + [round(s["ts"] * 30) / 30 for s in V.scenes[1:]] + [V.total]
    if mode == "info":
        print("dry" if V.dry else "voz", round(V.total / 60, 2), "min", "3D:", round(sum(s["nf"] for s in V.scenes if "m" in s) / 1800, 2), "min")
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
        files = [os.path.join(HERE, "scenes", f"s{i:02d}.mp4") for i in range(len(bounds) - 1)]; ch = [i for i in V.chap[1:]]; hits = [w(22, "terror"), w(26, "atrapó"), w(45, "chocó"), w(52, "reventar"), w(74, "Sol"), w(85, "abierta"), w(97, "no"), w(82, "respuesta")]
        sfx = [("boom", V.S[i] - V.lead + .15, .5) for i in ch] + [("riser", V.S[i] - V.lead - 1.45, .16) for i in ch] + [("whoosh", V.S[i] - .75, .22) for i in ch] + [("boom", t_, .42) for t_ in hits] + [("ding", t_, .10) for t_ in (w(12, "confirmado"), w(41, "otro"), w(45, "hielo"), w(93, "110"), w(87, "instalarte"))] + [("pop", s["ts"] + .3, .12) for s in V.scenes if "m" not in s]
        styles = ["cinematic", "synthwave", "lofi", "electro", "cinematic", "lofi", "synthwave", "afro", "lofi", "afro", "trap", "cinematic", "electro", "synthwave", "electro", "cinematic"]
        gq.mix_audio(V.tl, os.path.join(HERE, "aud"), os.path.join(HERE, "mix.wav"), sfx=sfx, seed=SEED, style="cinematic", section_styles=styles, chapter_starts=[V.S[i] - (V.lead - .15 if i else 0) for i in V.chap])
        if mode == "audio": sys.exit()
        gq.assemble(files, os.path.join(HERE, "mix.wav"), OUT); (sys.exit() if "raw" in sys.argv else None); print("MB", gq.fit_size(OUT, 95, two_pass=True, preset="slow", abr=112))
        cs = [f"{int((0 if n == 0 else V.S[i] - 2) // 60):d}:{int((0 if n == 0 else V.S[i] - 2) % 60):02d} {G[i][1]}" for n, i in enumerate(V.chap)]; json.dump(cs, open(os.path.join(HERE, "chapters.json"), "w"), ensure_ascii=False, indent=0); print("\n".join(cs))
    elif mode == "trans":  # hoja de transiciones de capítulo: trans salida.jpg a b
        ts = [f"{V.S[i] - V.lead + .15 + d:.2f}" for i in V.chap[1:][int(sys.argv[3]):int(sys.argv[4])] for d in (-.25, -.05, .2, 1.0, 1.95)]
        sys.argv = [sys.argv[0], "sheet", sys.argv[2]] + ts; V.jobs(JF + ".s", [float(x) for x in ts]); V.render3d(JF + ".s")
        ims = [cv2.resize(V.frame(float(x))[..., :3], (512, 288), interpolation=cv2.INTER_AREA) for x in ts]; cv2.imwrite(sys.argv[2], np.vstack([np.hstack(ims[i:i + 5]) for i in range(0, len(ims), 5)]))
