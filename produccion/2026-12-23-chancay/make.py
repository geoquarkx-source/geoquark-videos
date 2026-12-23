"""Reel 21/12/2026 — Puerto de Chancay, PARTE 2 de la serie China en Sudamérica. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "contenedor y desierto": azul naviera, coral contenedor, turquesa, mostaza, arena, crema
NAVY = (.08, .16, .32); COR = (.93, .28, .25); TURQ = (.12, .70, .71); MUST = (.97, .72, .19); SAND = (.95, .86, .68); CRE = (1, .97, .9); INK = (.06, .11, .22)
USB = (.17, .29, .60); GRN = (.30, .80, .50); WHITE = (1, 1, 1); DK = NAVY

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=MUST)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {0: [("¡Y", 2.37)], 1: [("la", 2.11)], 2: [("Costó", 2.61), ("y", 4.78)], 3: [("el", 1.32)], 4: [("Washington", 3.81), ("la", 5.0), ("China", 7.42)], 5: [("Todavía", 3.03)], 6: [("¡Estados", 2.63)], 7: [("Te", .96), ("Y", 2.79), ("¡todos", 3.94)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=431, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 40, 60); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("chancay", TOTAL + 0.1, W, H, P)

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
def slab(ctx, t, a, l1, l2, s1=66, s2=124, b=None, still=False, c2=INK, col=COR):
    """cartel = PUERTA DE CONTENEDOR: chapa corrugada de color con dos barras de cierre y etiqueta crema; entra deslizando desde la derecha con golpe"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 10); y = 225; x, w, h = 40, 1000, 300
    ctx.save(); ctx.translate((1 - k) * 900, 0); ctx.translate(540, y + h / 2); ctx.rotate(.012 * math.sin(t * 1.7)); ctx.translate(-540, -(y + h / 2))
    gq.rrect(ctx, x + 12, y + 14, w, h, 14); ctx.set_source_rgba(0, 0, 0, .38); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 14); ctx.set_source_rgba(*col, 1); ctx.fill()
    for i in range(1, 34): xx = x + i * w / 34; ctx.rectangle(xx, y + 8, 7, h - 16); ctx.set_source_rgba(0, 0, 0, .13); ctx.fill()
    for bx in (x + 70, x + w - 70):
        ctx.rectangle(bx - 7, y + 10, 14, h - 20); ctx.set_source_rgba(*MUST, 1); ctx.fill(); ctx.rectangle(bx - 16, y + h / 2 - 22, 32, 44); ctx.set_source_rgba(*INK, 1); ctx.fill()
    gq.rrect(ctx, x + 115, y + 26, w - 230, h - 52, 10); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    gq.rrect(ctx, x, y, w, h, 14); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    st(ctx, l1, 540, y + 82 + s1 * .36 * .74, s1 * .74, INK, maxw=700)
    st(ctx, l2, 540, y + 200 + s2 * .36 * .8, s2 * .8, c2, maxw=720)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = PRECINTO/ETIQUETA DE CARGA: rectángulo con esquina cortada, agujero e hilo"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.0); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2; c = h * .38
    def shape(dx, dy):
        ctx.new_path(); ctx.move_to(x0 + c + dx, y0 + dy); ctx.line_to(x0 + tw + dx, y0 + dy); ctx.line_to(x0 + tw + dx, y0 + h + dy); ctx.line_to(x0 + c + dx, y0 + h + dy); ctx.line_to(x0 + dx, y0 + h - c + dy); ctx.line_to(x0 + dx, y0 + c + dy); ctx.close_path()
    shape(6, 8); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill(); shape(0, 0); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    ctx.new_path(); ctx.arc(x0 + size * .55, y, size * .16, 0, 6.3); ctx.set_source_rgba(*INK, 1); ctx.fill()
    ctx.move_to(x0 + size * .55, y); ctx.curve_to(x0 - 20, y - 30, x0 - 40, y + 30, x0 - 60, y - 10); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, x + size * .35, y + size * 0.38, size, fg, maxw=tw - size * 1.5)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "CHINA EN SUDAMÉRICA · PARTE 2"; ctx.select_font_face(gq.FONT); ctx.set_font_size(34); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*NAVY, .92); ctx.fill_preserve(); ctx.set_source_rgba(*MUST, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 172, 34, CRE); ctx.restore()
# ---- transición CONTENEDORES: cuatro contenedores gigantes entran desde lados alternos, tapan y siguen
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .42
    if not -1 < u < 1: return
    cols = [(COR, TURQ, MUST, NAVY), (TURQ, MUST, NAVY, COR)][n % 2]
    for j in range(4):
        e = ease(min(1, max(0, (u + 1) / 2 * 1.25 - j * .07))); d = 1 if j % 2 == 0 else -1
        x = d * (W + 60) * (1 - 2 * e) - 30; y = j * H / 4 - 10; ctx.save(); ctx.translate(x, y)
        ctx.rectangle(0, 0, W + 60, H / 4 + 20); ctx.set_source_rgba(*cols[j], 1); ctx.fill()
        for i in range(0, W + 60, 34): ctx.rectangle(i, 8, 9, H / 4 + 4); ctx.set_source_rgba(0, 0, 0, .14); ctx.fill()
        ctx.rectangle(0, 0, W + 60, 12); ctx.set_source_rgba(*INK, 1); ctx.fill(); ctx.restore()
# ---- dentro de la frase: LÁSER DE ESCÁNER (línea que barre de arriba a abajo)
ADV = [EEU - .1, WAS - .1, DON - .15]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .5
        if not 0 < u < 1: continue
        y = -60 + (H + 120) * ease(u); g = cairo.LinearGradient(0, y - 160, 0, y)
        g.add_color_stop_rgba(0, .6, 1, .95, 0); g.add_color_stop_rgba(1, .6, 1, .95, .35); ctx.set_source(g); ctx.rectangle(0, y - 160, W, 160); ctx.fill()
        ctx.rectangle(0, y - 5, W, 10); ctx.set_source_rgba(.8, 1, .98, .9); ctx.fill()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
TEND = S[7] + D[7] + .05
def cy_(y): return min(max(y, 640), 1330)

#OVERLAYS
def over0(ctx, t):
    if t < EEU - .1: slab(ctx, t, -1, "CHANCAY, PERÚ:", "UN PUERTO CHINO", 66, 118, still=True)
    else: slab(ctx, t, EEU - .1, "ESTADOS UNIDOS:", "¿Y LA SOBERANÍA?", 64, 116, c2=USB, col=TURQ)
    if MEG - .1 < t < EEU - .1: x, y = at("crane", t); poptag(ctx, t, MEG - .1, "MEGAPUERTO", x, cy_(y + 40), 46, MUST)
    if t > EEU + .3: x, y = at("lupa", t); poptag(ctx, t, EEU + .4, "LUPA DE EE.UU.", x, cy_(y - 60), 42, CRE)
    src(ctx, "Inaugurado en nov. 2024 por Xi Jinping y Dina Boluarte (Andina, NPR)", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < MAR - .1: slab(ctx, t, a + .02, "PARTE 1:", "LA ANTENA DE NEUQUÉN", 62, 104, col=TURQ)
    else: slab(ctx, t, MAR - .1, "PARTE 2:", "EL MAR DE PERÚ", 62, 130, c2=COR)
    if t > ANT - .2: x, y = at("dish", t); poptag(ctx, t, ANT - .2, "Antena china, Neuquén", x, cy_(y - 40), 42, MUST)
    src(ctx, "Parte 1 en el perfil: la antena de 35 m en la Patagonia", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < COS - .25: slab(ctx, t, a + .02, "CHANCAY:", "A 80 KM DE LIMA", 62, 128)
    elif t < S60 - .2: slab(ctx, t, COS - .25, "COSTÓ", f"US$ {cnt(t, COS, DOL + .3, 0, 1300)} M", 66, 140, c2=(.18, .5, .25), col=MUST)
    else: slab(ctx, t, S60 - .2, f"EL {cnt(t, S60 - .2, S60 + .5, 0, 60)} % ES DE", "COSCO (CHINA)", 62, 128, c2=COR, col=TURQ)
    if t < COS - .3: x, y = at("town", t); poptag(ctx, t, CHA + .2, "Pueblo de Chancay", x, cy_(y - 40), 42, CRE)
    if t > S60 + .4: x, y = at("pie6", t); poptag(ctx, t, S60 + .4, "60 % COSCO", x, cy_(y - 70), 48, COR, CRE)
    if t > EST: x, y = at("pie4", t); poptag(ctx, t, EST, "40 % OTRO SOCIO", x + 40, cy_(y + 200), 40, CRE)
    if t > EST: poptag(ctx, t, EST + .1, "NAVIERA ESTATAL", 540, 1290, 50, MUST)
    src(ctx, "Andina; NPR y Bloomberg (2026) · 60/40 Cosco – Inversiones Portuarias Chancay", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < D35 - .2: slab(ctx, t, a + .02, "CON BARCOS", "DIRECTOS A CHINA", 62, 118, col=TURQ)
    elif t < D25 - .1: slab(ctx, t, D35 - .2, "ANTES:", "~35 DÍAS", 62, 150, c2=COR)
    else: slab(ctx, t, D25 - .1, "AHORA:", f"~{cnt(t, D25 - .1, D25 + .5, 35, 25)} DÍAS", 62, 150, c2=(.18, .5, .25), col=MUST)
    if t > a + .5: x, y = at("pCh", t); poptag(ctx, t, a + .5, "Chancay", x, cy_(y + 50), 42, MUST)
    if t > P["sh"] + .3: x, y = at("pSh", t); poptag(ctx, t, P["sh"] + .3, "Shanghái", x, cy_(y - 60), 42, COR, CRE)
    src(ctx, "Ministerio de Transportes de Perú (vía Escenario Mundial, 21/12/2026) · rutas esquemáticas", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < WAS - .1: slab(ctx, t, a + .02, "ENERO 2026: UN FALLO", "MENOS CONTROL", 58, 128, c2=COR)
    elif t < CHN - .1: slab(ctx, t, WAS - .1, "WASHINGTON:", "«CUESTA SOBERANÍA»", 64, 108, c2=USB, col=TURQ)
    else: slab(ctx, t, CHN - .1, "CHINA:", "«DIFAMACIÓN»", 64, 140, c2=COR, col=MUST)
    if a + .2 < t < WAS - .2: x, y = at("lupP", t); poptag(ctx, t, a + .2, "REGULADOR DE PERÚ", x, cy_(y - 120), 42, CRE)
    src(ctx, "Fallo del 29/1/2026 · Dpto. de Estado de EE.UU. y vocero chino Lin Jian (NPR, 12/2/2026)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < APE - .1: slab(ctx, t, a + .02, "JULIO 2026:", "VUELVE EL CONTROL", 64, 112, c2=(.18, .5, .25), col=TURQ)
    else: slab(ctx, t, APE - .1, "PERO TODAVÍA", "SE PUEDE APELAR", 62, 118, c2=COR)
    if t > DEV: x, y = at("lupP", t); poptag(ctx, t, DEV, "OSITRAN VUELVE", x, cy_(y + 140), 44, MUST)
    src(ctx, "Tribunal peruano, 1/7/2026: Chancay es de uso público (Bloomberg, Maritime Executive)", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < ADU - .1: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150, c2=COR, col=MUST)
    elif t < EU6 - .1: slab(ctx, t, ADU - .1, "LA ADUANA DEL", "PUERTO CHINO...", 62, 128)
    else: slab(ctx, t, EU6 - .1, "2 ESCÁNERES", "DONADOS POR EE.UU.", 66, 104, c2=USB, col=TURQ)
    for k, n in (("scan", 0), ("scan2", 1)):
        if t > DON + n * .2: x, y = at(k, t); poptag(ctx, t, DON + n * .2, "ESCÁNER", x, cy_(y + 330), 40, MUST)
    src(ctx, "El embajador de EE.UU. los donó a la aduana de Perú para Chancay (Bloomberg, jul. 2026)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GRN if on else COR), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK if on else CRE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(MUST if i % 2 else TURQ), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*TURQ, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1080, bounce(t, TOD), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1080, 46, MUST))
def over7(ctx, t):
    a = S[7]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿NEGOCIO", "O RIESGO?", 66, 150, c2=COR, col=TURQ)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 50, MUST, b=SEG - .05); follow(ctx, t)

BOOMS = [(P["uson"] + .45, 10), (P["p60"], 7), (P["gav1"] + .18, 12), (P["chn"] + .3, 8), (P["gav2"] + .18, 12), (P["usf"], 7)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 46, MUST))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "sweep_down")[j % 3], S[j] - .36, .26), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "chancay", "Puerto de Chancay parte 2",
           cut + [E("blip", .25, .2), E("pop", MEG - .1, .22), E("glitch", EEU - .15, .2), E("riser_short", EEU - .5, .18), E("thump", P["uson"] + .45, .34), E("pop", EEU + .4, .2)]
           + [E("chime", S[1] + .2, .18), E("sparkle", ANT - .2, .24), E("swish", MAR - .1, .22)]
           + [E("pop", CHA + .2, .2), E("slide", COS - .25, .2)] + [E("tick", COS + k * .2, .12) for k in range(7)] + [E("sparkle", DOL, .2), E("thump", S60 - .2, .26)] + [E("click", P["p60"] + k * .15, .18) for k in range(3)] + [E("pop", S60 + .4, .2), E("pop", EST, .2)]
           + [E("tape", S[3] + .2, .2), E("pop", S[3] + .5, .2), E("blip", D35 - .2, .2)] + [E("tick", D25 + k * .1, .12) for k in range(5)] + [E("chime", D25 + .55, .2)]
           + [E("impact", P["gav1"] + .18, .34), E("swish", P["gav1"] + .3, .2), E("glitch", WAS - .15, .2), E("thump", P["wash"] + .3, .3), E("thump", P["chn"] + .3, .3), E("pop", CHN + .3, .2)]
           + [E("impact", P["gav2"] + .18, .34), E("sparkle", DEV, .22), E("blip", APE - .1, .2)]
           + [E("chime", LOC, .2), E("slide", ADU - .1, .2), E("glitch", DON - .15, .22), E("pop", DON, .22), E("pop", DON + .2, .22), E("sparkle", ESC, .24)]
           + [E("blip", S[7] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="synthwave", seed=431,
           stills=[0.0, .7, 1.6, 2.6, EEU + .6, 4.6, S[1] + .4, MAR + .3, S[2] + .5, COS + .6, S60 + .2, EST + .3, S[3] + .4, D35, D25 + .6, S[4] + .4, WAS + .4, CHN + .3, S[5] + .4, DEV + .4, APE + .4, S[6] + .4, ADU + .3, DON + .4, ESC + .4, S[7] + .4, LEO + .6, SEG + .5, SEG + 1.3, TOD + .5, TEND + .2, TEND + .9])
