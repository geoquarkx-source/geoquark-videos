"""Reel 24/12/2026 — Fronteras minadas PARTE 2: Ecuador–Perú (25/12/2026). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "selva y niebla": verde selva profundo, esmeralda, niebla, naranja gallito, amarillo Ecuador, rojo Perú, crema
JUN = (.05, .24, .19); EME = (.18, .62, .42); MIS = (.86, .92, .9); ORA = (1, .42, .1); YEL = (1, .82, .2); RED = (.85, .06, .14); CRE = (1, .97, .9); INK = (.06, .1, .09)
WHITE = (1, 1, 1); DK = (.02, .08, .06); FOR = (.18, .62, .36)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=ORA)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {0: [("y", 2.79)], 1: [("Hoy,", .89), ("la", 3.26)], 2: [("Y", 3.14)], 3: [("Le", 2.63), ("y", 4.65)], 4: [("ya", 2.14), ("Perú", 4.02)], 5: [("A", .69), ("Y", 3.03), ("murió", 5.94)], 6: [("Te", 2.69), ("Seguí", 4.27)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=521, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("cenepa", TOTAL + 0.1, W, H, P)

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
def contours(ctx, x, y, w, h, t):
    """curvas de nivel de mapa militar"""
    ctx.save(); gq.rrect(ctx, x, y, w, h, 18); ctx.clip(); ctx.set_line_width(2.5)
    for k in range(9):
        cx, cy = x + w * (.78 if k % 2 else .2), y + h * (.3 if k < 5 else .85); r = 40 + (k % 5) * 46
        ctx.new_path(); ctx.save(); ctx.translate(cx, cy); ctx.scale(1.6, 1); ctx.arc(0, 0, r + 4 * math.sin(t * 1.2 + k), 0, 6.3); ctx.restore(); ctx.set_source_rgba(*EME, .35); ctx.stroke()
    ctx.restore()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=ORA):
    """cartel = MAPA TOPOGRÁFICO MILITAR: panel verde selva con curvas de nivel, borde naranja, brújula en la esquina; se DESPLIEGA de arriba hacia abajo"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 230, 980, 280; k = 1 if still else eout(min(1, u / .28)); k2 = 1 + (0 if still else .05 * math.exp(-u * 8) * math.sin(u * 30))
    ctx.save(); ctx.translate(540, y); ctx.scale(1, k * k2); ctx.translate(-540, -y); ctx.translate(0, 3 * math.sin(t * 1.3))
    gq.rrect(ctx, x + 12, y + 14, w, h, 18); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*JUN, .97); ctx.fill(); contours(ctx, x, y, w, h, t)
    for i in range(1, 4): ctx.move_to(x + w * i / 4, y); ctx.line_to(x + w * i / 4, y + h); ctx.set_source_rgba(1, 1, 1, .07); ctx.set_line_width(2); ctx.stroke()
    gq.rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*ORA, 1); ctx.set_line_width(8); ctx.stroke()
    cx, cy = x + w - 52, y + 52; ctx.arc(cx, cy, 30, 0, 6.3); ctx.set_source_rgba(*CRE, .9); ctx.set_line_width(4); ctx.stroke()
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(.3 * math.sin(t * 2)); ctx.move_to(0, -26); ctx.line_to(8, 0); ctx.line_to(-8, 0); ctx.close_path(); ctx.set_source_rgba(*RED, 1); ctx.fill(); ctx.move_to(0, 26); ctx.line_to(8, 0); ctx.line_to(-8, 0); ctx.close_path(); ctx.set_source_rgba(*CRE, 1); ctx.fill(); ctx.restore()
    st(ctx, l1, 540, y + 92 + s1 * .36 * .95, s1 * .95, CRE, maxw=820)
    st(ctx, l2, 540, y + 198 + s2 * .36 * .92, s2 * .92, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = HOJA: píldora con punta de hoja a la izquierda y nervadura"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.0); x = min(max(x, tw / 2 + 40), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    lx, ly = x0 + 4, y; ctx.save(); ctx.translate(lx, ly); ctx.rotate(-.5); ctx.move_to(-size * .9, 0); ctx.curve_to(-size * .4, -size * .55, size * .4, -size * .45, size * .6, 0); ctx.curve_to(size * .4, size * .45, -size * .4, size * .55, -size * .9, 0)
    ctx.set_source_rgba(*EME, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke(); ctx.move_to(-size * .8, 0); ctx.line_to(size * .5, 0); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
    st(ctx, s, x + size * .2, y + size * 0.38, size, fg, maxw=tw - size * 1.6)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "FRONTERAS MINADAS · PARTE 2"; ctx.select_font_face(gq.FONT); ctx.set_font_size(36); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*JUN, .94); ctx.fill_preserve(); ctx.set_source_rgba(*ORA, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 173, 36, YEL); ctx.restore()
# ---- transición HOJAS DE SELVA: una lluvia de hojas gigantes que barre la pantalla
def leaf(ctx, x, y, s, rot, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); ctx.move_to(-1, 0); ctx.curve_to(-.5, -.62, .5, -.5, 1, 0); ctx.curve_to(.5, .5, -.5, .62, -1, 0)
    ctx.set_source_rgba(*col, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(.03); ctx.stroke(); ctx.move_to(-.9, 0); ctx.line_to(.9, 0); ctx.set_line_width(.025); ctx.stroke(); ctx.restore()
LC = [(.12, .48, .3), (.2, .62, .36), (.08, .36, .24), (.3, .7, .4), (.15, .55, .32)]
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .45
    if not -1 < u < 1: return
    d = 1 if n % 2 else -1
    for k in range(18):
        x = 540 + d * (u * 2300 - (k % 6) * 140 + 300) ; y = -200 + (k * 137) % 2300 + u * 260
        leaf(ctx, x, y, 330 + (k % 4) * 60, (k * .9) + u * 1.5 * d, LC[k % 5])
# ---- corte dentro de la frase: HOJITAS que estallan desde el centro
ADV = [PAZ - .1, CHI, OTRA - .1, CEN - .15, CON - .2, DOS - .2, DES - .1, QUE - .15, N25 - .15, N09 - .2, QUI - .2, ZON - .2, HEL - .2, NOV - .2, MUR - .25, LEO - .2]
def pulse(ctx, t):
    for i, tc in enumerate(ADV):
        u = (t - tc) / .6
        if not 0 < u < 1: continue
        for k in range(10):
            a = k * .628 + i; r = 120 + 700 * eout(u); leaf(ctx, 540 + math.cos(a) * r, 900 + math.sin(a) * r * .9, 46 * (1 - u * .5), a + u * 4, LC[k % 5])
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[6] + D[6] + .05

def over0(ctx, t):
    slab(ctx, t, -1, "ECUADOR Y PERÚ:", "¡SU FRONTERA SIGUE MINADA!", 62, 100, still=True)
    poptag(ctx, t, PAZ + .1, "ACUERDO DE PAZ: 26/10/1998", 540, 1330, 44, YEL, b=MIN + .3)
    src(ctx, "Mine Action Review 2025 · Informes de Ecuador y Perú al tratado de Ottawa (2026)", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < OTRA - .15: slab(ctx, t, a + .02, "AYER, EN LA PARTE 1:", "LAS MINAS DE CHILE", 58, 108, c2=YEL)
    elif t < CEN - .25: slab(ctx, t, OTRA - .15, "HOY, LA OTRA:", "ECUADOR Y PERÚ", 62, 118)
    else: slab(ctx, t, CEN - .25, "LA GUERRA DEL CENEPA", "1995", 62, 140)
    if t < OTRA - .3: x, y = at("chi", t); poptag(ctx, t, a + .3, "CHILE", x, cy_(y), 44, CRE)
    if OTRA + .5 < t < S[2] - .3:
        x, y = at("ec", t); poptag(ctx, t, OTRA + .5, "ECUADOR", x, cy_(y - 40), 44, YEL)
        x, y = at("pe", t); poptag(ctx, t, OTRA + .75, "PERÚ", x, cy_(y), 44, (1, .55, .35))
    src(ctx, "Mine Action Review, «Clearing the Mines 2025» (Ecuador y Perú)", popk(t, OTRA))
def over2(ctx, t):
    a = S[2]
    if t < DOS - .2: slab(ctx, t, a + .02, "CORDILLERA DEL CÓNDOR:", "PLENA SELVA", 58, 120, c2=YEL)
    else: slab(ctx, t, DOS - .2, "LOS DOS EJÉRCITOS", "SEMBRARON MINAS", 62, 112)
    if DOS + .1 < t < S[3] - .3:
        x, y = at("campE", t); poptag(ctx, t, DOS + .1, "ECUADOR", x, cy_(y), 42, YEL)
        x, y = at("campP", t); poptag(ctx, t, DOS + .3, "PERÚ", x, cy_(y), 42, (1, .55, .35))
    src(ctx, "Mine Action Review, Perú 2025: la mayoría las puso Ecuador; una zona, Perú (≈1996)", popk(t, DOS))
def over3(ctx, t):
    a = S[3]
    if t < QUE - .25: slab(ctx, t, a + .02, "ECUADOR YA DESTRUYÓ", "12.611 MINAS", 58, 124, c2=YEL)
    elif t < N25 - .25: slab(ctx, t, QUE - .25, "LE QUEDAN", "≈ 1.713", 62, 140)
    else: slab(ctx, t, N25 - .25, "EN 2025, SACÓ…", "¡NI UNA!", 62, 140, c2=(1, .35, .35))
    if DES + .2 < t < QUE - .25: poptag(ctx, t, DES + .2, f"{cnt(t, DES, DES + 2.0, 0, 12611)} DESTRUIDAS DESDE 2000", 540, 1330, 42, YEL)
    if QUE + .5 < t < N25 - .25: poptag(ctx, t, QUE + .5, "EN ZAMORA CHINCHIPE", 540, 1330, 42, MIS)
    src(ctx, "Informe de Ecuador al tratado de Ottawa (2026, datos de 2025)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < QUI - .2: slab(ctx, t, a + .02, "PLAZO ORIGINAL", "2009", 62, 140, c2=YEL)
    elif t < PERU - .05: slab(ctx, t, QUI - .2, "YA VA POR LA", "QUINTA PRÓRROGA", 62, 112)
    elif t < PLA - .2: slab(ctx, t, PERU - .05, "PERÚ:", "28 ZONAS PENDIENTES", 62, 108)
    else: slab(ctx, t, PLA - .2, "PLAZO DE PERÚ:", "FIN DE 2029", 62, 124, c2=YEL)
    if QUI + .75 < t < PERU - .05: poptag(ctx, t, QUI + .75, "NUEVO PLAZO: FIN DE 2027", 540, 1330, 44, YEL)
    if ZON + 1.0 < t < PLA - .2: poptag(ctx, t, ZON + 1.0, "≈ 98.000 M² SIN LIMPIAR", 540, 1330, 42, MIS)
    src(ctx, "Mine Action Review · Informe de Perú al tratado de Ottawa (2026)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < HEL - .9: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150)
    elif t < NOV - .2: slab(ctx, t, HEL - .9, "A MUCHOS CAMPOS:", "SOLO EN HELICÓPTERO", 58, 104, c2=YEL)
    elif t < MUR - .25: slab(ctx, t, NOV - .2, "3 DE NOVIEMBRE DE 2026:", "SE ESTRELLÓ UNO", 56, 112)
    else: slab(ctx, t, MUR - .25, "MURIÓ UN MILITAR", "PERUANO", 62, 124, c2=MIS)
    if HEL + .3 < t < NOV - .2: x, y = at("hF", t); poptag(ctx, t, HEL + .3, "INSPECCIÓN DE CAMPOS MINADOS", x, cy_(y + 120), 40, YEL)
    src(ctx, "EFE vía Primicias, 3/11/2026 · El Universo (Tiwintza, 2018)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .04, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(EME if on else ORA), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CRE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: leaf(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 40 * q + .1, i, LC[i % 5])
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*ORA, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1110, bounce(t, TOD), lambda: tag(ctx, "UNA FRONTERA NUEVA CADA DÍA", 540, 1110, 44, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿30 AÑOS NO ALCANZAN", "PARA LIMPIAR UNA GUERRA?", 58, 86, c2=YEL)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEG - .05); follow(ctx, t)

BOOMS = [(P["min"] + .65, 7), (P["est"] + .2, 6)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UNA FRONTERA NUEVA CADA DÍA", 540, 1330, 46, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "tape", "swish", "slide", "tape")[j - 1], S[j] - .36, .24), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "cenepa", "Fronteras minadas Ecuador Peru parte 2",
           cut + [E("blip", .2, .2), E("chime", PAZ + .1, .2), E("riser_short", MIN - .4, .18), E("impact", MIN + .65, .3)]
           + [E("click", S[1] + .3, .2)] + [E("tick", P["chi0"] + k * .05, .1) for k in range(0, 10, 2)] + [E("whoosh", OTRA - .1, .2), E("thump", OTRA + .3, .22), E("thump", OTRA + .55, .2)] + [E("tick", P["cen"] + k * .09, .1) for k in range(9)] + [E("gong", N95, .2)]
           + [E("sparkle", CON, .2)] + [E("pop", P["sem"] + k * .14 + .5, .13) for k in range(7)]
           + [E("tick", DES + k * .17, .11) for k in range(11)] + [E("glitch", QUE + .1, .2), E("thump", N25, .26), E("impact", NI, .3)]
           + [E("blip", N09, .2)] + [E("thump", P["qui"] + k * .14 + .15, .16) for k in range(5)] + [E("chime", P["qui"] + .95, .22), E("sweep_down", PERU + .05, .2)] + [E("pop", ZON + k * .14, .12) for k in range(0, 28, 4)] + [E("thump", PLA + .1, .24)]
           + [E("glitch", LOC, .2), E("riser_short", HEL - .6, .16), E("sweep_down", EST, .2), E("gong", MUR - .1, .18)]
           + [E("pop", TRE + .3, .22), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="lofi", seed=521,
           stills=[0.0, .8, 1.6, PAZ + .5, MIN + .9, S[1] + .4, OTRA + .8, CEN + .7, S[2] + .5, CON + .3, DOS + .5, SEM + .9, S[3] + .5, DES + 1.2, QUE + .7, N25 + .3, NI + .4, S[4] + .5, QUI + .6, QUI + 1.2, PERU + .6, ZON + 1.2, PLA + .4, S[5] + .4, HEL + .5, NOV + .5, EST + .5, MUR + .7, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, TEND + .2, TEND + .9])
