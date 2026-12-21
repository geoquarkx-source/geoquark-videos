"""Reel 21/12/2026 — Chile ayudó en secreto a Inglaterra en Malvinas (video suelto). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "niebla austral y lacre"
STEEL = (.13, .2, .3); MAN = (.85, .72, .48); MAN2 = (.66, .52, .3); RED = (.78, .2, .17); MUS = (.91, .70, .23); CRE = (1, .955, .89); INK = (.11, .13, .19)
MOSS = (.44, .56, .31); ARC = (.455, .725, .918); WHITE = (1, 1, 1); DK = STEEL; AMA = MUS; GRN = MUS

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=MUS)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("Chile", 1.6)], 1: [("Pero", 1.97), ("y", 5.6)], 2: [("aviones", 1.96), ("¡pintados", 4.52)], 3: [("En", 4.44)], 4: [("pacto", 2.75)], 5: [("escribió", 2.81)], 6: [("Te", 1.72), ("Y", 3.21), ("¡todos", 4.31)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=411, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 40, 60); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("chilemalv", TOTAL + 0.1, W, H, P)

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
    """cartel = EXPEDIENTE: carpeta manila con pestaña, clip y sello rojo "CLASIFICADO" en la esquina; entra deslizando desde la izquierda con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 13); y = 230; x, w, h = 50, 980, 280
    ctx.save(); ctx.translate((1 - k) * -1100, 0); ctx.translate(540, y + h / 2); ctx.rotate(-.012 + .004 * math.sin(t * 1.9)); ctx.translate(-540, -y - h / 2)
    gq.rrect(ctx, x + 8, y + 16, w, h, 18); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    gq.rrect(ctx, x + 40, y - 34, 260, 70, 16); ctx.set_source_rgba(*MAN2, 1); ctx.fill()
    st(ctx, "EXPEDIENTE", x + 170, y - 4, 30, INK, font=gq.FONT)
    gq.rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*MAN, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(x + 30, y + 130, w - 60, 4); ctx.set_source_rgba(*INK, .25); ctx.fill()
    # clip
    ctx.save(); ctx.translate(x + w - 110, y - 20); ctx.rotate(.15); gq.rrect(ctx, 0, 0, 34, 110, 17); ctx.set_source_rgba(.75, .78, .82, 1); ctx.set_line_width(7); ctx.stroke(); ctx.restore()
    # sello
    ctx.save(); ctx.translate(x + w - 120, y + 72); ctx.rotate(-.18); sk = 1 + .5 * math.exp(-max(0, u - .15) * 10) * (u > .15)
    ctx.scale(sk, sk); gq.rrect(ctx, -84, -26, 168, 52, 8); ctx.set_source_rgba(*RED, .9); ctx.set_line_width(5); ctx.stroke(); st(ctx, "CLASIFICADO", 0, 12, 30, RED, .9, maxw=150); ctx.restore()
    st(ctx, l1, 460, y + 64 + s1 * .36 * .78, s1 * .78, INK, maxw=640)
    st(ctx, l2, 540, y + 205 + s2 * .36 * .85, s2 * .85, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = CHAPA IDENTIFICATORIA: placa redondeada con agujero y cadenita"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.2); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for dx, dy, c in ((5, 9, (0, 0, 0, .4)), (0, 0, (*fill, 1))): gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, h * .32); ctx.set_source_rgba(*c); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h * .32); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    hx = x0 + size * .62; ctx.new_path(); ctx.arc(hx, y, size * .18, 0, 6.3); ctx.set_source_rgba(*INK, 1); ctx.fill()
    for i in range(5): ctx.new_path(); ctx.arc(hx - 10 - i * 16, y - 10 - i * 9, 6, 0, 6.3); ctx.set_source_rgba(.7, .72, .76, 1); ctx.set_line_width(3); ctx.stroke()
    st(ctx, s, x + size * .45, y + size * 0.40, size, fg, maxw=tw - size * 1.4)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t): pass
# ---- transición TACHONES: franjas negras de documento censurado que cruzan desde lados alternos y se van
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .36
    if not -1 < u < 1: return
    nb = 9; hb = H / nb + 2
    for i in range(nb):
        d = 1 if (i + n) % 2 else -1; lag = i * .04
        if u < 0: k = ease(min(1, max(0, (u + 1) * 1.25 - lag))); x0 = -W + k * W if d > 0 else W - k * W
        else: k = ease(min(1, max(0, u * 1.25 - lag))); x0 = k * W if d > 0 else -k * W
        ctx.rectangle(x0, i * hb, W, hb - 6); ctx.set_source_rgba(*INK, 1); ctx.fill()
        ctx.rectangle(x0, i * hb + hb - 14, W, 8); ctx.set_source_rgba(*(RED if i % 3 == 0 else MUS), .9); ctx.fill()
# ---- corte dentro de la frase: PULSO DE RADAR (anillos mostaza desde el centro + temblor)
ADV = [ING - .1, CUA - .1, PIN - .05]
def glitch(arr, t): return arr
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .5
        if not 0 < u < 1: continue
        for j in range(3):
            r = 100 + 1300 * ease(min(1, u * 1.2 - j * .12)) if u * 1.2 - j * .12 > 0 else 0
            if r <= 0: continue
            ctx.new_path(); ctx.arc(540, 960, r, 0, 6.3); ctx.set_source_rgba(*MUS, .55 * (1 - u)); ctx.set_line_width(26 - j * 6); ctx.stroke()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)

#OVERLAYS
REDT = (.72, .12, .1)
def over0(ctx, t):
    if t < ING - .1: slab(ctx, t, -1, "GUERRA DE MALVINAS, 1982", "CHILE AYUDÓ A INGLATERRA", 66, 108, still=True)
    else: slab(ctx, t, ING - .1, "CHILE AYUDÓ A INGLATERRA", "EN SECRETO", 66, 150, c2=REDT)
    if t < ING - .1: poptag(ctx, t, .6, "MAGALLANES, CHILE", 280, 700, 50, MUS)
    src(ctx, "Guerra de Malvinas: 2 de abril al 14 de junio de 1982 · Chile se declaró neutral", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < RAD - .1: slab(ctx, t, a + .02, "OFICIALMENTE, CHILE ERA", "NEUTRAL", 66, 150)
    elif t < CUA - .1: slab(ctx, t, RAD - .1, "PERO UN RADAR EN", "PUNTA ARENAS", 66, 140, c2=REDT)
    elif t < AVI - .1: slab(ctx, t, CUA - .1, "VIGILABA", "4 BASES ARGENTINAS", 66, 118)
    else: slab(ctx, t, AVI - .1, "Y AVISABA", "CADA DESPEGUE", 66, 136, c2=REDT)
    if RAD < t < CUA - .1: x, y = at("pa", t); poptag(ctx, t, RAD + .2, "Punta Arenas", x, cy_(y - 50), 44, CRE)
    for n, (k, nm) in enumerate([("b0", "Comodoro Rivadavia"), ("b1", "Río Gallegos"), ("b2", "Río Grande"), ("b3", "Ushuaia")]):
        if t > CUA + n * .18: x, y = at(k, t); poptag(ctx, t, CUA + n * .18, nm, x + (150 if n < 3 else 60), cy_(y - 40 + (40 if n == 3 else 0)), 32, ARC)
    if t > DES: x, y = at("malv", t); poptag(ctx, t, DES + .2, "MALVINAS", x, cy_(y - 50), 40, MUS)
    src(ctx, "Sidney Edwards, ex oficial de la RAF, «My Secret Falklands War» (2014) · EFE / MercoPress", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < PIN - .1: slab(ctx, t, a + .02, "SEGÚN UN EX OFICIAL INGLÉS:", "UNA ISLA CHILENA", 62, 130)
    else: slab(ctx, t, PIN - .1, "AVIONES BRITÁNICOS", "CON COLORES DE CHILE", 66, 112, c2=REDT)
    if ISL < t < PIN - .1: x, y = at("isla", t); poptag(ctx, t, ISL, "Isla San Félix", x, cy_(y - 40), 44, CRE)
    src(ctx, "Edwards: pista en la isla San Félix, a ≈ 900 km de la costa chilena; unos 5 vuelos (EFE, 7/7/2014)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < SET - .1: slab(ctx, t, a + .02, "¿POR QUÉ? CHILE TEMÍA", "SER EL PRÓXIMO", 62, 140, c2=REDT)
    else: slab(ctx, t, SET - .1, "1978: CASI HUBO GUERRA", "POR EL BEAGLE", 62, 136)
    if JEF < t < SET - .1: poptag(ctx, t, JEF, "Fernando Matthei, jefe de la Fuerza Aérea de Chile", 540, 1310, 36, CRE)
    if t > SET + .5:
        for n, k in enumerate(("picton", "nueva", "lennox")):
            x, y = at(k, t); poptag(ctx, t, SET + .5 + n * .2, k.capitalize(), x, cy_(y - 30), 34, CRE)
    src(ctx, "Matthei a La Tercera (2005) · Operación Soberanía, diciembre de 1978 (Perfil)" if t < SET else "Islas Picton, Nueva y Lennox · la guerra se evitó con la mediación del papa (1978)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    slab(ctx, t, a + .02, "UN EX JEFE DEL EJÉRCITO ARGENTINO:", "«PACTO SECRETO»", 56, 140, c2=REDT)
    if t > P["boxes"] + .3: x, y = at("boxes", t); poptag(ctx, t, P["boxes"] + .3, "Chile recibió cazas Hunter a muy bajo costo", 540, cy_(y - 60), 36, MUS)
    src(ctx, "Martín Balza, ex jefe del Ejército argentino y veterano, en Perfil (2024) · cazas: Matthei (2005)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < THA - .1: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150, c2=REDT)
    elif t < ESC - .1: slab(ctx, t, THA - .1, "LO CONFIRMÓ", "MARGARET THATCHER", 66, 112)
    else: slab(ctx, t, ESC - .1, "1998: PINOCHET HABÍA SALVADO", "VIDAS BRITÁNICAS", 56, 120, c2=REDT)
    if ESC < t: poptag(ctx, t, ESC + .2, "Carta al diario The Times, Londres", 540, 700, 38, CRE)
    src(ctx, "Thatcher pidió liberar a Pinochet, detenido en Londres (La Nación, 22/10/1998)", popk(t, a + .4))
TEND = S[6] + D[6] + .05
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(MUS if on else RED), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK if on else CRE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(MUS if i % 2 else RED), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*AMA, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1080, bounce(t, TOD), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1080, 46, MUS))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿TRAICIÓN O", "DEFENSA PROPIA?", 66, 140, c2=REDT)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, MUS, b=SEG - .05); follow(ctx, t)

BOOMS = [(ING, 10), (P["desp"] + .1, 8), (P["paint"], 12), (P["guerra"], 9), (P["fold"] + .35, 10), (P["stamp"] + .2, 12), (P["vidas"], 8)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t)
    for j in range(1, NS): sweepT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 48, AMA))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "sweep_down")[j % 3], S[j] - .36, .26), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "chilemalv", "Chile ayudó en secreto a Inglaterra en Malvinas",
           cut + [E("blip", .25, .2), E("pop", .6, .22), E("blip", 1.4, .16), E("riser_short", ING - .9, .2), E("impact", ING, .36), E("chime", ING + .3, .18)]
           + [E("slide", RAD, .22), E("pop", RAD + .2, .2)] + [E("blip", CUA + i * .18, .2) for i in range(4)] + [E("glitch", DES, .22), E("swish", DES + .2, .22), E("pop", DES + .2, .2)]
           + [E("tape", S[2] + .3, .2), E("thump", P["landC"] + 1.4, .3), E("pop", ISL, .2), E("sparkle", P["paint"], .3), E("pop", P["paint"] + .2, .2)]
           + [E("tick", JEF, .18), E("click", S[3] + 2.5, .2), E("sweep_down", SET - .2, .24), E("impact", P["guerra"], .32)] + [E("pop", SET + .5 + i * .2, .16) for i in range(3)]
           + [E("thump", P["fold"] + .35, .34), E("click", P["open"], .26), E("impact", P["stamp"] + .2, .34)] + [E("thump", P["boxes"] + .3 + i * .15, .2) for i in range(3)]
           + [E("chime", LOC, .2), E("swish", P["let0"] + .2, .22), E("slide", P["let0"] + 1.2, .22), E("sparkle", VID, .28), E("pop", VID + .4, .18)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="cinematic", seed=411,
           stills=[0.0, .7, 1.6, 2.6, ING + .4, S[1] + .4, RAD + .4, CUA + .5, AVI + .2, DES + .6, S[2] + .4, ISL + .3, PIN + .4, CHL + .3, S[3] + .4, JEF + .4, SET + .4, GUE + .5, S[4] + .4, PAC + .5, P["boxes"] + .6, S[5] + .4, THA + .3, ESC + .4, VID + .4, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, TOD + .5, TEND + .2, TEND + .9])
