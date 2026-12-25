"""Reel 25/12/2026 — Silala: el río que Bolivia decía que no era un río. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "altiplano y vapor": violeta andino, turquesa de manantial, ocre, sal, rosa flamenco, azul ferrocarril, crema
LIL = (.49, .37, .77); TUR = (.17, .77, .77); OCR = (.86, .56, .25); SAL = (1, .98, .95); FLA = (1, .47, .58); NAV = (.12, .16, .4); YEL = (1, .82, .2); RED = (.85, .1, .16); CRE = (1, .97, .9); INK = (.08, .08, .14)
WHITE = (1, 1, 1); DK = (.06, .05, .14)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=TUR)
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
gq.enable_fx(tl, W, H, caps, seed=531, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("silala", TOTAL + 0.1, W, H, P)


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
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=YEL):
    """cartel = LETRERO DE ESTACIÓN: chapa esmaltada azul ferrocarril con doble filete blanco y remaches, colgada de dos cadenas; entra BALANCEÁNDOSE como péndulo"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 270; k = 1 if still else eout(min(1, u / .3))
    sw = 0 if still else .22 * math.exp(-u * 4.5) * math.cos(u * 11); sw += .012 * math.sin(t * 1.6)
    ctx.save(); ctx.translate(540, 150 - (1 - k) * 420); ctx.rotate(sw); ctx.translate(-540, -150)
    for cx in (200, 880):
        for j in range(5): ctx.arc(cx, 165 + j * 18, 8, 0, 6.3); ctx.set_source_rgba(.75, .75, .8, 1); ctx.set_line_width(4); ctx.stroke(); ctx.new_path()
    gq.rrect(ctx, x + 12, y + 14, w, h, 22); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 22); ctx.set_source_rgba(*NAV, .98); ctx.fill()
    gq.rrect(ctx, x + 14, y + 14, w - 28, h - 28, 14); ctx.set_source_rgba(*SAL, 1); ctx.set_line_width(5); ctx.stroke()
    gq.rrect(ctx, x + 26, y + 26, w - 52, h - 52, 10); ctx.set_source_rgba(*TUR, .8); ctx.set_line_width(2.5); ctx.stroke()
    for px, py in ((x + 40, y + 40), (x + w - 40, y + 40), (x + 40, y + h - 40), (x + w - 40, y + h - 40)): ctx.arc(px, py, 7, 0, 6.3); ctx.set_source_rgba(.8, .82, .9, 1); ctx.fill()
    g = cairo.LinearGradient(x, y, x + w, y + h); g.add_color_stop_rgba(0, 1, 1, 1, .0); g.add_color_stop_rgba(.5, 1, 1, 1, .10); g.add_color_stop_rgba(.55, 1, 1, 1, .0); gq.rrect(ctx, x, y, w, h, 22); ctx.set_source(g); ctx.fill()
    st(ctx, l1, 540, y + 88 + s1 * .36 * .95, s1 * .95, SAL, maxw=820)
    st(ctx, l2, 540, y + 190 + s2 * .36 * .92, s2 * .92, c2, maxw=880)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = BOLETO DE TREN: muescas en los extremos, línea de troquel y agujero de picado"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.2); x = min(max(x, tw / 2 + 40), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    def shape(dx, dy):
        r = h * .22; ctx.new_path(); ctx.move_to(x0 + dx, y0 + dy); ctx.line_to(x0 + tw + dx, y0 + dy); ctx.arc_negative(x0 + tw + dx, y + dy, r, -math.pi / 2, math.pi / 2); ctx.line_to(x0 + tw + dx, y0 + h + dy); ctx.line_to(x0 + dx, y0 + h + dy); ctx.arc_negative(x0 + dx, y + dy, r, math.pi / 2, -math.pi / 2); ctx.close_path()
    shape(6, 8); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    shape(0, 0); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    px = x0 + size * 1.15; ctx.set_dash([7, 7]); ctx.move_to(px, y0 + 6); ctx.line_to(px, y0 + h - 6); ctx.set_line_width(3); ctx.stroke(); ctx.set_dash([])
    ctx.arc(x0 + size * .62, y, size * .18, 0, 6.3); ctx.set_source_rgba(*INK, 1); ctx.fill()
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
    s = "FRONTERAS RARAS DE LATINOAMÉRICA"; ctx.select_font_face(gq.FONT); ctx.set_font_size(34); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 136, tw, 54, 27); ctx.set_source_rgba(*NAV, .94); ctx.fill_preserve(); ctx.set_source_rgba(*TUR, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 175, 34, YEL); ctx.restore()
# ---- transición VAPOR: una nube de vapor de locomotora que barre la pantalla
def cloud(ctx, x, y, r, a=1):
    for k in range(5):
        ang = k * 1.256; ctx.arc(x + math.cos(ang) * r * .55, y + math.sin(ang) * r * .35, r * (.55 + .1 * (k % 2)), 0, 6.3); ctx.new_sub_path()
    ctx.set_source_rgba(.97, .96, 1, a); ctx.fill()
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .42
    if not -1 < u < 1: return
    d = 1 if n % 2 else -1
    for k in range(16):
        x = 540 + d * (u * 2200 - (k % 4) * 260 + 200); y = -150 + (k * 167) % 2200
        cloud(ctx, x, y, 300 + (k % 3) * 70, .97)
        cloud(ctx, x - d * 120, y + 60, 200, 1)
# ---- corte dentro de la frase: ONDAS DE AGUA turquesa desde el centro
def pulse(ctx, t):
    for i, tc in enumerate(ADV):
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for k in range(3):
            r = 80 + 760 * eout(max(0, u - k * .12)); ctx.save(); ctx.translate(540, 900); ctx.scale(1, .62); ctx.arc(0, 0, r, 0, 6.3); ctx.restore()
            ctx.set_source_rgba(*TUR, .55 * (1 - u)); ctx.set_line_width(14 - k * 4); ctx.stroke()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[6] + D[6] + .05
ADV = [NORIO - .1, HAYA - .1, M44 - .15, BAJA - .15, TREN - .1, CANA - .15, ANTO - .15, ANU - .15, EVO - .15, COMP - .1, BOL - .15, PAG - .15, ACE - .15, N22 - .15, NOPAG - .15, JUEZ - .15, LEO - .2]

def over0(ctx, t):
    slab(ctx, t, -1, "BOLIVIA DECÍA QUE…", "¡NO ES UN RÍO!", 62, 128, still=True)
    poptag(ctx, t, HAYA + .05, "CHILE DEMANDÓ A BOLIVIA (2016)", 540, 1330, 44, YEL)
    src(ctx, "Corte Internacional de Justicia, fallo del 1/12/2022 · Al Jazeera", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < M44 - .2: slab(ctx, t, a + .02, "RÍO SILALA", "BOLIVIA → CHILE", 66, 116)
    elif t < BAJA - .25: slab(ctx, t, M44 - .2, "NACE A", "4.400 METROS", 62, 132)
    else: slab(ctx, t, BAJA - .25, "BAJA AL", "DESIERTO DE ATACAMA", 62, 100, c2=FLA)
    if NACE < t < BAJA - .2: x, y = at("sil", t); poptag(ctx, t, NACE, "≈ 8,5 KM DE LARGO", x - 120, cy_(y - 70), 42, CRE)
    if BAJA + .3 < t < S[2] - .3: poptag(ctx, t, BAJA + .3, "≈ 160 LITROS POR SEGUNDO", 540, 1330, 42, TUR)
    if ATA + .1 < t < S[2] - .3: x, y = at("anto", t); poptag(ctx, t, ATA + .1, "ANTOFAGASTA", x + 60, cy_(y - 90), 40, YEL)
    src(ctx, "Datos: CIJ (2022) · caudal medio en la frontera, mediciones 2000–2006", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < CANA - .2: slab(ctx, t, a + .02, "HACE UN SIGLO:", "UNA EMPRESA DE TRENES", 62, 100)
    elif t < ANTO - .25: slab(ctx, t, CANA - .2, "LO CANALIZÓ", "DEL LADO BOLIVIANO", 62, 104, c2=TUR)
    else: slab(ctx, t, ANTO - .25, "Y EL AGUA TERMINÓ EN", "ANTOFAGASTA", 58, 128)
    if TREN + 1.2 < t < CANA - .2: x, y = at("loco", t); poptag(ctx, t, TREN + 1.2, "FERROCARRIL ANTOFAGASTA–BOLIVIA", x, cy_(y - 40), 40, CRE)
    if AGUA2 < t < S[3] - .3: poptag(ctx, t, AGUA2, "PARA LAS LOCOMOTORAS A VAPOR", 540, 1330, 40, YEL)
    src(ctx, "Univ. de Navarra, Global Affairs (2022) · CIJ", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < N16 - .2: slab(ctx, t, a + .02, "1997:", "BOLIVIA ANULA EL PERMISO", 70, 98)
    else: slab(ctx, t, N16 - .2, "2016, EVO MORALES:", "ACUSA A CHILE DE ROBAR EL AGUA", 58, 84, c2=FLA)
    if ROB + .3 < t < S[4] - .3: x, y = at("pD", t); poptag(ctx, t, ROB + .3, "CHILE", x, cy_(y), 42, CRE)
    src(ctx, "Univ. de Navarra (2022) · Al Jazeera, 1/12/2022", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < BOL - .2: slab(ctx, t, a + .02, "CHILE:", "RÍO COMPARTIDO", 70, 120, c2=TUR)
    elif t < PAG - .2: slab(ctx, t, BOL - .2, "BOLIVIA:", "AGUA ARTIFICIAL", 70, 120, c2=FLA)
    else: slab(ctx, t, PAG - .2, "¡HAY QUE", "PAGARLA!", 70, 140)
    if USAR - .1 < t < BOL - .2: poptag(ctx, t, USAR - .1, "Y LO PUEDO USAR", 540, 1330, 44, TUR)
    if ART + .2 < t < S[5] - .3: poptag(ctx, t, ART + .2, "LOS CANALES SUMAN 11–33 %, SEGÚN BOLIVIA", 540, 1330, 38, CRE)
    src(ctx, "Posturas ante la CIJ (2016–2022), según Univ. de Navarra y Al Jazeera", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < ACE - .2: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150)
    elif t < N22 - .2: slab(ctx, t, ACE - .2, "BOLIVIA ACEPTÓ:", "SÍ, ES UN RÍO", 62, 128, c2=TUR)
    elif t < JUEZ - .2: slab(ctx, t, N22 - .2, "LA HAYA, 1/12/2022:", "CHILE NO PAGA", 58, 124)
    else: slab(ctx, t, JUEZ - .2, "UN JUEZ:", "«CASI NO DECIDE NADA»", 66, 100, c2=FLA)
    if NOPAG + .5 < t < JUEZ - .2: poptag(ctx, t, NOPAG + .5, "LOS CANALES SON DE BOLIVIA", 540, 1330, 42, TUR)
    if NADA + .4 < t < S[6] - .3: poptag(ctx, t, NADA + .4, "JUEZ PETER TOMKA (CIJ)", 540, 1330, 40, CRE)
    src(ctx, "CIJ, 1/12/2022 · Al Jazeera · Univ. de Navarra", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, 0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(TUR if on else LIL), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CRE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(12):
            a_ = i * .524; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: cloud(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 40 * q + .1)
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*OCR, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1110, bounce(t, TOD), lambda: tag(ctx, "UNA FRONTERA RARA CADA DÍA", 540, 1110, 44, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿RÍO", "O CANAL?", 70, 150)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEG - .05); follow(ctx, t)

BOOMS = [(HAYA + .17, 6), (ANU + .17, 5)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UNA FRONTERA RARA CADA DÍA", 540, 1330, 46, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("tape", "swish", "slide", "tape", "swish", "slide")[j - 1], S[j] - .36, .24), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "silala", "Silala el rio que Bolivia decia que no era un rio",
           cut + [E("blip", .2, .2), E("glitch", NORIO, .2), E("riser_short", HAYA - .45, .16), E("impact", HAYA + .17, .3)]
           + [E("chime", SIL, .2), E("pop", NACE, .2)] + [E("tick", M44 + k * .1, .1) for k in range(7)] + [E("whoosh", BAJA, .2), E("sparkle", ATA + .1, .22)]
           + [E("click", TREN - .1, .2)] + [E("thump", TREN + .15 + k * .17, .16) for k in range(6)] + [E("pop", CANA + k * .1, .12) for k in range(0, 8, 2)] + [E("chime", AGUA2, .2), E("thump", ANTO, .24)]
           + [E("blip", N97, .2), E("impact", ANU + .17, .3), E("glitch", EVO, .2), E("riser_short", ROB - .5, .14), E("sweep_down", ROB + .3, .18)]
           + [E("click", COMP, .2), E("thump", COMP + .3, .2), E("click", BOL, .2), E("thump", BOL + .3, .2)] + [E("pop", ART + .2 + k * .08, .12) for k in range(0, 8, 2)] + [E("tick", PAG + k * .07, .12) for k in range(9)]
           + [E("glitch", LOC, .2), E("slide", ACE, .22), E("sparkle", ACE + .45, .22), E("thump", N22, .24), E("impact", NOPAG, .26), E("thump", JUEZ, .26), E("thump", JUEZ + .3, .22), E("tape", NADA + .1, .2)]
           + [E("pop", RCAN + .2, .22), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="afro", seed=531,
           stills=[0.0, .8, 1.6, NORIO + .4, HAYA + .5, S[1] + .4, NACE + .4, M44 + .6, BAJA + .5, ATA + .4, S[2] + .5, TREN + 1.4, CANA + .7, AGUA2 + .4, ANTO + .4, S[3] + .5, ANU + .5, N16 + .3, ROB + .5, S[4] + .4, COMP + .5, BOL + .5, ART + .5, PAG + .4, S[5] + .4, ACE + .5, N22 + .4, NOPAG + .6, JUEZ + .5, NADA + .6, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, TEND + .2, TEND + .9])
