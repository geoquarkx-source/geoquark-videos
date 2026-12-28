"""Reel 27/12/2026 — Milla 200: más de 300 pesqueros extranjeros esperan el calamar en el borde del mar argentino. Video suelto. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "noche de poteros": azul medianoche, turquesa nocturno, blanco reflector, coral calamar, amarillo boya, celeste Argentina
MID = (.07, .11, .24); TQ = (.12, .55, .62); LAMP = (1, .98, .88); CORAL = (1, .44, .37); BUOY = (1, .79, .16); CEL = (.45, .73, .93); RED = (.88, .22, .18); NAVY = (.11, .17, .32)
INK = (.07, .1, .17); CREAM = (1, .96, .88); DK = (.03, .05, .12); YEL = BUOY; ORG = (1, .54, .12); GRN = (.24, .75, .42); FOAM = (.9, 1, .98); SLATE = NAVY; SBL = CEL
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=BUOY)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=651, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (170, 120, 50); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("milla", TOTAL + 0.1, W, H, P)

def st(ctx, s, x, y, size, col=INK, a=1.0, font=None, anchor="c", maxw=860):
    ctx.select_font_face(font or gq.FONT); ctx.set_font_size(size); size *= min(1, maxw / max(1, ctx.text_extents(s)[4]))
    text(ctx, s, x, y, size, (*col, a), font=font or gq.FONT, anchor=anchor, shadow=False)
def popk(t, a, b=None, d=0.3):
    k = eout(prog(t, a, a + d))
    if b is not None: k *= 1 - ease(prog(t, b - 0.2, b))
    return k
def bounce(t, a):
    u = t - a
    if u <= 0: return 0.02
    return 1 + 0.25 * math.exp(-u * 7) * math.sin(u * 22) if u > 0.12 else max(0.02, eout(u / 0.12))
def scaled(ctx, x, y, s, fn): ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(-x, -y); fn(); ctx.restore()

def stripes(ctx, x, y, w, h, c1=BUOY, c2=INK, sw=46):
    ctx.save(); gq.rrect(ctx, x, y, w, h, 26); ctx.clip(); ctx.set_source_rgba(*c1, 1); ctx.paint()
    for i in range(-4, int(w / sw) + 6):
        xx = x + i * sw * 2; ctx.move_to(xx, y + h); ctx.line_to(xx + sw, y + h); ctx.line_to(xx + sw + h * .45, y); ctx.line_to(xx + h * .45, y); ctx.close_path(); ctx.set_source_rgba(*c2, 1); ctx.fill()
    ctx.restore()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=RED, tab=None):
    """cartel = BOYA DE SEÑALIZACIÓN: panel crema con borde de franjas amarillas y negras, colgado de una soga; baja y se balancea como péndulo"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 290
    k = 1 if still else eout(min(1, u / .3)); dy = -(1 - k) * 520
    ang = 0 if still else .09 * math.exp(-u * 3.2) * math.sin(u * 9)
    ctx.save(); ctx.translate(540, 60 + dy); ctx.rotate(ang); ctx.translate(-540, -60)
    for q in (-1, 1):
        ctx.move_to(540 + q * 300, y + 6); ctx.line_to(540 + q * 60, 60); ctx.set_source_rgba(.95, .9, .78, 1); ctx.set_line_width(9); ctx.stroke()
    gq.rrect(ctx, x + 12, y + 18, w, h, 26); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    stripes(ctx, x, y, w, h); gq.rrect(ctx, x + 22, y + 22, w - 44, h - 44, 18); ctx.set_source_rgba(*CREAM, 1); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    for q in (-1, 1): ctx.arc(540 + q * 300, y + 8, 14, 0, 6.3); ctx.set_source_rgba(*MID, 1); ctx.fill()
    if tab:
        lab, tc, tf = tab; ctx.select_font_face(gq.FONT); ctx.set_font_size(32); tw = ctx.text_extents(lab)[4] + 60
        gq.rrect(ctx, 540 - tw / 2, y + h - 30, tw, 66, 14); ctx.set_source_rgba(*tc, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke(); st(ctx, lab, 540, y + h + 14, 32, tf, maxw=tw - 30)
    st(ctx, l1, 540, y + 92 + s1 * .36 * .95, s1 * .95, INK, maxw=880)
    st(ctx, l2, 540, y + 186 + s2 * .36 * .85, s2 * .85, c2, maxw=890)
    ctx.restore()
AR = ("ZONA ARGENTINA", CEL, INK); HS = ("ALTA MAR", RED, CREAM)
def hook(ctx, t):
    """gancho: boya con '+300 BARCOS EXTRANJEROS' (contador) y 'ESPERAN EN EL BORDE DEL MAR ARGENTINO'"""
    n = 300
    sz = bounce(t, BORDE - .25) if t > BORDE - .25 else 1
    x, y, w, h = 50, 250, 980, 300
    for q in (-1, 1):
        ctx.move_to(540 + q * 300, y + 6); ctx.line_to(540 + q * 60, 60); ctx.set_source_rgba(.95, .9, .78, 1); ctx.set_line_width(9); ctx.stroke()
    gq.rrect(ctx, x + 12, y + 18, w, h, 26); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    stripes(ctx, x, y, w, h); gq.rrect(ctx, x + 22, y + 22, w - 44, h - 44, 18); ctx.set_source_rgba(*CREAM, 1); ctx.fill(); gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    scaled(ctx, 540, y + 100, 1 + .04 * math.sin(t * 7), lambda: st(ctx, f"+{n} BARCOS EXTRANJEROS", 540, y + 118, 82, RED, maxw=880))
    scaled(ctx, 540, y + 220, sz, lambda: st(ctx, "ESPERAN FRENTE A ARGENTINA", 540, y + 238, 66, INK, maxw=880))
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un calamarcito"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, r = x0 + size * .85, size * .32; ic = CORAL if fill not in (CORAL, RED) else CREAM
    ctx.save(); ctx.translate(bx, y); ctx.rotate(-1.57); ctx.move_to(-r * 1.6, 0); ctx.line_to(r * .2, -r); ctx.line_to(r * .2, r); ctx.close_path(); ctx.set_source_rgba(*ic, 1); ctx.fill()
    for k in range(4): ctx.move_to(r * .2, (k - 1.5) * r * .5); ctx.line_to(r * 1.4, (k - 1.5) * r * .7); ctx.set_line_width(size * .08); ctx.stroke()
    ctx.restore(); st(ctx, s, x + size * .4, y + size * 0.38, size, fg, maxw=tw - size * 2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición TINTA DE CALAMAR: manchas azul tinta que crecen desde una esquina y se retiran
def inkT(ctx, t, tc, n):
    u = (t - tc) / .32
    if not -1 < u < 1: return
    k = 1 - abs(u); cx, cy = ((0, 0), (W, H), (W, 0), (0, H))[n % 4]
    blobs = [(0, 0, 1.0), (.35, .2, .7), (.2, .45, .8), (.55, .5, .65), (.7, .25, .6), (.4, .75, .7), (.8, .7, .75), (.15, .85, .6), (.9, .1, .55)]
    for i, (bx, by, r) in enumerate(blobs):
        px = cx + (1 if cx == 0 else -1) * bx * W; py = cy + (1 if cy == 0 else -1) * by * H
        rr = r * 1250 * eout(min(1, k * 1.6 + .05 - i * .04))
        if rr <= 0: continue
        ctx.arc(px, py, rr, 0, 6.3); ctx.set_source_rgba(*((.06, .08, .2), (.12, .14, .3), (.04, .05, .14))[i % 3], .98); ctx.fill()
    for i in range(10):
        a = i * .63 + n; rr = 900 * k + 120
        ctx.arc(540 + math.cos(a) * rr * .8, 960 + math.sin(a) * rr, 40 * k + 6, 0, 6.3); ctx.set_source_rgba(.1, .12, .28, .9 * k); ctx.fill()
# ---- dentro de la frase: HACES DE REFLECTOR que barren
ADV = [BAR - .1, NAV, ENE - .1, CAL2, N276 - .1, N55 - .1, ALTA - .1, CTRL - .1, MULT - .1, PLATA - .1, MITAD - .1, DOCE - .1, N53 - .1, LUCES - .1]
def pulse(ctx, t):
    for j, tc in enumerate(ADV):
        u = (t - tc) / .6
        if not 0 < u < 1: continue
        sd = 1 if j % 2 else -1; ang = sd * (-.6 + 1.2 * eout(u)); ox, oy = (540 - sd * 620, 1500)
        ctx.save(); ctx.translate(ox, oy); ctx.rotate(-1.57 + ang + sd * .5)
        g = cairo.LinearGradient(0, 0, 1700, 0); g.add_color_stop_rgba(0, *LAMP, .55 * (1 - u)); g.add_color_stop_rgba(1, *LAMP, 0)
        ctx.move_to(0, 0); ctx.line_to(1700, -190); ctx.line_to(1700, 190); ctx.close_path(); ctx.set_source(g); ctx.fill(); ctx.restore()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[7] + D[7] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))

def over0(ctx, t):
    hook(ctx, t)
    if t > .05: x, y = at("loA", t); poptag(ctx, t, .05, "PREFECTURA (ARG.)", x, 1300, 38, CEL)
    if t > BAR: x, y = at("potA", t); poptag(ctx, t, BAR, "POTERO: PESCA CALAMAR CON LUZ", 560, 690, 36, LAMP)
    if t > NAV: x, y = at("byA", t); poptag(ctx, t, NAV, "LÍMITE: MILLA 200", 330, 800, 40, BUOY, b=S[1])
    src(ctx, "Pescare 25/12/2026: más de 330 extranjeros fuera de la milla 200", popk(t, .9))
def over1(ctx, t):
    a = S[1]
    if t < CAL2 - .3: slab(ctx, t, a + .02, "8 DE ENERO:", "ABRE EL CALAMAR", 66, 120, c2=CORAL)
    else: slab(ctx, t, CAL2 - .3, "Y EL CALAMAR", "NO CONOCE FRONTERAS", 62, 100, c2=CORAL, still=True)
    if t > a + .3: x, y = at("argB", t); poptag(ctx, t, a + .3, "ARGENTINA", x, cy_(y), 42, CEL)
    if t > CAL2: x, y = at("cloudB", t); poptag(ctx, t, CAL2, "LA FLOTA (PARALELO 46)", x, cy_(y + 120), 38, LAMP)
    src(ctx, "Pescare / La Opinión Austral, 21-25/12/2026 · línea aproximada", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < N55 - .25: slab(ctx, t, a + .02, "LA PREFECTURA CONTÓ", f"{counter(120, 276, N276 - .3, N276 + .9, t)} BARCOS", 62, 126, c2=NAVY, tab=AR)
    else: slab(ctx, t, N55 - .25, "+55 EN UNA SEMANA", f"{counter(221, 276, N55 - .1, N55 + 1.3, t)} BARCOS", 62, 126, c2=ORG, still=True, tab=AR)
    if t > PREF + .6: x, y = at("plC", t); poptag(ctx, t, PREF + .6, "PATRULLA AÉREA", x, cy_(y + 120), 38, CEL, b=N55 - .3)
    if t > N55 + .3: poptag(ctx, t, N55 + .3, "+55 NUEVOS", 540, 1330, 46, BUOY)
    src(ctx, "Prefectura Naval, relevamiento del 18/12/2026 (vía Pescare)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < ALTA - .25: slab(ctx, t, a + .02, "DEL OTRO LADO", "DE LA MILLA 200…", 64, 112, c2=NAVY)
    elif t < ARGT - .2: slab(ctx, t, ALTA - .25, "EMPIEZA", "ALTA MAR", 64, 150, c2=RED, still=True, tab=HS)
    else: slab(ctx, t, ARGT - .2, "AHÍ ARGENTINA", "NO TIENE CONTROL", 64, 112, c2=RED, still=True, tab=HS)
    if t > ARGT + .4: x, y = at("wallD", t); poptag(ctx, t, ARGT + .4, "¡LA MULTA REBOTA!", x, cy_(y - 40), 42, CORAL, CREAM)
    src(ctx, "Subsecretario de Pesca J. A. López Cazorla, La Opinión Austral 21/12/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < MULT - .25: slab(ctx, t, a + .02, "SI ENTRAN,", "¡SÍ!", 66, 150, c2=GRN, tab=AR)
    elif t < PLATA - .25: slab(ctx, t, MULT - .25, "ESTE AÑO COBRÓ", f"{counter(1, 6, MULT - .1, MULT + 1.9, t)} MULTAS", 62, 136, c2=RED, still=True, tab=AR)
    else: slab(ctx, t, PLATA - .25, "6 MULTAS POR MÁS DE", "$ 5.300 MILLONES", 58, 118, c2=GRN, still=True, tab=AR)
    if t > PLATA + .3: x, y = at("stE", t); poptag(ctx, t, PLATA + .3, "PESOS ARGENTINOS", x, cy_(y - 40), 38, BUOY)
    src(ctx, "López Cazorla, La Opinión Austral 21/12/2026 (multas cobradas en 2026)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < MITAD - .25: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "BARCOS CHINOS EN CHILE", 62, 98, c2=RED)
    elif t < DOCE - .25: slab(ctx, t, MITAD - .25, "MÁS DE LA MITAD", "APAGÓ SU RASTREO", 64, 112, c2=RED, still=True)
    else: slab(ctx, t, DOCE - .25, "133 DE 237 BARCOS:", "12 HORAS O MÁS", 60, 124, c2=NAVY, still=True)
    if t > CHILE: poptag(ctx, t, CHILE, "BALIZA = SU POSICIÓN", 540, 640, 40, GRN, CREAM, b=MITAD - .2)
    if t > APAGO: x, y = at("gridF", t); poptag(ctx, t, APAGO, "¿DÓNDE ESTÁN?", x, cy_(y - 80), 46, CORAL, CREAM)
    src(ctx, "ALPESCAS con datos de Global Fishing Watch (iProfesional 10/12/2026)", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < ENTRAR - .25: slab(ctx, t, a + .02, "HACE UN AÑO:", "UN TEMPORAL", 64, 130, c2=NAVY)
    elif t < LUCES - .25: slab(ctx, t, ENTRAR - .25, "ARGENTINA DEJÓ ENTRAR", "A 53 BARCOS CHINOS", 56, 104, c2=RED, still=True, tab=AR)
    else: slab(ctx, t, LUCES - .25, "LUCES APAGADAS Y", "PROHIBIDO PESCAR", 60, 108, c2=RED, still=True, tab=AR)
    if t > TEMP + .2: poptag(ctx, t, TEMP + .2, "OLAS DE MÁS DE 4 METROS", 540, 1330, 42, CEL, b=LUCES - .2)
    if t > LUCES + .3: x, y = at("beG", t); poptag(ctx, t, LUCES + .3, "RASTREO ENCENDIDO", 330, 690, 38, GRN, CREAM)
    src(ctx, "Prefectura Naval, 1 al 4/1/2026 (Pescare 31/12/2025)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEGU
    if u <= 0 or t > TEND: return
    tap = SEGU + .95; on = t > tap; cy = 820; s = bounce(t, SEGU) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GRN if on else RED), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CREAM, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 26 * q + 1, 0, 6.3); ctx.set_source_rgba(*((YEL, FOAM, ORG)[i % 3]), q); ctx.fill()
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*SLATE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > CONF - .2: scaled(ctx, 540, 1110, bounce(t, CONF - .2), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1110, 46, YEL))
def over7(ctx, t):
    a = S[7]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿HAY QUE CONTROLAR", "MÁS ALLÁ DE LA 200?", 60, 108, c2=NAVY)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=NAVY)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(CTRL, 6), (TEMP, 8)]
FS = [over0, over1, over2, over3, over4, over5, over6, over7]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t)
    for j in range(1, NS): inkT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 44, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "slide", "tape", "slide", "glitch", "tape", "slide")[j - 1], S[j] - .36, .2), E("blip", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "milla", "Milla 200 barcos extranjeros",
           cut + [E("sparkle", .12, .14), E("tick", TRES, .14)] + [E("tick", .2 + k * .12, .08) for k in range(0, 24, 2)] + [E("sparkle", BAR, .24), E("pop", NAV, .2), E("splash" if False else "swish", ESP, .2), E("thump", BORDE - .2, .24)]
           + [E("thump", CAL, .26), E("pop", CAL2, .2), E("swish", FRON, .2)]
           + [E("glitch", PREF + .4, .12)] + [E("tick", N276 - .3 + k * .07, .1) for k in range(14)] + [E("pop", N55, .22)] + [E("blip", N55 + k * .15, .1) for k in range(8)]
           + [E("swish", MILLA, .2), E("slide", ALTA, .2), E("click", ARGT, .2), E("thump", ARGT + .35, .26), E("impact", CTRL, .16)]
           + [E("chime", ENTRAN, .2)] + [E("thump", MULT + k * .35, .2) for k in range(6)] + [E("sparkle", PLATA, .24)] + [E("tick", PLATA + k * .12, .1) for k in range(12)]
           + [E("swish", LOCO, .2), E("click", CHILE, .2)] + [E("glitch", MITAD + k * .22, .1) for k in range(0, 10, 2)] + [E("thump", DOCE, .24)]
           + [E("boom", TEMP, .16), E("swish", ENTRAR, .2), E("pop", N53, .22), E("tape", LUCES, .2), E("click", PROH, .24)]
           + [E("pop", CTRL7, .24), E("pop", CTRL7 + .5, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", CONF - .2, .26), E("pop", TEND + .25, .26)],
           style="synthwave", seed=651,
           stills=[0.0, 1.0, BAR + .4, NAV + .3, BORDE + .3, S[1] + .5, CAL + .3, CAL2 + .5, S[2] + .5, N276 + .5, N55 + .8, S[3] + .5, ALTA + .4, ARGT + .7, S[4] + .5, MULT + 1.0, PLATA + .8, S[5] + .5, MITAD + .8, DOCE + .4, S[6] + .5, ENTRAR + .4, LUCES + .5, PROH + .4, S[7] + .5, LEO + .4, SEGU + .5, SEGU + 1.3, TEND + .9])
