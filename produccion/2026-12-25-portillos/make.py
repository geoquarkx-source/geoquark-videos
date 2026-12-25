"""Reel 25/12/2026 — Isla Portillos: Nicaragua entró a Costa Rica y la excusa fue Google Maps. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "pin y humedal": verde humedal, azul pantalla, rojo Costa Rica, turquesa guardabarranco, amarillo pin, blanco notificación, tinta
HUM = (.16, .55, .36); BLU = (.17, .42, .95); RED = (.86, .12, .2); TUR = (.2, .8, .75); YEL = (1, .8, .15); SAL = (1, 1, 1); CRE = (1, .97, .9); INK = (.08, .08, .14); NAV = (.06, .12, .3); LIL = BLU; OCR = YEL; FLA = (1, .45, .45)
WHITE = (1, 1, 1); DK = (.06, .05, .14)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=YEL)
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
gq.enable_fx(tl, W, H, caps, seed=541, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("portillos", TOTAL + 0.1, W, H, P)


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
def slab(ctx, t, a, l1, l2, s1=58, s2=116, b=None, still=False, c2=BLU):
    """cartel = NOTIFICACIÓN DE CELULAR: tarjeta blanca redondeada con ícono de pin, cabecera "MAPA · ahora", baja deslizando desde arriba con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 240, 980, 290; k = 1 if still else eout(min(1, u / .28)); bo = 0 if still else 18 * math.exp(-u * 7) * math.sin(u * 18)
    ctx.save(); ctx.translate(0, -(1 - k) * 520 + bo)
    gq.rrect(ctx, x + 8, y + 14, w, h, 44); ctx.set_source_rgba(0, 0, 0, .35); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 44); ctx.set_source_rgba(*SAL, .97); ctx.fill()
    gq.rrect(ctx, x + 34, y + 26, 64, 64, 18); ctx.set_source_rgba(*HUM, 1); ctx.fill()
    ctx.arc(x + 66, y + 50, 16, 0, 6.3); ctx.set_source_rgba(*YEL, 1); ctx.fill(); ctx.move_to(x + 52, y + 56); ctx.line_to(x + 80, y + 56); ctx.line_to(x + 66, y + 80); ctx.close_path(); ctx.fill(); ctx.arc(x + 66, y + 50, 6, 0, 6.3); ctx.set_source_rgba(*HUM, 1); ctx.fill()
    st(ctx, "MAPA  ·  ahora", x + 120, y + 70, 34, (.45, .47, .55), font=gq.FONT2, anchor="l", maxw=500)
    st(ctx, l1, 540, y + 150 + s1 * .36 * .95, s1 * .95, INK, maxw=880)
    st(ctx, l2, 540, y + 236 + s2 * .36 * .9, s2 * .9, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = CHIP DE BÚSQUEDA con pin a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 40), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    px, py, r = x0 + size * .85, y - size * .12, size * .3
    ctx.arc(px, py, r, 0, 6.3); ctx.set_source_rgba(*RED, 1); ctx.fill(); ctx.move_to(px - r * .9, py + r * .4); ctx.line_to(px + r * .9, py + r * .4); ctx.line_to(px, py + r * 2.1); ctx.close_path(); ctx.fill(); ctx.arc(px, py, r * .4, 0, 6.3); ctx.set_source_rgba(*SAL, 1); ctx.fill()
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
    gq.rrect(ctx, 540 - tw / 2, 150, tw, 54, 27); ctx.set_source_rgba(*NAV, .94); ctx.fill_preserve(); ctx.set_source_rgba(*YEL, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 189, 34, YEL); ctx.restore()
# ---- transición MOSAICO DE MAPA: baldosas que se dan vuelta en diagonal (como un mapa que carga)
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .42
    if not -1 < u < 1: return
    cols = [HUM, BLU, TUR, YEL, SAL]; sz = 135
    for i in range(9):
        for j in range(15):
            d = (i + j) / 22 if n % 2 else (8 - i + j) / 22
            v = 1 - abs(u + .5 - d * 1.0) * 2.2
            if v <= 0: continue
            s = sz * min(1, v * 1.6); cx, cy = i * 120 + 60, j * 128 + 64
            gq.rrect(ctx, cx - s / 2, cy - s / 2, s, s, 12); ctx.set_source_rgba(*cols[(i * 3 + j) % 5], 1); ctx.fill()
def cloud(ctx, x, y, r, a=1):
    ctx.arc(x, y, r * .5, 0, 6.3); ctx.set_source_rgba(*YEL, a); ctx.fill()
# ---- corte dentro de la frase: PING de GPS (círculos amarillos desde el centro)
def pulse(ctx, t):
    for i, tc in enumerate(ADV):
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for k in range(3):
            r = 60 + 700 * eout(max(0, u - k * .12)); ctx.arc(540, 960, r, 0, 6.3)
            ctx.set_source_rgba(*YEL, .6 * (1 - u)); ctx.set_line_width(12 - k * 3); ctx.stroke()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[7] + D[7] + .05
ADV = [MIL - .1, GOO - .1, EJE - .15, N48 - .15, DRA - .1, SJ - .1, APA - .15, GMAP - .15, ADM - .15, K27 - .15, INV - .15, NIC4 - .15, FALL - .1, K3 - .15, CAN - .15, PAGO - .15, PRIM - .15, LEO - .2]

def over0(ctx, t):
    slab(ctx, t, -1, "NICARAGUA ENTRÓ A COSTA RICA…", "¿POR GOOGLE MAPS?", 56, 122, still=True)
    poptag(ctx, t, MIL + .2, "MILITARES DE NICARAGUA", 330, 1330, 40, TUR)
    poptag(ctx, t, CR0 + .1, "COSTA RICA", 860, 1240, 40, SAL)
    src(ctx, "CIJ, fallos de 2015 y 2018 · Google, 5/11/2010", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < N48 - .2: slab(ctx, t, a + .02, "Y OJO: COSTA RICA", "NO TIENE EJÉRCITO", 62, 116, c2=RED)
    else: slab(ctx, t, N48 - .2, "LO ABOLIÓ EN", "1948", 62, 150, c2=RED)
    if EJE + .3 < t < S[2] - .3: poptag(ctx, t, EJE + .3, "NI TANQUES NI SOLDADOS", 540, 1330, 44, YEL)
    src(ctx, "Abolido en 1948; Constitución de Costa Rica (1949), art. 12", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < APA - .2: slab(ctx, t, a + .02, "OCTUBRE DE 2010:", "NICARAGUA DRAGA EL RÍO", 62, 98)
    else: slab(ctx, t, APA - .2, "Y APARECEN MILITARES", "EN ISLA PORTILLOS", 56, 108, c2=RED)
    if SJ < t < APA - .2: x, y = at("sj", t); poptag(ctx, t, SJ, "RÍO SAN JUAN = FRONTERA", x, cy_(y - 80), 40, TUR)
    if DRA + .3 < t < SJ: x, y = at("dr", t); poptag(ctx, t, DRA + .3, "DRAGA", x, cy_(y - 70), 40, YEL)
    if ISL - .2 < t < S[3] - .3: poptag(ctx, t, ISL - .2, "UN HUMEDAL DE ≈ 3 KM² EN EL CARIBE", 540, 1330, 40, YEL)
    src(ctx, "CIJ (2015): el dragado empezó el 18/10/2010", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < ADM - .2: slab(ctx, t, a + .02, "SEGÚN GOOGLE MAPS,", "ESO ERA NICARAGUA", 60, 108)
    elif t < K27 - .2: slab(ctx, t, ADM - .2, "GOOGLE ADMITIÓ", "UN ERROR", 62, 140, c2=RED)
    else: slab(ctx, t, K27 - .2, "LA LÍNEA ESTABA CORRIDA", "HASTA 2,7 KM", 56, 136, c2=RED)
    if JEF + .1 < t < ADM - .2: poptag(ctx, t, JEF + .1, "EDÉN PASTORA, JEFE DEL DRAGADO", 540, 1330, 40, YEL)
    if K27 + .3 < t < S[4] - .3: x, y = at("rul", t); poptag(ctx, t, K27 + .3, "≈ 2,7 KM", x - 40, cy_(y - 40), 44, YEL)
    src(ctx, "Google, blog oficial, 5/11/2010 · La Nación (Costa Rica)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < NIC4 - .2: slab(ctx, t, a + .02, "COSTA RICA, ANTE LA CORTE:", "¡ES UNA INVASIÓN!", 54, 112, c2=RED)
    else: slab(ctx, t, NIC4 - .2, "NICARAGUA:", "¡ESA TIERRA ES NUESTRA!", 62, 96, c2=BLU)
    if HAYA < t < NIC4 - .2: poptag(ctx, t, HAYA, "CORTE INTERNACIONAL DE JUSTICIA", 540, 1330, 40, SAL)
    if NUES < t < S[5] - .3: poptag(ctx, t, NUES, "CON O SIN MAPA", 540, 1330, 44, TUR)
    src(ctx, "Posturas de los dos países ante la CIJ (2010–2015)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < CAN - .2: slab(ctx, t, a + .02, "LA HAYA, 16/12/2015:", "ES DE COSTA RICA", 60, 120, c2=RED)
    else: slab(ctx, t, CAN - .2, "LOS 3 CANALES DE NICARAGUA", "VIOLARON SU SOBERANÍA", 52, 96, c2=RED)
    if K3 < t < CAN - .2: x, y = at("islF", t); poptag(ctx, t, K3, "≈ 3 KM²", x - 120, cy_(y - 140), 46, YEL)
    if FALL + .7 < t < K3: poptag(ctx, t, FALL + .7, "VOTACIÓN: 14 A 2", 540, 1330, 44, SAL)
    src(ctx, "CIJ, fallo del 16/12/2015", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < PAGO - .2: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 62, 150)
    elif t < PRIM - .2: slab(ctx, t, PAGO - .2, "NICARAGUA PAGÓ", "US$ " + cnt(t, PAGO, DOL + .3, 0, 378890), 62, 132, c2=HUM)
    else: slab(ctx, t, PRIM - .2, "1.ª VEZ QUE ESA CORTE", "COBRA DAÑO AMBIENTAL", 56, 100, c2=HUM)
    if DOL + .3 < t < S[7] - .3: poptag(ctx, t, DOL + .3, "PAGADO EN MARZO DE 2018", 540, 1330, 42, YEL)
    src(ctx, "CIJ, 2/2/2018 · Semanario Universidad (13/3/2018) · Swissinfo", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, 0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(HUM if on else BLU), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CRE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(12):
            a_ = i * .524; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: cloud(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 40 * q + .1)
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*OCR, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1110, bounce(t, TOD), lambda: tag(ctx, "UNA FRONTERA RARA CADA DÍA", 540, 1110, 44, YEL))
def over7(ctx, t):
    a = S[7]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿ERROR DE GOOGLE", "O EXCUSA?", 62, 140)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEG - .05); follow(ctx, t)

BOOMS = [(ADM + .1, 6), (FALL + .1, 7)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UNA FRONTERA RARA CADA DÍA", 540, 1330, 46, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("click", "swish", "slide", "click", "swish", "slide", "click")[j - 1], S[j] - .36, .24), E("pop", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "portillos", "Nicaragua entro a Costa Rica y la excusa fue Google Maps",
           cut + [E("blip", .2, .2)] + [E("thump", .3 + k * .45, .12) for k in range(5)] + [E("thump", MIL, .22), E("pop", MIL + .2, .2), E("sparkle", CR0 + .1, .2), E("glitch", GOO, .24)]
           + [E("click", OJO, .2), E("impact", EJE, .28), E("tick", N48, .2), E("thump", N48 + .2, .22)]
           + [E("whoosh", N10, .2), E("pop", DRA, .2), E("chime", SJ, .2), E("riser_short", APA - .4, .14)] + [E("pop", APA + .2 + k * .15, .16) for k in range(3)] + [E("thump", ISL, .24)]
           + [E("blip", GMAP, .2), E("click", NIC3, .2), E("impact", ADM + .1, .3), E("glitch", ADM + .6, .2), E("slide", ADM + .8, .2)] + [E("tick", K27 + k * .08, .1) for k in range(6)]
           + [E("chime", HAYA, .2), E("pop", INV - .1, .24), E("swish", NIC4, .2), E("pop", NUES - .1, .24)]
           + [E("riser_short", FALL - .5, .16), E("boom", FALL + .05, .3), E("sparkle", K3, .2), E("thump", CRI, .24)] + [E("glitch", CAN + k * .15, .14) for k in range(3)] + [E("impact", SOB, .26)]
           + [E("tape", LOCO, .2)] + [E("tick", PAGO + k * .09, .1) for k in range(18)] + [E("chime", DOL + .3, .24)] + [E("sparkle", PRIM + k * .25, .16) for k in range(4)]
           + [E("pop", RERR + .1, .22), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="electro", seed=541,
           stills=[0.0, .8, 1.6, MIL + .4, GOO + .4, S[1] + .4, EJE + .4, N48 + .5, S[2] + .4, DRA + .5, SJ + .4, APA + .6, ISL + .4, S[3] + .4, GMAP + .5, NIC3 + .4, ADM + .4, K27 + .5, S[4] + .4, INV + .4, NIC4 + .3, NUES + .4, S[5] + .4, FALL + .2, K3 + .4, CRI + .4, CAN + .5, SOB + .4, S[6] + .4, PAGO + .6, DOL + .4, PRIM + .4, AMB + .4, S[7] + .4, LEO + .6, SEG + .5, SEG + 1.3, TEND + .2, TEND + .9])
