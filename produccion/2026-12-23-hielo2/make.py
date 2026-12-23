"""Reel 23/12/2026 — Campo de Hielo Sur, PARTE 2: la patrulla que Argentina subió a redes. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "pantalla y granito": azul noche, cian notificación, rosa like, amarillo alerta, granito, nieve
NAVY = (.05, .11, .19); CYN = (.10, .83, 1); PNK = (1, .24, .5); YEL = (1, .82, .25); GRAN = (.76, .44, .35); SNOW = (1, 1, 1); INK = (.06, .09, .16); GRY = (.45, .5, .6)
REDT = (.86, .14, .2); ARC = (.455, .725, .918); CRE = SNOW; DK = NAVY; ORG = YEL

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=CYN)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=511, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 40, 60); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("hielo2", TOTAL + 0.1, W, H, P)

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
def slab(ctx, t, a, l1, l2, s1=60, s2=120, b=None, still=False, c2=INK):
    """cartel = NOTIFICACIÓN de celular: tarjeta blanca con ícono cian, "GEOQUARK · AHORA", baja desde arriba con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 13); y = 220; x, w, h = 50, 980, 300
    ctx.save(); ctx.translate(0, (1 - k) * -520)
    gq.rrect(ctx, x + 8, y + 16, w, h, 44); ctx.set_source_rgba(0, 0, 0, .35); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 44); ctx.set_source_rgba(*SNOW, .97); ctx.fill()
    gq.rrect(ctx, x + 34, y + 30, 70, 70, 18); ctx.set_source_rgba(*CYN, 1); ctx.fill()
    # campanita
    bx, by = x + 69, y + 62; ctx.set_source_rgba(*SNOW, 1); ctx.new_path(); ctx.arc(bx, by - 2, 17, math.pi, 0); ctx.line_to(bx + 22, by + 18); ctx.line_to(bx - 22, by + 18); ctx.close_path(); ctx.fill(); ctx.new_path(); ctx.arc(bx, by + 24, 6, 0, 6.3); ctx.fill()
    st(ctx, "GEOQUARK · AHORA", x + 130, y + 76, 32, GRY, font=gq.FONT2, anchor="l", maxw=600)
    ctx.new_path(); ctx.arc(x + w - 52, y + 66, 13, 0, 6.3); ctx.set_source_rgba(*PNK, 1); ctx.fill()
    st(ctx, l1, 540, y + 150 + s1 * .3, s1 * .8, INK, maxw=880)
    st(ctx, l2, 540, y + 250 + s2 * .3 * .85 - 8, s2 * .85, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = BURBUJA DE CHAT con colita abajo a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 1.3); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for dx, dy, c in ((6, 9, (0, 0, 0, .35)), (0, 0, (*fill, 1))):
        gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, h * .42); ctx.set_source_rgba(*c); ctx.fill()
        ctx.new_path(); ctx.move_to(x0 + 30 + dx, y0 + h - 4 + dy); ctx.line_to(x0 + 22 + dx, y0 + h + 26 + dy); ctx.line_to(x0 + 66 + dx, y0 + h - 4 + dy); ctx.close_path(); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h * .42); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, x, y + size * 0.38, size, fg, maxw=tw - size * .8)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, SNOW, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "CAMPO DE HIELO SUR · PARTE 2"; ctx.select_font_face(gq.FONT); ctx.set_font_size(34); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*NAVY, .92); ctx.fill_preserve(); ctx.set_source_rgba(*CYN, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 172, 34, SNOW); ctx.restore()
# ---- transición DESLIZAR EL FEED: tres publicaciones (tarjetas con foto y corazón) suben como si se hiciera scroll
def heartp(ctx, x, y, r):
    ctx.new_path(); ctx.move_to(x, y + r * .9); ctx.curve_to(x - r * 1.3, y, x - r * .9, y - r * 1.1, x, y - r * .45); ctx.curve_to(x + r * .9, y - r * 1.1, x + r * 1.3, y, x, y + r * .9); ctx.close_path()
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .42
    if not -1 < u < 1: return
    e = ease((u + 1) / 2)
    for j in range(3):
        top = H + 60 - e * (H * 3 + 400) + j * (H + 120)
        ctx.save(); gq.rrect(ctx, 30, top, W - 60, H, 60); ctx.set_source_rgba(*(NAVY, (.09, .17, .3), NAVY)[j], 1); ctx.fill_preserve(); ctx.set_source_rgba(*(CYN, PNK, YEL)[(j + n) % 3], 1); ctx.set_line_width(10); ctx.stroke()
        gq.rrect(ctx, 80, top + 200, W - 160, 900, 40); ctx.set_source_rgba(*(GRAN, CYN, PNK)[(j + n) % 3], .9); ctx.fill()
        heartp(ctx, 170, top + 1260, 60); ctx.set_source_rgba(*PNK, 1); ctx.fill()
        for q in range(3): gq.rrect(ctx, 280, top + 1210 + q * 60, 560 - q * 140, 30, 15); ctx.set_source_rgba(*SNOW, .5); ctx.fill()
        ctx.restore()
# ---- dentro de la frase: PING de notificación (anillos cian + corazoncitos que suben)
ADV = [CHI - .1, CIR - .1, NOT - .1, ARG - .1]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .6
        if not 0 < u < 1: continue
        for j in range(3):
            r = 60 + 900 * ease(min(1, max(0, u * 1.2 - j * .12)))
            ctx.new_path(); ctx.arc(540, 960, r, 0, 6.3); ctx.set_source_rgba(*CYN, .7 * (1 - u)); ctx.set_line_width(16 - j * 4); ctx.stroke()
        for i in range(7):
            heartp(ctx, 160 + i * 130, 1400 - 700 * u - 60 * (i % 3), 24 + 6 * (i % 2)); ctx.set_source_rgba(*(PNK if i % 3 else CYN), 1 - u); ctx.fill()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
TEND = S[6] + D[6] + .05
def cy_(y): return min(max(y, 640), 1330)

def over0(ctx, t):
    if t < CHI - .1: slab(ctx, t, -1, "ARGENTINA LO SUBIÓ A REDES:", "PATRULLA EN HIELO EN DISPUTA", 60, 96, still=True)
    else: slab(ctx, t, CHI - .1, "Y EN CHILE DICEN:", "¡PROVOCACIÓN!", 60, 140, c2=REDT)
    if PAT - .1 < t < CHI - .1: x, y = at("ph", t); poptag(ctx, t, PAT - .1, "PUBLICADO ♥", x + 40, cy_(y - 40), 50, CYN)
    src(ctx, "Patrulla del 11 al 14/12/2026 publicada por Gendarmería Argentina (Emol, 21/12)", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < LIM - .1: slab(ctx, t, a + .02, "PARTE 2:", "EL AGUJERO DE LA FRONTERA", 60, 96)
    elif t < NUN - .1: slab(ctx, t, LIM - .1, "LÍMITE FIRMADO EN", str(round(1880 + 118 * ease(prog(t, MIL - .2, MIL + .8)))), 60, 150)
    else: slab(ctx, t, NUN - .1, "...Y NUNCA", "SE TRAZÓ", 60, 150, c2=REDT)
    if t > AGU: x, y = at("rc", t); poptag(ctx, t, AGU, "Zona sin límite", x, cy_(y - 120), 44, YEL)
    src(ctx, "Acuerdo Argentina–Chile del 16/12/1998 (Ley 25.110) · mapa esquemático: Natural Earth", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < GEN - .1: slab(ctx, t, a + .02, "DEL 11 AL 14", "DE DICIEMBRE", 60, 140)
    elif t < CIR - .25: slab(ctx, t, GEN - .1, "GENDARMES DE", "ALTA MONTAÑA", 60, 136)
    else: slab(ctx, t, CIR - .25, "HASTA EL CIRCO", "DE LOS ALTARES", 60, 130, c2=(.05, .45, .7))
    if GEN < t < CIR - .25: x, y = at("pat", t); poptag(ctx, t, GEN, "Patrulla a pie", x, cy_(y - 80), 44, YEL)
    if t > CIR: x, y = at("pc", t); poptag(ctx, t, CIR, "Circo de los Altares", x, cy_(y - 90), 44, CYN)
    src(ctx, "Grupo Especializado de Alta Montaña (Infodefensa y Emol, 21/12/2026) · ubicación aproximada", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < CON - .1: slab(ctx, t, a + .02, "GENDARMERÍA:", "OPERAMOS AHÍ SIEMPRE", 60, 100)
    else: slab(ctx, t, CON - .1, "CONTROL DE FRONTERA", "Y RESCATES", 60, 140, c2=(.05, .45, .7))
    if t > RES: x, y = at("rs", t); poptag(ctx, t, RES, "Rescate de montaña", x, cy_(y - 110), 44, PNK, SNOW)
    src(ctx, "Lo que dijo Gendarmería en su publicación (Emol, 21/12/2026)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < NOT - .15: slab(ctx, t, a + .02, "UN SENADOR CHILENO:", "ESE HIELO ES DE CHILE", 60, 100)
    elif t < NOC - .1: slab(ctx, t, NOT - .15, "PIDE UNA", "NOTA DE PROTESTA", 60, 120, c2=REDT)
    else: slab(ctx, t, NOC - .1, "LA CANCILLERÍA", "NO LO CONFIRMÓ", 60, 124)
    src(ctx, "Senador Miguel Ángel Calisto (Emol, CNN Chile, 21/12) · Cancillería (BioBio, 22/12/2026)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < CAC - .1: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 60, 150, c2=REDT)
    elif t < ARG - .1: slab(ctx, t, CAC - .1, "EL CANCILLER CHILENO:", "A PUERTAS CERRADAS", 60, 106)
    else: slab(ctx, t, ARG - .1, "ARGENTINA, SIN", "EMBAJADOR NUEVO", 60, 120, c2=REDT)
    if t > EMB: x, y = at("chair", t); poptag(ctx, t, EMB, "VACANTE", x, cy_(y - 60), 60, YEL)
    src(ctx, "Sesión reservada en Diputados · sin reemplazo tras la salida de Jorge Faurie (BioBio, 22/12/2026)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(CYN if on else PNK), 1); ctx.fill_preserve(); ctx.set_source_rgba(*SNOW, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK if on else SNOW, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(PNK if i % 2 else CYN), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*SNOW, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*CYN, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > SIC: scaled(ctx, 540, 1080, bounce(t, SIC), lambda: tag(ctx, "SI CHILE MANDA LA NOTA: PARTE 3", 540, 1080, 44, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿RUTINA O", "PROVOCACIÓN?", 60, 140, c2=REDT)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 60, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, CYN, b=SEG - .05); follow(ctx, t)

BOOMS = [(P["alert"] + .25, 12), (P["pinc"] + .25, 8), (P["resc"] + .3, 8), (P["note"] + .35, 9), (P["chair"] + .3, 7)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 48, CYN))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "sweep_down")[j % 3], S[j] - .36, .26), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "hielo2", "Campo de Hielo Sur parte 2",
           cut + [E("blip", .25, .2), E("pop", PAT - .1, .22), E("sparkle", RED, .2)] + [E("riser_short", CHI - .9, .2), E("impact", P["alert"] + .25, .34), E("glitch", PRO, .18)]
           + [E("tape", S[1] + .2, .2), E("pop", AGU, .22)] + [E("tick", MIL - .2 + k * .12, .12) for k in range(8)] + [E("thump", NUN, .26)]
           + [E("click", S[2] + .2, .2), E("pop", GEN, .2), E("chime", CIR - .2, .18), E("thump", P["pinc"] + .25, .3)]
           + [E("blip", S[3] + .3, .2), E("slide", CON - .1, .2), E("thump", P["resc"] + .3, .3), E("pop", RES, .2)]
           + [E("swish", S[4] + .3, .2), E("blip", SEN, .2), E("thump", P["note"] + .35, .3), E("tick", NOC, .16), E("glitch", NOC + .3, .16)]
           + [E("chime", LOC, .2), E("click", PUE, .22), E("sweep_down", ARG - .2, .22), E("sparkle", EMB, .24)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", SIC, .26), E("pop", TEND + .25, .26)],
           style="lofi", seed=511,
           stills=[0.0, .7, 1.6, 2.6, CHI + .4, PRO + .3, S[1] + .4, AGU + .4, MIL + .6, NUN + .3, S[2] + .5, GEN + .4, CIR + .4, ZON + .3, S[3] + .4, CON + .4, RES + .5, S[4] + .4, CHL + .2, NOT + .5, NOC + .5, S[5] + .3, CAC + .4, PUE + .5, ARG + .4, EMB + .5, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, SIC + .5, TEND + .2, TEND + .9])
