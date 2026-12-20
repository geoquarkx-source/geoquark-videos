"""Reel 20/12/2026 — Japón, el barro de 6.000 m y las tierras raras de China. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (.106, .114, .18); WASHI = (.984, .953, .894); LAC = (.843, .149, .239); LAC2 = (.62, .10, .18); GOLD = (.949, .694, .204); JADE = (.169, .702, .639); ABY = (.07, .23, .42); LIL = (.78, .76, .91); SKY = (.37, .83, .92); DK = INK; GREEN = (.17, .62, .40); AMA = GOLD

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
warp_caps({0: [("¿Para", 3.89)], 1: [("los", 1.71)], 2: [("China", .72), ("Y", 3.22)], 3: [("China", 3.12), ("Japón", 6.2)], 4: [("Según", .97), ("ese", 2.16), ("para", 3.58)], 5: [("Y", 3.11)], 6: [("Te", 1.54), ("Y", 3.11), ("¡todos", 4.21)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=381, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (150, 190, 235); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("tierrasraras", TOTAL + 0.1, W, H, P)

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
def poly(ctx, pts): ctx.new_path(); [ctx.line_to(*p) for p in pts]; ctx.close_path()
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=WASHI, c2=GOLD, b=None, h=290, still=False):
    """cartel = NOREN: cortina laqueada colgada de una vara de madera, cae desde arriba y se hamaca; abajo, tres paños que flamean"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 13); y = 222; x, w = 50, 980
    ctx.save(); ctx.translate(0, (1 - k) * -520); ctx.translate(540, y - 40); ctx.rotate(.006 * math.sin(t * 2.2) + (1 - min(1, k)) * .06); ctx.translate(-540, -y + 40)
    gq.rrect(ctx, x - 4, y + 14, w + 8, h + 8, 18); ctx.set_source_rgba(*DK, .38); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.move_to(x, y)
    ctx.line_to(x + w, y); ctx.line_to(x + w, y + h - 40)
    for i in range(3, 0, -1):
        x0 = x + w * (i - 1) / 3 + 10; x1 = x + w * i / 3 - 10; sw = 10 * math.sin(t * 4 + i * 1.7)
        ctx.line_to(x1, y + h - 40); ctx.line_to(x1 + sw, y + h); ctx.line_to(x0 + sw, y + h); ctx.line_to(x0, y + h - 40)
    ctx.line_to(x, y + h - 40); ctx.close_path(); ctx.save(); ctx.clip_preserve(); ctx.set_source_rgba(*LAC, 1); ctx.paint()
    for q in range(5): ctx.new_path(); ctx.arc(x + 120 + q * 190, y + h + 40, 120, math.pi, 0); ctx.set_source_rgba(*LAC2, .45); ctx.set_line_width(14); ctx.stroke()
    ctx.restore(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
    gq.rrect(ctx, x - 40, y - 26, w + 80, 34, 17); ctx.set_source_rgba(.66, .41, .23, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(5); ctx.stroke()
    for xx in (x - 44, x + w + 44): ctx.new_path(); ctx.arc(xx, y - 9, 22, 0, 7); ctx.set_source_rgba(*GOLD, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.stroke()
    if l2 is None: st(ctx, l1, 540, y + (h - 40) / 2 + s1 * .36, s1, c1, maxw=900)
    else: st(ctx, l1, 540, y + 92, min(s1, 92) * .80, c1, maxw=880); st(ctx, l2, 540, y + 214, min(s2, 140) * .92, c2, maxw=910)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=DK):
    """etiqueta = EMA: tablilla de madera con techito y cordón rojo"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.55; tw = min(920, ctx.text_extents(s)[4] + size * 1.2); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, x1, y0, y1 = x - tw / 2, x + tw / 2, y - h / 2, y + h / 2; r = h * .32
    ctx.new_path(); ctx.move_to(x - 16, y0 - r + 2); ctx.curve_to(x - 30, y0 - r - 40, x + 30, y0 - r - 40, x + 16, y0 - r + 2); ctx.set_source_rgba(*LAC, 1); ctx.set_line_width(6); ctx.stroke()
    for dy, c, lw in ((9, (*DK, .42), 10), (0, (*DK, 1), 12), (0, (*fill, 1), 0)):
        poly(ctx, [(x0, y0 + dy), (x0 + r, y0 - r + dy), (x1 - r, y0 - r + dy), (x1, y0 + dy), (x1, y1 + dy), (x0, y1 + dy)]); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(*c)
        if lw: ctx.set_line_width(lw); ctx.stroke_preserve()
        ctx.fill()
    st(ctx, s, x, y + size * 0.36, size, fg, maxw=tw - size * .4)
def poptag(ctx, t, a, s, x, y, size, fill, fg=DK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, WASHI, k, font=gq.FONT2, maxw=1000)
# ---- transición OLA: una ola gigante con espuma cruza la pantalla, tapa y destapa
def waveT(ctx, t, tc, n):
    u = (t - tc) / .34
    if not -1 < u < 1: return
    ctx.save()
    if n % 2: ctx.translate(W, 0); ctx.scale(-1, 1)
    lead = -300 + (W + 700) * (ease(u + 1) if u < 0 else 1); tail = -300 + (W + 700) * (ease(u) if u > 0 else 0) - 400
    edge = lambda y, x0: x0 + 120 * math.sin(y * .006 + t * 7) + 80 * math.sin(y * .017 - t * 5)
    ys = np.linspace(-20, H + 20, 60)
    for j, (col, a0, a1) in enumerate(((ABY, 1e9, 0), (JADE, 430, 70), (SKY, 300, 130), (WASHI, 205, 165))):
        lo = max(tail, lead - a0); hi = lead - a1
        if hi < lo + 5: continue
        pts = [(edge(y, hi), y) for y in ys] + [(edge(y, lo), y) for y in ys[::-1]]
        poly(ctx, pts); ctx.set_source_rgba(*col, 1); ctx.fill()
        if j == 0:
            ctx.save(); poly(ctx, pts); ctx.clip()
            for iy in range(-1, 14):
                for ix in range(-2, 9):
                    cx = ix * 180 + (iy % 2) * 90 + (lead % 180) * .2; cy = iy * 150
                    for rr in (80, 55, 30): ctx.new_path(); ctx.arc(cx, cy, rr, math.pi, 0); ctx.set_source_rgba(*JADE, .55); ctx.set_line_width(9); ctx.stroke()
            ctx.restore()
    for i in range(26):
        y = (i * 151) % H; r = 30 + (i * 37) % 50; ctx.new_path(); ctx.arc(edge(y, lead) + 10, y, r, 0, 7); ctx.set_source_rgba(*WASHI, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
# ---- corte dentro de la frase: PINCELADA de tinta en diagonal
ADV = [JAP - .05, NAD - .1]
def brush(ctx, t):
    for n, tc in enumerate(ADV):
        u = (t - tc) / .26
        if not -1 < u < 1: continue
        ctx.save(); ctx.translate(540, 960); ctx.rotate(-.5 if n % 2 else .5); ctx.translate(-540, -960)
        a = -900 + 2900 * (ease(u + 1) if u < 0 else 1); b = -900 + 2900 * (ease(u) if u > 0 else 0)
        for k, (col, wd) in enumerate(((INK, 1500), (GOLD, 260), (LAC, 120))):
            ctx.new_path(); yy = 960 + (k - 1) * 380 * (1 if k else 0)
            ctx.rectangle(b - 500, 960 - wd / 2 + (k - 1) * 300 * (k > 0), max(0, a - b), wd); ctx.set_source_rgba(*col, 1); ctx.fill()
        for i in range(16): yy = 260 + i * 95; ctx.new_path(); ctx.arc(a - 500 + 60 * math.sin(i * 1.7), yy, 26 + 10 * (i % 3), 0, 7); ctx.set_source_rgba(*INK, 1); ctx.fill()
        ctx.restore()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y

# ------------------------------------------------ overlays
def over0(ctx, t):
    if t < P["dive"]: slab(ctx, t, -1, "JAPÓN SACA BARRO A", "6.000 METROS DE HONDO", 100, 130, still=True)
    elif t < PAR - .05: slab(ctx, t, P["dive"], "BAJANDO...", cnt(t, P["dive"] + .1, MIL + .3, 0, 6000) + " METROS", 92, 150)
    else: slab(ctx, t, PAR - .05, "¿PARA QUÉ", "QUIERE BARRO?", 92, 156)
    if t < P["dive"] - .1: poptag(ctx, t, .25, "Buque Chikyu", 300, 1330, 50, GOLD)
    poptag(ctx, t, P["core"] + .3, "barro con brillitos", 540, 1340, 50, LIL)
    src(ctx, "Isla Minamitorishima, a ~1.900 km de Tokio · AP 2/2/2026 y Kyodo · Esquema, no a escala", popk(t, .5))
def over1(ctx, t):
    a = S[1]
    if t < IMA - .05: slab(ctx, t, a + .02, "PORQUE TRAE", "TIERRAS RARAS", 92, 156, c2=GOLD)
    elif t < AUT - .05: slab(ctx, t, IMA - .05, "LOS METALES DE", "LOS IMANES", 92, 156)
    elif t < MIS - .05: slab(ctx, t, AUT - .05, "DE AUTOS ELÉCTRICOS,", "CELULARES...", 92, 140)
    else: slab(ctx, t, MIS - .05, "...¡Y", "MISILES!", 92, 170)
    x, y = at("mag", t); poptag(ctx, t, P["mag"] + .35, "imán", x, max(y, 620), 50, GOLD)
    x, y = at("car", t); poptag(ctx, t, P["car"] + .2, "auto eléctrico", max(x, 250), max(y, 760), 44, JADE)
    x, y = at("ph", t); poptag(ctx, t, P["ph"] + .2, "celular", x, min(max(y, 900), 1330), 44, WASHI)
    x, y = at("mi", t); poptag(ctx, t, P["mi"] + .25, "misil", min(x, 900), max(y, 600), 50, LAC, WASHI)
    src(ctx, "17 elementos · Imanes potentes y resistentes al calor (AP) · Ilustración", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < CHI - .05: slab(ctx, t, a + .02, "¿EL", "PROBLEMA?", 92, 164)
    elif t < JAP - .05: slab(ctx, t, CHI - .05, "CHINA REFINA", "MÁS DEL " + cnt(t, P["r0"], P["r1"], 0, 90) + " %", 92, 160)
    else: slab(ctx, t, JAP - .05, "JAPÓN TODAVÍA LE COMPRA", "MÁS DE LA MITAD", 88, 150)
    if t < JAP - .1: x, y = at("ing", t); poptag(ctx, t, P["r1"] - .1, "9 de cada 10", 540, 1300, 60, LAC, WASHI)
    src(ctx, "Refinado e imanes: más del 90 % en China · Infobae, 24/6/2026" if t < JAP - .05 else "Japón: ~60 % a ~70 % según el año (Invezz 7/1/2026; JOGMEC) · Torta ilustrativa", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < CHN - .05: slab(ctx, t, a + .02, "LA PRIMERA MINISTRA DE JAPÓN", "HABLÓ DE TAIWÁN", 84, 142)
    elif t < JLL - .05: slab(ctx, t, CHN - .05, "CHINA LE PROHIBIÓ VENDERLE", "PRODUCTOS MILITARES", 82, 128, c2=GOLD)
    else: slab(ctx, t, JLL - .05, "JAPÓN LO LLAMÓ", "¡INACEPTABLE!", 92, 160)
    if t < CHN + .2:
        x, y = at("tw", t); poptag(ctx, t, P["tw"] + .25, "Taiwán", x, min(max(y + 40, 700), 1330), 54, JADE)
    if t < P["tw"] + .1:
        x, y = at("cn", t); poptag(ctx, t, a + .3, "CHINA", x, min(max(y, 640), 1330), 54, LAC, WASHI)
        x, y = at("jp", t); poptag(ctx, t, a + .45, "JAPÓN", x, min(max(y + 60, 640), 1330), 54, WASHI)
    src(ctx, "Takaichi, nov. 2025: una invasión de Taiwán \"amenazaría la supervivencia de Japón\"" if t < CHN - .05 else "Enero de 2026: bienes de doble uso con fines militares · Invezz/Investing 7/1/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < EST - .05: slab(ctx, t, a + .02, "¿Y LO", "MÁS LOCO?", 92, 164)
    elif t < SET - .05: slab(ctx, t, EST - .05, "SEGÚN UN ESTUDIO, HAY", "DISPROSIO PARA...", 86, 140, c2=LIL)
    else: slab(ctx, t, SET - .05, "¡DISPROSIO PARA", cnt(t, P["t0"] + .4, P["t1"], 0, 730) + " AÑOS!", 92, 168)
    poptag(ctx, t, P["t1"] + .1, "imanes de autos eléctricos", 540, 1340, 46, LIL)
    src(ctx, "Estudio de 2018 (Scientific Reports), al consumo mundial de entonces · CNBC 12/4/2018", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < MET - .05: slab(ctx, t, a + .02, "PERO", "OJO:", 92, 176)
    elif t < NAD - .05: slab(ctx, t, MET - .05, "LA META ES RECIÉN", str(int(round(2026 + 5 * ease(prog(t, P["ano"], P["ano"] + .9))))) if t > P["ano"] else "...", 92, 176)
    else: slab(ctx, t, NAD - .05, "NADIE PROBÓ TODAVÍA", "QUE SEA NEGOCIO", 88, 146)
    src(ctx, "Takaichi, 16/12/2026 (Kyodo/Reuters) · Minería de prueba desde febrero de 2027" if t < NAD - .05 else "Falta probar costo y procesamiento a escala · Rare Earth Exchanges", popk(t, a + .3))
TEND = S[6] + D[6] + .05
def follow(ctx, t):
    """botón Seguir grande con dedo que lo toca"""
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 800; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GREEN if on else LAC), 1); ctx.fill_preserve(); ctx.set_source_rgba(*WASHI, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, WASHI, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(AMA if i % 2 else WASHI), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*WASHI, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*AMA, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1060, bounce(t, TOD), lambda: tag(ctx, "1 CONFLICTO NUEVO POR DÍA", 540, 1060, 62, GOLD))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿LE SALE LA", "JUGADA A JAPÓN?", 92, 146)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 92, 156)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, JADE, b=SEG - .05); follow(ctx, t)

BOOMS = [(P["core"] + .35, 10), (P["mag"] + .28, 14), (P["mi"] + .2, 8), (P["bar"] + .3, 14), (P["stm"] + .05, 16), (P["t1"], 10)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t)
    brush(ctx, t)
    for j in range(1, NS): waveT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "1 CONFLICTO NUEVO POR DÍA", 540, 1330, 52, AMA))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "slide", "whoosh")[j % 3], S[j] - .34, .26), E("thump", S[j] - .04, .26))] + [E("tape", ADV[0] - .2, .30), E("swish", ADV[1] - .2, .30)]
    rk.run(frame, tl, OUT, "tierras-raras", "Japón y las tierras raras",
           cut + [E("pop", .25, .2), E("riser_short", 1.0, .22)] + [E("tick", P["dive"] + .15 + i * .1, .14) for i in range(18)] + [E("thump", P["core"] + .35, .44), E("sparkle", P["core"] + .5, .26), E("blip", PAR, .24)]
           + [E("sparkle", P["pel"], .26)] + [E("pop" if i % 2 else "blip", P["pel"] + i * .05, .14) for i in range(8)] + [E("impact", P["mag"] + .28, .42), E("click", P["mag"] + .6, .3), E("pop", P["car"], .3), E("blip", P["ph"], .3), E("boom", P["mi"] + .2, .36)]
           + [E("slide", P["chi"] - .2, .22)] + [E("tick", P["r0"] + i * (P["r1"] - P["r0"]) / 9, .2) for i in range(9)] + [E("ding", P["r1"], .26), E("pop", P["pie"], .3), E("thump", P["mit"], .32)]
           + [E("chime", P["tw"] + .1, .24), E("blip", P["tw"] - .8, .22), E("swish", P["cr"] + .3, .22), E("impact", P["bar"] + .3, .42), E("glitch", P["bar"] + .5, .22), E("boom", P["stm"] + .05, .46)]
           + [E("pop", P["pap"], .3)] + [E("thump" if i % 2 else "tick", P["t0"] + i * (P["t1"] - P["t0"]) / 24, .16) for i in range(24)] + [E("sparkle", P["t1"], .3)]
           + [E("pop", P["ano"], .28)] + [E("tick", P["ano"] + .3 + i * .12, .2) for i in range(4)] + [E("ding", P["ano"] + .9, .26), E("slide", P["sc"], .24), E("glitch", P["neg"], .22)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="synthwave", seed=381,
           stills=[0.0, .7, 1.6, 2.6, P["core"] + .5, PAR + .6, S[1] - .1, S[1] + .2, IMA + .4, AUT + .4, CEL + .4, MIS + .5, S[2] + .4, NOV + .8, JAP + .1, JAP + .7, MIT + .5, S[3] + .5, TAI + .6, CHN + .7, JLL + .4, INA + .4, S[4] + .4, EST + .8, SET + 1.2, S[5] + .4, ANO + .8, NAD + .1, NAD + .7, NEG + .3, S[6] + .5, LEO + .6, SEG + .5, SEG + 1.3, TOD + .5, TEND + .2, TEND + .9])
