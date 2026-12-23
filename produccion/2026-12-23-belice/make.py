"""Reel 23/12/2026 — Guatemala dice que medio Belice es suyo... por una carretera que nunca se hizo (video suelto). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "quetzal y caribe": verde quetzal, escarlata, turquesa caribe, arena, azul marino, oro
QG = (.10, .62, .36); SCAR = (.88, .17, .23); TURQ = (.16, .74, .84); SAND = (.96, .90, .74); NAVY = (.07, .13, .27); GOLD = (.98, .78, .14); ROAD = (.05, .36, .22); INK = (.06, .08, .12)
WHITE = (1, 1, 1); DK = NAVY; STONE = SAND; MUST = GOLD; CORAL = SCAR; JADE = QG; MOSS = NAVY
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=GOLD)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {0: [("Guatemala", 1.70), ("¡Y", 3.19)], 1: [("en", 1.38)], 2: [("El", 4.18)], 3: [("En", 1.06), ("¡50.000", 4.51)], 4: [("reclama", 2.43), ("Para", 5.22), ("el", 5.97)], 5: [("Guatemala", .83), ("Pero", 5.22)], 6: [("Te", 1.34), ("Y", 2.83), ("¡todos", 3.96)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=452, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (180, 140, 60); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("belice", TOTAL + 0.1, W, H, P)

# ------------------------------------------------ helpers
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
def slab(ctx, t, a, l1, l2, s1=66, s2=124, b=None, still=False, c2=GOLD):
    """cartel = LETRERO VIAL verde colgado de dos barras: borde blanco reflectivo, cae y se balancea como péndulo"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else eout(min(1, u / .28)); y = 250; x, w, h = 60, 960, 260
    sw = 0 if still else .07 * math.exp(-u * 4) * math.sin(u * 11)
    ctx.save(); ctx.translate(540, -60); ctx.rotate(sw); ctx.translate(-540, 60); ctx.translate(0, (1 - k) * -620)
    for bx in (250, 830): ctx.rectangle(bx - 9, -60, 18, y + 30); ctx.set_source_rgba(.55, .58, .62, 1); ctx.fill(); ctx.rectangle(bx - 9, -60, 6, y + 30); ctx.set_source_rgba(.8, .82, .85, 1); ctx.fill()
    gq.rrect(ctx, x + 12, y + 16, w, h, 26); ctx.set_source_rgba(0, 0, 0, .40); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*ROAD, 1); ctx.fill()
    gq.rrect(ctx, x + 14, y + 14, w - 28, h - 28, 18); ctx.set_source_rgba(*WHITE, 1); ctx.set_line_width(7); ctx.stroke()
    for bx in (x + 34, x + w - 34):
        for by in (y + 34, y + h - 34): ctx.new_path(); ctx.arc(bx, by, 7, 0, 6.3); ctx.set_source_rgba(.8, .82, .85, 1); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    st(ctx, l1, 540, y + 70 + s1 * .36 * .78, s1 * .78, WHITE, maxw=820)
    st(ctx, l2, 540, y + 182 + s2 * .36 * .85, s2 * .85, c2, maxw=850)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = PÍLDORA con franja de asfalto y línea amarilla discontinua a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.2); x = min(max(x, tw / 2 + 40), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for dx, dy, c in ((5, 8, (0, 0, 0, .4)), (0, 0, (*fill, 1))): gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, h / 2); ctx.set_source_rgba(*c); ctx.fill()
    ctx.save(); gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.clip(); ctx.rectangle(x0, y0, size * 1.1, h); ctx.set_source_rgba(.27, .28, .30, 1); ctx.fill()
    for q in range(3): ctx.rectangle(x0 + size * .48, y0 + 6 + q * h / 3, size * .16, h / 6); ctx.set_source_rgba(*GOLD, 1); ctx.fill()
    ctx.restore(); gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, s, x + size * .45, y + size * 0.38, size, fg, maxw=tw - size * 1.6)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, STONE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "GUATEMALA vs. BELICE"; ctx.select_font_face(gq.FONT); ctx.set_font_size(34); tw = ctx.text_extents(s)[4] + 56
    gq.rrect(ctx, 540 - tw / 2, 120, tw, 56, 28); ctx.set_source_rgba(*NAVY, .92); ctx.fill_preserve(); ctx.set_source_rgba(*TURQ, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 160, 34, SAND); ctx.restore()
# ---- transición ASFALTADORA: bandas de asfalto con línea amarilla discontinua que cruzan en diagonal
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .4
    if not -1 < u < 1: return
    d = 1 if n % 2 == 0 else -1
    ctx.save(); ctx.translate(540, 960); ctx.rotate(-.35 * d); ctx.translate(-540, -960)
    for j in range(6):
        e = ease(min(1, max(0, (u + 1) / 2 * 1.3 - j * .05))); x0 = d * (-2600 + e * 5200) - 400 + (j % 2) * 60; y0 = -600 + j * 520
        ctx.rectangle(x0, y0, 2200, 540); ctx.set_source_rgba(*((.24, .25, .28) if j % 2 else (.32, .33, .36)), 1); ctx.fill()
        for q in range(9): ctx.rectangle(x0 + 60 + q * 240, y0 + 250, 140, 36); ctx.set_source_rgba(*GOLD, 1); ctx.fill()
        ctx.rectangle(x0, y0 + 14, 2200, 12); ctx.set_source_rgba(*WHITE, .9); ctx.fill()
    ctx.restore()
# ---- dentro de la frase: PLUMAS de quetzal que cruzan en diagonal
ADV = [Y - .1, P["gap"] - .05, PB - .15, PERO - .1]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .75
        if not 0 < u < 1: continue
        for j in range(14):
            x = -200 + (j * 173) % 1400 + 800 * u; y = -150 + (j * 311) % 1900 * .6 + 1400 * u * (.7 + (j % 4) * .1)
            ctx.save(); ctx.translate(x, y); ctx.rotate(.8 + j * .3 + u * 3); ctx.scale(1, .22); ctx.new_path(); ctx.arc(0, 0, 70 + j % 3 * 20, 0, 6.3); ctx.restore(); ctx.set_source_rgba(*((QG, TURQ, SCAR, GOLD)[j % 4]), .85 * (1 - u * .5)); ctx.fill()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
TEND = S[6] + D[6] + .05
def cy_(y): return min(max(y, 640), 1330)

#OVERLAYS
def over0(ctx, t):
    if t < Y - .1: slab(ctx, t, -1, "GUATEMALA RECLAMA", "MEDIO BELICE", 66, 132, still=True)
    else: slab(ctx, t, Y - .1, "¿POR UNA", "CARRETERA?", 66, 140, c2=WHITE)
    if t > GUA2: x, y = at("sur", t); poptag(ctx, t, GUA2, "SUR DE BELICE", x + 30, cy_(y + 150), 44, GOLD)
    src(ctx, "Reclamo: más de 11.000 km², casi la mitad de Belice (BBC Mundo; Diario Libre)", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < FEB - .1: slab(ctx, t, a + .02, "NO ES HISTORIA", "VIEJA", 62, 150, c2=WHITE)
    else: slab(ctx, t, FEB - .1, "LA HAYA:", "FEBRERO 2027", 62, 136)
    if t > CORTE - .1: poptag(ctx, t, CORTE - .1, "AUDIENCIAS: 22 AL 26/2", 540, 1310, 48, GOLD)
    src(ctx, "Corte Internacional de Justicia: audiencias del 22 al 26/2/2027 (AGN, 18/9/2026)", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < ART - .1: slab(ctx, t, a + .02, "TRATADO DE LÍMITES", str(round(1800 + 59 * ease(prog(t, a + .1, TRA + .4)))), 60, 160)
    else: slab(ctx, t, ART - .1, "ARTÍCULO 7:", "UNA CARRETERA", 66, 124)
    if t > CARIBE - .2: poptag(ctx, t, CARIBE - .2, "HASTA EL CARIBE", 540, 1310, 48, TURQ)
    src(ctx, "Tratado Wyke-Aycinena (Guatemala y Gran Bretaña, 1859), artículo VII", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < EN34 - .1: slab(ctx, t, a + .02, "NUNCA", "SE HIZO", 66, 150, c2=WHITE)
    elif t < CIN - .1: slab(ctx, t, EN34 - .1, "GUATEMALA PASA LA CUENTA", str(round(1900 + 34 * ease(prog(t, EN34, EN34 + 1.2)))), 56, 160)
    else: slab(ctx, t, CIN - .1, "LA MITAD DEL CAMINO:", "£" + cnt(t, CIN, CIN + 1.0, 0, 50000), 60, 150)
    if t > INT - .1: poptag(ctx, t, INT - .1, "+ INTERESES DESDE 1859", 540, 1310, 48, GOLD)
    src(ctx, "Reclamo de Guatemala de 1934: £50.000 + intereses desde 1859 (registro histórico del diferendo)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < RECL - .1: slab(ctx, t, a + .02, "PARA GUATEMALA:", "SIN CAMINO, NO VALE", 62, 100)
    elif t < PB - .1: slab(ctx, t, RECL - .1, "RECLAMA MÁS DE", f"{cnt(t, RECL, ONCE + .6, 0, 11000)} KM²", 62, 136)
    else: slab(ctx, t, PB - .1, "PARA BELICE:", "VALE EL LÍMITE DE 1859", 62, 96, c2=WHITE)
    if ONCE < t < PB - .2: poptag(ctx, t, ONCE, "≈ LA MITAD DE BELICE", 540, 1310, 48, GOLD)
    if t > LIM: x, y = at("linea", t); poptag(ctx, t, LIM, "LÍMITE DE 1859", x, cy_(y - 90), 46, TURQ)
    src(ctx, "Belice: 22.966 km² (Diario Libre) · posturas: AGN / Emisoras Unidas, dic. 2026 · mapa: Natural Earth", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < REC - .1: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150, c2=WHITE)
    elif t < PERO - .1: slab(ctx, t, REC - .1, "GUATEMALA RECONOCE A BELICE", str(round(1981 + 10 * ease(prog(t, N91 - .3, N91 + .6)))), 52, 160)
    else: slab(ctx, t, PERO - .1, "PERO IGUAL RECLAMA", "MEDIO PAÍS", 62, 140)
    src(ctx, "Guatemala reconoció a Belice como Estado en 1991 (Diario Libre; registro diplomático)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .02, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(QG if on else SCAR), 1); ctx.fill_preserve(); ctx.set_source_rgba(*SAND, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK if on else WHITE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(MUST if i % 2 else JADE), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*STONE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*JADE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1080, bounce(t, TOD), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1080, 44, GOLD))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿TRATADO O", "CARRETERA?", 66, 140)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND, c2=WHITE)
    poptag(ctx, t, TE, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, GOLD, b=SEG - .05); follow(ctx, t)

BOOMS = [(Y, 8), (CORTE, 9), (P["gap"] + .2, 11), (P["bill"] + .5, 8), (P["firm"] + .2, 7), (P["half"] + .1, 9)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): sweepT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 48, GOLD))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "sweep_down")[j % 3], S[j] - .36, .26), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "belice", "Guatemala reclama medio Belice",
           cut + [E("blip", .3, .2), E("pop", GUA2, .24), E("tape", 1.2, .14), E("swish", Y - .1, .26), E("glitch", Y, .16), E("thump", Y + .25, .3)]
           + [E("chime", S[1] + .3, .2), E("slide", FEB - .25, .2), E("thump", FEB + .2, .3), E("impact", CORTE, .26), E("pop", CORTE - .1, .2)]
           + [E("tape", S[2] + .15, .24), E("sparkle", S[2] + .6, .2)] + [E("tick", S[2] + .3 + k * .14, .1) for k in range(6)] + [E("pop", ART + k * .25, .14) for k in range(9)] + [E("chime", CARIBE - .2, .22)]
           + [E("glitch", S[3] + .15, .2), E("thump", S[3] + .5, .3), E("click", P["gap"] + .6, .2)] + [E("tick", EN34 + k * .15, .1) for k in range(6)] + [E("sweep_down", P["bill"], .22), E("thump", P["bill"] + .5, .3)] + [E("blip", INT - .1 + k * .07, .12) for k in range(8)]
           + [E("tape", S[4] + .1, .2), E("pop", P["claim"] + .2, .26)] + [E("tick", RECL + k * .16, .1) for k in range(6)] + [E("sparkle", ONCE, .2), E("swish", PB - .15, .24), E("chime", P["firm"] + .3, .22)] + [E("click", P["firm"] + .3 + k * .12, .12) for k in range(6)]
           + [E("blip", S[5] + .1, .22), E("slide", P["cert"], .2), E("thump", P["cert"] + .45, .3), E("tick", N91, .14), E("sparkle", P["stamp"], .3), E("glitch", PERO - .1, .2), E("pop", P["half"] + .2, .26)]
           + [E("blip", S[6] + .1, .24), E("pop", TE, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="afro", seed=452,
           stills=[0.0, .7, GUA2 + .4, 3.0, Y + .5, S[1] + .4, FEB + .5, CORTE + .3, S[2] + .5, TRA + .3, ART + .6, CARR2 + .3, CARIBE + .3, S[3] + .5, EN34 + .5, CUENTA + .3, CIN + .6, INT + .4, S[4] + .4, RECL + .6, ONCE + .5, PB + .4, LIM + .6, S[5] + .3, REC + .5, N91 + .6, PERO + .4, MED + .4, S[6] + .4, TE + .6, SEG + .5, SEG + 1.3, TOD + .5, TEND + .2, TEND + .9])
