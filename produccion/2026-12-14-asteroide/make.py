"""Reel 14/12/2026 — ¿Y si hoy cayera el asteroide de los dinosaurios?
Paleta "magma y ceniza": carbón, lava, amarillo magma, ceniza + turquesa (defensa planetaria).
Apertura: COLD OPEN 3D siguiendo la bola de fuego (datos pegados a la roca) + impacto. Transición: onda de choque.
3D nuevo: tools/3d/models/asteroide.js (Yucatán de juguete + impacto; espacio con Didymos/Dimorphos, DART y Hera).
2D: globo → mapa de Yucatán con el cráter, contador de bombas, especies, órbitas de 2024 YR4 con medidor. Música base cinematic."""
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
CHAR = (0.10, 0.07, 0.08); LAVA = (1.0, 0.45, 0.14); MAG = (1.0, 0.82, 0.30); ASH = (0.80, 0.76, 0.74)
TEAL = (0.25, 0.92, 0.85); CREAM = (1.0, 0.96, 0.90); RED = (1.0, 0.30, 0.25)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs)
S = tl.starts; D = tl.durs; TOTAL = tl.total
T_IMP, T_HIT = X["T_IMP"], X["T_HIT"]
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1585, size=64, box=MAG)
gq.enable_fx(tl, W, H, caps, seed=71, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = 90; a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("asteroide", TOTAL + 0.1, W, H, P)
IS3D = lambda t: t < S[1] or S[2] <= t < S[3] or t >= S[4]

# ---------------------------------------------------------------- fondo 2D: carbón con brasas y curvas de calor
def make_bg():
    Hh, Ww = H + 200, W + 200
    yy = np.linspace(0, 1, Hh)[:, None, None]
    top = np.array((0.07, 0.06, 0.12), np.float32); bot = np.array((0.03, 0.04, 0.10), np.float32)  # BGR
    base = np.broadcast_to(top * (1 - yy) + bot * yy, (Hh, Ww, 3)).copy()
    xs = np.arange(Ww)[None]; ys = np.arange(Hh)[:, None]
    g = np.exp(-(((xs - 600) / 700.0) ** 2 + ((ys - 1500) / 700.0) ** 2))
    base += g[..., None] * np.array((0.02, 0.10, 0.30), np.float32)
    rng = np.random.default_rng(3)
    for _ in range(260):
        x, y = rng.integers(0, Ww), rng.integers(0, Hh); r = rng.uniform(1, 3.2)
        cv2.circle(base, (int(x), int(y)), int(r), (0.25, 0.55, 1.0) if rng.random() < 0.5 else (0.6, 0.6, 0.6), -1)
    for i in range(10):
        pts = np.array([[x, 140 * i + 60 + 40 * math.sin(x / 160 + i)] for x in range(0, Ww, 20)], np.int32)
        cv2.polylines(base, [pts], False, (0.06, 0.10, 0.22), 2, cv2.LINE_AA)
    out = np.zeros((Hh, Ww, 4), np.uint8); out[..., :3] = np.clip(base * 255, 0, 255); out[..., 3] = 255
    return out
BG = make_bg()
def bg2d(t):
    ox = int(100 + 70 * math.sin(t * 0.2)); oy = int(100 + 60 * math.cos(t * 0.27))
    return np.ascontiguousarray(BG[oy:oy + H, ox:ox + W])

# ---------------------------------------------------------------- helpers
def stext(ctx, s, x, y, size, col, a=1.0, font=None, anchor="c"):
    text(ctx, s, x, y, size, (*col, a), font=font or gq.FONT, anchor=anchor)
def pill(ctx, s, x, y, size, fill, fg=CHAR, a=1.0):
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
def slide(ctx, k, dx, fn):
    ctx.save(); ctx.translate((1 - k) * dx, 0); fn(); ctx.restore()
def card(ctx, x, y, w, h, k, col=LAVA, fill=CHAR, a=0.86):
    gq.rrect(ctx, x, y, w, h, 34); ctx.set_source_rgba(*fill, a * k); ctx.fill()
    gq.rrect(ctx, x, y, 14, h, 7); ctx.set_source_rgba(*col, k); ctx.fill()

def shock_wipe(ctx, t, tc):
    u = (t - (tc - 0.22)) / 0.55
    if not (0 <= u <= 1): return
    r = 40 + ease(u) * 1250; th = 420 * (1 - u) + 30
    ctx.new_path(); ctx.arc(540, 960, r, 0, 6.2832)
    ctx.set_source_rgba(*LAVA, 0.95 * (1 - u * 0.6)); ctx.set_line_width(th); ctx.stroke()
    ctx.new_path(); ctx.arc(540, 960, r + th / 2, 0, 6.2832); ctx.set_source_rgba(*MAG, 1 - u); ctx.set_line_width(10); ctx.stroke()
    ctx.new_path(); ctx.arc(540, 960, max(1, r - th / 2), 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - u)); ctx.set_line_width(5); ctx.stroke()

# ---------------------------------------------------------------- 0. gancho (3D)
def over_hook(ctx, t):
    k = pop_k(t, 0.1, T_IMP - 0.1)
    if k > 0:
        ctx.save(); ctx.translate(0, -(1 - k) * 80)
        gq.rrect(ctx, 60, 170, 960, 270, 40); ctx.set_source_rgba(*CHAR, 0.62 * k); ctx.fill()
        stext(ctx, "¿Y SI HOY CAYERA", 540, 270, 84, CREAM, k)
        stext(ctx, "EL ASTEROIDE DE LOS", 540, 352, 70, MAG, k)
        stext(ctx, "DINOSAURIOS?", 540, 428, 70, MAG, k)
        ctx.restore()
    t10 = S[0] + 3.1; tsp = S[0] + 4.6
    x, y, v = SC.anchor(t, "asteroide")
    if v and t < T_IMP - 0.05:
        rk.callout(ctx, min(max(x, 80), 1000), min(max(y, 520), 1300), "10 km de roca", pop_k(t, t10), col=LAVA, side=-1, dx=0, dy=230, size=46)
    # Everest vs roca
    ke = pop_k(t, t10 + 0.3, T_IMP - 0.1)
    if ke > 0:
        def f():
            card(ctx, 560, 850, 460, 480, ke, col=MAG)
            base = 1250; hpx = 22
            ev = 8.8 * eout(prog(t, t10 + 0.4, t10 + 1.1)); ro = 10 * eout(prog(t, t10 + 0.6, t10 + 1.3))
            ctx.new_path(); ctx.move_to(590, base); ctx.line_to(670, base - ev * hpx); ctx.line_to(750, base); ctx.close_path(); ctx.set_source_rgba(*ASH, ke); ctx.fill()
            ctx.new_path(); ctx.move_to(650, base - ev * hpx + 40); ctx.line_to(670, base - ev * hpx); ctx.line_to(690, base - ev * hpx + 40); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, ke); ctx.fill()
            ctx.new_path(); ctx.arc(890, base - ro * hpx / 2, ro * hpx / 2, 0, 6.2832); ctx.set_source_rgba(*LAVA, ke); ctx.fill()
            stext(ctx, "Everest", 670, 1300, 34, CREAM, ke, font=gq.FONT2); stext(ctx, "8,8 km", 670, base - ev * hpx - 18, 36, CREAM, ke, font=gq.FONT2)
            stext(ctx, "asteroide", 890, 1300, 34, MAG, ke, font=gq.FONT2); stext(ctx, "10 km", 890, base - ro * hpx - 18, 40, MAG, ke)
            stext(ctx, "más alto que el Everest", 795, 915, 36, CREAM, ke, font=gq.FONT2)
        slide(ctx, ke, 450, f)
    ks = pop_k(t, tsp, T_IMP - 0.05)
    if ks > 0:
        v = 20 * eout(prog(t, tsp, tsp + 1.0))
        def g():
            card(ctx, 70, 1120, 470, 300, ks, col=LAVA)
            # arco de velocímetro
            cx, cy, r = 305, 1330, 150
            ctx.new_path(); ctx.arc(cx, cy, r, math.pi, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.18 * ks); ctx.set_line_width(22); ctx.stroke()
            ctx.new_path(); ctx.arc(cx, cy, r, math.pi, math.pi * (1 + v / 20)); ctx.set_source_rgba(*LAVA, ks); ctx.set_line_width(22); ctx.stroke()
            stext(ctx, f"{v:.0f} km/s", cx, cy - 20, 72, MAG, ks)
            stext(ctx, "≈ 72.000 km/h", cx, cy + 50, 38, CREAM, ks, font=gq.FONT2)
        slide(ctx, ks, -500, g)
    # impacto: destello a pantalla completa (único) que deja ver la explosión
    e = t - T_IMP
    if 0 <= e < 0.9:
        a = 1 - e / 0.9
        ctx.set_source_rgba(1, 0.97, 0.88, a ** 1.5); ctx.paint()
    if 0.08 <= e < 0.45:
        stext(ctx, "¡BOOM!", 540, 600, 170, LAVA, 1 - prog(e, 0.3, 0.45))

# ---------------------------------------------------------------- 1. Yucatán (2D)
GL = gq.Globe(380, lat0=18, light=(-0.4, 0.5, 0.77), borders=0.35)
GL.add_overlay(gq.country_mask(isos=["MEX"]), (0.25, 0.55, 1.0), 0.55)
WORLD = gq._world()
def rings_of(g): return [np.array(p.exterior.coords) for p in ([g] if g.geom_type == "Polygon" else g.geoms)]
NEAR = [r for iso in ("MEX", "GTM", "BLZ", "CUB", "HND", "USA", "SLV") for g in WORLD[WORLD.iso_a3 == iso].geometry for r in rings_of(g)]
CRX, CRY = -89.5, 21.3; CR_DEG = 0.83  # radio ≈ 92 km
class MapView:
    def __init__(self, lon, lat, s): self.lon, self.lat, self.s = lon, lat, s
    def p(self, lo, la): return 540 + (lo - self.lon) * self.s * math.cos(math.radians(21)), 900 - (la - self.lat) * self.s
def ring_path(ctx, mv, r):
    ctx.new_path()
    for i, (lo, la) in enumerate(r):
        x, y = mv.p(lo, la); (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.close_path()

def seg_yucatan(ctx, t):
    a0 = S[1]; tm = a0 + 1.9
    if t < tm:
        k = pop_k(t, a0 - 0.1, tm + 0.1)
        lonc = -40 - 49 * ease(prog(t, a0, tm - 0.3))
        sc = 0.9 + 0.5 * ease(prog(t, tm - 0.8, tm))
        glow(ctx, 540, 900, 300, 520, (0.3, 0.6, 1.0), 0.25 * k)
        gq.paint_globe(ctx, GL, 540, 900, lonc, scale=sc, alpha=k)
        dx, dy, z = GL.project(CRX, CRY, lonc)
        if z > 0:
            px, py = 540 + dx * sc, 900 + dy * sc
            for i in range(3):
                ph = (t * 1.2 + i / 3) % 1
                ctx.new_path(); ctx.arc(px, py, 12 + ph * 70, 0, 6.2832); ctx.set_source_rgba(*LAVA, (1 - ph) * k); ctx.set_line_width(5); ctx.stroke()
            ctx.new_path(); ctx.arc(px, py, 12, 0, 6.2832); ctx.set_source_rgba(*MAG, k); ctx.fill()
        stext(ctx, "MÉXICO", 540, 290, 96, CREAM, pop_k(t, a0))
        return
    # mapa de la península
    u = ease(prog(t, tm, tm + 0.6))
    mv = MapView(-89.2, 20.2, 70 + 60 * u)
    k = pop_k(t, tm - 0.05)
    ctx.set_source_rgba(0.04, 0.18, 0.32, 0.9 * k); ctx.rectangle(0, 0, W, H); ctx.fill()
    for r in NEAR:
        ring_path(ctx, mv, r); ctx.translate(0, 12); ctx.set_source_rgba(0, 0, 0, 0.35 * k); ctx.fill(); ctx.translate(0, -12)
    for r in NEAR:
        ring_path(ctx, mv, r); ctx.set_source_rgba(0.42, 0.70, 0.38, k); ctx.fill_preserve(); ctx.set_source_rgba(0.2, 0.4, 0.2, k); ctx.set_line_width(3); ctx.stroke()
    cx, cy = mv.p(CRX, CRY); rr = CR_DEG * mv.s
    tc = tm + 0.5
    for i, (f, col) in enumerate(((1.0, LAVA), (0.72, MAG), (0.45, LAVA))):
        pr = ease(prog(t, tc + i * 0.25, tc + 0.9 + i * 0.25))
        if pr > 0:
            ctx.new_path(); ctx.arc(cx, cy, rr * f, -math.pi / 2, -math.pi / 2 + pr * 2 * math.pi); ctx.set_source_rgba(*col, k); ctx.set_line_width(12 - 3 * i); ctx.stroke()
    pr = eout(prog(t, tc + 1.2, tc + 2.0))
    if pr > 0:
        ctx.new_path(); ctx.arc(cx, cy, rr, 0, 6.2832); ctx.set_source_rgba(*LAVA, 0.22 * pr); ctx.fill()
        y = cy + rr + 70
        ctx.new_path(); ctx.move_to(cx - rr * pr, y); ctx.line_to(cx + rr * pr, y); ctx.set_source_rgba(1, 1, 1, pr); ctx.set_line_width(6); ctx.stroke()
        for sgn in (-1, 1):
            ctx.new_path(); ctx.move_to(cx + sgn * rr * pr, y - 22); ctx.line_to(cx + sgn * rr * pr, y + 22); ctx.stroke()
        scaled(ctx, cx, y + 70, bounce(t, tc + 2.0), lambda: pill(ctx, "más de 180 km", cx, y + 70, 54, MAG, a=pr))
    pill(ctx, "Chicxulub", cx - 120, cy - rr - 60, 44, CREAM, a=pop_k(t, tc + 0.4))
    gq.rrect(ctx, 140, 180, 800, 150, 34); ctx.set_source_rgba(*CHAR, 0.82 * k); ctx.fill()
    stext(ctx, "YUCATÁN, MÉXICO", 540, 280, 84, MAG, k)
    stext(ctx, "Golfo de México", 300, mv.p(-91, 23.2)[1], 34, CREAM, 0.7 * k, font=gq.FONT2)
    stext(ctx, "Fuente: National Geographic", 540, 1450, 28, CREAM, 0.75 * k, font=gq.FONT2)

# ---------------------------------------------------------------- 2. explosión (3D + capas)
def over_blast(ctx, t):
    a0 = S[2]; td = a0 + D[2] * 0.42; t70 = a0 + D[2] * 0.72
    k = pop_k(t, a0 + 0.05, td + 0.1)
    if k > 0:
        v = 4.5e9 * eout(prog(t, a0 + 0.1, a0 + 1.8))
        gq.rrect(ctx, 50, 170, 980, 330, 40); ctx.set_source_rgba(*CHAR, 0.78 * k); ctx.fill()
        scaled(ctx, 540, 280, bounce(t, a0 + 1.8) if t > a0 + 1.8 else 1, lambda: stext(ctx, gq.fmt(v), 540, 300, 118, LAVA, k))
        stext(ctx, "bombas de Hiroshima", 540, 375, 52, CREAM, k, font=gq.FONT2)
        # grilla de puntitos (cada uno = muchas bombas) que se llena
        n = int(60 * eout(prog(t, a0 + 0.1, a0 + 1.8)))
        for i in range(n):
            x = 150 + (i % 30) * 27; y = 430 + (i // 30) * 30
            ctx.new_path(); ctx.arc(x, y, 9, 0, 6.2832); ctx.set_source_rgba(*MAG, 0.9 * k); ctx.fill()
    kd = pop_k(t, td, t70 + 0.05)
    if kd > 0:
        def f():
            card(ctx, 160, 200, 760, 230, kd, col=ASH)
            dim = ease(prog(t, td, td + 1.4))
            cx, cy = 300, 315
            glow(ctx, cx, cy, 30, 110, MAG, 0.6 * (1 - dim) * kd)
            ctx.new_path(); ctx.arc(cx, cy, 46, 0, 6.2832); ctx.set_source_rgba(MAG[0] * (1 - dim) + 0.3 * dim, MAG[1] * (1 - dim) + 0.3 * dim, MAG[2] * (1 - dim) + 0.3 * dim, kd); ctx.fill()
            for i in range(8):
                a = i * math.pi / 4 + t * 0.5; r0, r1 = 62, 62 + 26 * (1 - dim)
                ctx.new_path(); ctx.move_to(cx + r0 * math.cos(a), cy + r0 * math.sin(a)); ctx.line_to(cx + r1 * math.cos(a), cy + r1 * math.sin(a)); ctx.set_source_rgba(*MAG, (1 - dim) * kd); ctx.set_line_width(8); ctx.stroke()
            stext(ctx, "MESES", 620, 305, 80, CREAM, kd, anchor="c")
            stext(ctx, "de cielo oscuro", 620, 370, 46, ASH, kd, font=gq.FONT2)
        slide(ctx, kd, -700, f)
    k7 = pop_k(t, t70)
    if k7 > 0:
        gq.rrect(ctx, 60, 180, 960, 300, 40); ctx.set_source_rgba(*CHAR, 0.82 * k7); ctx.fill()
        scaled(ctx, 540, 290, bounce(t, t70), lambda: stext(ctx, "70 %", 540, 320, 150, RED, k7))
        stext(ctx, "de las especies, extinguidas", 540, 420, 50, CREAM, k7, font=gq.FONT2)
        for i in range(10):
            x = 125 + i * 92; y = 1330
            gone = i < 7 and t > t70 + 0.3 + i * 0.12
            col = (0.35, 0.33, 0.33) if gone else TEAL
            ctx.new_path(); ctx.arc(x, y, 36, 0, 6.2832); ctx.set_source_rgba(*col, k7); ctx.fill()
            # figurita: cabeza + cuerpo
            ctx.new_path(); ctx.arc(x, y - 10, 10, 0, 6.2832); ctx.set_source_rgba(*CHAR, k7); ctx.fill()
            ctx.new_path(); ctx.arc(x, y + 22, 18, math.pi, 2 * math.pi); ctx.fill()
            if gone:
                ctx.set_source_rgba(*RED, k7); ctx.set_line_width(7)
                ctx.new_path(); ctx.move_to(x - 26, y - 26); ctx.line_to(x + 26, y + 26); ctx.move_to(x + 26, y - 26); ctx.line_to(x - 26, y + 26); ctx.stroke()
    stext(ctx, "Fuente: NSF", 540, 1450, 28, CREAM, 0.75 * pop_k(t, a0), font=gq.FONT2)

# ---------------------------------------------------------------- 3. hoy: 2024 YR4 (2D)
def seg_yr4(ctx, t):
    a0 = S[3]; tdesc = a0 + D[3] * 0.80
    k = pop_k(t, a0 - 0.05)
    gq.rrect(ctx, 200, 175, 680, 150, 34); ctx.set_source_rgba(*CHAR, 0.8 * k); ctx.fill()
    stext(ctx, "¿Y HOY?", 540, 278, 100, CREAM, k)
    # órbitas
    cx, cy = 470, 760
    glow(ctx, cx, cy, 20, 120, MAG, 0.8 * k)
    ctx.new_path(); ctx.arc(cx, cy, 34, 0, 6.2832); ctx.set_source_rgba(*MAG, k); ctx.fill()
    stext(ctx, "Sol", cx, cy + 75, 32, MAG, k, font=gq.FONT2)
    pe = eout(prog(t, a0 + 0.1, a0 + 0.9)); re_ = 230
    ctx.new_path(); ctx.arc(cx, cy, re_, 0, 2 * math.pi * pe); ctx.set_source_rgba(0.4, 0.7, 1.0, 0.8 * k); ctx.set_line_width(5); ctx.stroke()
    # órbita del asteroide: elipse que toca la de la Tierra
    pa = eout(prog(t, a0 + 0.5, a0 + 1.5))
    ctx.save(); ctx.translate(cx + 110, cy); ctx.scale(1.0, 0.62)
    ctx.new_path(); ctx.arc(0, 0, 340, math.pi, math.pi + 2 * math.pi * pa); ctx.restore()
    ctx.set_source_rgba(*LAVA, 0.9 * k); ctx.set_line_width(5); ctx.set_dash([18, 12]); ctx.stroke(); ctx.set_dash([])
    # Tierra y roca que se acercan al cruce
    ang_e = -0.9 + 0.35 * prog(t, a0, a0 + 5)
    ex, ey = cx + re_ * math.cos(math.pi + ang_e * -1 - 0.0), cy + re_ * math.sin(math.pi - ang_e)
    ex, ey = cx - re_, cy
    ctx.new_path(); ctx.arc(ex, ey, 26, 0, 6.2832); ctx.set_source_rgba(0.3, 0.6, 1.0, k); ctx.fill()
    stext(ctx, "Tierra", ex - 60, ey + 60, 34, (0.6, 0.8, 1.0), k, font=gq.FONT2)
    th = math.pi + 0.55 * (1 - ease(prog(t, a0 + 1.0, a0 + 4.5))) + 0.06
    axx, ayy = cx + 110 + 340 * math.cos(th), cy + 0.62 * 340 * math.sin(th)
    if pa > 0.5:
        ctx.new_path(); ctx.arc(axx, ayy, 15, 0, 6.2832); ctx.set_source_rgba(*LAVA, k); ctx.fill()
        pill(ctx, "2024 YR4", axx - 20, ayy - 75, 40, LAVA, a=pop_k(t, a0 + 1.2))
    pill(ctx, "¿choque en 2032?", ex + 60, ey + 125, 36, CREAM, a=pop_k(t, a0 + 1.6))
    # medidor de probabilidad
    tg = a0 + D[3] * 0.45
    kg = pop_k(t, tg - 0.6)
    if kg > 0:
        def f():
            card(ctx, 90, 1090, 900, 250, kg, col=LAVA)
            v = 3.1 * eout(prog(t, tg - 0.4, tg + 0.7))
            if t > tdesc: v = 3.1 * (1 - ease(prog(t, tdesc, tdesc + 0.6)))
            stext(ctx, "chance de chocar", 145, 1160, 40, ASH, kg, font=gq.FONT2, anchor="l")
            stext(ctx, f"{v:.1f} %".replace(".", ","), 940, 1175, 78, LAVA if t < tdesc else TEAL, kg, anchor="r")
            gq.rrect(ctx, 145, 1215, 790, 40, 20); ctx.set_source_rgba(1, 1, 1, 0.15 * kg); ctx.fill()
            gq.rrect(ctx, 145, 1215, max(40, 790 * v / 5), 40, 20); ctx.set_source_rgba(*(LAVA if t < tdesc else TEAL), kg); ctx.fill()
            stext(ctx, "máximo: febrero de 2025 (NASA)", 145, 1305, 30, ASH, kg, font=gq.FONT2, anchor="l")
        slide(ctx, kg, 900, f)
    pill(ctx, "60 m ≈ edificio de 20 pisos", 540, 455, 40, MAG, a=pop_k(t, a0 + 1.9, tdesc))
    pill(ctx, "la detectó un telescopio en Chile", 540, 1000, 36, CREAM, a=pop_k(t, a0 + 2.6, tdesc))
    ks = pop_k(t, tdesc)
    if ks > 0:
        ctx.save(); ctx.translate(540, 700); ctx.rotate(-0.1); s = 1 + 1.2 * (1 - eout(prog(t, tdesc, tdesc + 0.25))); ctx.scale(s, s)
        gq.rrect(ctx, -400, -95, 800, 190, 30); ctx.set_source_rgba(*TEAL, 0.95 * ks); ctx.fill()
        gq.rrect(ctx, -380, -77, 760, 154, 22); ctx.set_source_rgba(*CHAR, ks); ctx.set_line_width(7); ctx.stroke()
        stext(ctx, "DESCARTADO", 0, 38, 110, CHAR, ks)
        ctx.restore()
    stext(ctx, "Fuentes: NASA, ESA", 540, 1450, 28, CREAM, 0.75 * k, font=gq.FONT2)

# ---------------------------------------------------------------- 4. DART (3D espacio)
def over_dart(ctx, t):
    a0 = S[4]
    k = pop_k(t, a0 + 0.05)
    gq.rrect(ctx, 110, 175, 860, 200, 36); ctx.set_source_rgba(*CHAR, 0.7 * k); ctx.fill()
    stext(ctx, "YA SABEMOS DESVIARLOS", 540, 265, 70, TEAL, k)
    stext(ctx, "misión DART · NASA · 2022", 540, 335, 42, CREAM, k, font=gq.FONT2)
    x, y, v = SC.anchor(t, "didymos")
    if v and t < T_HIT + 0.3: rk.callout(ctx, x, y, "Didymos (730 m)", pop_k(t, a0 + 0.6, T_HIT + 0.3), col=ASH, side=-1, dx=80, dy=90, size=38)
    x, y, v = SC.anchor(t, "dimorphos")
    if v and t < T_HIT: rk.callout(ctx, x, y, "Dimorphos (150 m)", pop_k(t, T_HIT - 1.8, T_HIT), col=MAG, side=1, dx=30, dy=200, size=38)
    x, y, v = SC.anchor(t, "dart")
    if v and t < T_HIT - 0.1 and 30 < x < 1050 and 420 < y < 1400: rk.callout(ctx, x, y, "nave DART", pop_k(t, T_HIT - 1.6, T_HIT - 0.1), col=TEAL, side=1, dx=60, dy=160, size=40)
    e = t - T_HIT
    if 0 <= e < 0.7:
        x, y, v = SC.anchor(t, "dimorphos")
        glow(ctx, x, y, 20, 380, MAG, 0.9 * (1 - e / 0.7))
    ko = pop_k(t, T_HIT + 0.9)
    if ko > 0:
        def f():
            card(ctx, 90, 1130, 900, 250, ko, col=TEAL)
            stext(ctx, "una vuelta:", 150, 1200, 40, ASH, ko, font=gq.FONT2, anchor="l")
            stext(ctx, "11 h 55 min", 150, 1290, 64, RED, ko, anchor="l")
            stext(ctx, "→", 560, 1290, 64, CREAM, ko)
            stext(ctx, "11 h 23 min", 940, 1290, 64, TEAL, ko, anchor="r")
        slide(ctx, ko, -900, f)
        tb = T_HIT + 1.5
        kb = pop_k(t, tb)
        if kb > 0: scaled(ctx, 540, 520, bounce(t, tb), lambda: pill(ctx, "−32 minutos", 540, 520, 80, TEAL, a=kb))
    stext(ctx, "Fuente: NASA", 540, 1450, 28, CREAM, 0.75 * k, font=gq.FONT2)

# ---------------------------------------------------------------- 5. Hera (3D) + polaroids
_photo = {}
def photo(ts):
    if ts not in _photo:
        arr = SC.frame_bgra(ts); x, y, v = SC.anchor(ts, "dimorphos")
        x, y = int(min(max(x, 260), W - 260)), int(min(max(y, 260), H - 260))
        crop = np.ascontiguousarray(arr[y - 230:y + 230, x - 230:x + 230]).copy()
        _photo[ts] = crop
    return _photo[ts]
def over_hera(ctx, t):
    a0 = S[5]
    k = pop_k(t, a0 + 0.05)
    gq.rrect(ctx, 110, 175, 860, 200, 36); ctx.set_source_rgba(*CHAR, 0.7 * k); ctx.fill()
    stext(ctx, "SONDA HERA · ESA", 540, 265, 74, MAG, k)
    stext(ctx, "llegó en octubre de 2026", 540, 335, 42, CREAM, k, font=gq.FONT2)
    x, y, v = SC.anchor(t, "hera")
    if v: rk.callout(ctx, min(max(x, 60), 1020), y, "Hera", pop_k(t, a0 + 0.8, P["shots"][0]), col=MAG, side=-1, dx=40, dy=-170, size=40)
    for i, ts in enumerate(P["shots"]):
        q = t - ts
        if q < 0: continue
        if q < 0.25:
            ctx.set_source_rgba(1, 1, 1, 0.35 * (1 - q / 0.25)); ctx.paint()
        u = eout(prog(t, ts + 0.1, ts + 0.7))
        tx, ty, rot = [(250, 1180, -0.12), (540, 1215, 0.05), (830, 1180, 0.13)][i]
        px, py = 540 + (tx - 540) * u, 900 + (ty - 900) * u; s = 1.1 - 0.62 * u
        img = photo(ts); sf2 = gq.surface(img)
        ctx.save(); ctx.translate(px, py); ctx.rotate(rot * u); ctx.scale(s, s)
        ctx.rectangle(-250, -250, 500, 580); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        ctx.set_source_surface(sf2, -230, -230); ctx.paint()
        text(ctx, "cráter de DART", 0, 300, 46, (*CHAR, 1), font=gq.FONT2, shadow=False)
        ctx.restore()
    stext(ctx, "Fuente: ESA", 540, 1450, 28, CREAM, 0.75 * k, font=gq.FONT2)

# ---------------------------------------------------------------- 6. cierre
def over_end(ctx, t):
    a0 = S[6]
    ctx.set_source_rgba(0.06, 0.04, 0.08, 0.35); ctx.paint()
    k = pop_k(t, a0 + 0.05)
    gq.rrect(ctx, 60, 470, 960, 330, 40); ctx.set_source_rgba(*CHAR, 0.7 * k); ctx.fill()
    scaled(ctx, 540, 620, bounce(t, a0 + 0.05), lambda: (stext(ctx, "¿TE PREOCUPAN", 540, 600, 110, CREAM, k),
                                                         stext(ctx, "LOS ASTEROIDES?", 540, 735, 110, MAG, k)))
    kb = pop_k(t, a0 + 1.6)
    if kb > 0:
        ctx.save(); ctx.translate(540, 1000); ctx.scale(kb, kb)
        gq.rrect(ctx, -380, -80, 760, 150, 75); ctx.set_source_rgba(*TEAL, 1); ctx.fill()
        ctx.new_path(); ctx.move_to(-200, 60); ctx.line_to(-250, 130); ctx.line_to(-140, 66); ctx.fill()
        stext(ctx, "TE LEO EN LOS COMENTARIOS", 0, 14, 46, CHAR)
        ctx.restore()

# ---------------------------------------------------------------- cuadro
TEND = S[6] + D[6] - 1.05
def frame(t):
    arr = SC.frame_bgra(t) if IS3D(t) else bg2d(t)
    e = t - T_IMP
    if 0 < e < 1.4:  # temblor del impacto
        a = 18 * math.exp(-e * 3); dx, dy = int(a * math.sin(e * 70)), int(a * math.cos(e * 53))
        arr = np.ascontiguousarray(np.roll(np.roll(arr, dx, 1), dy, 0))
    sf = gq.surface(arr); ctx = cairo.Context(sf)
    if t < S[1]: over_hook(ctx, t)
    elif t < S[2]: seg_yucatan(ctx, t)
    elif t < S[3]: over_blast(ctx, t)
    elif t < S[4]: seg_yr4(ctx, t)
    elif t < S[5]: over_dart(ctx, t)
    elif t < S[6]: over_hera(ctx, t)
    else: over_end(ctx, t)
    g = cairo.LinearGradient(0, 1420, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.5, 0.05, 0.03, 0.04, 0.55); g.add_color_stop_rgba(1, 0.04, 0.02, 0.03, 0.8)
    ctx.set_source(g); ctx.rectangle(0, 1420, W, H - 1420); ctx.fill()
    rk.watermark(ctx)
    gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    for tc in (S[1], S[2], S[3], S[4], S[5], S[6]): shock_wipe(ctx, t, tc - 0.1)
    rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    rk.run(frame, tl, OUT, "asteroide", "Y si hoy cayera el asteroide de los dinosaurios",
           [("riser", 0.4, 0.18), ("pop", S[0] + 3.1, 0.2), ("whoosh", S[0] + 3.4, 0.2), ("whoosh", S[0] + 4.6, 0.2), ("boom", T_IMP, 0.42),
            ("pop", S[1] + 0.3, 0.2), ("ding", S[1] + 2.4, 0.2), ("pop", S[1] + 4.3, 0.22),
            ("boom", S[2] + 0.1, 0.25), ("ding", S[2] + 1.8, 0.2), ("whoosh", S[2] + D[2] * 0.42, 0.2), ("boom", S[2] + D[2] * 0.72, 0.28),
            ("pop", S[3] + 1.2, 0.2), ("pop", S[3] + 1.9, 0.2), ("ding", S[3] + D[3] * 0.45 + 0.7, 0.2), ("boom", S[3] + D[3] * 0.80, 0.25),
            ("whoosh", T_HIT - 1.2, 0.22), ("boom", T_HIT, 0.35), ("ding", T_HIT + 1.5, 0.22),
            ("pop", P["shots"][0], 0.22), ("pop", P["shots"][1], 0.22), ("pop", P["shots"][2], 0.22), ("pop", S[6] + 1.6, 0.25)],
           style="cinematic", seed=171,
           stills=[1.5, S[0] + 3.6, S[0] + 5.5, T_IMP + 0.3, S[1] + 1.0, S[1] + 4.6, S[2] + 1.6, S[2] + D[2] * 0.55, S[2] + D[2] * 0.9,
                   S[3] + 2.4, S[3] + D[3] * 0.7, S[3] + D[3] * 0.9, S[4] + 2.0, T_HIT + 2.2, P["shots"][2] + 0.6, S[6] + 2.5])
