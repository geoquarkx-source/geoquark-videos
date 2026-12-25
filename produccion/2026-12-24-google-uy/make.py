"""Reel 24/12/2026 — Google y el agua de Uruguay. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "celeste y servidor": celeste Uruguay, azul noche, oro del sol de mayo, verde LED, terracota de sequía, crema
CEL = (.29, .64, .91); NAV = (.05, .13, .24); GOLD = (1, .82, .09); TEAL = (.24, 1, .69); TER = (.82, .54, .35); CRE = (1, .97, .9); RED = (.88, .19, .25); INK = (.06, .08, .12)
WHITE = (1, 1, 1); DK = (.03, .07, .12); YEL = GOLD
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=CEL)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {0: [("el", 2.63)], 1: [("llenos", 2.77)], 2: [("Montevideo", 2.6)], 3: [("7,6", 1.67), ("¡3", 5.29)], 4: [("Y", 2.49)], 5: [("Una", .89)], 6: [("Te", 2.06), ("Seguí", 3.62)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=501, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("googleuy", TOTAL + 0.1, W, H, P)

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

def leds(ctx, x, y, w, t, n=14):
    for i in range(n):
        on = math.sin(t * (4 + i % 5) + i * 1.9) > -.2; ctx.arc(x + 20 + i * (w - 40) / (n - 1), y, 7, 0, 6.3); ctx.set_source_rgba(*((TEAL if i % 3 else CEL) if on else (.1, .25, .22)), 1); ctx.fill()
def slab(ctx, t, a, l1, l2, s1=62, s2=116, b=None, still=False, c2=GOLD):
    """cartel = PANTALLA DE SERVIDOR: panel azul noche con borde celeste y fila de LEDs; entra deslizando de la derecha con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, w, h, y = 50, 980, 280, 230
    dx = 0 if still else (1100 * (1 - eout(min(1, u / .28))) - (26 * math.exp(-(u - .28) * 9) * math.sin((u - .28) * 28) if u > .28 else 0))
    ctx.save(); ctx.translate(dx, 3 * math.sin(t * 1.4))
    gq.rrect(ctx, x + 12, y + 14, w, h, 26); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*NAV, .96); ctx.fill_preserve(); ctx.set_source_rgba(*CEL, 1); ctx.set_line_width(8); ctx.stroke()
    leds(ctx, x + 40, y + 30, w - 80, t)
    st(ctx, l1, 540, y + 108 + s1 * .36 * .95, s1 * .95, CRE, maxw=880)
    st(ctx, l2, 540, y + 212 + s2 * .36 * .92, s2 * .92, c2, maxw=900)
    ctx.restore()
def drop(ctx, cx, cy, r, col):
    ctx.move_to(cx, cy - r * 1.5); ctx.curve_to(cx + r * .9, cy - r * .4, cx + r, cy + r * .2, cx, cy + r); ctx.curve_to(cx - r, cy + r * .2, cx - r * .9, cy - r * .4, cx, cy - r * 1.5); ctx.set_source_rgba(*col, 1); ctx.fill()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = PÍLDORA DE AGUA con gota a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.4); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    drop(ctx, x0 + size * .85, y + size * .08, size * .3, NAV if fill != NAV else CEL)
    st(ctx, s, x + size * .35, y + size * 0.38, size, fg, maxw=tw - size * 2.0)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
# ---- transición OLA: una ola celeste que sube desde abajo, tapa la pantalla y se va por arriba
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .4
    if not -1 < u < 1: return
    for k, col in enumerate(((*NAV, 1), (*CEL, 1), (.6, .86, 1, 1))):
        top = 1920 * (1 - (u + 1) / 2 * 2.2) + k * 140; bot = top + 2400
        ctx.new_path(); ctx.move_to(0, bot)
        for xx in range(0, 1101, 30): ctx.line_to(xx, top + 60 * math.sin(xx / 140 + t * 9 + k))
        ctx.line_to(1080, bot); ctx.close_path(); ctx.set_source_rgba(*col); ctx.fill()
# ---- corte dentro de la frase: GOTAS que caen y salpican
ADV = [ELQ - .1, AGU - .2, EDI - .2, COM - .2, MON - .2, SAL - .2, RPU - .3, TRE - .2, YG - .2, AIR - .2, UNA - .2, DIE - .2]
def pulse(ctx, t):
    for j, tc in enumerate(ADV):
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for k in range(5):
            x = 160 + ((k * 211 + j * 97) % 760); fu = min(1, u / .45); y = -40 + 1000 * fu * fu
            if u < .45: drop(ctx, x, y, 22, CEL)
            else:
                r = 30 + 160 * eout((u - .45) / .55); ctx.new_path(); ctx.arc(x, 960, r, 0, 6.3); ctx.set_source_rgba(*CEL, .7 * (1 - u)); ctx.set_line_width(8); ctx.stroke()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[6] + D[6] + .05

def over0(ctx, t):
    slab(ctx, t, -1, "URUGUAY: GOOGLE IBA A USAR EL AGUA DE", "55.000 PERSONAS", 50, 132, still=True)
    poptag(ctx, t, 1.0, "SE PRENDIÓ EL 17/12/2026", 540, 1330, 46, CEL, b=AGU - .25)
    if t > AGU: poptag(ctx, t, AGU, "ASÍ ERA EL PLAN ORIGINAL", 540, 1330, 46, GOLD)
    src(ctx, "MercoPress, 17/12/2026 · Min. de Ambiente vía Agência Pública, 2023", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < COM - .25: slab(ctx, t, a + .02, "CADA VIDEO QUE MIRÁS", "PASA POR ACÁ", 60, 124)
    else: slab(ctx, t, COM - .25, "COMPUTADORAS QUE", "HAY QUE ENFRIAR", 60, 120, c2=RED)
    poptag(ctx, t, COM + .5, "SE CALIENTAN MUCHÍSIMO", 540, 1330, 46, GOLD)
    if VID + .5 < t < COM - .25: x, y = at("playB", t); poptag(ctx, t, VID + .5, "TU VIDEO", x, cy_(y + 150), 44, TEAL)
def over2(ctx, t):
    a = S[2]
    if t < MON - .25: slab(ctx, t, a + .02, "2023:", "SEQUÍA EN URUGUAY", 66, 120, c2=TER)
    else: slab(ctx, t, MON - .25, "MONTEVIDEO:", "¡AGUA SALADA EN LA CANILLA!", 64, 96)
    if SEQ + .2 < t < MON - .25: x, y = at("res", t); poptag(ctx, t, SEQ + .2, "EMBALSES CASI SECOS", x, cy_(y - 120), 42, CEL)
    if CAN + .3 < t: poptag(ctx, t, CAN + .3, "MÁS DE 3 MESES", 540, 1330, 46, GOLD)
    src(ctx, "Agência Pública, 13/8/2023", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < RPU - .3: slab(ctx, t, a + .02, "EL PLAN DE GOOGLE:", "7,6 MILLONES DE LITROS", 60, 112)
    elif t < TRE - .2: slab(ctx, t, RPU - .3, "POR DÍA, DE LA", "RED PÚBLICA", 62, 124)
    else: slab(ctx, t, TRE - .2, "= 3 PISCINAS", "OLÍMPICAS POR DÍA", 64, 114, c2=CEL)
    if SIE + .4 < t < TRE - .2: poptag(ctx, t, SIE + .4, f"{cnt(t, SIE + .4, LIT + .6, 0, 7.6)} M LITROS", 540, 1330, 48, GOLD)
    if TRE + .9 < t: poptag(ctx, t, TRE + .9, "1 PISCINA ≈ 2,5 M LITROS", 540, 1330, 42, CEL)
    src(ctx, "Min. de Ambiente de Uruguay, vía Agência Pública / The Guardian, 2023", popk(t, a + .4))
def cnt(t, a, b, v0, v1):
    v = v0 + (v1 - v0) * ease(prog(t, a, b)); return f"{v:.1f}".replace(".", ",")
def over4(ctx, t):
    a = S[4]
    if t < YG - .2: slab(ctx, t, a + .02, "PROTESTAS:", "«NO ES SEQUÍA, ES SAQUEO»", 62, 92, c2=RED)
    elif t < AIR - .25: slab(ctx, t, YG - .2, "Y GOOGLE CAMBIÓ", "EL DISEÑO", 62, 130)
    else: slab(ctx, t, AIR - .25, "ENFRIAR CON AIRE", "+ CIRCUITO CERRADO", 62, 108, c2=TEAL)
    if CAMB + .6 < t < AIR - .25: x, y = at("valve", t); poptag(ctx, t, CAMB + .6, "SIN EL CAÑO GRANDE", x, cy_(y + 140), 42, GOLD)
    if CIR + .3 < t: x, y = at("loop", t); poptag(ctx, t, CIR + .3, "EL AGUA DA VUELTAS", x, cy_(y + 60), 42, TEAL)
    src(ctx, "El Observador, 7/11/2023 · MercoPress, 17/12/2026", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < UNA - .2: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150)
    else: slab(ctx, t, UNA - .2, "UNA PLANTA DE CELULOSA:", "¡16 VECES MÁS AGUA!", 58, 116)
    if CELU + .2 < t: x, y = at("tG", t); poptag(ctx, t, CELU + .2, "GOOGLE: 7,6 M L/DÍA", x, cy_(y - 90), 38, CEL)
    if DIE + .6 < t: x, y = at("t16", t); poptag(ctx, t, DIE + .6, "CELULOSA: 129 M L/DÍA", x, cy_(y - 170), 38, GOLD)
    src(ctx, "Agência Pública, 13/8/2023 (planta inaugurada en junio de 2023)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(TEAL if on else CEL), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK if on else CRE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); hx_, hy_ = 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62
            drop(ctx, hx_, hy_, 22 * q + .1, (CEL, GOLD, TEAL)[i % 3])
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*NAV, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > CAD - .1: scaled(ctx, 540, 1110, bounce(t, CAD - .1), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1110, 44, GOLD))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿URUGUAY HIZO BIEN", "EN APRETAR A GOOGLE?", 60, 108)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND, c2=CEL)
    poptag(ctx, t, TE, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, GOLD, b=SEG - .05); follow(ctx, t)

FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t)
    for j in range(1, NS): sweepT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in [(P["close"] + .5, 7), (P["t16"] + .3, 6)]:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 46, GOLD))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "tape", "swish", "slide", "tape")[j - 1], S[j] - .36, .24), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "googleuy", "Google y el agua de Uruguay",
           cut + [E("blip", .2, .2), E("chime", 1.0, .2), E("pop", P["ppl"], .26)] + [E("tick", P["ppl"] + k * .1, .1) for k in range(8)] + [E("sparkle", AGU, .2)]
           + [E("click", P["play"], .22), E("riser_short", COM - .5, .2), E("pop", COM + .5, .2)]
           + [E("blip", S[2] + .3, .2), E("sparkle", SEQ + .2, .18), E("click", P["tap"], .22), E("tape", SAL - .1, .2), E("glitch", P["yuck"], .24), E("pop", CAN + .3, .22)]
           + [E("click", S[3] + .3, .2)] + [E("tick", SIE + .4 + k * .12, .1) for k in range(12)] + [E("slide", RPU - .3, .2), E("thump", P["pools"], .26), E("thump", P["pools"] + .22, .24), E("thump", P["pools"] + .44, .26), E("sweep_down", P["drain"], .2)]
           + [E("pop", S[4] + .4, .2), E("chime", YG, .2), E("impact", P["close"] + .5, .3), E("swish", AIR - .2, .22), E("sparkle", CIR + .3, .2)]
           + [E("glitch", LOC, .22), E("blip", UNA, .2), E("pop", CELU + .2, .2)] + [E("thump", P["t16"] + k * .09, .08) for k in range(0, 16, 3)] + [E("gong", DIE + .6, .22)]
           + [E("sweep_down", S[6] + .1, .22), E("pop", TE, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", CAD - .1, .26), E("pop", TEND + .25, .26)],
           style="trap", seed=501,
           stills=[0.0, .7, 1.6, 2.6, AGU + .5, S[1] + .4, VID + .6, COM + .6, S[2] + .5, SEQ + .5, MON + .5, SAL + .3, CAN + .5, S[3] + .5, LIT, RPU, TRE + .4, TRE + 1.3, S[4] + .5, SAQ + .3, YG + .3, CAMB + .8, AIR + .3, CIR + .5, S[5] + .4, UNA + .4, CELU + .5, DIE + .7, S[6] + .4, TE + .5, SEG + .5, SEG + 1.3, CAD + .3, TEND + .2, TEND + .9])
