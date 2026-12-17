"""Reel 17/12/2026 — Atrapar un edificio en el aire: Starship vuelo 16 y la doble captura. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (0.07, 0.08, 0.12); PAPER = (1.0, 0.99, 0.96); FIRE = (1.0, 0.30, 0.18); LIME = (0.71, 0.93, 0.24); SUN = (1.0, 0.79, 0.24); SKY = (0.45, 0.76, 0.96); GREY = (0.42, 0.45, 0.52)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
HB, HS0, HS, LA, TRJ, CB0, CB, RE, SC_, SEA, SPL, PL = [X[k] for k in ("HB", "HS0", "HS", "LA", "TRJ", "CB0", "CB", "RE", "SC", "SEA", "SPL", "PL")]
w = lambda i, f: S[i] + D[i] * f
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1585, size=64, box=LIME)
gq.enable_fx(tl, W, H, caps, seed=172, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (214, 160, 90); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("starship", TOTAL + 0.1, W, H, P)
IS2D = lambda t: TRJ <= t < CB0 - 0.05 or S[3] <= t < RE - 0.05 or S[4] <= t < SEA - 0.05 or S[5] <= t < PL - 0.05

# ------------------------------------------------ helpers
def st(ctx, s, x, y, size, col=INK, a=1.0, font=None, anchor="c", sh=False, maxw=850):
    ctx.select_font_face(font or gq.FONT); ctx.set_font_size(size); size *= min(1, maxw / max(1, ctx.text_extents(s)[4]))
    text(ctx, s, x, y, size, (*col, a), font=font or gq.FONT, anchor=anchor, shadow=sh)
def popk(t, a, b=None, d=0.3):
    k = eout(prog(t, a, a + d))
    if b is not None: k *= 1 - ease(prog(t, b - 0.2, b))
    return k
def bounce(t, a):
    u = t - a
    if u <= 0: return 0.02
    return 1 + 0.25 * math.exp(-u * 7) * math.sin(u * 22) if u > 0.12 else max(0.02, eout(u / 0.12))
def scaled(ctx, x, y, s, fn): ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(-x, -y); fn(); ctx.restore()
def card(ctx, x, y, w_, h, col=PAPER, r=22, off=12, lw=7):
    """tarjeta 'papel': borde negro grueso y sombra dura corrida"""
    gq.rrect(ctx, x + off, y + off, w_, h, r); ctx.set_source_rgba(*INK, 1); ctx.fill()
    gq.rrect(ctx, x, y, w_, h, r); ctx.set_source_rgba(*col, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(lw); ctx.stroke()
def slide(ctx, t, a, b, dx, dy, fn):
    """entra deslizando con rebote y sale para el mismo lado"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 - math.exp(-u * 9) * math.cos(u * 13); out = ease(prog(t, b - 0.22, b)) if b is not None else 0
    ctx.save(); ctx.translate((1 - k + out) * dx, (1 - k + out) * dy); fn(); ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = ctx.text_extents(s)[4] + size * 0.9; h = size * 1.5
    card(ctx, x - tw / 2, y - h / 2, tw, h, fill, r=size * 0.28, off=7, lw=5); st(ctx, s, x, y + size * 0.36, size, fg)
def stamp(ctx, s, x, y, size, col, t, a0, rot=-0.08, fg=PAPER):
    if t < a0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); z = 1 + 1.7 * (1 - eout(prog(t, a0, a0 + 0.2))); ctx.scale(z, z); tag(ctx, s, 0, 0, size, col, fg); ctx.restore()
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = ctx.text_extents(s)[4] + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.70 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, PAPER, k, font=gq.FONT2)
def poly(ctx, pts, col, a=1, lw=6, line=INK):
    ctx.new_path(); [ctx.line_to(*q) for q in pts]; ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill_preserve()
    if lw: ctx.set_source_rgba(*line, a); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
def check(ctx, x, y, s, col, k, ok=True):
    ctx.set_source_rgba(*col, 1); ctx.set_line_width(s * 0.26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if ok:
        a, b, c = (x - s * .45, y), (x - s * .1, y + s * .36), (x + s * .55, y - s * .42); k1, k2 = min(1, k * 2.5), max(0, (k - .4) / .6); ctx.new_path(); ctx.move_to(*a); ctx.line_to(a[0] + (b[0] - a[0]) * k1, a[1] + (b[1] - a[1]) * k1)
        if k2 > 0: ctx.line_to(b[0] + (c[0] - b[0]) * k2, b[1] + (c[1] - b[1]) * k2)
        ctx.stroke()
    else:
        for q in (1, -1): ctx.new_path(); ctx.move_to(x - s * .4, y - s * .4 * q); ctx.line_to(x - s * .4 + s * .8 * k, y + (-s * .4 + s * .8 * k) * q); ctx.stroke()
def fire2(ctx, x, y, L, w_, t):
    f = 1 + .13 * math.sin(t * 47) + .08 * math.sin(t * 83)
    for c, a, b in ((FIRE, 1, 1), (SUN, .68, .72), (PAPER, .36, .45)):
        ctx.new_path(); ctx.move_to(x - w_ * a, y); ctx.curve_to(x - w_ * 1.3 * a, y + L * .35 * b, x - w_ * .3 * a, y + L * .7 * b, x, y + L * f * b); ctx.curve_to(x + w_ * .3 * a, y + L * .7 * b, x + w_ * 1.3 * a, y + L * .35 * b, x + w_ * a, y); ctx.close_path(); ctx.set_source_rgba(*c, 1); ctx.fill()
STEEL = (0.86, 0.89, 0.92); TILE = (0.20, 0.22, 0.28)
def booster2(ctx, x, y, s, rot=0, fl=0, t=0):
    """propulsor 2D, centro en (x,y), alto 723*s/... (1 u = 100 px/10 m)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if fl: fire2(ctx, 0, 362, 260 * fl, 36, t)
    for q in (-1, 1): poly(ctx, [(q * 45, -235), (q * 120, -235), (q * 120, -205), (q * 45, -205)], TILE)
    poly(ctx, [(-45, -361), (45, -361), (45, 361), (-45, 361)], STEEL); poly(ctx, [(-45, -361), (45, -361), (45, -320), (-45, -320)], TILE); poly(ctx, [(-52, 290), (52, 290), (58, 361), (-58, 361)], (0.72, 0.76, 0.82))
    for yy in (-180, -60, 60, 180): ctx.new_path(); ctx.move_to(-45, yy); ctx.line_to(45, yy); ctx.set_source_rgba(*INK, .25); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
def ship2(ctx, x, y, s, rot=0, fl=0, t=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if fl: fire2(ctx, 0, 262, 220 * fl, 34, t)
    poly(ctx, [(-45, 120), (-100, 170), (-100, 250), (-45, 255)], TILE); poly(ctx, [(45, 120), (100, 170), (100, 250), (45, 255)], TILE); poly(ctx, [(-40, -165), (-82, -120), (-82, -80), (-45, -85)], TILE); poly(ctx, [(40, -165), (82, -120), (82, -80), (45, -85)], TILE)
    def body(): ctx.new_path(); ctx.move_to(-45, 260); ctx.line_to(-45, -115); ctx.curve_to(-45, -190, -20, -240, 0, -260); ctx.curve_to(20, -240, 45, -190, 45, -115); ctx.line_to(45, 260); ctx.close_path()
    body(); ctx.set_source_rgba(*STEEL, 1); ctx.fill(); ctx.save(); body(); ctx.clip(); ctx.rectangle(8, -300, 60, 600); ctx.set_source_rgba(*TILE, 1); ctx.fill(); ctx.restore(); body(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
def arms_wipe(ctx, t, tc):
    """brazos de celosía que entran de los costados, se cierran en el corte y se abren"""
    u = (t - (tc - 0.30)) / 0.62
    if not 0 <= u <= 1: return
    k = ease(u / 0.45) if u < 0.45 else (1 if u < 0.55 else 1 - ease((u - 0.55) / 0.45))
    for sd in (-1, 1):
        ctx.save(); ctx.translate(540 + sd * (1 - k) * 720, 0); ctx.scale(sd, 1)
        ctx.rectangle(0, -60, 800, H + 120); ctx.set_source_rgba(*FIRE, 1); ctx.fill()
        ctx.set_line_width(46); ctx.set_source_rgba(*SUN, 1)
        for i in range(8): y = -60 + i * 290; ctx.new_path(); ctx.move_to(60, y); ctx.line_to(620, y + 145); ctx.line_to(60, y + 290); ctx.stroke()
        ctx.rectangle(0, -60, 64, H + 120); ctx.set_source_rgba(*INK, 1); ctx.fill(); ctx.rectangle(14, -60, 16, H + 120); ctx.set_source_rgba(*PAPER, 1); ctx.fill(); ctx.restore()
def cloud(ctx, x, y, s, a=1):
    for dx, dy, r in ((-70, 10, 46), (-20, -18, 62), (45, -4, 52), (90, 16, 36)): ctx.new_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 7); ctx.set_source_rgba(1, 1, 1, a); ctx.fill()
def clock(tsec): return f"{int(tsec // 60)}:{int(tsec % 60):02d}"

# ------------------------------------------------ 0. gancho
def over_hook(ctx, t):
    def a1(): card(ctx, 80, 190, 920, 250); st(ctx, "¿ATRAPAR ESTO", 540, 300, 100); st(ctx, "EN EL AIRE?", 540, 408, 112, FIRE)
    if t < HS0: slide(ctx, t, -0.25, HS0, 0, -420, a1)
    bx, by, _ = SC.anchor(t, "bBase"); tx, ty, _ = SC.anchor(t, "bTop")
    if t < HS0:
        n = round(72 * eout(prog(t, 0.15, 1.2))); x = min(max(bx, tx) + 190, 900); y = min(max((by + ty) / 2 + 110, 700), 1230)
        if t < HB + .05: scaled(ctx, x, y, bounce(t, 0.12), lambda: (card(ctx, x - 135, y - 95, 270, 190, SUN), st(ctx, f"{n} m", x, y + 12, 96), st(ctx, "de alto", x, y + 66, 42, font=gq.FONT2)))
    stamp(ctx, "¡ATRAPADO!", 540, 1290, 86, LIME, t, HB + 0.05, -0.05, INK) if t < HS0 else None
    if t >= HS0:
        slide(ctx, t, HS0 + 0.05, None, 900, 0, lambda: (card(ctx, 80, 190, 920, 250), st(ctx, "DOMINGO 20", 540, 312, 124), st(ctx, "de diciembre (fecha prevista)", 540, 392, 48, GREY, font=gq.FONT2)))
        stamp(ctx, "¡DOS VECES!", 540, 1270, 112, FIRE, t, HS - 0.05, -0.06)
    src(ctx, "Recreación 3D · Fuente: Aerospace Global News, 16/12/2026", popk(t, 0.5))
# ------------------------------------------------ 1. tamaño
def over_size(ctx, t):
    slide(ctx, t, S[1] + 0.1, None, 0, -420, lambda: (card(ctx, 80, 190, 920, 230), st(ctx, "EL COHETE", 540, 290, 84), st(ctx, "MÁS GRANDE DEL MUNDO", 540, 382, 74, FIRE)))
    a, b = SC.anchor(t, "topB"), SC.anchor(t, "botB"); k = eout(prog(t, w(1, .42), w(1, .58))); x = max(70, a[0] - 150)
    if k > 0:
        y1, y0 = b[1], b[1] + (a[1] - b[1]) * k
        for c, lw in ((INK, 20), (SUN, 10)):
            ctx.set_source_rgba(*c, 1); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.new_path(); ctx.move_to(x, y0); ctx.line_to(x, y1); ctx.stroke()
            for y in (y0, y1): ctx.new_path(); ctx.move_to(x - 32, y); ctx.line_to(x + 32, y); ctx.stroke()
        tag(ctx, f"{round(124 * k)} m", max(x + 25, 165), (y0 + y1) / 2 + 60, 84, SUN)
    n = round(40 * ease(prog(t, *P["grow"])))
    if n > 0:
        a = SC.anchor(t, "edif"); y = SC.anchor(t, "botB")[1] + (SC.anchor(t, "topB")[1] - SC.anchor(t, "botB")[1]) * n / 40
        tag(ctx, f"{n} PISOS", min(a[0], 850), max(y - 75, 500), 62, LIME)
    src(ctx, "Fuente: New Space Economy · 1 piso ≈ 3 m", popk(t, S[1] + 0.3))
# ------------------------------------------------ 2. la de abajo
def over_launch(ctx, t): slide(ctx, t, S[2] + 0.05, TRJ, -1000, 0, lambda: (card(ctx, 80, 190, 920, 170), st(ctx, "DESPEGAN JUNTAS", 540, 308, 92)))
TP = [(250, 1260), (262, 1000), (330, 780), (470, 610)]
def bez(p, u): a, b, c, d = [np.array(q, float) for q in p]; v = 1 - u; return tuple(v ** 3 * a + 3 * v * v * u * b + 3 * v * u * u * c + u ** 3 * d)
UP = TP; SH = [(470, 610), (640, 440), (850, 400), (1230, 380)]; DN = [(470, 610), (800, 430), (560, 900), (262, 1130)]
def draw_path(ctx, p, u, col, lw=16):
    if u <= 0: return
    for c, l in ((INK, lw + 10), (col, lw)):
        ctx.new_path(); [ctx.line_to(*bez(p, u * i / 40)) for i in range(41)]; ctx.set_source_rgba(*c, 1); ctx.set_line_width(l); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
def ang(p, u): a, b = bez(p, max(0, u - .02)), bez(p, min(1, u + .02)); return math.atan2(b[0] - a[0], -(b[1] - a[1]))
def seg_traj(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, 1400); g.add_color_stop_rgb(0, 0.07, 0.10, 0.28); g.add_color_stop_rgb(0.35, 0.22, 0.47, 0.82); g.add_color_stop_rgb(1, 0.80, 0.92, 0.97); ctx.set_source(g); ctx.paint()
    for i in range(40): ctx.new_path(); ctx.arc((i * 271) % 1080, (i * 97) % 420, 2 + i % 3, 0, 7); ctx.set_source_rgba(1, 1, 1, .4 + .3 * math.sin(t * 4 + i)); ctx.fill()
    for i, (x, y, s) in enumerate(((820, 1010, 1.2), (120, 860, .9), (900, 780, .8), (640, 1180, 1.0))): cloud(ctx, x + 14 * (t - TRJ) * (1 + i % 2), y, s, .85)
    ctx.rectangle(0, 1300, W, 700); ctx.set_source_rgba(0.85, 0.77, 0.55, 1); ctx.fill(); ctx.rectangle(560, 1300, 600, 700); ctx.set_source_rgba(0.19, 0.62, 0.78, 1); ctx.fill(); ctx.rectangle(0, 1296, W, 8); ctx.set_source_rgba(*INK, 1); ctx.fill()
    # torre
    for x in (120, 180): ctx.rectangle(x, 930, 14, 370); ctx.set_source_rgba(*INK, 1); ctx.fill()
    ctx.set_line_width(7); [(ctx.new_path(), ctx.move_to(127, 940 + i * 60), ctx.line_to(187, 1000 + i * 60), ctx.stroke()) for i in range(6)]
    L = CB0 - 0.05 - TRJ; v = (t - TRJ) / L; up = ease(prog(v, 0, .34)); dn = ease(prog(v, .36, .98)); sh = ease(prog(v, .36, .9))
    ctx.rectangle(120, 1030, 190, 24); ctx.set_source_rgba(*FIRE, 1); ctx.fill()
    draw_path(ctx, UP, up, PAPER); draw_path(ctx, SH, sh, SUN); draw_path(ctx, DN, dn, FIRE)
    if v < .36: x, y = bez(UP, up); a = ang(UP, up); booster2(ctx, x, y, .22, a, 1, t); ship2(ctx, x + math.sin(a) * 137, y - math.cos(a) * 137, .22, a)
    else:
        x, y = bez(SH, sh); ship2(ctx, x, y, .26, ang(SH, sh), 1, t); x, y = bez(DN, dn); a = .9 + (-.9 - .9) * ease(prog(dn, 0, .45)) + .9 * ease(prog(dn, .5, .9)); booster2(ctx, x, y - 20, .26, a, 1 if dn < .4 or dn > .8 else 0, t)
        e = (v - .36) * L
        if e < .5: ctx.new_path(); ctx.arc(470, 610, 40 + 260 * e, 0, 7); ctx.set_source_rgba(1, 1, 1, 1 - 2 * e); ctx.set_line_width(12); ctx.stroke()
        if v > .55: scaled(ctx, 760, 880, bounce(t, TRJ + .55 * L), lambda: tag(ctx, "LA DE ABAJO VUELVE", 730, 900, 58, FIRE, PAPER))
    tc = 140 * up + (330 - 140) * ease(prog(v, .36, 1)); clockcard(ctx, t, tc, TRJ)
def clockcard(ctx, t, sec, a0):
    slide(ctx, t, a0 - .1, None, 0, -420, lambda: (card(ctx, 250, 190, 580, 220), st(ctx, clock(sec), 540, 338, 150, FIRE if sec > 385 else INK), st(ctx, "minutos desde el despegue", 540, 388, 36, GREY, font=gq.FONT2)))
def over_catch(ctx, t):
    sec = 330 + 59.5 * prog(t, CB0, CB); clockcard(ctx, t, sec, CB0 - 1)
    stamp(ctx, "¡LA ABRAZA!", 540, 1290, 92, LIME, t, CB + 0.05, -0.05, INK)
    if CB0 + .25 < t < CB + .8:
        x, y, v = SC.anchor(t, "armTip"); scaled(ctx, 800, 1130, bounce(t, CB0 + .25), lambda: tag(ctx, "DOS BRAZOS DE ACERO", 660, 1130, 52, PAPER))
    src(ctx, "Plan de vuelo: captura a los 6 min 29 s (Aerospace Global News)", popk(t, CB0))
# ------------------------------------------------ 3. la de arriba
GL = None
def globe():
    global GL
    if GL is None: GL = gq.Globe(330, lat0=18, night=True, borders=0.25)
    return GL
def seg_orbit(ctx, t):
    ctx.set_source(gq_bg()); ctx.paint(); a0 = S[3]; L = RE - .05 - a0; v = (t - a0) / L; cx, cy = 540, 900; z = 1.0 + .10 * ease(v)
    th = -1.2 + 2 * math.pi * 1.6 * (v ** 1.1)
    def pos(q): x, y = 455 * math.cos(q), 150 * math.sin(q); r = -.38; return cx + (x * math.cos(r) - y * math.sin(r)) * z, cy + (x * math.sin(r) + y * math.cos(r)) * z, math.sin(q)
    def ring(front):
        for i in range(120):
            q = i / 120 * 6.2832; m = math.sin(q + .026) > 0
            if m != front: continue
            A, B = pos(q), pos(q + .058); ctx.new_path(); ctx.move_to(*A[:2]); ctx.line_to(*B[:2]); ctx.set_source_rgba(*SUN, .9 if front else .35); ctx.set_line_width(9 if front else 5); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    def craft():
        x, y, d = pos(th); x2, y2, _ = pos(th + .05)
        for i in range(16): q = pos(th - .035 * i); ctx.new_path(); ctx.arc(q[0], q[1], 13 - .75 * i, 0, 7); ctx.set_source_rgba(1, .95, .7, .5 * (1 - i / 16)); ctx.fill()
        ship2(ctx, x, y, .34 + .10 * d, math.atan2(x2 - x, -(y2 - y)), 0, t)
    front = math.sin(th) > 0; ring(False)
    if not front: craft()
    gq.paint_globe(ctx, globe(), cx, cy, -95 + 34 * v, scale=z); ring(True)
    if front: craft()
    hh = 22.5 * ease(prog(v, .02, .92)); slide(ctx, t, a0 - .1, None, 0, -420, lambda: (card(ctx, 170, 190, 740, 220), st(ctx, f"{int(hh)} h {int(hh % 1 * 60):02d} min", 540, 332, 130), st(ctx, "dando vueltas a la Tierra", 540, 385, 40, GREY, font=gq.FONT2)))
    if v > .4: scaled(ctx, 540, 1330, bounce(t, a0 + .4 * L), lambda: tag(ctx, "UNAS 14 VUELTAS", 540, 1330, 66, SUN))
    src(ctx, "Dato del vuelo 15, nov. 2026 (The Next Web)", popk(t, a0 + .1))
_BG = None
def gq_bg():
    global _BG
    if _BG is None:
        a = np.ascontiguousarray(gq.background(W, H, seed=5, nebula=(0.10, 0.20, 0.55))); a = a if a.shape[2] == 4 else np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]); _BG = (gq.surface(a), a)
    return cairo.SurfacePattern(_BG[0])
def over_reentry(ctx, t):
    a0 = RE; k = eout(prog(t, a0 + .25, w(3, .90))); T_ = 1400 * k
    slide(ctx, t, a0, None, 0, -420, lambda: (card(ctx, 130, 190, 820, 220), st(ctx, f"{gq.fmt(round(T_ / 10) * 10)} °C", 540, 335, 148, FIRE), st(ctx, "al entrar en la atmósfera", 540, 387, 40, GREY, font=gq.FONT2)))
    x, y0, y1 = 965, 1290, 560
    def thermo():
        card(ctx, x - 42, y1 - 40, 84, y0 - y1 + 80, PAPER, r=42); h = (y0 - y1) * k; g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *SUN); g.add_color_stop_rgb(1, *FIRE); gq.rrect(ctx, x - 24, y0 - h, 48, h + 22, 24); ctx.set_source(g); ctx.fill()
        yl = y0 - (y0 - y1) * 1200 / 1400; ctx.new_path(); ctx.move_to(x - 42, yl); ctx.line_to(x - 70, yl); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(8); ctx.stroke()
        if T_ > 1150: scaled(ctx, x - 190, yl, bounce(t, a0 + .25 + (w(3, .9) - a0 - .25) * .42), lambda: tag(ctx, "LAVA: 1.200°", x - 235, yl, 46, SUN))
    slide(ctx, t, a0 + .1, None, 300, 0, thermo)
    if t > w(3, .66): scaled(ctx, 440, 1330, bounce(t, w(3, .66)), lambda: tag(ctx, "CRUZÓ EL CIELO DE MÉXICO", 400, 1335, 44, LIME))
    src(ctx, "Temp. estimada por SpaceX · La Jornada, 14/11/2026", popk(t, a0 + .2))
# ------------------------------------------------ 4. el marcador
def seg_score(ctx, t):
    a0 = S[4]; ctx.set_source_rgba(1, .80, .28, 1); ctx.paint(); ctx.save(); ctx.translate(540, 900); ctx.rotate(t * .12)
    for i in range(12): ctx.rotate(math.pi / 6); ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(1500, -190); ctx.line_to(1500, 190); ctx.close_path(); ctx.set_source_rgba(1, .86, .42, 1); ctx.fill()
    ctx.restore(); t1, t2, t3 = w(4, .15), w(4, .22), w(4, .31)
    slide(ctx, t, a0 - .05, None, 0, -420, lambda: (card(ctx, 80, 190, 920, 170), st(ctx, "¿CUÁNTAS ATRAPARON?", 540, 303, 78)))
    for i, (x, s, n, q, dr, hh) in enumerate(((290, "LA DE ABAJO", "3", t1, booster2, .60), (790, "LA DE ARRIBA", "1", t2, ship2, .70))):
        def f():
            card(ctx, x - 210, 430, 420, 590, PAPER); dr(ctx, x - 85, 705 + 6 * math.sin(t * 3 + i), hh, .03 * math.sin(t * 2 + i)); st(ctx, s, x, 988, 52)
            for sd in (0,): ctx.rectangle(x - 205, 600 if i == 0 else 640, 190, 20); ctx.set_source_rgba(*FIRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
        slide(ctx, t, a0 + .08 + .12 * i, None, (-1 if i == 0 else 1) * 700, 0, f)
        if t > q: scaled(ctx, x + 100, 650, bounce(t, q), lambda: st(ctx, n, x + 100, 730, 230, FIRE)); check(ctx, x + 100, 840, 100, (0.30, 0.72, 0.18), prog(t, q + .1, q + .4))
    if t > t3:
        def g(): card(ctx, 80, 1080, 920, 260, INK); st(ctx, "LAS DOS JUNTAS", 390, 1195, 60, PAPER); st(ctx, "en la misma misión", 390, 1260, 42, SUN, font=gq.FONT2)
        slide(ctx, t, t3, None, 0, 900, g)
        if t > t3 + .35: scaled(ctx, 820, 1210, bounce(t, t3 + .35) * (1 + .04 * math.sin(t * 8)), lambda: st(ctx, "0", 820, 1300, 250, FIRE))
    src(ctx, "Fuentes: Space Coast Daily, 17/12 · FlightGlobal, dic. 2026", popk(t, a0 + .2))
def over_sea(ctx, t):
    a0 = SEA; f = 1 - ease(prog(t, a0 + .35, SPL - 1.15))
    def g():
        card(ctx, 130, 190, 820, 220); st(ctx, "COMBUSTIBLE", 540, 275, 66); gq.rrect(ctx, 180, 305, 720, 70, 18); ctx.set_source_rgba(.86, .86, .84, 1); ctx.fill(); c = LIME if f > .5 else SUN if f > .22 else FIRE
        if f > .02: gq.rrect(ctx, 180, 305, max(36, 720 * f), 70, 18); ctx.set_source_rgba(*c, 1); ctx.fill()
        gq.rrect(ctx, 180, 305, 720, 70, 18); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
        if f <= .02 and math.sin(t * 18) > -.3: st(ctx, "¡SE ACABÓ!", 540, 360, 54, FIRE)
    slide(ctx, t, a0, None, 0, -420, g)
    if a0 + .3 < t: scaled(ctx, 270, 1290, bounce(t, a0 + .3), lambda: tag(ctx, "13 DE NOVIEMBRE", 235, 1330, 38, PAPER))
    stamp(ctx, "AL MAR", 730, 1130, 130, FIRE, t, SPL + .06, -.08)
    src(ctx, "Fuente: FlightGlobal · The Next Web (Golfo de México)", popk(t, a0 + .2))
# ------------------------------------------------ 5. para qué
def seg_lost(ctx, t):
    a0 = S[5]; L = PL - .05 - a0; g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .16, .45, .80); g.add_color_stop_rgb(1, .72, .90, .98); ctx.set_source(g); ctx.paint(); tl_ = w(5, .40)
    for i in range(7): cloud(ctx, (i * 263 + 60) % 1160 - 40, ((i * 397 + (t - a0) * (420 if t < tl_ else 300)) % 1800) - 60, .8 + .2 * (i % 3), .8)
    slide(ctx, t, a0 - .05, w(5, .19), 0, -420, lambda: (card(ctx, 130, 190, 820, 180), st(ctx, "¿PARA QUÉ?", 540, 316, 116, FIRE)))
    slide(ctx, t, w(5, .19), None, 0, -420, lambda: (card(ctx, 80, 190, 920, 230), st(ctx, "HASTA HOY, TODOS", 540, 292, 78), st(ctx, "PIERDEN UNA PARTE", 540, 384, 84, FIRE)))
    e = max(0, t - tl_)
    for i, (x, c, hgt) in enumerate(((215, (.95, .95, .93), 1.0), (540, (1, .70, .30), 1.22), (865, (.62, .85, .95), .9))):
        u = eout(prog(t, a0 + .1 * i, a0 + .7 + .1 * i)); y = 2000 - u * 1080 - 60 * (hgt - 1) + 9 * math.sin(t * 3 + i * 2) - 110 * ease(min(1, e * 1.2)); sh = 2.5 * math.sin(t * 60 + i); ei = max(0, e - .12 * i)
        ctx.save(); ctx.translate(x + sh, y); ctx.scale(hgt, hgt)
        ctx.save(); ctx.translate(-30 * ei, 10 + 170 * ei + 260 * ei * ei); ctx.rotate(-.9 * ei * (1 if i % 2 else -1)); lost = ei > 0   # parte de abajo (se pierde)
        if not lost: fire2(ctx, 0, 250, 210, 38, t + i)
        poly(ctx, [(-58, 170), (-105, 262), (-58, 250)], FIRE); poly(ctx, [(58, 170), (105, 262), (58, 250)], FIRE); poly(ctx, [(-58, 0), (58, 0), (58, 250), (-58, 250)], (1, .62, .56) if lost else c)
        if lost: check(ctx, 0, 125, 90, FIRE, min(1, ei * 5), ok=False)
        ctx.restore()
        if lost: fire2(ctx, 0, 0, 120, 26, t + i)
        ctx.new_path(); ctx.move_to(-58, 0); ctx.line_to(-58, -190); ctx.curve_to(-58, -260, -20, -310, 0, -330); ctx.curve_to(20, -310, 58, -260, 58, -190); ctx.line_to(58, 0); ctx.close_path(); ctx.set_source_rgba(*c, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
        ctx.new_path(); ctx.arc(0, -170, 25, 0, 7); ctx.set_source_rgba(.22, .50, .80, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); ctx.restore()
    src(ctx, "Ej.: Falcon 9 vuelve, pero su 2.ª etapa se descarta (AGN)", popk(t, w(5, .2)))
def over_plane(ctx, t):
    slide(ctx, t, PL, None, 0, -420, lambda: (card(ctx, 80, 190, 920, 230), st(ctx, "COMO TIRAR", 540, 290, 84), st(ctx, "MEDIO AVIÓN POR VIAJE", 540, 382, 72, FIRE)))
    stamp(ctx, "¡A LA BASURA!", 400, 1290, 80, FIRE, t, w(5, .90) + .05, -.05)
# ------------------------------------------------ 6. cierre
def over_end(ctx, t):
    a0 = S[6]; t1, t2 = w(6, .06), w(6, .24)
    slide(ctx, t, a0, None, 0, -420, lambda: (card(ctx, 80, 190, 920, 190), st(ctx, "¿QUÉ PASA EL 20?", 540, 318, 96)))
    for x, s, s2, c, q in ((290, "LO", "LOGRAN", LIME, t1), (790, "UNA", "AL MAR", FIRE, t2)):
        if t > q:
            pul = 1 + .035 * math.sin((t - q) * 6); fg = INK if c == LIME else PAPER
            scaled(ctx, x, 1220, bounce(t, q) * pul, lambda: (card(ctx, x - 215, 1110, 430, 230, c, r=40, off=14), st(ctx, s, x, 1200, 72, fg), st(ctx, s2, x, 1300, 92, fg)))
    if t > w(6, .46): scaled(ctx, 540, 1420, bounce(t, w(6, .46)), lambda: tag(ctx, "TE LEO Y RESPONDO", 540, 1425, 50, PAPER))

TEND = S[6] + D[6] - 1.05
CUTS = [S[1], S[2], TRJ, S[3], S[4], S[5], S[6]]
BOOMS = [(S[1] + .35, 14), (S[1] + .95, 14), (SPL, 12), (w(4, .31) + .35, 7), (w(5, .90), 8)]
def frame(t):
    arr = np.full((H, W, 4), 255, np.uint8) if IS2D(t) else SC.frame_bgra(t)
    sf = gq.surface(arr); ctx = cairo.Context(sf)
    if t < S[1]: f = over_hook
    elif t < S[2]: f = over_size
    elif t < TRJ: f = over_launch
    elif t < CB0 - .05: f = seg_traj
    elif t < S[3]: f = over_catch
    elif t < RE - .05: f = seg_orbit
    elif t < S[4]: f = over_reentry
    elif t < SEA - .05: f = seg_score
    elif t < S[5]: f = over_sea
    elif t < PL - .05: f = seg_lost
    elif t < S[6]: f = over_plane
    else: f = over_end
    g = cairo.LinearGradient(0, 1430, 0, H); g.add_color_stop_rgba(0, *INK, 0); g.add_color_stop_rgba(0.35, *INK, 0.42); g.add_color_stop_rgba(1, *INK, 0.78)
    if f in (seg_traj, seg_orbit, seg_score, seg_lost): f(ctx, t)
    ctx.set_source(g); ctx.rectangle(0, 1430, W, H - 1430); ctx.fill()
    if f not in (seg_traj, seg_orbit, seg_score, seg_lost): f(ctx, t)
    gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    for tc in CUTS: arms_wipe(ctx, t, tc)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.6: a = amp * math.exp(-e * 6); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    return arr

if __name__ == "__main__":
    rk.run(frame, tl, OUT, "starship", "Starship",
           [("riser", 0.0, 0.12), ("boom", HB, 0.5), ("ding", HB + .1, 0.22), ("whoosh", HS0, 0.28), ("boom", HS, 0.5), ("boom", S[1] + .35, 0.5), ("boom", S[1] + .95, 0.5), ("riser", P["grow"][1] - 1.6, 0.12), ("ding", P["grow"][1], 0.22),
            ("boom", LA, 0.5), ("pop", TRJ + .36 * (CB0 - TRJ), 0.28), ("whoosh", CB0, 0.22), ("boom", CB, 0.5), ("ding", CB + .1, 0.2), ("pop", S[3] + .4 * (RE - S[3]), 0.2), ("whoosh", RE, 0.28), ("riser", w(3, .9) - 1.6, 0.14),
            ("pop", w(4, .15), 0.25), ("pop", w(4, .22), 0.25), ("boom", w(4, .31) + .35, 0.4), ("whoosh", SEA, 0.25), ("boom", SPL, 0.55), ("whoosh", w(5, .40), 0.25), ("whoosh", PL, 0.25), ("pop", w(5, .74), 0.3), ("boom", w(5, .90), 0.42),
            ("pop", w(6, .06), 0.28), ("pop", w(6, .24), 0.28), ("ding", w(6, .46), 0.18)],
           style="electro", seed=211,
           stills=[0.1, 0.8, HB + .3, HS0 + .7, HS + .3, S[1] + .7, w(1, .55), w(1, .95), LA + .8, TRJ + .45, TRJ + 1.0, CB0 - .15, CB - .4, CB + .7, S[3] + 1.0, S[3] + 2.3,
                   RE + .9, w(3, .93), w(4, .2), w(4, .42), SEA + 1.0, SPL - .5, SPL + .4, w(5, .12), w(5, .36), w(5, .52), PL + .9, w(5, .82), w(5, .97), S[6] + 1.6, TEND - .1, TEND + 1.4])
