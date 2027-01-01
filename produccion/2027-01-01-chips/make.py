"""Reel 01/01/2027 — EE.UU. prohíbe venderle a China sus mejores chips de IA (ley S. 6088). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "silicio y neón": verde placa, dorado pines, cian neón, rojo China, azul EE.UU., grafito, crema
PCB = (.07, .3, .21); PCB2 = (.04, .2, .14); GOLD = (.91, .71, .23); CYAN = (.25, .95, 1); RED = (.88, .16, .23); BLU = (.16, .29, .66); YEL = (1, .87, .1)
CREAM = (1, .97, .9); INK = (.06, .08, .1); DK = (.02, .05, .06); SLATE = (.2, .24, .3); GRN = (.35, .9, .35); ORG = (1, .56, .12); FOAM = (1, .95, .85)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=CYAN)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=731, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (170, 120, 50); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("chips", TOTAL + 0.1, W, H, P)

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
SIDES = {"us": ("EE.UU.", BLU, CREAM), "cn": ("CHINA", RED, YEL), None: ("CHIPS DE IA", CYAN, INK)}
def chipic(ctx, x, y, r, col, a=1.0):
    ctx.set_source_rgba(*col, a)
    for q in range(3):
        o = (q - 1) * r * .55
        for (dx, dy, w, h) in ((o - r * .1, -r * 1.25, r * .2, r * .35), (o - r * .1, r * .9, r * .2, r * .35), (-r * 1.25, o - r * .1, r * .35, r * .2), (r * .9, o - r * .1, r * .35, r * .2)): ctx.rectangle(x + dx, y + dy, w, h)
    ctx.fill(); gq.rrect(ctx, x - r * .9, y - r * .9, r * 1.8, r * 1.8, r * .25); ctx.fill()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=CYAN, side=None):
    """cartel = PLACA DE CIRCUITO: verde con pistas doradas, patitas doradas abajo (como un chip), LED que titila, pestaña con el país; entra enchufándose desde abajo"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf = SIDES[side]
    k = 1 if still else eout(min(1, u / .28)); dy = 0 if still else (1 - k) * 260; al = 1 if still else min(1, u / .12)
    ctx.save(); ctx.translate(0, dy)
    ctx.select_font_face(gq.FONT); ctx.set_font_size(30); tw = ctx.text_extents(lab)[4] + 50
    gq.rrect(ctx, x + 10, y + 14, w, h, 22); ctx.set_source_rgba(0, 0, 0, .5 * al); ctx.fill()
    for i in range(18): ctx.rectangle(x + 60 + i * 50, y + h - 4, 22, 30); ctx.set_source_rgba(*GOLD, al); ctx.fill()
    gq.rrect(ctx, x + 40, y - 56, tw, 76, 16); ctx.set_source_rgba(*tc, al); ctx.fill_preserve(); ctx.set_source_rgba(*INK, al); ctx.set_line_width(5); ctx.stroke()
    st(ctx, lab, x + 40 + tw / 2, y - 14, 30, tf, al, maxw=tw - 20)
    gq.rrect(ctx, x, y, w, h, 22); ctx.set_source_rgba(*PCB, .97 * al); ctx.fill_preserve(); ctx.set_source_rgba(*GOLD, al); ctx.set_line_width(7); ctx.stroke()
    ctx.set_line_width(4); ctx.set_source_rgba(*GOLD, .45 * al)
    for (px, py, qx, qy) in ((x + 24, y + 40, x + 24, y + h - 40), (x + w - 24, y + 40, x + w - 24, y + h - 40), (x + 60, y + 22, x + 300, y + 22), (x + w - 320, y + 22, x + w - 60, y + 22)): ctx.move_to(px, py); ctx.line_to(qx, qy)
    ctx.stroke()
    for (px, py) in ((x + 24, y + 40), (x + 24, y + h - 40), (x + w - 24, y + 40), (x + w - 24, y + h - 40)): ctx.arc(px, py, 7, 0, 6.3); ctx.set_source_rgba(*GOLD, al); ctx.fill()
    led = .5 + .5 * math.sin(t * 9); ctx.arc(x + w - 50, y + 50, 13, 0, 6.3); ctx.set_source_rgba(*(GRN if side != "cn" else RED), (.4 + .6 * led) * al); ctx.fill()
    st(ctx, l1, 540, y + 92 + s1 * .36 * .95, s1 * .95, CREAM, al, maxw=840)
    st(ctx, l2, 540, y + 190 + s2 * .36 * .85, s2 * .85, c2, al, maxw=860)
    ctx.restore()
def st(ctx, s, x, y, size, col=INK, a=1.0, font=None, anchor="c", maxw=860):
    ctx.select_font_face(font or gq.FONT); ctx.set_font_size(size); size *= min(1, maxw / max(1, ctx.text_extents(s)[4]))
    text(ctx, s, x, y, size, (*col, a), font=font or gq.FONT, anchor=anchor, shadow=False)
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un chip chiquito"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.5); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    ic = INK if fill in (YEL, CREAM, CYAN, GOLD, GRN) else CREAM
    chipic(ctx, x0 + size * .95, y, size * .34, ic)
    st(ctx, s, x + size * .45, y + size * 0.38, size, fg, maxw=tw - size * 2.2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición PÍXELES DE CIRCUITO: grilla de cuadrados verdes con borde dorado que se llena en diagonal y se vacía
def pixT(ctx, t, tc, n):
    u = (t - tc) / .3
    if not -1 < u < 1: return
    cs = 120
    for i in range(W // cs + 1):
        for j in range(H // cs + 1):
            d = ((i if n % 2 else (W // cs - i)) + j) / (W // cs + H // cs)
            v = u * 1.0 + .6 - d * 1.2 if u < 0 else u * 1.0 - d * 1.2 + .6
            k = min(1, max(0, (u + 1) * 1.8 - d * 1.2)) if u < 0 else 1 - min(1, max(0, u * 1.8 - d * 1.2 + .4))
            if k <= 0: continue
            s2 = cs * k; cx, cy = i * cs + cs / 2, j * cs + cs / 2
            ctx.rectangle(cx - s2 / 2, cy - s2 / 2, s2, s2); ctx.set_source_rgba(*PCB2, 1); ctx.fill_preserve(); ctx.set_source_rgba(*GOLD, 1); ctx.set_line_width(3); ctx.stroke()
# ---- dentro de la frase: PULSOS DE CORRIENTE (líneas de luz que salen del centro en ángulos rectos)
PULSES = [PROH, CHIP, TRUMP, MOTOR, LISTA, N331, TRU2, VETO, PROBAR, CONTRA, NADIE, CMED, N70, GUER]
def pulse(ctx, t):
    for j, tc in enumerate(PULSES):
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for q in range(8):
            an = q * math.pi / 4 + (j % 2) * math.pi / 8; r0 = 60 + 700 * eout(u); r1 = max(0, r0 - 160)
            cx, cy = 540, 900
            ctx.move_to(cx + math.cos(an) * r1, cy + math.sin(an) * r1); ctx.line_to(cx + math.cos(an) * r0, cy + math.sin(an) * r0)
            ctx.set_source_rgba(*(CYAN if q % 2 else GOLD), (1 - u) * .85); ctx.set_line_width(10 * (1 - u) + 2); ctx.stroke()
            ctx.arc(cx + math.cos(an) * r0, cy + math.sin(an) * r0, 9 * (1 - u) + 2, 0, 6.3); ctx.fill()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[5] + D[5] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))
def serie(ctx, t): pass

def over0(ctx, t):
    if t < TRUMP - .15: slab(ctx, t, -1, "EE.UU. LE PROHÍBE A CHINA", "SUS MEJORES CHIPS", 58, 118, still=True, c2=CYAN, side="us")
    else: slab(ctx, t, TRUMP - .15, "Y TRUMP…", "¡NO FIRMÓ LA LEY!", 66, 122, still=True, c2=YEL, side="us")
    poptag(ctx, t, .35, "DESDE HOY: 1/1/2027", 540, 1330, 40, YEL, b=CHIP + .2)
    if t > CHIP - .1: x, y = at("chA", t); poptag(ctx, t, CHIP - .1, "CHIPS DE IA", x, cy_(y + 140), 40, CYAN, b=TRUMP - .1)
    if t > FIRM - .2: x, y = at("docA", t); poptag(ctx, t, FIRM - .2, "LEY S. 6088", 540, 1330, 40, CREAM)
    src(ctx, "Infobae 31/12/2026 · Univision 27/12/2026 · personajes inventados", popk(t, 1.2))
def over1(ctx, t):
    a = S[1]
    if t < LISTA - .2: slab(ctx, t, a + .02, "SON EL MOTOR DE LA", "INTELIGENCIA ARTIFICIAL", 58, 96)
    else: slab(ctx, t, LISTA - .2, "EN LA LISTA TAMBIÉN:", "CUBA, RUSIA E IRÁN", 60, 104, still=True, c2=YEL)
    if MOTOR < t < LISTA: x, y = at("robB", t); poptag(ctx, t, MOTOR + .2, "LA IA", x, cy_(y - 110), 42, CYAN)
    poptag(ctx, t, IRAN + .3, "+ BIELORRUSIA Y COREA DEL NORTE", 540, 1330, 36, CREAM)
    src(ctx, "Ley de Modernización del Control de Exportaciones · Infobae 31/12/2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < TRU2 - .2: slab(ctx, t, a + .02, "CÁMARA DE REPRESENTANTES:", f"{counter(0, 331, a + .1, N331 + 1.3, t)} A 0", 54, 150, c2=GRN, side="us")
    elif t < VETO - .2: slab(ctx, t, TRU2 - .2, "TRUMP: «PUEDE CAUSAR", "MUCHOS PROBLEMAS»", 60, 112, still=True, c2=YEL, side="us")
    else: slab(ctx, t, VETO - .2, "PERO NO LA VETÓ:", "¡ES LEY SIN SU FIRMA!", 62, 104, still=True, c2=GRN, side="us")
    poptag(ctx, t, CERO - .1, "EL SENADO: POR UNANIMIDAD", 540, 1330, 38, YEL, b=TRU2 - .1)
    poptag(ctx, t, PROB + .2, "LO DIJO A NBC, EL 27/12", 540, 1330, 36, CREAM, b=VETO - .1)
    src(ctx, "teleSUR 24/12/2026 · Univision/NBC 27/12/2026 · Infobae 31/12/2026", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < PROBAR - .2: slab(ctx, t, a + .02, "¿LO MÁS LOCO?", "EN 1 AÑO…", 62, 150)
    elif t < CONTRA - .2: slab(ctx, t, PROBAR - .2, "LOS CHIPS VAN A TENER QUE", "PROBAR DÓNDE ESTÁN", 54, 110, still=True, c2=YEL)
    else: slab(ctx, t, CONTRA - .2, "PARA QUE NO TERMINEN", "DE CONTRABANDO", 60, 118, still=True, c2=RED)
    if PROBAR < t < CONTRA - .2: x, y = at("pinD", t); poptag(ctx, t, DONDE, "VERIFICAR UBICACIÓN", x, cy_(y - 120), 38, CREAM)
    poptag(ctx, t, CONTRA + .4, "EL JEFE DE NVIDIA ADMITIÓ CONTRABANDO (3/12)", 540, 1330, 32, YEL)
    src(ctx, "Infobae 31/12/2026 · Univision 27/12/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < AMEN - .2: slab(ctx, t, a + .02, "CHINA RESPONDE:", "«NADIE GANA»", 62, 140, c2=YEL, side="cn")
    elif t < EXTR - .2: slab(ctx, t, AMEN - .2, "Y AMENAZA CON", "CONTRAMEDIDAS", 62, 124, still=True, c2=YEL, side="cn")
    else: slab(ctx, t, EXTR - .2, "TIERRAS RARAS DEL MUNDO:", f"CASI {counter(0, 70, EXTR - .1, N70 + .4, t)} %", 56, 150, still=True, c2=YEL, side="cn")
    poptag(ctx, t, NADIE + .2, "CANCILLERÍA CHINA, 24/12", 540, 1330, 38, CREAM, b=EXTR - .2)
    poptag(ctx, t, TRR, "SE USAN EN IMANES DE AUTOS ELÉCTRICOS", 540, 1330, 34, YEL)
    src(ctx, "teleSUR 24/12/2026 (Guo Jiakun) · producción minera 2025", popk(t, a + .4))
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
            if q > 0: ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 26 * q + 1, 0, 6.3); ctx.set_source_rgba(*((YEL, CYAN, GOLD)[i % 3]), q); ctx.fill()
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*SLATE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TODOS - .1: scaled(ctx, 540, 1110, bounce(t, TODOS - .1), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1110, 42, YEL))
def over5(ctx, t):
    a = S[5]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿PROTECCIÓN O", "GUERRA COMERCIAL?", 62, 118, c2=YEL)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=CYAN)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(PROH - .05, 5), (VETO, 4), (CMED, 6)]
FS = [over0, over1, over2, over3, over4, over5]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): pixT(ctx, t, S[j] - .04, j - 1)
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
    cut = [x for j in range(1, NS) for x in (E(("glitch", "slide", "tape", "swish", "glitch")[j - 1], S[j] - .36, .2), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "chips", "EE.UU. prohíbe chips de IA a China",
           cut + [E("blip", .1, .24), E("thump", .12, .3), E("impact", PROH, .2), E("pop", CHI, .2), E("sparkle", CHIP, .22), E("glitch", TRUMP, .22), E("thump", FIRM + .1, .26)]
           + [E("blip", MOTOR, .24), E("chime", MOTOR + .3, .16), E("slide", LISTA, .2), E("thump", LISTA + .45, .24), E("thump", CUBA, .24), E("thump", RUS, .24), E("thump", IRAN, .24)]
           + [E("tick", N331 + k * .09, .08) for k in range(14)] + [E("chime", CERO, .22), E("pop", PROB - .3, .24), E("swish", VETO, .22), E("sparkle", VETO + .35, .24)]
           + [E("tape", LOCO, .18), E("pop", ANIO, .2), E("blip", PROBAR, .24), E("blip", PROBAR + .4, .18), E("glitch", CONTRA, .2), E("tick", CONTRA + .3, .12), E("tick", CONTRA + .55, .12)]
           + [E("pop", NADIE, .24), E("impact", CMED, .22), E("slide", EXTR, .2)] + [E("tick", N70 - .3 + k * .09, .1) for k in range(7)] + [E("chime", N70 + .8, .22)]
           + [E("pop", PROT, .24), E("thump", GUER, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", TODOS - .1, .26)],
           style="electro", seed=731,
           stills=[0.0, 1.0, 2.5, CHIP + .4, TRUMP + .4, FIRM + .5, S[1] + .5, MOTOR + .6, LISTA + .6, IRAN + .5, S[2] + .5, N331 + .8, CERO + .4, TRU2 + .4, PROB + .5, VETO + .5, S[3] + .5, ANIO + .4, PROBAR + .5, DONDE + .6, CONTRA + .3, CONTRA + 1.0, S[4] + .5, NADIE + .4, AMEN + .4, CMED + .5, EXTR + .4, N70 + .9, TRR + .5, S[5] + .5, GUER + .4, LEO + .4, SEGU + 1.3, TODOS + .3, TEND + .9])
