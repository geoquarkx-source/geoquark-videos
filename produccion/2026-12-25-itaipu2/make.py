"""Reel 25/12/2026 — Itaipú: el 31/12 vence el precio y Brasil ya fijó solo uno más bajo. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "atardecer de represa": violeta represa, ámbar luz, rojo Paraguay, verde Brasil, celeste agua, crema papel, tinta
VIO = (.29, .2, .55); AMB = (1, .72, .16); PYR = (.85, .16, .18); BRG = (.07, .6, .29); CEL = (.33, .82, .9); CRE = (1, .97, .9); INK = (.09, .09, .16); NAV = (.12, .1, .28); SAL = (1, 1, 1); OCR = AMB
WHITE = (1, 1, 1); DK = (.06, .05, .14)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=AMB)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {}
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=551, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (120, 60, 80); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("itaipu2", TOTAL + 0.1, W, H, P)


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
def bolt(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.move_to(4, -20); ctx.line_to(-10, 3); ctx.line_to(0, 3); ctx.line_to(-4, 20); ctx.line_to(10, -3); ctx.line_to(0, -3); ctx.close_path(); ctx.set_source_rgba(*col, 1); ctx.fill(); ctx.restore()
def slab(ctx, t, a, l1, l2, s1=58, s2=116, b=None, still=False, c2=PYR):
    """cartel = FACTURA DE LUZ: papel con borde dentado arriba, banda ámbar "FACTURA DE LUZ · ITAIPÚ" con rayo, código de barras; baja como un ticket que sale de la impresora"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 60, 232, 960, 300; k = 1 if still else eout(min(1, u / .28)); bo = 0 if still else 16 * math.exp(-u * 7) * math.sin(u * 18)
    ctx.save(); ctx.translate(0, -(1 - k) * 540 + bo); ctx.rotate(0 if still else -.012 * math.exp(-u * 5) * math.sin(u * 14))
    def paper(dx, dy):
        ctx.move_to(x + dx, y + 26 + dy)
        for q in range(25): ctx.line_to(x + dx + q * 40 + 20, y + dy + (0 if q % 2 else 12)); ctx.line_to(x + dx + q * 40 + 40, y + 26 + dy - 14 * (q % 2))
        ctx.line_to(x + w + dx, y + h + dy); ctx.line_to(x + dx, y + h + dy); ctx.close_path()
    paper(8, 14); ctx.set_source_rgba(0, 0, 0, .35); ctx.fill(); paper(0, 0); ctx.set_source_rgba(*CRE, .98); ctx.fill()
    ctx.rectangle(x, y + 22, w, 62); ctx.set_source_rgba(*AMB, 1); ctx.fill(); bolt(ctx, x + 48, y + 53, 1.25, INK)
    st(ctx, "FACTURA DE LUZ  ·  ITAIPÚ", x + 84, y + 66, 34, INK, font=gq.FONT, anchor="l", maxw=560)
    for q in range(22): ctx.rectangle(x + w - 230 + q * 9, y + 34, 3 + (q * 7 % 4), 38); ctx.set_source_rgba(*INK, 1); ctx.fill()
    st(ctx, l1, 540, y + 140 + s1 * .36 * .95, s1 * .95, INK, maxw=880)
    st(ctx, l2, 540, y + 236 + s2 * .36 * .9, s2 * .9, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con RAYO a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 40), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(x0 + size * .85, y, size * .55, 0, 6.3); ctx.set_source_rgba(*INK, 1); ctx.fill(); bolt(ctx, x0 + size * .85, y, size / 48, AMB)
    st(ctx, s, x + size * .55, y + size * 0.38, size, fg, maxw=tw - size * 1.9)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "PARAGUAY VS. BRASIL"; ctx.select_font_face(gq.FONT); ctx.set_font_size(34); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 150, tw, 54, 27); ctx.set_source_rgba(*NAV, .94); ctx.fill_preserve(); ctx.set_source_rgba(*AMB, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 189, 34, AMB); ctx.restore()
# ---- transición CORTINA DE AGUA: franjas verticales que caen como el vertedero de la represa
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .42
    if not -1 < u < 1: return
    cols = [CEL, (.2, .6, .85), SAL, (.15, .45, .75)]
    for i in range(12):
        d = ((i * 5 + n * 3) % 12) / 12 * .45
        v = (u + 1) * 1.15 - d
        if v <= 0 or v >= 2: continue
        top = -200 + 2300 * max(0, v - 1); bot = -200 + 2300 * min(1, v)
        ctx.rectangle(i * 90, top, 92, bot - top); ctx.set_source_rgba(*cols[i % 4], 1); ctx.fill()
def cloud(ctx, x, y, r, a=1):
    bolt(ctx, x, y, r / 20, AMB)
# ---- corte dentro de la frase: DESTELLO ELÉCTRICO (rayitos que salen del centro)
def pulse(ctx, t):
    for i, tc in enumerate(ADV):
        u = (t - tc) / .45
        if not 0 < u < 1: continue
        for k in range(8):
            a_ = k * .785 + i; r0 = 120 + 600 * eout(u); x0, y0 = 540 + math.cos(a_) * r0, 960 + math.sin(a_) * r0 * 1.2
            ctx.move_to(x0, y0)
            for j in range(4): ctx.line_to(x0 + math.cos(a_) * 40 * (j + 1) + (18 if j % 2 else -18) * math.sin(a_), y0 + math.sin(a_) * 48 * (j + 1) + (18 if j % 2 else -18) * math.cos(a_))
            ctx.set_source_rgba(*AMB, .8 * (1 - u)); ctx.set_line_width(9); ctx.stroke()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[6] + D[6] + .05
ADV = [BR2 - .15, N87 - .15, BRA - .2, PAR - .15, D31 - .15, REE - .15, PRO - .15, P27 - .15, N22 - .15, HEC - .2, LEO - .2]

def over0(ctx, t):
    if t < BR2 - .2: slab(ctx, t, -1, "ITAIPÚ: EN 6 DÍAS", "VENCE EL PRECIO", 62, 120, still=True)
    else: slab(ctx, t, BR2 - .2, "…Y BRASIL YA FIJÓ SOLO", "UNO MÁS BAJO", 56, 120, c2=BRG)
    if PYBR < t < BR2 + .6:
        x, y = at("yA", t); poptag(ctx, t, PYBR, "PARAGUAY", x, cy_(y - 60), 40, PYR, SAL)
        x, y = at("tA", t); poptag(ctx, t, PYBR + .35, "BRASIL", x, cy_(y - 60), 40, BRG, SAL)
    if BAJ + .2 < t < S[1] - .3: x, y = at("twA", t); poptag(ctx, t, BAJ + .2, "-27,7 %", x, cy_(y - 40), 52, AMB)
    src(ctx, "Acuerdo tarifario 2024–2026 · ANEEL (Brasil), 16/12/2026", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < N87 - .2: slab(ctx, t, a + .02, "LA REPRESA ES", "MITAD Y MITAD", 62, 124)
    else: slab(ctx, t, N87 - .2, "LE DA A PARAGUAY EL", cnt(t, N87, N87 + 1.2, 0, 87) + " % DE SU LUZ", 56, 112)
    if a + .4 < t < N87 - .3: x, y = at("itB", t); poptag(ctx, t, a + .4, "ITAIPÚ", x, cy_(y - 70), 44, AMB)
    src(ctx, "Tratado de Itaipú (1973) · Itaipú vía RTP: 87 % del consumo de Paraguay (2025)", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < BRA - .2: slab(ctx, t, a + .02, "2023:", "DEUDA DE LA OBRA, PAGADA", 62, 88, c2=BRG)
    elif t < PAR - .2: slab(ctx, t, BRA - .2, "BRASIL QUIERE", "LUZ MÁS BARATA", 60, 118, c2=BRG)
    else: slab(ctx, t, PAR - .2, "PARAGUAY:", "PRECIO ALTO = PLATA", 62, 104, c2=PYR)
    src(ctx, "Gazeta do Povo (7/5/2024): la deuda terminó en febrero de 2023", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < D31 - .2: slab(ctx, t, a + .02, "2024: UNA TREGUA", "US$ 19,28 POR KW", 60, 110)
    elif t < REE - .2: slab(ctx, t, D31 - .2, "VALE HASTA EL", "31/12/2026", 62, 140)
    else: slab(ctx, t, REE - .2, "¿Y DESPUÉS?", "NO HAY REEMPLAZO", 62, 112)
    if TRE + .2 < t < D31 - .2: poptag(ctx, t, TRE + .2, "POR KW DE POTENCIA, AL MES", 540, 1330, 40, AMB)
    src(ctx, "Itaipú (9/5/2024) · The Rio Times (16/12/2026)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < PRO - .2: slab(ctx, t, a + .02, "16/12: EL REGULADOR", "DE BRASIL (ANEEL)", 60, 104, c2=BRG)
    elif t < P27 - .2: slab(ctx, t, PRO - .2, "FIJÓ UNA TARIFA", "PROVISORIA PARA 2027", 60, 96)
    else: slab(ctx, t, P27 - .2, "MÁS BAJA:", "-27,7 %", 62, 150, c2=BRG)
    if P27 + .4 < t < S[5] - .3: x, y = at("twE", t); poptag(ctx, t, P27 + .4, "US$ 17,66 → 12,76", x - 80, cy_(y - 50), 42, AMB)
    if PRO + .3 < t < P27 - .2: poptag(ctx, t, PRO + .3, "SIN ACUERDO CON PARAGUAY", 540, 1330, 40, AMB)
    src(ctx, "ANEEL, 16/12/2026 · Paraíba Business (17/12/2026)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < N22 - .2: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 62, 150)
    elif t < HEC - .3: slab(ctx, t, N22 - .2, "2022: BRASIL", "HIZO LO MISMO", 62, 124)
    else: slab(ctx, t, HEC - .3, "UN ECONOMISTA PARAGUAYO:", "“HECHO CONSUMADO”", 52, 100)
    if N22 + .9 < t < HEC - .3: x, y = at("mkF", t); poptag(ctx, t, N22 + .9, "TARIFA 2023: -38,9 %", x, cy_(y - 60), 42, AMB)
    src(ctx, "Última Hora (Paraguay), 25/12/2022, César Barreto Otazú", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, 0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(BRG if on else PYR), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CRE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(12):
            a_ = i * .524; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: cloud(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 40 * q + .1)
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*OCR, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > FIR: scaled(ctx, 540, 1110, bounce(t, FIR), lambda: tag(ctx, "CUANDO FIRMEN, TE LO CUENTO", 540, 1110, 44, AMB))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿LUZ MÁS BARATA", "O PLATA PARA PARAGUAY?", 58, 92)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, AMB, b=SEG - .05); follow(ctx, t)

BOOMS = [(PRO + .18, 6), (HEC + .22, 7)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 46, AMB))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("tape", "swish", "slide", "click", "swish", "slide")[j - 1], S[j] - .36, .24), E("pop", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "itaipu2", "Itaipu vence el precio y Brasil ya fijo uno mas bajo",
           cut + [E("blip", .1, .2)] + [E("tick", .15 + k * .22, .14) for k in range(6)] + [E("thump", PYBR, .2), E("pop", PYBR + .35, .2), E("glitch", BR2, .22), E("thump", BAJ, .26), E("sparkle", BAJ + .2, .2)]
           + [E("chime", MIT, .22), E("click", MIT + .3, .2)] + [E("tick", N87 + k * .1, .1) for k in range(12)] + [E("sparkle", N87 + 1.25, .24)]
           + [E("whoosh", DEU, .2)] + [E("pop", DEU + k * .12, .12) for k in range(6)] + [E("impact", PAG, .28), E("slide", BRA, .22), E("thump", PAR, .24)]
           + [E("click", N24, .2), E("pop", TRE, .22), E("chime", D31, .2), E("glitch", REE, .22)]
           + [E("blip", N16, .2), E("riser_short", PRO - .5, .14), E("boom", PRO + .18, .3), E("sparkle", P27, .2), E("tick", P27 + .2, .14)]
           + [E("tape", LOCO, .2), E("slide", N22, .2), E("impact", N22 + .68, .24), E("riser_short", HEC - .45, .14), E("thump", HEC + .22, .32)]
           + [E("pop", Q + .1, .22), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("chime", FIR, .24), E("pop", TEND + .25, .26)],
           style="synthwave", seed=551,
           stills=[0.0, .8, 1.6, PYBR + .4, BR2 + .4, BAJ + .5, S[1] + .4, MIT + .4, N87 + .6, N87 + 1.5, S[2] + .4, DEU + .5, PAG + .4, BRA + .5, PAR + .5, S[3] + .4, TRE + .4, D31 + .5, REE + .6, S[4] + .4, PRO + .3, PRO + .6, P27 + .7, S[5] + .4, N22 + 1.0, HEC + .2, HEC + .7, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, TEND + .2, TEND + .9])
