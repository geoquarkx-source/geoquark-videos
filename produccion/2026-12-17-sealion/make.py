"""Reel 17/12/2026 — Sea Lion: el petróleo de Malvinas y la ley de los 20 años. Ver shotlist.md."""
import sys, math, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
PLUM = (0.17, 0.09, 0.20); CREAM = (1.0, 0.96, 0.87); TERRA = (0.83, 0.29, 0.19); MUST = (0.98, 0.74, 0.22); TEAL = (0.18, 0.64, 0.61); OIL = (0.09, 0.05, 0.09); ROSE = (0.85, 0.66, 0.62); ARG = (0.45, 0.67, 0.87); UKC = (0.78, 0.17, 0.22); GREEN = (0.30, 0.66, 0.40)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update({k: v for k, v in X.items()})
w = lambda i, f: S[i] + D[i] * f
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1585, size=64, box=MUST)
gq.enable_fx(tl, W, H, caps, seed=181, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (120, 110, 60); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("sealion", TOTAL + 0.1, W, H, P)
IS2D = lambda t: S[1] <= t < OB - 0.05

# ------------------------------------------------ helpers
def st(ctx, s, x, y, size, col=CREAM, a=1.0, font=None, anchor="c", sh=False, maxw=860):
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
def card(ctx, x, y, w_, h, col=PLUM, r=26, strata=True):
    """tarjeta 'estratos': fondo ciruela y tres capas onduladas de roca en el borde de abajo"""
    gq.rrect(ctx, x + 4, y + 14, w_, h, r); ctx.set_source_rgba(0, 0, 0, .32); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w_, h, r); ctx.clip(); ctx.set_source_rgba(*col, .97); ctx.paint()
    if strata:
        for i, c in enumerate((MUST, TERRA, TEAL)):
            ctx.new_path(); ctx.move_to(x, y + h + 5)
            for q in range(0, int(w_) + 24, 12): ctx.line_to(x + q, y + h - 30 + i * 10 + 3.5 * math.sin(q * .021 + i * 1.6))
            ctx.line_to(x + w_, y + h + 5); ctx.close_path(); ctx.set_source_rgba(*c, 1); ctx.fill()
    ctx.restore()
def slide(ctx, t, a, b, dx, dy, fn):
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 - math.exp(-u * 9) * math.cos(u * 13); out = ease(prog(t, b - 0.22, b)) if b is not None else 0
    ctx.save(); ctx.translate((1 - k + out) * dx, (1 - k + out) * dy); fn(); ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=PLUM):
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = ctx.text_extents(s)[4] + size * 0.95; h = size * 1.5
    gq.rrect(ctx, x - tw / 2 + 3, y - h / 2 + 9, tw, h, h * .28); ctx.set_source_rgba(0, 0, 0, .32); ctx.fill()
    gq.rrect(ctx, x - tw / 2, y - h / 2, tw, h, h * .28); ctx.set_source_rgba(*fill, 1); ctx.fill(); st(ctx, s, x, y + size * 0.36, size, fg)
def stamp(ctx, s, x, y, size, col, t, a0, rot=-0.06, fg=CREAM):
    if t < a0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); z = 1 + 1.7 * (1 - eout(prog(t, a0, a0 + 0.2))); ctx.scale(z, z); tag(ctx, s, 0, 0, size, col, fg); ctx.restore()
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = ctx.text_extents(s)[4] + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*PLUM, 0.78 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
def drip(ctx, t, tc):
    """petróleo con borde dorado que chorrea desde arriba, tapa y se escurre hacia abajo"""
    u = (t - (tc - 0.30)) / 0.66
    if not 0 <= u <= 1: return
    a = ease(min(1, u / .46)); b = ease(max(0, (u - .54) / .46))
    off = lambda x, s: 150 * (.5 + .5 * math.sin(x * .011 + s)) + 90 * (.5 + .5 * math.sin(x * .027 + s * 2.3)) + 60 * math.sin(x * .05 + s)
    for c, d in ((MUST, 34), (TERRA, 14), (OIL, 0)):
        y1 = lambda x: -320 - d * 0 + a * (H + 420) + off(x, 1.0) * (1 - a * .2) + d; y0 = lambda x: -340 + b * (H + 480) + off(x, 4.0) * b - d
        ctx.new_path(); [ctx.line_to(x, y0(x)) for x in range(-20, W + 41, 20)]; [ctx.line_to(x, y1(x)) for x in range(W + 20, -41, -20)]; ctx.close_path(); ctx.set_source_rgba(*c, 1); ctx.fill()

# ------------------------------------------------ mapa
GEO = json.load(open(os.path.join(HERE, "cono_sur.json")))
class MV:
    def __init__(s, lon, lat, sc, cy=900): s.lon, s.lat, s.sc, s.cy = lon, lat, sc, cy
    def p(s, lo, la): return 540 + (lo - s.lon) * s.sc * 0.64, s.cy - (la - s.lat) * s.sc
def rings(ctx, mv, name, dy=0):
    ctx.new_path()
    for r in GEO[name]:
        ctx.new_sub_path(); [ctx.line_to(mv.p(*q)[0], mv.p(*q)[1] + dy) for q in r]; ctx.close_path()
SL = (-59.25, -49.26); ISN = (-59.0, -51.28)
def drop(ctx, x, y, s, col=OIL, rim=MUST):
    ctx.new_path(); ctx.move_to(x, y - s * 1.35); ctx.curve_to(x + s * .55, y - s * .5, x + s * .95, y - s * .1, x + s * .95, y + s * .35); ctx.arc(x, y + s * .35, s * .95, 0, math.pi); ctx.curve_to(x - s * .95, y - s * .1, x - s * .55, y - s * .5, x, y - s * 1.35); ctx.close_path()
    ctx.set_source_rgba(*rim, 1); ctx.set_line_width(s * .34); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); ctx.set_source_rgba(*col, 1); ctx.fill()
    ctx.save(); ctx.translate(x - s * .4, y + s * .35); ctx.rotate(.3); ctx.scale(.14, .36); ctx.new_path(); ctx.arc(0, 0, s, 0, 7); ctx.restore(); ctx.set_source_rgba(*MUST, .9); ctx.fill()
def seg_map(ctx, t):
    a0 = S[1]; L = OB - .05 - a0; z = ease(prog(t, a0 + .15, a0 + L * .55)); v = np.array([-63.6, -49.4, math.log(84)]) * (1 - z) + np.array([-59.1, -50.75, math.log(193 + 9 * (t - a0))]) * z; mv = MV(v[0], v[1], math.exp(v[2]))
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .10, .45, .50); g.add_color_stop_rgb(1, .05, .24, .33); ctx.set_source(g); ctx.paint()
    for k in range(5, 0, -1):   # profundidades alrededor de la costa (dibujo)
        for n in ("Argentina", "Falkland Is."): rings(ctx, mv, n); ctx.set_source_rgba(.35, .78, .74, .10); ctx.set_line_width(k * .36 * mv.sc); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    ctx.set_line_width(3)
    for j in range(24):
        for i in range(9):
            x = (i * 137 + (j % 2) * 68 + t * 22) % 1240 - 80; y = j * 82 + 6 * math.sin(t * 2 + i + j); ctx.new_path(); ctx.move_to(x, y); ctx.curve_to(x + 12, y - 10, x + 22, y - 10, x + 32, y); ctx.set_source_rgba(1, .96, .87, .13); ctx.stroke()
    for n, c in (("Argentina", (.93, .80, .55)), ("Chile", (.78, .50, .36)), ("Falkland Is.", (.96, .84, .60))):
        for dy, q in ((20, (.35, .15, .22)), (10, (.72, .32, .22)), (0, c)): rings(ctx, mv, n, dy * (1 + z * .6)); ctx.set_source_rgba(*q, 1); ctx.fill()
        rings(ctx, mv, n); ctx.set_source_rgba(*PLUM, .6); ctx.set_line_width(2.5); ctx.stroke()
    if z < .6: x, y = mv.p(-68.2, -46.2); st(ctx, "ARGENTINA", max(170, x), y, 46, PLUM, 1 - z / .6)
    x0, y0 = mv.p(*ISN); x1, y1 = mv.p(*SL); tl0 = a0 + L * .40; k = ease(prog(t, tl0, tl0 + .8))
    if z > .55: kk = popk(t, a0 + L * .42); x, y = mv.p(-59.1, -52.0); st(ctx, "ISLAS MALVINAS", 540, y + 160, 62, CREAM, kk, sh=True); st(ctx, "(Falkland) · las administra el Reino Unido y las reclama Argentina", 540, y + 203, 31, CREAM, kk, font=gq.FONT2, sh=True, maxw=940)
    if k > 0:
        ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k); ctx.set_dash([26, 16], -t * 40); ctx.set_source_rgba(*MUST, 1); ctx.set_line_width(10); ctx.stroke(); ctx.set_dash([])
        tag(ctx, f"{round(220 * k)} km", (x0 + x1) / 2 + 175, (y0 + y1) / 2 + 20, 62, MUST)
    for r in range(3):
        e = ((t * .8 + r / 3) % 1); ctx.new_path(); ctx.arc(x1, y1, 30 + 120 * e, 0, 7); ctx.set_source_rgba(*MUST, .6 * (1 - e)); ctx.set_line_width(7); ctx.stroke()
    scaled(ctx, x1, y1 + 60, bounce(t, a0 + .25), lambda: drop(ctx, x1, y1 + 5 * math.sin(t * 4), 34 + 22 * z))
    n = 300 * eout(prog(t, w(1, .14), w(1, .36)))
    slide(ctx, t, a0 - .05, None, 0, -460, lambda: (card(ctx, 80, 180, 920, 270), st(ctx, "SEA LION", 540, 262, 70, MUST), st(ctx, f"+{int(n)} millones", 540, 355, 100), st(ctx, "de barriles de petróleo (estimación)", 540, 405, 36, ROSE, font=gq.FONT2)))
    src(ctx, "Fuentes: Parlamento británico, dic. 2026 · Naciones Unidas, 28/11/2026", popk(t, a0 + .3))

# ------------------------------------------------ overlays sobre el 3D
def over_hook(ctx, t):
    n = 20
    def a1(): card(ctx, 60, 170, 960, 330); st(ctx, f"{n} AÑOS", 540, 330, 178, MUST); st(ctx, "DE CÁRCEL POR ESTO", 540, 432, 84)
    tv = w(0, .40)
    if t < tv: scaled(ctx, 540, 335, 1 + .06 * math.exp(-max(0, t - BAR - .22) * 8) * (t > BAR + .2), a1)
    def a2():
        card(ctx, 60, 170, 960, 330); st(ctx, "DIPUTADOS DE ARGENTINA · 16/12", 540, 236, 42, ROSE); k = eout(prog(t, tv + .1, tv + .9)); x, l = 110, 860; m = l * 138 / 248
        gq.rrect(ctx, x, 262, l, 96, 20); ctx.set_source_rgba(1, 1, 1, .10); ctx.fill(); gq.rrect(ctx, x, 262, max(40, m * k), 96, 20); ctx.set_source_rgba(*GREEN, 1); ctx.fill(); q = max(40, (l - m - 10) * k); gq.rrect(ctx, x + l - q, 262, q, 96, 20); ctx.set_source_rgba(*TERRA, 1); ctx.fill()
        if k > .6: st(ctx, f"SÍ {round(138 * k)}", x + m / 2, 333, 64); st(ctx, f"NO {round(110 * k)}", x + l - (l - m) / 2, 333, 64)
        st(ctx, "Falta que lo vote el Senado", 540, 428, 52, MUST)
    if t >= tv - .05: slide(ctx, t, tv - .05, None, 1000, 0, a2)
    if t < DV: stamp(ctx, "HASTA", 205, 180, 50, TERRA, t, -1, -.10) if t < tv else None
    if t > DV + .15:
        d = 2700 * ease(prog(t, DV - .15, S[1] - .3)); scaled(ctx, 540, 1290, bounce(t, DV + .15), lambda: tag(ctx, f"↓ {gq.fmt(round(d / 10) * 10)} m", 540, 1300, 104, MUST))
        stamp(ctx, "ACÁ ESTÁ", 540, 640, 84, TERRA, t, S[1] - .62, -.05)
    src(ctx, "Fuente: El Estratégico, 17/12/2026 · Recreación 3D", popk(t, .4))
def over_obel(ctx, t):
    o0, o1 = P["obel"]; n = 40 * ease(prog(t, o0, o1)); done = t > o1
    slide(ctx, t, OB, o1 + .05, 0, -460, lambda: (card(ctx, 80, 170, 920, 260), st(ctx, f"{gq.fmt(round(n * 67.5 / 10) * 10)} m", 540, 305, 140, MUST), st(ctx, "de profundidad", 540, 372, 50)))
    x, y, _ = SC.anchor(t, "obNow")
    if not done: tag(ctx, f"{max(1, round(n))}", min(max(x + 190, 250), 900), min(max(y, 540), 1280), 84, CREAM)
    else:
        a, b = SC.anchor(t, "obTop"), SC.anchor(t, "obBot"); xx = b[0] - 100; k = eout(prog(t, o1 + .15, o1 + .6)); ctx.new_path(); ctx.move_to(xx, a[1]); ctx.line_to(xx, a[1] + (b[1] - a[1]) * k); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(9); ctx.stroke()
        for y_ in (a[1], a[1] + (b[1] - a[1]) * k): ctx.new_path(); ctx.move_to(xx - 26, y_); ctx.line_to(xx + 26, y_); ctx.stroke()
        scaled(ctx, 640, 1000, bounce(t, o1 + .1), lambda: tag(ctx, "2.700 m", 720, 700, 120, MUST))
        scaled(ctx, 640, 1000, bounce(t, o1 + .2), lambda: tag(ctx, "40 OBELISCOS", 720, 850, 76, CREAM))
        scaled(ctx, 640, 1000, bounce(t, o1 + .35), lambda: tag(ctx, "a escala real", 720, 945, 44, TEAL, CREAM))
    src(ctx, "Obelisco de Buenos Aires: 67,5 m · Fuentes: Offshore Magazine, NS Energy", popk(t, OB + .2))
def over_wells(ctx, t):
    d0, d1 = P["drill"]; n = min(11, max(0, int(11 * prog(t, d0 - .4, d0 + .5) + .01)))
    def f():
        card(ctx, 80, 170, 920, 260); st(ctx, "¿CÓMO LO SACARÍAN?" if t < w(2, .2) else "UN BARCO FÁBRICA", 540, 275, 82, CREAM)
        st(ctx, f"+ {n} pozos submarinos" if t >= w(2, .2) else "todavía no empezaron", 540, 360, 66, MUST)
    slide(ctx, t, S[2] + .05, d1 - .75, 0, -460, f)
    if t < d0 + 1.2:
        x, y, _ = SC.anchor(t, "agua"); scaled(ctx, 860, 860, bounce(t, S[2] + .8), lambda: tag(ctx, "450 m de agua", 800, min(max(y, 620), 900), 44, TEAL, CREAM))
    if t > d1 - .45: scaled(ctx, 540, 800, bounce(t, d1 - .45), lambda: tag(ctx, "¡Y EL PETRÓLEO SUBE!", 540, 800, 70, MUST))
    src(ctx, "Plan de la fase 1 (Offshore Energy) · Dibujo esquemático", popk(t, S[2] + .3))
def over_pools(ctx, t):
    a, b = P["pools"]; n = 50000 * prog(t, a - .2, b); k = 0
    slide(ctx, t, PO, None, 0, -460, lambda: (card(ctx, 80, 170, 920, 260), st(ctx, gq.fmt(round(n / 100) * 100), 540, 305, 146, MUST), st(ctx, "barriles por día", 540, 374, 54)))
    for i in range(3):
        tt = a + (i + 1) * (b - a) / 3 - .12
        if t > tt: x, y, _ = SC.anchor(t, f"pool{i}"); scaled(ctx, x, y, bounce(t, tt), lambda: (ctx.new_path(), ctx.arc(x - 330, y, 62, 0, 7), ctx.set_source_rgba(*MUST, 1), ctx.fill(), st(ctx, str(i + 1), x - 330, y + 34, 96, PLUM)))
    if t > b - .1: scaled(ctx, 540, 1330, bounce(t, b - .1), lambda: tag(ctx, "PISCINAS OLÍMPICAS", 540, 1335, 66, CREAM))
    src(ctx, "Pico previsto · 7.950 m³ por día; piscina de 2.500 m³ (cálculo propio)", popk(t, PO + .2))
def over_tug(ctx, t):
    uk = t >= UK - .05; a0 = UK - .02 if uk else S[3] + .05
    def f():
        card(ctx, 60, 170, 960, 300); c = UKC if uk else ARG; gq.rrect(ctx, 100, 200, 880, 74, 18); ctx.set_source_rgba(*c, 1); ctx.fill(); st(ctx, "REINO UNIDO DICE" if uk else "ARGENTINA DICE", 540, 255, 52, CREAM if uk else PLUM)
        a, b = ("LOS ISLEÑOS TIENEN", "DERECHO A DECIDIR") if uk else ("ES ILEGÍTIMO:", "ZONA EN DISPUTA"); st(ctx, a, 540, 350, 66); st(ctx, b, 540, 424, 70, MUST)
    slide(ctx, t, a0, None, (1 if uk else -1) * 1000, 0, f)
    src(ctx, "Fuentes: Cancillería (La Nación, 1/12) · House of Commons Library", popk(t, S[3] + .2))
def over_court(ctx, t):
    a, b, c = P["votes"]; n = round(18 * prog(t, a, b + .1)); m = round(3 * prog(t, b + .1, c))
    def f():
        card(ctx, 60, 170, 960, 290); st(ctx, "¿FRENAR EL PROYECTO YA?", 540, 240, 56)
        for x, s, v, col in ((300, "NO", n, TERRA), (780, "SÍ", m, GREEN)): gq.rrect(ctx, x - 205, 270, 410, 140, 24); ctx.set_source_rgba(*col, 1); ctx.fill(); st(ctx, s, x - 95, 372, 84); st(ctx, str(v), x + 85, 385, 128, MUST if v == (18 if s == "NO" else 3) else CREAM)
    slide(ctx, t, S[4] + .05, None, 0, -480, f)
    if t < NO: scaled(ctx, 540, 1340, bounce(t, S[4] + .5), lambda: tag(ctx, "TRIBUNAL DEL MAR · 28/11", 540, 1340, 50, TEAL, CREAM))
    else: stamp(ctx, "NO DICE DE QUIÉN SON", 540, 1325, 72, PLUM, t, w(4, .78), -.03, MUST)
    src(ctx, "Fuente: Naciones Unidas, 28/11/2026 · El arbitraje sigue", popk(t, S[4] + .2))
def over_town(ctx, t):
    a, b = P["coins"]; n = 100000 * ease(prog(t, a + .15, b))
    if t < a - .1:
        k = round(3600 * (.3 + .7 * eout(prog(t, w(5, .10), w(5, .42)))) / 10) * 10
        slide(ctx, t, S[5] + .05, None, 0, -480, lambda: (card(ctx, 80, 170, 920, 270), st(ctx, gq.fmt(k), 540, 320, 160, MUST), st(ctx, "habitantes en las islas", 540, 388, 54)))
    else:
        scaled(ctx, 540, 305, 1 + .12 * math.exp(-(t - a + .1) * 8), lambda: (card(ctx, 60, 170, 960, 290), st(ctx, f"US$ {gq.fmt(round(n / 500) * 500)}", 540, 310, 136, MUST), st(ctx, "por habitante, en un año", 540, 372, 52), st(ctx, "impuestos y regalías para el gobierno local", 540, 416, 33, ROSE, font=gq.FONT2)))
    src(ctx, "Proyección de la empresa para 2034 (Financial Times) · £80.000", popk(t, a))
def over_end(ctx, t):
    a0 = S[6]; t1, t2, t3 = w(6, .56), w(6, .67), w(6, .81)
    def f():
        card(ctx, 60, 170, 960, 290)
        for x, s, s2, q in ((300, "SENADO", "falta votar", a0 + .25), (780, "21 DE MARZO", "podrían perforar", w(6, .24))):
            if t > q: scaled(ctx, x, 290, bounce(t, q), lambda: (gq.rrect(ctx, x - 215, 205, 430, 180, 24), ctx.set_source_rgba(*(TEAL if x < 500 else TERRA), 1), ctx.fill(), st(ctx, s, x, 290, 60, maxw=390), st(ctx, s2, x, 350, 44, MUST, maxw=390)))
    if t < t1 - .1: slide(ctx, t, a0 + .05, t1 - .1, 0, -480, f)
    else: slide(ctx, t, t1 - .1, None, 0, -480, lambda: (card(ctx, 60, 170, 960, 230), st(ctx, "¿VOS QUÉ HARÍAS?", 540, 310, 100, MUST)))
    for x, s, c, q in ((290, "SACARLO", MUST, t1), (790, "FRENARLO", TEAL, t2)):
        if t > q: scaled(ctx, x, 1245, bounce(t, q) * (1 + .03 * math.sin((t - q) * 6)), lambda: (gq.rrect(ctx, x - 221, 1168, 450, 170, 85), ctx.set_source_rgba(0, 0, 0, .35), ctx.fill(), gq.rrect(ctx, x - 225, 1155, 450, 170, 85), ctx.set_source_rgba(*c, 1), ctx.fill_preserve(), ctx.set_source_rgba(*CREAM, 1), ctx.set_line_width(9), ctx.stroke(), st(ctx, s, x, 1267, 74, PLUM if c == MUST else CREAM, maxw=390)))
    if t > t3: scaled(ctx, 540, 1390, bounce(t, t3), lambda: tag(ctx, "TE LEO EN LOS COMENTARIOS", 540, 1400, 48, CREAM))

TEND = S[6] + D[6] - 0.60
CUTS = [S[1], OB, S[2], PO, S[3], S[4], S[5], S[6]]; DRIPS = [S[1], S[2], S[4], S[5], S[6]]
BOOMS = [(BAR + .22, 16), (S[1] - .62, 6), (w(4, .78) + .1, 9)]
def push(arr, t, tc):
    """corte con empujón (los cortes que no llevan petróleo)"""
    u = abs(t - tc) / .12
    if u >= 1: return arr
    d = int(170 * (1 - u) ** 2 * (1 if t < tc else -1)); return np.ascontiguousarray(np.roll(arr, d, 0)) if d else arr
def frame(t):
    arr = np.full((H, W, 4), 255, np.uint8) if IS2D(t) else SC.frame_bgra(t)
    sf = gq.surface(arr); ctx = cairo.Context(sf); two = IS2D(t)
    f = over_hook if t < S[1] else seg_map if two else over_obel if t < S[2] else over_wells if t < PO - .05 else over_pools if t < S[3] else over_tug if t < S[4] else over_court if t < S[5] else over_town if t < S[6] else over_end
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *PLUM, 0); g.add_color_stop_rgba(0.35, *PLUM, 0.50); g.add_color_stop_rgba(1, *PLUM, 0.85)
    if two: f(ctx, t)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill()
    if not two: f(ctx, t)
    gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    for tc in DRIPS: drip(ctx, t, tc)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.6: a = amp * math.exp(-e * 6); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    return arr

if __name__ == "__main__":
    po = P["pools"]; dp = (po[1] - po[0]) / 3
    rk.run(frame, tl, OUT, "sealion", "Sea Lion",
           [("boom", BAR + .2, 0.6), ("whoosh", w(0, .40), 0.25), ("pop", w(0, .40) + .5, 0.2), ("whoosh", DV - .1, 0.32), ("riser", DV, 0.12), ("boom", S[1] - .62, 0.45), ("whoosh", S[1], 0.22), ("pop", S[1] + .25, 0.25), ("ding", w(1, .36), 0.2),
            ("whoosh", OB, 0.25), ("riser", P["obel"][1] - 1.7, 0.12), ("boom", P["obel"][1] + .1, 0.42), ("whoosh", S[2], 0.22), ("pop", S[2] + .8, 0.2), ("riser", P["drill"][1] - 2.0, 0.12), ("ding", P["drill"][1] - .4, 0.22),
            ("whoosh", PO, 0.28), ("pop", po[0] + dp, 0.28), ("pop", po[0] + 2 * dp, 0.28), ("ding", po[1] - .1, 0.22), ("whoosh", S[3], 0.25), ("whoosh", UK, 0.25),
            ("whoosh", S[4], 0.22), ("pop", P["votes"][0] + .1, 0.2), ("pop", P["votes"][1], 0.25), ("ding", P["votes"][2], 0.2), ("boom", w(4, .78), 0.45), ("whoosh", S[5], 0.22), ("riser", MO1 - 1.8, 0.12), ("boom", MO + .1, 0.3), ("ding", MO1, 0.24),
            ("whoosh", S[6], 0.22), ("pop", w(6, .24), 0.22), ("pop", w(6, .56), 0.28), ("pop", w(6, .67), 0.28), ("ding", w(6, .81), 0.18)],
           style="trap", seed=221,
           stills=[0.0, BAR + .5, w(0, .40) + .7, DV + .5, S[1] - .35, S[1] + .6, w(1, .30), w(1, .44), OB + .6, w(1, .7), w(1, .97), S[2] + .9, w(2, .36), w(2, .52), PO + .9, w(2, .97),
                   w(3, .2), w(3, .42), w(3, .65), w(3, .95), w(4, .12), w(4, .34), w(4, .56), w(4, .92), w(5, .12), w(5, .4), w(5, .7), w(5, .97), w(6, .3), w(6, .68), TEND - .1, TEND + 1.4])
