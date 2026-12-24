"""Reel 24/12/2026 — Danstar PARTE 2: el barco que frenó una cumbre de energía Argentina–Chile. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "gasoducto y escarcha": azul petróleo, naranja llama de gas, acero, crema, amarillo seguridad; celeste Argentina y rojo Chile solo como código de país
NAV = (.09, .24, .32); ORG = (1, .54, .12); STE = (.66, .71, .76); CRE = (1, .97, .92); YEL = (.98, .8, .2); RED = (.84, .17, .12); SKY = (.45, .67, .87); INK = (.07, .09, .12)
WHITE = (1, 1, 1); DK = (.04, .1, .14); OCR = ORG; LAV = ORG; FOR = (.2, .6, .35)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=ORG)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {0: [("frenó", 3.14)], 1: [("sin", 4.66)], 2: [("Chile", 1.53)], 3: [("Y", 3.3)], 4: [("Chile:", 4.72), ("por", 5.33)], 5: [("el", 2.17), ("La", 6.64), ("zarpa", 8.45)], 6: [("Te", 1.73), ("Y", 3.64), ("¡cuando", 4.81)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=471, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("danstar2", TOTAL + 0.1, W, H, P)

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
def slab(ctx, t, a, l1, l2, s1=66, s2=124, b=None, still=False, c2=INK):
    """cartel = PLACA DE VÁLVULA: chapa de acero con 4 bulones y franja de peligro amarilla/negra arriba; entra girando como una válvula"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 12); y = 230; x, w, h = 50, 980, 280
    ctx.save(); ctx.translate(540, y + h / 2); ctx.rotate((1 - k) * -.9 + .01 * math.sin(t * 1.4)); s = .4 + .6 * min(1, k) if not still else 1; ctx.scale(s, s); ctx.translate(-540, -y - h / 2)
    gq.rrect(ctx, x + 12, y + 14, w, h, 26); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, .93, .95, .97, 1); g.add_color_stop_rgba(1, .78, .82, .86, 1)
    gq.rrect(ctx, x, y, w, h, 26); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*NAV, 1); ctx.set_line_width(7); ctx.stroke()
    ctx.save(); gq.rrect(ctx, x, y, w, 46, 26); ctx.clip(); ctx.rectangle(x, y, w, 46); ctx.set_source_rgba(*YEL, 1); ctx.fill()
    for i in range(-2, 30): ctx.move_to(x + i * 44, y + 46); ctx.line_to(x + i * 44 + 30, y); ctx.line_to(x + i * 44 + 52, y); ctx.line_to(x + i * 44 + 22, y + 46); ctx.close_path(); ctx.set_source_rgba(*INK, 1); ctx.fill()
    ctx.restore(); ctx.move_to(x, y + 46); ctx.line_to(x + w, y + 46); ctx.set_source_rgba(*NAV, 1); ctx.set_line_width(5); ctx.stroke()
    for bx, by in ((x + 30, y + 75), (x + w - 30, y + 75), (x + 30, y + h - 28), (x + w - 30, y + h - 28)):
        ctx.arc(bx, by, 13, 0, 6.3); ctx.set_source_rgba(*STE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*NAV, 1); ctx.set_line_width(3); ctx.stroke(); ctx.move_to(bx - 8, by); ctx.line_to(bx + 8, by); ctx.stroke()
    st(ctx, l1, 540, y + 98 + s1 * .36 * .78, s1 * .78, NAV, maxw=860)
    st(ctx, l2, 540, y + 205 + s2 * .36 * .78, s2 * .78, c2, maxw=880)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = MEDIDOR: píldora con un manómetro chico a la izquierda (aguja que tiembla)"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for dx, dy, c in ((5, 8, (0, 0, 0, .4)), (0, 0, (*fill, 1))): gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, h / 2); ctx.set_source_rgba(*c); ctx.fill()
    r = size * .4; cx0 = x0 + size * .5 + r * .3; ctx.arc(cx0 + r * .5, y, r, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(3); ctx.stroke()
    an = -2.2 + 1.6 + .25 * math.sin(len(s) * 3.0 + x); ctx.move_to(cx0 + r * .5, y); ctx.line_to(cx0 + r * .5 + math.cos(an) * r * .8, y + math.sin(an) * r * .8); ctx.set_source_rgba(*RED, 1); ctx.set_line_width(3); ctx.stroke()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, s, x + size * .4, y + size * 0.38, size, fg, maxw=tw - size * 1.7)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "EL CASO DANSTAR · PARTE 2"; ctx.select_font_face(gq.FONT); ctx.set_font_size(34); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*NAV, .94); ctx.fill_preserve(); ctx.set_source_rgba(*ORG, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 172, 34, CRE); ctx.restore()
# ---- transición CAÑOS: caños gigantes con bridas cruzan en diagonal y tapan el corte
PIPES = [(i, (STE, ORG, NAV, YEL)[i % 4]) for i in range(9)]
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .42
    if not -1 < u < 1: return
    for i, col in PIPES:
        cy = -200 + i * 290; cx = 540 + (u * 2600 if (n + i) % 2 else -u * 2600)
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(-.42)
        gq.rrect(ctx, -1400, -125, 2800, 250, 40); ctx.set_source_rgba(*col, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(9); ctx.stroke()
        ctx.rectangle(-1400, -95, 2800, 34); ctx.set_source_rgba(1, 1, 1, .28); ctx.fill()
        for fx in (-900, -300, 300, 900): gq.rrect(ctx, fx - 34, -150, 68, 300, 14); ctx.set_source_rgba(*STE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
        ctx.restore()
# ---- corte dentro de la frase: ANILLO DE PRESIÓN (onda naranja)
ADV = [FRE, PER - .1, VAC - .1, SUSP - .1, CHL - .1, EMB - .1, EMP - .1]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .45
        if not 0 < u < 1: continue
        r = 120 + 900 * eout(u); ctx.new_path(); ctx.arc(540, 960, r, 0, 6.3); ctx.set_source_rgba(*ORG, .55 * (1 - u)); ctx.set_line_width(26 * (1 - u) + 2); ctx.stroke()
        ctx.new_path(); ctx.arc(540, 960, r * .86, 0, 6.3); ctx.set_source_rgba(*YEL, .4 * (1 - u)); ctx.set_line_width(8); ctx.set_dash([20, 14]); ctx.stroke(); ctx.set_dash([])
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
TEND = S[6] + D[6] + .05
def cy_(y): return min(max(y, 640), 1330)


#OVERLAYS
def over0(ctx, t):
    if t < FRE - .1: slab(ctx, t, -1, "ARGENTINA vs. CHILE:", "¿POR UN BARCO VIEJO?", 60, 112, still=True, c2=RED)
    else: slab(ctx, t, FRE - .1, "CUMBRE DE ENERGÍA:", "¡SUSPENDIDA!", 60, 140, c2=RED)
    if N50 < t < FRE - .1: x, y = at("ship", t); poptag(ctx, t, N50, "DANSTAR · 1976 · 72 M", x, cy_(y + 60), 46, YEL)
    src(ctx, "Cumbre del 18/12 suspendida (La Tercera, vía MercoPress 21/12/2026)", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < PER - .1: slab(ctx, t, a + .02, "EL CASO DANSTAR:", "PUNTA ARENAS → MALVINAS", 60, 96, c2=NAV)
    else: slab(ctx, t, PER - .1, "ARGENTINA LE EXIGE", "PERMISO", 62, 150, c2=RED)
    poptag(ctx, t, a + .4, "PARTE 1: 17/12", 540, 1330, 44, SKY, b=PA)
    src(ctx, "Argentina: Decreto 256/2010 · Chile: navegación libre (Emol, 15/12/2026)", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < VAC - .2: slab(ctx, t, a + .02, "18 DE DICIEMBRE:", "CUMBRE DE ENERGÍA", 62, 110, c2=NAV)
    else: slab(ctx, t, VAC - .2, "VACA MUERTA →", "PUERTOS CHILENOS", 62, 112, c2=ORG)
    if t > P["flow"] + .6: poptag(ctx, t, P["flow"] + .6, "YA HAY UN GASODUCTO DE 463 KM (1997)", 540, 1330, 40, CRE)
    src(ctx, "La convocó el Ministerio de Energía de Chile (MercoPress; Escenario Mundial, 21/12/2026)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < SUSP - .2: slab(ctx, t, a + .02, "ARGENTINA:", "NO VA", 62, 160, c2=NAV)
    else: slab(ctx, t, SUSP - .2, "CHILE:", "¡CUMBRE SUSPENDIDA!", 62, 112, c2=RED)
    if BAR < t < SUSP - .2: x, y = at("hA", t); poptag(ctx, t, BAR, "«POR EL VIAJE DEL BARCO»", 540, 1330, 42, YEL)
    src(ctx, "La delegación argentina no viajó por la cercanía del viaje del Danstar (La Tercera)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < CHL - .2: slab(ctx, t, a + .02, "ARGENTINA: DESDE 2010", f"+{cnt(t, a + .4, MIL + .5, 0, 1500)} BARCOS", 56, 128, c2=NAV)
    else: slab(ctx, t, CHL - .2, "CHILE: EL ESTRECHO", "NO PIDE PERMISO", 58, 116, c2=RED)
    if MIL + .5 < t < CHL - .2: poptag(ctx, t, MIL + .5, "PIDIERON PERMISO", 540, 1330, 46, CRE)
    if t > EST: x, y = at("shD", t); poptag(ctx, t, EST, "LIBRE NAVEGACIÓN", x, cy_(y - 60), 44, YEL)
    src(ctx, "Canciller Quirno (Radio Mitre, 8/12) · canciller Pérez Mackenna (Emol, 15/12/2026)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < EMB - .2: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150, c2=RED)
    elif t < EMP - .2: slab(ctx, t, EMB - .2, "EMBARGO JUDICIAL:", f"~US$ {cnt(t, EMB - .1, USD + .9, 0, 145000)}", 60, 132, c2=RED)
    else: slab(ctx, t, EMP - .2, "LA EMPRESA:", "¡ZARPA EN ENERO!", 62, 128, c2=NAV)
    if t > USD + 1.1 and t < EMP - .2: poptag(ctx, t, USD + 1.1, "2.º JUZGADO CIVIL DE RANCAGUA", 540, 1330, 40, CRE)
    if t > EMP + .5: poptag(ctx, t, EMP + .5, "«NO NOS FRENA»", 540, 1330, 46, YEL)
    src(ctx, "Agenda Malvinas vía Urgente24, 21/12/2026 · Easter Island Logistics: zarpe 1.ª semana de enero", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(FOR if on else ORG), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CRE if on else INK, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); hx_, hy_ = 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62
            ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(i); ctx.rectangle(-14 * q, -18 * q, 28 * q + .1, 36 * q + .1); ctx.set_source_rgba(*(ORG, SKY, YEL)[i % 3], q); ctx.fill(); ctx.restore()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*NAV, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > CUA: scaled(ctx, 540, 1110, bounce(t, CUA), lambda: tag(ctx, "CUANDO ZARPE, TE LO CUENTO", 540, 1110, 48, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿ARGENTINA EXAGERA", "O TIENE RAZÓN?", 58, 112, c2=RED)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, ORG, b=SEG - .05); follow(ctx, t)

BOOMS = [(P["ok"] + .25, 12), (P["bar"] + .3, 6), (SUSP, 7), (P["lock"] + .3, 12)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 46, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "tape", "swish", "slide", "tape")[j - 1], S[j] - .36, .24), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "danstar2", "Danstar parte 2 cumbre",
           cut + [E("blip", .25, .2), E("pop", N50, .2), E("riser_short", FRE - .8, .2), E("impact", P["ok"] + .25, .36), E("glitch", ARG0, .2)]
           + [E("click", S[1] + .3, .2), E("slide", P["rc"] + .3, .2), E("chime", MAL, .2), E("boom", P["bar"] + .3, .3)]
           + [E("blip", D18, .2), E("sparkle", P["flow"], .22), E("swish", P["flow"] + 1.6, .2), E("pop", P["flow"] + .6, .2)]
           + [E("click", S[3] + .3, .2), E("slide", NOIR, .22), E("pop", BAR, .2), E("impact", SUSP, .32)]
           + [E("click", S[4] + .3, .2)] + [E("tick", MIL - .6 + k * .1, .12) for k in range(11)] + [E("chime", MIL + .5, .2), E("swish", CHL, .22), E("sparkle", EST, .2)]
           + [E("glitch", LOC, .22), E("riser_short", EMB - .8, .2), E("thump", P["lock"] + .3, .34)] + [E("tick", USD - .4 + k * .1, .12) for k in range(12)] + [E("gong", P["gav"], .22), E("chime", EMP + .5, .2), E("pop", P["jan"], .24)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", CUA, .26), E("pop", TEND + .25, .26)],
           style="electro", seed=471,
           stills=[0.0, .7, 1.6, 2.6, FRE + .5, S[1] + .4, S[1] + 3, PER + .5, S[2] + .4, P["flow"] + .4, P["flow"] + 2, VAC + .5, S[3] + .4, BAR + .3, SUSP + .5, S[4] + .4, MIL + .7, CHL + .4, EST + .6, S[5] + .4, EMB + .5, USD + 1.3, EMP + .7, ENE + .3, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, CUA + .5, TEND + .2, TEND + .9])
