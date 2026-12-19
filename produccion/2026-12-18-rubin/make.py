"""Reel 18/12/2026 — Observatorio Vera Rubin: la cámara digital más grande del mundo. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (.16, .05, .12); CREAM = (1, .965, .90); RED = (.90, .13, .22); AMB = (1, .70, .12); MINT = (.56, .94, .88); TEAL = (.04, .47, .47); FILM = (.09, .03, .06); WHITE = (1, 1, 1); DK = (.10, .02, .06)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=21, nums=NUMS), HL, y=1585, size=64, box=AMB)
def warp_caps(anch):
    """corrige el tiempo de los subtítulos: {frase: [(primera palabra de la oración, segundo real en el wav)]}"""
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("Existe.", 3.12), ("¡Y", 3.85)], 1: [("encontrar", .76), ("antes", 2.2)], 2: [("el", 1.37), ("Y", 3.15), ("¡harían", 5.0)], 3: [("Compara,", 2.03), ("¡Hasta", 4.35)], 4: [("Uno", 3.41), ("¡y", 5.2)], 5: [("Más", .82), ("apareció", 1.95), ("un", 3.0)], 6: [("¿querrías", 2.05), ("Te", 3.09)]})
for k in range(len(caps.items) - 1):   # que el último subtítulo de una frase no se encime con el primero de la siguiente
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=291, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (70, 40, 110); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("rubin", TOTAL + 0.1, W, H, P)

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

def perfs(ctx, x0, x1, y, off, w=30, h=26, gap=56, col=CREAM):
    ctx.set_source_rgba(*col, 1); x = x0 - (off % gap)
    while x < x1: gq.rrect(ctx, x, y, w, h, 7); ctx.fill(); x += gap
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=INK, c2=RED, b=None, h=346, still=False, side=1):
    """cartel = cuadro de película fotográfica que entra corriendo de costado y frena (las perforaciones pasan)"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 11); dx = side * (1 - k) * 1150; y = 165
    ctx.save(); ctx.translate(dx, 0)
    ctx.set_source_rgba(.05, .0, .03, .45); ctx.rectangle(-1300, y + 16, 3700, h); ctx.fill()
    ctx.set_source_rgba(*FILM, 1); ctx.rectangle(-1300, y, 3700, h); ctx.fill()
    for yy in (y + 12, y + h - 38): perfs(ctx, -1300, 2400, yy, 0)
    gq.rrect(ctx, 46, y + 50, 988, h - 100, 18); ctx.set_source_rgba(*CREAM, 1); ctx.fill()
    for x in (-988, 1080): gq.rrect(ctx, x, y + 50, 988, h - 100, 18); ctx.set_source_rgba(*(RED if x < 0 else AMB), 1); ctx.fill()
    if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .36, s1, c1, maxw=900)
    else: st(ctx, l1, 540, y + 128, s1 * .86, c1, maxw=910); st(ctx, l2, 540, y + 258, s2 * .98, c2, maxw=930)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = tapa de rollo de fotos: borde negro grueso y lengüeta con perforaciones"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = ctx.text_extents(s)[4] + size * 1.0; h = size * 1.55; e = size * .62
    x = min(max(x, tw / 2 + e + 34), W - 34 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 - e - 8, y0 + 4, tw + e + 16, h + 14, 20); ctx.set_source_rgba(.05, 0, .03, .45); ctx.fill()
    gq.rrect(ctx, x0 - e - 8, y0 - 8, tw + e + 16, h + 16, 20); ctx.set_source_rgba(*FILM, 1); ctx.fill()
    n = 3; q = h / (n * 1.7); [(gq.rrect(ctx, x0 - e + 2, y0 + (j + .5) * h / n - q / 2, e - 12, q, 5), ctx.set_source_rgba(*CREAM, 1), ctx.fill()) for j in range(n)]
    gq.rrect(ctx, x0, y0, tw, h, 14); ctx.set_source_rgba(*fill, 1); ctx.fill(); st(ctx, s, x, y + size * 0.36, size, fg, maxw=980)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición DIAFRAGMA: ocho láminas de cámara que se cierran girando y se abren
def iris(ctx, t, tc):
    u = (t - tc) / .27
    if not -1 < u < 1: return
    r = 1230 * (max(0, abs(u) - .10) / .90) ** 1.25; rot = u * .9; cx, cy, L = W / 2, H / 2, 2600
    for i in range(8):
        a = rot + i * math.pi / 4; n = (math.cos(a), math.sin(a)); q = (-n[1], n[0]); p = (cx + n[0] * r, cy + n[1] * r)
        ctx.new_path(); m0 = -r * math.tan(math.pi / 8) - 2
        for s_, d_ in ((m0, 0), (L, 0), (L, L), (m0, L)): ctx.line_to(p[0] + q[0] * s_ + n[0] * d_, p[1] + q[1] * s_ + n[1] * d_)
        ctx.close_path(); sh = .10 + .05 * (i % 2) + .03 * math.sin(a); ctx.set_source_rgba(sh * 1.5, sh * .55, sh * .95, 1); ctx.fill_preserve(); ctx.set_source_rgba(*(AMB if i % 2 else RED), 1); ctx.set_line_width(7); ctx.stroke()
    
# ---- cortes dentro de la frase: la película AVANZA un cuadro (sube la toma vieja, entra la nueva)
ADV = [CHI - .105, FOT - .055, COM - .155, MIL - .155, UNO - .105]
def advance(t):
    for tc in ADV:
        u = (t - tc + .15) / .30
        if 0 < u < 1:
            a = SC.frame_bgra(min(t, tc - .04)); b = SC.frame_bgra(max(t, tc + .04)); k = ease(u); g = 110; o = int(k * (H + g)); out = np.empty_like(a); out[:] = (15, 8, 23, 255)
            if o < H: out[:H - o] = a[o:]
            y = H + g - o
            if y < H: out[y:] = b[:H - y]
            sf = gq.surface(out); c = cairo.Context(sf); perfs(c, 0, W, H - o + 34, 0, 46, 42, 90); sf.flush(); return out
    return SC.frame_bgra(t)

# ------------------------------------------------ overlays
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def over0(ctx, t):
    if t < CHI - .1:
        slab(ctx, t, -1, "VE ESTA PELOTA", "¡A 24 KM!", 100, 150, still=True)
        poptag(ctx, t, 1.0, "distancia: " + cnt(t, .9, KM + 1.0, 0, 24) + " km", 540, 1335, 72, AMB)
    else:
        slab(ctx, t, CHI - .1, "Y ESTÁ", "EN CHILE", 92, 146, side=-1); poptag(ctx, t, CHI + .5, "Observatorio Vera Rubin", 540, 1335, 58, MINT)
    src(ctx, "Podría distinguir una pelota de golf a 15 millas (SLAC) · Recreación 3D, no a escala", popk(t, .3))
def over1(ctx, t):
    a = S[1]
    if t < ANT - .05: slab(ctx, t, a + .02, "SU TRABAJO:", "CAZAR ASTEROIDES", 88, 104)
    else: slab(ctx, t, ANT - .05, "ANTES DE QUE ELLOS", "NOS ENCUENTREN", 76, 112, side=-1)
    n = sum(t > q for q in P["scan"]); 
    for q, x, y in zip(P["scan"], (330, 800, 420), (0, 0, 0)): pass
    if n: poptag(ctx, t, P["scan"][n - 1], ("¡te vi!", "¡a vos también!", "¡y a vos!")[n - 1], 540, 1335, 66, (AMB, MINT, RED)[n - 1], WHITE if n == 3 else INK)
    src(ctx, "También estudia galaxias, supernovas y materia oscura (Universidad de Washington, 2026)", popk(t, a + .3))
def over2(ctx, t):
    a = S[2]
    if t < DOB - .05: slab(ctx, t, a + .02, "LA CÁMARA PESA", "3 TONELADAS", 88, 124)
    elif t < FOT - .05: slab(ctx, t, DOB - .05, "EL DOBLE QUE", "UN AUTO CHICO", 88, 116, side=-1); poptag(ctx, t, P["cars"][0] + .35, "1 auto... no alcanza", 540, 1335, 62, CREAM, b=P["cars"][1] + .32); poptag(ctx, t, P["cars"][1] + .33, "¡2 autos, equilibrio!", 540, 1335, 64, AMB)
    elif t < TEL - .05: slab(ctx, t, FOT - .05, "UNA SOLA FOTO", "¿EN CUÁNTAS TELES?", 92, 96)
    else: slab(ctx, t, TEL - .05, "UNA FOTO =", "400 TELEVISORES", 92, 108, side=-1)
    if t > FOT: n = 1 if t < P["tv"][0] else round(1 + 399 * prog(t, *P["tv"]) ** 1.6); poptag(ctx, t, FOT + .1, f"{n} tele" + ("s" if n > 1 else ""), 540, 1335, 84 if t > P["tv"][1] else 74, MINT)
    src(ctx, "≈3.000 kg y 3.200 megapíxeles (SLAC, Observatorio Rubin)" if t < FOT else "400 pantallas Ultra HD (NOIRLab) · La imagen del cielo es un dibujo", popk(t, a + .3))
def over3(ctx, t):
    a = S[3]
    if t < COM - .15: slab(ctx, t, a + .02, "SACA UNA FOTO", "CADA 40 SEGUNDOS", 88, 100); s_ = "Una imagen cada 40 s, unas 1.000 por noche, durante 10 años (Univ. de Washington)"
    elif t < MIL - .15:
        slab(ctx, t, COM - .15, "¿ALGO SE MOVIÓ?" if t < AVI - .05 else "¿ALGO SE MOVIÓ?", "COMPARA..." if t < AVI - .05 else "¡AVISA!", 92, 130, side=-1); poptag(ctx, t, MOV + .5, "¡este punto no estaba ahí!", 540, 1345, 52, MINT); s_ = "Esquema: un asteroide cambia de lugar entre una foto y la otra"
    else: slab(ctx, t, MIL - .15, "AVISOS POR NOCHE: HASTA", cnt(t, MIL, MIL + 1.2, 0, 7_000_000, -4), 66, 146); s_ = "Hasta 7 millones de alertas por noche (Universidad de Washington, 30/6/2026)"
    src(ctx, s_, popk(t, a + .3))
def over4(ctx, t):
    a = S[4]
    if t < UNO - .1: slab(ctx, t, a + .02, "ASTEROIDES NUEVOS:", "CASI " + cnt(t, P["belt"][0], P["belt"][1], 0, 50000, -2), 80, 128); poptag(ctx, t, AST, "cada punto, un asteroide", 540, 1335, 58, AMB); s_ = "Casi 50.000 descubiertos al 8/12/2026 (SLAC / NOIRLab) · Posiciones ilustrativas"
    else:
        if t < VUE - .05: slab(ctx, t, UNO - .1, "UNO MIDE", "7 CANCHAS", 92, 140, side=-1)
        else: slab(ctx, t, VUE - .05, "Y DA UNA VUELTA", "CADA 2 MINUTOS", 88, 110)
        poptag(ctx, t, CAN + .75, "710 metros", 540, 1190, 66, AMB, b=VUE - .05); poptag(ctx, t, VUE + .3, "giro acelerado para verlo", 540, 1190, 50, MINT); s_ = "2025 MN45: ≈710 m y una vuelta cada 1,88 minutos (Stanford, enero de 2026)"
    src(ctx, s_, popk(t, a + .3))
def over5(ctx, t):
    a = S[5]
    if t < PLU - .05: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", None, 106, c1=RED, h=270)
    elif t < APA - .05: slab(ctx, t, PLU - .05, "MÁS LEJOS QUE", "PLUTÓN", 88, 140, side=-1)
    elif t < POS - .05: slab(ctx, t, APA - .05, "APARECIÓ", "ESTO", 92, 146)
    else: slab(ctx, t, POS - .05, "POSIBLE", "PLANETA ENANO", 92, 116, side=-1)
    poptag(ctx, t, POS + .25, "entre 600 y 1.500 km", 540, 1335, 60, AMB)
    if t > POS + .6:
        x, y, v = SC.anchor(t, "plu"); poptag(ctx, t, POS + .6, "Plutón", x, max(y - 60, 600), 46, CREAM)
        x, y, v = SC.anchor(t, "cand"); poptag(ctx, t, POS + .75, "2026 ED138", x, max(y - 60, 600), 46, MINT)
    src(ctx, "Candidato, falta confirmar · A 46 veces la distancia Tierra–Sol (Astronomy, oct. 2026)" if t > APA else "Plutón: a unas 40 veces la distancia Tierra–Sol, en promedio", popk(t, a + .3))
def over6(ctx, t):
    a = S[6]
    if t < QUE - .1: slab(ctx, t, a + .02, "SI UNO VIENE", "PARA ACÁ...", 92, 130)
    else: slab(ctx, t, QUE - .1, "¿QUERRÍAS", "SABERLO?", 92, 142, side=-1)
    for x, s, c, q, f in ((290, "SÍ", AMB, QUE + .45, INK), (790, "NO", RED, QUE + .75, WHITE)):
        if t > q: scaled(ctx, x, 690, bounce(t, q) * (1 + .04 * math.sin((t - q) * 6)), lambda: tag(ctx, s, x, 690, 112, c, f))
    if t > TE: scaled(ctx, 540, 868, bounce(t, TE), lambda: tag(ctx, "TE LEO EN LOS COMENTARIOS", 540, 868, 46, MINT))
    src(ctx, "De los 33 cercanos a la Tierra informados en abril, ninguno es un peligro (Univ. de Washington)", popk(t, a + .3))

TEND = S[6] + D[6] - 1.05
BOOMS = [(P["cars"][0] + .32, 12), (P["cars"][1] + .32, 16), (P["burst"][0] + .1, 12), (CHI + .05, 8), (P["dwarf"], 8)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = advance(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(7) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t)
    for j in range(1, 7): iris(ctx, t, S[j] - .04)
    sf.flush()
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
    cut = [x for j in range(1, 7) for x in (W_(S[j] - .2, .28), P_(S[j] - .06, .26), P_(S[j] + .06, .2))] + [x for q in ADV for x in (W_(q - .12, .26), P_(q + .1, .2))]
    rk.run(frame, tl, OUT, "rubin", "Observatorio Vera Rubin",
           cut + [B_(.04, .3), G_(.12, .16), W_(.85, .34), ("riser", KM - .2, .13), P_(1.0), G_(KM + 1.0, .24), B_(CHI + .05, .4), P_(CHI + .15), P_(CHI + .5)]
           + [x for q in P["scan"] for x in (P_(q, .3), G_(q + .04, .16))] + [W_(ANT - .05, .2),
            W_(DOB - .05, .2), B_(P["cars"][0] + .32, .5), B_(P["cars"][1] + .32, .6), G_(P["cars"][1] + .9, .18), ("riser", P["tv"][0] + .2, .16), W_(TEL - .05, .2), G_(P["tv"][1], .3)]
           + [P_(P["tv"][0] + i * .12, .12) for i in range(18)] + [P_(P["snap"][0] + .3 + i * .33, .28) for i in range(5)]
           + [P_(MOV, .2), G_(MOV + .5, .32), G_(MOV + .68, .22), W_(AVI - .05, .16), B_(P["burst"][0] + .1, .4), ("riser", MIL, .14), G_(MIL + 1.2, .28)] + [P_(MIL + .1 + i * .11, .12) for i in range(15)]
           + [("riser", P["belt"][0] + .2, .12), G_(P["belt"][1], .28), P_(AST), W_(UNO + .2, .18)] + [P_(P["fields"] + .1 + i * .10, .24) for i in range(7)] + [P_(CAN + .75), W_(VUE - .05, .26), W_(VUE + .5, .22), W_(VUE + 1.1, .22), P_(VUE + .3),
            W_(PLU - .05, .2), W_(APA - .1, .28), B_(P["dwarf"], .45), G_(P["dwarf"] + .1, .26), W_(POS - .05, .2), P_(POS + .25), P_(POS + .6), P_(POS + .75),
            W_(P["meteor"], .34), W_(QUE - .1, .18), P_(QUE + .45, .3), P_(QUE + .75, .3), G_(TE, .2)],
           style="electro", seed=291,
           stills=[0.0, 1.2, KM + .8, CHI - .1, CHI + .8, S[1] - .1, S[1] + .5, ANT + .7, S[2] + .7, DOB + .45, DOB + 1.4, FOT + .5, TEL - .3, TEL + 1.5, S[3] + .5, S[3] + 1.5, COM + .6, AVI + .5, MIL + .5, MIL + 1.6, S[4] + .5, AST + .9, UNO + .3, CAN + 1.0, VUE + 1.2, S[5] + .4, PLU + .6, APA + .5, POS + 1.2, S[6] + .6, VIE + .5, QUE + .9, TE + .4, TEND + 1.1])
