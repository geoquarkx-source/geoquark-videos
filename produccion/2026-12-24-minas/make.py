"""Reel 24/12/2026 — Minas en la frontera de Chile, PARTE 1 de "Fronteras minadas". Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "desierto y peligro": arena de Atacama, ocre, cobalto, rojo señal, amarillo advertencia, crema
NAV = (.12, .37, .82); OLI = (.37, .42, .2); SAN = (.9, .75, .54); CRE = (1, .97, .9); YEL = (1, .78, .12); RED = (.88, .19, .25); CYA = (.12, .37, .82); INK = (.08, .08, .1)
WHITE = (1, 1, 1); DK = (.12, .07, .03); OCH = (.81, .55, .25); FOR = (.18, .62, .36)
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
WARP = {0: [("y", 3.33)], 1: [("a", 2.59)], 2: [("por", 2.02)], 4: [("Pero", 5.0), ("las", 5.65)], 5: [("hacen", 2.66), ("Una", 5.31), ("Y", 6.56)], 6: [("¿Habría", 4.92), ("Seguí", 7.63), ("¡mañana,", 8.67)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=491, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("minas", TOTAL + 0.1, W, H, P)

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
def hazard(ctx, x, y, w, h, t=0, sp=0):
    """franja negro/amarillo en diagonal"""
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); ctx.set_source_rgba(*YEL, 1); ctx.paint()
    off = (t * sp) % 80
    for i in range(-2, int(w / 40) + 4):
        x0 = x + i * 80 - off; ctx.move_to(x0, y + h); ctx.line_to(x0 + 40, y + h); ctx.line_to(x0 + 40 + h, y); ctx.line_to(x0 + h, y); ctx.close_path()
    ctx.set_source_rgba(*INK, 1); ctx.fill(); ctx.restore()
def slab(ctx, t, a, l1, l2, s1=66, s2=124, b=None, still=False, c2=RED):
    """cartel = SEÑAL DE PELIGRO: panel crema con franjas negro/amarillo arriba y abajo, triángulo a la izquierda; cae y rebota como un cartel clavado"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    y0 = 230; x, w, h = 50, 980, 280
    dy = 0 if still else (-420 * (1 - eout(min(1, u / .26))) + (18 * math.exp(-(u - .26) * 9) * math.sin((u - .26) * 30) if u > .26 else 0))
    ctx.save(); ctx.translate(0, dy + 3 * math.sin(t * 1.4)); y = y0
    gq.rrect(ctx, x + 12, y + 14, w, h, 16); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 16); ctx.set_source_rgba(*CRE, .98); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 16); ctx.clip(); hazard(ctx, x, y, w, 30, t, 60); hazard(ctx, x, y + h - 30, w, 30, t, -60); ctx.restore()
    gq.rrect(ctx, x, y, w, h, 16); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke()
    for cx in (x + 26, x + w - 26): ctx.arc(cx, y + h / 2, 9, 0, 6.3); ctx.set_source_rgba(.55, .55, .6, 1); ctx.fill()
    st(ctx, l1, 540, y + 102 + s1 * .36 * .95, s1 * .95, INK, maxw=860)
    st(ctx, l2, 540, y + 205 + s2 * .36 * .92, s2 * .92, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = CINTA DE PELIGRO: banda con puntas de franjas negro/amarillo"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.2); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, 8); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, 8); ctx.set_source_rgba(*fill, 1); ctx.fill()
    ctx.save(); gq.rrect(ctx, x0, y0, tw, h, 8); ctx.clip(); hazard(ctx, x0, y0, size * .7, h); hazard(ctx, x0 + tw - size * .7, y0, size * .7, h); ctx.restore()
    gq.rrect(ctx, x0, y0, tw, h, 8); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, s, x, y + size * 0.38, size, fg, maxw=tw - size * 1.8)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "FRONTERAS MINADAS · PARTE 1"; ctx.select_font_face(gq.FONT); ctx.set_font_size(36); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 10); ctx.set_source_rgba(*INK, .92); ctx.fill_preserve(); ctx.set_source_rgba(*YEL, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 173, 36, YEL); ctx.restore()
# ---- transición CINTA DE PELIGRO: tres cintas "PELIGRO · MINAS" gigantes que cruzan en diagonal
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .42
    if not -1 < u < 1: return
    for k in range(3):
        ctx.save(); ctx.translate(540 + (u * 1900 if n % 2 else -u * 1900) * (1 + .15 * k), 960 + (k - 1) * 520 + (u * 300)); ctx.rotate(-.42 if n % 2 else .42)
        ctx.rectangle(-1500, -150, 3000, 300); ctx.set_source_rgba(*YEL, 1); ctx.fill()
        hazard(ctx, -1500, -150, 3000, 34); hazard(ctx, -1500, 116, 3000, 34)
        ctx.select_font_face(gq.FONT); ctx.set_font_size(130)
        for j in range(-3, 4): text(ctx, "PELIGRO · MINAS", j * 1200, 46, 130, (*INK, 1), font=gq.FONT, anchor="c", shadow=False)
        ctx.restore()
# ---- corte dentro de la frase: ONDA DE DETECTOR (anillos amarillos)
ADV = [MIL - .1, VOL - .05, MET - .2, GUE - .2, CAMP - .2, ARI - .2, SAC - .1, OTT - .2, KIL - .2, PLAN - .2, NOV - .2]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .5
        if not 0 < u < 1: continue
        for k in range(3):
            r = 80 + 900 * eout(max(0, u - k * .12)); ctx.new_path(); ctx.arc(540, 960, r, 0, 6.3); ctx.set_source_rgba(*YEL, .55 * (1 - u)); ctx.set_line_width(10 * (1 - u) + 2); ctx.stroke()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[6] + D[6] + .05

def over0(ctx, t):
    slab(ctx, t, -1, "CHILE:", "¡SU FRONTERA SIGUE MINADA!", 66, 104, still=True)
    if t > MIL: poptag(ctx, t, MIL, f"≈ {cnt(t, MIL, MIL + 1.8, 0, 179815)} MINAS SACADAS", 540, 1330, 44, YEL)
    src(ctx, "Gobierno de Chile, 2020 (vía NTN24) · El Dínamo, 14/9/2026", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < MET - .2: slab(ctx, t, a + .02, "ARICA, SEPTIEMBRE DE 2026:", "¡VOLÓ UNA CAMIONETA!", 56, 112)
    else: slab(ctx, t, MET - .2, "A 280 METROS", "DEL LÍMITE CON PERÚ", 66, 108)
    if VOL + .4 < t < MET - .2: poptag(ctx, t, VOL + .4, "MINA ANTITANQUE", 540, 1330, 46, YEL)
    if t > MET + .3: x, y = at("hito", t); poptag(ctx, t, MET + .3, "HITO CHILE–PERÚ", x, cy_(y - 60), 42, YEL)
    src(ctx, "El Dínamo, 14/9/2026 · CNN Chile, octubre de 2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < GUE - .25: slab(ctx, t, a + .02, "LAS ENTERRÓ LA", "DICTADURA DE PINOCHET", 62, 104)
    else: slab(ctx, t, GUE - .25, "POR MIEDO A UNA GUERRA", "CON SUS 3 VECINOS", 56, 112)
    if DIC + .5 < t < GUE - .25: poptag(ctx, t, DIC + .5, "1973–1990 · AÑOS 70 Y 80", 540, 1330, 44, YEL)
    for tt, n, lab in ((P["pe"], "pe", "PERÚ"), (P["bo"], "bo", "BOLIVIA"), (P["ar"], "ar", "ARGENTINA")):
        if tt + .1 < t < S[3] - .55: x, y = at(n, t); poptag(ctx, t, tt + .1, lab, x, cy_(y), 44, CRE)
    src(ctx, "CNN Chile, oct. 2026 · NTN24, 2023 · MercoPress, 2016", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < ARI - .25: slab(ctx, t, a + .02, "FUERON", "194 CAMPOS MINADOS", 62, 116)
    else: slab(ctx, t, ARI - .25, "DESDE ARICA", "HASTA EL CANAL BEAGLE", 62, 104)
    src(ctx, "MercoPress, 29/5/2016 (datos del Ejército de Chile)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < OTT - .25: slab(ctx, t, a + .02, "2020: CHILE ANUNCIÓ", "CERO ANTIPERSONALES", 62, 112, c2=FOR)
    elif t < PER - .1: slab(ctx, t, OTT - .25, "COMO PIDE EL", "TRATADO DE OTTAWA", 62, 112, c2=FOR)
    else: slab(ctx, t, PER - .1, "PERO LAS ANTITANQUE…", "¡NO ENTRAN!", 58, 140)
    if SAC + .2 < t < PER - .1: poptag(ctx, t, SAC + .2, "179.815 MINAS DESTRUIDAS", 540, 1330, 44, YEL)
    src(ctx, "Gobierno de Chile, 2020 · El Dínamo, 14/9/2026 · CNN Chile", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < PERS - .2: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150)
    elif t < KIL - .3: slab(ctx, t, PERS - .2, "UNA PERSONA CAMINANDO:", "NO LA ACTIVA", 56, 124, c2=FOR)
    elif t < CAMI - .2: slab(ctx, t, KIL - .3, "HACEN FALTA", "160 KILOS O MÁS", 62, 120)
    elif t < PLAN - .25: slab(ctx, t, CAMI - .2, "UNA CAMIONETA:", "¡SÍ!", 62, 150)
    else: slab(ctx, t, PLAN - .25, "Y NO HAY PLAN", "PARA SACARLAS", 62, 120)
    if KIL + .8 < t < CAMI - .2: poptag(ctx, t, KIL + .8, "≈ 10,5 KG DE TNT ADENTRO", 540, 1330, 42, YEL)
    src(ctx, "Cmdte. Rodrigo Parada y Min. de Defensa, en El Dínamo, 14/9/2026", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(FOR if on else YEL), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CRE if on else INK, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); hx_, hy_ = 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62
            ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(i); ctx.rectangle(-14 * q, -18 * q, 28 * q + .1, 36 * q + .1); ctx.set_source_rgba(*(YEL, RED, OCH)[i % 3], q); ctx.fill(); ctx.restore()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*RED, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > MAN: scaled(ctx, 540, 1110, bounce(t, MAN), lambda: tag(ctx, "MAÑANA, LA PARTE 2", 540, 1110, 44, YEL))
def over6(ctx, t):
    a = S[6]
    if t < HAB - .2: slab(ctx, t, a + .02, "OTRA FRONTERA MINADA:", "UNA GUERRA DE 1995", 58, 112)
    elif t < SEG - .05: slab(ctx, t, HAB - .2, "¿HABRÍA QUE", "SACARLAS?", 64, 140)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    if OTRA + 1.2 < t < HAB - .2: x, y = at("ec", t); poptag(ctx, t, OTRA + 1.2, "¿CUÁL? EN LA PARTE 2", x, cy_(y + 40), 44, YEL)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEG - .05); follow(ctx, t)

BOOMS = [(P["vol"] + .05, 12), (P["ant"] + .3, 8), (P["cami"] + .1, 7)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "MAÑANA, LA PARTE 2", 540, 1330, 46, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "tape", "swish", "slide", "tape")[j - 1], S[j] - .36, .24), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "minas", "Minas en la frontera de Chile parte 1",
           cut + [E("blip", .2, .2)] + [E("tick", MIL + k * .15, .12) for k in range(12)] + [E("thump", QUE + .2, .3)]
           + [E("riser_short", VOL - .8, .2), E("boom", VOL, .4), E("pop", VOL + .4, .2), E("slide", MET, .22), E("chime", MET + .3, .2)]
           + [E("click", S[2] + .4, .2), E("pop", DIC + .5, .2), E("thump", P["pe"], .22), E("thump", P["bo"], .2), E("thump", P["ar"], .22)] + [E("tick", P["mc"] + k * .17, .1) for k in range(10)]
           + [E("blip", S[3] + .3, .2)] + [E("tick", P["f0"] + k * .3, .12) for k in range(12)] + [E("sparkle", ARI, .2)]
           + [E("click", S[4] + .3, .2)] + [E("pop", P["sac"] + k * .16 + .5, .14) for k in range(0, 12, 2)] + [E("chime", OTT + .2, .22), E("impact", P["ant"] + .3, .32), E("glitch", NOE, .24)]
           + [E("glitch", LOC, .22), E("tick", PERS + .8, .2), E("blip", PERS + 1.2, .2), E("riser_short", KIL - .6, .2)] + [E("tick", KIL - .2 + k * .1, .1) for k in range(8)] + [E("thump", CAMI + .1, .34), E("glitch", CAMI + .2, .2), E("gong", PLAN, .22)]
           + [E("sweep_down", S[6] + .1, .22), E("sparkle", OTRA + 1.2, .2), E("pop", HAB, .22), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", MAN, .26), E("pop", TEND + .25, .26)],
           style="afro", seed=491,
           stills=[0.0, .7, 1.6, 2.6, QUE + .3, S[1] + .4, VOL + .4, MET + .5, S[2] + .5, DIC + .9, AR + .4, S[3] + .5, CAMP + .5, ARI + .5, BEA + .6, S[4] + .5, SAC + .8, OTT + .4, ANT + .5, NOE + .4, S[5] + .4, PERS + 1.0, KIL + .9, CAMI + .4, PLAN + .4, S[6] + .4, OTRA + 1.5, HAB + .5, LEO + .6, SEG + .5, SEG + 1.3, TEND + .2, TEND + .9])
