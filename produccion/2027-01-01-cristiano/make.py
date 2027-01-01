"""Reel 01/01/2027 18:41 — El Cristiano: el cañón paraguayo hecho con campanas de iglesias que Brasil tiene en Río. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "bronce y campanario": bronce, bronce oscuro, verdín, azul colonial, rojo Paraguay, verde Brasil, amarillo, crema cal
BRZ = (.78, .5, .2); BRZ2 = (.45, .26, .09); VERD = (.35, .72, .6); BLU = (.16, .35, .66); RED = (.84, .17, .12); GRN = (.12, .6, .29); YEL = (1, .84, .12)
CREAM = (1, .96, .86); INK = (.09, .06, .04); DK = (.06, .04, .02); WHT = (1, 1, 1)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=VERD)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=741, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 200); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("cristiano", TOTAL + 0.1, W, H, P)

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
SIDES = {"br": ("BRASIL", GRN, YEL), "py": ("PARAGUAY", RED, WHT), None: ("EL CRISTIANO", BRZ2, CREAM)}
def bellic(ctx, x, y, r, col, a=1.0):
    ctx.set_source_rgba(*col, a); ctx.move_to(x - r, y + r * .8); ctx.curve_to(x - r * .8, y + r * .2, x - r * .7, y - r * .9, x, y - r * .95); ctx.curve_to(x + r * .7, y - r * .9, x + r * .8, y + r * .2, x + r, y + r * .8); ctx.close_path(); ctx.fill(); ctx.arc(x, y + r * .95, r * .22, 0, 6.3); ctx.fill()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=YEL, side=None):
    """cartel = PLACA DE BRONCE colgada de dos cadenas: baja desde arriba y se hamaca; remaches, borde biselado, pestaña con el país"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf = SIDES[side]
    k = 1 if still else eout(min(1, u / .3)); dy = 0 if still else -(1 - k) * 420; al = 1 if still else min(1, u / .1)
    rot = 0 if still else .06 * math.exp(-u * 4) * math.sin(u * 11)
    ctx.save(); ctx.translate(540, y + dy - 240); ctx.rotate(rot); ctx.translate(-540, -(y - 240))
    ctx.set_line_width(8); ctx.set_source_rgba(*INK, al)
    for cx in (x + 120, x + w - 120):
        for j in range(6): ctx.arc(cx, y - 230 + j * 38, 12, 0, 6.3); ctx.stroke()
    ctx.select_font_face(gq.FONT); ctx.set_font_size(30); tw = ctx.text_extents(lab)[4] + 80
    gq.rrect(ctx, x + 10, y + 16, w, h, 18); ctx.set_source_rgba(0, 0, 0, .5 * al); ctx.fill()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, .93, .68, .32, al); g.add_color_stop_rgba(.5, *BRZ, al); g.add_color_stop_rgba(1, *BRZ2, al)
    gq.rrect(ctx, x, y, w, h, 18); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*INK, al); ctx.set_line_width(7); ctx.stroke()
    gq.rrect(ctx, x + 18, y + 18, w - 36, h - 36, 12); ctx.set_source_rgba(1, .9, .6, .45 * al); ctx.set_line_width(4); ctx.stroke()
    for (px, py) in ((x + 38, y + 38), (x + w - 38, y + 38), (x + 38, y + h - 38), (x + w - 38, y + h - 38)): ctx.arc(px, py, 10, 0, 6.3); ctx.set_source_rgba(*BRZ2, al); ctx.fill(); ctx.arc(px - 3, py - 3, 4, 0, 6.3); ctx.set_source_rgba(1, .9, .6, al); ctx.fill()
    gq.rrect(ctx, x + w - 60 - tw, y - 44, tw, 66, 14); ctx.set_source_rgba(*tc, al); ctx.fill_preserve(); ctx.set_source_rgba(*INK, al); ctx.set_line_width(5); ctx.stroke()
    bellic(ctx, x + w - 60 - tw + 30, y - 12, 14, tf, al); st(ctx, lab, x + w - 60 - tw / 2 + 14, y - 1, 30, tf, al, maxw=tw - 50)
    st(ctx, l1, 540, y + 92 + s1 * .36 * .95, s1 * .95, CREAM, al, maxw=840)
    st(ctx, l2, 540, y + 190 + s2 * .36 * .85, s2 * .85, c2, al, maxw=860)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con campanita"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.5); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    ic = INK if fill in (YEL, CREAM, VERD, WHT) else CREAM
    bellic(ctx, x0 + size * .95, y - 2, size * .36, ic)
    st(ctx, s, x + size * .45, y + size * 0.38, size, fg, maxw=tw - size * 2.2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición CAMPANADA: anillos de bronce concéntricos que crecen desde una esquina y tapan la pantalla, y se abren desde el centro
def ringT(ctx, t, tc, n):
    u = (t - tc) / .3
    if not -1 < u < 1: return
    cx, cy = (0, 0) if n % 2 else (W, H)
    R = math.hypot(W, H) * 1.05
    cols = (BRZ, BRZ2, VERD, BRZ, CREAM)
    if u < 0:
        k = eout(u + 1)
        for i, c in enumerate(cols):
            r = R * k * (1 - i * .16)
            if r > 0: ctx.arc(cx, cy, r, 0, 6.3); ctx.set_source_rgba(*c, 1); ctx.fill()
    else:
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ro = R * eout(u)
        ctx.rectangle(0, 0, W, H); ctx.arc(540, 960, ro, 0, 6.3); ctx.set_source_rgba(*BRZ, 1); ctx.fill()
        ctx.arc(540, 960, ro, 0, 6.3); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(26 * (1 - u) + 2); ctx.stroke(); ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
# ---- dentro de la frase: ONDAS DE CAMPANADA (arcos dorados desde los costados)
DINGS = [GUARD, CAN, CAMP, CRIS, N12, TROP, MUS, PID, NO, LULA, INV, EMB, COMP, DEV, PATR, N1998, N2010, NUNCA, SI]
def dings(ctx, t):
    for j, tc in enumerate(DINGS):
        u = (t - tc) / .6
        if not 0 < u < 1: continue
        cx = 40 if j % 2 else W - 40
        for q in range(3):
            r = 40 + 360 * eout(max(0, u - q * .12))
            a0 = -0.9 if j % 2 else math.pi - 0.9 + 1.8 - 1.8
            ctx.arc(cx, 900, r, (-1.0 if j % 2 else math.pi - 1.0), (1.0 if j % 2 else math.pi + 1.0)); ctx.set_source_rgba(*(YEL if q % 2 else CREAM), (1 - u) * .8); ctx.set_line_width(12 * (1 - u) + 2); ctx.stroke()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[6] + D[6] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))

def over0(ctx, t):
    if t < PAR + .1: slab(ctx, t, -1, "BRASIL SE QUEDÓ", "UN CAÑÓN DE PARAGUAY", 64, 104, still=True, c2=YEL, side="br")
    else: slab(ctx, t, PAR + .1, "¡HECHO CON CAMPANAS", "DE IGLESIAS!", 64, 124, still=True, c2=YEL, side="py")
    poptag(ctx, t, N150 - .1, f"HACE MÁS DE {counter(0, 150, N150 - .1, N150 + .8, t)} AÑOS", 540, 1330, 44, YEL, b=PAR + .1)
    if t > CAMP: x, y = at("canA", t); poptag(ctx, t, CAMP, "BRONCE DE CAMPANAS", 540, 1330, 40, CREAM)
    src(ctx, "Última Hora 30/7/2026 · Museo Histórico Nacional (Río) · personajes inventados", popk(t, 1.2))
def over1(ctx, t):
    a = S[1]
    if t < PESA - .1: slab(ctx, t, a + .02, "SE LLAMA", "«EL CRISTIANO»", 60, 130)
    elif t < TROP - .2: slab(ctx, t, a + .02, "«EL CRISTIANO» PESA", f"{counter(1, 12, PESA - .1, N12 + .6, t)} TONELADAS", 56, 140)
    else: slab(ctx, t, TROP - .2, "TROPAS BRASILEÑAS SE LO", "LLEVARON EN LA GUERRA", 52, 96, still=True, c2=YEL, side="br")
    if N12 + .3 < t < TROP - .2: poptag(ctx, t, N12 + .3, "≈ 12 AUTOS CHICOS", 540, 1330, 44, YEL)
    poptag(ctx, t, GUER - .1, "GUERRA DE LA TRIPLE ALIANZA (1864–1870)", 540, 1330, 34, CREAM)
    src(ctx, "Última Hora 30/7/2026 · O Hoje 4/12/2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < PID - .2: slab(ctx, t, a + .02, "HOY ESTÁ EN UN MUSEO", "DE RÍO DE JANEIRO", 60, 116, c2=YEL, side="br")
    elif t < NO - .2: slab(ctx, t, PID - .2, "PARAGUAY LO PIDIÓ", f"EN {counter(1990, 2013, PID, N2013 + .5, t)}", 60, 140, still=True, c2=YEL, side="py")
    else: slab(ctx, t, NO - .2, "Y BRASIL DIJO:", "¡NO!", 64, 160, still=True, c2=RED, side="br")
    poptag(ctx, t, RIO + .3, "PATIO DE LOS CAÑONES", 540, 1330, 42, CREAM, b=PID - .2)
    src(ctx, "Museo Histórico Nacional · Última Hora 30/7/2026", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < PAR3 - .2: slab(ctx, t, a + .02, "LULA, EN JULIO: «PARAGUAY", "DECIDIÓ INVADIR BRASIL»", 50, 92, c2=YEL, side="br")
    else: slab(ctx, t, PAR3 - .2, "PARAGUAY LLAMÓ AL", "EMBAJADOR BRASILEÑO", 60, 98, still=True, c2=YEL, side="py")
    poptag(ctx, t, INV + .3, "«NO PODEMOS OLVIDAR»", 540, 1330, 44, CREAM, b=PAR3 - .2)
    poptag(ctx, t, EMB + .3, "Y MANDÓ UNA NOTA DE REPUDIO", 540, 1330, 40, YEL)
    src(ctx, "Metrópoles 31/8/2026 (discurso en São Paulo, julio de 2026)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < COMP - .2: slab(ctx, t, a + .02, "¿LO MÁS LOCO?", "EN DICIEMBRE…", 62, 140)
    else: slab(ctx, t, COMP - .2, "LULA SE COMPROMETIÓ", "A DEVOLVERLO", 60, 124, still=True, c2=YEL, side="py")
    poptag(ctx, t, DIC + .4, "SEGÚN EL PRESIDENTE DE PARAGUAY", 540, 1330, 38, CREAM, b=DEV)
    poptag(ctx, t, DEV + .1, "CUMBRE DEL MERCOSUR, MONTEVIDEO", 540, 1330, 38, YEL)
    src(ctx, "Pedro Alliana vía O Hoje y Gazeta do Povo, 4/12/2026", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < TRAM - .2: slab(ctx, t, a + .02, "PERO ES PATRIMONIO", f"PROTEGIDO DESDE {counter(1950, 1998, N1998 - .4, N1998 + .6, t) if t > N1998 - .4 else 1998}", 60, 104, c2=YEL, side="br")
    elif t < NUNCA - .2: slab(ctx, t, TRAM - .2, "EL TRÁMITE PARA SACARLO", "EMPEZÓ EN 2010…", 54, 112, still=True, c2=YEL, side="br")
    else: slab(ctx, t, NUNCA - .2, "…Y TODAVÍA", "NO TERMINÓ", 64, 140, still=True, c2=RED, side="br")
    poptag(ctx, t, N1998 + .5, "SI LULA DICE SÍ, IGUAL FALTAN TRÁMITES", 540, 1330, 34, CREAM, b=TRAM - .2)
    src(ctx, "Metrópoles 31/8/2026 · O Hoje 4/12/2026", popk(t, a + .4))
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
            if q > 0: bellic(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 26 * q + 2, (YEL, CREAM, BRZ)[i % 3], q)
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*BLU, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TODOS - .1: scaled(ctx, 540, 1110, bounce(t, TODOS - .1), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1110, 42, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿TIENE QUE VOLVER", "A PARAGUAY, SÍ O NO?", 60, 104, c2=YEL, side="py")
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=YEL)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(CAN, 4), (NO, 6), (EMB, 4), (PATR, 5)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); dings(ctx, t); FS[i](ctx, t)
    for j in range(1, NS): ringT(ctx, t, S[j] - .04, j - 1)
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
    cut = [x for j in range(1, NS) for x in (E(("chime", "swish", "tape", "slide", "glitch", "swish")[j - 1], S[j] - .36, .2), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "cristiano", "El Cristiano, el cañón de Paraguay",
           cut + [E("chime", .05, .3), E("thump", .4, .28), E("chime", 1.0, .22), E("thump", 1.15, .24), E("chime", 1.75, .22), E("thump", 1.9, .24)] + [E("tick", N150 - .1 + k * .07, .08) for k in range(12)]
           + [E("impact", CAN, .2), E("pop", PAR + .1, .24), E("chime", CAMP, .26), E("sparkle", IGL, .26)]
           + [E("sparkle", CRIS, .22)] + [E("pop", N12 - .25 + k * .09, .12) for k in range(12)] + [E("slide", TROP, .2), E("thump", LLEV, .22)]
           + [E("swish", MUS, .2), E("blip", RIO + .3, .2), E("slide", PID, .2)] + [E("tick", PID + k * .09, .08) for k in range(10)] + [E("thump", NO, .34)]
           + [E("pop", LULA, .2), E("glitch", INV, .22), E("blip", PAR3 - .3, .22), E("tick", PAR3 - .2, .14), E("tick", PAR3, .14), E("pop", EMB, .26)]
           + [E("tape", LOCO, .18), E("pop", DIC + .4, .2), E("chime", COMP, .24), E("sparkle", DEV, .26)]
           + [E("thump", PATR, .3), E("tick", N1998, .14), E("slide", TRAM, .2)] + [E("thump", TRAM + k * .12, .1) for k in range(8)] + [E("tape", N2010 + .2, .18), E("glitch", NUNCA, .22)]
           + [E("pop", VOLV, .24), E("chime", SI, .22), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", TODOS - .1, .26)],
           style="afro", seed=741,
           stills=[0.0, 1.0, 2.5, CAN + .4, PAR + .5, IGL + .5, S[1] + .5, N12 + .8, TROP + .4, GUER + .5, S[2] + .5, RIO + .5, N2013 + .4, NO + .5, S[3] + .5, INV + .5, PAR3 + .4, EMB + .5, S[4] + .5, DIC + .5, COMP + .4, DEV + .5, S[5] + .5, N1998 + .6, TRAM + .5, N2010 + .9, NUNCA + .5, S[6] + .5, SI + .4, LEO + .4, SEGU + 1.3, TODOS + .3, TEND + .9])
