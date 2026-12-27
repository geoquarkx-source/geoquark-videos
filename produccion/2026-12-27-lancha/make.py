"""Reel 27/12/2026 — EE.UU. dice que atacó a 3 hombres cerca de Malpelo; la Armada de Colombia dice que rescató a 3 pescadores náufragos (18/12/2026). Video suelto. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "Pacífico y bengala": azul pizarra, manila de expediente, naranja salvavidas, rojo bengala, amarillo Colombia, verde rescate, espuma
SLATE = (.1, .17, .27); MAN = (.97, .88, .66); MAN2 = (.88, .76, .5); ORG = (1, .48, .1); RED = (.89, .23, .18); YEL = (1, .81, .12); GRN = (.13, .63, .42); FOAM = (.9, 1, .98)
INK = (.08, .1, .16); CREAM = (1, .96, .88); BLUE = (.18, .44, .82); DK = (.03, .06, .12)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=ORG)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=631, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (170, 120, 50); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("lancha", TOTAL + 0.1, W, H, P)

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
SIDES = {"us": ("VERSIÓN EE.UU.", RED, CREAM, -1), "co": ("VERSIÓN COLOMBIA", YEL, INK, 1), None: ("EXPEDIENTE · PACÍFICO", SLATE, CREAM, -1)}
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=RED, side=None):
    """cartel = CARPETA DE EXPEDIENTE manila con pestaña de color (de quién es la versión); entra deslizando desde el costado del país y se asienta con un giro"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf, sd = SIDES[side]
    k = 1 if still else eout(min(1, u / .28)); dx = 0 if still else sd * (1 - k) * 1100; rot = 0 if still else sd * .05 * math.exp(-max(0, u - .2) * 7) * math.sin(max(0, u - .2) * 18)
    ctx.save(); ctx.translate(540 + dx, y + h / 2); ctx.rotate(rot); ctx.translate(-540, -(y + h / 2))
    ctx.select_font_face(gq.FONT); ctx.set_font_size(32); tw = ctx.text_extents(lab)[4] + 60; tx = x + 30 if sd < 0 else x + w - 30 - tw
    gq.rrect(ctx, x + 12, y + 16, w, h, 22); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    gq.rrect(ctx, tx, y - 52, tw, 80, 18); ctx.set_source_rgba(*tc, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, lab, tx + tw / 2, y - 14, 32, tf, maxw=tw - 30)
    gq.rrect(ctx, x, y, w, h, 22); ctx.set_source_rgba(*MAN, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(x + 30, y + h - 26, w - 60, 4); ctx.set_source_rgba(*MAN2, 1); ctx.fill()
    for i in range(3): ctx.arc(x + w - 60 - i * 34, y + 34, 9, 0, 6.3); ctx.set_source_rgba(*MAN2, 1); ctx.fill()
    st(ctx, l1, 540, y + 84 + s1 * .36 * .95, s1 * .95, INK, maxw=900)
    st(ctx, l2, 540, y + 178 + s2 * .36 * .85, s2 * .85, c2, maxw=920)
    ctx.restore()
def hook(ctx, t):
    """gancho: carpeta partida en dos, mitad roja EE.UU. ATAQUE y mitad verde COLOMBIA RESCATE; la mitad verde se enciende en «rescató»"""
    x, y, w, h = 50, 230, 980, 330; on2 = t > RESC - .25; s2 = bounce(t, RESC - .25) if on2 else 1
    gq.rrect(ctx, x + 12, y + 16, w, h, 26); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 26); ctx.clip()
    ctx.move_to(x, y); ctx.line_to(x + w * .56, y); ctx.line_to(x + w * .44, y + h); ctx.line_to(x, y + h); ctx.close_path(); ctx.set_source_rgba(*RED, 1); ctx.fill()
    ctx.move_to(x + w * .56, y); ctx.line_to(x + w, y); ctx.line_to(x + w, y + h); ctx.line_to(x + w * .44, y + h); ctx.close_path(); ctx.set_source_rgba(*(GRN if on2 else (.3, .42, .38)), 1); ctx.fill()
    ctx.move_to(x + w * .56, y); ctx.line_to(x + w * .44, y + h); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(10); ctx.stroke(); ctx.restore()
    gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke()
    st(ctx, "EE.UU.:", 290, y + 105, 66, CREAM, maxw=400); st(ctx, "LOS ATACÓ", 280, y + 225, 96, YEL, maxw=430)
    scaled(ctx, 790, y + 165, s2, lambda: (st(ctx, "COLOMBIA:", 800, y + 105, 64, CREAM, maxw=400), st(ctx, "LOS RESCATÓ", 800, y + 225, 92, CREAM if on2 else (.7, .8, .76), maxw=420)))
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un salvavidas chiquito"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, r = x0 + size * .85, size * .36
    for i in range(4): ctx.arc(bx, y, r, i * math.pi / 2, (i + 1) * math.pi / 2); ctx.set_line_width(size * .2); ctx.set_source_rgba(*((ORG if fill != ORG else RED) if i % 2 == 0 else CREAM), 1); ctx.stroke()
    st(ctx, s, x + size * .4, y + size * 0.38, size, fg, maxw=tw - size * 2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
def viewfinder(ctx, t, a, b):
    """visor del "video del Comando Sur": esquinas, REC parpadeante, mira central"""
    if not a < t < b: return
    k = popk(t, a, b); L = 80
    for (cx, cy, sx, sy) in [(70, 600, 1, 1), (1010, 600, -1, 1), (70, 1390, 1, -1), (1010, 1390, -1, -1)]:
        ctx.move_to(cx, cy + sy * L); ctx.line_to(cx, cy); ctx.line_to(cx + sx * L, cy); ctx.set_source_rgba(1, 1, 1, .9 * k); ctx.set_line_width(8); ctx.stroke()
    if (t * 2) % 1 < .6: ctx.arc(110, 650, 13, 0, 6.3); ctx.set_source_rgba(1, .15, .15, k); ctx.fill()
    st(ctx, "REC · VIDEO DEL COMANDO SUR", 135, 662, 32, (1, 1, 1), k, anchor="l", maxw=700)
    cx, cy = 540, 980; ctx.arc(cx, cy, 70, 0, 6.3); ctx.set_source_rgba(1, 1, 1, .55 * k); ctx.set_line_width(4); ctx.stroke()
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]: ctx.move_to(cx + dx * 40, cy + dy * 40); ctx.line_to(cx + dx * 105, cy + dy * 105); ctx.stroke()
# ---- transición BARRIDO DE RADAR: disco oscuro que crece desde el centro con anillos y una aguja que gira
def radarT(ctx, t, tc, n):
    u = (t - tc) / .27
    if not -1 < u < 1: return
    cov = 1 - abs(u); R = 1250 * eout(cov * 1.1)
    ctx.arc(540, 960, R, 0, 6.3); ctx.set_source_rgba(*SLATE, .96); ctx.fill()
    for i in range(1, 6): ctx.arc(540, 960, i * 220, 0, 6.3); ctx.set_source_rgba(.3, 1, .6, .35 * cov); ctx.set_line_width(4); ctx.stroke()
    a = u * 4 + n; ctx.move_to(540, 960); ctx.arc(540, 960, R, a - .5, a); ctx.close_path(); ctx.set_source_rgba(.3, 1, .6, .35 * cov); ctx.fill()
    ctx.move_to(540, 960); ctx.line_to(540 + math.cos(a) * R, 960 + math.sin(a) * R); ctx.set_source_rgba(.5, 1, .7, .9 * cov); ctx.set_line_width(8); ctx.stroke()
# ---- dentro de la frase: SALPICADURA de gotas que sale del centro
ADV = [ATACO - .1, RESC - .25, MALP - .2, HIT - .1, SOB - .2, PESC - .2, MAL - .2, NIP - .2, ENC - .2, TUM - .4, SET - .2, MUER - .2, GUE - .2, ILEG - .2]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .5
        if not 0 < u < 1: continue
        for k in range(16):
            a = k * .393 + tc; r = 120 + 700 * eout(u); xx, yy = 540 + math.cos(a) * r, 960 + math.sin(a) * r * 1.3 - 300 * u * u
            ctx.arc(xx, yy, (16 + 7 * (k % 3)) * (1 - u * .5), 0, 6.3); ctx.set_source_rgba(*((FOAM, (.55, .85, 1), ORG)[k % 3]), (1 - u) * .9); ctx.fill()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[7] + D[7] + .05

def over0(ctx, t):
    hook(ctx, t)
    poptag(ctx, t, -.1, "¿A LOS MISMOS 3 HOMBRES?", 540, 1330, 46, YEL, b=ATACO + .1)
    if ATACO + .2 < t: x, y = at("drA", t); poptag(ctx, t, ATACO + .2, "DRON DE EE.UU.", x, cy_(y - 90), 40, CREAM)
    if t > RESC: x, y = at("shA", t); poptag(ctx, t, RESC, "BARCO MERCANTE", x - 60, cy_(y - 60), 40, GRN, CREAM)
    src(ctx, "Comando Sur 19/12/2026 · Armada de Colombia 20/12/2026", popk(t, .9))
def over1(ctx, t):
    a = S[1]
    if t < MALP - .25: slab(ctx, t, a + .02, "VIERNES", "18 DE DICIEMBRE", 64, 120, c2=RED)
    else: slab(ctx, t, MALP - .25, "CERCA DE LA ISLA", "MALPELO (COLOMBIA)", 62, 104, c2=BLUE)
    if t > MALP: x, y = at("malp", t); poptag(ctx, t, MALP, "ISLA MALPELO", x, cy_(y - 70), 42, CREAM)
    if t > MALP + .9: x, y = at("pin", t); poptag(ctx, t, MALP + .9, "~124 KM AL SUR: AQUÍ", x + 40, cy_(y + 150), 40, ORG)
    if t > COL1: x, y = at("colB", t); poptag(ctx, t, COL1, "COLOMBIA", x, cy_(y), 44, YEL)
    src(ctx, "Armada de Colombia: 67 millas náuticas al sur de Malpelo", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < HIT - .2: slab(ctx, t, a + .02, "EL COMANDO SUR DE EE.UU.", "MOSTRÓ UN VIDEO", 58, 116, c2=RED, side="us")
    elif t < SOB - .25: slab(ctx, t, HIT - .2, "«ATAQUE CINÉTICO» A", "UNA LANCHA NARCO", 60, 112, c2=RED, side="us", still=True)
    else: slab(ctx, t, SOB - .25, "SOBREVIVIERON 3", "«NARCOTERRORISTAS»", 62, 104, c2=RED, side="us", still=True)
    viewfinder(ctx, t, a + .1, SOB - .3)
    if t > LAN: x, y = at("lbC", t); poptag(ctx, t, LAN, "LANCHA DE BAJO PERFIL", x, cy_(y + 140), 40, CREAM, b=SOB - .3)
    src(ctx, "Comando Sur (SOUTHCOM), 19/12/2026, vía EFE", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < PESC - .25: slab(ctx, t, a + .02, "LA ARMADA COLOMBIANA", "CUENTA OTRA HISTORIA", 60, 104, c2=BLUE, side="co")
    elif t < DEL - .25: slab(ctx, t, PESC - .25, "3 PESCADORES QUE NAUFRAGARON", "POR EL MAL TIEMPO", 50, 110, c2=BLUE, side="co", still=True)
    else: slab(ctx, t, DEL - .25, "¿Y EL ATAQUE?", "NI UNA PALABRA", 62, 124, c2=RED, side="co", still=True)
    for i, (n, age) in enumerate([("fi0", "28"), ("fi1", "32"), ("fi2", "38")]):
        if PESC + i * .25 < t < DEL - .2: x, y = at(n, t); poptag(ctx, t, PESC + i * .25, f"{age} AÑOS", x, cy_(y - 40 - i % 2 * 70), 38, YEL)
    if t > DEL: x, y = at("cdD", t); poptag(ctx, t, DEL, "ARMADA DE COLOMBIA", x - 40, cy_(y - 60), 38, YEL)
    src(ctx, "Armada de Colombia, 20/12/2026 · MercoPress 22/12/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < TUM - .5: slab(ctx, t, a + .02, "SEGÚN LA ARMADA, UN BARCO", "MERCANTE LOS ENCONTRÓ", 54, 98, c2=GRN, side="co")
    else: slab(ctx, t, TUM - .5, "Y TERMINARON EN", "TUMACO (NARIÑO)", 62, 116, c2=GRN, side="co")
    if MERC < t < TUM - .5: x, y = at("shE", t); poptag(ctx, t, MERC, "BUQUE «POLAR CHILE»", x, cy_(y - 60), 40, CREAM)
    if t > TUM: x, y = at("tum", t); poptag(ctx, t, TUM, "TUMACO", x + 40, cy_(y - 70), 44, YEL)
    src(ctx, "Armada de Colombia · Cambio (dic. 2026)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < SET - .3: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "DESDE SEPT. DE 2025", 62, 112, c2=RED)
    elif t < MUER - .25:
        n = int(round(70 * eout(prog(t, SET - .1, SET + 2.0)))); slab(ctx, t, SET - .3, "EE.UU. YA ATACÓ", f"+{n} LANCHAS", 64, 130, c2=RED)
    else: slab(ctx, t, MUER - .25, "CON MÁS DE", "250 MUERTOS", 64, 136, c2=RED)
    if t > SET + .3: poptag(ctx, t, SET + .3, "CARIBE Y PACÍFICO", 540, 1330, 44, CREAM)
    src(ctx, "Conteo de WOLA al 11/12/2026, vía EFE / El Espectador", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < CRIT - .25: slab(ctx, t, a + .02, "WASHINGTON:", "«GUERRA A LOS CARTELES»", 64, 96, c2=RED, side="us")
    else: slab(ctx, t, CRIT - .25, "CRÍTICOS, INCLUSO REPUBLICANOS:", "«ES ILEGAL»", 50, 132, c2=RED)
    if GUE < t < CRIT - .3: x, y = at("eG", t); poptag(ctx, t, GUE, "GOBIERNO DE EE.UU.", x, cy_(y - 60), 40, CREAM)
    poptag(ctx, t, REP, "CRÍTICOS DE LOS ATAQUES", 540, 1330, 42, YEL)
    src(ctx, "El Espectador / EFE, 22/12/2026", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEGU
    if u <= 0 or t > TEND: return
    tap = SEGU + .95; on = t > tap; cy = 820; s = bounce(t, SEGU) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GRN if on else ORG), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(12); ctx.stroke()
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
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿ATAQUE O RESCATE?", "¿A QUIÉN LE CREÉS?", 66, 110, c2=RED)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=ORG)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(ATACO, 9), (HIT, 10)]
FS = [over0, over1, over2, over3, over4, over5, over6, over7]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t)
    for j in range(1, NS): radarT(ctx, t, S[j] - .04, j - 1)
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
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "slide", "glitch", "tape", "slide", "glitch", "tape")[j - 1], S[j] - .36, .2), E("blip", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "lancha", "EEUU Colombia lancha Malpelo",
           cut + [E("blip", .15, .2), E("riser_short", ATACO - .4, .16), E("boom", ATACO + .02, .2), E("impact", ATACO + .04, .2), E("pop", TRES0, .2), E("swish", COL0, .2), E("chime", RESC - .2, .24), E("sparkle", RESC, .2)]
           + [E("click", DIC, .2), E("thump", MALP + .5, .26), E("pop", MALP + .9, .22), E("pop", COL1, .2)]
           + [E("tick", COM + k * .14, .1) for k in range(6)] + [E("riser_short", HIT - .45, .16), E("boom", HIT, .22), E("impact", HIT + .03, .2), E("pop", SOB, .2), E("thump", NARCO, .24)]
           + [E("swish", OTRA, .2), E("thump", NAUF - .3, .24), E("glitch", NAUF + .4, .16)] + [E("pop", PESC + k * .25, .2) for k in range(3)] + [E("slide", DEL - .25, .2), E("thump", NIP, .26)]
           + [E("chime", MERC, .2), E("swish", ENC - .5, .2), E("pop", ENC, .22), E("slide", TUM - .5, .2), E("sparkle", TUM, .22)]
           + [E("swish", LOCO, .2), E("click", SEPT, .2)] + [E("tick", SET - .1 + k * .1, .12) for k in range(18)] + [E("thump", MUER, .3), E("impact", MUER + .02, .18)]
           + [E("pop", GUE - .2, .22), E("slide", CRIT - .25, .2), E("thump", ILEG - .2, .28), E("thump", ILEG + .05, .22)]
           + [E("pop", ATQ, .24), E("pop", RES7 + .1, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", TODOS - .2, .26), E("pop", TEND + .25, .26)],
           style="cinematic", seed=631,
           stills=[0.0, 1.0, ATACO + .4, RESC + .5, S[1] + .5, MALP + .5, MALP + 1.2, COL1 + .3, S[2] + .5, HIT + .5, SOB + .6, NARCO + .5, S[3] + .5, PESC + .8, NAUF + 1.5, DEL + .5, S[4] + .5, MERC + .6, ENC + .5, TUM + .6, S[5] + .5, SET + 1.0, MUER + .5, S[6] + .5, GUE + .5, CRIT + .5, ILEG + .5, S[7] + .5, LEO + .4, SEGU + .5, SEGU + 1.3, TEND + .9])
