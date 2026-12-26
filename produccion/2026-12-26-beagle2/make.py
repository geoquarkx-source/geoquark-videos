"""Reel 26/12/2026 — Beagle 1978, PARTE 2: cómo se frenó la guerra (mediación papal, Acta de Montevideo, consulta de 1984, 12 millas y el Senado 23–22). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "urna y menta": verde azulado profundo, menta, papel de boleta, naranja urna, celeste AR, rojo CL
TEAL = (.04, .25, .28); MINT = (.37, .88, .69); MINT2 = (.12, .62, .43); PAP = (1, .99, .95); ORNG = (1, .54, .16); INK = (.08, .1, .12)
CEL = (.55, .8, .97); CRED = (.85, .2, .25); WHITE = (1, 1, 1); DK = (.02, .1, .11); GOLD = (.98, .8, .3)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=MINT)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=561, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (70, 60, 10); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("beagle2", TOTAL + 0.1, W, H, P)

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
def check(ctx, x, y, s, col, lw=None, k=1.0):
    """tilde ✓ que se dibuja (k = progreso)"""
    p = [(x - s * .5, y), (x - s * .15, y + s * .38), (x + s * .55, y - s * .5)]
    ctx.move_to(*p[0])
    if k < .4: q = k / .4; ctx.line_to(p[0][0] + (p[1][0] - p[0][0]) * q, p[0][1] + (p[1][1] - p[0][1]) * q)
    else: q = (k - .4) / .6; ctx.line_to(*p[1]); ctx.line_to(p[1][0] + (p[2][0] - p[1][0]) * q, p[1][1] + (p[2][1] - p[1][1]) * q)
    ctx.set_source_rgba(*col, 1); ctx.set_line_width(lw or s * .2); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=MINT2):
    """cartel = BOLETA de la consulta: papel con borde troquelado a la izquierda, franja menta, casillero con tilde; cae desde arriba y se asienta"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 232, 980, 280
    k = 1 if still else eout(min(1, u / .3)); dy = (1 - k) * -360; rot = (1 - k) * -.08 + .006 * math.sin(t * 1.3)
    ctx.save(); ctx.translate(540, y + h / 2 + dy); ctx.rotate(rot); ctx.translate(-540, -(y + h / 2))
    gq.rrect(ctx, x + 12, y + 16, w, h, 10); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 10); ctx.set_source_rgba(*PAP, 1); ctx.fill()
    ctx.rectangle(x, y, w, 46); ctx.set_source_rgba(*MINT2, 1); ctx.fill()
    st(ctx, "CONSULTA · BEAGLE", x + 70, y + 34, 28, PAP, font=gq.FONT2, anchor="l", maxw=420)
    st(ctx, "PARTE 2", x + w - 30, y + 34, 28, GOLD, font=gq.FONT2, anchor="r", maxw=300)
    for i in range(14): ctx.arc(x + 26, y + 66 + i * 15, 4, 0, 6.3); ctx.set_source_rgba(*TEAL, .35); ctx.fill()
    ctx.move_to(x + 46, y + 52); ctx.line_to(x + 46, y + h - 10); ctx.set_dash([8, 8]); ctx.set_source_rgba(*TEAL, .4); ctx.set_line_width(3); ctx.stroke(); ctx.set_dash([])
    bx, by = x + 110, y + 212; ctx.rectangle(bx - 40, by - 40, 80, 80); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke()
    check(ctx, bx + 4, by, 70, MINT2, 14, min(1, max(0, (u - .25) / .35)) if not still else 1)
    gq.rrect(ctx, x, y, w, h, 10); ctx.set_source_rgba(*TEAL, 1); ctx.set_line_width(6); ctx.stroke()
    st(ctx, l1, 610, y + 110 + s1 * .36 * .95, s1 * .95, INK, maxw=780)
    st(ctx, l2, 615, y + 212 + s2 * .36 * .9, s2 * .9, c2, maxw=750)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con casillero tildado a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.4); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, by, r = x0 + size * .85, y, size * .36; ctx.rectangle(bx - r, by - r, 2 * r, 2 * r); ctx.set_source_rgba(*WHITE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke()
    check(ctx, bx + 2, by, r * 1.7, MINT2 if fill != MINT2 else ORNG, max(3, r * .35))
    st(ctx, s, x + size * .35, y + size * 0.38, size, fg, maxw=tw - size * 2.0)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, PAP, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "BEAGLE 1978 · PARTE 2"; ctx.select_font_face(gq.FONT); ctx.set_font_size(36); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*ORNG, .97); ctx.fill_preserve(); ctx.set_source_rgba(*PAP, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 173, 36, INK); ctx.restore()
# ---- transición CORTINA DE BOLETAS: una franja diagonal teal/menta baja con boletas en el borde, tapa y destapa
def ballot(ctx, x, y, s, a, al=1):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.rectangle(-s * .4, -s * .52, s * .8, s * 1.04); ctx.set_source_rgba(*PAP, al); ctx.fill_preserve(); ctx.set_source_rgba(*INK, al); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-s * .25, -s * .05, s * .3, s * .3); ctx.set_line_width(4); ctx.stroke(); check(ctx, -s * .08, s * .1, s * .32, MINT2, 6); ctx.restore()
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .36
    if not -1 < u < 1: return
    sl = 500; lead = -sl + (H + 2 * sl) * eout((u + 1) / 2) if u < 0 else None
    yA = (H + sl) * ease((u + 1)) - sl if u < 0 else -sl + (H + 2 * sl) * ease(u)
    top, bot = (-sl, yA) if u < 0 else (yA, H + sl)
    ctx.save(); ctx.new_path(); ctx.move_to(0, top); ctx.line_to(W, top - sl * .5); ctx.line_to(W, bot - sl * .5); ctx.line_to(0, bot); ctx.close_path()
    ctx.set_source_rgba(*(TEAL if n % 2 else MINT2), 1); ctx.fill(); ctx.restore()
    edge = yA
    for i in range(9):
        bx = 60 + i * 120; by = edge - sl * .5 * bx / W + (20 if i % 2 else -20); ballot(ctx, bx, by, 110, .3 * math.sin(i * 1.7 + t * 4))
# ---- corte dentro de la frase: TILDES que estallan desde el centro
ADV = [ARGW - .1, ISL - .2, SAM - .2, FUE - .2, PAZ - .2, O82 - .2, PED - .2, DOC - .2, SOLO - .2, V23 - .2, GAN - .2]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for k in range(9):
            a = k * .698 + tc; r = 140 + 720 * eout(u); x, y = 540 + math.cos(a) * r, 960 + math.sin(a) * r * 1.3
            ctx.save(); ctx.translate(x, y); ctx.rotate(u * 2 + k); ctx.push_group(); check(ctx, 0, 0, 60 + 20 * (k % 3), (MINT, ORNG, PAP)[k % 3], 14); ctx.pop_group_to_source(); ctx.paint_with_alpha((1 - u) * .9); ctx.restore()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[7] + D[7] + .05

def over0(ctx, t):
    slab(ctx, t, -1, "EL 82 % DE LOS ARGENTINOS VOTÓ:", "¡ESTAS 3 ISLAS SON DE CHILE!", 54, 98, still=True, c2=CRED)
    if t > ARGW - .05 and t < TRES - .1: x, y = at("hA", t); poptag(ctx, t, ARGW - .05, "ARGENTINA, 1984", x, cy_(y - 40), 42, CEL)
    if t > ISL: x, y = at("isA", t); poptag(ctx, t, ISL, "PICTON · LENNOX · NUEVA", 540, cy_(y + 140), 42, GOLD)
    if t > CHI - .05: x, y = at("pA", t); poptag(ctx, t, CHI - .05, "CHILE", x + 150, cy_(y - 30), 44, PAP)
    poptag(ctx, t, .9, "ARGENTINA VS. CHILE · CANAL BEAGLE", 540, 610, 38, ORNG, b=ISL - .1)
    src(ctx, "Consulta popular del 25/11/1984 · Los Andes, 1/12/2024", popk(t, .9))
def over1(ctx, t):
    a = S[1]
    slab(ctx, t, a + .02, "AYER, EN LA PARTE 1:", "¡A HORAS DE LA GUERRA!", 60, 112, c2=CRED)
    if t > S78: x, y = at("sARb", t); poptag(ctx, t, S78, "ARGENTINA", x - 40, cy_(y - 40), 42, CEL)
    if t > S78 + .4: x, y = at("sCLb", t); poptag(ctx, t, S78 + .4, "CHILE", x + 40, cy_(y - 40), 42, PAP)
    poptag(ctx, t, a + .5, "DICIEMBRE DE 1978", 540, 1330, 42, GOLD)
def over2(ctx, t):
    a = S[2]
    if t < PAPA - .1: slab(ctx, t, a + .02, "¿QUIÉN", "LA FRENÓ?", 66, 140, c2=CRED)
    elif t < SAM - .2: slab(ctx, t, PAPA - .1, "EL PAPA", "MANDÓ UN ENVIADO", 62, 112)
    else: slab(ctx, t, SAM - .2, "EL ENVIADO:", "CARDENAL SAMORÉ", 62, 108)
    if FRE < t < ENV + .3: x, y = at("dvC", t); poptag(ctx, t, FRE + .2, "MENSAJE DEL VATICANO", x, cy_(y + 110), 40, GOLD)
    if t > ENV + .4: x, y = at("twA", t); poptag(ctx, t, ENV + .4, "BUENOS AIRES", x, cy_(y - 50), 40, CEL)
    if t > IBA: x, y = at("twC", t); poptag(ctx, t, IBA, "SANTIAGO", x, cy_(y - 50), 40, PAP)
    if t > IBA + .3: x, y = at("plC", t); poptag(ctx, t, IBA + .3, "VA Y VIENE", x, cy_(y + 120), 40, ORNG)
    src(ctx, "Mediación de Juan Pablo II desde el 22/12/1978 (Wikipedia)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < FUE - .25: slab(ctx, t, a + .02, "ENERO DE 1979, MONTEVIDEO:", "LOS DOS FIRMARON", 56, 110)
    elif t < PAZ - .25: slab(ctx, t, FUE - .25, "COMPROMISO:", "NADA DE FUERZA", 62, 124)
    else: slab(ctx, t, PAZ - .25, "PERO LA PAZ", "TARDÓ 6 AÑOS", 62, 130, c2=ORNG)
    if t > FIR and t < FUE: x, y = at("docD", t); poptag(ctx, t, FIR + .1, "ACTA DE MONTEVIDEO", x, cy_(y + 160), 42, GOLD)
    poptag(ctx, t, SEIS + .5, "1978 → 1984", 540, 1330, 46, MINT)
    src(ctx, "Acta de Montevideo, enero de 1979 (Wikisource)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < O82 - .25: slab(ctx, t, a + .02, "1984, YA EN DEMOCRACIA:", "CONSULTA POPULAR", 58, 110)
    else: slab(ctx, t, O82 - .25, "RESULTADO:", "¡82 % SÍ!", 62, 150)
    poptag(ctx, t, DEM, "GOBIERNO DE ALFONSÍN · NO VINCULANTE", 540, 1330, 38, GOLD, b=O82 + .3)
    poptag(ctx, t, O82 + .4, "VOTÓ EL 70 % DEL PADRÓN", 540, 1330, 42, MINT)
    src(ctx, "Consulta del 25/11/1984: SÍ 82,6 % · NO 17,4 %", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < PED - .25: slab(ctx, t, a + .02, "¿EL GIRO? CHILE SE QUEDÓ", "CON LAS ISLAS", 56, 124)
    elif t < DOC - .3: slab(ctx, t, PED - .25, "PERO PEDÍA", "200 MILLAS DE MAR", 62, 108, c2=CRED)
    else: slab(ctx, t, DOC - .3, "Y LE QUEDARON", "SOLO 12 MILLAS", 62, 118, c2=CRED)
    if t < PED: x, y = at("isF", t); poptag(ctx, t, QUE, "PICTON · LENNOX · NUEVA → CHILE", 540, cy_(y - 130), 38, GOLD)
    if DOS + .4 < t < DOC - .3: x, y = at("z200", t); poptag(ctx, t, DOS + .4, "200 MILLAS (RECLAMO)", 540, cy_(y), 40, PAP)
    if t > DOC: x, y = at("z12", t); poptag(ctx, t, DOC, "12 MILLAS · CHILE", x + 120, cy_(y - 60), 40, PAP)
    if t > DOC + .4: x, y = at("mAR", t); poptag(ctx, t, DOC + .4, "EL RESTO: MAR ARGENTINO", 540, cy_(y - 200), 40, CEL)
    src(ctx, "Tratado de Paz y Amistad, 29/11/1984 · Los Andes, 1/12/2024", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < V23 - .25: slab(ctx, t, a + .02, "SENADO ARGENTINO, 1985:", "POR UN SOLO VOTO", 58, 112, c2=CRED)
    else: slab(ctx, t, V23 - .25, "APROBADO:", "23 A 22", 62, 150)
    if t > V23: x, y = at("seatL", t); poptag(ctx, t, V23, "23 SÍ", x, cy_(y - 70), 46, MINT)
    if t > V22: x, y = at("seatR", t); poptag(ctx, t, V22, "22 NO", x, cy_(y - 70), 46, (1, .55, .55))
    poptag(ctx, t, V22 + .4, "+ 1 ABSTENCIÓN", 540, 1330, 40, PAP)
    src(ctx, "Votación del Senado, marzo de 1985 (Los Andes; Wikipedia)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(MINT2 if on else ORNG), 1); ctx.fill_preserve(); ctx.set_source_rgba(*PAP, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, PAP if on else INK, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(12):
            a_ = i * .524; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: ballot(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 70 * q + 1, i + t * 3, q)
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*PAP, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*TEAL, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1110, bounce(t, TOD), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1110, 40, GOLD))
def over7(ctx, t):
    a = S[7]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿QUIÉN GANÓ MÁS:", "CHILE O ARGENTINA?", 58, 108, c2=ORNG)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    if t < SEG: 
        x, y = at("panL", t); poptag(ctx, t, GAN, "ISLAS → CHILE", x, cy_(y + 90), 40, PAP)
        x, y = at("panR", t); poptag(ctx, t, GAN + .3, "MAR → ARGENTINA", x, cy_(y + 90), 40, CEL)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, GOLD, b=SEG - .05); follow(ctx, t)

BOOMS = [(FUE + .2, 10), (SI, 8), (V22 + .05, 9)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 44, GOLD))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("tape", "swish", "slide", "tape", "swish", "slide", "tape")[j - 1], S[j] - .36, .24), E("click", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "beagle2", "Beagle 1978 parte 2",
           cut + [E("pop", .2, .2), E("thump", VOT, .26), E("tick", ARGW, .18), E("sparkle", ISL, .22), E("pop", CHI, .24)]
           + [E("blip", S78, .2), E("tick", HOR, .2), E("thump", GUE, .24)]
           + [E("chime", FRE + .2, .22), E("sparkle", SAM, .2), E("swish", ENV + .3, .18), E("swish", ENV + 2.7, .18), E("swish", ENV + 5.1, .18)]
           + [E("tape", FIR, .2), E("click", FIR + .4, .2), E("impact", FUE + .15, .34), E("tick", PAZ + .1, .16)] + [E("tick", PAZ + k * .2, .14) for k in range(1, 6)] + [E("chime", SEIS + .9, .22)]
           + [E("blip", M84, .2), E("pop", CONS, .2), E("riser_short", O82 - .6, .2), E("boom", SI, .3), E("sparkle", SI + .1, .26)]
           + [E("glitch", GIR, .2), E("slide", DOS - .1, .24), E("sweep_down", DOC - .3, .26), E("thump", DOC + .2, .22)]
           + [E("blip", SEN, .2), E("tick", SOLO, .2), E("pop", V23, .24), E("impact", V22 + .05, .3)]
           + [E("pop", GAN, .22), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="lofi", seed=561,
           stills=[0.0, 1.0, 2.6, 4.0, S[1] + .5, S78 + .8, S[2] + .4, PAPA + .4, ENV + 1.0, SAM + .5, IBA + .6, S[3] + .5, FIR + .4, FUE + .4, PAZ + .3, SEIS + .5, S[4] + .5, DEM + .4, O82 + .8, SI + .3, S[5] + .4, QUE + .3, DOS + .8, DOC + .3, DOC + .7, S[6] + .5, SOLO + .3, V23 + .3, V22 + .6, S[7] + .5, LEO + .4, SEG + .5, SEG + 1.3, TEND + .2, TEND + .9])
