"""Reel 14/12/2026 — Hidrovía Paraguay-Paraná: la autopista de agua de Sudamérica.
Paleta "barro y soja": café oscuro, caramelo (agua del Paraná), verde/amarillo soja, crema, azul acero de acento.
Apertura: ECUACIÓN VISUAL en 3D (1 convoy = 1.200 camiones: barcazas que caen y camiones que aparecen en la ruta de al lado).
Transición: BARRIDO DE BARCAZA (franja caramelo con proa amarilla y estela que cruza la pantalla).
3D nuevo: tools/3d/models/hidrovia.js (convoy 4×5 + remolcador, ruta con camiones, silos; corte del río con sedimento, barcaza
que se encalla y draga con brazo de succión). 2D: mapa del río que se dibuja con contador de km, dona del 80 %, países sin mar,
Tarija. Música base trap."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text, chip, glow
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build

OUT = HERE
W, H = rk.W, rk.H
CAFE = (0.13, 0.09, 0.06); CAR = (0.93, 0.63, 0.30); SOY = (0.72, 0.88, 0.32); GOLD = (0.98, 0.80, 0.30)
CREAM = (1.0, 0.96, 0.88); STEEL = (0.42, 0.70, 1.0); RED = (1.0, 0.36, 0.30); MUD = (0.62, 0.45, 0.28)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs)
S = tl.starts; D = tl.durs; TOTAL = tl.total
T_STUCK, T_FREE = X["T_STUCK"], X["T_FREE"]
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1585, size=64, box=CAR)
gq.enable_fx(tl, W, H, caps, seed=81, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = 90; a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("hidrovia", TOTAL + 0.1, W, H, P)
IS3D = lambda t: t < S[1] or t >= S[4]

# ---------------------------------------------------------------- fondo 2D: café con ondas de río
def make_bg():
    Hh, Ww = H + 200, W + 200
    yy = np.linspace(0, 1, Hh)[:, None, None]
    top = np.array((0.07, 0.10, 0.15), np.float32); bot = np.array((0.04, 0.06, 0.09), np.float32)  # BGR
    base = np.broadcast_to(top * (1 - yy) + bot * yy, (Hh, Ww, 3)).copy()
    xs = np.arange(Ww)[None]; ys = np.arange(Hh)[:, None]
    g = np.exp(-(((xs - 700) / 650.0) ** 2 + ((ys - 700) / 650.0) ** 2))
    base += g[..., None] * np.array((0.04, 0.12, 0.20), np.float32)
    for i in range(16):
        pts = np.array([[x, 120 * i + 40 + 30 * math.sin(x / 120 + i * 0.7)] for x in range(0, Ww, 16)], np.int32)
        cv2.polylines(base, [pts], False, (0.10, 0.17, 0.26), 2, cv2.LINE_AA)
    out = np.zeros((Hh, Ww, 4), np.uint8); out[..., :3] = np.clip(base * 255, 0, 255); out[..., 3] = 255
    return out
BG = make_bg()
def bg2d(t):
    ox = int(100 + 80 * math.sin(t * 0.18)); oy = int(100 + 60 * math.cos(t * 0.23))
    return np.ascontiguousarray(BG[oy:oy + H, ox:ox + W])

# ---------------------------------------------------------------- helpers
def stext(ctx, s, x, y, size, col, a=1.0, font=None, anchor="c"):
    text(ctx, s, x, y, size, (*col, a), font=font or gq.FONT, anchor=anchor)
def pill(ctx, s, x, y, size, fill, fg=CAFE, a=1.0):
    chip(ctx, s, x, y, size, fill, fg=fg, alpha=a)
def pop_k(t, a, b=None, d=0.35):
    k = eout(prog(t, a, a + d))
    if b is not None: k *= 1 - ease(prog(t, b - 0.25, b))
    return k
def bounce(t, a):
    u = t - a
    if u < 0: return 0.02
    return 1 + 0.25 * math.exp(-u * 7) * math.sin(u * 22) if u > 0.12 else max(0.02, eout(u / 0.12))
def scaled(ctx, x, y, s, fn):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(-x, -y); fn(); ctx.restore()
def slide(ctx, k, dx, fn, dy=0):
    ctx.save(); ctx.translate((1 - k) * dx, (1 - k) * dy); fn(); ctx.restore()
def card(ctx, x, y, w, h, k, col=CAR, fill=CAFE, a=0.88):
    gq.rrect(ctx, x, y, w, h, 34); ctx.set_source_rgba(*fill, a * k); ctx.fill()
    gq.rrect(ctx, x, y + h - 14, w, 14, 7); ctx.set_source_rgba(*col, k); ctx.fill()
def src(ctx, s, k):
    stext(ctx, s, 540, 1450, 28, CREAM, 0.75 * k, font=gq.FONT2)

def barge_wipe(ctx, t, tc):
    """Franja caramelo con proa amarilla que cruza de izquierda a derecha y tapa el corte."""
    u = (t - (tc - 0.28)) / 0.6
    if not (0 <= u <= 1): return
    x = -1500 + ease(u) * 3100      # borde de adelante
    ctx.save(); ctx.rotate(-0.06)
    ctx.new_path(); ctx.move_to(x - 1400, -100); ctx.line_to(x, -100); ctx.line_to(x + 160, 1000); ctx.line_to(x, 2100); ctx.line_to(x - 1400, 2100); ctx.close_path()
    ctx.set_source_rgba(*MUD, 1); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 40, -100); ctx.line_to(x, -100); ctx.line_to(x + 160, 1000); ctx.line_to(x, 2100); ctx.line_to(x - 40, 2100); ctx.line_to(x + 120, 1000); ctx.close_path()
    ctx.set_source_rgba(*GOLD, 1); ctx.fill()
    for i in range(7):
        yy = 100 + i * 290; xx = x - 1450 - (i % 3) * 120
        ctx.new_path(); ctx.move_to(xx, yy); ctx.line_to(xx - 380, yy + 30); ctx.set_source_rgba(1, 0.97, 0.9, 0.8); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()

# ---------------------------------------------------------------- mapa (proyección simple)
WORLD = gq._world()
def rings_of(g): return [np.array(p.exterior.coords) for p in ([g] if g.geom_type == "Polygon" else g.geoms)]
ISOS = ("BRA", "BOL", "PRY", "ARG", "URY", "CHL", "PER")
GEO = {iso: [r for g in WORLD[WORLD.iso_a3 == iso].geometry for r in rings_of(g)] for iso in ISOS}
RIVER = [(-57.68, -16.07), (-57.75, -17.6), (-57.65, -19.0), (-58.17, -20.2), (-57.95, -22.1), (-57.43, -23.4), (-57.63, -25.28),
         (-58.3, -26.86), (-58.6, -27.3), (-59.5, -29.0), (-60.7, -31.6), (-60.64, -32.95), (-60.2, -33.33), (-59.2, -33.9), (-58.42, -33.88)]
CUM = [0.0]
for a, b in zip(RIVER, RIVER[1:]): CUM.append(CUM[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
LTOT = CUM[-1]
LAB = {"BRA": ("BRASIL", -54.0, -18.5), "BOL": ("BOLIVIA", -64.2, -18.0), "PRY": ("PARAGUAY", -58.0, -23.0) , "ARG": ("ARGENTINA", -65.0, -30.5), "URY": ("URUGUAY", -55.6, -31.4)}
FILL = {"BRA": (0.30, 0.42, 0.30), "BOL": (0.46, 0.38, 0.26), "PRY": (0.40, 0.46, 0.28), "ARG": (0.35, 0.40, 0.48), "URY": (0.36, 0.44, 0.40), "CHL": (0.26, 0.26, 0.28), "PER": (0.26, 0.26, 0.28)}
class MapView:
    def __init__(self, lon, lat, s, cy=900): self.lon, self.lat, self.s, self.cy = lon, lat, s, cy
    def p(self, lo, la): return 540 + (lo - self.lon) * self.s * 0.9, self.cy - (la - self.lat) * self.s
def ring_path(ctx, mv, r):
    ctx.new_path()
    for i, (lo, la) in enumerate(r):
        x, y = mv.p(lo, la); (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.close_path()
def draw_map(ctx, mv, k, hi=None, hi_col=GOLD, hi_k=0.0):
    ctx.set_source_rgba(0.06, 0.13, 0.20, 0.92 * k); ctx.rectangle(0, 0, W, H); ctx.fill()
    for iso in ISOS:
        for r in GEO[iso]:
            ring_path(ctx, mv, r); ctx.translate(0, 10); ctx.set_source_rgba(0, 0, 0, 0.35 * k); ctx.fill(); ctx.translate(0, -10)
    for iso in ISOS:
        c = FILL[iso]
        if hi and iso in hi: c = tuple(c[i] * (1 - hi_k) + hi_col[i] * hi_k for i in range(3))
        for r in GEO[iso]:
            ring_path(ctx, mv, r); ctx.set_source_rgba(*c, k); ctx.fill_preserve(); ctx.set_source_rgba(0.85, 0.85, 0.8, 0.5 * k); ctx.set_line_width(2); ctx.stroke()
def river_path(ctx, mv, frac):
    ctx.new_path(); L = frac * LTOT
    x, y = mv.p(*RIVER[0]); ctx.move_to(x, y); end = (x, y)
    for i in range(1, len(RIVER)):
        if CUM[i] <= L:
            x, y = mv.p(*RIVER[i]); ctx.line_to(x, y); end = (x, y)
        else:
            a, b = RIVER[i - 1], RIVER[i]; f = (L - CUM[i - 1]) / (CUM[i] - CUM[i - 1])
            x, y = mv.p(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); ctx.line_to(x, y); end = (x, y); break
    return end
def draw_river(ctx, mv, frac, k, w=14, flow_t=None):
    if frac <= 0: return (0, 0)
    end = river_path(ctx, mv, frac); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(*CAR, 0.35 * k); ctx.set_line_width(w * 2.6); ctx.stroke()
    river_path(ctx, mv, frac); ctx.set_source_rgba(*CAR, k); ctx.set_line_width(w); ctx.stroke()
    if flow_t is not None:  # barquitos (puntos) que bajan por el río
        river_path(ctx, mv, frac); ctx.set_dash([4, 40], -flow_t * 90); ctx.set_source_rgba(*CREAM, 0.9 * k); ctx.set_line_width(w * 0.6); ctx.stroke(); ctx.set_dash([])
    return end

# ---------------------------------------------------------------- 0. gancho (3D): ecuación visual
TA, TB = P["trucks"]
def over_hook(ctx, t):
    k = pop_k(t, 0.15)
    if k > 0:
        ctx.save(); ctx.translate(0, -(1 - k) * 90)
        gq.rrect(ctx, 50, 165, 980, 300, 40); ctx.set_source_rgba(*CAFE, 0.72 * k); ctx.fill()
        ka = pop_k(t, 0.15); kb = pop_k(t, 0.9); kc = pop_k(t, TA)
        scaled(ctx, 265, 270, bounce(t, 0.15), lambda: (stext(ctx, "1", 92, 300, 66, GOLD, ka), stext(ctx, "CONVOY", 300, 300, 66, GOLD, ka)))
        stext(ctx, "=", 495, 300, 84, CREAM, kb)
        n = 1200 * eout(prog(t, TA, TB))
        scaled(ctx, 775, 270, bounce(t, TB) if t > TB else 1, lambda: stext(ctx, gq.fmt(n), 775, 300, 100, SOY, kc))
        stext(ctx, "camiones", 775, 395, 50, CREAM, kc, font=gq.FONT2)
        stext(ctx, "de barcazas", 265, 380, 40, CREAM, ka, font=gq.FONT2)
        ctx.restore()
    x, y, v = SC.anchor(t, "convoy")
    if v: rk.callout(ctx, min(max(x, 80), 1000), min(max(y, 560), 1350), "20 barcazas", pop_k(t, 1.2, 2.9), col=GOLD, side=-1, dx=40, dy=170, size=44)
    x, y, v = SC.anchor(t, "barcaza")
    if v: rk.callout(ctx, min(max(x, 80), 1000), min(max(y, 560), 1350), "1 barcaza ≈ 60 camiones", pop_k(t, 2.8, S[0] + D[0] - 1.2), col=SOY, side=1, dx=40, dy=-200, size=40)
    tr = S[0] + D[0] - 1.3
    kr = pop_k(t, tr)
    if kr > 0: scaled(ctx, 540, 1250, bounce(t, tr), lambda: pill(ctx, "…y va por un RÍO", 540, 1250, 64, CAR, a=kr))
    src(ctx, "Fuente: Bolsa de Comercio de Rosario", pop_k(t, 1.0))

# ---------------------------------------------------------------- 1. mapa del río (2D)
def seg_map(ctx, t):
    a0 = S[1]
    u = ease(prog(t, a0, a0 + 4.5))
    mv = MapView(-59.5 + 1.0 * u, -24.8, 46 + 5 * u, cy=850)
    k = pop_k(t, a0 - 0.1)
    draw_map(ctx, mv, k)
    fr = ease(prog(t, a0 + 0.4, a0 + 3.4))
    ex, ey = draw_river(ctx, mv, fr, k, flow_t=t)
    if 0 < fr < 1:
        glow(ctx, ex, ey, 8, 60, GOLD, 0.9); ctx.new_path(); ctx.arc(ex, ey, 12, 0, 6.2832); ctx.set_source_rgba(*GOLD, 1); ctx.fill()
    # países que se encienden a medida que pasa el río
    order = [("BRA", 0.05), ("BOL", 0.12), ("PRY", 0.35), ("ARG", 0.62), ("URY", 0.95)]
    for i, (iso, f0) in enumerate(order):
        kk = pop_k(t, a0 + 0.4 + f0 * 3.0)
        if kk <= 0: continue
        name, lo, la = LAB[iso]; x, y = mv.p(lo, la)
        scaled(ctx, x, y, bounce(t, a0 + 0.4 + f0 * 3.0), lambda: pill(ctx, name, x, y, 38, [SOY, GOLD, CAR, STEEL, CREAM][i], a=kk))
    # extremos
    kc = pop_k(t, a0 + 0.5)
    x, y = mv.p(*RIVER[0]); stext(ctx, "Cáceres", x + 24, y + 10, 32, CREAM, kc, font=gq.FONT2, anchor="l")
    kp = pop_k(t, a0 + 3.4)
    x, y = mv.p(*RIVER[-1]); stext(ctx, "Nueva Palmira", x - 20, y + 50, 32, CREAM, kp, font=gq.FONT2, anchor="r")
    # flecha al océano
    ko = pop_k(t, a0 + 3.6)
    if ko > 0:
        x1, y1 = mv.p(-57.5, -34.6); L = 130 * eout(prog(t, a0 + 3.6, a0 + 4.3))
        ctx.new_path(); ctx.move_to(x1, y1); ctx.line_to(x1 + L, y1 + L * 0.35); ctx.set_source_rgba(*STEEL, ko); ctx.set_line_width(10); ctx.stroke()
        stext(ctx, "OCÉANO", 935, y1 - 75, 42, STEEL, ko); stext(ctx, "ATLÁNTICO", 935, y1 - 30, 42, STEEL, ko)
    # título + contador de km
    gq.rrect(ctx, 90, 165, 900, 210, 36); ctx.set_source_rgba(*CAFE, 0.85 * k); ctx.fill()
    stext(ctx, "HIDROVÍA PARAGUAY-PARANÁ", 540, 245, 56, GOLD, k)
    km = 3400 * fr
    stext(ctx, f"{gq.fmt(km)} km", 540, 340, 78, CREAM, k)
    src(ctx, "Fuentes: BCR · Los Tiempos (Bolivia)", k)

# ---------------------------------------------------------------- 2. 80 % + países sin mar (2D)
def seg_export(ctx, t):
    a0 = S[2]; tb = a0 + D[2] * 0.46
    if t < tb:
        k = pop_k(t, a0 - 0.05, tb + 0.1)
        gq.rrect(ctx, 120, 170, 840, 160, 36); ctx.set_source_rgba(*CAFE, 0.85 * k); ctx.fill()
        stext(ctx, "LO QUE EXPORTA ARGENTINA", 540, 272, 54, CREAM, k)
        cx, cy, r = 540, 800, 300
        f = 0.8 * eout(prog(t, a0 + 0.3, a0 + 2.0))
        ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.12 * k); ctx.set_line_width(110); ctx.stroke()
        ctx.new_path(); ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * f); ctx.set_source_rgba(*CAR, k); ctx.set_line_width(110); ctx.stroke()
        # barquitos dando vuelta por el anillo
        for i in range(int(f * 20)):
            a = -math.pi / 2 + 2 * math.pi * (i + 0.5) / 25
            ctx.new_path(); ctx.arc(cx + r * math.cos(a), cy + r * math.sin(a), 9, 0, 6.2832); ctx.set_source_rgba(*CREAM, 0.85 * k); ctx.fill()
        scaled(ctx, cx, cy, bounce(t, a0 + 2.0) if t > a0 + 2.0 else 1, lambda: stext(ctx, f"{round(f * 100)} %", cx, cy + 50, 150, GOLD, k))
        stext(ctx, "sale por el río", cx, cy + 120, 44, CREAM, k, font=gq.FONT2)
        kt = pop_k(t, a0 + 2.3)
        if kt > 0: slide(ctx, kt, -600, lambda: pill(ctx, "≈ 60 terminales portuarias", 540, 1250, 50, SOY, a=kt))
        src(ctx, "Fuentes: ANPYN vía ComexLatam · La Nación (Py), jun. 2026", k)
        return
    u = ease(prog(t, tb, tb + 0.8))
    mv = MapView(-61.0, -22.0 - 2 * u, 46 + 6 * u, cy=930)
    k = pop_k(t, tb - 0.05)
    hk = ease(prog(t, tb + 0.3, tb + 1.0))
    draw_map(ctx, mv, k, hi=("PRY", "BOL"), hi_col=GOLD, hi_k=0.55 * hk)
    draw_river(ctx, mv, 1.0, k, flow_t=t)
    for i, (iso, lo, la) in enumerate((("BOL", -64.5, -17.0), ("PRY", -58.2, -23.2))):
        kk = pop_k(t, tb + 0.4 + i * 0.4)
        if kk <= 0: continue
        x, y = mv.p(lo, la)
        stext(ctx, LAB[iso][0], x, y - 20, 50, CREAM, kk)
        ctx.save(); ctx.translate(x, y + 45); ctx.rotate(-0.12); s = 1 + 1.0 * (1 - eout(prog(t, tb + 0.4 + i * 0.4, tb + 0.65 + i * 0.4))); ctx.scale(s, s)
        gq.rrect(ctx, -130, -36, 260, 72, 14); ctx.set_source_rgba(*RED, 0.95 * kk); ctx.fill()
        stext(ctx, "SIN MAR", 0, 18, 46, CREAM, kk); ctx.restore()
    # flecha que baja por el río al océano
    ka = pop_k(t, tb + 1.6)
    if ka > 0:
        x1, y1 = mv.p(-57.5, -34.6); L = 150 * eout(prog(t, tb + 1.6, tb + 2.2))
        ctx.new_path(); ctx.move_to(x1, y1); ctx.line_to(x1 + L, y1 + L * 0.35); ctx.set_source_rgba(*STEEL, ka); ctx.set_line_width(10); ctx.stroke()
        pill(ctx, "su camino al mundo", 600, min(1380, y1 + 100), 46, STEEL, a=ka)
    gq.rrect(ctx, 140, 165, 800, 150, 36); ctx.set_source_rgba(*CAFE, 0.85 * k); ctx.fill()
    stext(ctx, "SIN SALIDA AL MAR", 540, 262, 70, GOLD, k)

# ---------------------------------------------------------------- 3. Tarija (2D)
TARIJA = (-64.73, -21.53)
def seg_tarija(ctx, t):
    a0 = S[3]
    u = ease(prog(t, a0, a0 + 1.6))
    mv = MapView(-60.5 - 3.5 * u, -24.5 + 2.0 * u, 46 + 40 * u, cy=900)
    k = pop_k(t, a0 - 0.05)
    draw_map(ctx, mv, k, hi=("BOL", "PRY", "URY"), hi_col=SOY, hi_k=0.45 * ease(prog(t, a0 + 1.2, a0 + 2.0)))
    draw_river(ctx, mv, 1.0, k, flow_t=t)
    x, y = mv.p(*TARIJA)
    kp = pop_k(t, a0 + 0.8)
    if kp > 0:
        for i in range(3):
            ph = (t * 1.1 + i / 3) % 1
            ctx.new_path(); ctx.arc(x, y, 14 + ph * 80, 0, 6.2832); ctx.set_source_rgba(*GOLD, (1 - ph) * kp); ctx.set_line_width(5); ctx.stroke()
        ctx.new_path(); ctx.arc(x, y, 16, 0, 6.2832); ctx.set_source_rgba(*GOLD, kp); ctx.fill()
        scaled(ctx, x, y - 80, bounce(t, a0 + 0.8), lambda: pill(ctx, "TARIJA", x, y - 80, 52, GOLD, a=kp))
    gq.rrect(ctx, 110, 165, 860, 200, 36); ctx.set_source_rgba(*CAFE, 0.85 * k); ctx.fill()
    stext(ctx, "CUMBRE EN TARIJA", 540, 250, 66, CREAM, k)
    stext(ctx, "lunes 14 de diciembre", 540, 325, 42, GOLD, k, font=gq.FONT2)
    for i, (name, col) in enumerate((("BOLIVIA", GOLD), ("PARAGUAY", SOY), ("URUGUAY", STEEL))):
        kk = pop_k(t, a0 + 1.4 + i * 0.3)
        if kk > 0: slide(ctx, kk, 0, lambda: pill(ctx, name, 220 + i * 320, 1170, 44, col, a=kk), dy=200)
    kc = pop_k(t, a0 + 2.6)
    if kc > 0:
        def f():
            card(ctx, 90, 1230, 900, 150, kc, col=SOY)
            stext(ctx, "Bolivia quiere exportar hierro", 540, 1290, 42, CREAM, kc, font=gq.FONT2)
            stext(ctx, "por el río desde 2027", 540, 1345, 42, GOLD, kc, font=gq.FONT2)
        slide(ctx, kc, 900, f)
    src(ctx, "Fuentes: Los Tiempos · ABC Color, 14/12/2026", k)

# ---------------------------------------------------------------- 4. corte: el río trae arena (3D)
def over_silt(ctx, t):
    a0 = S[4]
    k = pop_k(t, a0 + 0.05)
    gq.rrect(ctx, 100, 165, 880, 200, 36); ctx.set_source_rgba(*CAFE, 0.8 * k); ctx.fill()
    stext(ctx, "EL RÍO TRAE ARENA", 540, 255, 72, GOLD, k)
    stext(ctx, "y el fondo sube", 540, 330, 44, CREAM, k, font=gq.FONT2)
    x, y, v = SC.anchor(t, "fondo")
    if v: rk.callout(ctx, min(max(x, 80), 1000), y, "sedimento", pop_k(t, a0 + 0.8, T_STUCK - 0.2), col=GOLD, side=1, dx=60, dy=170, size=42)
    e = t - T_STUCK
    if e > 0:
        x, y, v = SC.anchor(t, "casco")
        glow(ctx, x, y, 10, 160, RED, 0.8 * max(0, 1 - e / 0.8))
        ks = pop_k(t, T_STUCK)
        ctx.save(); ctx.translate(540, 1200); ctx.rotate(-0.08); s = 1 + 1.2 * (1 - eout(prog(t, T_STUCK, T_STUCK + 0.25))); ctx.scale(s, s)
        gq.rrect(ctx, -380, -85, 760, 170, 28); ctx.set_source_rgba(*RED, 0.95 * ks); ctx.fill()
        gq.rrect(ctx, -362, -67, 724, 134, 20); ctx.set_source_rgba(*CREAM, ks); ctx.set_line_width(6); ctx.stroke()
        stext(ctx, "¡ENCALLADO!", 0, 34, 96, CREAM, ks); ctx.restore()

# ---------------------------------------------------------------- 5. la draga + concesión (3D)
def over_dredge(ctx, t):
    a0 = S[5]; tf = a0 + D[5] * 0.52; tc = a0 + D[5] * 0.76
    k = pop_k(t, a0 + 0.05, tf + 0.1)
    if k > 0:
        gq.rrect(ctx, 80, 165, 920, 300, 36); ctx.set_source_rgba(*CAFE, 0.82 * k); ctx.fill()
        stext(ctx, "DRAGADO Y PEAJE", 540, 245, 64, GOLD, k)
        k25 = pop_k(t, a0 + 1.2)
        scaled(ctx, 540, 320, bounce(t, a0 + 1.2), lambda: stext(ctx, "25 AÑOS", 540, 350, 96, CREAM, k25))
        stext(ctx, "adjudicado en junio de 2026", 540, 425, 38, CREAM, 0.85 * k25, font=gq.FONT2)
        kj = pop_k(t, a0 + 2.6)
        if kj > 0:
            slide(ctx, kj, -900, lambda: pill(ctx, "Jan De Nul · Bélgica", 540, 1180, 46, STEEL, a=kj))
            kj2 = pop_k(t, a0 + 3.0)
            slide(ctx, kj2, 900, lambda: pill(ctx, "Servimagnus · Argentina", 540, 1275, 46, SOY, a=kj2))
    x, y, v = SC.anchor(t, "cabezal")
    if v and 30 < x < 1050: rk.callout(ctx, x, y, "brazo de succión", pop_k(t, a0 + 1.0, tf), col=GOLD, side=1, dx=40, dy=180, size=40)
    # dos posturas
    kf = pop_k(t, tf)
    if kf > 0:
        def f():
            card(ctx, 50, 180, 980, 250, kf, col=SOY)
            stext(ctx, "A FAVOR", 100, 250, 44, SOY, kf, anchor="l")
            stext(ctx, "el peaje baja 13,5 %", 100, 330, 62, CREAM, kf, anchor="l")
            stext(ctx, "US$ 4,30 → 3,80 (por tonelada de registro)", 100, 395, 32, CREAM, 0.85 * kf, font=gq.FONT2, anchor="l")
        slide(ctx, kf, -1000, f)
    kc = pop_k(t, tc)
    if kc > 0:
        def g():
            card(ctx, 50, 450, 980, 220, kc, col=RED)
            stext(ctx, "EN CONTRA", 100, 520, 44, RED, kc, anchor="l")
            stext(ctx, "ceder un río clave", 100, 595, 62, CREAM, kc, anchor="l")
            stext(ctx, "por 25 años a privados", 100, 645, 34, CREAM, 0.85 * kc, font=gq.FONT2, anchor="l")
        slide(ctx, kc, 1000, g)
    src(ctx, "Fuentes: La Nación (Py) 19/6/2026 · ComexLatam · Huella del Sur", k if t < tf else kf)

# ---------------------------------------------------------------- 6. cierre (3D al atardecer)
def over_end(ctx, t):
    a0 = S[6]
    k = pop_k(t, a0 + 0.05)
    gq.rrect(ctx, 60, 360, 960, 330, 40); ctx.set_source_rgba(*CAFE, 0.72 * k); ctx.fill()
    scaled(ctx, 540, 520, bounce(t, a0 + 0.05), lambda: (stext(ctx, "¿QUIÉN DEBERÍA", 540, 495, 100, CREAM, k),
                                                         stext(ctx, "MANEJAR EL RÍO?", 540, 625, 100, GOLD, k)))
    kb = pop_k(t, a0 + 1.6)
    if kb > 0:
        ctx.save(); ctx.translate(540, 860); ctx.scale(kb, kb)
        gq.rrect(ctx, -400, -80, 800, 150, 75); ctx.set_source_rgba(*SOY, 1); ctx.fill()
        ctx.new_path(); ctx.move_to(-200, 60); ctx.line_to(-250, 130); ctx.line_to(-140, 66); ctx.fill()
        stext(ctx, "CONTAME ABAJO, RESPONDO", 0, 14, 48, CAFE)
        ctx.restore()

# ---------------------------------------------------------------- cuadro
TEND = S[6] + D[6] - 1.05
def frame(t):
    arr = SC.frame_bgra(t) if IS3D(t) else bg2d(t)
    e = t - T_STUCK
    if 0 < e < 0.9:  # sacudón al encallar
        a = 14 * math.exp(-e * 4); dx, dy = int(a * math.sin(e * 70)), int(a * math.cos(e * 53))
        arr = np.ascontiguousarray(np.roll(np.roll(arr, dx, 1), dy, 0))
    sf = gq.surface(arr); ctx = cairo.Context(sf)
    if t < S[1]: over_hook(ctx, t)
    elif t < S[2]: seg_map(ctx, t)
    elif t < S[3]: seg_export(ctx, t)
    elif t < S[4]: seg_tarija(ctx, t)
    elif t < S[5]: over_silt(ctx, t)
    elif t < S[6]: over_dredge(ctx, t)
    else: over_end(ctx, t)
    g = cairo.LinearGradient(0, 1420, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.5, 0.06, 0.04, 0.02, 0.55); g.add_color_stop_rgba(1, 0.05, 0.03, 0.02, 0.8)
    ctx.set_source(g); ctx.rectangle(0, 1420, W, H - 1420); ctx.fill()
    rk.watermark(ctx)
    gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    for tc in (S[1], S[2], S[3], S[4], S[5], S[6]): barge_wipe(ctx, t, tc - 0.1)
    rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    rk.run(frame, tl, OUT, "hidrovia", "Hidrovia Paraguay-Parana",
           [("pop", 0.2, 0.2), ("whoosh", 0.9, 0.18), ("riser", TA, 0.16), ("ding", TB, 0.22), ("pop", S[0] + D[0] - 1.3, 0.22),
            ("whoosh", S[1] + 0.4, 0.2), ("pop", S[1] + 1.0, 0.18), ("pop", S[1] + 2.3, 0.18), ("ding", S[1] + 3.4, 0.2),
            ("ding", S[2] + 2.0, 0.22), ("whoosh", S[2] + 2.3, 0.18), ("boom", S[2] + D[2] * 0.46 + 0.4, 0.22), ("boom", S[2] + D[2] * 0.46 + 0.8, 0.2),
            ("pop", S[3] + 0.8, 0.2), ("pop", S[3] + 1.4, 0.18), ("pop", S[3] + 1.7, 0.18), ("pop", S[3] + 2.0, 0.18), ("whoosh", S[3] + 2.6, 0.18),
            ("whoosh", S[4] + 0.3, 0.18), ("boom", T_STUCK, 0.4),
            ("ding", S[5] + 1.2, 0.22), ("whoosh", S[5] + 2.6, 0.18), ("whoosh", S[5] + D[5] * 0.52, 0.2), ("whoosh", S[5] + D[5] * 0.76, 0.2),
            ("pop", S[6] + 0.05, 0.22), ("pop", S[6] + 1.6, 0.25)],
           style="trap", seed=181,
           stills=[0.8, 2.4, 4.4, S[0] + D[0] - 0.4, S[1] + 2.0, S[1] + 4.6, S[2] + 2.6, S[2] + D[2] * 0.8, S[3] + 1.2, S[3] + 3.6,
                   S[4] + 1.6, T_STUCK + 0.5, S[5] + 3.4, S[5] + D[5] * 0.65, S[5] + D[5] * 0.9, S[6] + 2.5])
