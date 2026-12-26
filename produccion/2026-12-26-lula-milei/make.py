"""Reel 26/12/2026 — Argentina–Brasil: Lula invitó a Villarruel a su asunción (5/1/2027) y dejó afuera a Milei. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "gala verde y oro": esmeralda, dorado, crema, celeste, coral, rojo alfombra, tinta
EM = (.06, .54, .37); EM2 = (.04, .36, .25); GOLD = (.95, .76, .31); GOLD2 = (.66, .45, .11); CREAM = (1, .96, .86); CEL = (.45, .75, .94); CORAL = (1, .44, .38)
RED = (.89, .23, .29); INK = (.08, .12, .18); WHITE = (1, 1, 1); DK = (.03, .10, .08)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=GOLD)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=591, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 140, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("lulamilei", TOTAL + 0.1, W, H, P)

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
def bowtie(ctx, cx, cy, r, col):
    ctx.save(); ctx.translate(cx, cy)
    for q in (-1, 1): ctx.move_to(0, 0); ctx.line_to(q * r, -r * .6); ctx.line_to(q * r, r * .6); ctx.close_path()
    ctx.set_source_rgba(*col, 1); ctx.fill(); ctx.arc(0, 0, r * .28, 0, 6.3); ctx.set_source_rgba(*GOLD2, 1); ctx.fill(); ctx.restore()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=EM):
    """cartel = TARJETA DE INVITACIÓN: crema con doble borde dorado, esquinas con adorno y moño esmeralda arriba; se abre como una tarjeta (escala vertical) con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 232, 980, 280
    k = 1 if still else eout(min(1, u / .26)); sy = max(.02, k) * (1 if still else 1 + .08 * math.exp(-max(0, u - .26) * 8) * math.sin(max(0, u - .26) * 24))
    ctx.save(); ctx.translate(540, y + h / 2); ctx.scale(1, sy); ctx.translate(-540, -(y + h / 2))
    gq.rrect(ctx, x + 10, y + 16, w, h, 18); ctx.set_source_rgba(0, 0, 0, .42); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*CREAM, 1); ctx.fill()
    gq.rrect(ctx, x + 12, y + 12, w - 24, h - 24, 12); ctx.set_source_rgba(*GOLD, 1); ctx.set_line_width(8); ctx.stroke()
    gq.rrect(ctx, x + 28, y + 28, w - 56, h - 56, 8); ctx.set_source_rgba(*GOLD2, .8); ctx.set_line_width(2.5); ctx.stroke()
    for cx_, cy_ in ((x + 28, y + 28), (x + w - 28, y + 28), (x + 28, y + h - 28), (x + w - 28, y + h - 28)): ctx.arc(cx_, cy_, 9, 0, 6.3); ctx.set_source_rgba(*GOLD, 1); ctx.fill()
    bowtie(ctx, 540, y + 6, 40, EM)
    st(ctx, l1, 540, y + 98 + s1 * .36 * .95, s1 * .95, INK, maxw=860)
    st(ctx, l2, 540, y + 200 + s2 * .36 * .9, s2 * .9, c2, maxw=880)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = PULSERA VIP: píldora con talón troquelado a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.55; tw = min(980, ctx.text_extents(s)[4] + size * 1.9); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 6, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .38); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.set_dash([7, 7]); ctx.move_to(x0 + size * .95, y0 + 6); ctx.line_to(x0 + size * .95, y0 + h - 6); ctx.set_source_rgba(*INK, .6); ctx.set_line_width(3); ctx.stroke(); ctx.set_dash([])
    ctx.arc(x0 + size * .5, y, size * .16, 0, 6.3); ctx.set_source_rgba(*INK, .7); ctx.fill()
    st(ctx, s, x + size * .4, y + size * 0.37, size, fg, maxw=tw - size * 1.6)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición ALFOMBRA ROJA: franja roja con bordes dorados que cruza en diagonal, con postes y soga
def carpetT(ctx, t, tc, n):
    u = (t - tc) / .36
    if not -1 < u < 1: return
    c = eout(u + 1) if u < 0 else 1 - ease(u); d = 1 if n % 2 == 0 else -1
    ctx.save(); ctx.translate(540, 960); ctx.rotate(.5 * d); hw = 1500 * c
    ctx.rectangle(-1300, -hw, 2600, 2 * hw); ctx.set_source_rgba(*(RED if n % 2 == 0 else EM), 1); ctx.fill()
    for q in (-1, 1): ctx.rectangle(-1300, q * hw - (0 if q > 0 else 0) - 14, 2600, 28); ctx.set_source_rgba(*GOLD, 1); ctx.fill()
    if c > .5:
        for j in range(-6, 7):
            xx = j * 200 + (t * 300) % 200; ctx.arc(xx, -260, 26, 0, 6.3); ctx.set_source_rgba(*GOLD, 1); ctx.fill(); ctx.rectangle(xx - 9, -260, 18, 200); ctx.fill()
        ctx.move_to(-1300, -230)
        for xx in range(-1300, 1301, 100): ctx.line_to(xx, -230 + 50 * abs(math.sin((xx + t * 300) / 200 * math.pi)))
        ctx.set_source_rgba(.62, .12, .17, 1); ctx.set_line_width(14); ctx.stroke()
        st(ctx, ("VIP", "ASUNCIÓN", "5 ENE 2027")[n % 3], 0, 80, 110, GOLD)
    ctx.restore()
# ---- dentro de la frase: CONFETI dorado que estalla del centro
ADV = [VICE - .2, AFU - .2, M24 - .2, M80 - .2, LAD - .2, RET - .2, TOM - .2, EEUU - .2, LIN - .2, KIC - .2, NOP - .2, CAN - .2]
def conf(ctx, x, y, s, rot, al, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.rectangle(-s, -s * .45, 2 * s, .9 * s); ctx.set_source_rgba(*col, al); ctx.fill(); ctx.restore()
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for k in range(14):
            a = k * .449 + tc; r = 120 + 760 * eout(u); conf(ctx, 540 + math.cos(a) * r, 960 + math.sin(a) * r * 1.3 + 200 * u * u, 16 + 7 * (k % 3), a + u * 6, (1 - u) * .95, (GOLD, EM, CEL, CORAL)[k % 4])
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[7] + D[7] + .05

def over0(ctx, t):
    slab(ctx, t, -1, "BRASIL INVITÓ A LA VICE ARGENTINA", "¿Y A MILEI? NO", 50, 112, still=True, c2=RED)
    poptag(ctx, t, .3, "ARGENTINA VS. BRASIL", 540, 590, 40, CEL, b=VICE + .5)
    if t > VICE + .5: x, y = at("vi", t); poptag(ctx, t, VICE + .5, "VICE: VILLARRUEL", x + 30, cy_(y - 110), 38, CORAL, WHITE, b=AFU - .1)
    poptag(ctx, t, ASU - .1, "ASUNCIÓN DE LULA: 5 DE ENERO", 540, 650, 38, GOLD, b=AFU - .1)
    if t > AFU: x, y = at("pr", t); poptag(ctx, t, AFU, "EL PRESIDENTE, AFUERA", 540, 650, 44, RED, WHITE)
    src(ctx, "Ámbito (vía UOL) y Perfil, 21–22/12/2026", popk(t, .9))
def over1(ctx, t):
    a = S[1]
    if t < M24 - .25: slab(ctx, t, a + .02, "¿POR QUÉ IMPORTA?", "SON SOCIOS", 62, 120)
    elif t < M80 - .25: slab(ctx, t, M24 - .25, "COMERCIO EN 10 MESES", "US$ 24.000 M", 58, 124, c2=GOLD2)
    else: slab(ctx, t, M80 - .25, "ES DECIR, POR DÍA:", "US$ 80 M", 60, 130, c2=EM)
    poptag(ctx, t, DIEZ, "ENERO–OCTUBRE 2026", 540, 650, 40, CEL)
    src(ctx, "INDEC vía Perfil 22/12/2026 (exportaciones + importaciones) · por día: cálculo propio", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < LAD - .25: slab(ctx, t, a + .02, "MILEI APOYÓ", "AL RIVAL DE LULA", 62, 112, c2=EM)
    elif t < RET - .25: slab(ctx, t, LAD - .25, "Y LO LLAMÓ", "«LADRÓN»", 62, 130, c2=RED)
    else: slab(ctx, t, RET - .25, "BRASIL RETIRÓ", "A SU EMBAJADOR", 62, 116, c2=EM)
    if RIV < t < LAD - .3: poptag(ctx, t, RIV, "FLÁVIO BOLSONARO (PERDIÓ EN OCTUBRE)", 540, 1320, 34, GOLD)
    if t > RET + .4: x, y = at("amb", t); poptag(ctx, t, RET + .4, "EMBAJADOR", x, cy_(y - 120), 38, CREAM)
    src(ctx, "Infobae 25/12/2026 · Hoy Día 22/12/2026", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < TOM - .25: slab(ctx, t, a + .02, "OCTUBRE:", "LULA GANÓ", 62, 130, c2=EM)
    else: slab(ctx, t, TOM - .25, "EL GOBIERNO DE MILEI", "SOLO «TOMÓ NOTA»", 58, 108, c2=RED)
    poptag(ctx, t, OCT, "4.º MANDATO", 540, 650, 40, GOLD, b=TOM - .3)
    src(ctx, "Infobae 25/12/2026 (balotaje del 25/10)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < LIN - .25: slab(ctx, t, a + .02, "CUMBRE DEL MERCOSUR", "MONTEVIDEO, 4/12", 56, 108, c2=EM)
    else: slab(ctx, t, LIN - .25, "LULA:", "«LÍNEA ROJA»", 62, 130, c2=RED)
    if t > EEUU: x, y = at("deal", t); poptag(ctx, t, EEUU, "ACUERDO AR–EE.UU. (FEBRERO)", 540, cy_(y + 140), 38, CREAM, b=LIN - .3)
    if t > LIN + .2: poptag(ctx, t, LIN + .2, "ACUERDOS POR FUERA DEL BLOQUE", 540, 650, 38, GOLD)
    src(ctx, "Infobae 25/12/2026 · 69.ª Cumbre del Mercosur", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < NOP - .25: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "LA LISTA", 62, 130, c2=GOLD2)
    else: slab(ctx, t, NOP - .25, "PERO NO", "AL PRESIDENTE", 62, 120, c2=RED)
    src(ctx, "Ámbito 21/12/2026 (vía UOL) · también Massa, Duhalde y A. Fernández", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < CAN - .25: slab(ctx, t, a + .02, "MILEI:", "«NINGÚN INTERÉS»", 62, 118, c2=CEL)
    else: slab(ctx, t, CAN - .25, "SU CANCILLER, QUIRNO:", "NO AYUDA A LA RELACIÓN", 54, 92, c2=EM)
    poptag(ctx, t, a + .6, "«NO TENGO NINGÚN INTERÉS EN QUE ME INVITE»", 540, 1320, 32, CREAM, b=CAN - .3)
    src(ctx, "Milei a CNN en Español · Quirno: «no conduce a la mejora de relaciones» (Hoy Día 22/12)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEGU
    if u <= 0 or t > TEND: return
    tap = SEGU + .95; on = t > tap; cy = 820; s = bounce(t, SEGU) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(EM if on else GOLD), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CREAM if on else INK, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(16):
            a_ = i * .393; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: conf(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 22 * q + 1, a_ + t * 4, q, (GOLD, CEL, CORAL, CREAM)[i % 4])
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*EM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > CINCO: scaled(ctx, 540, 1110, bounce(t, CINCO), lambda: tag(ctx, "EL 5 DE ENERO TE CUENTO QUIÉN FUE", 540, 1110, 42, GOLD))
def over7(ctx, t):
    a = S[7]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿VILLARRUEL TIENE QUE IR?", "¿SÍ O NO?", 56, 120, c2=RED)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND, c2=EM)
    if t < SEGU:
        poptag(ctx, t, SINO - .1, "SÍ", 300, 1180, 64, EM, WHITE)
        poptag(ctx, t, SINO + .15, "NO", 780, 1180, 64, RED, WHITE)
        poptag(ctx, t, a + .3, "TODAVÍA NO CONFIRMÓ", 540, 650, 38, CREAM, b=LEO)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, GOLD, b=SEGU - .05); follow(ctx, t)

BOOMS = [(a_ + .05, 8) for a_ in (P["land"], NOP)]
FS = [over0, over1, over2, over3, over4, over5, over6, over7]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t)
    for j in range(1, NS): carpetT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "EL 5 DE ENERO, QUIÉN FUE", 540, 1330, 44, GOLD))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "tape", "swish", "slide", "tape", "swish")[j - 1], S[j] - .36, .24), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "lulamilei", "Lula invitó a Villarruel y no a Milei",
           cut + [E("sparkle", .05, .2), E("slide", .3, .18), E("thump", P["land"], .3), E("chime", VICE + .5, .2), E("tape", AFU, .22), E("glitch", PRES, .24)]
           + [E("click", DIEZ, .2)] + [E("tick", M24 - .1 + k * .07, .12) for k in range(14)] + [E("thump", M80 - .1, .26), E("pop", M80 + .1, .2)]
           + [E("pop", RIV, .2), E("impact", LAD - .05, .26), E("slide", RET, .2), E("thump", RET + 1.3, .22)]
           + [E("sparkle", GAN, .26), E("pop", OCT, .2), E("click", TOM, .22)]
           + [E("blip", MER, .2), E("slide", ACU, .2), E("pop", EEUU, .2), E("glitch", LIN - .1, .26), E("sweep_down", LIN + .3, .18)]
           + [E("tick", CRI, .2), E("tick", MAC, .2), E("tick", KIC, .2), E("tick", INVI, .2), E("boom", NOP, .3)]
           + [E("pop", S[6] + .6, .2), E("click", CAN, .22)]
           + [E("pop", SINO - .1, .22), E("pop", SINO + .15, .22), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("chime", CINCO, .24), E("pop", TEND + .25, .26)],
           style="electro", seed=591,
           stills=[0.0, 1.0, VICE + .8, AFU + .4, PRES + .5, S[1] + .5, M24 + .8, M80 + .4, S[2] + .5, RIV + .4, LAD + .4, RET + .9, S[3] + .5, TOM + .5, S[4] + .5, EEUU + .4, LIN + .4, S[5] + .5, KIC + .3, NOP + .4, S[6] + .6, CAN + .4, S[7] + .5, SINO + .4, LEO + .4, SEGU + .5, SEGU + 1.3, CINCO + .4, TEND + .2, TEND + .9])
