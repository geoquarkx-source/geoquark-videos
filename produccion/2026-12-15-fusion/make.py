"""Reel 15/12/2026 — El sol artificial de China: 5 horas y media de plasma (fusión nuclear).
Paleta "plasma y cobre": berenjena/violeta de laboratorio, magenta plasma, cobre, cian helio, amarillo casco.
Apertura: VUELO POR DENTRO de la rosquilla (cámara subjetiva 3D) con reloj digital que corre hasta 05:30:35.
Transición: IRIS DE IMANES (anillo azul y cobre que se cierra y se abre).
3D nuevo: tools/3d/models/tokamak.js. 2D: globo a Shanghái con barras de récord, columnas 10/15/150 millones, mapa-carrera 2027.
Música base synthwave."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text, chip, glow
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (0.10, 0.05, 0.17); MAG = (1.0, 0.32, 0.64); COP = (1.0, 0.60, 0.28); CY = (0.42, 0.93, 1.0); YEL = (1.0, 0.83, 0.28); IV = (1.0, 0.97, 0.99); BLU = (0.30, 0.48, 0.92)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs)
S, D, TOTAL = tl.starts, tl.durs, tl.total
T_MAP, TR0 = X["T_MAP"], X["TR0"]
T_BAR = S[4] + D[4] * 0.40
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1585, size=64, box=YEL)
gq.enable_fx(tl, W, H, caps, seed=91, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = 90; a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("tokamak", TOTAL + 0.1, W, H, P)
IS3D = lambda t: t < T_MAP or S[1] <= t < T_BAR or t >= S[6]

def make_bg():
    Hh, Ww = H + 200, W + 200
    yy = np.linspace(0, 1, Hh)[:, None, None]
    base = np.array((0.36, 0.13, 0.20), np.float32) * (1 - yy) + np.array((0.20, 0.05, 0.12), np.float32) * yy
    base = np.broadcast_to(base, (Hh, Ww, 3)).copy()
    ys, xs = np.mgrid[0:Hh, 0:Ww].astype(np.float32)
    base += np.exp(-(((xs - 640) / 520) ** 2 + ((ys - 900) / 620) ** 2))[..., None] * np.array((0.30, 0.08, 0.28), np.float32)
    for i in range(11):   # anillos concéntricos (bobinas vistas de frente)
        cv2.ellipse(base, (640, 960), (140 + i * 110, 180 + i * 140), 0, 0, 360, (0.52, 0.20, 0.36) if i % 2 else (0.34, 0.24, 0.50), 3, cv2.LINE_AA)
    out = np.zeros((Hh, Ww, 4), np.uint8); out[..., :3] = np.clip(base * 255, 0, 255); out[..., 3] = 255; return out
BG = make_bg()
def bg2d(t):
    ox = int(100 + 80 * math.sin(t * 0.4)); oy = int(100 + 60 * math.cos(t * 0.5)); return np.ascontiguousarray(BG[oy:oy + H, ox:ox + W])

def stext(ctx, s, x, y, size, col, a=1.0, font=None, anchor="c"): text(ctx, s, x, y, size, (*col, a), font=font or gq.FONT, anchor=anchor)
def pill(ctx, s, x, y, size, fill, fg=INK, a=1.0): chip(ctx, s, x, y, size, fill, fg=fg, alpha=a)
def pop_k(t, a, b=None, d=0.35):
    k = eout(prog(t, a, a + d))
    if b is not None: k *= 1 - ease(prog(t, b - 0.25, b))
    return k
def bounce(t, a):
    u = t - a
    if u < 0: return 0.02
    return 1 + 0.25 * math.exp(-u * 7) * math.sin(u * 22) if u > 0.12 else max(0.02, eout(u / 0.12))
def scaled(ctx, x, y, s, fn): ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(-x, -y); fn(); ctx.restore()
def slide(ctx, k, dx, fn, dy=0): ctx.save(); ctx.translate((1 - k) * dx, (1 - k) * dy); fn(); ctx.restore()
def plate(ctx, x, y, w, h, k, col=MAG, a=0.86):
    """tarjeta tipo tablero: fondo berenjena, barra de color a la izquierda"""
    gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*INK, a * k); ctx.fill()
    gq.rrect(ctx, x + 16, y + 20, 12, h - 40, 6); ctx.set_source_rgba(*col, k); ctx.fill()
def src(ctx, s, k):
    if k <= 0: return
    w = gq.text_w(ctx, s, 28, gq.FONT2) + 44; gq.rrect(ctx, 540 - w / 2, 1418, w, 46, 23); ctx.set_source_rgba(*INK, .72 * k); ctx.fill()
    stext(ctx, s, 540, 1450, 28, IV, 0.95 * k, font=gq.FONT2)
def disc(ctx, x, y, r, col, a=1.0): ctx.new_path(); ctx.arc(x, y, r, 0, 6.2832); ctx.set_source_rgba(*col, a); ctx.fill()

def iris(ctx, t, tc):
    """anillo de imanes que se cierra sobre el corte y se vuelve a abrir"""
    u = (t - tc) / 0.30
    if not -1 <= u <= 1: return
    r = 1180 * ease(abs(u)); cx, cy = 540, 900
    ctx.save(); ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ctx.new_path(); ctx.rectangle(0, 0, W, H); ctx.new_sub_path(); ctx.arc(cx, cy, r + 1, 0, 6.2832); ctx.set_source_rgba(*INK, 1); ctx.fill(); ctx.restore()
    for q, w, c in ((35, 70, BLU), (35, 26, COP), (100, 14, MAG)):
        ctx.new_path(); ctx.arc(cx, cy, r + q, 0, 6.2832); ctx.set_source_rgba(*c, 1); ctx.set_line_width(w); ctx.stroke()
    for i in range(12):
        a = i / 12 * 6.2832 + u * 1.2; ctx.save(); ctx.translate(cx + (r + 35) * math.cos(a), cy + (r + 35) * math.sin(a)); ctx.rotate(a); gq.rrect(ctx, -48, -20, 96, 40, 8); ctx.set_source_rgba(*IV, 1); ctx.fill(); ctx.restore()

# ------------------------------------------------ 0a. vuelo interior + reloj
def over_hook(ctx, t):
    k = pop_k(t, 0.05, d=0.2)
    e = eout(prog(t, 0.25, 3.3)); sec = int(19835 * e)
    plate(ctx, 60, 165, 960, 350, k, MAG, 0.84)
    stext(ctx, "UN SOL ARTIFICIAL", 550, 260, 82, YEL, k)
    b = bounce(t, 3.3) if t > 3.3 else 1
    scaled(ctx, 550, 375, b, lambda: stext(ctx, f"{sec // 3600:02d}:{sec // 60 % 60:02d}:{sec % 60:02d}", 550, 420, 148, IV, k))
    stext(ctx, "encendido sin parar", 550, 482, 40, CY, k, font=gq.FONT2)
    kr = pop_k(t, 2.6)
    if kr > 0: slide(ctx, kr, -900, lambda: pill(ctx, "ACÁ, EN LA TIERRA", 540, 1330, 60, MAG, fg=IV, a=kr))

# ------------------------------------------------ 0b. globo a Shanghái + récord
GL = gq.Globe(460, lat0=24, night=False, borders=0.5)
GL.add_overlay(gq.country_mask(isos=["CHN"]), (0.64, 0.32, 1.0), 0.62)
def seg_shanghai(ctx, t):
    a0 = T_MAP; u = ease(prog(t, a0, a0 + 1.7)); lon = 40 + 78 * u; sc = 0.85 + 0.40 * u; cx, cy = 540, 820
    glow(ctx, cx, cy, 300, 720, MAG, 0.35)
    gq.paint_globe(ctx, GL, cx, cy, lon, scale=sc)
    dx, dy, z = GL.project(121.5, 31.2, lon); x, y = cx + dx * sc, cy + dy * sc
    kp = pop_k(t, a0 + 1.0)
    if kp > 0:
        for i in range(3):
            ph = (t * 1.2 + i / 3) % 1; ctx.new_path(); ctx.arc(x, y, 12 + ph * 80, 0, 6.2832); ctx.set_source_rgba(*YEL, (1 - ph) * kp); ctx.set_line_width(6); ctx.stroke()
        disc(ctx, x, y, 15, YEL, kp); scaled(ctx, x, y - 85, bounce(t, a0 + 1.0), lambda: pill(ctx, "SHANGHÁI", x, y - 85, 56, YEL, a=kp))
    k = pop_k(t, a0)
    plate(ctx, 60, 165, 960, 190, k, MAG)
    stext(ctx, "RÉCORD DE DURACIÓN", 555, 250, 70, YEL, k); stext(ctx, "según la empresa, Energy Singularity", 555, 318, 40, IV, k, font=gq.FONT2)
    kb = pop_k(t, a0 + 0.5)
    if kb > 0:
        def f():
            plate(ctx, 60, 1130, 960, 270, kb, CY, 0.92)
            for i, (n, lab, v, c) in enumerate((("2003", "Japón", 18974, CY), ("2026", "China", 19835, MAG))):
                yy = 1180 + i * 110; w = 470 * v / 19835 * eout(prog(t, a0 + 0.7 + i * .25, a0 + 1.7 + i * .25))
                stext(ctx, lab, 110, yy + 50, 42, IV, kb, anchor="l"); gq.rrect(ctx, 270, yy + 5, max(60, w), 62, 16); ctx.set_source_rgba(*c, kb); ctx.fill()
                stext(ctx, n, 290, yy + 50, 38, INK, kb, anchor="l"); stext(ctx, ("5 h 16 min", "5 h 30 min")[i], 1000, yy + 50, 38, IV, kb, anchor="r", font=gq.FONT2)
        slide(ctx, kb, 0, f, dy=400)
    src(ctx, "Fuentes: Xinhua · Pandaily, 12/12/2026", k)

# ------------------------------------------------ 1. un kilo = un tren
def over_train(ctx, t):
    a0 = S[1]; tt = P["train"]
    k1 = pop_k(t, a0 + 0.1, TR0 - 0.1)
    if k1 > 0:
        plate(ctx, 60, 165, 960, 210, k1, MAG)
        scaled(ctx, 550, 250, bounce(t, a0 + .1), lambda: stext(ctx, "1 KILO", 550, 280, 110, YEL, k1)); stext(ctx, "de combustible de fusión", 550, 345, 42, IV, k1, font=gq.FONT2)
        x, y, v = SC.anchor(t, "kilo")
        if v: rk.callout(ctx, x, max(y, 560), "hidrógeno pesado", pop_k(t, a0 + 1.3, TR0 - 0.2), col=MAG, side=1, dx=60, dy=-120, size=40)
    k2 = pop_k(t, TR0)
    if k2 > 0:
        u = prog(t, *tt); n = min(40, int(round(40 * (1 - (1 - u) ** 1.7) * 1.28)))
        plate(ctx, 60, 165, 960, 260, k2, COP)
        stext(ctx, "1 KILO  ≈", 550, 240, 60, YEL, k2)
        scaled(ctx, 550, 320, bounce(t, tt[1]) if t > tt[1] else 1, lambda: stext(ctx, ("casi " if n >= 40 else "") + f"{gq.fmt(n * 100)} toneladas", 550, 340, 84 if n >= 40 else 98, IV, k2))
        stext(ctx, f"de carbón: {n} vagones", 550, 402, 46, COP, k2)
        x, y, v = SC.anchor(t, "kilo")
        if v: rk.callout(ctx, x, y + 40, "1 kilo", pop_k(t, TR0 + 1.0), col=MAG, side=1, dx=70, dy=40, size=44)
    src(ctx, "OIEA: casi 4 millones de veces más energía por kilo · vagones de 100 t", max(pop_k(t, a0 + .5) if t < TR0 else 0, k2))

# ------------------------------------------------ 2. la máquina se arma
def over_build(ctx, t):
    a0 = S[2]; k = pop_k(t, a0 + 0.1); tv = P["vessel"]; tc = P["coils"][0]
    plate(ctx, 60, 165, 960, 220, k, COP)
    stext(ctx, "LO MÁS LOCO: LA" if t < tv - .1 else "BÁSICAMENTE, UNA", 550, 240, 50, IV, k)
    if t < tv - .1: scaled(ctx, 550, 320, bounce(t, a0 + .15), lambda: stext(ctx, "MÁQUINA", 550, 358, 104, YEL, k))
    r1 = pop_k(t, tv - 0.1, tc + 0.4); r2 = pop_k(t, tc + 0.4)
    if t < tc + 0.4: scaled(ctx, 550, 320, bounce(t, tv - .1), lambda: stext(ctx, "ROSQUILLA", 550, 350, 116, YEL, r1))
    else: scaled(ctx, 550, 320, bounce(t, tc + .4), lambda: stext(ctx, "ROSQUILLA + IMANES", 550, 345, 78, YEL, r2))
    for nm, lab, a, b, col, sd, dx, dy in (("bobina", "bobina central", P["sol"] + 0.5, tv + .4, COP, 1, 50, -110), ("camara", "cámara al vacío", tv + 0.7, tc + 1.0, CY, -1, 10, 110), ("iman", "imanes superconductores", tc + 1.0, S[3], YEL, 1, 10, 330)):
        x, y, v = SC.anchor(t, nm)
        if v: rk.callout(ctx, min(max(x, 80), 1000), min(max(y, 520), 1300), lab, pop_k(t, a, b), col=col, side=sd, dx=dx, dy=min(dy, 1365 - min(max(y, 520), 1300)), size=42)
    src(ctx, "Se llama TOKAMAK · modelo ilustrativo", k)

# ------------------------------------------------ 3. plasma
def over_plasma(ctx, t):
    a0 = S[3]; th = a0 + D[3] * 0.47
    k = pop_k(t, a0 + 0.1, th)
    if k > 0:
        plate(ctx, 60, 165, 960, 250, k, MAG)
        n = 10 * eout(prog(t, a0 + 0.3, a0 + 2.2)); scaled(ctx, 550, 280, bounce(t, a0 + 2.2) if t > a0 + 2.2 else 1, lambda: stext(ctx, f"{n:.0f} MILLONES °C", 550, 300, 100, YEL, k))
        stext(ctx, "en la prueba anterior, según la empresa", 550, 372, 38, IV, k, font=gq.FONT2)
        x, y, v = SC.anchor(t, "plasma")
        rk.callout(ctx, x, y, "plasma: gas eléctrico", pop_k(t, a0 + 1.4, th), col=MAG, side=1, dx=-40, dy=min(330, 1350 - y), size=44)
    k2 = pop_k(t, th)
    if k2 > 0:
        plate(ctx, 60, 165, 960, 220, k2, CY)
        stext(ctx, "FLOTA EN EL VACÍO", 550, 258, 82, CY, k2); stext(ctx, "si algo falla, se enfría en segundos", 550, 335, 42, IV, k2, font=gq.FONT2)
        rk.callout(ctx, *[min(max(q, lo), hi) for q, lo, hi in zip(SC.anchor(t, "campo")[:2], (80, 520), (1000, 1300))], "campo magnético", pop_k(t, th + 0.5), col=CY, side=-1, dx=60, dy=420, size=44)
    src(ctx, "Fuentes: Jiemian, 9/12/2026 · ITER", max(k, k2))

# ------------------------------------------------ 4. no hay electricidad / 150 millones
def over_bulb(ctx, t):
    a0 = S[4]; ks = pop_k(t, a0 + 1.5)
    k = pop_k(t, a0 + 0.1); plate(ctx, 60, 165, 960, 130, k, YEL); stext(ctx, "¿Y LA ELECTRICIDAD?", 550, 255, 78, YEL, k)
    if ks > 0:
        ctx.save(); ctx.translate(540, 450); ctx.rotate(-0.05); s = 1 + 1.2 * (1 - eout(prog(t, a0 + 1.5, a0 + 1.75))); ctx.scale(s, s)
        gq.rrect(ctx, -440, -85, 880, 160, 26); ctx.set_source_rgba(0.93, 0.15, 0.33, ks); ctx.fill(); gq.rrect(ctx, -424, -69, 848, 128, 18); ctx.set_source_rgba(*IV, ks); ctx.set_line_width(6); ctx.stroke()
        stext(ctx, "TODAVÍA NO GENERA", 0, 22, 74, IV, ks); ctx.restore()
def sunface(ctx, x, y, r, t, k):
    glow(ctx, x, y, r * .7, r * 2.1, YEL, 0.6 * k)
    for i in range(14):
        a = i / 14 * 6.2832 + t * .6; l = r * (1.35 + .12 * math.sin(t * 5 + i)); ctx.new_path(); ctx.move_to(x + r * 1.08 * math.cos(a - .1), y + r * 1.08 * math.sin(a - .1)); ctx.line_to(x + l * math.cos(a), y + l * math.sin(a)); ctx.line_to(x + r * 1.08 * math.cos(a + .1), y + r * 1.08 * math.sin(a + .1)); ctx.close_path(); ctx.set_source_rgba(*COP, k); ctx.fill()
    disc(ctx, x, y, r, YEL, k); disc(ctx, x, y, r * .45, (1, .97, .8), k)
def seg_bars(ctx, t):
    a0 = T_BAR; k = pop_k(t, a0); y0 = 1290; full = 800
    plate(ctx, 60, 165, 960, 170, k, MAG); stext(ctx, "HACEN FALTA", 550, 225, 44, IV, k)
    scaled(ctx, 550, 280, bounce(t, a0 + 2.0) if t > a0 + 2.0 else 1, lambda: stext(ctx, f"{150 * eout(prog(t, a0 + .7, a0 + 2.2)):.0f} MILLONES °C", 550, 308, 80, YEL, k))
    ctx.set_source_rgba(*IV, .8 * k); ctx.rectangle(80, y0, 920, 6); ctx.fill()
    for i, (x, v, c, n, l1) in enumerate(((220, 10, MAG, "10 M", "HH70"), (540, 15, YEL, "15 M", "centro del Sol"), (850, 150, COP, "150 M", "fusión (ITER)"))):
        tb = a0 + .1 + i * .3; u = eout(prog(t, tb, tb + (1.6 if i == 2 else .5))); h = full * v / 150 * u; kk = pop_k(t, tb)
        gq.rrect(ctx, x - 105, y0 - max(h, 8), 210, max(h, 8), 14); g = cairo.LinearGradient(0, y0 - h, 0, y0); g.add_color_stop_rgba(0, *(min(1, q * 1.15 + .08) for q in c), kk); g.add_color_stop_rgba(1, *(q * .75 for q in c), kk); ctx.set_source(g); ctx.fill()
        if i == 2:   # burbujas de calor que suben por la columna
            ctx.save(); gq.rrect(ctx, x - 105, y0 - max(h, 8), 210, max(h, 8), 14); ctx.clip()
            for j in range(14): ph = (t * .5 + j * .618) % 1; disc(ctx, x - 80 + (j * 53) % 160, y0 - ph * full, 7 + j % 4 * 4, IV, .35 * (1 - ph))
            ctx.restore()
        if i != 1: stext(ctx, n if i == 0 else f"{150 * u:.0f} M", x, y0 - h - 28, 68, IV, kk)
        stext(ctx, l1, x, y0 + 58, 40, IV, kk, font=gq.FONT2)
    ks = pop_k(t, a0 + .45); sunface(ctx, 540, y0 - 290, 78 * max(.02, min(1.2, bounce(t, a0 + .45))), t, ks); stext(ctx, "15 M", 540, y0 - 108, 68, IV, ks)
    kx = pop_k(t, a0 + 2.6)
    if kx > 0: scaled(ctx, 380, 700, bounce(t, a0 + 2.6), lambda: (pill(ctx, "× 10 EL SOL", 380, 700, 70, YEL, a=kx)))
    src(ctx, "Fuente: ITER (150 a 300 millones °C en el centro del plasma)", k)

# ------------------------------------------------ 5. carrera
WORLD = gq._world()
def rings_of(g): return [np.array(q.exterior.coords) for q in ([g] if g.geom_type == "Polygon" else g.geoms)]
RINGS = [(iso, r) for iso, g in zip(WORLD.iso_a3, WORLD.geometry) for r in rings_of(g) if len(r) > 5]
def seg_race(ctx, t):
    a0 = S[5]; k = pop_k(t, a0); z = 1 + .10 * ease(prog(t, a0, a0 + D[5]))
    def pj(lo, la): return 540 + (lo - 2) * 3.15 * z, 690 - (la - 25) * 4.3 * z
    ctx.save(); ctx.rectangle(0, 380, W, 560); ctx.clip()
    hu = ease(prog(t, a0 + 1.3, a0 + 1.8)); hc = ease(prog(t, a0 + 2.0, a0 + 2.5))
    for iso, r in RINGS:
        ctx.new_path()
        for i, (lo, la) in enumerate(r): (ctx.move_to if i == 0 else ctx.line_to)(*pj(lo, la))
        ctx.close_path(); c = (.40, .28, .58); tg, hk = ((CY, hu) if iso == "USA" else (MAG, hc) if iso == "CHN" else (c, 0)); c = [c[i] * (1 - hk) + tg[i] * hk for i in range(3)]
        ctx.set_source_rgba(*c, k); ctx.fill_preserve(); ctx.set_source_rgba(*INK, .6 * k); ctx.set_line_width(1.5); ctx.stroke()
    ctx.restore()
    for (lo, la), lab, c, ta in (((-71.6, 42.5), "SPARC", CY, a0 + 1.4), ((117.2, 31.8), "BEST", MAG, a0 + 2.1)):
        kk = pop_k(t, ta)
        if kk <= 0: continue
        x, y = pj(lo, la)
        for i in range(2): ph = (t * 1.2 + i / 2) % 1; ctx.new_path(); ctx.arc(x, y, 10 + 60 * ph, 0, 6.2832); ctx.set_source_rgba(*YEL, (1 - ph) * kk); ctx.set_line_width(5); ctx.stroke()
        disc(ctx, x, y, 12, YEL, kk); px = min(x, 900); scaled(ctx, px, y - 70, bounce(t, ta), lambda: pill(ctx, lab, px, y - 70, 50, c, fg=INK, a=kk))
    plate(ctx, 60, 165, 960, 170, k, YEL); stext(ctx, "LA CARRERA DEL SOL", 550, 245, 74, YEL, k); stext(ctx, "dos máquinas, una misma meta", 550, 305, 40, IV, k, font=gq.FONT2)
    # pista con dos rosquillas
    k2 = pop_k(t, a0 + .7)
    if k2 > 0:
        def f():
            gq.rrect(ctx, 50, 970, 980, 420, 30); ctx.set_source_rgba(*INK, .92 * k2); ctx.fill()
            for j in range(12):
                for i in range(2): ctx.rectangle(850 + i * 26, 1000 + j * 30, 26, 30); ctx.set_source_rgba(*(IV if (i + j) % 2 else INK), k2); ctx.fill()
            ctx.save(); ctx.translate(965, 1180); ctx.rotate(math.pi / 2); stext(ctx, "2027", 0, 28, 92, YEL, k2); ctx.restore()
            u = ease(prog(t, a0 + 1.2, a0 + D[5] + .2))
            for i, (n1, n2, c) in enumerate((("SPARC · EE.UU.", "~80 % construido (julio 2026)", CY), ("BEST · China", "fase clave de montaje (oct. 2026)", MAG))):
                yy = 1120 + i * 185; stext(ctx, n1, 90, yy - 75, 40, c, k2, anchor="l"); stext(ctx, n2, 820, yy + 65, 28, IV, k2, font=gq.FONT2, anchor="r")
                ctx.set_source_rgba(*IV, .25 * k2); ctx.rectangle(90, yy + 28, 740, 6); ctx.fill()
                x = 130 + 610 * u + 24 * math.sin(t * 2.6 + i * 3.1) * (1 - u * .5)
                for q in range(5): ctx.set_source_rgba(*c, .10 * (5 - q) * k2); ctx.rectangle(x - 70 - q * 26, yy - 22 + (q % 2) * 18, 22, 8); ctx.fill()
                ctx.save(); ctx.translate(x, yy - 8); ctx.rotate(t * 5); ctx.set_line_width(22); ctx.new_path(); ctx.arc(0, 0, 25, 0, 6.2832); ctx.set_source_rgba(*c, k2); ctx.stroke()
                for q in range(6): a = q / 6 * 6.2832; ctx.new_path(); ctx.move_to(14 * math.cos(a), 14 * math.sin(a)); ctx.line_to(37 * math.cos(a), 37 * math.sin(a)); ctx.set_source_rgba(*IV, k2); ctx.set_line_width(5); ctx.stroke()
                ctx.restore()
        slide(ctx, k2, 0, f, dy=500)
    src(ctx, "Fuentes: Nuclear News Network (oct. 2026) · CGTN, 1/10/2026", k)

# ------------------------------------------------ 6. cierre
TEND = S[6] + D[6] - 1.05
def over_end(ctx, t):
    a0 = S[6]; k = pop_k(t, a0 + 0.05)
    plate(ctx, 60, 190, 960, 300, k, MAG)
    scaled(ctx, 550, 340, bounce(t, a0 + .05), lambda: (stext(ctx, "¿QUIÉN LLEGA", 550, 315, 112, IV, k), stext(ctx, "PRIMERO?", 550, 445, 124, YEL, k)))
    kb = pop_k(t, a0 + 1.0)
    if kb > 0:
        ctx.save(); ctx.translate(540, 1300); ctx.scale(*(max(.02, bounce(t, a0 + 1.0)),) * 2); gq.rrect(ctx, -390, -75, 780, 150, 75); ctx.set_source_rgba(*MAG, kb); ctx.fill()
        ctx.new_path(); ctx.move_to(-200, 60); ctx.line_to(-250, 130); ctx.line_to(-130, 66); ctx.fill(); stext(ctx, "TE LEO ABAJO Y RESPONDO", 0, 18, 50, IV); ctx.restore()

def frame(t):
    arr = SC.frame_bgra(t) if IS3D(t) else bg2d(t)
    e = t - (S[4] + 1.5)
    if 0 < e < .5: q = 12 * math.exp(-e * 6); arr = np.ascontiguousarray(np.roll(arr, int(q * math.sin(e * 70)), 1))
    sf = gq.surface(arr); ctx = cairo.Context(sf)
    g = cairo.LinearGradient(0, 1400, 0, H); g.add_color_stop_rgba(0, *INK, 0); g.add_color_stop_rgba(.18, *INK, .55); g.add_color_stop_rgba(1, *INK, .85); ctx.set_source(g); ctx.rectangle(0, 1400, W, H - 1400); ctx.fill()
    if t < T_MAP: over_hook(ctx, t)
    elif t < S[1]: seg_shanghai(ctx, t)
    elif t < S[2]: over_train(ctx, t)
    elif t < S[3]: over_build(ctx, t)
    elif t < S[4]: over_plasma(ctx, t)
    elif t < T_BAR: over_bulb(ctx, t)
    elif t < S[5]: seg_bars(ctx, t)
    elif t < S[6]: seg_race(ctx, t)
    else: over_end(ctx, t)
    rk.watermark(ctx); gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    for tc in (T_MAP, S[1], S[2], T_BAR, S[5], S[6]): iris(ctx, t, tc)
    rk.fade(ctx, t + .2, TOTAL + .2)
    sf.flush(); return arr

if __name__ == "__main__":
    rk.run(frame, tl, OUT, "fusion", "Sol artificial",
           [("riser", 0.3, .16), ("ding", 3.3, .24), ("whoosh", 2.6, .18), ("whoosh", T_MAP, .2), ("pop", T_MAP + 1.0, .2), ("ding", T_MAP + 1.9, .2),
            ("pop", S[1] + .1, .2), ("pop", S[1] + 1.3, .16), ("whoosh", TR0 - .3, .22), ("ding", P["train"][1], .22),
            ("boom", P["sol"] + .4, .22), ("whoosh", P["vessel"], .2), ("pop", P["coils"][0] + .4, .18), ("pop", P["coils"][0] + .9, .18), ("pop", P["coils"][0] + 1.4, .18),
            ("riser", S[3], .16), ("ding", S[3] + 2.2, .2), ("whoosh", S[3] + D[3] * .47, .2),
            ("pop", S[4] + 1.0, .16), ("boom", S[4] + 1.5, .4), ("whoosh", T_BAR, .2), ("riser", T_BAR + .5, .15), ("boom", T_BAR + 2.0, .25), ("pop", T_BAR + 2.6, .22),
            ("whoosh", S[5] + .7, .18), ("pop", S[5] + 1.4, .2), ("pop", S[5] + 2.1, .2), ("pop", S[6] + .05, .22), ("pop", S[6] + 1.0, .24)],
           style="synthwave", seed=191,
           stills=[0.4, 2.0, 3.8, T_MAP + .9, T_MAP + 2.4, S[1] + 2.2, TR0 + 1.6, S[2] - .5, S[2] + 1.2, S[2] + 2.8, S[3] - .5, S[3] + 2.6,
                   S[4] - 1, S[4] + 2.2, T_BAR + 1.2, S[5] - .5, S[5] + 1.6, S[6] - .6, S[6] + 1.8, TEND + .9])
