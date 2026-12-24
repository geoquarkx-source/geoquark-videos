"""Reel 24/12/2026 — Penco: el 99 % votó NO a la mina de tierras raras y la aprobaron (PARTE 2 de "Tierras raras de Latinoamérica"). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "arcilla y bahía": azul bahía, arcilla salmón, ocre, verde bosque nativo, lavanda, crema, rojo voto
NAV = (.12, .23, .45); CLA = (.91, .57, .42); OCR = (.85, .64, .25); FOR = (.18, .49, .36); LAV = (.66, .55, 1); CRE = (1, .97, .92); RED = (.89, .23, .23); INK = (.08, .1, .18)
WHITE = (1, 1, 1); DK = (.05, .09, .2); USB = (.14, .2, .44); YEL = OCR; PNK = CLA; CYA = (.55, .82, 1); BRG = FOR; BRG2 = NAV
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=LAV)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {0: [("el", 1.33), ("¡Y", 4.74)], 1: [("Hoy,", 1.9)], 2: [("La", 1.56)], 3: [("En", 3.61), ("ganó", 6.84)], 4: [("Y", 2.33), ("el", 4.21)], 5: [("El", 3.18), ("y", 5.88)], 6: [("Ese", 1.06), ("¡a", 3.23)], 7: [("Te", 2.16), ("Y", 3.66), ("¡todos", 5.11)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=461, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("penco", TOTAL + 0.1, W, H, P)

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
    """cartel = PAPELETA DE VOTO: papel crema con borde punteado, casilla con cruz a la izquierda y esquina doblada; cae desde arriba con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 13); y = 230; x, w, h = 50, 980, 280
    ctx.save(); ctx.translate(0, (1 - k) * -620); ctx.translate(540, y + h / 2); ctx.rotate(.012 * math.sin(t * 1.5) - .01); ctx.translate(-540, -y - h / 2)
    def shape(dx=0, dy=0):
        ctx.new_path(); ctx.move_to(x + dx, y + dy); ctx.line_to(x + w - 60 + dx, y + dy); ctx.line_to(x + w + dx, y + 60 + dy); ctx.line_to(x + w + dx, y + h + dy); ctx.line_to(x + dx, y + h + dy); ctx.close_path()
    shape(12, 14); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    shape(); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*NAV, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path(); ctx.move_to(x + w - 60, y); ctx.line_to(x + w - 60, y + 60); ctx.line_to(x + w, y + 60); ctx.close_path(); ctx.set_source_rgba(*LAV, 1); ctx.fill_preserve(); ctx.set_source_rgba(*NAV, 1); ctx.stroke()
    ctx.set_dash([14, 10]); ctx.rectangle(x + 16, y + 16, w - 92, h - 32); ctx.set_source_rgba(*NAV, .45); ctx.set_line_width(3); ctx.stroke(); ctx.set_dash([])
    bx, by = x + 40, y + h / 2 - 50; ctx.rectangle(bx, by, 100, 100); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke()
    q = eout(prog(t, a + .15, a + .4)) if not still else 1
    if q > 0:
        ctx.set_line_width(14); ctx.set_source_rgba(*RED, 1); ctx.move_to(bx + 18, by + 18); ctx.line_to(bx + 18 + 64 * q, by + 18 + 64 * q); ctx.stroke()
        if q > .5: ctx.move_to(bx + 82, by + 18); ctx.line_to(bx + 82 - 64 * (q - .5) * 2, by + 18 + 64 * (q - .5) * 2); ctx.stroke()
    st(ctx, l1, 600, y + 70 + s1 * .36 * .78, s1 * .78, NAV, maxw=760)
    st(ctx, l2, 600, y + 190 + s2 * .36 * .85, s2 * .85, c2, maxw=780)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = CALCOMANÍA de voto: píldora con casilla tildada a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.2); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for dx, dy, c in ((5, 8, (0, 0, 0, .4)), (0, 0, (*fill, 1))): gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, h / 2); ctx.set_source_rgba(*c); ctx.fill()
    cs = size * .62; cx0 = x0 + size * .45; ctx.rectangle(cx0, y - cs / 2, cs, cs); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(cx0 + cs * .2, y); ctx.line_to(cx0 + cs * .42, y + cs * .25); ctx.line_to(cx0 + cs * .85, y - cs * .3); ctx.set_line_width(4); ctx.stroke()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, s, x + size * .35, y + size * 0.38, size, fg, maxw=tw - size * 1.6)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "TIERRAS RARAS · PARTE 2"; ctx.select_font_face(gq.FONT); ctx.set_font_size(34); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*NAV, .94); ctx.fill_preserve(); ctx.set_source_rgba(*LAV, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 172, 34, CRE); ctx.restore()
# ---- transición PAPELETAS: papeletas gigantes con casilla cruzan en diagonal y tapan el corte
BAL = [(i % 4, i // 4, (CRE, LAV, CLA, OCR)[i % 4]) for i in range(16)]
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .42
    if not -1 < u < 1: return
    for c_, r_, col in BAL:
        cx = -250 + c_ * 420 + r_ * 90 + (u * 1400 if n % 2 else -u * 1400); cy = -150 + r_ * 560 + (u * 900)
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(-.35 + .1 * c_)
        gq.rrect(ctx, -230, -170, 460, 340, 14); ctx.set_source_rgba(*col, 1); ctx.fill_preserve(); ctx.set_source_rgba(*NAV, 1); ctx.set_line_width(8); ctx.stroke()
        ctx.rectangle(-180, -60, 120, 120); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(*NAV, 1); ctx.stroke()
        ctx.set_source_rgba(*RED, 1); ctx.set_line_width(14); ctx.move_to(-160, -40); ctx.line_to(-80, 40); ctx.move_to(-80, -40); ctx.line_to(-160, 40); ctx.stroke()
        for k in range(3): ctx.rectangle(-20, -50 + k * 40, 170 - k * 30, 14); ctx.set_source_rgba(*NAV, .35); ctx.fill()
        ctx.restore()
# ---- corte dentro de la frase: TIMBRE (anillo de sello que se expande)
ADV = [APR - .1, CHL - .3, CON - .2, CONF - .1, ALC - .1, EEU - .1]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .45
        if not 0 < u < 1: continue
        r = 120 + 900 * eout(u); ctx.new_path(); ctx.arc(540, 960, r, 0, 6.3); ctx.set_source_rgba(*RED, .5 * (1 - u)); ctx.set_line_width(26 * (1 - u) + 2); ctx.stroke()
        ctx.new_path(); ctx.arc(540, 960, r * .86, 0, 6.3); ctx.set_source_rgba(*LAV, .4 * (1 - u)); ctx.set_line_width(8); ctx.set_dash([20, 14]); ctx.stroke(); ctx.set_dash([])
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
TEND = S[7] + D[7] + .05
def cy_(y): return min(max(y, 640), 1330)

#OVERLAYS
def over0(ctx, t):
    if t < APR - .1: slab(ctx, t, -1, "PENCO, CHILE:", "¡EL 99 % DIJO NO!", 64, 118, still=True, c2=RED)
    else: slab(ctx, t, APR - .1, "MINA DE TIERRAS RARAS:", "¡IGUAL LA APROBARON!", 56, 104, c2=RED)
    if MIN0 - .1 < t < APR - .1: poptag(ctx, t, MIN0 - .1, "MINA DE TIERRAS RARAS", 540, 1300, 50, OCR)
    if t > APR + .3: x, y = at("hill", t); poptag(ctx, t, APR + .3, "LA MINA", x, cy_(y + 200), 46, OCR)
    src(ctx, "Consulta ciudadana del 27/2/2022, no vinculante (Diario Financiero) · Comité de Ministros, 30/11/2026", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < HOY - .1: slab(ctx, t, a + .02, "AYER, PARTE 1:", "BRASIL vs. EE.UU.", 62, 120, c2=USB)
    else: slab(ctx, t, HOY - .1, "HOY, PARTE 2:", "CHILE", 66, 160, c2=RED)
    if t < HOY - .1: x, y = at("cB", t); poptag(ctx, t, a + .3, "BRASIL", x, cy_(y - 80), 44, (.5, .9, .6))
    src(ctx, "Serie «Tierras raras de Latinoamérica»", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < MIN2 - .1: slab(ctx, t, a + .02, "REGIÓN DEL BIOBÍO:", "PENCO", 62, 160, c2=NAV)
    else: slab(ctx, t, MIN2 - .1, "LA MINA ESTARÍA A", f"~{cnt(t, TRES - .3, TRES + .5, 0, 3)} KM DE LA PLAZA", 60, 112, c2=RED)
    if t > TRES: x, y = at("tape", t); poptag(ctx, t, TRES, "≈ 3 KM", x, cy_(y - 50), 50, OCR)
    if t > PEN: x, y = at("plaza", t); poptag(ctx, t, PEN + .2, "PLAZA DE PENCO", x, cy_(y + 70), 40, CRE)
    src(ctx, "Proyecto «Módulo Penco», de Aclara · El Mostrador, 2/12/2026 · esquema, no a escala", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < CIN - .1: slab(ctx, t, a + .02, "LA EMPRESA:", "ACLARA", 62, 150, c2=NAV)
    elif t < CON - .2: slab(ctx, t, CIN - .1, "DESDE 2016:", f"{cnt(t, P['f0'] - .1, P['f0'] + 4 * P['fd'], 0, 5)} INTENTOS", 62, 140, c2=RED)
    else: slab(ctx, t, CON - .2, "CONSULTA 2022 (NO VINCULANTE)", "¡GANÓ EL NO!" if t > NO3 - .1 else "¿SÍ O NO?", 52, 140, c2=RED)
    if t > NO3: poptag(ctx, t, NO3, "≈ 99 % NO", 540, 1320, 54, RED, CRE)
    src(ctx, "5 trámites sin éxito, 2016–2023 (El Ciudadano; El Desconcierto) · consulta 27/2/2022 (DF)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < T30 - .2: slab(ctx, t, a + .02, "JUNIO 2026, COMISIÓN AMBIENTAL:", "APROBADO", 50, 150, c2=FOR)
    else: slab(ctx, t, T30 - .2, "30/11, COMITÉ DE MINISTROS:", "¡CONFIRMADO!", 54, 140, c2=RED)
    if t > CONF + .3: poptag(ctx, t, CONF + .3, "1.er PROYECTO DE TIERRAS RARAS DE CHILE", 540, 1330, 40, OCR)
    src(ctx, "Comisión de Evaluación del Biobío, 8/6/2026 · Comité de Ministros, 30/11/2026 (Duplos; BioBioChile)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < ALC - .1: slab(ctx, t, a + .02, "ACLARA:", "SIN EXPLOSIVOS", 64, 130, c2=NAV)
    elif t < TRIB - .3: slab(ctx, t, ALC - .1, "EL ALCALDE DE PENCO:", "«NO ES COMPATIBLE»", 58, 110, c2=RED)
    else: slab(ctx, t, TRIB - .3, "LA PELEA SIGUE EN EL", "TRIBUNAL AMBIENTAL", 58, 104, c2=NAV)
    if EMP < t < ALC - .1: x, y = at("eL", t); poptag(ctx, t, EMP, "2.200 EMPLEOS", x, cy_(y + 120), 42, OCR)
    src(ctx, "Aclara: sin relaves, agua 100 % reciclada (DF) · alcalde Rodrigo Vera; Tribunal Ambiental de Valdivia", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < MINE - .1: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150, c2=RED)
    elif t < EEU - .1: slab(ctx, t, MINE - .1, "EL MINERAL CHILENO", "VIAJARÍA…", 60, 140, c2=NAV)
    else: slab(ctx, t, EEU - .1, "SOBRE TODO", "¡A EE.UU.!", 62, 160, c2=RED)
    if t > EEU + .3: x, y = at("eF", t); poptag(ctx, t, EEU + .3, "EE.UU. QUIERE TIERRAS RARAS LEJOS DE CHINA", 540, 1320, 36, CRE)
    src(ctx, "El Mostrador, 2/12/2026: exportaría principalmente a EE.UU. · Aclara planea una planta de separación en EE.UU.", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(FOR if on else LAV), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CRE if on else INK, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); hx_, hy_ = 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62
            ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(i); ctx.rectangle(-14 * q, -18 * q, 28 * q + .1, 36 * q + .1); ctx.set_source_rgba(*(LAV, CLA, OCR)[i % 3], q); ctx.fill(); ctx.restore()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*OCR, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1110, bounce(t, TOD), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO", 540, 1110, 48, OCR))
def over7(ctx, t):
    a = S[7]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿PESA MÁS EL EMPLEO", "O EL NO?", 56, 140, c2=RED)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, LAV, b=SEG - .05); follow(ctx, t)

BOOMS = [(P["ok"] + .25, 12), (P["chi"] + .2, 6), (P["s1"] + .2, 8), (P["s2"] + .2, 12), (P["trib"] + .5, 7)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 46, OCR))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "tape", "swish", "slide", "tape", "swish")[j - 1], S[j] - .36, .24), E("pop", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "penco", "Penco tierras raras parte 2",
           cut + [E("blip", .25, .2)] + [E("tick", N99 + k * .12, .12) for k in range(3)] + [E("pop", MIN0 - .1, .2), E("riser_short", APR - .9, .2), E("impact", P["ok"] + .25, .36), E("sparkle", APR + .3, .2)]
           + [E("click", S[1] + .3, .2), E("thump", P["chi"] + .2, .3), E("chime", CHL, .2)]
           + [E("blip", PEN + .2, .22), E("slide", P["km"], .2)] + [E("tick", TRES - .3 + k * .1, .12) for k in range(6)] + [E("pop", TRES, .22)]
           + [E("click", S[3] + .3, .2)] + [x for k in range(5) for x in (E("thump", P["f0"] + k * P["fd"], .22),)] + [E("sparkle", P["vote"], .2), E("glitch", NO3, .24)]
           + [E("impact", P["s1"] + .2, .3), E("tick", T30, .2), E("pop", P["com"], .2), E("boom", P["s2"] + .2, .34), E("chime", CONF + .3, .2)]
           + [E("blip", S[5] + .2, .2), E("pop", EMP, .22), E("click", AGU, .2), E("swish", ALC, .22), E("riser_short", TRIB - .7, .2), E("thump", P["trib"] + .5, .3)]
           + [E("chime", LOC, .2), E("slide", P["sail"] + .3, .22), E("riser_short", EEU - .8, .2), E("impact", EEU, .3)]
           + [E("blip", S[7] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="cinematic", seed=461,
           stills=[0.0, .7, 1.6, 2.6, APR + .4, S[1] + .4, CHL + .3, S[2] + .5, TRES + .5, S[3] + .4, CIN + .6, P["f0"] + 2, CON + .5, NO3 + .4, S[4] + .4, T30 + .5, CONF + .5, S[5] + .4, EMP + .4, ALC + .5, TRIB + .5, S[6] + .4, MINE + .5, EEU + .5, S[7] + .4, LEO + .6, SEG + .5, SEG + 1.3, TOD + .5, TEND + .2, TEND + .9])
