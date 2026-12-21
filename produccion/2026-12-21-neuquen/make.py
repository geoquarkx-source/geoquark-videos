"""Reel 21/12/2026 — La antena china de Neuquén (serie "China en Sudamérica", PARTE 1). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "estepa de noche y radar"
NIGHT = (.106, .078, .25); SCR = (.035, .09, .075); GRN = (.30, 1, .63); RED = (.90, .23, .18); GOLD = (.96, .77, .26); CRE = (1, .945, .87); INK = (.106, .082, .19)
LILA = (.48, .36, .77); ARC = (.455, .725, .918); USB = (.17, .29, .60); WHITE = (1, 1, 1); PEACH = (1, .62, .43); DK = NIGHT; AMA = GOLD

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=GRN)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("¡35", 3.56), ("Y", 5.21)], 1: [("cedidas", 2.38), ("Como", 4.38)], 2: [("esta", 1.52)], 3: [("Y", 3.34)], 4: [("El", .85), ("y", 5.15)], 5: [("uso", 1.47), ("Washington", 2.64)], 6: [("Te", 1.21), ("Y", 2.73)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=401, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 40, 60); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("neuquen", TOTAL + 0.1, W, H, P)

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
def slab(ctx, t, a, l1, l2, s1=66, s2=124, b=None, still=False, c2=CRE):
    """cartel = PANTALLA DE RADAR: vidrio verde oscuro con líneas de barrido, radar girando a la izquierda, borde fosforescente; baja con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 13); y = 230; x, w, h = 50, 980, 280
    ctx.save(); ctx.translate(0, (1 - k) * -540); ctx.translate(540, y + h / 2); ctx.rotate(.006 * math.sin(t * 2.1) + (1 - min(1, k)) * .05); ctx.translate(-540, -y - h / 2)
    gq.rrect(ctx, x + 6, y + 14, w, h, 40); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 40); ctx.set_source_rgba(*SCR, .96); ctx.fill_preserve(); ctx.set_source_rgba(*GRN, 1); ctx.set_line_width(7); ctx.stroke()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 40); ctx.clip()
    for i in range(0, h, 9): ctx.rectangle(x, y + i, w, 3); ctx.set_source_rgba(*GRN, .05); ctx.fill()
    sy = y + ((t * 260) % (h + 80)) - 40; g = cairo.LinearGradient(0, sy - 40, 0, sy); g.add_color_stop_rgba(0, *GRN, 0); g.add_color_stop_rgba(1, *GRN, .16); ctx.set_source(g); ctx.rectangle(x, sy - 40, w, 40); ctx.fill()
    ctx.restore()
    cx, cy, r = x + 74, y + 70, 40  # mini radar
    for rr in (r, r * .6): ctx.new_path(); ctx.arc(cx, cy, rr, 0, 6.283); ctx.set_source_rgba(*GRN, .7); ctx.set_line_width(2.5); ctx.stroke()
    th = t * 4; ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r, th - .9, th); ctx.close_path(); ctx.set_source_rgba(*GRN, .45); ctx.fill()
    ctx.new_path(); ctx.arc(cx + 18 * math.cos(1.3), cy + 18 * math.sin(1.3), 5, 0, 6.3); ctx.set_source_rgba(*RED, .5 + .5 * math.sin(t * 8)); ctx.fill()
    for i in range(4): ctx.rectangle(x + w - 70 - i * 22, y + 56 - (i % 2) * 6, 12, 26 + (i % 2) * 12); ctx.set_source_rgba(*GRN, .75 if (int(t * 6) + i) % 4 else .25); ctx.fill()
    st(ctx, l1, 540, y + 70 + s1 * .36 * .78, s1 * .78, GRN, maxw=620)
    ctx.rectangle(x + 40, y + 120, w - 80, 3); ctx.set_source_rgba(*GRN, .35); ctx.fill()
    st(ctx, l2, 540, y + 205 + s2 * .36 * .85, s2 * .85, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = PIN DE SEÑAL: píldora con punto que titila y dos arcos de señal"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.55; tw = min(940, ctx.text_extents(s)[4] + size * 2.1); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for dx, dy, c in ((5, 9, (0, 0, 0, .4)), (0, 0, (*fill, 1))): gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, h / 2); ctx.set_source_rgba(*c); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    dx = x0 + size * .62; ctx.new_path(); ctx.arc(dx, y, size * .16, 0, 6.3); ctx.set_source_rgba(*RED, 1); ctx.fill()
    for k in (1, 2): ctx.new_path(); ctx.arc(dx, y, size * .16 + k * size * .14, -.9, .9); ctx.set_source_rgba(*INK, .8); ctx.set_line_width(3.5); ctx.stroke()
    st(ctx, s, x + size * .45, y + size * 0.40, size, fg, maxw=tw - size * 1.4)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    """"PARTE 1" chiquito arriba, recién después del gancho"""
    k = popk(t, 3.3, TEND)
    if k <= 0: return
    s = "CHINA EN SUDAMÉRICA · PARTE 1"; ctx.select_font_face(gq.FONT); ctx.set_font_size(34); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 140 - 30 * (1 - k), tw, 58, 29); ctx.set_source_rgba(*RED, .95 * k); ctx.fill(); st(ctx, s, 540, 182 - 30 * (1 - k), 34, WHITE, k)
# ---- transición BARRIDO DE RADAR: un haz verde gira 360° y tapa/destapa con la grilla del radar
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .38
    if not -1 < u < 1: return
    cx, cy, R = 540, 960, 2300; d = 1 if n % 2 else -1; th = -math.pi / 2 + d * 2 * math.pi * ease(u + 1 if u < 0 else u)
    a0 = -math.pi / 2
    ctx.save(); ctx.new_path(); ctx.move_to(cx, cy)
    if u < 0: (ctx.arc if d > 0 else ctx.arc_negative)(cx, cy, R, a0, th)
    else: (ctx.arc if d > 0 else ctx.arc_negative)(cx, cy, R, th, a0 + d * 2 * math.pi)
    ctx.close_path(); ctx.set_source_rgba(*SCR, 1); ctx.fill_preserve(); ctx.clip()
    for r in range(120, 2000, 170): ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.3); ctx.set_source_rgba(*GRN, .28); ctx.set_line_width(4); ctx.stroke()
    for i in range(12): a = i * math.pi / 6; ctx.new_path(); ctx.move_to(cx, cy); ctx.line_to(cx + 2000 * math.cos(a), cy + 2000 * math.sin(a)); ctx.set_source_rgba(*GRN, .18); ctx.set_line_width(3); ctx.stroke()
    for i in range(9): a = i * 2.3; r = 260 + (i * 173) % 700; ctx.new_path(); ctx.arc(cx + r * math.cos(a), cy + r * math.sin(a), 14, 0, 6.3); ctx.set_source_rgba(*(RED if i % 3 == 0 else GRN), .9); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(th)
    for k in range(10): ctx.new_path(); ctx.move_to(0, 0); ctx.arc_negative(0, 0, R, 0, -.03 * (k + 1)) if d > 0 else ctx.arc(0, 0, R, 0, .03 * (k + 1)); ctx.close_path(); ctx.set_source_rgba(*GRN, .12); ctx.fill()
    ctx.rectangle(0, -7, R, 14); ctx.set_source_rgba(*GRN, 1); ctx.fill(); ctx.restore()
# ---- corte dentro de la frase: GLITCH de señal (bandas horizontales corridas)
ADV = [M35 - .12, CAN - .15]
def glitch(arr, t):
    for n, tc in enumerate(ADV):
        u = (t - tc) / .22
        if not -1 < u < 1: continue
        k = 1 - abs(u); rng = np.random.default_rng(int(t * 30) + n * 99)
        for i in range(9):
            y = int(rng.integers(0, H - 120)); h = int(rng.integers(30, 140)); sh = int((rng.random() - .5) * 260 * k)
            arr[y:y + h] = np.roll(arr[y:y + h], sh, 1)
            if i % 3 == 0: arr[y:y + h, :, 1] = np.clip(arr[y:y + h, :, 1].astype(int) + int(120 * k), 0, 255)
    return arr
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)

# ------------------------------------------------ overlays
def over0(ctx, t):
    if t < M35 - .1: slab(ctx, t, -1, "EN LA PATAGONIA ARGENTINA,", "CHINA TIENE ESTA ANTENA", 70, 112, still=True, c2=CRE)
    elif t < US - .05: slab(ctx, t, M35 - .1, "UNA ANTENA DE", cnt(t, M35, M35 + .8, 0, 35) + " METROS", 70, 150, c2=GOLD)
    else: slab(ctx, t, US - .05, "EE.UU. ADVIERTE:", "¿PODRÍA ESPIAR?", 70, 140, c2=(1, .42, .36))
    if M35 + .5 < t < US - .05: x, y = at("bld", t); poptag(ctx, t, M35 + .5, "≈ edificio de 12 pisos", x, cy_(y - 50), 44, CRE)
    if t < M35 - .1: poptag(ctx, t, .9, "NEUQUÉN", 270, 720, 54, GOLD)
    src(ctx, "Estación de Espacio Lejano CLTC–CONAE · plato de 35 m · operativa desde 2018" if t < US else "Comité Selecto de la Cámara de EE.UU.: «capacidad latente» de inteligencia", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < DOS - .05: slab(ctx, t, a + .02, "ESTÁ EN", "NEUQUÉN", 70, 150, c2=GOLD); x, y = at("pin", t); poptag(ctx, t, NQN + .25, "Bajada del Agrio", x, cy_(y - 40), 46, CRE)
    elif t < COMO - .05: slab(ctx, t, DOS - .05, "≈ 200 HECTÁREAS", "CEDIDAS POR " + cnt(t, CED, CIN + .5, 0, 50) + " AÑOS", 70, 112, c2=CRE)
    else: slab(ctx, t, COMO - .05, "COMO", cnt(t, COMO, CAN + .5, 0, 280) + " CANCHAS", 70, 140, c2=GOLD)
    src(ctx, "Comodato por 50 años (acuerdo CLTC–CONAE de 2012, ley de 2015) · Chequeado" if t < COMO else "Cancha de 105 × 68 m ≈ 0,71 ha → 200 ha ≈ 280 canchas", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < ANT2 - .05: slab(ctx, t, a + .02, "PARA CHINA", "ES CIENCIA", 70, 150, c2=GRN)
    else: slab(ctx, t, ANT2 - .05, "AYUDÓ A GUIAR A LA 1.ª NAVE", "EN LA CARA OCULTA DE LA LUNA", 62, 100, c2=CRE)
    x, y = at("land", t); poptag(ctx, t, PRI + .35, "Chang'e 4 · 2019", x, cy_(y - 40), 48, GOLD)
    if t > CAR: x, y = at("earth", t); poptag(ctx, t, CAR, "Tierra", x - 40, cy_(y + 70), 40, ARC)
    src(ctx, "Neuquén es una de las estaciones que apoyó Chang'e 4 (2019) y Chang'e 5 (2020) · Chequeado", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < INF - .05: slab(ctx, t, a + .02, "ARGENTINA LA USA", "SOLO EL " + cnt(t, DIEZ - .2, DIEZ + .4, 0, 10) + " %", 70, 150, c2=ARC)
    else: slab(ctx, t, INF - .05, "INFORME DEL CONGRESO DE EE.UU.:", "«SIN SUPERVISIÓN»", 60, 128, c2=(1, .42, .36))
    if DIEZ + .3 < t < INF - .1: x, y = at("argSl", t); poptag(ctx, t, DIEZ + .3, "10 % para Argentina", x, cy_(y - 60), 46, ARC)
    src(ctx, "CONAE: 10 % del tiempo de la antena (876 h por año) · Chequeado / ANB" if t < INF else "Comité Selecto de la Cámara de EE.UU. (2026): el acuerdo no fijó mecanismo de supervisión", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < QUI - .05: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 70, 150, c2=GOLD)
    elif t < SIG - .05: slab(ctx, t, QUI - .05, "15/12: ARGENTINA FIRMA", "UN ACUERDO ESPACIAL CON EE.UU.", 66, 96, c2=CRE)
    else: slab(ctx, t, SIG - .05, "...Y LA ANTENA CHINA", "SIGUE AHÍ", 70, 150, c2=(1, .42, .36))
    src(ctx, "Declaración Quirno–Rubio, G20 de Miami, 15/12/2026 · no dispone cerrar la estación (Alerta Digital)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < WAS - .05: slab(ctx, t, a + .02, "EL ACUERDO CON CHINA DICE:", "USO SOLO CIVIL", 64, 136, c2=GRN)
    else: slab(ctx, t, WAS - .05, "WASHINGTON", "TEME LO CONTRARIO", 70, 124, c2=(1, .42, .36))
    x, y = at("panL", t); poptag(ctx, t, a + .5, "China y CONAE", x, cy_(y + 260), 40, GRN)
    if t > WAS: x, y = at("panR", t); poptag(ctx, t, WAS + .1, "EE.UU.", x, cy_(y + 260), 40, (1, .55, .5))
    src(ctx, "Protocolo de 2016: «exclusivamente ... uso civil» · Embajada china: «cooperación espacial»", popk(t, a + .4))
TEND = S[6] + D[6] + .05
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 800; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GRN if on else RED), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK if on else CRE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(AMA if i % 2 else GRN), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*AMA, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > MAN: scaled(ctx, 540, 1060, bounce(t, MAN), lambda: tag(ctx, "MAÑANA, PARTE 2: EL PUERTO CHINO EN PERÚ", 540, 1060, 46, GOLD))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿CIENCIA O", "ESPIONAJE?", 70, 150, c2=GOLD)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 70, 150, b=TEND, c2=GRN)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, GRN, b=SEG - .05); follow(ctx, t)

BOOMS = [(M35 + .05, 9), (US + .05, 12), (P["l1"], 10), (P["sup"] + .3, 8), (P["doc"] + .35, 12), (P["stamp"] + .2, 9)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): sweepT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = glitch(np.ascontiguousarray(arr), t)
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "MAÑANA: PARTE 2", 540, 1330, 52, AMA))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "slide", "swish")[j % 3], S[j] - .36, .26), E("blip", S[j] - .02, .22))] + [E("glitch", ADV[0] - .05, .30), E("glitch", ADV[1] - .05, .26)]
    rk.run(frame, tl, OUT, "neuquen", "La antena china de Neuquén",
           cut + [E("blip", .25, .2), E("pop", .9, .22), E("chime", ANT, .2)] + [E("tick", M35 + i * .8 / 12, .13) for i in range(12)] + [E("thump", M35 + .05, .3), E("pop", M35 + .5, .22), E("impact", US + .05, .38), E("glitch", US + .15, .2)]
           + [E("thump", P["pin"] + .3, .3), E("pop", NQN + .25, .22), E("slide", DOS, .22)] + [E("tick", CED + i * .2, .13) for i in range(6)] + [E("pop" if i % 2 else "click", P["can0"] + .5 + i * .35, .18) for i in range(10)] + [E("sparkle", CAN + .5, .26)]
           + [E("riser_short", P["l0"], .2), E("thump", P["l1"], .34), E("sparkle", PRI + .35, .24), E("blip", CAR, .2)]
           + [E("thump" if i % 2 else "tick", P["tor0"] + i * .07, .16) for i in range(0, 10, 2)] + [E("slide", P["arg"], .24), E("pop", DIEZ + .3, .22), E("click", P["sup"], .24), E("thump", P["sup"] + .3, .3)]
           + [E("thump", P["doc"] + .35, .36), E("tape", FIR - .3, .2), E("impact", P["stamp"] + .2, .34), E("glitch", SIG, .24)]
           + [E("chime", P["bal"] + .1, .22), E("swish", WAS, .22), E("pop", WAS + .1, .22)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", MAN, .26), E("pop", TEND + .25, .26)],
           style="electro", seed=401,
           stills=[0.0, .7, 1.6, 2.6, ANT + .3, M35 + .3, M35 + 1.0, US + .5, S[1] + .4, NQN + .5, DOS + .4, CIN + .3, COMO + .4, CAN + .4, S[2] + .4, ANT2 + .4, PRI + .5, CAR + .3, S[3] + .4, DIEZ + .5, INF + .4, NAD + .3, S[4] + .3, QUI + .5, FIR + .4, SIG + .4, SIG + 1.0, S[5] + .4, CIV + .3, WAS + .4, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, MAN + .5, TEND + .2, TEND + .9])
