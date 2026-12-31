"""Reel 31/12/2026 — El Pentágono: la mayor red espacial china fuera de China está en Latinoamérica. Video suelto. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "señal en la noche": índigo, rojo China, dorado, verde señal, crema, azul EE.UU.
IND = (.1, .08, .26); CNR = (.9, .23, .18); GOLD = (1, .8, .2); SIG = (.3, 1, .63); CREAM = (1, .96, .88); INK = (.07, .06, .16); DK = (.03, .03, .09)
USB = (.17, .29, .6); SKY = (.45, .68, .87); CLR = (.84, .17, .12); GRN = (.13, .63, .42); RED = (.85, .2, .25); SLATE = (.2, .24, .32); YEL = GOLD; FOAM = (.95, .95, 1)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=GOLD)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=691, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (70, 20, 30); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("redchina", TOTAL + 0.1, W, H, P)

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
SIDES = {"pe": ("EL PENTÁGONO", USB, CREAM), "cn": ("CHINA", CNR, CREAM), "us": ("EE.UU.", USB, CREAM), "la": ("LATINOAMÉRICA", GOLD, INK), "cl": ("CHILE", CLR, CREAM), "ar": ("ARGENTINA", SKY, INK), None: ("GEOQUARK", GOLD, INK)}
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=GOLD, side=None):
    """cartel = TARJETA DE TRANSMISIÓN: panel índigo con borde crema, barra superior con punto EN VIVO titilando y barras de señal; cae desde arriba y rebota"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf = SIDES[side]
    k = 1 if still else eout(min(1, u / .28)); dy = 0 if still else -(1 - k) * 300 + (0 if u < .28 else 18 * math.exp(-(u - .28) * 9) * math.sin((u - .28) * 30))
    ctx.save(); ctx.translate(0, dy)
    gq.rrect(ctx, x + 12, y + 16, w, h, 30); ctx.set_source_rgba(0, 0, 0, .5); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 30); ctx.set_source_rgba(*IND, .97); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 30); ctx.clip()
    for i in range(0, h, 8): ctx.rectangle(x, y + i, w, 2); ctx.set_source_rgba(1, 1, 1, .035); ctx.fill()
    ctx.restore()
    on = (t * 2) % 1 < .6; ctx.arc(x + 48, y + 44, 13, 0, 6.3); ctx.set_source_rgba(*(CNR if on else SLATE), 1); ctx.fill()
    for i in range(4):
        hh = 12 + i * 9; lit = (int(t * 5) % 5) > i
        ctx.rectangle(x + w - 110 + i * 20, y + 58 - hh, 13, hh); ctx.set_source_rgba(*(SIG if lit else SLATE), 1); ctx.fill()
    ctx.select_font_face(gq.FONT); ctx.set_font_size(30); tw = ctx.text_extents(lab)[4] + 44
    gq.rrect(ctx, 540 - tw / 2, y - 26, tw, 52, 26); ctx.set_source_rgba(*tc, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke(); st(ctx, lab, 540, y + 11, 30, tf, maxw=tw - 20)
    st(ctx, l1, 540, y + 96 + s1 * .36 * .95, s1 * .95, CREAM, maxw=860)
    st(ctx, l2, 540, y + 196 + s2 * .36 * .85, s2 * .85, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con una antenita parabólica"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.5); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, r = x0 + size * .95, size * .42; ic = INK if fill in (GOLD, CREAM, SKY, SIG) else CREAM
    ctx.set_source_rgba(*ic, 1); ctx.set_line_width(size * .12); ctx.arc(bx, y - r * .1, r * .8, .35, 2.8); ctx.stroke(); ctx.move_to(bx, y + r * .2); ctx.line_to(bx, y + r * .9); ctx.stroke(); ctx.arc(bx + r * .45, y - r * .55, r * .18, 0, 6.3); ctx.fill()
    st(ctx, s, x + size * .45, y + size * 0.38, size, fg, maxw=tw - size * 2.2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición ESCANEO: franjas diagonales rojo/índigo/dorado que barren la pantalla
def scanT(ctx, t, tc, n):
    u = (t - tc) / .34
    if not -1 < u < 1: return
    d = 1 if n % 2 else -1; x0 = -1300 - u * 2600 if u < 0 else -1300 - (eout(u)) * 2600
    ctx.save(); ctx.translate(540, 960); ctx.rotate(d * .45); ctx.scale(d, 1)
    ctx.rectangle(x0, -1700, 2600, 3400); ctx.set_source_rgba(*IND, .98); ctx.fill()
    for j, c in enumerate((GOLD, CNR)):
        ctx.rectangle(x0 - 140 - j * 110, -1700, 110, 3400); ctx.set_source_rgba(*c, .98); ctx.fill()
        ctx.rectangle(x0 + 2600 + j * 110, -1700, 110, 3400); ctx.set_source_rgba(*c, .98); ctx.fill()
    for i in range(0, 3400, 14): ctx.rectangle(x0, -1700 + i, 2600, 3); ctx.set_source_rgba(*SIG, .08); ctx.fill()
    ctx.restore()
# ---- dentro de la frase: ARCOS DE SEÑAL desde arriba (como wifi)
ADVL = [PENT, MAYOR, LAT, N99, ONCE, CINCO, M35, N50, SEG, PAZ, CANC, ADV, INJ]
def pulse(ctx, t):
    for j, tc in enumerate(ADVL):
        u = (t - tc) / .6
        if not 0 < u < 1: continue
        for q in range(3):
            v = u - q * .14
            if v <= 0: continue
            r = 60 + 520 * eout(v); a = (1 - v) * .75
            ctx.set_line_width(10); ctx.set_source_rgba(*(SIG if j % 2 else GOLD), a); ctx.arc(540, 1010, r, 3.6, 5.82); ctx.stroke()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[6] + D[6] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))
def serie(ctx, t): pass

def over0(ctx, t):
    slab(ctx, t, -1, "CHINA ARMÓ SU MAYOR RED ESPACIAL", "¡EN LATINOAMÉRICA!", 54, 118, still=True, c2=GOLD, side="pe")
    x, y = at("dishA", t); poptag(ctx, t, .15, "ANTENA CHINA", x, cy_(y - 60), 42, CNR, CREAM, b=ACA)
    x, y = at("eA", t); poptag(ctx, t, .6, "EE.UU. MIRA", x, cy_(y - 40), 38, USB, CREAM)
    poptag(ctx, t, ACA, "FUERA DE CHINA, LA MAYOR ESTÁ EN LATINOAMÉRICA", 540, 1330, 34, GOLD)
    src(ctx, "Informe del Pentágono sobre China, 29/12/2026 (vía Escenario Mundial)", popk(t, 1.2))
def over1(ctx, t):
    a = S[1]
    if t < N99 - .25: slab(ctx, t, a + .02, "CHINA EN", "2026", 62, 140, side="cn")
    else: slab(ctx, t, N99 - .25, f"{counter(0, 99, N99 - .2, REC, t)}", "LANZAMIENTOS", 140, 110, side="cn", still=True, c2=CREAM)
    poptag(ctx, t, REC, "¡RÉCORD! · 2027: MÁS DE 100", 540, 1330, 44, GOLD)
    src(ctx, "Administración Nacional del Espacio de China (vía El Comercio 31/12/2026)", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < ONCE - .25: slab(ctx, t, a + .02, "UN COMITÉ DEL CONGRESO", "DE EE.UU. CONTÓ", 58, 112, side="us")
    elif t < CINCO - .2: slab(ctx, t, ONCE - .25, "AL MENOS", f"{counter(0, 11, ONCE - .2, ONCE + .7, t)} SITIOS", 62, 136, side="us", still=True)
    else: slab(ctx, t, CINCO - .2, "EN", "5 PAÍSES", 62, 140, side="us", still=True, c2=GOLD)
    for nm, key, lab, col, fg in (("Argentina", AR, "ARGENTINA", SKY, INK), ("Chile", CL, "CHILE", CLR, CREAM), ("Bolivia", BO, "BOLIVIA", GRN, CREAM), ("Brazil", BR, "BRASIL", GOLD, INK), ("Venezuela", VE, "VENEZUELA", CREAM, INK)):
        if t > key: x, y = at("c_" + nm, t); poptag(ctx, t, key, lab, x, min(max(y - 60, 600), 1360), 34, col, fg)
    poptag(ctx, t, VE + .5, "UBICACIONES ILUSTRATIVAS", 540, 1395, 26, CREAM)
    src(ctx, "Comité Selecto sobre China, Cámara de EE.UU., feb. 2026", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < M35 - .25: slab(ctx, t, a + .02, "EL MÁS FAMOSO:", "NEUQUÉN", 62, 140, side="ar")
    elif t < N50 - .2: slab(ctx, t, M35 - .25, "UNA ANTENA DE", f"{counter(0, 35, M35 - .2, M35 + .8, t)} METROS", 62, 136, side="ar", still=True)
    else: slab(ctx, t, N50 - .2, "PRESTADA POR", "50 AÑOS", 62, 140, side="ar", still=True, c2=CREAM)
    if t > M35 + .4: x, y = at("bldD", t); poptag(ctx, t, M35 + .4, "≈ 12 PISOS", x, cy_(y - 50), 40, CREAM)
    poptag(ctx, t, NQN, "ESTACIÓN DE ESPACIO LEJANO · BAJADA DEL AGRIO", 540, 610, 32, SKY)
    src(ctx, "Chequeado (act. 5/8/2026) · CONAE · Comité Selecto, Cámara de EE.UU.", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < CHI4 - .2: slab(ctx, t, a + .02, "WASHINGTON TEME QUE SIGAN", "SUS SATÉLITES MILITARES", 54, 96, side="us", c2=GOLD)
    else: slab(ctx, t, CHI4 - .2, "CHINA:", "«USO PACÍFICO»", 62, 124, side="cn", still=True, c2=SIG)
    if t > SATM: x, y = at("satE", t); poptag(ctx, t, SATM, "SATÉLITE MILITAR", x, cy_(y - 70), 36, USB, CREAM, b=CHI4)
    if t > PAZ: x, y = at("moonE", t); poptag(ctx, t, PAZ, "CIENCIA · LUNA", x, cy_(y + 120), 36, SIG)
    src(ctx, "Pentágono 29/12/2026 · Embajada china en EE.UU. (Liu Pengyu)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < CANC - .2: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "CHILE…", 62, 140, side="cl")
    elif t < ADV - .2: slab(ctx, t, CANC - .2, "CANCELÓ UN OBSERVATORIO", "CHINO", 56, 140, side="cl", still=True, c2=CNR)
    elif t < CH5 - .2: slab(ctx, t, ADV - .2, "DESPUÉS DE ADVERTENCIAS", "DE EE.UU.", 56, 136, side="us", still=True)
    else: slab(ctx, t, CH5 - .2, "CHINA LO LLAMÓ:", "«INJERENCIA»", 62, 124, side="cn", still=True, c2=CNR)
    poptag(ctx, t, ANTOF, "ANTOFAGASTA · CONGELADO 2025, CANCELADO ENE. 2026", 540, 610, 31, CLR, CREAM, b=CH5 - .1)
    poptag(ctx, t, CH5, "MOTIVO OFICIAL: EL CONVENIO NO ERA VÁLIDO", 540, 610, 33, CREAM)
    src(ctx, "Ex-Ante 26/1/2026 · CNN Chile 18/4/2025", popk(t, a + .4))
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
            if q > 0: ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 26 * q + 1, 0, 6.3); ctx.set_source_rgba(*((GOLD, FOAM, SIG)[i % 3]), q); ctx.fill()
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*SLATE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > SEGU + 1.4: scaled(ctx, 540, 1110, bounce(t, SEGU + 1.4), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1110, 40, GOLD))
def over6(ctx, t):
    a = S[6]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿CIENCIA", "O ESPIONAJE?", 62, 130, c2=GOLD)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=GOLD)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, GOLD, b=SEGU - .05); follow(ctx, t)

BOOMS = [(CANC + .1, 8)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): scanT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 44, GOLD))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "slide", "tape", "slide", "glitch", "tape")[j - 1], S[j] - .36, .2), E("blip", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "chinaespacio", "Red espacial china en Latinoamérica",
           cut + [E("blip", .15, .24), E("chime", PENT, .2), E("sparkle", MAYOR, .24), E("pop", .6, .2), E("thump", ACA, .24), E("swish", LAT, .2)]
           + [E("click", N2026, .2)] + [E("tick", N99 + k * .045, .08) for k in range(0, 40)] + [E("thump", N99, .24), E("sparkle", REC, .26)]
           + [E("click", COM, .2)] + [E("pop", ONCE + k * .07, .14) for k in range(11)] + [E("chime", CINCO, .2)] + [E("thump", k, .2) for k in (AR, BO, VE)] + [E("pop", k, .2) for k in (CL, BR)]
           + [E("slide", ANT, .2), E("thump", M35 + .1, .26), E("pop", NQN, .22), E("tick", N50, .2)]
           + [E("glitch", SEG, .16), E("blip", SATM, .2), E("chime", PAZ, .22)]
           + [E("glitch", LOCO, .16), E("impact", CANC + .1, .22), E("pop", ANTOF, .2), E("swish", ADV, .2), E("thump", INJ - .3, .26)]
           + [E("pop", ELEG, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", SEGU + 1.4, .26), E("pop", TEND + .25, .26)],
           style="synthwave", seed=691,
           stills=[0.0, 1.0, 2.5, ACA + .3, LAT + .5, S[1] + .5, N99 + .9, REC + .3, S[2] + .5, ONCE + .6, AR + .4, VE + .6, S[3] + .5, M35 + .9, N50 + .4, S[4] + .5, SATM + .4, PAZ + .6, S[5] + .5, CANC + .6, ADV + .5, INJ + .3, S[6] + .5, LEO + .4, SEGU + 1.6, TEND + .9])
