"""Reel 31/12/2026 — EE.UU. bombardeó La Habana y Trump dice que hablan todos los días. Video suelto. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "Caribe en alerta": azul marino, coral, turquesa, mostaza, papel de télex, verde menta; azul EE.UU.
NAVY = (.08, .12, .2); CORAL = (1, .44, .35); TEAL = (.12, .71, .66); MUS = (.96, .72, .2); PAPER = (1, .95, .8); CREAM = (1, .97, .9); INK = (.07, .09, .14); DK = (.02, .04, .08)
USB = (.17, .29, .6); MINT = (.2, .78, .47); RED = (.88, .2, .17); SLATE = (.25, .3, .38); GOLD = MUS; YEL = MUS; FOAM = (.95, .97, 1); GRN = MINT
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=TEAL)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=701, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (70, 20, 30); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("cubaataque", TOTAL + 0.1, W, H, P)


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
SIDES = {"us": ("EE.UU.", USB, CREAM), "cu": ("CUBA", CORAL, INK), "la": ("LATINOAMÉRICA", TEAL, INK), None: ("GEOQUARK", MUS, INK)}
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=RED, side=None):
    """cartel = CABLE URGENTE: hoja de télex color papel con agujeros de arrastre a los lados, sello URGENTE, baja como si saliera impresa"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf = SIDES[side]
    k = 1 if still else eout(min(1, u / .3)); cliph = h * k if not still else h
    ctx.save(); ctx.rectangle(0, 0, W, y + cliph + 30); ctx.clip()
    gq.rrect(ctx, x + 12, y + 16, w, h, 14); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    ctx.rectangle(x, y, w, h); ctx.set_source_rgba(*PAPER, .99); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke()
    for i in range(11):
        for xx in (x + 22, x + w - 22): ctx.arc(xx, y + 18 + i * 24.5, 6, 0, 6.3); ctx.set_source_rgba(*INK, .55); ctx.fill()
    for i in range(0, h, 7): ctx.rectangle(x + 40, y + i, w - 80, 1.5); ctx.set_source_rgba(.3, .25, .1, .05); ctx.fill()
    ctx.save(); ctx.translate(x + w - 125, y + 48); ctx.rotate(.12); ctx.set_source_rgba(*RED, .8); ctx.set_line_width(4); gq.rrect(ctx, -70, -20, 140, 38, 7); ctx.stroke(); st(ctx, "URGENTE", 0, 9, 24, RED, .8, maxw=130); ctx.restore()
    ctx.select_font_face(gq.FONT); ctx.set_font_size(30); tw = ctx.text_extents(lab)[4] + 44
    gq.rrect(ctx, 540 - tw / 2, y - 26, tw, 52, 10); ctx.set_source_rgba(*tc, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke(); st(ctx, lab, 540, y + 11, 30, tf, maxw=tw - 20)
    st(ctx, l1, 540, y + 96 + s1 * .36 * .95, s1 * .95, INK, maxw=860)
    st(ctx, l2, 540, y + 196 + s2 * .36 * .85, s2 * .85, c2, maxw=880)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un tubo de teléfono"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.5); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, r = x0 + size * .95, size * .42; ic = INK if fill in (MUS, CREAM, PAPER, TEAL, MINT, CORAL) else CREAM
    ctx.save(); ctx.translate(bx, y); ctx.rotate(-.6); ctx.set_source_rgba(*ic, 1); gq.rrect(ctx, -r * .95, -r * .22, r * 1.9, r * .44, r * .2); ctx.fill()
    for q in (-1, 1): ctx.arc(q * r * .8, r * .25, r * .3, 0, 6.3); ctx.fill()
    ctx.restore()
    st(ctx, s, x + size * .45, y + size * 0.38, size, fg, maxw=tw - size * 2.2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición CABLE CORTADO: banda diagonal turquesa con bordes coral y un cable de teléfono ondulado
def cordT(ctx, t, tc, n):
    u = (t - tc) / .34
    if not -1 < u < 1: return
    d = 1 if n % 2 else -1; x0 = -1300 - u * 2600 if u < 0 else -1300 - (eout(u)) * 2600
    ctx.save(); ctx.translate(540, 960); ctx.rotate(d * .5); ctx.scale(d, 1)
    ctx.rectangle(x0, -1700, 2600, 3400); ctx.set_source_rgba(*NAVY, .98); ctx.fill()
    for j, c in enumerate((TEAL, CORAL)):
        ctx.rectangle(x0 - 130 - j * 100, -1700, 100, 3400); ctx.set_source_rgba(*c, .98); ctx.fill()
        ctx.rectangle(x0 + 2600 + j * 100, -1700, 100, 3400); ctx.set_source_rgba(*c, .98); ctx.fill()
    ctx.set_line_width(14); ctx.set_source_rgba(*RED, 1)
    for yy in range(-1700, 1700, 8):
        xx = x0 + 1300 + 60 * math.sin(yy / 22)
        ctx.line_to(xx, yy) if yy > -1700 else ctx.move_to(xx, yy)
    ctx.stroke(); ctx.restore()
# ---- dentro de la frase: RING (arcos de teléfono que suena a los dos lados)
ADVL = [BOMB, TODOS, N32, AST, AMEN, ROMP, N1961, RUB, TODA, NONEG, MIL, COND]
def pulse(ctx, t):
    for j, tc in enumerate(ADVL):
        u = (t - tc) / .5
        if not 0 < u < 1: continue
        for q in (-1, 1):
            for k in range(3):
                v = u - k * .12
                if v <= 0: continue
                r = 40 + 70 * k + 40 * eout(v); a = (1 - v) * .9
                ctx.set_line_width(11); ctx.set_source_rgba(*(CORAL if j % 2 else TEAL), a)
                c = 0 if q > 0 else math.pi; ctx.arc(540 + q * 380, 600, r, c - .6, c + .6); ctx.stroke()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[6] + D[6] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))
def serie(ctx, t): pass

def over0(ctx, t):
    slab(ctx, t, -1, "EE.UU. BOMBARDEÓ LA HABANA…", "¿Y AHORA HABLAN TODOS LOS DÍAS?", 64, 84, still=True, c2=RED, side="us")
    x, y = at("eA", t); poptag(ctx, t, .25, "EE.UU.", x, cy_(y - 50), 40, USB, CREAM)
    x, y = at("tA", t); poptag(ctx, t, .55, "CUBA", x, cy_(y - 50), 40, CORAL)
    x, y = at("portA", t); poptag(ctx, t, HAB, "PUERTO DE LA HABANA · 28/12", x, 640, 34, MUS)
    src(ctx, "La Nación 28/12/2026 · Trump, 30/12/2026 (EFE vía Diario Libre)", popk(t, 1.2))
def over1(ctx, t):
    a = S[1]
    if t < N32 - .25: slab(ctx, t, a + .02, "LUNES 28, DE MADRUGADA", "AVIONES F-35", 60, 120, side="us", c2=USB)
    else: slab(ctx, t, N32 - .25, f"{counter(0, 32, N32 - .2, BOMBAS + .2, t)}", "BOMBAS GUIADAS", 140, 100, side="us", still=True, c2=RED)
    poptag(ctx, t, MAD, "≈ 3:00, HORA DE CUBA", 540, 640, 38, PAPER)
    if t > AST: x, y = at("craneB", t); poptag(ctx, t, AST, "ASTILLERO DEL PUERTO", x, cy_(y - 40), 40, MUS)
    src(ctx, "Hegseth y Trump vía La Nación 28/12/2026 · EFE", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < CUBA2 - .25: slab(ctx, t, a + .02, "WASHINGTON DICE:", "«DRONES Y MISILES»", 60, 118, side="us", c2=USB)
    elif t < ROMP - .2: slab(ctx, t, CUBA2 - .25, "CUBA:", "«NO ES VERDAD»", 62, 124, side="cu", c2=RED)
    else: slab(ctx, t, ROMP - .2, "Y ROMPIÓ", "RELACIONES", 62, 140, side="cu", still=True, c2=RED)
    x, y = at("tableC", t); poptag(ctx, t, AMEN, "«AMENAZA DIRECTA PARA EE.UU.»", 540, 1330, 36, USB, CREAM, b=CUBA2)
    poptag(ctx, t, AMEN + .4, "REUTERS NO PUDO VERIFICAR LAS IMÁGENES", 540, 640, 30, PAPER, b=ROMP)
    if t > ROMP + .3: x, y = at("brC", t); poptag(ctx, t, ROMP + .3, "RUPTURA DIPLOMÁTICA", x, cy_(y - 70), 40, CORAL)
    src(ctx, "La Nación 28/12 · canciller Bruno Rodríguez (EFE 28/12/2026)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < N1961 - .2: slab(ctx, t, a + .02, "EL CHOQUE MÁS DIRECTO", "ENTRE LOS DOS…", 62, 118, c2=NAVY)
    else: slab(ctx, t, N1961 - .2, "DESDE", "1961", 62, 150, still=True, c2=RED)
    if t > BAH: x, y = at("boatD", t); poptag(ctx, t, BAH, "BAHÍA DE COCHINOS", x, cy_(y - 40), 40, TEAL)
    poptag(ctx, t, N1961 + .5, "65 AÑOS", 540, 1330, 44, MUS)
    src(ctx, "La Nación 28/12/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < RUB - .2: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "TRUMP…", 62, 140, side="us", c2=USB)
    elif t < LAH - .2: slab(ctx, t, RUB - .2, "«RUBIO HABLA CON ELLOS", "A TODA HORA»", 56, 124, side="us", still=True, c2=USB)
    elif t < NONEG - .15: slab(ctx, t, LAH - .2, "LA HABANA:", "«HAY COMUNICACIÓN…»", 62, 112, side="cu", c2=TEAL)
    else: slab(ctx, t, NONEG - .15, "…PERO NO", "NEGOCIACIÓN", 62, 136, side="cu", still=True, c2=RED)
    x, y = at("tE", t); poptag(ctx, t, COM, "COMUNICACIÓN: SÍ", x - 60, cy_(y - 60), 36, MINT)
    poptag(ctx, t, NONEG, "NEGOCIACIÓN: NO", x - 60, cy_(y + 30), 36, CORAL)
    src(ctx, "Trump en Mar-a-Lago 30/12 · vicecanciller Fernández de Cossío (EFE 30/12/2026)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    slab(ctx, t, a + .02, "LATINOAMÉRICA", "SE PARTIÓ", 62, 140, side="la", c2=RED)
    x, y = at("p_CU", t); poptag(ctx, t, a + .3, "CUBA", x, y - 50, 32, MUS)
    x, y = at("p_AR", t); poptag(ctx, t, MIL, "MILEI: APOYÓ", x + 120, min(y - 60, 1290), 38, MINT)
    x, y = at("p_BR", t); poptag(ctx, t, BRA, "BRASIL: CONDENÓ", x, y - 60, 38, CORAL)
    x, y = at("p_MX", t); poptag(ctx, t, MEX, "MÉXICO: CONDENÓ", x + 60, y - 60, 38, CORAL)
    src(ctx, "La Nación 28/12 · El Ancasti y Ámbito 28/12/2026", popk(t, a + .4))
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
            if q > 0: ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 26 * q + 1, 0, 6.3); ctx.set_source_rgba(*((MUS, FOAM, TEAL)[i % 3]), q); ctx.fill()
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*SLATE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > SEGU + 1.4: scaled(ctx, 540, 1110, bounce(t, SEGU + 1.4), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1110, 40, GOLD))
def over6(ctx, t):
    a = S[6]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿DIÁLOGO", "O MÁS BOMBAS?", 62, 130, c2=RED)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=TEAL)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, MUS, b=SEGU - .05); follow(ctx, t)

BOOMS = [(N32 + .6, 9), (AST + .1, 7), (ROMP + .1, 5)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): cordT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 44, MUS))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "slide", "tape", "slide", "glitch", "tape")[j - 1], S[j] - .36, .2), E("blip", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "cubaataque", "EEUU bombardeó La Habana",
           cut + [E("impact", .08, .22), E("thump", BOMB, .26), E("pop", .25, .2), E("pop", .55, .2), E("swish", HAB, .2), E("chime", TRUMP, .2), E("click", TODOS, .2)]
           + [E("tick", MAD, .2), E("swish", F35, .24)] + [E("tick", N32 + k * .045, .08) for k in range(0, 32)] + [E("boom", N32 + .6, .3), E("thump", AST + .1, .28)]
           + [E("click", WAS, .2), E("blip", DRO, .2), E("pop", MIS, .2), E("sparkle", AMEN, .2), E("glitch", NIEGA, .18), E("impact", ROMP + .1, .24)]
           + [E("slide", CHO, .2), E("tape", BAH, .2)] + [E("tick", BAH + k * .2, .12) for k in range(6)] + [E("thump", N1961, .26)]
           + [E("glitch", LOCO, .16), E("chime", RUB, .2)] + [E("tick", TODA + k * .08, .1) for k in range(10)] + [E("pop", LAH, .2), E("sparkle", COM, .2), E("thump", NONEG, .26)]
           + [E("swish", LAT, .2), E("pop", MIL, .22), E("thump", BRA, .22), E("thump", MEX, .22)]
           + [E("pop", ELEG, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", SEGU + 1.4, .26), E("pop", TEND + .25, .26)],
           style="electro", seed=701,
           stills=[0.0, 1.0, 2.5, TODOS + .3, S[1] + .5, MAD + .4, N32 + .5, N32 + 1.2, AST + .5, S[2] + .5, AMEN + .4, NIEGA + .3, ROMP + .6, S[3] + .5, BAH + .5, N1961 + .6, S[4] + .5, RUB + .5, TODA + .3, COM + .3, NONEG + .4, S[5] + .5, MIL + .3, MEX + .4, S[6] + .5, LEO + .4, SEGU + 1.6, TEND + .9])
