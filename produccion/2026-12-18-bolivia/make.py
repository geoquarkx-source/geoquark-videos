"""Reel 18/12/2026 — Bolivia: una Armada sin mar. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (.17, .06, .24); CREAM = (1, .965, .89); MAG = (.88, .11, .43); TUR = (.04, .66, .63); YEL = (1, .79, .12); ORG = (1, .49, .13); VIO = (.36, .13, .56); SKY = (.35, .75, 1); RED = (.90, .22, .20); WHITE = (1, 1, 1); DK = (.12, .05, .18)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=21, nums=NUMS), HL, y=1585, size=64, box=(.16, .85, .80))
def warp_caps(anch):
    """corrige el tiempo de los subtítulos: {frase: [(primera palabra de la oración, segundo real en el wav)]}"""
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("y", 1.11), ("Existe.", 2.5), ("¡Es", 3.14)], 1: [("Y", 1.99), ("¡a", 3.25)], 2: [("Unos", 1.72), ("Los", 3.75)], 3: [("En", 1.38), ("7", 2.6)], 4: [("Perú", .85), ("5", 2.35), ("¡Pero", 5.47)], 5: [("después", 3.46), ("Bolivia", 5.05), ("Para", 6.87)], 6: [("¿Bolivia", 1.0), ("Te", 2.96)]})
for k in range(len(caps.items) - 1):   # que el último subtítulo de una frase no se encime con el primero de la siguiente
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=281, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (150, 100, 120); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("bolivia", TOTAL + 0.1, W, H, P)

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

def weave(w, h, seed=0):
    """tira de aguayo: franjas con guardas de triángulos y rombos"""
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(sf); cols = [MAG, YEL, TUR, ORG, VIO, CREAM, RED]; y = 0; i = seed
    for f in (.14, .05, .24, .05, .14, .05, .24, .09):
        hh = h * f; c.set_source_rgb(*cols[i % 7]); c.rectangle(0, y, w, hh + 1); c.fill()
        if f > .2:
            n = hh * .95; c.set_source_rgb(*cols[(i + 3) % 7])
            for k in range(int(w / n) + 2): x = k * n; c.move_to(x, y + hh / 2); c.line_to(x + n / 2, y + 2); c.line_to(x + n, y + hh / 2); c.line_to(x + n / 2, y + hh - 2); c.close_path()
            c.fill(); c.set_source_rgb(*cols[(i + 5) % 7])
            for k in range(int(w / n) + 2): x = k * n + n / 2; q = n * .2; c.move_to(x - q, y + hh / 2); c.line_to(x, y + hh / 2 - q); c.line_to(x + q, y + hh / 2); c.line_to(x, y + hh / 2 + q); c.close_path()
            c.fill()
        y += hh; i += 1
    c.set_source_rgba(0, 0, 0, .07)
    for x in range(0, w, 6): c.rectangle(x, 0, 2, h)
    c.fill(); sf.flush(); return sf
BAND = weave(1000, 52, 0)
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=INK, c2=MAG, b=None, h=346, still=False):
    """cartel = tira de aguayo con flecos que se desenrolla desde el centro"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 10) * math.cos(u * 13); x, y, w_ = 62, 165, 956; hw = w_ / 2 * max(.03, min(k, 1.04))
    ctx.save(); ctx.translate(540, 0); x0, x1 = -hw, hw
    ctx.set_source_rgba(.05, .02, .10, .40); ctx.rectangle(x0 + 4, y + 14, 2 * hw, h); ctx.fill()
    for sg, xe in ((-1, x0), (1, x1)):   # flecos que se mueven
        for j in range(int(h / 13)):
            yy = y + 8 + j * 13; col = (MAG, YEL, TUR, ORG)[j % 4]; ctx.set_source_rgba(*col, 1); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(xe, yy); ctx.line_to(xe + sg * 30, yy + 4 * math.sin(t * 5 + j * .7)); ctx.stroke()
    ctx.rectangle(x0, y, 2 * hw, h); ctx.clip(); ctx.set_source_rgba(*CREAM, 1); ctx.paint()
    for yy in (y, y + h - 52): ctx.set_source_surface(BAND, -500, yy); ctx.paint()
    ctx.translate(-540, 0); m = 0
    if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .36, s1, c1, maxw=870)
    else: st(ctx, l1, 540, y + 134, s1 * .90, c1, maxw=860); st(ctx, l2, 540, y + 260, s2 * .95, c2, maxw=880)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = banderín de tela con puntada"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = ctx.text_extents(s)[4] + size * 1.1; h = size * 1.5; x = min(max(x, tw / 2 + 40), W - 40 - tw / 2); x0, y0 = x - tw / 2, y - h / 2; e = h * .22
    def path(o=0): ctx.new_path(); [ctx.line_to(a, b + o) for a, b in ((x0 - e, y0), (x0 + tw + e, y0), (x0 + tw + .15 * e, y0 + h / 2), (x0 + tw + e, y0 + h), (x0 - e, y0 + h), (x0 - .15 * e, y0 + h / 2))]; ctx.close_path()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); path(10); ctx.set_source_rgba(.05, .02, .10, .42); ctx.fill(); path(); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*(CREAM if fill != CREAM else MAG), 1); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.set_dash([12, 9]); ctx.set_line_width(3); ctx.set_source_rgba(*fg, .55); q = size * .16; [(ctx.move_to(x0 + 4, yy), ctx.line_to(x0 + tw - 4, yy), ctx.stroke()) for yy in (y0 + q, y0 + h - q)]; ctx.restore(); st(ctx, s, x, y + size * 0.36, size, fg, maxw=980)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición AGUAYO: franjas tejidas que entran de los dos lados, se entrelazan y siguen de largo
NB = 10; BH = H // NB
STR = []
for _i in range(NB): _s = weave(1500, BH, _i * 2); STR.append(np.ndarray((BH, 1500, 4), np.uint8, _s.get_data()).copy()[:, 10:1490, :3])
def loom(arr, t, tc):
    u = (t - (tc - .36)) / .74
    if not 0 < u < 1: return arr
    out = arr.copy(); L = 1480
    for i in range(NB):
        v = min(1, max(0, u * 1.16 - .16 * (i % 5) / 4)); v = v * v * (3 - 2 * v); v = .5 + math.copysign(abs(2 * v - 1) ** 1.35, v - .5) / 2; sg = 1 if i % 2 else -1
        x = int((W - L) / 2 + sg * (1 - 2 * v) * (W + L) / 2); a, b = max(0, x), min(W, x + L)
        if b > a:
            y = i * BH; out[y:y + BH, a:b, :3] = STR[i][:, a - x:b - x]
            for e in (a, b - 1):
                if 0 < e < W - 1: out[y:y + BH, max(0, e - 7):e + 7, :3] = (228, 246, 255)
            if y + BH < H: out[y + BH:y + BH + 9, a:b, :3] = (out[y + BH:y + BH + 9, a:b, :3] * .6).astype(np.uint8)
    return out

# ------------------------------------------------ overlays
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def over0(ctx, t):
    if t < CERO - .08:
        slab(ctx, t, -1, "6.000 MARINOS", "¿Y SIN MAR?", 104, 122, still=True); poptag(ctx, t, .12, "marinos: " + cnt(t, .15, .95, 0, 6000, -2), 540, 1330, 72, YEL)
    elif t < ARM - .08:
        slab(ctx, t, CERO - .08, "KILÓMETROS DE MAR:", "0", 82, 150)
        if t > CERO + .35: x, y, v = SC.anchor(t, "keel"); poptag(ctx, t, CERO + .35, "tierra seca", 540, 1330, 72, ORG, WHITE)
    else: slab(ctx, t, ARM - .08, "ES LA ARMADA", "DE BOLIVIA", 96, 134); poptag(ctx, t, ARM + .5, "sin costa desde hace más de un siglo", 540, 1340, 46, CREAM)
    src(ctx, "Unos 6.000 efectivos, según su comandante (Red Uno, 19/11/2026) · Recreación 3D", popk(t, .3))
def over1(ctx, t):
    a = S[1]
    if t < LAGO - .01: slab(ctx, t, a + .02, "ACABA DE CUMPLIR", cnt(t, a + .05, a + .95, 1, 200) + " AÑOS", 84, 134); s_ = "Creada el 19/11/1826 (Red Uno y La Patria, nov. 2026)"
    else:
        al = 3800 * kvl(t); slab(ctx, t, LAGO + .1, "ENTRENA EN UN LAGO", "¡A 3.800 METROS!" if t > ALT + 1.35 else "¿A QUÉ ALTURA?", 78, 112)
        x, y, v = SC.anchor(t, "gon"); poptag(ctx, t, LAGO + .2, "nivel del mar: 0 m" if al < 5 else gq.fmt(round(al, -1)) + " m", max(330, min(x, 780)) - 240 * ease(prog(t, ALT + 1.0, ALT + 1.7)), min(1330, y + 235), 60 if al < 5 else 88, YEL)
        poptag(ctx, t, ALT + 1.6, "lago Titicaca", 700, 1335, 60, TUR, WHITE); s_ = "Lago Titicaca: más de 3.800 m · También patrulla 13.000 km de ríos (Red Uno, nov. 2026)"
    src(ctx, s_, popk(t, a + .3))
def kvl(t): return ease(prog(t, LAGO + .25, ALT + 1.75))
def over2(ctx, t):
    a = S[2]
    if t < KM - .1: slab(ctx, t, a + .02, "PERO BOLIVIA", "SÍ TUVO MAR", 88, 128)
    elif t < PER - .05:
        slab(ctx, t, KM - .1, "UNOS", cnt(t, MAR + .2, KM + 1.0, 0, 400, -1) + " KM DE COSTA", 80, 118, c2=TUR)
    else: slab(ctx, t, PER - .05, "LOS PERDIÓ EN UNA GUERRA" if t < SET else "LA GUERRA CON CHILE", "CON CHILE" if t < SET else "EMPEZÓ EN 1879", 70, 112, c2=RED)
    if MAR + .9 < t < PER: x, y, v = SC.anchor(t, "coast"); poptag(ctx, t, MAR + .9, "costa boliviana", max(x - 120, 300), y + 150, 50, CREAM)
    if PER + 1.9 < t:
        x, y, v = SC.anchor(t, "titi"); poptag(ctx, t, PER + 1.9, "y el barco, al lago", min(x + 170, 760), y + 100, 52, TUR, WHITE)
        x, y, v = SC.anchor(t, "cl"); poptag(ctx, t, PER + 2.3, "CHILE", 330, min(y, 1300), 56, RED, WHITE); x, y, v = SC.anchor(t, "bo"); poptag(ctx, t, PER + 2.1, "BOLIVIA", min(x, 820), y + 90, 56, YEL)
    src(ctx, "Franja esquemática sobre las fronteras actuales; los límites de la época se discutían (TIME, BBC)", popk(t, a + .3))
def over3(ctx, t):
    a = S[3]
    if t < PUE + .85: slab(ctx, t, a + .02, "HOY USA", "PUERTOS AJENOS", 92, 118)
    elif t < SIE - .05: slab(ctx, t, PUE + .85, "PUERTO DE ARICA", "EN CHILE", 88, 128, c2=RED)
    else: n = min(7, 1 + int(max(0, t - SIE) / .13)); slab(ctx, t, SIE - .05, f"{n} DE CADA 10", "CARGA BOLIVIANA" if t > BOL - .1 else "TONELADAS", 112, 112, c1=MAG, c2=INK)
    poptag(ctx, t, BOL + .1, "73 % en 2026", 540, 1335, 70, YEL)
    src(ctx, "73 % en el primer semestre de 2026 (La Voz de Tarija, 14/12/2026)", popk(t, a + .3))
def over4(ctx, t):
    a = S[4]
    if t < PERU - .08: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", None, 100, c1=MAG, h=230)
    elif t < CIN - .08: slab(ctx, t, PERU - .08, "PERÚ LE PRESTÓ", "UNA PLAYA", 92, 138, c2=TUR)
    elif t < ABD - .08: slab(ctx, t, CIN - .08, "5 KM DE PLAYA", "HASTA " + str(int(1992 + 99 * ease(prog(t, HAS, HAS + 1.3)))) if t > HAS - .1 else "PRESTADOS", 92, 130, c2=TUR)
    else: slab(ctx, t, ABD - .08, "PERO ESTÁ...", "¡ABANDONADA!", 88, 124, c2=RED)
    poptag(ctx, t, PERU + .5, "cerca de Ilo, Perú", 540, 1335, 58, RED, WHITE, b=HAS); poptag(ctx, t, HAS + 1.35, "99 años de préstamo", 540, 1335, 60, YEL, b=ABD - .05)
    src(ctx, "Cedida en 1992 para turismo, sin soberanía (BBC Mundo; La República, 2026)", popk(t, a + .3))
def over5(ctx, t):
    a = S[5]
    if t < EMB - .05: slab(ctx, t, a + .02, "BOLIVIA Y CHILE", "VUELVEN A HABLAR", 88, 104)
    elif t < MED - .1: slab(ctx, t, EMB - .05, "BUSCAN VOLVER A TENER", "EMBAJADORES", 70, 126)
    elif t < NOR - .1: slab(ctx, t, MED - .1, "DESPUÉS DE", "48 AÑOS", 84, 124, c2=TUR)
    elif t < PCH - .12: slab(ctx, t, NOR - .1, "BOLIVIA:", "NO RENUNCIA AL MAR", 92, 92, c2=MAG)
    else: slab(ctx, t, PCH - .12, "CHILE:", "FRONTERA FIRMADA EN 1904", 92, 78, c2=MAG)
    s_ = "Sin embajadores desde 1978 · Acuerdo para normalizar: 20/11/2026 (eju.tv, Los Tiempos)"
    if NOR - .1 < t < PCH - .12: s_ = "\"Objetivo permanente e irrenunciable\": R. Paz, octubre de 2026 (Los Tiempos)"; poptag(ctx, t, NOR + .55, "reclamo: salida propia", 540, 1340, 54, YEL)
    elif t >= PCH - .12: s_ = "Tratado de 1904 y fallo de La Haya de 2018: sin obligación de negociar (CIJ)"; poptag(ctx, t, FRO + .5, "y garantiza el libre tránsito", 540, 1340, 50, YEL)
    src(ctx, s_, popk(t, a + .3))
def over6(ctx, t):
    a = S[6]; slab(ctx, t, a + .02, "¿BOLIVIA DEBERÍA TENER" if t > DEB - .1 else "¿Y VOS", "SU PROPIO MAR?" if t > DEB - .1 else "QUÉ DECÍS?", 70 if t > DEB - .1 else 92, 112)
    for x, s, c, q, f in ((290, "SÍ", YEL, DEB + .7, INK), (790, "NO", VIO, DEB + 1.0, WHITE)):
        if t > q: scaled(ctx, x, 1195, bounce(t, q) * (1 + .04 * math.sin((t - q) * 6)), lambda: tag(ctx, s, x, 1195, 112, c, f))
    if t > TE: scaled(ctx, 540, 1385, bounce(t, TE), lambda: tag(ctx, "TE LEO EN LOS COMENTARIOS", 540, 1385, 48, MAG, WHITE))

TEND = S[6] + D[6] - 1.05
BOOMS = [(CERO, 8), (PER + .6, 22), (SIE, 8), (ABD + .1, 12), (PCH + .1, 6)] + [(PUE + .45 + i * .085 + .26, 7) for i in range(10)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(7) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t)
    sf.flush()
    for j in range(1, 7): arr = loom(arr, t, S[j] - .02) if abs(t - S[j]) < .5 else arr
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    W_ = lambda t, v=.25: ("whoosh", t, v)
    P_ = lambda t, v=.22: ("pop", t, v)
    B_ = lambda t, v=.4: ("boom", t, v)
    G_ = lambda t, v=.22: ("ding", t, v)
    cut = [x for j in range(1, 7) for x in (W_(S[j] - .05, .28), P_(S[j] + .04, .16), P_(S[j] + .12, .12))]
    rk.run(frame, tl, OUT, "bolivia", "Bolivia Armada sin mar",
           cut + [B_(.06, .3)] + [P_(.15 + i * .16, .12) for i in range(12)] + [P_(.12), G_(1.0, .14), W_(CERO - .08), B_(CERO, .45), P_(CERO + .35), W_(ARM - .08), B_(ARM + .05, .3), P_(ARM + .5),
            G_(DOSC + .4), W_(LAGO - .02, .3), ("riser", ALT + .15, .16), G_(ALT + 1.75, .26), P_(ALT + 1.6), P_(LAGO + .2),
            B_(MAR + .05, .35), ("riser", KM - .6, .1), G_(KM + 1.0), P_(MAR + .9), W_(PER - .05), B_(PER + .62, .6), W_(PER + .75, .3), P_(PER + 1.9), G_(PER + 1.85, .16), P_(PER + 2.1), P_(PER + 2.3), W_(SET, .16)]
           + [B_(PUE + .45 + i * .085 + .26, .2) for i in range(10)] + [W_(PUE + .85, .2)] + [P_(SIE + i * .13, .3) for i in range(7)] + [G_(SIE + .95), W_(BOL - .1, .16), P_(BOL + .1),
            W_(PERU - .08), G_(PERU + .1, .18), P_(PERU + .5), W_(CIN - .08, .2), ("riser", HAS - .2, .10), G_(HAS + 1.3), P_(HAS + 1.35), W_(ABD - .08, .34), B_(ABD + .2, .5), W_(ABD + .4, .26),
            W_(EMB - .05, .2), P_(EMB + .5, .18), W_(MED - .1, .2), W_(MED - .35, .2), G_(MED + .65), W_(NOR - .1, .26), P_(NOR + .02, .3), P_(NOR + .55), W_(PCH - .12, .26), P_(PCH + .12, .3), B_(PCH + .2, .25), P_(FRO + .5),
            W_(DEB - .1, .18), P_(DEB + .7, .3), P_(DEB + 1.0, .3), G_(TE, .2)],
           style="afro", seed=281,
           stills=[0.0, 1.05, CERO + .7, ARM + .8, S[1], S[1] + .9, LAGO + .6, ALT + .7, ALT + 1.9, S[2] + .5, KM + .9, PER + .5, PER + 1.2, SET + 1.6, S[3] + .4, PUE + 1.4, SIE + .5, BOL + .6, S[4] + .4, PERU + .8, HAS + .9, ABD + .4, ABD + .95, S[5] + .5, EMB + .7, MED + .6, NOR + .9, PCH + 1.3, S[6] + .5, DEB + 1.4, TE + .4, TEND + 1.1])
