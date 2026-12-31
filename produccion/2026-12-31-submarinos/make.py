"""Reel 31/12/2026 — Argentina sin submarinos desde 2017 y Brasil se ofreció a fabricarlos. PARTE 1 de "Submarinos de Sudamérica". Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "astillero tropical": azul océano, verde Brasil, amarillo, celeste Argentina, coral, crema
OCE = (.05, .2, .38); BRG = (0, .61, .23); YEL = (1, .82, .12); SKY = (.45, .68, .87); CORAL = (1, .42, .35); CREAM = (1, .96, .88); INK = (.06, .09, .14); DK = (.03, .06, .1)
TEAL = (.04, .3, .33); SON = (.35, 1, .75); ORG = (1, .54, .12); GRN = (.13, .63, .42); FOAM = (.9, 1, .98); SLATE = (.2, .24, .32); RED = (.85, .2, .25); MET = (.8, .83, .87)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=SKY)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=681, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (170, 120, 50); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("submarinos", TOTAL + 0.1, W, H, P)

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
SIDES = {"ar": ("ARGENTINA", SKY, INK), "br": ("BRASIL", BRG, CREAM), None: ("SUBMARINOS", YEL, INK)}
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=YEL, side=None):
    """cartel = PANTALLA DE SONAR: panel verde petróleo con grilla, barrido de sonar en la esquina, borde con remaches; entra desde abajo como si emergiera y se mece"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf = SIDES[side]
    k = 1 if still else eout(min(1, u / .3)); dy = 0 if still else (1 - k) * 260; rot = 0 if still else .04 * math.exp(-u * 4) * math.sin(u * 12)
    ctx.save(); ctx.translate(540, y + h / 2 + dy); ctx.rotate(rot); ctx.translate(-540, -(y + h / 2))
    gq.rrect(ctx, x + 10, y + 16, w, h, 40); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 40); ctx.set_source_rgba(*TEAL, .97); ctx.fill_preserve(); ctx.set_source_rgba(*MET, 1); ctx.set_line_width(10); ctx.stroke()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 40); ctx.clip()
    for i in range(1, 10): ctx.rectangle(x + i * 98, y, 2, h); ctx.set_source_rgba(*SON, .1); ctx.fill()
    for i in range(1, 4): ctx.rectangle(x, y + i * 70, w, 2); ctx.set_source_rgba(*SON, .1); ctx.fill()
    cx_, cy_0 = x + w - 70, y + h - 60; ang = t * 3.2
    for r in (40, 80, 120): ctx.arc(cx_, cy_0, r, 0, 6.3); ctx.set_source_rgba(*SON, .22); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(cx_, cy_0); ctx.arc(cx_, cy_0, 125, ang - .6, ang); ctx.close_path(); ctx.set_source_rgba(*SON, .25); ctx.fill()
    ctx.restore()
    for (px, py) in ((x + 26, y + 26), (x + w - 26, y + 26), (x + 26, y + h - 26), (x + w - 26, y + h - 26)): ctx.arc(px, py, 9, 0, 6.3); ctx.set_source_rgba(*MET, 1); ctx.fill()
    ctx.select_font_face(gq.FONT); ctx.set_font_size(30); tw = ctx.text_extents(lab)[4] + 44
    gq.rrect(ctx, 540 - tw / 2, y - 26, tw, 52, 26); ctx.set_source_rgba(*tc, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke(); st(ctx, lab, 540, y + 11, 30, tf, maxw=tw - 20)
    st(ctx, l1, 540, y + 96 + s1 * .36 * .95, s1 * .95, CREAM, maxw=880)
    st(ctx, l2, 540, y + 196 + s2 * .36 * .85, s2 * .85, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un submarinito"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.5); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, r = x0 + size * .95, size * .42; ic = INK if fill in (YEL, CREAM, MET, SKY, SON) else CREAM
    gq.rrect(ctx, bx - r * 1.2, y - r * .38, r * 2.4, r * .8, r * .4); ctx.set_source_rgba(*ic, 1); ctx.fill(); ctx.rectangle(bx - r * .2, y - r * .75, r * .6, r * .45); ctx.fill()
    st(ctx, s, x + size * .45, y + size * 0.38, size, fg, maxw=tw - size * 2.2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición PING DE SONAR: un disco verde agua crece desde un punto, tapa el corte y se abre en anillo
def pingT(ctx, t, tc, n):
    u = (t - tc) / .32
    if not -1 < u < 1: return
    cx, cy = (300, 700) if n % 2 else (780, 1200)
    if u < 0: r = 2300 * eout(u + 1); ctx.arc(cx, cy, r, 0, 6.3); ctx.set_source_rgba(*TEAL, .98); ctx.fill()
    else:
        r0 = 2300 * eout(u); ctx.arc(cx, cy, 2400, 0, 6.3); ctx.arc_negative(cx, cy, r0, 6.3, 0); ctx.set_source_rgba(*TEAL, .98); ctx.fill()
    for j in range(3):
        rr = 2300 * eout(min(1, max(0, (u + 1) / 2 + j * .05))); ctx.arc(cx, cy, rr, 0, 6.3); ctx.set_source_rgba(*SON, .8); ctx.set_line_width(14 - j * 4); ctx.stroke()
# ---- dentro de la frase: ECO de sonar (anillos que se abren desde el punto del dato)
ADV = [CERO, BRA0, FAB, ARA, N44, AUT, DOS3, TRES2, FRA, ALE, CUAT, PROP, NUC, PRIM, H2038, DEF, CRIT, DEU]
def pulse(ctx, t):
    for j, tc in enumerate(ADV):
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for q in range(3):
            v = u - q * .15
            if v <= 0: continue
            r = 80 + 600 * eout(v); a = (1 - v) * .7
            ctx.set_line_width(9); ctx.set_source_rgba(*(SON if j % 2 else YEL), a); ctx.arc(540, 880, r, 0, 6.3); ctx.stroke()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[6] + D[6] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))
def serie(ctx, t):
    if 3.3 < t < TEND:
        k = popk(t, 3.3); ctx.select_font_face(gq.FONT); ctx.set_font_size(30); s = "SUBMARINOS DE SUDAMÉRICA · PARTE 1"; tw = ctx.text_extents(s)[4] + 40
        gq.rrect(ctx, 540 - tw / 2, 150, tw, 50, 25); ctx.set_source_rgba(*INK, .85 * k); ctx.fill(); st(ctx, s, 540, 186, 30, YEL, k)

def over0(ctx, t):
    if t < FAB - .15: slab(ctx, t, -1, "ARGENTINA: 0 SUBMARINOS DESDE 2017", "¡Y BRASIL SE OFRECE!", 56, 122, still=True, c2=YEL, side="ar")
    else: slab(ctx, t, FAB - .15, "BRASIL SE OFRECIÓ", "A FABRICARLOS", 64, 130, still=True, c2=YEL, side="br")
    x, y = at("ghA", t); poptag(ctx, t, .2, "ARGENTINA", x, cy_(y - 105), 42, SKY, b=FAB + .2)
    if t > BRA0: x, y = at("brA", t); poptag(ctx, t, BRA0, "BRASIL", x, cy_(y - 150), 42, BRG, CREAM, b=FAB + .2)
    if t > FAB + 1.0: x, y = at("nwA", t); poptag(ctx, t, FAB + 1.0, "¿HECHO EN BRASIL?", x, cy_(y - 140), 40, YEL)
    src(ctx, "Canal 26 22/12/2026 · iProfesional 21/10/2026", popk(t, FAB))
def over1(ctx, t):
    a = S[1]
    if t < N44 - .2: slab(ctx, t, a + .02, "NOVIEMBRE DE 2017:", "ARA SAN JUAN", 62, 126, side="ar")
    else: slab(ctx, t, N44 - .2, "SE HUNDIÓ CON", f"{counter(0, 44, N44 - .1, N44 + 1.8, t)} TRIPULANTES", 62, 124, side="ar", still=True, c2=CREAM)
    poptag(ctx, t, a + 2.9, "LA ARMADA PERDIÓ SU CAPACIDAD SUBMARINA", 540, 1330, 36, SKY)
    src(ctx, "iProfesional 21/10/2026 · Perfil 16/9/2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < DOS3 - .25: slab(ctx, t, a + .02, "PRESUPUESTO 2027:", "AUTORIZA", 62, 132, side="ar")
    elif t < TRES2 - .2: slab(ctx, t, DOS3 - .25, "HASTA", f"US$ {counter(0, 2300, DOS3 - .2, DOS3 + 1.2, t):,}".replace(",", ".") + " M", 64, 132, side="ar", still=True)
    elif t < FRA - .2: slab(ctx, t, TRES2 - .2, "PARA", "3 SUBMARINOS", 64, 132, side="ar", still=True)
    else: slab(ctx, t, FRA - .2, "¿FRANCESES", "O ALEMANES?", 64, 128, side="ar", still=True, c2=CREAM)
    if t > FRA: x, y = at("frC", t); poptag(ctx, t, FRA, "SCORPÈNE · FRANCIA", x, cy_(y - 90), 36, CREAM)
    if t > ALE: x, y = at("deC", t); poptag(ctx, t, ALE, "209NG · ALEMANIA", x, cy_(y - 20), 36, YEL)
    poptag(ctx, t, AUT + .4, "AUTORIZAR NO ES COMPRAR: FALTA ELEGIR Y FINANCIAR", 540, 1330, 32, SKY, b=FRA - .1)
    src(ctx, "Canal 26 22/12/2026 (Presupuesto 2027, aprobación final)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < CUAT - .25: slab(ctx, t, a + .02, "Y ACÁ ENTRA BRASIL:", "CON FRANCIA", 62, 126, side="br")
    elif t < PROP - .2: slab(ctx, t, CUAT - .25, "YA ARMÓ", f"{counter(0, 4, CUAT - .1, CUAT + 1.0, t)} SUBMARINOS", 64, 132, side="br", still=True)
    else: slab(ctx, t, PROP - .2, "Y PROPUSO FABRICAR AHÍ", "LOS ARGENTINOS", 56, 122, side="br", still=True, c2=CREAM)
    poptag(ctx, t, ASTI, "ASTILLERO DE ITAGUAÍ (RÍO DE JANEIRO)", 540, 1330, 36, BRG, CREAM, b=PROP)
    if t > ARG3: x, y = at("ghD", t); poptag(ctx, t, ARG3, "¿LOS 3 DE ARGENTINA?", x, cy_(y - 110), 40, SKY)
    poptag(ctx, t, ARG3 + .5, "PROPUESTA DE JUNIO 2026 · NO HAY ACUERDO", 540, 1330, 34, CREAM)
    src(ctx, "Olhar Digital 26/12/2026 · Canal 26 22/12/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < NUC - .2: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "BRASIL CONSTRUYE…", 62, 116, side="br")
    elif t < PRIM - .2: slab(ctx, t, NUC - .2, "UN SUBMARINO", "NUCLEAR", 64, 140, side="br", still=True, c2=SON)
    elif t < H2038 - .2: slab(ctx, t, PRIM - .2, "EL PRIMERO DE", "LATINOAMÉRICA", 64, 124, side="br", still=True)
    else: slab(ctx, t, H2038 - .2, "BOTADURA PREVISTA:", "2038", 62, 140, side="br", still=True)
    if t > NUC + .3: x, y = at("coreE", t); poptag(ctx, t, NUC + .3, "REACTOR NUCLEAR · ARMAS CONVENCIONALES", 540, 1330, 32, SON)
    src(ctx, "Jornal do Comércio 1/12 y 15/12/2026 · Olhar Digital 26/12/2026", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < CRIT - .2: slab(ctx, t, a + .02, "EL GOBIERNO:", "«PARA LA DEFENSA»", 62, 116, side="ar")
    else: slab(ctx, t, CRIT - .2, "SUS CRÍTICOS:", "«MUCHA DEUDA»", 62, 124, side="ar", still=True, c2=CORAL)
    if t > DEF: x, y = at("lF", t); poptag(ctx, t, DEF, "FORTALECER LA DEFENSA", x, cy_(y - 120), 34, SKY, b=CRIT + .3)
    if t > SAL: x, y = at("rF", t); poptag(ctx, t, SAL, "«LOS SALARIOS NO ALCANZAN»", 540, 1330, 38, CORAL, CREAM)
    src(ctx, "Perfil 16/9/2026 (ministro Presti) · teleSUR 17/9/2026", popk(t, a + .4))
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
            if q > 0: ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 26 * q + 1, 0, 6.3); ctx.set_source_rgba(*((YEL, FOAM, SKY)[i % 3]), q); ctx.fill()
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*SLATE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > PART - .2: scaled(ctx, 540, 1110, bounce(t, PART - .2), lambda: tag(ctx, "MAÑANA: PARTE 2 · EL SUBMARINO NUCLEAR", 540, 1110, 40, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿COMPRARLOS,", "SÍ O NO?", 62, 140, c2=YEL)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=YEL)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(FAB, 6), (NUC, 7)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): pingT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "MAÑANA: PARTE 2", 540, 1330, 44, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "slide", "tape", "slide", "glitch", "tape")[j - 1], S[j] - .36, .2), E("blip", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "submarinos", "Submarinos Argentina Brasil",
           cut + [E("blip", .15, .24), E("blip", .9, .18), E("pop", CERO, .2), E("swish", BRA0, .22), E("sparkle", FAB + .1, .26), E("thump", FAB + 1.3, .22), E("chime", NUEV0, .2)]
           + [E("tape", ARA, .14)] + [E("tick", N44 + k * .045, .07) for k in range(0, 44, 2)]
           + [E("click", AUT, .3)] + [E("thump", DOS3 - .1 + k * .1, .1) for k in range(0, 14, 2)] + [E("tick", DOS3 + k * .06, .1) for k in range(14)] + [E("thump", TRES2 + k * .2, .18) for k in range(3)] + [E("pop", FRA, .22), E("pop", ALE, .22)]
           + [E("swish", BRA3, .2)] + [E("pop", CUAT + k * .3, .22) for k in range(3)] + [E("slide", ASTI, .18), E("sparkle", PROP, .22), E("chime", ARG3, .2)]
           + [E("glitch", LOCO, .16), E("riser_short", NUC - .6, .2), E("impact", NUC, .18), E("sparkle", PRIM, .26), E("pop", H2038, .26)]
           + [E("click", DEF, .22), E("thump", DEF + .3, .2), E("slide", CRIT, .2), E("thump", CRIT + .5, .22)] + [E("tick", DEU + k * .05, .1) for k in range(10)]
           + [E("pop", ELEG, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", PART - .2, .26), E("pop", TEND + .25, .26)],
           style="cinematic", seed=681,
           stills=[0.0, 1.0, 2.5, BRA0 + .4, FAB + .5, FAB + 1.4, S[1] + .5, N44 + 1.5, S[2] + .5, AUT + .6, DOS3 + .9, TRES2 + .6, ALE + .4, S[3] + .5, CUAT + 1.1, PROP + .4, ARG3 + .6, S[4] + .5, NUC + .5, PRIM + .4, H2038 + .5, S[5] + .5, CRIT + .4, SAL + .6, S[6] + .5, LEO + .4, SEGU + 1.3, PART + .3, TEND + .9])
