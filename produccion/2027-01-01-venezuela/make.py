"""Reel 01/01/2027 — Un año sin Maduro, PARTE 1 (Venezuela). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "amanecer caraqueño": ciruela, naranja turpial, amarillo, azul, rojo, verde Ávila, papel kraft, crema
PLUM = (.26, .12, .34); ORG = (1, .56, .12); YEL = (1, .8, .1); BLU = (.12, .25, .62); RED = (.86, .16, .23); GRN = (.2, .6, .36); KRAFT = (.87, .72, .5); KR2 = (.74, .56, .34)
CREAM = (1, .97, .9); INK = (.1, .08, .14); DK = (.08, .04, .1); SLATE = (.22, .24, .32); USB = (.24, .23, .43); FOAM = (1, .95, .85); SKY = (.55, .8, 1)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=ORG)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=721, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (170, 120, 50); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("venezuela", TOTAL + 0.1, W, H, P)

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
SIDES = {"us": ("EE.UU.", USB, CREAM), "ve": ("VENEZUELA", YEL, INK), "ny": ("NUEVA YORK", SLATE, CREAM), "op": ("OPOSICIÓN", CREAM, INK), None: ("UN AÑO SIN MADURO", ORG, INK)}
def star(ctx, x, y, r, col, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.move_to(0, -r)
    for k in range(1, 10): rr = r if k % 2 == 0 else r * .42; an = -math.pi / 2 + k * math.pi / 5; ctx.line_to(rr * math.cos(an), rr * math.sin(an))
    ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill(); ctx.restore()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=RED, side=None):
    """cartel = CARPETA DE EXPEDIENTE: papel kraft con pestaña (país), clip metálico y sello circular que cae girando; entra deslizando desde la izquierda"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf = SIDES[side]
    k = 1 if still else eout(min(1, u / .3)); dx = 0 if still else -(1 - k) * 1100; rot = 0 if still else -.025 * math.exp(-u * 5) * math.sin(u * 14)
    ctx.save(); ctx.translate(540 + dx, y + h / 2); ctx.rotate(rot); ctx.translate(-540, -(y + h / 2))
    ctx.select_font_face(gq.FONT); ctx.set_font_size(30); tw = ctx.text_extents(lab)[4] + 50
    gq.rrect(ctx, x + 12, y + 16, w, h, 18); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    gq.rrect(ctx, x + 40, y - 56, tw, 76, 16); ctx.set_source_rgba(*tc, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, lab, x + 40 + tw / 2, y - 14, 30, tf, maxw=tw - 20)
    gq.rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*KRAFT, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(x + 30, y + 20, w - 60, 4); ctx.set_source_rgba(*KR2, .7); ctx.fill()
    ctx.set_line_width(7); ctx.set_source_rgba(*(.6, .63, .7), 1); gq.rrect(ctx, x + w - 120, y - 30, 40, 90, 20); ctx.stroke()
    sk = 1 if still else eout(prog(u, .12, .32)); sr = 46 * (1 + 1.2 * (1 - sk))
    if sk > 0:
        cx, cy = x + w - 70, y + h - 60; ctx.save(); ctx.translate(cx, cy); ctx.rotate(-.35 + .8 * (1 - sk)); ctx.arc(0, 0, sr, 0, 6.3); ctx.set_source_rgba(*RED, .8 * sk); ctx.set_line_width(6); ctx.stroke(); ctx.arc(0, 0, sr * .74, 0, 6.3); ctx.stroke()
        for q in range(5): star(ctx, math.cos(q * 1.2566 - 1.57) * sr * .42, math.sin(q * 1.2566 - 1.57) * sr * .42, 9, RED, .8 * sk)
        ctx.restore()
    st(ctx, l1, 540 - 40, y + 92 + s1 * .36 * .95, s1 * .95, INK, maxw=760)
    st(ctx, l2, 540 - 40, y + 190 + s2 * .36 * .85, s2 * .85, c2, maxw=770)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con una estrella (las 8 estrellas de la bandera)"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.5); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    ic = INK if fill in (YEL, CREAM, KRAFT, ORG, SKY) else CREAM
    star(ctx, x0 + size * .95, y, size * .5, ic)
    st(ctx, s, x + size * .45, y + size * 0.38, size, fg, maxw=tw - size * 2.2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición PERSIANA: 10 tablillas horizontales que se cierran (ciruela con borde naranja) y se abren
def blindT(ctx, t, tc, n):
    u = (t - tc) / .28
    if not -1 < u < 1: return
    for i in range(10):
        v = u + (i if n % 2 else 9 - i) * .04
        k = eout(min(1, max(0, v + 1))) if v < 0 else 1 - eout(min(1, max(0, v)))
        if k <= 0: continue
        y0 = i * H / 10; hh = H / 10 * k; yc = y0 + H / 20
        ctx.rectangle(0, yc - hh / 2, W, hh + 1); ctx.set_source_rgba(*PLUM, 1); ctx.fill()
        ctx.rectangle(0, yc + hh / 2 - 10 * k, W, 10 * k); ctx.set_source_rgba(*ORG, 1); ctx.fill()
# ---- dentro de la frase: ESTALLIDO DE 8 ESTRELLAS
ADV = [MAD, GOB, BOMB, PRES, INOC, JUN, JURO, EMB, RECO, N90, PROR, JUL, FECH, PROM, OPO, VOT]
def pulse(ctx, t):
    for j, tc in enumerate(ADV):
        u = (t - tc) / .6
        if not 0 < u < 1: continue
        for q in range(8):
            an = q * math.pi / 4 + j; r = 90 + 520 * eout(u)
            star(ctx, 540 + math.cos(an) * r, 900 + math.sin(an) * r * .9, 26 * (1 - u) + 4, YEL if (q + j) % 2 else CREAM, (1 - u) * .85, rot=u * 3)
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[6] + D[6] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))
def serie(ctx, t):
    if 3.3 < t < TEND:
        k = popk(t, 3.3); ctx.select_font_face(gq.FONT); ctx.set_font_size(30); s = "UN AÑO SIN MADURO · PARTE 1"; tw = ctx.text_extents(s)[4] + 40
        gq.rrect(ctx, 540 - tw / 2, 130, tw, 50, 25); ctx.set_source_rgba(*INK, .85 * k); ctx.fill(); st(ctx, s, 540, 166, 30, ORG, k)

def over0(ctx, t):
    if t < GOB - .15: slab(ctx, t, -1, "EE.UU. SE LLEVÓ PRESO", "A MADURO", 58, 150, still=True, c2=RED, side="us")
    else: slab(ctx, t, GOB - .15, "Y HOY GOBIERNA", "¡SU VICEPRESIDENTA!", 62, 112, still=True, c2=BLU, side="ve")
    if t > MAD - .2: x, y = at("cgA", t); poptag(ctx, t, MAD - .2, "MADURO", x, cy_(y + 150), 40, CREAM, b=GOB)
    poptag(ctx, t, ANO - .1, "HACE 1 AÑO: 3/1/2026", 540, 1330, 38, ORG, b=GOB + .3)
    if t > VICE - .2: x, y = at("tA", t); poptag(ctx, t, VICE - .2, "DELCY RODRÍGUEZ", x, cy_(y - 130), 40, YEL)
    src(ctx, "EFE vía Infobae 1/1/2027 · personajes inventados", popk(t, GOB))
def over1(ctx, t):
    a = S[1]
    if t < PRES - .2: slab(ctx, t, a + .02, "3 DE ENERO DE 2026:", "BOMBARDEOS EN CARACAS", 60, 100, side="us")
    else: slab(ctx, t, PRES - .2, "MADURO Y SU ESPOSA,", "PRESOS EN NUEVA YORK", 60, 104, side="ny", still=True, c2=BLU)
    if CCS - .1 < t < PRES: poptag(ctx, t, CCS - .1, "CARACAS · DE MADRUGADA", 540, 1330, 38, YEL)
    if t > NY: poptag(ctx, t, NY, "CILIA FLORES, TAMBIÉN PRESA", 540, 1330, 36, CREAM)
    src(ctx, "EFE 1/1/2027 · Wikipedia (2026 in Venezuela)", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < JUI - .2: slab(ctx, t, a + .02, "ÉL SE DECLARÓ", "INOCENTE", 62, 150, side="ny", c2=BLU)
    else: slab(ctx, t, JUI - .2, "JUICIO PREVISTO:", "JUNIO DE 2027", 62, 130, side="ny", still=True)
    poptag(ctx, t, JUN + .3, "14/6/2027 · TRIBUNAL FEDERAL", 540, 1330, 36, YEL)
    src(ctx, "EFE 1/1/2027 · La Gaceta 31/12/2026", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < MARZ - .2: slab(ctx, t, a + .02, "5 DE ENERO: JURÓ", "DELCY RODRÍGUEZ", 60, 118, side="ve", c2=BLU)
    elif t < RECO - .2: slab(ctx, t, MARZ - .2, "MARZO: EE.UU. REABRE", "SU EMBAJADA", 58, 132, side="us", still=True)
    else: slab(ctx, t, RECO - .2, "Y LA RECONOCE COMO", "JEFA DE ESTADO", 58, 128, side="us", still=True, c2=BLU)
    if t > JURO + .3: x, y = at("tD", t); poptag(ctx, t, JURO + .3, "LA VICE DE MADURO", x, cy_(y - 120), 38, YEL, b=MARZ)
    poptag(ctx, t, EMB, "RELACIONES ROTAS DESDE 2019", 540, 1330, 36, CREAM, b=RECO - .1)
    src(ctx, "EFE 1/1/2027", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < N90 - .2: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "LA CONSTITUCIÓN…", 62, 124, side="ve")
    elif t < VENC - .2: slab(ctx, t, N90 - .2, "PRORROGABLES UNA VEZ", f"DA {counter(0, 90, N90 - .1, N90 + .7, t)} DÍAS" + (" + 90" if t > PROR + .2 else ""), 56, 136, side="ve", still=True, c2=BLU)
    elif t < FECH - .2: slab(ctx, t, VENC - .2, "ESE PLAZO SE VENCIÓ", "EN JULIO", 60, 150, side="ve", still=True)
    else: slab(ctx, t, FECH - .2, "¿ELECCIONES?", "¡SIN FECHA!", 62, 140, side="ve", still=True)
    if t > CONS: x, y = at("bkE", t); poptag(ctx, t, CONS + .1, "ART. 234", x, cy_(y + 250), 40, YEL, b=VENC - .3)
    poptag(ctx, t, FECH + .3, "LA CORTE NUNCA DECLARÓ LA «FALTA ABSOLUTA»", 540, 1330, 30, CREAM)
    src(ctx, "Constitución de Venezuela, art. 234 · La Gaceta 31/12/2026", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < OPO - .2: slab(ctx, t, a + .02, "EL GOBIERNO PROMETE:", "«HABRÁ ELECCIONES»", 58, 110, side="ve", c2=BLU)
    else: slab(ctx, t, OPO - .2, "MARÍA CORINA MACHADO:", "¡VOTAR EN 2027!", 56, 124, side="op", still=True)
    poptag(ctx, t, VOT + .2, "EE.UU. (RUBIO): «IDEAL» EN 2027", 540, 1330, 36, YEL)
    src(ctx, "La Gaceta 31/12/2026 · EFE 1/1/2027", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEGU
    if u <= 0 or t > TEND: return
    tap = SEGU + .95; on = t > tap; cy = 820; s = bounce(t, SEGU) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GRN if on else RED), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CREAM, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 26 * q + 1, 0, 6.3); ctx.set_source_rgba(*((YEL, FOAM, ORG)[i % 3]), q); ctx.fill()
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*SLATE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > MAN - .1: scaled(ctx, 540, 1110, bounce(t, MAN - .1), lambda: tag(ctx, "MAÑANA: PARTE 2, EL PETRÓLEO", 540, 1110, 44, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿VENEZUELA ESTÁ", "¿MEJOR O PEOR?", 62, 140, c2=BLU)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=RED)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(BOMB, 6), (GOB, 5), (JUL + .15, 6)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): blindT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "MAÑANA: PARTE 2", 540, 1330, 44, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "tape", "swish", "glitch", "slide", "tape")[j - 1], S[j] - .36, .2), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "venezuela", "Un año sin Maduro parte 1",
           cut + [E("blip", .15, .24), E("sparkle", MAD, .2), E("pop", ANO, .2), E("impact", GOB, .2), E("chime", VICE, .2)]
           + [E("boom", BOMB + k * .32, .16) for k in range(0, 6, 2)] + [E("pop", CCS, .2), E("glitch", PRES, .2), E("thump", NY, .2)]
           + [E("pop", INOC, .24), E("thump", JUI + .05, .3), E("thump", JUI + .5, .2)] + [E("tick", JUI + .25 + k * .15, .08) for k in range(5)] + [E("chime", JUN, .22)]
           + [E("sparkle", JURO, .22), E("slide", MARZ, .2), E("click", EMB, .24), E("sparkle", RECO, .24)]
           + [E("tape", LOCO, .18), E("swish", CONS, .2)] + [E("tick", N90 + k * .08, .08) for k in range(9)] + [E("swish", PROR, .2), E("tick", VENC, .1), E("tick", VENC + .2, .1), E("tick", VENC + .4, .1), E("thump", JUL + .15, .3), E("glitch", FECH, .2)]
           + [E("pop", PROM, .22), E("slide", OPO, .2), E("blip", VOT, .22)]
           + [E("pop", ELEG, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", MAN - .1, .26), E("pop", TEND + .25, .26)],
           style="cinematic", seed=721,
           stills=[0.0, 1.0, 2.5, MAD + .4, GOB + .5, VICE + .5, S[1] + .5, BOMB + .5, CCS + .6, PRES + .4, NY + .4, S[2] + .5, INOC + .4, JUI + .6, JUN + .5, S[3] + .5, JURO + .6, MARZ + .8, EMB + .3, RECO + .4, S[4] + .5, CONS + .4, N90 + .8, PROR + .5, VENC + .4, JUL + .5, FECH + .5, S[5] + .5, PROM + .5, OPO + .5, VOT + .5, S[6] + .5, LEO + .4, SEGU + 1.3, MAN + .3, TEND + .9])
