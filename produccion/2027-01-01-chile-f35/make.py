"""Reel 01/01/2027 21:41 — Chile se prepara para un caza de 5.ª generación (F-35). PARTE 3 de "Cazas de Sudamérica". Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "radar en la Patagonia": azul noche, verde radar, cian hielo, rojo y azul Chile, ámbar, blanco nieve
NIGHT = (.05, .09, .2); RAD = (.24, 1, .6); ICE = (.55, .88, 1); RED = (.84, .17, .12); CBL = (0, .22, .65); AMB = (1, .76, .1); SNOW = (.95, .97, 1)
YEL = AMB; CREAM = SNOW; INK = (.04, .06, .12); DK = (.02, .03, .07); WHT = (1, 1, 1); GRN = (.18, .72, .42)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=RAD)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=751, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 200); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("chilef35", TOTAL + 0.1, W, H, P)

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
SIDES = {"cl": ("CHILE", RED, WHT), "us": ("EE.UU.", CBL, WHT), "br": ("BRASIL", GRN, AMB), None: ("CAZAS", RAD, INK)}
def jetic(ctx, x, y, r, col, a=1.0):
    ctx.set_source_rgba(*col, a); ctx.move_to(x + r, y); ctx.line_to(x - r * .2, y - r * .22); ctx.line_to(x - r * .45, y - r * .95); ctx.line_to(x - r * .7, y - r * .95); ctx.line_to(x - r * .55, y - r * .2); ctx.line_to(x - r, y - r * .18); ctx.line_to(x - r * 1.05, y - r * .5); ctx.line_to(x - r * 1.2, y - r * .5)
    ctx.line_to(x - r * 1.15, y); ctx.line_to(x - r * 1.2, y + r * .5); ctx.line_to(x - r * 1.05, y + r * .5); ctx.line_to(x - r, y + r * .18); ctx.line_to(x - r * .55, y + r * .2); ctx.line_to(x - r * .7, y + r * .95); ctx.line_to(x - r * .45, y + r * .95); ctx.line_to(x - r * .2, y + r * .22); ctx.close_path(); ctx.fill()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=RAD, side=None):
    """cartel = VISOR HUD de cabina: vidrio azul noche, esquinas verdes de radar, escalera de horizonte a los costados, pestaña con el país; se enciende con un barrido de escaneo"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf = SIDES[side]
    k = 1 if still else eout(min(1, u / .28)); al = 1 if still else min(1, u / .08)
    ctx.save(); ctx.translate(540, y + h / 2); ctx.scale(1, .2 + .8 * k); ctx.translate(-540, -(y + h / 2))
    gq.rrect(ctx, x + 8, y + 14, w, h, 14); ctx.set_source_rgba(0, 0, 0, .45 * al); ctx.fill()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, .07, .14, .3, .93 * al); g.add_color_stop_rgba(1, .02, .05, .13, .93 * al)
    gq.rrect(ctx, x, y, w, h, 14); ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(*RAD, al); ctx.set_line_width(8); L = 60
    for (cx, cy, dx, dy) in ((x, y, 1, 1), (x + w, y, -1, 1), (x, y + h, 1, -1), (x + w, y + h, -1, -1)): ctx.move_to(cx + dx * L, cy); ctx.line_to(cx, cy); ctx.line_to(cx, cy + dy * L); ctx.stroke()
    ctx.set_line_width(3); ctx.set_source_rgba(*RAD, .55 * al)
    for j in range(5):
        yy = y + 50 + j * 45 + (t * 30 % 45); ww = 26 if j % 2 else 44
        if y + 30 < yy < y + h - 30: ctx.move_to(x + 20, yy); ctx.line_to(x + 20 + ww, yy); ctx.move_to(x + w - 20, yy); ctx.line_to(x + w - 20 - ww, yy)
    ctx.stroke()
    if not still and u < .45: sx = x + w * (u / .45); ctx.rectangle(sx - 6, y, 12, h); ctx.set_source_rgba(*RAD, .8); ctx.fill()
    ctx.select_font_face(gq.FONT); ctx.set_font_size(30); tw = ctx.text_extents(lab)[4] + 80
    gq.rrect(ctx, x + w - 60 - tw, y - 44, tw, 66, 14); ctx.set_source_rgba(*tc, al); ctx.fill_preserve(); ctx.set_source_rgba(*INK, al); ctx.set_line_width(5); ctx.stroke()
    jetic(ctx, x + w - 60 - tw + 34, y - 11, 16, tf, al); st(ctx, lab, x + w - 60 - tw / 2 + 14, y - 1, 30, tf, al, maxw=tw - 50)
    st(ctx, l1, 540, y + 92 + s1 * .36 * .95, s1 * .95, SNOW, al, maxw=840)
    st(ctx, l2, 540, y + 190 + s2 * .36 * .85, s2 * .85, c2, al, maxw=860)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un avioncito"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.5); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    ic = INK if fill in (YEL, SNOW, RAD, ICE, WHT) else SNOW
    jetic(ctx, x0 + size * 1.05, y, size * .42, ic)
    st(ctx, s, x + size * .45, y + size * 0.38, size, fg, maxw=tw - size * 2.2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, SNOW, k, font=gq.FONT2, maxw=1000)
# ---- transición BARRIDO DE RADAR: una cuña verde gira desde el centro y tapa la pantalla; del otro lado se abre girando
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .3
    if not -1 < u < 1: return
    R = 1400; a0 = -math.pi / 2 + (n % 4) * math.pi / 2
    if u < 0:
        k = eout(u + 1); ctx.move_to(540, 960); ctx.arc(540, 960, R, a0, a0 + 2 * math.pi * k); ctx.close_path(); ctx.set_source_rgba(*NIGHT, 1); ctx.fill()
        e = a0 + 2 * math.pi * k; ctx.move_to(540, 960); ctx.line_to(540 + R * math.cos(e), 960 + R * math.sin(e)); ctx.set_source_rgba(*RAD, 1); ctx.set_line_width(22); ctx.stroke()
        for r in (240, 480, 720): ctx.arc(540, 960, r, 0, 6.3); ctx.set_source_rgba(*RAD, .35 * k); ctx.set_line_width(4); ctx.stroke()
    else:
        k = eout(u); s0 = a0 + 2 * math.pi * k
        ctx.move_to(540, 960); ctx.arc(540, 960, R, s0, a0 + 2 * math.pi); ctx.close_path(); ctx.set_source_rgba(*NIGHT, 1); ctx.fill()
        ctx.move_to(540, 960); ctx.line_to(540 + R * math.cos(s0), 960 + R * math.sin(s0)); ctx.set_source_rgba(*RAD, 1 - u); ctx.set_line_width(22); ctx.stroke()
# ---- dentro de la frase: PING de radar (anillos verdes desde un punto, a los costados)
PINGS = [PREP, RADAR, F5, N1976, PUNTA, F16, FACH, QUINTA, DESC, F35, N92, CHILE4, CONT, OPC, CRIT, SI]
def pings(ctx, t):
    for j, tc in enumerate(PINGS):
        u = (t - tc) / .6
        if not 0 < u < 1: continue
        cx = 90 if j % 2 else W - 90; cy = 760 + (j * 97) % 380
        for q in range(3):
            r = 20 + 230 * eout(max(0, u - q * .12)); ctx.arc(cx, cy, r, 0, 6.3); ctx.set_source_rgba(*RAD, (1 - u) * .8); ctx.set_line_width(10 * (1 - u) + 2); ctx.stroke()
        ctx.arc(cx, cy, 12, 0, 6.3); ctx.set_source_rgba(*RAD, 1 - u); ctx.fill()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[6] + D[6] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))
def serie(ctx, t):
    if 3.3 < t < TEND:
        k = popk(t, 3.3); ctx.select_font_face(gq.FONT); ctx.set_font_size(30); s = "CAZAS DE SUDAMÉRICA · PARTE 3"; tw = ctx.text_extents(s)[4] + 40
        gq.rrect(ctx, 540 - tw / 2, 150, tw, 50, 25); ctx.set_source_rgba(*INK, .85 * k); ctx.fill(); st(ctx, s, 540, 186, 30, RAD, k)

def over0(ctx, t):
    if t < INVIS - .15: slab(ctx, t, -1, "CHILE SE PREPARA PARA", "EL CAZA INVISIBLE", 62, 118, still=True, c2=RAD, side="cl")
    elif t < PRIM - .15: slab(ctx, t, INVIS - .15, "CASI INVISIBLE", "AL RADAR", 66, 140, still=True, c2=RAD, side="cl")
    else: slab(ctx, t, PRIM - .15, "SERÍA EL PRIMERO", "DE SUDAMÉRICA", 62, 124, still=True, c2=AMB, side="cl")
    poptag(ctx, t, .5, "F-35 · 5.ª GENERACIÓN", 540, 1330, 44, RAD, b=RADAR)
    poptag(ctx, t, RADAR + .3, "LA PANTALLA NO LO VE", 540, 1330, 44, SNOW, b=PRIM)
    poptag(ctx, t, PRIM + .3, "NINGÚN PAÍS DE SUDAMÉRICA TIENE F-35", 540, 1330, 36, AMB)
    src(ctx, "FACh 30/10/2026 (Meganoticias) · ilustración: no hay compra firmada", popk(t, 1.2))
def over1(ctx, t):
    a = S[1]
    if t < LLEG - .2: slab(ctx, t, a + .02, "SUS CAZAS MÁS VIEJOS:", "F-5 TIGRE", 58, 136, side="cl")
    elif t < CUID - .2: slab(ctx, t, LLEG - .2, "LLEGARON EN", (f"{counter(2026, 1976, N1976 - .4, N1976 + .5, t)}" if t > N1976 - .4 else "…"), 62, 150, still=True, c2=AMB, side="cl")
    else: slab(ctx, t, CUID - .2, "CUIDAN EL EXTREMO SUR", "PUNTA ARENAS", 56, 124, still=True, c2=ICE, side="cl")
    poptag(ctx, t, F5 + .5, "UNA DOCENA EN SERVICIO", 540, 1330, 42, SNOW, b=N1976 + .4)
    poptag(ctx, t, N1976 + .5, "¡50 AÑOS! · RETIRO: 2030–2035", 540, 1330, 42, AMB)
    src(ctx, "BioBioChile 24/9/2026 · Aerocorner 20/11/2026 (FlightGlobal)", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < FACH - .25: slab(ctx, t, a + .02, "PERÚ Y ARGENTINA", "ELIGIERON EL F-16", 60, 112)
    else: slab(ctx, t, FACH - .25, "LA FUERZA AÉREA DE CHILE:", "«5.ª GENERACIÓN»", 50, 112, still=True, c2=RAD, side="cl")
    poptag(ctx, t, a + .9, "PARTES 1 Y 2: GRIPEN VS. F-16 · PERÚ", 540, 1330, 34, ICE, b=a + 2.7)
    poptag(ctx, t, QUINTA + .3, "SE PREPARA (DISCURSO DEL 30/10)", 540, 1330, 40, SNOW)
    src(ctx, "Meganoticias 30/10/2026 · BioBioChile 12/12/2026", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < ESTAM - .25: slab(ctx, t, a + .02, "EL EMBAJADOR DE EE.UU.", "NO DESCARTÓ EL F-35", 56, 100, side="us")
    else: slab(ctx, t, ESTAM - .25, "«EN CONVERSACIONES SOBRE", "TODAS LAS OPCIONES»", 48, 100, still=True, c2=RAD, side="us")
    poptag(ctx, t, EEUU + .2, "BRANDON JUDD, SEPTIEMBRE DE 2026", 540, 1330, 38, SNOW)
    src(ctx, "Meganoticias 8/9/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < CADA - .15: slab(ctx, t, a + .02, "¿LO MÁS LOCO?", "EL PRECIO", 62, 130)
    elif t < MEDIO - .3: slab(ctx, t, CADA - .15, "CADA F-35 CUESTA UNOS", f"US$ {counter(0, 92, N92 - .2, N92 + .7, t)} MILLONES", 56, 118, still=True, c2=AMB, side="us")
    else: slab(ctx, t, MEDIO - .3, "CHILE PASARÍA ADELANTE", "DE BRASIL", 56, 136, still=True, c2=AMB, side="br")
    poptag(ctx, t, N92 + .9, "PRECIO QUE PAGA EE.UU. (CON MOTOR)", 540, 1330, 36, SNOW, b=MEDIO - .3)
    poptag(ctx, t, CHILE4 + .2, "SEGÚN UN MEDIO MILITAR BRASILEÑO", 540, 1330, 38, SNOW, b=BRA + .1)
    poptag(ctx, t, BRA + .1, "BRASIL USA GRIPEN: MODERNOS, NO FURTIVOS", 540, 1330, 34, AMB)
    src(ctx, "Air & Space Forces 3/9/2026 (lotes 18–19) · Sociedade Militar, nov. 2026", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < OPC - .35: slab(ctx, t, a + .02, "PERO NO HAY", "CONTRATO", 64, 140, c2=RED, side="cl")
    elif t < CRIT - .2: slab(ctx, t, OPC - .35, "FUERZA AÉREA: «UNA OPCIÓN,", "NO LA ÚNICA»", 50, 120, still=True, c2=RAD, side="cl")
    else: slab(ctx, t, CRIT - .2, "CRÍTICOS: CON TANTO DESEMPLEO", "¿ES EL MOMENTO?", 46, 110, still=True, c2=AMB, side="cl")
    poptag(ctx, t, CONT + .4, "NI CANTIDAD NI FECHA", 540, 1330, 44, SNOW, b=OPC - .35)
    poptag(ctx, t, UNICA + .1, "TAMBIÉN ESTUDIAN MÁS F-16", 540, 1330, 42, SNOW, b=CRIT - .2)
    poptag(ctx, t, DESEM + .2, "COLUMNA EN EL MOSTRADOR (OCT. 2026)", 540, 1330, 36, SNOW)
    src(ctx, "24Horas 10/9/2026 (Gral. Zablah) · El Mostrador 4/10/2026", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEGU
    if u <= 0 or t > TEND: return
    tap = SEGU + .95; on = t > tap; cy = 820; s = bounce(t, SEGU) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GRN if on else RED), 1); ctx.fill_preserve(); ctx.set_source_rgba(*SNOW, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, SNOW, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: jetic(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 30 * q + 2, (RAD, SNOW, AMB)[i % 3], q)
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*SNOW, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*CBL, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > CARR - .1: scaled(ctx, 540, 1110, bounce(t, CARR - .1), lambda: tag(ctx, "LA CARRERA DE LOS CAZAS SIGUE", 540, 1110, 44, RAD))
def over6(ctx, t):
    a = S[6]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿CHILE NECESITA UN", "CAZA INVISIBLE?", 60, 112, c2=RAD, side="cl")
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=RAD)
    poptag(ctx, t, SI - .1, "¿SÍ O NO?", 540, 1330, 56, AMB, b=LEO)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, RAD, b=SEGU - .05); follow(ctx, t)

BOOMS = [(PREP, 3), (F5 + .35, 4), (CONT + .3, 5), (CHILE4, 3)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pings(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): sweepT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "swish", "tape", "slide", "glitch", "swish")[j - 1] if j > 1 else "swish", S[j] - .36, .2), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "chile-f35", "Chile y el caza invisible",
           cut + [E("impact", .05, .3), E("blip", .5, .22), E("glitch", INVIS, .26), E("glitch", INVIS + .33, .18), E("blip", RADAR, .24), E("pop", RADAR + .15, .22), E("sparkle", PRIM, .3), E("chime", SUD, .2)]
           + [E("pop", F5 + k * .06, .1) for k in range(12)] + [E("thump", F5 + .9, .2)] + [E("tick", N1976 - .4 + k * .08, .08) for k in range(10)] + [E("sparkle", N1976 + .5, .26), E("blip", PUNTA, .2)]
           + [E("pop", PERU, .24), E("pop", ARG, .22), E("glitch", FACH, .2), E("sparkle", QUINTA, .28)]
           + [E("slide", EMB, .2), E("click", DESC, .24), E("chime", F35, .24), E("pop", TODAS - .6, .18), E("pop", TODAS - .45, .18), E("pop", TODAS - .3, .18)]
           + [E("tape", LOCO, .18)] + [E("tick", N92 - .2 + k * .05, .08) for k in range(14)] + [E("thump", N92 + .8, .24), E("riser", MEDIO - .6, .16), E("swish", CHILE4, .28), E("sparkle", BRA, .24)]
           + [E("thump", CONT + .3, .32), E("slide", OPC, .2), E("pop", OPC + .12, .16), E("pop", OPC + .24, .16), E("blip", CRIT, .22), E("click", CRIT + .6, .2), E("click", CRIT + 1.2, .2)]
           + [E("pop", NEC, .22), E("chime", SI, .22), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", CARR - .1, .26)],
           style="trap", seed=751,
           stills=[0.0, 1.0, 2.0, INVIS + .4, RADAR + .5, PRIM + .4, S[1] + .5, F5 + .8, N1976 + .6, CUID + .4, S[2] + .5, ARG + .6, FACH + .4, QUINTA + .4, S[3] + .5, DESC + .4, F35 + .4, ESTAM + .4, S[4] + .5, N92 + 1.0, MEDIO - .1, CHILE4 + .8, BRA + .3, S[5] + .5, CONT + .6, OPC + .6, CRIT + .5, CRIT + 1.4, S[6] + .5, SI + .4, LEO + .4, SEGU + 1.3, CARR + .3, TEND + .9])
