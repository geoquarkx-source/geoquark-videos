"""Reel 19/12/2026 — Quitasueño: la roca de 1 m² entre Colombia y Nicaragua. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
COB = (.07, .20, .62); SAND = (1, .96, .85); COR = (1, .29, .24); YEL = (1, .84, .13); MINT = (.45, .97, .78); CEL = (.35, .80, 1); WHITE = (1, 1, 1); DK = (.04, .07, .22); GREEN = (.05, .66, .42); INK = COB; CREAM = SAND; MUST = YEL; RED = COR; CYA = MINT

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=24, nums=NUMS, minc=3), HL, y=1580, size=56, box=MINT)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("Y", 1.89)], 1: [("Es", 1.27), ("¡pero", 2.29)], 2: [("Esta", .99), ("Dice", 4.20), ("Nicaragua", 6.37)], 3: [("¿Y", 3.69), ("Unos", 4.52), ("para", 6.54), ("¡casi", 7.45)], 4: [("Su", 3.25), ("Nicaragua", 7.51), ("los", 8.84)], 5: [("Con", .80), ("Si", 3.50), ("¿sigue", 4.53)], 6: [("Te", 1.59), ("Y", 2.67), ("¡todos", 3.79)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=321, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (150, 160, 30); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("quitasueno", TOTAL + 0.1, W, H, P)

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
STR = [COR, SAND]
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=SAND, c2=YEL, b=None, h=306, still=False, side=1):
    """cartel = ventana de casa isleña: tabla azul cobalto con toldo a rayas que se abre y flamea"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 8) * math.cos(u * 12); op = 1 if still else eout(prog(u, .08, .42)); y = 212; x, w = 44, 992
    ctx.save(); ctx.translate(540, y); ctx.scale(1, max(.02, k)); ctx.rotate(.004 * math.sin(t * 2.2)); ctx.translate(-540, -y)
    gq.rrect(ctx, x + 6, y + 16, w, h, 26); ctx.set_source_rgba(0, .02, .12, .42); ctx.fill(); gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*COB, 1); ctx.fill_preserve(); ctx.set_source_rgba(*SAND, 1); ctx.set_line_width(10); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, .06)
    for i in range(1, 5): ctx.rectangle(x + 8, y + i * h / 5, w - 16, 4); ctx.fill()
    if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .36 + 12, s1, c1, maxw=900)
    else: st(ctx, l1, 540, y + 132, s1 * .84, c1, maxw=880); st(ctx, l2, 540, y + 272, s2 * .98, c2, maxw=910)
    n = 14; sw = (w + 44) / n; x0 = x - 22; top = y - 70
    for i in range(n):   # toldo
        L = 64 * op + 7 * math.sin(t * 5 + i * .9) * op; c = STR[i % 2]; ctx.new_path(); ctx.move_to(x0 + i * sw + 10, top); ctx.line_to(x0 + (i + 1) * sw + (-10 if i == n - 1 else 0), top); ctx.line_to(x0 + (i + 1) * sw, top + L); ctx.arc(x0 + (i + .5) * sw, top + L, sw / 2, 0, math.pi); ctx.close_path(); ctx.set_source_rgba(*c, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, .30); ctx.set_line_width(3); ctx.stroke()
    gq.rrect(ctx, x0 - 4, top - 14, w + 52, 24, 12); ctx.set_source_rgba(*YEL, 1); ctx.fill(); ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=DK):
    """etiqueta = pececito"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = min(880, ctx.text_extents(s)[4] + size * 1.75); h = size * 1.62; e = h * .55
    x = min(max(x, tw / 2 + 40 + e), W - 40 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for d, c, al, g_ in ((12, (0, .02, .12), .42, 8), (0, WHITE, 1, 8), (0, fill, 1, 0)):
        gq.rrect(ctx, x0 - g_, y0 - g_ + d, tw + 2 * g_, h + 2 * g_, h / 2 + g_); ctx.set_source_rgba(*c, al); ctx.fill(); poly(ctx, [(x0 + h * .30, y + d), (x0 - e - g_ * .7, y0 + 4 - g_ * .8 + d), (x0 - e * .55 - g_ * .5, y + d), (x0 - e - g_ * .7, y0 + h - 4 + g_ * .8 + d)]); ctx.fill()
    ctx.new_path(); ctx.arc(x0 + tw - h * .30, y - h * .14, h * .16, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(3); ctx.stroke(); ctx.arc(x0 + tw - h * .27, y - h * .14, h * .08, 0, 6.2832); ctx.fill(); st(ctx, s, x - size * .24, y + size * 0.36, size, fg, maxw=tw - size * 1.1)
def poptag(ctx, t, a, s, x, y, size, fill, fg=DK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición CARDUMEN: peces gigantes cruzan y tapan la pantalla
FC = [COR, YEL, MINT, SAND, CEL, (1, .55, .70)]; rnd_ = np.random.RandomState(8).rand(120)
def fish(ctx, x, y, r, c, w=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(.10 * math.sin(w)); ctx.set_source_rgba(*c, 1); poly(ctx, [(-r * .8, 0), (-r * 1.75, -r * .75 + r * .2 * math.sin(w * 2)), (-r * 1.4, 0), (-r * 1.75, r * .75 + r * .2 * math.sin(w * 2))]); ctx.fill()
    ctx.save(); ctx.scale(1.25, .82); ctx.new_path(); ctx.arc(0, 0, r, 0, 6.2832); ctx.restore(); ctx.fill_preserve(); ctx.set_source_rgba(*DK, .25); ctx.set_line_width(5); ctx.stroke(); ctx.set_source_rgba(1, 1, 1, .35); ctx.set_line_width(r * .10)
    for q in (-.35, .05): ctx.new_path(); ctx.arc(r * q - r * .3, 0, r * .55, -.8, .8); ctx.stroke()
    ctx.new_path(); ctx.arc(r * .72, -r * .20, r * .17, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); ctx.new_path(); ctx.arc(r * .76, -r * .20, r * .09, 0, 6.2832); ctx.set_source_rgba(*DK, 1); ctx.fill(); ctx.restore()
def flaps(ctx, t, tc):
    u = (t - tc) / .34
    if not -1 < u < 1: return
    hw = W + 900; x1 = -450 + (u + 1) * hw if u < 0 else W + 450; x0 = -450 if u < 0 else -450 + u * hw
    ctx.set_source_rgba(*COB, 1); ctx.rectangle(x0, 0, max(0, x1 - x0), H); ctx.fill()
    for i in range(46):
        y = rnd_[i] * H; x = x0 + rnd_[i + 46] * (x1 - x0)
        if x1 - x0 > 300: fish(ctx, x, y, 60 + 70 * rnd_[i + 60], FC[i % 6], t * 20 + i)
    for e in (x0, x1):
        for i in range(13): fish(ctx, e + 90 * math.sin(i * 2.3), i * 165 - 20, 165, FC[(i * 5 + 1) % 6], t * 20 + i)
# ---- cortes dentro de la frase: el círculo de 12 millas se abre desde el centro
ADV = [SET - .055, CON - .055]
def advance(t):
    for tc in ADV:
        u = (t - tc + .16) / .34
        if 0 < u < 1:
            a = SC.frame_bgra(min(t, tc - .004)); b = SC.frame_bgra(max(t, tc + .04)); R = int(1250 * ease(u)); c = (540, 900)
            m = np.zeros((H, W), np.uint8); cv2.circle(m, c, R, 255, -1); out = np.ascontiguousarray(np.where(m[..., None] > 0, b, a).astype(np.uint8))
            sf = gq.surface(out); x = cairo.Context(sf)
            for d, col, lw in ((0, WHITE, 64), (0, YEL, 40)): x.new_path(); x.arc(c[0], c[1], R + d, 0, 6.2832); x.set_source_rgba(*col, 1); x.set_line_width(lw); x.stroke()
            sf.flush(); return out
    return SC.frame_bgra(t)
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))

# ------------------------------------------------ overlays
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def over0(ctx, t):
    if t < DA - .05: slab(ctx, t, -1, "UNA ROCA DE", "1 METRO CUADRADO", 104, 130, still=True)
    elif t < BOG - .05: slab(ctx, t, DA - .05, "LE DA A COLOMBIA", cnt(t, DA + .1, BOG - .1, 0, 1550, -1) + " KM² DE MAR", 88, 124)
    else: slab(ctx, t, BOG - .05, "¡CASI DEL TAMAÑO", "DE BOGOTÁ!", 92, 150)
    poptag(ctx, t, DA + .35, "12 millas para cada lado", 540, 1335, 54, MINT, b=S[1] - .35)
    src(ctx, "Corte Internacional de Justicia, 2012 · Personajes inventados · Recreación 3D" if t < DA else "Círculo de 12 millas náuticas (22,2 km) ≈ 1.550 km² · Bogotá D.C. ≈ 1.600 km²", popk(t, .3))
def over1(ctx, t):
    a = S[1]
    if t < COL - .05: slab(ctx, t, a + .02, "SE LLAMA", "QUITASUEÑO", 88, 146)
    elif t < ROD - .05: slab(ctx, t, COL - .05, "Y ES", "COLOMBIANA...", 88, 140)
    else: slab(ctx, t, ROD - .05, "¡LA RODEA EL MAR", "DE NICARAGUA!", 92, 142, c2=CEL)
    if ROD + .75 < t < S[2] - .3:
        x, y = at("qs", t); poptag(ctx, t, ROD + .75, "Quitasueño", x - 30, y - 105, 44, YEL); x, y = at("sa", t); poptag(ctx, t, ROD + .95, "San Andrés", x + 60, y + 100, 44, YEL); x, y = at("ni", t); poptag(ctx, t, ROD + 1.1, "Nicaragua", x, 960, 42, CEL)
    src(ctx, "Zona de Nicaragua según el fallo de 2012 (económica exclusiva). Mapa esquemático", popk(t, ROD))
def over2(ctx, t):
    a = S[2]
    if t < EST - .05: slab(ctx, t, a + .02, "¿POR QUÉ", "IMPORTA?", 92, 150)
    elif t < ROM - .05: slab(ctx, t, EST - .05, "ESTA SEMANA,", "COLOMBIA...", 88, 144)
    elif t < DDH - .05: slab(ctx, t, ROM - .05, "ROMPIÓ RELACIONES", "CON NICARAGUA", 88, 130, c2=YEL)
    elif t < NIC - .05: slab(ctx, t, DDH - .05, "COLOMBIA DICE: ES POR LOS", "DERECHOS HUMANOS", 84, 116)
    else: slab(ctx, t, NIC - .05, "NICARAGUA DICE: ES PARA", "ESQUIVAR A LA CORTE", 84, 112, c2=CEL)
    poptag(ctx, t, ROM + .45, "14 de diciembre de 2026", 540, 1335, 52, SAND, b=DDH - .1)
    src(ctx, "También rompió con Cuba el mismo día (El Colombiano, 14/12/2026)" if t < DDH - .05 else "“Va contra los tiranos”, dijo el presidente De la Espriella (El Colombiano)" if t < NIC - .05 else "“La intención de eludir obligaciones jurídicas”, dijo Nicaragua (Forbes C.A., 15/12)", popk(t, a + .9))
def over3(ctx, t):
    a = S[3]
    if t < ISL - .05: slab(ctx, t, a + .02, "2012:", "LA CORTE DE LA HAYA", 110, 108)
    elif t < YMA - .05: slab(ctx, t, ISL - .05, "LAS ISLAS,", "PARA COLOMBIA", 92, 136)
    elif t < SET - .05: slab(ctx, t, YMA - .05, "¿Y EL", "MAR?", 92, 150, c2=CEL)
    elif t < PAN - .1: slab(ctx, t, SET - .05, "PARA NICARAGUA, UNOS", cnt(t, SET + .1, SET + 1.5, 0, 75000, -2) + " KM²", 84, 150, c2=CEL)
    else: slab(ctx, t, PAN - .1, "¡CASI UN", "PANAMÁ ENTERO!", 92, 138, c2=YEL)
    poptag(ctx, t, SET + .5, "zona económica", 540, 1335, 50, CEL, b=PAN - .3); poptag(ctx, t, PAN + .8, "misma escala", 540, 1335, 54, SAND)
    src(ctx, "Soberanía y frontera marítima: fallo del 19/11/2012 (CIJ)" if t < SET - .05 else "≈75.000 km² (EFE) · Panamá: ≈75.300 km² · Zona esquemática", popk(t, a + .3))
def over4(ctx, t):
    a = S[4]
    if t < PTS - .1: slab(ctx, t, a + .02, "AHORA, COLOMBIA", "MARCÓ...", 92, 134)
    elif t < PRE - .05: slab(ctx, t, PTS - .1, "PUNTOS EN EL MAPA", cnt(t, PTS, PTS + 1.2, 0, 174), 84, 150)
    elif t < CON - .05: slab(ctx, t, PRE - .05, "SU PRESIDENTE ASEGURA:", "+" + cnt(t, V22 - .4, V22 + .9, 0, 22000, -2) + " KM²" if t > V22 - .4 else "“RECUPERADOS”", 84, 150 if t > V22 - .4 else 124)
    elif t < FAL - .05: slab(ctx, t, CON - .05, "NICARAGUA", "CONTESTA:", 92, 146, c2=CEL)
    else: slab(ctx, t, FAL - .05, "¡LOS FALLOS", "SE CUMPLEN!", 92, 146, c2=CEL)
    poptag(ctx, t, PTS + .9, "líneas de base", 540, 1335, 54, MINT, b=PRE - .1); poptag(ctx, t, V22 + 1.0, "no aclaró de quién eran", 540, 1335, 52, SAND, b=CON - .25)
    src(ctx, "Decreto 1852 del 1/12/2026: dice que no es una delimitación entre países" if t < PRE else "Dicho por De la Espriella el 14/12/2026 (EFE)" if t < CON - .05 else "Comunicado de Nicaragua, 15/12/2026, sobre los fallos de 2012 y 2022", popk(t, a + .3))
def over5(ctx, t):
    a = S[5]
    if t < ALT - .05: slab(ctx, t, a + .02, "¿Y LO MÁS", "LOCO?", 92, 150)
    elif t < SUB - .05: slab(ctx, t, ALT - .05, "CON MAREA ALTA ASOMA", "ALREDEDOR DE 1 M", 84, 122)
    elif t < VAL - .05: slab(ctx, t, SUB - .05, "SI EL MAR", "SUBE...", 92, 160, c2=CEL)
    else: slab(ctx, t, VAL - .05, "¿SIGUE", "VALIENDO?", 92, 156)
    if ROC - .2 < t < S[6] - .3:
        for n, l, d in (("m0", "0 m", 0), ("m1", "1 m", .2)): x, y = at(n, t); poptag(ctx, t, ROC - .2 + d, l, x + 30, y, 40, WHITE)
    src(ctx, "Entre 0,7 y 1,2 m con marea alta, según el modelo de mareas (fallo de la CIJ, 2012)", popk(t, a + .9))
def follow(ctx, t):
    """botón Seguir grande con dedo que lo toca"""
    u = t - SEG
    if u <= 0: return
    tap = SEG + 1.15; on = t > tap; cy = 800; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GREEN if on else RED), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CREAM, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(MUST if i % 2 else CREAM), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(.23, .14, .19, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*CYA, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1040, bounce(t, TOD), lambda: tag(ctx, "1 CONFLICTO NUEVO POR DÍA", 540, 1060, 62, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿DE QUIÉN DEBERÍA", "SER ESE MAR?", 92, 140)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 92, 146, side=-1)
    poptag(ctx, t, TE, "TE LEO EN LOS COMENTARIOS", 540, 1335, 52, CYA); follow(ctx, t)

TEND = S[6] + D[6] + .05
BOOMS = [(.02, 6), (P["snap"], 12), (P["hit"], 15), (P["pan"] + .95, 12), (P["f1"], 12), (P["f2"], 12)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = advance(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t)
    for j in range(1, NS): flaps(ctx, t, S[j] - .04)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN VIDEO NUEVO CADA DÍA", 540, 1330, 64, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "whoosh", "sweep_down")[j % 4], S[j] - .34, .26), E("pop", S[j] - .04, .28))] + [E("sparkle", ADV[0] - .15, .26), E("swish", ADV[1] - .15, .26)]
    rk.run(frame, tl, OUT, "quitasueno", "La roca de Quitasueño",
           cut + [E("impact", .03, .3), E("chime", P["ring"], .3), E("sweep_down", P["ring"] + .1, .24)] + [E("pop" if i % 2 else "blip", P["city"] + .08 + i * .13, .18) for i in range(8)]
           + [E("whoosh", S[1] + .25, .22), E("ding", COL, .22), E("boom", ROD + .1, .34), E("pop", ROD + .75, .2), E("blip", ROD + .95, .2)]
           + [E("click", EST + .2 + i * .22, .14) for i in range(4)] + [E("glitch", P["snap"] - .02, .34), E("impact", P["snap"], .34), E("thump", P["snap"] + .55, .26), E("tape", P["sco"], .26), E("thump", P["sco"] + .25, .24), E("slide", P["sni"], .26), E("thump", P["sni"] + .25, .24)]
           + [E("boom", P["hit"], .5), E("impact", P["hit"] + .01, .4)] + [E("swish" if i % 2 else "pop", P["isl"] + .16 * i, .22) for i in range(3)] + [E("blip", P["qm"], .26)]
           + [E("tick", SET + .15 + i * .11, .17) for i in range(12)] + [E("riser_short", P["pan"], .22), E("thump", P["pan"] + .93, .44), E("chime", PAN + .85, .22)]
           + [E("click" if i % 3 else "pop", P["pins"] + .2 + i * .09, .15) for i in range(17)] + [E("ding", PTS + .9, .22), E("tape", PRE, .2)] + [E("tick", V22 - .35 + i * .1, .17) for i in range(12)] + [E("gong", V22 + .95, .2)]
           + [E("impact", P["f1"], .42), E("boom", P["f2"], .40), E("pop", P["land"], .26)] + [E("sparkle", S[5] + .1, .2), E("blip", ROC - .2, .24), E("pop", ROC, .24), E("riser_short", SUB, .2), E("slide", SUB + .4, .22), E("glitch", P["q5"], .24)]
           + [E("chime", S[6] + .2, .24), E("pop", TE, .24), E("swish", SEG, .22), E("click", SEG + 1.15, .4), E("sparkle", SEG + 1.22, .34), E("thump", TOD, .26), E("chime", TEND + .25, .26)],
           style="afro", seed=321,
           stills=[0.0, 1.2, DA + .5, BOG + 1, S[1] - .15, S[1] + .8, COL + .5, ROD + 1.3, S[2] + .6, EST + .8, ROM + .8, DDH + 1.3, NIC + 1.6, S[3] + .8, HIT + .05, ISL + .6, YMA + .5, SET - .02, SET + 1.6, PAN + .5, PAN + 1.3, S[4] + .7, PTS + 1.2, PRE + .8, V22 + 1.5, CON + .6, FAL + .7, S[5] + .5, ROC + .6, SUB + .8, VAL + .5, S[6] + .7, TE + .6, SEG + .7, TOD + .7, TEND + .8])
