"""Reel 27/12/2026 — Sudamérica elige bando en el cielo: Gripen suecos (Brasil, Colombia) vs. F-16 de EE.UU. (Argentina, Perú). Video suelto. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "cielo de exhibición": azul y amarillo sueco, rojo y azul marino EE.UU., gris metal, celeste cielo, menta, crema
SBL = (.04, .36, .66); SYE = (1, .8, 0); RED = (.85, .19, .17); NAVY = (.12, .18, .37); MET = (.78, .82, .86); MET2 = (.6, .65, .71); SKY = (.45, .78, .96); MINT = (.37, .83, .69)
INK = (.08, .1, .15); CREAM = (1, .96, .88); DK = (.03, .06, .12); YEL = SYE; ORG = SYE; GRN = (.13, .63, .42); FOAM = (.9, 1, .98); SLATE = NAVY
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=SYE)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=641, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (170, 120, 50); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("cazas", TOTAL + 0.1, W, H, P)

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
SIDES = {"se": ("BANDO SUECO", SBL, SYE, -1), "us": ("BANDO EE.UU.", NAVY, CREAM, 1), None: ("SUDAMÉRICA · CIELO", SKY, INK, -1)}
def plate(ctx, x, y, w, h, fill=MET):
    """placa de fuselaje: esquinas cortadas + remaches"""
    c = 34; ctx.move_to(x + c, y); ctx.line_to(x + w, y); ctx.line_to(x + w, y + h - c); ctx.line_to(x + w - c, y + h); ctx.line_to(x, y + h); ctx.line_to(x, y + c); ctx.close_path()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=RED, side=None):
    """cartel = PLACA DE FUSELAJE metálica con remaches y pestaña del bando; entra en diagonal como un jet, con estela, y se asienta"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf, sd = SIDES[side]
    k = 1 if still else eout(min(1, u / .26)); dx = 0 if still else sd * (1 - k) * 1200; dy = 0 if still else -(1 - k) * 260
    ctx.save(); ctx.translate(dx, dy)
    if not still and u < .45:
        q = 1 - u / .45
        for i in range(3): ctx.rectangle(x - sd * 300 if sd > 0 else x + w, y + 60 + i * 70, 300 * q, 14); ctx.set_source_rgba(1, 1, 1, .7 * q); ctx.fill()
    plate(ctx, x + 12, y + 16, w, h); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    ctx.select_font_face(gq.FONT); ctx.set_font_size(32); tw = ctx.text_extents(lab)[4] + 60; tx = x + 40 if sd < 0 else x + w - 40 - tw
    gq.rrect(ctx, tx, y - 52, tw, 80, 14); ctx.set_source_rgba(*tc, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, lab, tx + tw / 2, y - 14, 32, tf, maxw=tw - 30)
    plate(ctx, x, y, w, h); g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, .9, .93, .96); g.add_color_stop_rgb(1, *MET); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    for i in range(14): ctx.arc(x + 50 + i * 68, y + 18, 5, 0, 6.3); ctx.arc(x + 50 + i * 68, y + h - 18, 5, 0, 6.3); ctx.set_source_rgba(*MET2, 1); ctx.fill()
    ctx.rectangle(x, y + h / 2 - 2, 14, 4)
    st(ctx, l1, 540, y + 84 + s1 * .36 * .95, s1 * .95, INK, maxw=900)
    st(ctx, l2, 540, y + 178 + s2 * .36 * .85, s2 * .85, c2, maxw=920)
    ctx.restore()
def hook(ctx, t):
    """gancho: placa partida en diagonal: izquierda azul sueca CAZAS SUECOS, derecha roja CAZAS DE EE.UU., VS en el medio; arriba la pestaña SUDAMÉRICA SE PARTE EN 2"""
    x, y, w, h = 50, 250, 980, 300; on2 = t > EEUU0 - .3; s2 = bounce(t, EEUU0 - .3) if on2 else 1; s1 = bounce(t, SUE - .2) if t > SUE - .2 else 1
    ctx.select_font_face(gq.FONT); ctx.set_font_size(46); lab = "SUDAMÉRICA SE PARTE EN 2"; tw = ctx.text_extents(lab)[4] + 70
    gq.rrect(ctx, 540 - tw / 2, y - 78, tw, 96, 18); ctx.set_source_rgba(*SYE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke(); st(ctx, lab, 540, y - 13, 46, INK, maxw=tw - 30)
    plate(ctx, x + 12, y + 16, w, h); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    ctx.save(); plate(ctx, x, y, w, h); ctx.clip()
    ctx.move_to(x, y); ctx.line_to(x + w * .56, y); ctx.line_to(x + w * .44, y + h); ctx.line_to(x, y + h); ctx.close_path(); ctx.set_source_rgba(*SBL, 1); ctx.fill()
    ctx.move_to(x + w * .56, y); ctx.line_to(x + w, y); ctx.line_to(x + w, y + h); ctx.line_to(x + w * .44, y + h); ctx.close_path(); ctx.set_source_rgba(*(RED if on2 else (.55, .32, .32)), 1); ctx.fill()
    ctx.move_to(x + w * .56, y); ctx.line_to(x + w * .44, y + h); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(10); ctx.stroke(); ctx.restore()
    plate(ctx, x, y, w, h); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke()
    scaled(ctx, 285, y + 150, s1, lambda: (st(ctx, "CAZAS", 285, y + 110, 64, CREAM, maxw=400), st(ctx, "SUECOS", 285, y + 225, 100, SYE, maxw=420)))
    scaled(ctx, 800, y + 150, s2, lambda: (st(ctx, "CAZAS DE", 800, y + 110, 64, CREAM, maxw=400), st(ctx, "EE.UU.", 800, y + 225, 104, CREAM if on2 else (.8, .7, .7), maxw=420)))
    ctx.arc(540, y + h / 2, 62, 0, 6.3); ctx.set_source_rgba(*INK, 1); ctx.fill(); st(ctx, "VS", 540, y + h / 2 + 22, 60, SYE, maxw=100)
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un avioncito"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, r = x0 + size * .85, size * .42; ic = INK if fill in (SYE, CREAM, MET, SKY, MINT) else CREAM
    ctx.move_to(bx + r, y); ctx.line_to(bx - r * .6, y - r); ctx.line_to(bx - r * .25, y); ctx.line_to(bx - r * .6, y + r); ctx.close_path(); ctx.set_source_rgba(*ic, 1); ctx.fill()
    st(ctx, s, x + size * .4, y + size * 0.38, size, fg, maxw=tw - size * 2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición ESTELA: dos estelas gruesas (azul-amarilla y roja-blanca) que barren en diagonal y tapan el corte
def trailT(ctx, t, tc, n):
    u = (t - tc) / .3
    if not -1 < u < 1: return
    ctx.save(); ctx.translate(540, 960); ctx.rotate(-.5 if n % 2 else .5)
    for k, (c1, c2) in enumerate([(SBL, SYE), (RED, CREAM)]):
        off = (u * 2.2 + (k - .5) * .5) * 1400; wd = 1500
        ctx.rectangle(off - wd / 2, -1400 + k * 1400, wd, 1400); ctx.set_source_rgba(*c1, .97); ctx.fill()
        for i in range(4): ctx.rectangle(off - wd / 2 + 120 + i * 330, -1400 + k * 1400, 60, 1400); ctx.set_source_rgba(*c2, .9); ctx.fill()
    ctx.restore()
# ---- dentro de la frase: CHEVRONES de velocidad que cruzan
ADV = [SUE - .2, EEUU0 - .2, FIRMO - .1, D16, N52 - .1, D17 - .1, GANO - .1, V24 - .1, LLEG - .1, P24 - .1, NUE - .1, UNO - .1, DIEZ - .1, UNICA - .1]
def pulse(ctx, t):
    for j, tc in enumerate(ADV):
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        sd = 1 if j % 2 else -1
        for k in range(5):
            xx = 540 + sd * (-700 + 1600 * eout(u) - k * 90); yy = 720 + k * 0; s = 60
            ctx.move_to(xx - sd * s * .5, yy - s); ctx.line_to(xx + sd * s * .5, yy); ctx.line_to(xx - sd * s * .5, yy + s); ctx.set_line_width(22); ctx.set_source_rgba(*((SYE, CREAM, SKY)[k % 3]), (1 - u) * .85); ctx.stroke()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[7] + D[7] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))

def over0(ctx, t):
    hook(ctx, t)
    if t > .05: x, y = at("gA", t); poptag(ctx, t, .05, "GRIPEN (SUECIA)", x, cy_(y - 110), 40, SYE)
    if t > .35: x, y = at("fA", t); poptag(ctx, t, .35, "F-16 (EE.UU.)", x, cy_(y + 120), 40, CREAM)
    if t > SUE: x, y = at("brA", t); poptag(ctx, t, SUE, "BRASIL", x, cy_(y), 44, SBL, CREAM)
    if t > SUE + .25: x, y = at("coA", t); poptag(ctx, t, SUE + .25, "COLOMBIA", x, cy_(y), 40, SBL, CREAM)
    if t > EEUU0: x, y = at("arA", t); poptag(ctx, t, EEUU0, "ARGENTINA", x, cy_(y), 44, RED, CREAM)
    if t > EEUU0 + .25: x, y = at("peA", t); poptag(ctx, t, EEUU0 + .25, "PERÚ", x, cy_(y), 40, RED, CREAM)
    src(ctx, "Saab 18/12/2026 · El Peruano 7/12/2026 · La Capital 2/10/2026", popk(t, .9))
def over1(ctx, t):
    a = S[1]
    if t < D16 - .2: slab(ctx, t, a + .02, "18 DE DICIEMBRE:", "BRASIL FIRMÓ", 64, 120, c2=SBL, side="se")
    elif t < N52 - .25: slab(ctx, t, D16 - .2, "BRASIL COMPRA", "+16 GRIPEN", 64, 132, c2=SBL, side="se", still=True)
    else: slab(ctx, t, N52 - .25, "SU FLOTA PASA DE 36 A", f"{counter(36, 52, N52 - .2, N52 + .8, t)} CAZAS", 58, 132, c2=SBL, side="se", still=True)
    if FIRMO < t: x, y = at("docB", t); poptag(ctx, t, FIRMO, "~US$ 2.100 MILLONES", x - 60, cy_(y - 120), 40, SYE, b=N52 - .2)
    if t > N52 + .2: poptag(ctx, t, N52 + .2, "ENTREGAS HASTA 2036", 540, 1330, 42, CREAM)
    src(ctx, "Saab vía The Aviationist, 19/12/2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < D17 - .2: slab(ctx, t, a + .02, "COLOMBIA TAMBIÉN", "ELIGIÓ EL SUECO", 62, 112, c2=SBL, side="se")
    elif t < GANO - .25: slab(ctx, t, D17 - .2, "COLOMBIA COMPRÓ", "17 GRIPEN", 64, 132, c2=SBL, side="se", still=True)
    else: slab(ctx, t, GANO - .25, "LE GANÓ A UNA OFERTA", "DE F-16 DE EE.UU.", 58, 108, c2=RED, side="se", still=True)
    if t > a + .4: x, y = at("gC", t); poptag(ctx, t, a + .4, "GRIPEN", x, cy_(y - 110), 42, SYE)
    if t > a + .7: x, y = at("fC", t); poptag(ctx, t, a + .7, "F-16", x, cy_(y - 110), 42, CREAM)
    if t > GANO + .4: poptag(ctx, t, GANO + .4, "FIRMADO EN NOV. 2025", 540, 1330, 42, SYE)
    src(ctx, "Breaking Defense, 14/11/2025 (€ 3.100 M)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < V24 - .2: slab(ctx, t, a + .02, "DEL OTRO LADO:", "ARGENTINA", 64, 136, c2=RED, side="us")
    elif t < DIN - .25: slab(ctx, t, V24 - .2, "COMPRÓ 24 F-16", "USADOS", 64, 140, c2=RED, side="us", still=True)
    elif t < LLEG - .25: slab(ctx, t, DIN - .25, "24 F-16 USADOS", "DE DINAMARCA", 62, 128, c2=RED, side="us", still=True)
    else: slab(ctx, t, LLEG - .25, "YA LLEGARON", f"{counter(0, 12, LLEG - .2, DOCE + .3, t)} DE 24", 64, 140, c2=RED, side="us", still=True)
    if t > DIN: x, y = at("dkD", t); poptag(ctx, t, DIN, "BANDERA DANESA EN LA COLA", x, cy_(y - 90), 38, CREAM, b=LLEG - .2)
    if t > LLEG + .3: x, y = at("slD", t); poptag(ctx, t, LLEG + .3, "FALTAN 12", x, cy_(y - 60), 42, SYE)
    poptag(ctx, t, V24 + .5, "US$ 301 MILLONES POR LOS 24", 540, 1330, 40, CREAM, b=LLEG)
    src(ctx, "La Capital (Mar del Plata) 2/10/2026 · Rio Times 26/12/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < NUE - .25: slab(ctx, t, a + .02, "PERÚ CERRÓ SU PEDIDO:", "24 F-16", 60, 140, c2=RED, side="us")
    else: slab(ctx, t, NUE - .25, "24 F-16 BLOCK 70", "¡PERO NUEVOS!", 60, 132, c2=RED, side="us", still=True)
    if t > NUE + .3: poptag(ctx, t, NUE + .3, "2.º LOTE: ENTREGAS DESDE 2031", 540, 1330, 40, CREAM)
    src(ctx, "El Peruano, 7/12/2026 (segundo lote de 12)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < UNO - .25: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "DIVIDIENDO CADA CONTRATO", 62, 96, c2=RED)
    elif t < DIEZ - .3: slab(ctx, t, UNO - .25, "1 GRIPEN NUEVO (BRASIL)", "~US$ 131 M", 56, 136, c2=SBL, side="se", still=True)
    else: slab(ctx, t, DIEZ - .3, "10 F-16 USADOS (ARGENTINA)", "~US$ 125 M", 54, 136, c2=RED, side="us", still=True)
    if t > UNO + .4: x, y = at("gF", t); poptag(ctx, t, UNO + .4, "1 NUEVO", x, cy_(y - 120), 42, SYE)
    if t > DIEZ: x, y = at("fF", t); poptag(ctx, t, DIEZ, "10 USADOS", x, cy_(y - 120), 42, CREAM)
    src(ctx, "Cálculo: US$ 2.100 M ÷ 16 · US$ 301 M ÷ 24 (contratos completos)", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < UNICA - .25: slab(ctx, t, a + .02, "LOS NUEVOS GRIPEN", "SE ARMAN EN BRASIL", 62, 110, c2=GRN, side="se")
    else: slab(ctx, t, UNICA - .25, "LA ÚNICA LÍNEA", "FUERA DE SUECIA", 64, 124, c2=SBL, side="se", still=True)
    t0 = ARMAN - .9
    for n, lab, k in [("wingG", "ALA DELTA", t0 + .1), ("canG", "CANARDS", t0 + .5), ("tailG", "COLA", t0 + .9)]:
        if k < t < UNICA - .3: x, y = at(n, t); poptag(ctx, t, k, lab, x, cy_(y + (60 if n == "wingG" else -70)), 40, CREAM)
    if t > UNICA + .2: poptag(ctx, t, UNICA + .2, "EMBRAER · SÃO PAULO", 540, 1330, 42, SYE)
    src(ctx, "The Aviationist 19/12/2026 (planta de Gavião Peixoto)", popk(t, a + .4))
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
    if t > TODOS - .2: scaled(ctx, 540, 1110, bounce(t, TODOS - .2), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1110, 46, YEL))
def over7(ctx, t):
    a = S[7]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿VOS CUÁL ELEGIRÍAS?", "¿GRIPEN O F-16?", 62, 116, c2=SBL)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=SBL)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(N52, 7), (GANO, 8)]
FS = [over0, over1, over2, over3, over4, over5, over6, over7]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t)
    for j in range(1, NS): trailT(ctx, t, S[j] - .04, j - 1)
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
    rk.run(frame, tl, OUT, "cazas", "Sudamerica Gripen vs F-16",
           cut + [E("blip", .15, .2), E("swish", DOS, .2), E("thump", CIELO, .24), E("pop", SUE, .22), E("pop", EEUU0, .22), E("impact", EEUU0 + .05, .16)]
           + [E("click", DIC, .2), E("slide", FIRMO, .2), E("tick", FIRMO + .3, .15)] + [E("thump", D16 + k * .09, .1) for k in range(0, 16, 3)] + [E("tick", N52 - .2 + k * .06, .1) for k in range(16)] + [E("impact", N52, .18)]
           + [E("swish", SUECO, .2), E("pop", D17, .22), E("riser_short", GANO - .5, .14), E("boom", GANO, .18), E("chime", GANO + .4, .2)]
           + [E("swish", ARG, .2)] + [E("thump", S[3] + .8 + k * .32, .12) for k in range(0, 12, 2)] + [E("pop", DIN, .2)] + [E("tick", LLEG - .2 + k * .07, .12) for k in range(12)] + [E("thump", DOCE, .26)]
           + [E("click", PERU, .2), E("thump", P24, .22), E("sparkle", NUE, .26), E("chime", NUE + .1, .18)]
           + [E("swish", LOCO, .2), E("click", DIV, .2), E("thump", UNO + .9, .28), E("tick", UNO + .4, .14)] + [E("tick", DIEZ + k * .06, .1) for k in range(12)] + [E("impact", DIEZ + .5, .16)]
           + [E("thump", ARMAN - 1.5 + k * .4, .18) for k in range(6)] + [E("sparkle", UNICA, .24)]
           + [E("pop", ELEG, .24), E("pop", ELEG + .35, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", TODOS - .2, .26), E("pop", TEND + .25, .26)],
           style="electro", seed=641,
           stills=[0.0, 1.0, CIELO + .3, SUE + .4, EEUU0 + .6, S[1] + .5, FIRMO + .5, D16 + .7, N52 + .9, S[2] + .5, D17 + .3, GANO + .8, S[3] + .5, V24 + .5, DIN + .4, LLEG + .6, S[4] + .5, NUE + .5, S[5] + .5, UNO + .6, DIEZ + .4, S[6] + .5, ARMAN, UNICA + .4, S[7] + .5, LEO + .4, SEGU + .5, SEGU + 1.3, TEND + .9])
