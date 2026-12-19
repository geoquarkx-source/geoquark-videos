"""Reel 19/12/2026 — Itaipú: la catarata que dos países se disputaban. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
JUN = (.03, .20, .15); CREAM = (1, .97, .87); ERT = (.80, .22, .12); ELE = (1, .86, .16); PNK = (1, .36, .60); AGU = (.45, .93, .95); LIM = (.66, .92, .36); WHITE = (1, 1, 1); DK = (.02, .11, .10); GREEN = (.05, .66, .42); PAP = (1, .58, .20); INK = JUN; RED = PNK; CYA = AGU; MUST = ELE

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=24, nums=NUMS, minc=3), HL, y=1580, size=56, box=LIM)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("¿Cómo", 2.41), ("¡En", 3.38)], 1: [("¡Llevaban", 3.24)], 2: [("Paraguay", 3.12), ("¿La", 4.21), ("Una", 5.10)], 3: [("Y", 3.19)], 4: [("Brasil", 3.36), ("por", 5.33), ("Paraguay", 6.0), ("y", 7.56)], 5: [("Paraguay", .92), ("Por", 4.65), ("cobra", 6.35)], 6: [("Te", .80), ("Y", 1.58)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=331, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (150, 160, 30); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("itaipu", TOTAL + 0.1, W, H, P)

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
def leaf(ctx, x, y, r, ang, c, w=.42):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(r * .25, -r * w, r * .8, -r * w, r, 0); ctx.curve_to(r * .8, r * w, r * .25, r * w, 0, 0); ctx.set_source_rgba(*c, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, .45); ctx.set_line_width(max(2, r * .018)); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, .28); ctx.set_line_width(max(2, r * .03)); ctx.move_to(r * .04, 0); ctx.line_to(r * .94, 0); ctx.stroke(); ctx.set_line_width(max(1.5, r * .014))
    for q in (.22, .40, .58, .74):
        for e in (-1, 1): ctx.move_to(r * q, 0); ctx.line_to(r * (q + .13), e * r * w * .62)
    ctx.stroke(); ctx.restore()
LC = [(.08, .45, .27), (.20, .64, .34), (.50, .80, .30), (.04, .33, .22), (.13, .55, .31)]
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=CREAM, c2=ELE, b=None, h=300, still=False, side=1):
    """cartel = compuerta: placa verde selva con hojas arriba y una cortina de agua que cae del borde de abajo"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 8) * math.cos(u * 12); op = 1 if still else eout(prog(u, .05, .40)); y = 208; x, w = 44, 992
    ctx.save(); ctx.translate(540, y); ctx.scale(1, max(.02, k)); ctx.translate(-540, -y)
    n = 31; sw = (w - 40) / n
    for i in range(n):   # cortina de agua
        L = (30 + 20 * math.sin(i * 1.7 + t * 9) + 12 * math.sin(i * 2.9 - t * 6)) * op; xx = x + 20 + i * sw; ctx.set_source_rgba(*((AGU, (.75, 1, 1), (.30, .80, .90))[i % 3]), 1); gq.rrect(ctx, xx, y + h - 30, sw + 1, 30 + max(4, L), sw / 2); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 34); ctx.set_source_rgba(*JUN, 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(9); ctx.stroke()
    for q in (0, 1):
        for i in range(4): s_ = 1 if q == 0 else -1; leaf(ctx, (x + 6) if q == 0 else (x + w - 6), y + 6, (92 + 26 * (i % 2)) * op + 1, (math.pi if q else 0) + s_ * (-1.5 + i * .46) + .06 * math.sin(t * 3 + i + q * 2), LC[i])
    if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .36, s1, c1, maxw=900)
    else: st(ctx, l1, 540, y + 104, min(s1, 92) * .80, c1, maxw=850); st(ctx, l2, 540, y + 256, min(s2, 148) * .98, c2, maxw=910)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=DK):
    """etiqueta = foco encendido"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.62; tw = min(890, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 40), W - 40 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for d, c, al, g_ in ((12, (0, .04, .04), .42, 8), (0, WHITE, 1, 8), (0, fill, 1, 0)): gq.rrect(ctx, x0 - g_, y0 - g_ + d, tw + 2 * g_, h + 2 * g_, h * .34 + g_); ctx.set_source_rgba(*c, al); ctx.fill()
    bx, by, r = x0 + size * .78, y - size * .12, size * .42; ctx.new_path(); ctx.arc(bx, by, r, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(size * .07); ctx.stroke(); gq.rrect(ctx, bx - r * .5, by + r * .85, r, r * .75, 4); ctx.fill()
    poly(ctx, [(bx + r * .2, by - r * .65), (bx - r * .42, by + r * .12), (bx - r * .02, by + r * .12), (bx - r * .2, by + r * .65), (bx + r * .42, by - r * .12), (bx + r * .04, by - r * .12)]); ctx.set_source_rgba(*PAP, 1); ctx.fill()
    st(ctx, s, x + size * .42, y + size * 0.36, size, fg, maxw=tw - size * 1.7)
def poptag(ctx, t, a, s, x, y, size, fill, fg=DK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición SELVA: hojas gigantes cierran desde los costados y se abren
def flaps(ctx, t, tc):
    u = (t - tc) / .34
    if not -1 < u < 1: return
    k = 1 - ease(abs(u)); w = 760 * k
    for q in (0, 1):
        ctx.set_source_rgba(*LC[3], 1); ctx.rectangle(0 if q == 0 else W - max(0, w - 180), 0, max(0, w - 180), H); ctx.fill()
        for i in range(30):
            r = 560 + 170 * ((i * 7) % 5) / 4; yy = (i * 11 % 15) * 140 - 10; off = -r * .86 + w * 1.06 + 60 * math.sin(i * 2.1); x = off if q == 0 else W - off
            leaf(ctx, x, yy, r * .86, (0 if q == 0 else math.pi) + .5 * math.sin(i * 1.9) * (1 - k * .4), LC[(i * 3 + q) % 5], .30)
# ---- cortes dentro de la frase: un rayo en zigzag parte la pantalla
ADV = [LLE - .055, SAL - .055, ENC - .055, BAP - .055, DUC - .055]
ZZ = [(0, 60), (.14, -90), (.14, 70), (.33, -60), (.33, 110), (.52, -80), (.52, 60), (.71, -110), (.71, 80), (.88, -70), (.88, 70), (1, -40)]
def advance(t):
    for n, tc in enumerate(ADV):
        u = (t - tc + .16) / .34
        if 0 < u < 1:
            a = SC.frame_bgra(min(t, tc - .004)); b = SC.frame_bgra(max(t, tc + .04)); e = ease(u); e = e if n % 2 == 0 else 1 - e; x0 = -260 + e * (W + 520)
            pts = [(x0 + dx + (f - .5) * -260, f * H) for f, dx in ZZ]; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array([(-900, 0)] + pts + [(-900, H)], np.int32)], 255)
            l, r_ = (b, a) if n % 2 == 0 else (a, b); out = np.ascontiguousarray(np.where(m[..., None] > 0, l, r_).astype(np.uint8)); sf = gq.surface(out); x = cairo.Context(sf); x.set_line_join(cairo.LINE_JOIN_MITER)
            for c, lw in ((PAP, 70), (ELE, 46), (WHITE, 18)):
                x.new_path(); [x.line_to(*p) for p in pts]; x.set_source_rgba(*c, 1); x.set_line_width(lw); x.stroke()
            sf.flush(); return out
    return SC.frame_bgra(t)
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))

# ------------------------------------------------ overlays
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def over0(ctx, t):
    if t < COM - .05: slab(ctx, t, -1, "2 PAÍSES SE PELEABAN", "POR ESTA CATARATA", 92, 122, still=True)
    elif t < D14 - .05: slab(ctx, t, COM - .05, "¿CÓMO", "TERMINÓ?", 92, 156)
    elif t < DES + .25: slab(ctx, t, D14 - .05, "EN SOLO", cnt(t, D14, DES, 0, 14) + " DÍAS...", 92, 160)
    else: slab(ctx, t, DES + .25, "¡DESAPARECIÓ", "BAJO EL AGUA!", 96, 146, c2=AGU)
    src(ctx, "Personajes inventados · Recreación 3D, no a escala" if t < D14 else "El lago de la represa la cubrió en octubre de 1982", popk(t, .3))
def over1(ctx, t):
    a = S[1]
    if t < ENT + .0: slab(ctx, t, a + .02, "ERAN LOS", "SALTOS DEL GUAIRÁ", 92, 124)
    elif t < LLE - .05: slab(ctx, t, ENT, "ENTRE", "PARAGUAY Y BRASIL", 92, 124)
    elif t < NIA - .1: slab(ctx, t, LLE - .05, "¡MÁS DEL", "DOBLE DE AGUA!", 92, 146, c2=AGU)
    else: slab(ctx, t, NIA - .1, "¡QUE EL", "NIÁGARA!", 92, 160, c2=AGU)
    if ENT - .1 < t < LLE - .25:
        for n, l, d, c in (("py", "Paraguay", 0, CREAM), ("br", "Brasil", .25, ELE)): x, y = at(n, t); poptag(ctx, t, ENT - .1 + d, l, x, y + 175, 46, c)
        x, y = at("ga", t)
    if t > LLE + .5: poptag(ctx, t, LLE + .5, "Niágara", at("jn", t)[0], 650, 48, CREAM); poptag(ctx, t, LLE + .8, "Guairá", at("jg", t)[0], 650, 48, PNK)
    src(ctx, "Caudal medio: “mucho más del doble” (estudio de Rashleigh, 1935; Univ. de Strathclyde)" if t > LLE - .05 else "Río Paraná · Mapa: Natural Earth", popk(t, a + .3))
def over2(ctx, t):
    a = S[2]
    if t < MAN - .05: slab(ctx, t, a + .02, "AÑO", cnt(t, a + .05, a + 1.0, 1900, 1965).replace(".", ""), 92, 176)
    elif t < PRO - .05: slab(ctx, t, MAN - .05, "BRASIL MANDÓ", "SOLDADOS", 92, 156)
    elif t < SAL - .05: slab(ctx, t, PRO - .05, "PARAGUAY", "PROTESTÓ", 92, 156)
    elif t < REP - .05: slab(ctx, t, SAL - .05, "¿LA", "SALIDA?", 92, 160)
    elif t < ITA - .05: slab(ctx, t, REP - .05, "UNA REPRESA,", "MITAD Y MITAD", 92, 140)
    else: slab(ctx, t, ITA - .05, "¡SE LLAMA", "ITAIPÚ!", 92, 170)
    poptag(ctx, t, REP + .45, "10 turbinas para cada uno", 540, 1335, 54, LIM)
    src(ctx, "Zona sin demarcar: los dos la reclamaban (La Nación de Paraguay; Band)" if t < SAL - .05 else "Acta de Foz de Yguazú, 1966 · Tratado de Itaipú, 1973", popk(t, a + .9))
def over3(ctx, t):
    a = S[3]
    if t < ENC - .05: slab(ctx, t, a + .02, "HIERRO PARA", cnt(t, T380 - .5, T380 + .7, 0, 380) + " TORRES EIFFEL", 92, 122)
    else: slab(ctx, t, ENC - .05, "ENCIENDE CASI", cnt(t, N9 - .35, N9 + .65, 0, 9) + " DE CADA 10 FOCOS", 88, 112)
    poptag(ctx, t, T380 + .95, "acá están las 380", 540, 1335, 54, CREAM, b=ENC - .25)
    src(ctx, "Hierro y acero de la represa: Turismo Itaipú" if t < ENC - .05 else "87 % del consumo de Paraguay en 2025 (RTP) · En Brasil, el 7 %", popk(t, a + .3))
def over4(ctx, t):
    a = S[4]
    if t < V31 - .05: slab(ctx, t, a + .02, "EL ACUERDO DEL PRECIO", "VENCE EL...", 84, 146)
    elif t < BAP - .05: slab(ctx, t, V31 - .05, "¡31 DE", "DICIEMBRE!", 92, 156)
    elif t < TER - .1: slab(ctx, t, BAP - .05, "BRASIL", "YA APROBÓ...", 92, 146)
    elif t < PEN - .05: slab(ctx, t, TER - .1, "BAJARLO", "UN TERCIO, POR AHORA", 92, 112, c2=PNK)
    elif t < DEC - .05: slab(ctx, t, PEN - .05, "PARAGUAY PIDE", "MANTENERLO", 92, 146)
    else: slab(ctx, t, DEC - .05, "Y DECIDIRLO", "ENTRE LOS DOS", 92, 140)
    poptag(ctx, t, TER + .2, "US$ 19,28 → 12,76", 540, 1335, 58, ELE, b=PEN - .1); poptag(ctx, t, PEN + .5, "para obras y planes sociales", 540, 1335, 52, CREAM, b=DEC - .05)
    src(ctx, "Acuerdo de 2024 (Infobae, 17/12/2026)" if t < BAP - .05 else "Tarifa provisoria de Aneel para 2027, por kW al mes (16/12/2026)" if t < PEN - .05 else "El 16/12 acordaron seguir negociando (Infobae; Revista Plus, 17/12/2026)", popk(t, a + .3))
def over5(ctx, t):
    a = S[5]
    if t < PCE - .05: slab(ctx, t, a + .02, "¿Y LO MÁS", "LOCO?", 92, 160)
    elif t < T3 - .1: slab(ctx, t, PCE - .05, "PARAGUAY LE CEDE", "A BRASIL...", 92, 146)
    elif t < DUC - .05: slab(ctx, t, T3 - .1, "¡3 DE CADA 10 PARTES", "DE SU ENERGÍA!", 88, 138, c2=PNK)
    elif t < CTV - .05: slab(ctx, t, DUC - .05, "POR UNA DUCHA", "DE 10 MINUTOS...", 92, 134, c2=AGU)
    else: slab(ctx, t, CTV - .05, "COBRA, EN DÓLARES:", "1 CENTAVO Y MEDIO", 92, 122)
    src(ctx, "Es la parte que no usa. 2025: cedió 10.671 de sus 36.440 GWh (RDN, con datos de Itaipú)" if t < DUC - .05 else "Compensación 2025: US$ 15,5 por MWh, aparte del costo · Ducha de 5,5 kW ≈ 0,9 kWh", popk(t, a + .9))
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
    if t > MAN2: scaled(ctx, 540, 1060, bounce(t, MAN2), lambda: tag(ctx, "MAÑANA, OTRO CONFLICTO", 540, 1060, 54, ELE))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿TE PARECE", "JUSTO?", 92, 166)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 92, 150)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1335, 52, AGU); follow(ctx, t)

TEND = S[6] + D[6] + .05
BOOMS = [(.02, 6), (P["flo"] + .1, 10), (P["pin"] + .25, 9), (P["dam"] + .35, 13), (P["eif"] + .35, 9), (P["cut"], 10), (P["hold"] + .15, 10), (P["coin"] + .25, 9)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN VIDEO NUEVO CADA DÍA", 540, 1330, 56, ELE))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "whoosh", "sweep_down")[j % 4], S[j] - .34, .26), E("pop", S[j] - .04, .26))] + [E(("glitch", "sparkle", "swish", "glitch", "slide")[i], x - .12, .26) for i, x in enumerate(ADV)]
    rk.run(frame, tl, OUT, "itaipu", "Itaipú, la catarata bajo el agua",
           cut + [E("impact", .03, .3), E("blip", COM, .22), E("riser_short", P["flo"], .28)] + [E("tick", D14 + i * .068, .18) for i in range(14)] + [E("boom", DES + .25, .4), E("chime", DES + .5, .2)]
           + [E("thump", P["pin"] + .2, .34), E("pop", ENT - .1, .22), E("blip", ENT + .15, .22), E("slide", P["jar"], .24), E("whoosh", P["j2"], .28), E("ding", NIA, .24), E("sparkle", NIA + .3, .22)]
           + [E("tick", S[2] + .1 + i * .08, .16) for i in range(11)] + [E("thump" if i % 2 else "click", P["sol"] + i * .15, .20) for i in range(9)] + [E("impact", P["prot"] + .1, .34), E("pop", PRO + .3, .22)]
           + [E("click" if i % 2 else "thump", P["dam"] + .12 + i * .07, .20) for i in range(10)] + [E("boom", P["dam"] + .85, .36), E("pop", P["dam"] + 1.3, .24), E("gong", ITA, .24)]
           + [E("tick" if i % 3 else "pop", P["eif"] + .2 + i * .07, .17) for i in range(17)] + [E("boom", T380 + .95, .3)] + [E("click", P["bul"] - .1, .34)] + [E("blip" if i % 2 else "ding", P["bul"] + .03 + i * .12, .16) for i in range(9)] + [E("glitch", P["bul"] + 1.1, .24)]
           + [E("swish", P["cal"] + .05, .24), E("slide", P["cal"] + .5, .24), E("impact", V31, .34), E("tape", P["cut"], .30), E("thump", P["cut"] + .3, .34), E("sweep_down", P["hold"], .26), E("impact", P["hold"] + .2, .34), E("riser_short", P["both"], .2)]
           + [E("sparkle", S[5] + .1, .2)] + [E("swish" if i % 2 else "pop", P["bat"] + i * .22, .26) for i in range(3)] + [E("thump", P["bat"] + .6 + i * .22, .24) for i in range(3)] + [E("tick", DUC + .1 + i * .15, .18) for i in range(10)]
           + [E("ding", P["coin"] + .28, .36), E("chime", P["coin"] + .56, .32), E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("swish", SEG, .22), E("click", SEG + 1.15, .4), E("sparkle", SEG + 1.22, .34), E("thump", MAN2, .26), E("chime", TEND + .25, .26)],
           style="electro", seed=331,
           stills=[0.0, 1.2, COM + .5, D14 + .4, DES + .9, S[1] - .15, S[1] + .8, ENT + .8, LLE - .05, LLE + 1.2, NIA + .4, S[2] + .5, MAN + .8, PRO + .5, SAL + .4, REP + .5, ITA + .4, T380 + .1, T380 + 1.5, ENC + .3, N9 + 1.2, S[4] + .5, V31 + .9, BAP + .6, TER + .7, PEN + .9, DEC + .6, S[5] + .5, PCE + .7, T3 + 1.2, DUC + .8, CTV + 1.4, S[6] + .4, LEO + .5, SEG + 1.5, TEND + .8])
