"""Reel 23/12/2026 — Brasil amenaza con cortarle las tierras raras a EE.UU. (PARTE 1 de "Tierras raras de Latinoamérica"). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "verde-amarelo y mineral": verde Brasil, amarillo, cobalto, rosa y violeta de tierra rara, cian, crema
BRG = (.06, .60, .29); BRG2 = (.03, .38, .19); YEL = (1, .82, .12); COB = (.12, .28, .69); PNK = (1, .37, .66); VIO = (.61, .42, 1); CYA = (.31, .89, .82); CRE = (1, .96, .86); INK = (.08, .12, .18)
RED = (.88, .19, .25); USB = (.14, .2, .44); WHITE = (1, 1, 1); DK = (.03, .16, .1); ORG = YEL; SAND = CRE

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=PNK)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {0: [("¡Y", 3.13)], 1: [("autos", 1.87)], 2: [("Brasil,", 3.08)], 3: [("Desde", 1.16), ("Estados", 2.1)], 4: [("negar", 1.54)], 5: [("Lula", 3.2)], 6: [("La", 1.03), ("ya", 3.65)], 7: [("Te", 1.07), ("Y", 2.75), ("mañana,", 3.91)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=431, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("brasiltr", TOTAL + 0.1, W, H, P)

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
def slab(ctx, t, a, l1, l2, s1=66, s2=124, b=None, still=False, c2=INK):
    """cartel = ETIQUETA DE CARGA: placa crema con franja de peligro amarilla/negra a la izquierda, remaches y pepita; entra de costado con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 13); y = 230; x, w, h = 50, 980, 280
    ctx.save(); ctx.translate((1 - k) * 1100, 0); ctx.translate(540, y + h / 2); ctx.rotate(-.015 + .012 * math.sin(t * 1.7)); ctx.translate(-540, -y - h / 2)
    gq.rrect(ctx, x + 12, y + 14, w, h, 18); ctx.set_source_rgba(0, 0, 0, .42); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*CRE, 1); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 18); ctx.clip(); ctx.rectangle(x, y, 140, h); ctx.clip()
    ctx.set_source_rgba(*YEL, 1); ctx.paint()
    for i in range(-3, 12): ctx.new_path(); ctx.move_to(x + i * 50 - 40, y + h); ctx.line_to(x + i * 50 + 40 - 40, y + h); ctx.line_to(x + i * 50 + 160, y); ctx.line_to(x + i * 50 + 120, y); ctx.close_path(); ctx.set_source_rgba(*INK, 1); ctx.fill()
    ctx.restore()
    # pepita hexagonal en la franja
    cx, cy = x + 70, y + h / 2; col = (PNK, VIO, CYA)[int(t * 2) % 3]
    ctx.new_path()
    for i in range(6): aa = i * math.pi / 3 + t * 1.5; ctx.line_to(cx + 44 * math.cos(aa), cy + 44 * math.sin(aa))
    ctx.close_path(); ctx.set_source_rgba(*col, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    for rx, ry in ((x + 170, y + 22), (x + w - 22, y + 22), (x + 170, y + h - 22), (x + w - 22, y + h - 22)): ctx.new_path(); ctx.arc(rx, ry, 8, 0, 6.3); ctx.set_source_rgba(*INK, .7); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(x + 140, y, 6, h); ctx.set_source_rgba(*INK, 1); ctx.fill()
    st(ctx, l1, 595, y + 70 + s1 * .36 * .78, s1 * .78, BRG2, maxw=770)
    st(ctx, l2, 595, y + 190 + s2 * .36 * .85, s2 * .85, c2, maxw=790)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = PEPITA: píldora con dos hexágonos facetados en las puntas"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.0); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for dx, dy, c in ((5, 8, (0, 0, 0, .4)), (0, 0, (*fill, 1))): gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, 14); ctx.set_source_rgba(*c); ctx.fill()
    for q in (0, 1):
        hx = x0 + (size * .5 if q == 0 else tw - size * .5)
        ctx.new_path()
        for i in range(6): aa = i * math.pi / 3; ctx.line_to(hx + size * .3 * math.cos(aa), y + size * .3 * math.sin(aa))
        ctx.close_path(); ctx.set_source_rgba(*(PNK if q else CYA), 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(3); ctx.stroke()
    gq.rrect(ctx, x0, y0, tw, h, 14); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, s, x, y + size * 0.38, size, fg, maxw=tw - size * 1.4)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "TIERRAS RARAS · PARTE 1"; ctx.select_font_face(gq.FONT); ctx.set_font_size(34); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*BRG2, .94); ctx.fill_preserve(); ctx.set_source_rgba(*YEL, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 172, 34, CRE); ctx.restore()
# ---- transición PEPITAS: una lluvia de hexágonos de colores cae, tapa y sigue hacia abajo
HEX = [(((i * 37) % 11) / 10, ((i * 53) % 17) / 16, (PNK, VIO, CYA, YEL, BRG)[i % 5]) for i in range(70)]
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .42
    if not -1 < u < 1: return
    for i, (fx, fy, c) in enumerate(HEX):
        cx = fx * (W + 200) - 100 + (60 if (i // 11) % 2 else 0); r = 150 + 40 * fy
        cy = -300 + (u + 1) / 2 * (H + 900) * (1 + .35 * fy) - fy * 900
        ctx.new_path()
        for j in range(6): aa = j * math.pi / 3 + i + t * 2; ctx.line_to(cx + r * math.cos(aa), cy + r * math.sin(aa))
        ctx.close_path(); ctx.set_source_rgba(*c, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
# ---- corte dentro de la frase: LÍNEAS DE CAMPO magnético (arcos que se abren desde el centro)
ADV = [AME - .1, BRA - .1, ARA - .1, LUL - .1, EMP - .1]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .5
        if not 0 < u < 1: continue
        for j in range(5):
            r = 60 + 1100 * ease(min(1, max(0, u * 1.25 - j * .08)))
            for q in (-1, 1): ctx.new_path(); ctx.save(); ctx.translate(540 + q * r * .5, 960); ctx.scale(.55, 1); ctx.arc(0, 0, r, 0, 6.3); ctx.restore(); ctx.set_source_rgba(*(PNK if j % 2 else CYA), .55 * (1 - u)); ctx.set_line_width(10 - j); ctx.stroke()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
TEND = S[7] + D[7] + .05
def cy_(y): return min(max(y, 640), 1330)

#OVERLAYS
def over0(ctx, t):
    if t < AME - .1: slab(ctx, t, -1, "BRASIL vs. EE.UU.:", "¿SIN TIERRAS RARAS?", 64, 104, still=True, c2=RED)
    else: slab(ctx, t, AME - .1, "BRASIL AMENAZA CON", "¡CERRAR LA LLAVE!", 60, 116, c2=RED)
    if SEG2 - .1 < t < AME - .1: x, y = at("capi", t); poptag(ctx, t, SEG2 - .1, "2.ª RESERVA DEL MUNDO", 540, 1290, 54, YEL)
    if t > P["brake"]: x, y = at("trk", t); poptag(ctx, t, P["brake"] + .05, "CAMIÓN DE EE.UU.", x, cy_(y - 120), 42, CRE)
    src(ctx, "Reportes del 16/12/2026 (CNN Brasil, Reporte Minero): Brasil estudia limitar exportaciones a EE.UU.", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    slab(ctx, t, a + .02, "¿PARA QUÉ SIRVEN?", "PARA IMANES", 62, 130)
    for k, nm, tt, c in (("car", "AUTOS ELÉCTRICOS", AUT, CYA), ("ph", "CELULARES", CEL, YEL), ("mi", "MISILES", MIS, PNK)):
        if t > tt: x, y = at(k, t); poptag(ctx, t, tt, nm, x, cy_(y - 60), 40, c)
    src(ctx, "Las tierras raras son 17 elementos; imanes de alta potencia (USGS)", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < BRA - .1: slab(ctx, t, a + .02, "RESERVAS · CHINA:", f"{cnt(t, CHI, CHI + 1.5, 0, 44)} MILLONES DE t", 62, 108, c2=RED)
    elif t < SIN - .1: slab(ctx, t, BRA - .1, "BRASIL, 2.º DEL MUNDO:", f"{cnt(t, BRA, BRA + 1.0, 0, 21)} MILLONES DE t", 60, 108, c2=BRG)
    else: slab(ctx, t, SIN - .1, "¡Y CASI", "SIN EXPLOTAR!", 66, 140, c2=BRG)
    if t > CHI + .3: x, y = at("tCN", t); poptag(ctx, t, CHI + .3, "CHINA", x, cy_(y - 60), 44, (1, .55, .5))
    if t > BRA + .2: x, y = at("tBR", t); poptag(ctx, t, BRA + .2, "BRASIL", x, cy_(y - 60), 44, (.5, .9, .6))
    src(ctx, "USGS · cada losa = 2 millones de toneladas · Brasil: 1 sola mina comercial", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < ARA - .1: slab(ctx, t, a + .02, "¿POR QUÉ EL ENOJO?", "ARANCELES", 62, 140, c2=RED)
    elif t < PAR - .1: slab(ctx, t, ARA - .1, "ARANCEL DE EE.UU.:", (f"{37.5 * ease(prog(t, ARA, P37 + .6)):.1f}".replace('.', ',').replace(',0', '')) + " %", 64, 150, c2=RED)
    else: slab(ctx, t, PAR - .1, "A CERCA DEL 20 % DE", "LO QUE BRASIL VENDE", 60, 100, c2=USB)
    if t > P37: x, y = at("booth", t); poptag(ctx, t, P37, "25 % + 12,5 %", x, cy_(y - 40), 46, CRE)
    src(ctx, "Desde fines de julio de 2026 · USTR: 25 % + 12,5 % (Diário do Centro do Mundo, 2/12; TASS)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < NEG - .1: slab(ctx, t, a + .02, "BRASIL ESTUDIA", "RESPONDER", 66, 140, c2=BRG)
    elif t < IMP - .1: slab(ctx, t, NEG - .1, "OPCIÓN 1:", "NEGAR LICENCIAS", 62, 118, c2=RED)
    else: slab(ctx, t, IMP - .1, "OPCIÓN 2:", "IMPUESTO EXTRA", 62, 124, c2=COB)
    src(ctx, "Base posible: ley de minerales críticos de septiembre de 2026 · todavía no decidido", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < LUL - .1: slab(ctx, t, a + .02, "WASHINGTON:", "PERJUDICA A NUESTROS PRODUCTORES", 64, 78, c2=USB)
    else: slab(ctx, t, LUL - .1, "LULA:", "SOBERANÍA", 66, 150, c2=BRG)
    src(ctx, "Jamieson Greer (USTR, dic. 2026) · Lula: el control de los minerales es de Brasil", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < MIN - .1: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150, c2=RED)
    elif t < EMP - .1: slab(ctx, t, MIN - .1, "LA ÚNICA MINA QUE PRODUCE:", "SERRA VERDE", 54, 130, c2=BRG)
    else: slab(ctx, t, EMP - .1, "YA ES DE UNA EMPRESA", "¡DE EE.UU.!", 60, 150, c2=RED)
    if t > EMP + .3: poptag(ctx, t, EMP + .3, "COMPRADA EN 2026: US$ 2.570 M", 540, 1300, 44, YEL)
    src(ctx, "USA Rare Earth compró Serra Verde (Goiás): anuncio en abril, cierre el 3/9/2026", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(BRG if on else PNK), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CRE if on else INK, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); hx_, hy_ = 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62; ctx.new_path()
            for j in range(6): aa = j * math.pi / 3; ctx.line_to(hx_ + (16 * q + .1) * math.cos(aa), hy_ + (16 * q + .1) * math.sin(aa))
            ctx.close_path(); ctx.set_source_rgba(*(PNK, CYA, YEL)[i % 3], q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*YEL, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > MAN: scaled(ctx, 540, 1080, bounce(t, MAN), lambda: tag(ctx, "MAÑANA: PARTE 2", 540, 1080, 56, YEL))
def over7(ctx, t):
    a = S[7]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿ES BUENA", "JUGADA?", 66, 140, c2=BRG)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, PNK, b=SEG - .05); follow(ctx, t)

BOOMS = [(P["gate"] + .25, 12), (P["mag"] + .1, 7), (P["tar"] + .5, 9), (P["stamp"] + .2, 12), (P["sold"] + .2, 12)]
FS = [over0, over1, over2, over3, over4, over5, over6, over7]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "PARTE 2 MAÑANA", 540, 1330, 52, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sparkle", "slide", "chime", "swish")[j % 4], S[j] - .36, .24), E("pop", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "brasiltr", "Brasil tierras raras parte 1",
           cut + [E("blip", .25, .2), E("sparkle", SEG2 - .1, .22), E("riser_short", AME - .9, .2), E("thump", P["gate"] + .25, .36), E("glitch", P["brake"] + .05, .2)]
           + [E("slide", P["mag"], .2), E("click", AUT, .22), E("pop", CEL, .22), E("thump", MIS, .26)]
           + [E("tick", CHI + k * .12, .12) for k in range(10)] + [E("tape", BRA, .22)] + [E("tick", BRA + k * .1, .12) for k in range(6)] + [E("chime", SIN, .2)]
           + [E("blip", S[3] + .3, .22), E("slide", JUL, .2)] + [E("tick", ARA + k * .1, .12) for k in range(8)] + [E("impact", P["tar"] + .5, .32), E("click", PAR, .2)]
           + [E("tape", S[4] + .3, .2), E("impact", P["stamp"] + .2, .36)] + [E("tick", P["tax"] + k * .12, .14) for k in range(6)]
           + [E("swish", S[5] + .2, .22), E("pop", P["pUS"] + .1, .22), E("thump", P["pBR"] + .1, .3)]
           + [E("chime", LOC, .2), E("pop", P["sign"] + .1, .24), E("riser_short", EMP - .8, .2), E("boom", P["sold"] + .2, .34)]
           + [E("blip", S[7] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", MAN, .26), E("pop", TEND + .25, .26)],
           style="trap", seed=431,
           stills=[0.0, .7, 1.6, 2.6, AME + .4, S[1] + .4, AUT + .3, MIS + .4, S[2] + .5, BRA + .5, SIN + .4, S[3] + .4, ARA + .6, PAR + .5, S[4] + .4, NEG + .6, IMP + .5, S[5] + .4, LUL + .4, S[6] + .4, MIN + .5, EMP + .5, S[7] + .4, LEO + .6, SEG + .5, SEG + 1.3, MAN + .5, TEND + .2, TEND + .9])
