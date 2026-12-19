"""Reel 19/12/2026 — Campo de Hielo Sur: la frontera con un agujero. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
PLUM = (.18, .10, .31); SNOW = (.97, .95, 1); ORG = (1, .42, .12); LEM = (1, .85, .18); CYA = (.38, .90, 1); PINK = (1, .36, .58); WHITE = (1, 1, 1); DK = (.10, .05, .20); GREEN = (.10, .70, .45); INK = PLUM; CREAM = SNOW; MUST = LEM; RED = ORG

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=24, nums=NUMS, minc=3), HL, y=1580, size=56, box=CYA)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("Unos", 3.13)], 1: [("Un", 2.2), ("¡sin", 4.33)], 2: [("Ese", 1.0), ("Y", 2.49), ("¡cinco", 5.22)], 3: [("Pero", 2.97), ("Pasaron", 5.77), ("¡y", 7.42)], 4: [("Chile", 1.28), ("Argentina", 5.82)], 5: [("Según", .94), ("3", 2.01)], 6: [("Te", 1.64), ("Y", 2.70), ("¡todos", 3.84)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=311, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (150, 160, 30); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("hielo", TOTAL + 0.1, W, H, P)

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
def lumpy(ctx, x0, x1, y, amp, step, ph, down=True):
    """borde de nieve con lomitas"""
    n = int((x1 - x0) / step) + 1
    for i in range(n + 1): ctx.new_path(); ctx.arc(x0 + i * step, y + amp * .25 * math.sin(i * 2.1 + ph), amp * (.8 + .35 * math.sin(i * 1.7 + ph)), 0, 6.2832); ctx.fill()
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=SNOW, c2=LEM, b=None, h=306, still=False, side=1):
    """cartel = placa de refugio: baja como un bloque, junta nieve arriba y le cuelgan carámbanos que gotean"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 8) * math.cos(u * 12); sn = 1 if still else eout(prog(u, .12, .5)); y = 212; x, w = 44, 992
    ctx.save(); ctx.translate(540 + side * (1 - k) * 900, y + h / 2); ctx.rotate(side * (1 - k) * .10 + .005 * math.sin(t * 2.2)); ctx.translate(-540, -y - h / 2)
    gq.rrect(ctx, x + 6, y + 16, w, h, 34); ctx.set_source_rgba(.05, 0, .12, .40); ctx.fill()
    for i in range(9):   # carámbanos
        xi = x + 70 + i * 106; L = (34 + 26 * math.sin(i * 2.3) ** 2) * sn; poly(ctx, [(xi - 17, y + h - 6), (xi + 17, y + h - 6), (xi, y + h + L)]); ctx.set_source_rgba(.72, .95, 1, .95); ctx.fill()
        q = (t * .9 + i * .37) % 1; ctx.new_path(); ctx.arc(xi, y + h + L + 70 * q * q, 6 * (1 - q) + 1, 0, 6.2832); ctx.set_source_rgba(.72, .95, 1, (1 - q) * sn); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 34); ctx.set_source_rgba(*PLUM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*ORG, 1); ctx.set_line_width(10); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 1); lumpy(ctx, x + 22, x + w - 22, y + 2, 25 * sn, 43, a); ctx.set_source_rgba(.80, .76, .97, .7 * sn)
    for i in range(7): ctx.new_path(); ctx.arc(x + 60 + i * 146, y + 12, 9, 0, 6.2832); ctx.fill()
    if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .36 + 12, s1, c1, maxw=900)
    else: st(ctx, l1, 540, y + 114, s1 * .86, c1, maxw=880); st(ctx, l2, 540, y + 264, s2 * .98, c2, maxw=910)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=PLUM):
    """etiqueta = flecha de sendero con dos clavos"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = min(900, ctx.text_extents(s)[4] + size * 1.2); h = size * 1.62; e = h * .42
    x = min(max(x, tw / 2 + 40), W - 46 - e - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for dx, dy, c, al in ((5, 12, (.05, 0, .12), .42), (0, 0, WHITE, 1)): poly(ctx, [(x0 - 9 + dx, y0 - 9 + dy), (x0 + tw + 5 + dx, y0 - 9 + dy), (x0 + tw + e + 12 + dx, y + dy), (x0 + tw + 5 + dx, y0 + h + 9 + dy), (x0 - 9 + dx, y0 + h + 9 + dy)]); ctx.set_source_rgba(*c, al); ctx.fill()
    poly(ctx, [(x0, y0), (x0 + tw, y0), (x0 + tw + e, y), (x0 + tw, y0 + h), (x0, y0 + h)]); ctx.set_source_rgba(*fill, 1); ctx.fill()
    for yy in (y0 + 13, y0 + h - 13): ctx.new_path(); ctx.arc(x0 + 13, yy, 5, 0, 6.2832); ctx.set_source_rgba(*PLUM, .6); ctx.fill()
    st(ctx, s, x + 4, y + size * 0.36, size, fg, maxw=tw - size * .5)
def poptag(ctx, t, a, s, x, y, size, fill, fg=PLUM, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición AVALANCHA: la nieve cae desde arriba, tapa todo y sigue de largo
def flaps(ctx, t, tc):
    u = (t - tc) / .32
    if not -1 < u < 1: return
    hgt = H + 520; y1 = -260 + (u + 1) * hgt if u < 0 else H + 260; y0 = -260 if u < 0 else -260 + u * hgt
    ctx.set_source_rgba(.78, .72, .97, 1); lumpy(ctx, -40, W + 40, y1 + 46, 120, 150, 1.3) if u < 0 else lumpy(ctx, -40, W + 40, y0 - 46, 120, 150, 2.3)
    ctx.set_source_rgba(1, 1, 1, 1); ctx.rectangle(0, y0, W, max(0, y1 - y0)); ctx.fill(); lumpy(ctx, -60, W + 60, y1, 110, 135, .4); lumpy(ctx, -60, W + 60, y0, 110, 135, 1.9)
    for i in range(26):
        x = (i * 211) % W; yy = (y1 + 130 + (i * 97) % 330) if u < 0 else (y0 - 130 - (i * 97) % 330); ctx.new_path(); ctx.arc(x, yy, 10 + (i * 7) % 26, 0, 6.2832); ctx.set_source_rgba(*((1, 1, 1) if i % 3 else (.80, .76, .97)), 1); ctx.fill()
    r = rnd_; ctx.set_source_rgba(.84, .79, .98, 1)
    for i in range(22):
        yy = y0 + 160 + r[i] * max(0, y1 - y0 - 320)
        if y1 - y0 > 420: ctx.new_path(); ctx.arc((i * 173) % W, yy, 18 + (i * 11) % 34, 0, 6.2832); ctx.fill()
rnd_ = np.random.RandomState(5).rand(40)
# ---- cortes dentro de la frase: la línea de frontera naranja cruza la pantalla pintándose
ADV = [MIL - .055, ARG - .055]
def advance(t):
    for tc in ADV:
        u = (t - tc + .18) / .36
        if 0 < u < 1:
            a = SC.frame_bgra(min(t, tc - .04)); b = SC.frame_bgra(max(t, tc + .04)); sk = 520; x = W + sk + 200 - ease(u) * (W + 2 * sk + 400)
            m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array([(4000, 0), (int(x - sk / 2), 0), (int(x + sk / 2), H), (4000, H)], np.int32)], 255); out = np.ascontiguousarray(np.where(m[..., None] > 0, b, a).astype(np.uint8))
            sf = gq.surface(out); c = cairo.Context(sf)
            def q(w0, w1, v0, v1, col):
                f = lambda w, v: (x - sk / 2 + sk * v + w, H * v); poly(c, [f(w0, v0), f(w1, v0), f(w1, v1), f(w0, v1)]); c.set_source_rgba(*col, 1); c.fill()
            q(-105, 105, 0, 1, WHITE); q(-85, 85, 0, 1, ORG)
            for j in range(8): q(-13, 13, j / 8 + .02, j / 8 + .085, WHITE)
            sf.flush(); return out
    return SC.frame_bgra(t)
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))

# ------------------------------------------------ overlays
CH = (1, .42, .50); AR = (.45, .78, 1)
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def over0(ctx, t):
    if t < UNO - .05: slab(ctx, t, -1, "LA FRONTERA TIENE", "¡UN AGUJERO!", 100, 150, still=True)
    elif t < SLI - .05: slab(ctx, t, UNO - .05, "UNOS", cnt(t, UNO, UNO + .9, 0, 65) + " KM", 88, 168, side=-1)
    else: slab(ctx, t, SLI - .05, "65 KM", "SIN LÍNEA", 92, 150)
    for n, l, c, d in (("cl", "Chile", CH, -60), ("ar", "Argentina", AR, 60)):
        if t > .9: x, y = at(n, t); poptag(ctx, t, .9 + (n == "ar") * .25, l, x + d, max(y + 190, 620), 46, c, b=UNO - .1)
    src(ctx, "≈65 km en línea recta, del monte Fitz Roy al cerro Murallón · Recreación 3D", popk(t, .3))
def over1(ctx, t):
    a = S[1]
    if t < TRA - .05: slab(ctx, t, a + .02, "PATAGONIA:", "UN MAR DE HIELO", 88, 122)
    elif t < SIN - .05: slab(ctx, t, TRA - .05, "UN TRATADO DIBUJÓ", "UN RECTÁNGULO", 82, 122, side=-1)
    else: slab(ctx, t, SIN - .05, "AHÍ ADENTRO", "SIN LÍMITE TRAZADO", 88, 104)
    poptag(ctx, t, a + .4, "Chile", 250, 700, 46, CH, b=TRA + .1); poptag(ctx, t, a + .55, "Argentina", 760, 820, 46, AR, b=TRA + .1)
    poptag(ctx, t, REC + .45, "Chile", 190, 1300, 44, CH); poptag(ctx, t, REC + .55, "Argentina", 850, 1300, 44, AR)
    for n, l, dx, q in (("pn", "Fitz Roy", 30, SIN + .1), ("ps", "Murallón", -190, SIN + .3)):
        if t > q: x, y = at(n, t); poptag(ctx, t, q, l, x + dx, y + (120 if n == "pn" else 30), 42, WHITE)
    src(ctx, "Campo de Hielo Sur (Chile) o Hielos Continentales (Argentina) · Hielo esquemático" if t < TRA else "Acuerdo de 1998: entre 49°10' y 49°47'30\" de latitud sur", popk(t, a + .3))
def over2(ctx, t):
    a = S[2]
    if t < DUL - .05: slab(ctx, t, a + .02, "¿POR QUÉ", "IMPORTA?", 92, 150)
    elif t < ALG - .05: slab(ctx, t, DUL - .05, "ESE HIELO ES", "AGUA DULCE", 88, 144, c2=CYA, side=-1)
    elif t < CIN - .05: slab(ctx, t, ALG - .05, "ESPESOR: HASTA", cnt(t, ALG + .05, ALG + 2.1, 0, 1600, -1) + " M", 84, 168, c2=CYA)
    else: n = sum(t > q + .1 for q in P["tow"]); slab(ctx, t, CIN - .05, f"{max(1, n)} RASCACIELOS" if n > 1 else "1 RASCACIELOS", "¡APILADOS!", 104, 138, side=-1)
    poptag(ctx, t, CIN + 1.15, "300 m cada uno", 380, 1330, 56, LEM)
    src(ctx, "Hasta 1.600 m en algunos glaciares patagónicos (CONICET / UC Irvine, 2019)" if t < CIN - .05 else "1.600 m ≈ 5 torres como la Gran Torre Costanera, de Santiago (300 m)", popk(t, a + .3))
def over3(ctx, t):
    a = S[3]
    if t < PER - .05: slab(ctx, t, a + .02, "FIRMARON", "UN ACUERDO", 92, 142)
    elif t < PAS - .05: slab(ctx, t, PER - .05, "ANTES DE LA LÍNEA:", "UN MAPA JUNTOS", 84, 122, side=-1)
    elif t < SIG - .05: slab(ctx, t, PAS - .05, "PASARON", cnt(t, PAS + .1, SIG - .2, 0, 28) + " AÑOS", 92, 160)
    else: slab(ctx, t, SIG - .05, "¡Y SIGUE", "SIN LÍNEA!", 92, 150, side=-1)
    src(ctx, "Firmado el 16/12/1998 por los presidentes Frei y Menem" if t < PER - .05 else "La carta conjunta 1:50.000 es requisito para marcar el límite (Ley 25.110, Sección B)", popk(t, a + .3))
def over4(ctx, t):
    a = S[4]
    if t < CHI - .05: slab(ctx, t, a + .02, "AHORA HAY", "TENSIÓN", 92, 160)
    elif t < MIL - .06: slab(ctx, t, CHI - .05, "CHILE", "RECLAMÓ", 92, 160, side=-1)
    elif t < ARG - .06: slab(ctx, t, MIL - .05, "MILITARES ARGENTINOS", "E ITALIANOS", 80, 136); poptag(ctx, t, MIL + .6, "ejercicio de 2025", 540, 1330, 56, LEM, b=ARG - .1)
    else: slab(ctx, t, ARG - .05, "ARGENTINA INFORMÓ:", "EN SU PARQUE NACIONAL", 84, 92, side=-1)
    src(ctx, "Argentina lo ubicó en El Chaltén, Parque Nacional Los Glaciares (Emol, 10/12/2026)" if t > ARG else "Chile: “infringe el espíritu del acuerdo de 1998” (Cancillería, 9/12/2026)", popk(t, a + .3))
def over5(ctx, t):
    a = S[5]
    if t < TRE - .05: slab(ctx, t, a + .02, "¿Y LO MÁS", "LOCO?", 92, 168)
    elif t < ENT - .05: slab(ctx, t, TRE - .05, "3 DE CADA 4 TURISTAS", "EN ESA ZONA...", 104, 132, c1=LEM, c2=SNOW, side=-1)
    else: slab(ctx, t, ENT - .05, "ENTRAN POR PASOS", "NO HABILITADOS", 88, 118)
    if t > ENT + .15:
        for i in (1, 2, 3):
            x, y = at(f"t{i}", t); q = bounce(t, ENT + .15 * i)
            if t > ENT + .15 * i and 40 < x < 1040: scaled(ctx, x, y - 20, q, lambda: (ctx.new_path(), ctx.arc(x, y - 20, 34, 0, 6.2832), ctx.set_source_rgba(*PINK, 1), ctx.fill_preserve(), ctx.set_source_rgba(1, 1, 1, 1), ctx.set_line_width(7), ctx.stroke(), ctx.move_to(x - 13, y - 33), ctx.line_to(x + 13, y - 7), ctx.move_to(x + 13, y - 33), ctx.line_to(x - 13, y - 7), ctx.stroke()))
    src(ctx, "Dato de Conaf (Chile) sobre quienes entran desde Argentina por esa zona (BioBio, 9/12/2026)", popk(t, a + .9))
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
    if t > TOD: scaled(ctx, 540, 1040, bounce(t, TOD), lambda: tag(ctx, "1 CONFLICTO NUEVO POR DÍA", 540, 1040, 62, LEM))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿DÓNDE PONDRÍAS", "LA LÍNEA?", 92, 160)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 92, 146, side=-1)
    poptag(ctx, t, TE, "TE LEO EN LOS COMENTARIOS", 540, 1335, 52, CYA); follow(ctx, t)

TEND = S[6] + D[6] + .05
BOOMS = [(.02, 7), (SLI - .1, 10)] + [(q + .2, 7 + 2 * i) for i, q in enumerate(P["tow"])] + [(P["chi"] + .2, 12), (P["arg"] + .2, 10), (P["rect"] + .25, 10)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN VIDEO NUEVO CADA DÍA", 540, 1330, 64, LEM))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "whoosh", "sweep_down")[j % 4], S[j] - .32, .26), E("thump", S[j] - .04, .32))] + [E("tape", ADV[0] - .15, .26), E("swish", ADV[1] - .15, .26)]
    rk.run(frame, tl, OUT, "hielo", "La frontera con un agujero",
           cut + [E("impact", .03, .3), E("glitch", .5, .16), E("pop", .9, .22), E("pop", 1.15, .22)] + [E("click", P["dash"] + i * .16, .24) for i in range(5)] + [E("tick", UNO + i * .09, .18) for i in range(9)] + [E("sweep_down", SLI - .15, .34), E("boom", SLI + .45, .4)]
           + [E("sparkle", S[1] + .4, .22), E("whoosh", TRA - .5, .2), E("impact", P["rect"] + .24, .38), E("pop", SIN + .05, .26), E("pop", SIN + .25, .26), E("blip", SIN + .5, .24)]
           + [E("click", DUL + .02, .3), E("slide", DUL + .15, .24)] + [E("tick", ALG + .1 + i * .17, .17) for i in range(12)] + [E("thump" if i % 2 else "impact", q + .18, .26 + .04 * i) for i, q in enumerate(P["tow"])] + [E("chime", CIN + 1.2, .24)]
           + [E("tape", S[3] + .3, .2), E("tape", S[3] + .85, .2), E("ding", S[3] + 1.6, .2), E("slide", PER + .3, .3), E("thump", PER + .75, .26)] + [E("tick", P["cal"][0] + i * .1, .2) for i in range(14)] + [E("gong", SIG, .24), E("blip", SIG + .1, .2)]
           + [E("riser_short", S[4] + .2, .18), E("impact", P["chi"] + .2, .42), E("pop", MIL + .6, .2), E("boom", P["arg"] + .2, .34)] + [E("click" if i % 2 else "tick", MIL + .4 + i * .36, .14) for i in range(8)]
           + [E("sparkle", SEG3 + .1, .2), E("pop", TRE + .05, .24), E("click", P["walk"][0] + 1.7, .24), E("glitch", ENT + .05, .24)] + [E("blip" if i % 2 else "pop", ENT + .15 * i, .24) for i in (1, 2, 3)]
           + [E("chime", S[6] + .3, .24), E("pop", TE, .24), E("swish", SEG, .22), E("click", SEG + 1.15, .4), E("sparkle", SEG + 1.22, .34), E("thump", TOD, .26), E("chime", TEND + .25, .26)],
           style="trap", seed=311,
           stills=[0.0, 1.4, UNO - .2, UNO + 1, SLI + .5, S[1] - .18, S[1] + .9, TRA + .1, REC + .6, SIN + .7, S[2] + .6, DUL + .9, ALG + 1.2, CIN + .4, CIN + 1.4, S[3] + 1, PER + .9, PAS + .8, SIG + .6, S[4] + .6, CHI + .6, MIL - .03, MIL + 1.2, ARG - .4, ARG + 1, S[5] + .6, TRE + .7, TRE + 1.7, ENT + .6, ENT + 1.4, S[6] + .7, TE + .5, SEG + .7, TOD + .7, TEND + .8, 0.5])
