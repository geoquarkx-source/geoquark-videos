"""Reel 17/12/2026 — El barco que tensó a Argentina y Chile (Danstar, Malvinas, Estrecho de Magallanes). Ver shotlist.md."""
import sys, math, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text, glow
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (0.035, 0.13, 0.18); SNOW = (0.96, 0.98, 0.97); BUOY = (1.0, 0.50, 0.13); CHL = (0.93, 0.27, 0.22); ARG = (0.50, 0.78, 0.98); AQUA = (0.45, 0.88, 0.86); GREEN = (0.30, 0.90, 0.55); SAND = (0.98, 0.86, 0.62)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
LAND, CARGO, TMAP, TCH = X["LAND"], X["CARGO"], X["TMAP"], X["TCH"]
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1585, size=64, box=BUOY)
gq.enable_fx(tl, W, H, caps, seed=171, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (120, 100, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("danstar", TOTAL + 0.1, W, H, P)
IS3D = lambda t: t < TMAP or S[3] - 0.1 <= t < S[4] or t >= S[5] - 0.1

# ------------------------------------------------ helpers
def st(ctx, s, x, y, size, col, a=1.0, font=None, anchor="c"): text(ctx, s, x, y, size, (*col, a), font=font or gq.FONT, anchor=anchor)
def popk(t, a, b=None, d=0.35):
    k = eout(prog(t, a, a + d))
    if b is not None: k *= 1 - ease(prog(t, b - 0.25, b))
    return k
def bounce(t, a):
    u = t - a
    if u <= 0: return 0.02
    return 1 + 0.25 * math.exp(-u * 7) * math.sin(u * 22) if u > 0.12 else max(0.02, eout(u / 0.12))
def scaled(ctx, x, y, s, fn): ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(-x, -y); fn(); ctx.restore()
def shift(ctx, k, dx, fn, dy=0): ctx.save(); ctx.translate((1 - k) * dx, (1 - k) * dy); fn(); ctx.restore()
def plate(ctx, x, y, w, h, k, col=BUOY, a=0.86):
    """chapa de barco: esquinas cortadas en diagonal y franja de color arriba"""
    c = 34; ctx.new_path(); ctx.move_to(x + c, y); ctx.line_to(x + w, y); ctx.line_to(x + w, y + h - c); ctx.line_to(x + w - c, y + h); ctx.line_to(x, y + h); ctx.line_to(x, y + c); ctx.close_path()
    ctx.set_source_rgba(*INK, a * k); ctx.fill_preserve(); ctx.save(); ctx.clip(); ctx.rectangle(x, y, w, 12); ctx.set_source_rgba(*col, k); ctx.fill(); ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK, a=1.0):
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); w = ctx.text_extents(s)[4] + size * 1.1; h = size * 1.5
    ctx.new_path(); c = size * 0.32; ctx.move_to(x - w / 2 + c, y - h / 2); ctx.line_to(x + w / 2, y - h / 2); ctx.line_to(x + w / 2 - c, y + h / 2); ctx.line_to(x - w / 2, y + h / 2); ctx.close_path(); ctx.set_source_rgba(*fill, a); ctx.fill()
    text(ctx, s, x, y + size * 0.36, size, (*fg, a), shadow=False)
def stamp(ctx, s, x, y, size, col, t, a0, rot=-0.08, b=None):
    k = popk(t, a0, b, 0.12)
    if k <= 0: return
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); w = ctx.text_extents(s)[4] + size * 0.9; h = size * 1.55
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); sc = 1 + 1.6 * (1 - eout(prog(t, a0, a0 + 0.22))); ctx.scale(sc, sc)
    gq.rrect(ctx, -w / 2, -h / 2, w, h, 18); ctx.set_source_rgba(*SNOW, 0.96 * k); ctx.fill()
    gq.rrect(ctx, -w / 2 + 9, -h / 2 + 9, w - 18, h - 18, 12); ctx.set_source_rgba(*col, k); ctx.set_line_width(7); ctx.stroke()
    text(ctx, s, 0, size * 0.36, size, (*col, k), shadow=False); ctx.restore()
def src(ctx, s, k):
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); w = ctx.text_extents(s)[4] + 40
    gq.rrect(ctx, 540 - w / 2, 1418, w, 44, 22); ctx.set_source_rgba(*INK, 0.62 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, SNOW, 0.9 * k, font=gq.FONT2)
def flagbox(ctx, iso, x, y, w, k, t=0):
    h = w * 2 / 3; ctx.save(); ctx.translate(x - w / 2, y - h / 2); gq.rrect(ctx, 0, 0, w, h, 8); ctx.clip()
    def r(c, *q): ctx.rectangle(*q); ctx.set_source_rgba(*c, k); ctx.fill()
    if iso == "AR":
        r((0.455, 0.675, 0.875), 0, 0, w, h); r((1, 1, 1), 0, h / 3, w, h / 3); ctx.arc(w / 2, h / 2, h * 0.1, 0, 7); ctx.set_source_rgba(0.96, 0.7, 0.06, k); ctx.fill()
    else:
        r((1, 1, 1), 0, 0, w, h); r((0.84, 0.17, 0.12), 0, h / 2, w, h / 2); r((0, 0.22, 0.65), 0, 0, h / 2, h / 2); ctx.new_path()
        for i in range(10):
            q = h * (0.06 if i % 2 else 0.155); a = -math.pi / 2 + i * math.pi / 5; ctx.line_to(h / 4 + q * math.cos(a), h / 4 + q * math.sin(a))
        ctx.set_source_rgba(1, 1, 1, k); ctx.fill()
    ctx.restore()
def waving(ctx, iso, x, y, w, t):
    n = 20; h = w * 2 / 3
    for i in range(n):
        x0 = x - w / 2 + i * w / n; dy = 9 * math.sin(i * 0.42 - t * 5) * (0.25 + i / n); ctx.save(); ctx.rectangle(x0, y - h, w / n + 0.8, 2 * h); ctx.clip(); flagbox(ctx, iso, x, y + dy, w, 1)
        ctx.rectangle(x0, y - h / 2 + dy, w / n + 0.8, h); ctx.set_source_rgba(0, 0, 0, 0.10 + 0.10 * math.sin(i * 0.42 - t * 5 + 1.2)); ctx.fill(); ctx.restore()
def wave_wipe(ctx, t, tc):
    """ola diagonal de espuma que barre de abajo-izquierda a arriba-derecha"""
    u = (t - (tc - 0.3)) / 0.64
    if not 0 <= u <= 1: return
    y0 = 2500 - ease(u) * 4700
    ctx.save(); ctx.translate(540, 0); ctx.rotate(-0.22)
    for off, col in ((0, SNOW), (70, BUOY), (190, AQUA), (300, INK)):
        ctx.new_path(); ctx.move_to(-1100, y0 + off)
        for i in range(45): x = -1100 + i * 50; ctx.line_to(x, y0 + off + 46 * math.sin(i * 0.9 + t * 14 + off))
        for i in range(45): x = 1100 - i * 50; ctx.line_to(x, y0 + 2050 - off * 0.8 + 46 * math.sin(i * 0.8 + t * 11))
        ctx.close_path(); ctx.set_source_rgba(*col, 1); ctx.fill()
    ctx.restore()

# ------------------------------------------------ mapa real (Natural Earth 1:10m)
GEO = json.load(open(os.path.join(HERE, "cono_sur.json")))
BOX = {n: [(min(p[0] for p in r), max(p[0] for p in r), min(p[1] for p in r), max(p[1] for p in r)) for r in rs] for n, rs in GEO.items()}
class MV:
    def __init__(s, lon, lat, sc, cy=880): s.lon, s.lat, s.sc, s.cy = lon, lat, sc, cy
    def p(s, lo, la): return 540 + (lo - s.lon) * s.sc * 0.61, s.cy - (la - s.lat) * s.sc
def rings(ctx, mv, name, dy=0):
    ctx.new_path()
    for r, b in zip(GEO[name], BOX[name]):
        x0, y1 = mv.p(b[0], b[2]); x1, y0 = mv.p(b[1], b[3])
        if x1 < -80 or x0 > W + 80 or y1 < -80 or y0 > H + 80: continue
        ctx.new_sub_path()
        for q in r: x, y = mv.p(*q); ctx.line_to(x, y + dy)
        ctx.close_path()
STRAIT = [(-70.90, -53.16), (-70.72, -53.02), (-70.62, -52.85), (-70.35, -52.72), (-69.95, -52.66), (-69.70, -52.54), (-69.53, -52.47), (-69.2, -52.42), (-68.85, -52.46), (-68.52, -52.53)]
ROUTE = STRAIT + [(-68.0, -52.50), (-66.5, -52.25), (-64.0, -51.95), (-61.8, -51.0), (-59.6, -50.95), (-57.75, -51.25), (-57.55, -51.62), (-57.82, -51.69)]
def smooth(pts, n=14):
    P_ = [pts[0]] + pts + [pts[-1]]; o = []
    for i in range(1, len(P_) - 2):
        a, b, c, d = [np.array(P_[j]) for j in (i - 1, i, i + 1, i + 2)]
        for k in range(n): u = k / n; o.append(tuple(0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)))
    return o + [pts[-1]]
RT = smooth(ROUTE); CUM = np.concatenate([[0], np.cumsum([math.hypot((b[0] - a[0]) * 0.61, b[1] - a[1]) for a, b in zip(RT, RT[1:])])]); CUM /= CUM[-1]
def rpos(f): return float(np.interp(f, CUM, [p[0] for p in RT])), float(np.interp(f, CUM, [p[1] for p in RT]))
F_MOUTH = float(CUM[min(range(len(RT)), key=lambda i: math.hypot(RT[i][0] + 68.52, RT[i][1] + 52.53))])
def draw_route(ctx, mv, f, k, w=9):
    if f <= 0: return
    def path():
        ctx.new_path()
        for q, c in zip(RT, CUM):
            if c > f: break
            ctx.line_to(*mv.p(*q))
        ctx.line_to(*mv.p(*rpos(f)))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    path(); ctx.set_source_rgba(*BUOY, 0.35 * k); ctx.set_line_width(w * 2.8); ctx.stroke()
    path(); ctx.set_source_rgba(*BUOY, k); ctx.set_line_width(w); ctx.stroke()
def boat(ctx, x, y, s, t, flip=1):
    """barquito de perfil (mismos colores que el 3D)"""
    ctx.save(); ctx.translate(x, y + 4 * math.sin(t * 5)); ctx.scale(s * flip, s); ctx.rotate(0.05 * math.sin(t * 4))
    def poly(c, *q): ctx.new_path(); [ctx.line_to(*p) for p in q]; ctx.close_path(); ctx.set_source_rgba(*c, 1); ctx.fill()
    ctx.new_path(); ctx.arc(0, -6, 62, 0, 7); ctx.set_source_rgba(*INK, 0.22); ctx.fill()
    poly((0.72, 0.22, 0.17), (-46, 8), (44, 8), (38, 18), (-42, 18)); poly(SNOW, (-48, 4), (48, 4), (44, 9), (-46, 9)); poly((0.16, 0.40, 0.55), (-48, -8), (54, -12), (46, 6), (-47, 6))
    poly(SNOW, (-46, -32), (-24, -32), (-24, -8), (-46, -8)); poly((0.1, 0.22, 0.3), (-43, -28), (-25, -28), (-25, -22), (-43, -22)); poly(BUOY, (-42, -42), (-33, -42), (-33, -32), (-42, -32))
    for i, c in enumerate((BUOY, (0.2, 0.65, 0.72), (0.95, 0.76, 0.2), CHL)): poly(c, (-20 + i * 14, -18), (-7 + i * 14, -18), (-7 + i * 14, -9), (-20 + i * 14, -9))
    ctx.restore()
def sea_bg(ctx, mv, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.05, 0.24, 0.31); g.add_color_stop_rgb(1, 0.04, 0.15, 0.21); ctx.set_source(g); ctx.paint()
    ctx.set_line_width(3)
    for j in range(26):
        for i in range(9):
            x = (i * 137 + (j % 2) * 68 + t * 16 - mv.lon * 60) % 1240 - 80; y = j * 76 + 6 * math.sin(t * 2 + i + j)
            ctx.new_path(); ctx.move_to(x, y); ctx.curve_to(x + 12, y - 10, x + 22, y - 10, x + 32, y); ctx.set_source_rgba(0.6, 0.9, 0.9, 0.11); ctx.stroke()
def view(t):
    """cámara: cono sur -> ruta completa -> boca del estrecho"""
    k1 = ease(prog(t, TMAP, TMAP + 1.1)); k2 = ease(prog(t, S[2] + 0.5, S[2] + 2.2)); k3 = ease(prog(t, S[2] + D[2] * 0.52, S[2] + D[2] * 0.52 + 1.3))
    A = np.array([-66.5, -49.5, math.log(70)]); B = np.array([-64.1, -52.1, math.log(100)]); Cc = np.array([-69.75, -52.85, math.log(390)]); Dd = np.array([-68.45, -52.55, math.log(560)])
    v = A + (B - A) * k1; v = v + (Cc - v) * k2; v = v + (Dd - v) * k3
    return MV(v[0], v[1], math.exp(v[2]) * (1 + 0.02 * math.sin(t * 0.7)))
TR = [TMAP + 0.35, S[2] + 0.1]; T2 = [S[2] + 1.6, S[2] + D[2] * 0.6, S[2] + D[2] * 0.97]
def seg_map(ctx, t):
    mv = view(t); sea_bg(ctx, mv, t); z2 = ease(prog(t, S[2] + 0.5, S[2] + 2.0)); tch = S[2] + D[2] * 0.2; tar = S[2] + D[2] * 0.66
    # agua del estrecho (Chile): corredor alrededor de la ruta, tapado después por la tierra
    kc = popk(t, tch, d=0.7)
    if kc > 0:
        ctx.save(); ctx.new_path(); [ctx.line_to(*mv.p(*q)) for q in ((-75, -51), (-69.0, -51.5), (-68.62, -52.28), (-68.43, -52.40), (-68.61, -52.66), (-68.61, -55), (-75, -55))]; ctx.close_path(); ctx.clip()
        ctx.new_path(); [ctx.line_to(*mv.p(*q)) for q in [(-70.95, -53.55)] + STRAIT + [(-68.2, -52.53)]]; ctx.set_line_width(0.75 * mv.sc * kc); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(*CHL, 0.80 + 0.12 * math.sin(t * 5)); ctx.stroke()
        ctx.new_path(); [ctx.line_to(*mv.p(*q)) for q in ((-70.95, -53.5), (-71.05, -53.85), (-71.5, -53.86), (-72.1, -53.68), (-72.8, -53.42), (-73.6, -53.1), (-74.6, -52.75))]; ctx.set_line_width(0.22 * mv.sc * kc); ctx.stroke(); ctx.restore()
    ka = popk(t, tar, d=0.5)
    if ka > 0: rings(ctx, mv, "MAR"); ctx.set_source_rgba(*ARG, (0.50 + 0.12 * math.sin(t * 6)) * ka); ctx.fill_preserve(); ctx.set_dash([16, 12], t * 30); ctx.set_source_rgba(*SNOW, 0.8 * ka); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])
    for n in ("Argentina", "Chile", "Falkland Is."): rings(ctx, mv, n, 11); ctx.set_source_rgba(0, 0, 0, 0.30); ctx.fill()
    for n, c in (("Argentina", (0.36, 0.48, 0.56)), ("Chile", (0.44, 0.34, 0.36)), ("Falkland Is.", (0.83, 0.75, 0.55))):
        rings(ctx, mv, n); ctx.set_source_rgba(*c, 1); ctx.fill_preserve(); ctx.set_source_rgba(*SNOW, 0.55); ctx.set_line_width(2.2); ctx.stroke()
    # boca: línea del tratado de 1984
    kl = eout(prog(t, tar - 0.9, tar - 0.3))
    if kl > 0:
        a, b = mv.p(-68.43, -52.40), mv.p(-68.61, -52.66); ctx.new_path(); ctx.move_to(*a); ctx.line_to(a[0] + (b[0] - a[0]) * kl, a[1] + (b[1] - a[1]) * kl); ctx.set_source_rgba(*SAND, 1); ctx.set_line_width(9); ctx.stroke()
    # ruta: primero completa, después el barco vuelve a salir de Punta Arenas
    f1 = ease(prog(t, *TR)); back = t > S[2] + 0.5
    if not back: f = f1
    else: f = F_MOUTH * 0.82 * ease(prog(t, T2[0] - 0.3, T2[1])) + (F_MOUTH * 0.36) * ease(prog(t, T2[1], T2[2]))
    draw_route(ctx, mv, 1.0 if back else f1, 0.45 if back else 1.0)
    if back: draw_route(ctx, mv, f, 1.0, 11)
    k0 = popk(t, TMAP + 0.1)
    x, y = mv.p(-70.91, -53.16); ctx.new_path(); ctx.arc(x, y, 13, 0, 7); ctx.set_source_rgba(*SNOW, k0); ctx.fill()
    if x > 40: st(ctx, "Punta Arenas", max(150, min(x, 900)), y + 58, 38, SNOW, k0)
    if x < 40: pass
    x, y = mv.p(-57.85, -51.69)
    if x < W + 200:
        kk = popk(t, TR[1] - 0.5, S[2] + 0.75); ctx.new_path(); ctx.arc(x, y, 13, 0, 7); ctx.set_source_rgba(*SNOW, kk); ctx.fill()
        lx, ly = mv.p(-59.5, -51.75)
        scaled(ctx, 870, ly + 130, bounce(t, TMAP + 0.6), lambda: (st(ctx, "ISLAS MALVINAS", 850, ly + 132, 44, SAND, popk(t, TMAP + 0.6, S[2] + 0.8)), st(ctx, "(Falkland)", 850, ly + 174, 32, SNOW, popk(t, TMAP + 0.6, S[2] + 0.8), font=gq.FONT2)))
        kn = popk(t, TMAP + 1.2, S[2] + 0.8)
        st(ctx, "las administra R. Unido", 830, ly + 222, 30, SNOW, kn, font=gq.FONT2); st(ctx, "y las reclama Argentina", 830, ly + 258, 30, SNOW, kn, font=gq.FONT2)
    kw = popk(t, TMAP + 0.2, S[2] + 1.0)
    if kw > 0:
        x, y = mv.p(-69.2, -49.6); st(ctx, "ARGENTINA", x, y, 46, ARG, kw); x, y = mv.p(-72.9, -50.9); ctx.save(); ctx.translate(max(x, 70), y); ctx.rotate(-math.pi / 2); st(ctx, "CHILE", 0, 0, 44, (1, 0.75, 0.7), kw); ctx.restore()
    bx, by = mv.p(*rpos(f)); boat(ctx, bx, by - 18, 1.15 if not back else 1.0 + 0.5 * z2, t)
    # ---- rótulos del acercamiento
    if z2 > 0.5:
        x, y = mv.p(-69.9, -53.2); st(ctx, "CHILE", min(max(x, 160), 900), y, 60, (1, 0.80, 0.76), popk(t, S[2] + 1.6))
        x, y = mv.p(-69.5, -51.97); st(ctx, "ARGENTINA", min(max(x, 260), 800), y, 60, ARG, popk(t, S[2] + 1.6))
        kx = popk(t, tar + 0.2); x, y = mv.p(-68.28, -53.45); st(ctx, "ARGENTINA", min(x, 860), y, 44, ARG, kx)
    # ---- panel superior
    k = popk(t, TMAP + 0.05, S[2] + 0.35)
    if k > 0:
        shift(ctx, k, 0, lambda: (plate(ctx, 130, 190, 820, 200, k), st(ctx, f"{round(900 * f1)} km", 540, 305, 104, SNOW, k), st(ctx, "unos 2 días y medio de viaje", 540, 362, 38, SAND, k, font=gq.FONT2)), -220)
    k = popk(t, tch, tar - 0.1)
    if k > 0: shift(ctx, k, -900, lambda: (plate(ctx, 70, 190, 940, 200, k, CHL), flagbox(ctx, "CL", 170, 296, 130, k), st(ctx, "ESTRECHO DE MAGALLANES", 620, 285, 50, SNOW, k), st(ctx, "soberanía de Chile · tratado de 1881", 620, 348, 37, (1, 0.8, 0.76), k, font=gq.FONT2)))
    k = popk(t, tar)
    if k > 0: shift(ctx, k, 900, lambda: (plate(ctx, 70, 190, 940, 200, k, ARG), flagbox(ctx, "AR", 170, 296, 130, k), st(ctx, "AGUAS ARGENTINAS", 620, 285, 64, SNOW, k), st(ctx, "del otro lado de esta línea", 620, 348, 40, SAND, k, font=gq.FONT2)))
    src(ctx, "Fuentes: The Clinic · tratados 1881 y 1984 · mapa esquemático", popk(t, TMAP + 0.3))

# ------------------------------------------------ 0. gancho
def over_hook(ctx, t):
    k = popk(t, 0.05, 2.75)
    if k > 0:
        n = round(50 * eout(prog(t, 0.1, 1.3)))
        def f(): plate(ctx, 90, 190, 900, 300, k); st(ctx, str(n), 330, 430, 250, BUOY, k); st(ctx, "AÑOS", 720, 345, 120, SNOW, k); st(ctx, "un carguero de 1976", 720, 425, 42, SAND, k, font=gq.FONT2)
        shift(ctx, 1 - (1 - k) * 0.5, -600, f)
    k = popk(t, 2.65)
    if k > 0:
        def g():
            plate(ctx, 60, 190, 960, 250, k); j = 9 * math.sin(t * 34) * math.exp(-max(0, t - 2.9) * 2.2)
            flagbox(ctx, "AR", 215 + j, 305, 200, k); flagbox(ctx, "CL", 865 - j, 305, 200, k); st(ctx, "TENSIÓN", 540, 325, 92, BUOY, k)
            ctx.new_path(); [ctx.line_to(330 + i * 42, 375 + (13 if i % 2 else -13) * (1 + 0.5 * math.sin(t * 20 + i))) for i in range(11)]; ctx.set_source_rgba(*SNOW, k); ctx.set_line_width(7); ctx.stroke()
        shift(ctx, k, 0, g, -260)
    stamp(ctx, "¡TODAVÍA NI SALIÓ!", 540, 1250, 78, CHL, t, S[0] + D[0] - 1.15, -0.06)
    src(ctx, "Recreación 3D · Fuente: The Clinic, 2/11/2026", popk(t, 0.6))
# ------------------------------------------------ 1. cancha y carga
def ruler(ctx, a, b, y, k, col, s, size=50, up=True):
    x0, x1 = a, a + (b - a) * k; ctx.set_source_rgba(*col, 1); ctx.set_line_width(8)
    ctx.new_path(); ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke()
    for x in (x0, x1): ctx.new_path(); ctx.move_to(x, y - 20); ctx.line_to(x, y + 20); ctx.stroke()
    if k > 0.6: tag(ctx, s, (a + b) / 2, y + (-58 if up else 0), size, col)
def over_pitch(ctx, t):
    tc = CARGO[0] - 0.1
    k = popk(t, LAND - 0.1, tc + 0.1)
    if k > 0:
        shift(ctx, k, 0, lambda: (plate(ctx, 120, 190, 840, 210, k), st(ctx, "DANSTAR", 540, 310, 110, SNOW, k), st(ctx, "más corto que una cancha", 540, 368, 42, SAND, k, font=gq.FONT2)), -260)
        a, b = SC.anchor(t, "bPopa"), SC.anchor(t, "bProa"); k1 = eout(prog(t, LAND + 0.8, LAND + 1.3))
        if k1 > 0: ruler(ctx, a[0], b[0], min(a[1], b[1]) - 250, k1 * k, BUOY, "72 m")
        a, b = SC.anchor(t, "canchaL"), SC.anchor(t, "canchaR"); k2 = eout(prog(t, LAND + 1.5, LAND + 2.0))
        if k2 > 0: ruler(ctx, max(40, a[0]), min(1040, b[0]), max(a[1], b[1]) + 70, k2 * k, GREEN, "cancha: 105 m", up=False)
    k = popk(t, tc)
    if k > 0:
        shift(ctx, k, 900, lambda: (plate(ctx, 120, 190, 840, 210, k), st(ctx, f"{gq.fmt(1389 * eout(prog(t, tc, tc + 1.2)))} t", 540, 315, 116, SNOW, k), st(ctx, "es lo máximo que puede cargar", 540, 370, 40, SAND, k, font=gq.FONT2)))
        for i, (s, c) in enumerate((("COMIDA", GREEN), ("MATERIALES", BUOY))):
            a0 = tc + 0.25 + i * 0.6
            if t > a0: scaled(ctx, 300 + i * 440, 1260, bounce(t, a0), lambda: tag(ctx, s, 300 + i * 440, 1260, 60, c))
    src(ctx, "Fuentes: The Clinic · Zona Zero · La Opinión Austral", popk(t, LAND))
# ------------------------------------------------ 3. las dos posturas
def over_gate(ctx, t):
    a0 = S[3]
    k = popk(t, a0 + 0.1, TCH)
    if k > 0: shift(ctx, k, 900, lambda: (plate(ctx, 60, 190, 960, 270, k, ARG), flagbox(ctx, "AR", 180, 320, 170, k), st(ctx, "ARGENTINA", 300, 275, 50, ARG, k, anchor="l"), st(ctx, "HAY QUE PEDIR PERMISO", 300, 352, 52, SNOW, k, anchor="l"), st(ctx, "Decreto 256 de 2010: autorización previa", 300, 415, 33, SAND, k, font=gq.FONT2, anchor="l")))
    k = popk(t, TCH + 0.05)
    if k > 0: shift(ctx, k, -900, lambda: (plate(ctx, 60, 190, 960, 270, k, CHL), flagbox(ctx, "CL", 180, 320, 170, k), st(ctx, "CHILE", 300, 275, 50, (1, 0.6, 0.55), k, anchor="l"), st(ctx, "NAVEGACIÓN LIBRE", 300, 354, 68, SNOW, k, anchor="l"), st(ctx, "Tratados de 1881 y 1984", 300, 415, 38, SAND, k, font=gq.FONT2, anchor="l")))
    src(ctx, "Fuentes: MercoPress 13/12/2026 · Ámbito · texto del tratado de 1984", popk(t, a0 + 0.2))
# ------------------------------------------------ 4. el giro: documento
def seg_doc(ctx, t):
    a0 = S[4]; mv = MV(-64 + 0.3 * (t - a0), -52, 112); sea_bg(ctx, mv, t)
    for r_, a_ in ((760, .10), (560, .12), (380, .14)): ctx.new_path(); ctx.arc(540, 820, r_ + 24 * math.sin(t * 2 + r_), 0, 7); ctx.set_source_rgba(*AQUA, a_); ctx.fill()
    k = popk(t, a0 + 0.02); st(ctx, "EL GIRO", 540, 270, 118, BUOY, k); tpol = a0 + D[4] * 0.74; top = a0 + D[4] * 0.90
    # hoja que entra girando
    u = eout(prog(t, a0 + 0.1, a0 + 0.7)); ctx.save(); ctx.translate(540, 830 + (1 - u) * 1300); ctx.rotate(-0.025 + 0.35 * (1 - u) + 0.012 * math.sin(t * 1.4)); z = 1 + 0.035 * ease(prog(t, a0, S[5])); ctx.scale(z, z)
    gq.rrect(ctx, -425, -455, 870, 950, 14); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill(); gq.rrect(ctx, -435, -475, 870, 950, 14); ctx.set_source_rgba(0.97, 0.95, 0.89, 1); ctx.fill()
    def dk(s, x, y, sz, c=INK, font=None, a=1): text(ctx, s, x, y, sz, (*c, a), font=font or gq.FONT, shadow=False)
    waving(ctx, "CL", -255, -345, 240, t); waving(ctx, "AR", 255, -345, 240, t)
    ka = eout(prog(t, a0 + 1.3, a0 + 2.2)); ctx.new_path(); ctx.move_to(-110, -345); ctx.line_to(-110 + 200 * ka, -345); ctx.set_source_rgba(*BUOY, 1); ctx.set_line_width(16); ctx.stroke()
    if ka > 0.2: x = -110 + 210 * ka; ctx.new_path(); ctx.move_to(x + 14, -345); ctx.line_to(x - 26, -375); ctx.line_to(x - 26, -315); ctx.close_path(); ctx.fill()
    dk("Chile apoya el reclamo argentino", 0, -205, 45); dk("de soberanía sobre Malvinas", 0, -150, 45)
    # línea de tiempo 1992 -> 2026
    f = ease(prog(t, a0 + 2.6, a0 + D[4] * 0.56)); yr = 1992 + 34 * f
    ctx.new_path(); ctx.move_to(-350, 60); ctx.line_to(350, 60); ctx.set_source_rgba(*INK, 0.22); ctx.set_line_width(14); ctx.stroke(); ctx.new_path(); ctx.move_to(-350, 60); ctx.line_to(-350 + 700 * f, 60); ctx.set_source_rgba(*BUOY, 1); ctx.stroke()
    for q in (1992, 2000, 2010, 2020, 2026): x = -350 + 700 * (q - 1992) / 34; ctx.new_path(); ctx.arc(x, 60, 13, 0, 7); ctx.set_source_rgba(*(BUOY if yr >= q else (0.6, 0.64, 0.66)), 1); ctx.fill(); (dk(str(q), x, 118, 34, font=gq.FONT2) if q != 2020 else None)
    ctx.save(); ctx.translate(0, 0); bx = -350 + 700 * f; dk(f"{int(yr)}", min(max(bx, -300), 300), 14, 70, BUOY); ctx.restore()
    kq = popk(t, a0 + 0.9)   # casilleros vacíos que esperan el sello
    for yq, sq, tq in ((300, "¿EN LO POLÍTICO?", tpol), (410, "¿EN LO OPERATIVO?", top)):
        al = kq * (1 - prog(t, tq - 0.1, tq + 0.1)) * (0.5 + 0.2 * math.sin(t * 5))
        if al > 0.01: gq.rrect(ctx, -330, yq - 44, 660, 88, 16); ctx.set_dash([18, 12], t * 40); ctx.set_source_rgba(*INK, al); ctx.set_line_width(5); ctx.stroke(); ctx.set_dash([]); dk(sq, 0, yq + 16, 44, a=al)
    ky = popk(t, a0 + D[4] * 0.5)
    if ky > 0: scaled(ctx, 0, 190, bounce(t, a0 + D[4] * 0.5), lambda: dk("más de 30 años", 0, 205, 72, a=ky))
    ctx.restore()
    stamp(ctx, "POLÍTICO: SÍ", 430, 1140, 72, (0.10, 0.55, 0.35), t, tpol, -0.10); stamp(ctx, "OPERATIVO: NO", 640, 1275, 72, (0.82, 0.17, 0.12), t, top, 0.05)
    src(ctx, "Fuente: canciller de Chile, 15/12/2026 (El Mostrador)", popk(t, a0 + 0.5))
# ------------------------------------------------ 5. dique y calendario
def over_dock(ctx, t):
    a0 = S[5]; tx = a0 + D[5] * 0.36; tf = a0 + D[5] * 0.74; k = popk(t, a0 + 0.1)
    x, y, w, h = 300, 190, 480, 430; fl = prog(t, tf, tf + 0.45); ctx.save(); ctx.translate(540, y + h / 2 + (1 - k) * -500); ctx.rotate(-0.03 + 0.02 * math.sin(t * 1.7)); sy = abs(math.cos(math.pi * ease(fl))); ctx.scale(1, max(0.03, sy)); ctx.translate(-540, -y - h / 2)
    gq.rrect(ctx, x + 8, y + 14, w, h, 26); ctx.set_source_rgba(0, 0, 0, 0.3 * k); ctx.fill(); gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*SNOW, k); ctx.fill(); ctx.save(); gq.rrect(ctx, x, y, w, h, 26); ctx.clip(); ctx.rectangle(x, y, w, 110); ctx.set_source_rgba(*(CHL if fl < 0.5 else BUOY), k); ctx.fill(); ctx.restore()
    if fl < 0.5:
        st(ctx, "DICIEMBRE", 540, y + 76, 58, SNOW, k); text(ctx, "17", 540, y + 350, 260, (*INK, k), shadow=False); kx = eout(prog(t, tx, tx + 0.3)); ctx.set_source_rgba(*CHL, 0.95); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        if kx > 0: ctx.new_path(); ctx.move_to(355, y + 395); ctx.line_to(355 + 370 * kx, y + 395 - 250 * kx); ctx.stroke()
    else: text(ctx, "2027", 540, y + 76, 62, (*INK, 1), shadow=False); text(ctx, "ENERO", 540, y + 265, 122, (*INK, 1), shadow=False); text(ctx, "primeros días (previsto)", 540, y + 350, 36, (*INK, 0.85), font=gq.FONT2, shadow=False)
    ctx.restore()
    ax, ay, v = SC.anchor(t, "soldadura"); ks = popk(t, tx + 0.5)
    if v and ks > 0: rk.callout(ctx, min(max(ax, 80), 1000), min(ay, 1100), "mantención en Punta Arenas", ks, col=BUOY, side=-1, dx=20, dy=230, size=42)
    src(ctx, "Fuente: gobernador de Magallanes (MercoPress, 16/12/2026)", k)
# ------------------------------------------------ 6. cierre
def over_end(ctx, t):
    a0 = S[6]; k = popk(t, a0 + 0.02); tsi = a0 + D[6] * 0.22; tno = tsi + 0.28
    shift(ctx, k, 0, lambda: (plate(ctx, 70, 200, 940, 260, k), st(ctx, "¿TIENE QUE", 540, 305, 92, SNOW, k), st(ctx, "PEDIR PERMISO?", 540, 415, 98, BUOY, k)), -300)
    for x, s, c, q in ((300, "SÍ", GREEN, tsi), (780, "NO", CHL, tno)):
        if t > q:
            pul = 1 + 0.04 * math.sin((t - q) * 6)
            def f(): gq.rrect(ctx, x - 190, 1135, 380, 190, 44); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill(); gq.rrect(ctx, x - 190, 1120, 380, 190, 44); ctx.set_source_rgba(*c, 1); ctx.fill(); text(ctx, s, x, 1262, 130, (*INK, 1) if s == "SÍ" else (*SNOW, 1), shadow=False)
            scaled(ctx, x, 1215, bounce(t, q) * pul, f)
    kb = popk(t, a0 + D[6] * 0.42)
    if kb > 0: scaled(ctx, 540, 1385, bounce(t, a0 + D[6] * 0.42), lambda: tag(ctx, "TE LEO EN LOS COMENTARIOS", 540, 1385, 50, SNOW))

TEND = S[6] + D[6] - 1.05
CUTS = [S[1], TMAP, S[3], S[4], S[5], S[6]]
BOOMS = [(LAND + 0.55, 18), (S[0] + D[0] - 1.1, 9), (S[4] + D[4] * 0.75, 9), (S[4] + D[4] * 0.91, 11)]
def frame(t):
    arr = SC.frame_bgra(t) if IS3D(t) else np.full((H, W, 4), 255, np.uint8)
    sf = gq.surface(arr); ctx = cairo.Context(sf)
    if t < S[1] - 0.05: over_hook(ctx, t)
    elif t < TMAP: over_pitch(ctx, t)
    elif t < S[3] - 0.1: seg_map(ctx, t)
    elif t < S[4]: over_gate(ctx, t)
    elif t < S[5] - 0.1: seg_doc(ctx, t)
    elif t < S[6] - 0.05: over_dock(ctx, t)
    else: over_end(ctx, t)
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *INK, 0); g.add_color_stop_rgba(0.35, *INK, 0.45); g.add_color_stop_rgba(1, *INK, 0.8); ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill()
    gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    for tc in CUTS: wave_wipe(ctx, t, tc - 0.05)
    rk.fade(ctx, t, TOTAL) if t > 1 else None
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.6: a = amp * math.exp(-e * 6); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    return arr

if __name__ == "__main__":
    rk.run(frame, tl, OUT, "danstar", "Danstar",
           [("riser", 0.0, 0.10), ("ding", 1.3, 0.2), ("boom", 2.65, 0.25), ("boom", S[0] + D[0] - 1.1, 0.4), ("boom", LAND + 0.55, 0.5), ("pop", LAND + 1.0, 0.2), ("pop", LAND + 1.7, 0.2)]
           + [("pop", CARGO[0] + 0.15 + i * 0.22, 0.2) for i in range(6)] + [("whoosh", S[2] + 0.5, 0.22), ("pop", S[2] + D[2] * 0.2, 0.2), ("ding", S[2] + D[2] * 0.66, 0.22),
            ("boom", S[3] + 0.75, 0.35), ("ding", TCH + 0.6, 0.22), ("whoosh", S[4] + 0.15, 0.2), ("riser", S[4] + D[4] * 0.56 - 1.6, 0.12), ("ding", S[4] + D[4] * 0.5, 0.2), ("boom", S[4] + D[4] * 0.75, 0.4), ("boom", S[4] + D[4] * 0.91, 0.4),
            ("whoosh", S[5] + D[5] * 0.36, 0.22), ("whoosh", S[5] + D[5] * 0.74, 0.25), ("pop", S[6] + D[6] * 0.22, 0.28), ("pop", S[6] + D[6] * 0.22 + 0.28, 0.28), ("ding", S[6] + D[6] * 0.42, 0.18)],
           style="cinematic", seed=201,
           stills=[0.5, 2.0, 3.6, S[0] + D[0] - 0.3, LAND + 0.5, LAND + 2.4, CARGO[0] + 1.2, TMAP + 1.0, S[2] + 0.3, S[2] + 2.4, S[2] + D[2] * 0.6, S[2] + D[2] * 0.93,
                   S[3] + 2.0, TCH + 1.6, S[4] + 1.6, S[4] + D[4] * 0.6, S[4] + D[4] * 0.97, S[5] + 1.0, S[5] + D[5] * 0.5, S[5] + D[5] * 0.95, S[6] + 1.0, S[6] + 3.2, TEND - 0.2, TEND + 1.5])
