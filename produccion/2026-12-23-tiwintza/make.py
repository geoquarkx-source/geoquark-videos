"""Reel 23/12/2026 — Tiwintza: Ecuador es dueño de 1 km² adentro de Perú (serie fija "Fronteras raras", video suelto). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "selva y mojón": musgo oscuro, jade, piedra, mostaza, coral, lila
MOSS = (.10, .22, .14); JADE = (.20, .66, .50); STONE = (.92, .89, .82); STONE2 = (.74, .71, .64); MUST = (.96, .74, .18); CORAL = (.95, .38, .33); LILA = (.66, .55, .86); INK = (.08, .11, .09)
WHITE = (1, 1, 1); DK = MOSS; PERU = (.85, .06, .14); ECU = (.13, .31, .68)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=MUST)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {0: [("¡Pero", 3.25)], 1: [("En", 2.35)], 2: [("Perú", 2.6), ("unas", 4.84)], 3: [("El", 1.78), ("¡Un", 4.08)], 4: [("¡Seis", 4.43), ("La", 5.68)], 5: [("Hoy,", 1.79)], 6: [("Te", .99), ("Y", 2.48), ("¡todos", 3.66)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=431, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 90, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("tiwintza", TOTAL + 0.1, W, H, P)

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
    """cartel = PLACA DE CEMENTO tipo mojón: losa gris piedra con techito de pirámide, franja mostaza a la izquierda, dos bulones; cae y rebota con polvito"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else min(1, (u / .22) ** 2) if u < .22 else 1; y = 240; x, w, h = 50, 980, 270
    sq = 0 if still else .07 * math.exp(-(u - .22) * 9) * math.sin((u - .22) * 30) if u > .22 else 0
    ctx.save(); ctx.translate(0, (1 - k) * -700); ctx.translate(540, y + h); ctx.scale(1 + sq * .5, 1 - sq); ctx.translate(-540, -(y + h))
    gq.rrect(ctx, x + 12, y + 16, w, h, 14); ctx.set_source_rgba(0, 0, 0, .42); ctx.fill()
    # techito
    ctx.new_path(); ctx.move_to(x + 40, y + 4); ctx.line_to(540, y - 46); ctx.line_to(x + w - 40, y + 4); ctx.close_path(); ctx.set_source_rgba(*STONE2, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    gq.rrect(ctx, x, y, w, h, 14); ctx.set_source_rgba(*STONE, 1); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 14); ctx.clip(); ctx.rectangle(x, y, 60, h); ctx.set_source_rgba(*MUST, 1); ctx.fill(); ctx.rectangle(x + 60, y, 18, h); ctx.set_source_rgba(*CORAL, 1); ctx.fill()
    for i in range(14): ctx.new_path(); ctx.arc(x + 120 + (i * 137) % 840, y + 30 + (i * 59) % 210, 3 + i % 3, 0, 6.3); ctx.set_source_rgba(*STONE2, .7); ctx.fill()
    ctx.restore()
    for bx in (x + w - 36,): 
        for by in (y + 34, y + h - 34): ctx.new_path(); ctx.arc(bx, by, 11, 0, 6.3); ctx.set_source_rgba(*STONE2, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke()
    gq.rrect(ctx, x, y, w, h, 14); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    st(ctx, l1, 565, y + 68 + s1 * .36 * .78, s1 * .78, INK, maxw=800)
    st(ctx, l2, 565, y + 184 + s2 * .36 * .85, s2 * .85, c2, maxw=820)
    ctx.restore()
    if not still and .2 < u < .8:
        q = (u - .2) / .6
        for i in range(10): ctx.new_path(); ctx.arc(540 + (i - 4.5) * 105 * (1 + q), y + h + 10 - 40 * q * (1 + i % 3 * .3), 18 * (1 - q) + .1, 0, 6.3); ctx.set_source_rgba(*STONE, .8 * (1 - q)); ctx.fill()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = ESTACA CON BANDERÍN: píldora con un banderín triangular a la izquierda y la estaca abajo"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 1.9); x = min(max(x, tw / 2 + 40), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    ctx.rectangle(x - 5, y0 + h - 4, 10, h * .55); ctx.set_source_rgba(.45, .3, .16, 1); ctx.fill()
    for dx, dy, c in ((5, 8, (0, 0, 0, .4)), (0, 0, (*fill, 1))): gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, h / 2); ctx.set_source_rgba(*c); ctx.fill()
    ctx.new_path(); ctx.move_to(x0 - 6, y0 + 4); ctx.line_to(x0 + size * .9, y0 + h / 2); ctx.line_to(x0 - 6, y0 + h - 4); ctx.close_path(); ctx.set_source_rgba(*CORAL, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, s, x + size * .2, y + size * 0.38, size, fg, maxw=tw - size * 1.5)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, STONE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "FRONTERAS RARAS DE LATINOAMÉRICA"; ctx.select_font_face(gq.FONT); ctx.set_font_size(32); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 120, tw, 54, 27); ctx.set_source_rgba(*MOSS, .92); ctx.fill_preserve(); ctx.set_source_rgba(*MUST, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 158, 32, STONE); ctx.restore()
# ---- transición LIANAS: columnas verdes con hojas que caen desde arriba, tapan y siguen hacia abajo
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .4
    if not -1 < u < 1: return
    for j in range(9):
        e = ease(min(1, max(0, (u + 1) / 2 * 1.25 - (j % 3) * .06 - (j * 7 % 5) * .02)))
        bot = -100 + e * (H * 2 + 300); top = bot - H - 300; x0 = j * W / 9 - 4; c = (MOSS, JADE, (.32, .55, .25))[(j + n) % 3]
        ctx.rectangle(x0, top, W / 9 + 8, bot - top); ctx.set_source_rgba(*c, 1); ctx.fill()
        for q in range(3):
            lx, ly = x0 + W / 18 + (q - 1) * 30, bot + 10 - q * 60
            ctx.save(); ctx.translate(lx, ly); ctx.rotate(.6 * (q - 1) + j); ctx.scale(1, .5); ctx.new_path(); ctx.arc(0, 0, 34, 0, 6.3); ctx.restore(); ctx.set_source_rgba(*(JADE if c != JADE else (.32, .55, .25)), 1); ctx.fill()
# ---- dentro de la frase: LLUVIA DE HOJAS que cruzan en diagonal
ADV = [MAN - .1, GUE - .1, SEIS - .1]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .7
        if not 0 < u < 1: continue
        for j in range(16):
            x = -200 + (j * 173) % 1400 + 900 * u; y = -150 + (j * 311) % 1900 * .6 + 1500 * u * (.7 + (j % 4) * .1)
            ctx.save(); ctx.translate(x, y); ctx.rotate(j + u * 6); ctx.scale(1, .45); ctx.new_path(); ctx.arc(0, 0, 40 + j % 3 * 14, 0, 6.3); ctx.restore(); ctx.set_source_rgba(*((JADE, MUST, (.32, .55, .25))[j % 3]), .85 * (1 - u * .5)); ctx.fill()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
TEND = S[6] + D[6] + .05
def cy_(y): return min(max(y, 640), 1330)

#OVERLAYS
def over0(ctx, t):
    if t < MAN - .1: slab(ctx, t, -1, "ECUADOR ES DUEÑO DE", "1 KM² EN PERÚ", 66, 124, still=True, c2=PERU)
    else: slab(ctx, t, MAN - .1, "¡PERO AHÍ", "NO MANDA!", 66, 150, c2=PERU)
    if t > .5 and t < MAN - .1: x, y = at("ecuador", t); poptag(ctx, t, .5, "ECUADOR", x + 40, cy_(y - 40), 44, MUST)
    if t > PER0: poptag(ctx, t, PER0, "TODO ALREDEDOR: PERÚ", 540, 1310, 48, CORAL)
    src(ctx, "Acta Presidencial de Brasilia, 26/10/1998 (PUCP, 2018; Primicias, 2023)", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < EN - .1: slab(ctx, t, a + .02, "SE LLAMA", "TIWINTZA", 62, 150, c2=(.14, .45, .3))
    else: slab(ctx, t, EN - .1, "GUERRA DEL CENEPA", str(round(1985 + 10 * ease(prog(t, EN, EN + 1.2)))), 60, 160, c2=PERU)
    if t > TIW: x, y = at("pin", t); poptag(ctx, t, TIW, "Tiwintza", x, cy_(y - 70), 46, MUST)
    if t > GUE: poptag(ctx, t, GUE, "UN MES DE GUERRA", 540, 1310, 48, CORAL)
    src(ctx, "Guerra del Cenepa: 26/1 al 28/2/1995 (Primicias, 26/1/2025) · mapa: Natural Earth", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < PDIO - .1: slab(ctx, t, a + .02, "LA PAZ, EN BRASILIA:", "1998", 62, 160)
    elif t < UNAS - .1: slab(ctx, t, PDIO - .1, "PERÚ LE DA", "LA PROPIEDAD", 66, 136, c2=PERU)
    else: slab(ctx, t, UNAS - .1, "1 KM² =", f"{cnt(t, UNAS, CAN + .4, 0, 140)} CANCHAS", 66, 136, c2=(.14, .45, .3))
    src(ctx, "1 km² ÷ cancha de 105 × 68 m ≈ 140 canchas (cálculo propio)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < SUE - .1: slab(ctx, t, a + .02, "PROPIEDAD", "≠ SOBERANÍA", 66, 136, c2=PERU)
    elif t < BEB - .1: slab(ctx, t, SUE - .1, "EL SUELO Y EL AIRE:", "DE PERÚ", 62, 160, c2=PERU)
    else: slab(ctx, t, BEB - .1, "UN BEBÉ QUE NAZCA AHÍ:", "¡PERUANO!", 58, 150, c2=PERU)
    if SUE < t < BEB - .2: poptag(ctx, t, SUE, "SUELO: PERÚ", 300, 1180, 46, CORAL)
    if AIR < t < BEB - .2: poptag(ctx, t, AIR, "AIRE: PERÚ", 780, 640, 46, CORAL)
    src(ctx, "Perú conserva la soberanía del terreno y de su espacio aéreo (PUCP; Revista CAP, UCE)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < KMU - .1: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150, c2=PERU)
    elif t < SEIS - .1: slab(ctx, t, KMU - .1, "EN ESE ÚNICO KM²:", f"{cnt(t, KMU, N852 + 1.2, 0, 852)} MINAS", 62, 136, c2=PERU)
    elif t < ULT - .1: slab(ctx, t, SEIS - .1, "¡6 MINAS", "POR CANCHA!", 66, 140, c2=PERU)
    else: slab(ctx, t, ULT - .1, "LA ÚLTIMA SALIÓ EN", str(round(1998 + 20 * ease(prog(t, ULT, A18)))), 60, 160, c2=(.14, .45, .3))
    if t > A18 - .2: x, y = at("f1", t); poptag(ctx, t, A18 - .2, "LA ÚLTIMA", 540, 1300, 48, MUST)
    src(ctx, "852 minas desactivadas en el km²; la última, el 23/10/2018 (El Universo)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < HOY - .1: slab(ctx, t, a + .02, "IBA A SER UN", "LUGAR DE MEMORIA", 62, 116)
    else: slab(ctx, t, HOY - .1, "HOY:", "CASI OLVIDADO", 66, 140, c2=(.45, .3, .6))
    src(ctx, "Primicias (Ecuador), 26/10/2023: \"el kilómetro cuadrado de Tiwintza está olvidado\"", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .02, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(JADE if on else CORAL), 1); ctx.fill_preserve(); ctx.set_source_rgba(*STONE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK if on else WHITE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(MUST if i % 2 else JADE), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*STONE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*JADE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1080, bounce(t, TOD), lambda: tag(ctx, "TODOS LOS DÍAS, UNA FRONTERA RARA", 540, 1080, 44, MUST))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿FUE UN", "BUEN TRATO?", 66, 140, c2=PERU)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, MUST, b=SEG - .05); follow(ctx, t)

BOOMS =  [(MAN, 9), (P["guerra"] + .1, 12), (P["acta"] + .5, 8), (P["suelo"], 7), (P["desmina"] + .1, 11), (P["cuna"] + .1, 6)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UNA FRONTERA RARA CADA DÍA", 540, 1330, 48, MUST))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "sweep_down")[j % 3], S[j] - .36, .26), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "tiwintza", "Tiwintza Ecuador en Peru",
           cut + [E("blip", .3, .2), E("pop", .5, .2), E("pop", PER0, .24)] + [E("click", PER0 + k * .12, .12) for k in range(1, 6)] + [E("thump", MAN - .1 + .22, .34), E("glitch", MAN, .16)]
           + [E("chime", S[1] + .3, .2), E("pop", TIW, .24), E("tick", EN, .14), E("boom", P["guerra"] + .1, .3), E("impact", GUE + .4, .2)]
           + [E("tape", S[2] + .1, .22), E("thump", S[2] + .5, .3), E("slide", PDIO, .2), E("sparkle", P["canchas"] + .1, .24)] + [E("tick", UNAS + k * .15, .1) for k in range(7)]
           + [E("click", S[3] + .1, .2), E("thump", SUE - .1 + .22, .3), E("chime", AIR, .2), E("pop", BEB, .24), E("sparkle", PRU, .24)]
           + [E("blip", S[4] + .1, .22)] + [E("pop", KMU + k * .25, .14) for k in range(6)] + [E("tick", N852 + k * .2, .1) for k in range(5)] + [E("thump", SEIS - .1 + .22, .3), E("whoosh", ULT - .1, .2) if False else E("swish", ULT - .1, .22), E("sparkle", A18 - .3, .3)]
           + [E("tape", S[5] + .2, .2), E("sweep_down", HOY - .2, .24), E("chime", OLV, .18)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="trap", seed=441,
           stills=[0.0, .7, 1.6, 2.6, MAN + .4, S[1] + .4, TIW + .4, EN + .5, GUE + .3, S[2] + .5, PDIO + .4, UNAS + .4, CAN + .4, S[3] + .4, SUE + .4, AIR + .5, BEB + .5, S[4] + .3, KMU + .5, N852 + .5, SEIS + .4, ULT + .5, A18 + .2, S[5] + .5, HOY + .5, OLV + .3, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, TOD + .5, TEND + .2, TEND + .9])
