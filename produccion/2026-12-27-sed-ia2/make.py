"""Reel 27/12/2026 — La sed de la IA, PARTE 2: el centro de datos de la dueña de TikTok en Caucaia/Pecém (Ceará, Brasil): 16 de 21 años con emergencia por agua, permiso de 144.000 L/día (7 veces lo declarado), comunidades anacé con cisternas, posturas de la empresa y del gobernador, y el freno de EE.UU. a los chips. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "cajú y jade": rojo cajú, amarillo cajú, verde jade, cobalto profundo, arena, crema
COB = (.12, .22, .62); COB2 = (.07, .12, .38); CAJ = (.91, .28, .23); CAY = (1, .76, .18); JADE = (.12, .71, .56); SAND = (.95, .81, .54); CREAM = (1, .97, .9)
INK = (.08, .08, .14); WHITE = (1, 1, 1); DK = (.04, .06, .16); AQU = (.25, .66, .98)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=JADE)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=611, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 160, 210); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("tiktokce", TOTAL + 0.1, W, H, P)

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
def drop(ctx, x, y, r, col, al):
    ctx.move_to(x, y - r * 1.9); ctx.curve_to(x + r * .4, y - r, x + r, y - r * .3, x + r, y + r * .2); ctx.arc(x, y + r * .2, r, 0, math.pi); ctx.curve_to(x - r, y - r * .3, x - r * .4, y - r, x, y - r * 1.9); ctx.close_path()
    ctx.set_source_rgba(*col, al); ctx.fill_preserve(); ctx.set_source_rgba(*INK, al); ctx.set_line_width(4); ctx.stroke()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=CAY):
    """cartel = CAJA DE AGUA: panel cobalto con tapa jade arriba (con remaches y etiqueta), y el agua que sube y ondula por abajo; cae desde arriba con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 236, 980, 276
    k = 1 if still else eout(min(1, u / .28)); dy = (1 - k) * -520 + (0 if still else 16 * math.exp(-max(0, u - .28) * 9) * math.sin(max(0, u - .28) * 28))
    ctx.save(); ctx.translate(0, dy)
    gq.rrect(ctx, x + 12, y + 16, w, h, 34); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 34); ctx.set_source_rgba(*COB, .97); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 34); ctx.clip()
    lvl = y + h - 70 * min(1, (u if not still else 1) / .7)
    ctx.move_to(x, y + h)
    for i in range(41): xx = x + i * w / 40; ctx.line_to(xx, lvl + 9 * math.sin(xx / 60 + t * 5))
    ctx.line_to(x + w, y + h); ctx.close_path(); ctx.set_source_rgba(*AQU, .55); ctx.fill()
    ctx.rectangle(x, y, w, 46); ctx.set_source_rgba(*JADE, 1); ctx.fill()
    for i in range(12): ctx.arc(x + 40 + i * 82, y + 23, 6, 0, 6.3); ctx.set_source_rgba(*COB2, 1); ctx.fill()
    ctx.restore()
    st(ctx, "CEARÁ · BRASIL", x + w - 34, y + 34, 26, CREAM, font=gq.FONT2, anchor="r", maxw=420)
    gq.rrect(ctx, x, y, w, h, 34); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(7); ctx.stroke()
    st(ctx, l1, 540, y + 112 + s1 * .36 * .95, s1 * .95, CREAM, maxw=900)
    st(ctx, l2, 540, y + 208 + s2 * .36 * .9, s2 * .9, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un chip a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, by, r = x0 + size * .85, y, size * .3
    ctx.set_source_rgba(*INK, 1); ctx.set_line_width(3)
    for k in range(3):
        o = -r * .6 + k * r * .6
        for (ax, ay, bx2, by2) in ((bx + o, by - r * 1.4, bx + o, by + r * 1.4), (bx - r * 1.4, by + o, bx + r * 1.4, by + o)): ctx.move_to(ax, ay); ctx.line_to(bx2, by2)
    ctx.stroke(); ctx.rectangle(bx - r, by - r, 2 * r, 2 * r); ctx.set_source_rgba(*(COB if fill != COB else CAY), 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke()
    st(ctx, s, x + size * .35, y + size * 0.38, size, fg, maxw=tw - size * 2.0)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "LA SED DE LA IA · PARTE 2"; ctx.select_font_face(gq.FONT); ctx.set_font_size(36); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*JADE, .97); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 173, 36, INK); ctx.restore()
# ---- transición OLA DE DUNA: bandas onduladas de arena/cajú/jade que barren de derecha a izquierda
def duneT(ctx, t, tc, n):
    u = (t - tc) / .36
    if not -1 < u < 1: return
    cols = [SAND, CAJ, JADE, COB] if n % 2 else [CAY, JADE, SAND, CAJ]
    for i, c in enumerate(cols):
        if u < 0: x0 = W + 300 - (W + 600) * eout(min(1, max(0, (u + 1) * 1.15 - i * .08))); x1 = W + 300
        else: x0 = -300; x1 = W + 300 - (W + 600) * ease(min(1, max(0, u * 1.15 + i * .08)))
        if x1 - x0 < 2: continue
        ctx.move_to(x0, 0)
        for k in range(49): yy = k * H / 48; ctx.line_to(x0 + 70 * math.sin(yy / 160 + i + t * 3), yy)
        for k in range(48, -1, -1): yy = k * H / 48; ctx.line_to(x1 + 70 * math.sin(yy / 160 + i + 1 + t * 3), yy)
        ctx.close_path(); ctx.set_source_rgba(*c, 1); ctx.fill()
# ---- corte dentro de la frase: BITS (cuadraditos de datos) que estallan del centro
ADV = [CHINA - .1, EMER - .2, SED - .2, CAU - .2, PERM - .2, SIETE - .2, CIS - .2, GOB - .2, LIC - .2, PAU - .2]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for k in range(14):
            a = k * .449 + tc; r = 140 + 720 * eout(u); sz = 26 + 10 * (k % 3); xx, yy = 540 + math.cos(a) * r, 960 + math.sin(a) * r * 1.3
            ctx.rectangle(xx - sz / 2, yy - sz / 2, sz, sz); ctx.set_source_rgba(*(JADE, CAY, AQU, CAJ)[k % 4], (1 - u) * .9); ctx.fill_preserve(); ctx.set_source_rgba(*INK, (1 - u) * .9); ctx.set_line_width(4); ctx.stroke()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[6] + D[6] + .05

def over0(ctx, t):
    if t < EMER - .25: slab(ctx, t, -1, "LA DUEÑA DE TIKTOK CONSTRUYE", "EN UNA CIUDAD CON SEQUÍA", 64, 104, still=True, c2=CAY)
    else: slab(ctx, t, EMER - .25, "UNA CIUDAD CON EMERGENCIA POR AGUA", "16 DE LOS ÚLTIMOS 21 AÑOS", 46, 100, c2=CAY)
    poptag(ctx, t, -.1, "AGUA VS. CENTRO DE DATOS", 540, 610, 42, CAY, b=3.3)
    if t > CHINA - .1 and t < EMER - .3: x, y = at("cnA", t); poptag(ctx, t, CHINA - .1, "BYTEDANCE · CHINA", x + 120, cy_(y - 70), 40, CAJ, CREAM)
    if BRA < t < EMER - .3: poptag(ctx, t, BRA, "CAUCAIA, CEARÁ (BRASIL)", 540, 1330, 42, JADE)
    if t > EMER:
        n = min(16, int(16 * prog(t, EMER, D21)) + (1 if t > EMER + .1 else 0)); poptag(ctx, t, EMER, f"AÑOS CON EMERGENCIA: {n} DE 21", 540, 1330, 44, CREAM)
    src(ctx, "Bloomberg 3/12/2026 · Intercept Brasil 27/11/2025", popk(t, .9))
def over1(ctx, t):
    a = S[1]
    if t < CAU - .25: slab(ctx, t, a + .02, "PARTE 2 DE", "LA SED DE LA IA", 62, 118, c2=CREAM)
    else: slab(ctx, t, CAU - .25, "CAUCAIA, CEARÁ", "JUNTO AL PUERTO DE PECÉM", 64, 96, c2=CAY)
    poptag(ctx, t, a + .3, "PARTE 1: GOOGLE Y EL AGUA DE SANTIAGO", 540, 1330, 36, CREAM, b=CAU)
    if t > CAU + .3: x, y = at("dcsB", t); poptag(ctx, t, CAU + .3, "300 MW · ≈ US$ 10.000 M", 540, cy_(y + 170), 40, CREAM)
    if t > PEC: poptag(ctx, t, PEC, "PUERTO DE PECÉM", 700, 650, 40, JADE)
    src(ctx, "Bloomberg / Bloomberg Línea, 3/12/2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < PERM - .25: slab(ctx, t, a + .02, "LA EMPRESA DECLARÓ:", "≈ 20.000 L POR DÍA", 60, 116, c2=CREAM)
    elif t < SIETE - .25: slab(ctx, t, PERM - .25, "EL PERMISO AUTORIZÓ:", "144.000 L POR DÍA", 60, 116, c2=CREAM)
    else: slab(ctx, t, SIETE - .25, "19.700 → 144.000 LITROS", "¡7 VECES MÁS!", 54, 130, c2=CAY)
    if t > C144 + .3: x, y = at("docC", t); poptag(ctx, t, C144 + .3, "LICENCIA DEL 14/11/2025", x - 120, cy_(y - 40), 38, CREAM)
    src(ctx, "Intercept Brasil, 27/11/2025 (Semace, SRH, Cogerh)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < CIS - .25: slab(ctx, t, a + .02, "MUY CERCA:", "COMUNIDADES ANACÉ", 62, 110, c2=CAY)
    else: slab(ctx, t, CIS - .25, "TODAVÍA DEPENDEN DE", "CISTERNAS Y CAMIONES", 60, 104, c2=CREAM)
    if t > CIS: x, y = at("cisD", t); poptag(ctx, t, CIS, "CISTERNA", x, cy_(y - 60), 40, CREAM)
    if t > CAM + .9: x, y = at("trD", t); poptag(ctx, t, CAM + .9, "CAMIÓN CON AGUA", x, cy_(y - 70), 40, CAY)
    src(ctx, "Intercept Brasil 27/11/2025 · O Povo 5/9/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < GOB - .25: slab(ctx, t, a + .02, "LA EMPRESA DICE:", "«ES SOLO UN MÁXIMO»", 60, 110, c2=CAY)
    else: slab(ctx, t, GOB - .25, "EL GOBERNADOR DEL CEARÁ:", "«3 TANQUES POR DÍA»", 56, 110, c2=CREAM)
    if t > TRES + .4: x, y = at("cxE", t); poptag(ctx, t, TRES + .4, "≈ 3.000 L POR CENTRO", x, cy_(y - 80), 40, CREAM)
    if POZO - .3 < t: x, y = at("wE", t); poptag(ctx, t, POZO - .3, "AGUA DE POZO", x - 80, cy_(y + 260), 40, JADE)
    src(ctx, "Casa dos Ventos (Intercept) · Gob. Elmano de Freitas (O Povo, 5/9/2026)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < LIC - .25: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "EL FRENO VINO DE EE.UU.", 62, 108, c2=CAY)
    elif t < BAN - .25: slab(ctx, t, LIC - .25, "LICENCIA PARA VENDER A BRASIL", "CHIPS AVANZADOS", 48, 116, c2=CAY)
    else: slab(ctx, t, BAN - .25, "PRÉSTAMO EN PAUSA:", "US$ 1.200 MILLONES", 60, 116, c2=CAY)
    if LIC + .3 < t < BAN: x, y = at("lkF", t); poptag(ctx, t, LIC + .3, "REGLA DE NOVIEMBRE 2026", x, cy_(y + 140), 38, CREAM)
    if t > PAU + .4: x, y = at("bkF", t); poptag(ctx, t, PAU + .4, "BANCOS REVISAN EL RIESGO", 540, 1330, 40, CREAM)
    src(ctx, "Bloomberg 3/12/2026 (vía Bloomberg Línea y Diário do Nordeste)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEGU
    if u <= 0 or t > TEND: return
    tap = SEGU + .95; on = t > tap; cy = 820; s = bounce(t, SEGU) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(JADE if on else CAJ), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK if on else CREAM, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(12):
            a_ = i * .524; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: drop(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 30 * q + 1, (AQU, CREAM, CAY)[i % 3], q)
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*COB, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > MEX - .8: scaled(ctx, 540, 1110, bounce(t, MEX - .8), lambda: tag(ctx, "LA PARTE 3: MÉXICO", 540, 1110, 46, CAY))
def over6(ctx, t):
    a = S[6]
    if t < SEGU - .05: slab(ctx, t, a + .02, "CENTROS DE DATOS EN BRASIL:", "¿PROGRESO O RIESGO?", 54, 106, c2=CAY)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    if t < SEGU:
        x, y = at("panL", t); poptag(ctx, t, PROG + .1, "PROGRESO", x, cy_(y - 230), 42, JADE)
        x, y = at("panR", t); poptag(ctx, t, PROG + .45, "RIESGO", x, cy_(y - 230), 42, AQU)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, CAY, b=SEGU - .05); follow(ctx, t)

BOOMS = [(C144 + .05, 9), (PAU + .05, 9)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): duneT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "LA PARTE 3: MÉXICO", 540, 1330, 44, CAY))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "tape", "swish", "slide", "tape")[j - 1], S[j] - .36, .24), E("click", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "tiktokce", "La sed de la IA parte 2",
           cut + [E("blip", .15, .2), E("pop", TIK, .2), E("thump", CHINA, .26), E("glitch", EMER, .2)] + [E("tick", EMER + k * (D21 - EMER) / 16, .13) for k in range(16)] + [E("sweep_down", D21 + .3, .2)]
           + [E("chime", SED, .2), E("pop", CAU - .1, .24)] + [E("thump", CAU + .1 + k * .14, .16) for k in range(5)] + [E("sparkle", PEC, .2)]
           + [E("pop", V20 - .3, .22), E("slide", PERM - .1, .2)] + [E("pop", C144 + k * .16, .16) for k in range(7)] + [E("impact", C144 + .05, .3), E("riser_short", SIETE - .4, .2)]
           + [E("blip", ANA, .2), E("pop", CIS, .2), E("thump", CAM + 1.3, .24)]
           + [E("glitch", MAX - .3, .2), E("tick", GOB, .18)] + [E("pop", TRES + k * .2, .2) for k in range(3)]
           + [E("swish", LOCO, .2), E("thump", LIC + .3, .28), E("click", CHIPS, .2), E("tick", EEUU + .5, .15), E("impact", PAU + .02, .32)]
           + [E("pop", PROG + .1, .22), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", MEX - .8, .26), E("pop", TEND + .25, .26)],
           style="afro", seed=611,
           stills=[0.0, 1.0, 2.6, CHINA + .3, BRA + .3, EMER + .6, D21 + .3, S[1] + .5, CAU + .6, PEC + .4, S[2] + .5, V20 + .5, PERM + .3, C144 + .6, SIETE + .3, S[3] + .5, CIS + .4, CAM + 1.2, S[4] + .5, MAX + .3, GOB + .4, TRES + .7, S[5] + .5, LIC + .5, CHIPS + .3, BAN + .3, PAU + .6, S[6] + .5, LEO + .4, SEGU + .5, SEGU + 1.3, MEX, TEND + .2, TEND + .9])
