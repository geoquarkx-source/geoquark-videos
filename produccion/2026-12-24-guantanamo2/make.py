"""Reel 24/12/2026 — Guantánamo PARTE 2: EE.UU. manda cientos de marines a la base que le alquila a Cuba. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "camuflaje y radar": oliva, arena, verde noche, rojo alerta, cian radar, crema
NAV = (.06, .13, .11); OLI = (.37, .42, .2); SAN = (.86, .75, .52); CRE = (1, .97, .9); YEL = (.98, .82, .25); RED = (.9, .2, .25); CYA = (.25, .85, .92); INK = (.07, .09, .1)
WHITE = (1, 1, 1); DK = (.03, .08, .07); ORG = CYA; SKY = CYA; STE = SAN; FOR = (.2, .6, .35)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=CYA)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {0: [("manda", 0.99)], 2: [("rescates,", 3.13)], 3: [("llegan", 1.81)], 4: [("rutina.", 1.24), ("Cuba", 2.18)], 5: [("En", .78), ("Y", 4.55)], 6: [("Y", 2.81)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=481, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (60, 120, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("guantanamo2", TOTAL + 0.1, W, H, P)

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
def slab(ctx, t, a, l1, l2, s1=66, s2=124, b=None, still=False, c2=CRE):
    """cartel = PANTALLA TÁCTICA: panel verde noche con grilla, esquinas de mira cian, barrido de radar; entra con un escaneo de arriba hacia abajo"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else eout(min(1, u / .32)); y = 230; x, w, h = 50, 980, 280
    ctx.save(); ctx.translate(0, 4 * math.sin(t * 1.3))
    gq.rrect(ctx, x + 12, y + 14, w, h, 18); ctx.set_source_rgba(0, 0, 0, .4 * k); ctx.fill()
    ctx.save(); ctx.rectangle(0, y - 10, W, (h + 30) * k); ctx.clip()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, .07, .16, .14, .96); g.add_color_stop_rgba(1, .03, .09, .08, .96)
    gq.rrect(ctx, x, y, w, h, 18); ctx.set_source(g); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 18); ctx.clip(); ctx.set_line_width(1.5); ctx.set_source_rgba(*CYA, .14)
    for i in range(1, 22): ctx.move_to(x + i * 46, y); ctx.line_to(x + i * 46, y + h)
    for j in range(1, 7): ctx.move_to(x, y + j * 42); ctx.line_to(x + w, y + j * 42)
    ctx.stroke(); sx = x + ((t * 420) % (w + 200)) - 100; gr = cairo.LinearGradient(sx - 160, 0, sx, 0); gr.add_color_stop_rgba(0, *CYA, 0); gr.add_color_stop_rgba(1, *CYA, .22)
    ctx.rectangle(sx - 160, y, 160, h); ctx.set_source(gr); ctx.fill(); ctx.move_to(sx, y); ctx.line_to(sx, y + h); ctx.set_source_rgba(*CYA, .5); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
    gq.rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*OLI, 1); ctx.set_line_width(6); ctx.stroke()
    for cx, cy, dx, dy in ((x + 14, y + 14, 1, 1), (x + w - 14, y + 14, -1, 1), (x + 14, y + h - 14, 1, -1), (x + w - 14, y + h - 14, -1, -1)):
        ctx.move_to(cx, cy + dy * 46); ctx.line_to(cx, cy); ctx.line_to(cx + dx * 46, cy); ctx.set_source_rgba(*CYA, 1); ctx.set_line_width(8); ctx.stroke()
    if not still and u < .34: ly = y + (h + 20) * k; ctx.rectangle(x, ly - 6, w, 6); ctx.set_source_rgba(*CYA, .9); ctx.fill()
    ctx.arc(x + w - 60, y + 40, 9, 0, 6.3); ctx.set_source_rgba(*RED, .5 + .5 * (math.sin(t * 9) > 0)); ctx.fill()
    st(ctx, l1, 540, y + 96 + s1 * .36 * .78, s1 * .78, CYA, maxw=860)
    st(ctx, l2, 540, y + 205 + s2 * .36 * .78, s2 * .78, c2, maxw=880)
    ctx.restore(); ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = CINTA MILITAR: banda con galones (chevrons) a la izquierda y dos remaches"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.4); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for dx, dy, c in ((5, 8, (0, 0, 0, .4)), (0, 0, (*fill, 1))): gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, 10); ctx.set_source_rgba(*c); ctx.fill()
    for k in range(2):
        cx0 = x0 + size * .45 + k * size * .38; ctx.move_to(cx0, y0 + h * .25); ctx.line_to(cx0 + size * .32, y); ctx.line_to(cx0, y0 + h * .75); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(size * .14); ctx.stroke()
    for rx in (x0 + tw - 14,): 
        for ry in (y0 + 12, y0 + h - 12): ctx.arc(rx, ry, 4, 0, 6.3); ctx.set_source_rgba(*INK, .7); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, 10); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, s, x + size * .45, y + size * 0.38, size, fg, maxw=tw - size * 1.8)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "GUANTÁNAMO · PARTE 2"; ctx.select_font_face(gq.FONT); ctx.set_font_size(36); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 10); ctx.set_source_rgba(*NAV, .94); ctx.fill_preserve(); ctx.set_source_rgba(*CYA, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 173, 36, CRE); ctx.restore()
# ---- transición CAMUFLAJE: manchas gigantes oliva/arena/verde/café que cruzan en diagonal
CAMO = [(i, (OLI, SAN, (.18, .26, .14), (.45, .33, .2))[i % 4]) for i in range(14)]
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .42
    if not -1 < u < 1: return
    for i, col in CAMO:
        bx = (i * 397) % 1300 - 110 + (u * 2300 if n % 2 else -u * 2300); by = (i * 571) % 2100 - 100 + (u * 900 if n % 2 else -u * 900)
        ctx.save(); ctx.translate(bx, by); ctx.rotate(i * .7); ctx.scale(1.6, 1)
        ctx.move_to(260, 0)
        for k in range(1, 9): a_ = k * 6.283 / 8; r = 260 * (0.75 + .3 * math.sin(i * 3 + k * 2.1)); ctx.line_to(math.cos(a_) * r, math.sin(a_) * r)
        ctx.close_path(); ctx.restore(); ctx.set_source_rgba(*col, 1); ctx.fill()
# ---- corte dentro de la frase: PING DE RADAR (anillos cian)
ADV = [MAR - .1, ALQ - .2, RES - .1, INT - .1, EVA - .1, MAI - .2, CU - .2, NEG - .2, MIL3 - .2, ENE - .2]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .5
        if not 0 < u < 1: continue
        for k in range(3):
            r = 80 + 900 * eout(max(0, u - k * .12)); ctx.new_path(); ctx.arc(540, 960, r, 0, 6.3); ctx.set_source_rgba(*CYA, .5 * (1 - u)); ctx.set_line_width(10 * (1 - u) + 2); ctx.stroke()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
TEND = S[6] + D[6] + .05

def cy_(y): return min(max(y, 640), 1330)
TEND = S[6] + D[6] + .05

#OVERLAYS
def over0(ctx, t):
    if t < ALQ - .2: slab(ctx, t, -1, "GUANTÁNAMO, CUBA:", "¿LLEGAN LOS MARINES?", 62, 112, still=True, c2=YEL)
    else: slab(ctx, t, ALQ - .2, "UNA BASE QUE EE.UU.", "¡LE ALQUILA A CUBA!", 60, 112, c2=YEL)
    if MAR < t < ALQ - .2: x, y = at("lc", t); poptag(ctx, t, MAR, "CIENTOS DE MARINES", x, cy_(y - 70), 46, SAN)
    src(ctx, "The New York Times, 22/12/2026 · Comando Sur, 21/12/2026", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < COB - .2: slab(ctx, t, a + .02, "GUANTÁNAMO:", "BASE DE EE.UU. EN CUBA", 62, 100)
    else: slab(ctx, t, COB - .2, "UN ALQUILER", "QUE CUBA NO COBRA", 62, 116, c2=YEL)
    poptag(ctx, t, a + .4, "PARTE 1: 17/12", 540, 1330, 44, CYA, b=COB - .2)
    if t > COB + .3: poptag(ctx, t, COB + .3, "≈ US$ 4.085 POR AÑO", 540, 1330, 44, SAN)
    src(ctx, "Tratado de 1934 · Cuba cobró un solo cheque, en 1959", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < RES - .2: slab(ctx, t, a + .02, "COMANDO SUR:", "EJERCICIOS ANFIBIOS", 62, 112)
    else: slab(ctx, t, RES - .2, "CERCA DE LA BASE", "3 ENTRENAMIENTOS", 60, 124, c2=YEL)
    for tt, n, lab, b in ((RES, "heli", "RESCATE", INT - .2), (INT, "pat", "INTERCEPCIÓN", EVA - .3), (EVA, "str", "EVACUACIÓN DE HERIDOS", 1e9)):
        if tt < t < b: x, y = at(n, t); poptag(ctx, t, tt, lab, x, cy_(y - 60), 46, SAN)
    src(ctx, "Comando Sur vía Reuters y CNN, 21–22/12/2026", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < MAI - .2: slab(ctx, t, a + .02, "SEGÚN EL NEW YORK TIMES:", "CIENTOS DE MARINES", 56, 120, c2=YEL)
    else: slab(ctx, t, MAI - .2, "POR MAR Y AIRE", "1 MES DE ENTRENAMIENTO", 60, 96)
    if FUE < t < MAI - .2: poptag(ctx, t, FUE, "+ FUERZAS ESPECIALES", 540, 1330, 46, SAN)
    if t > MAI + .5: x, y = at("drone", t); poptag(ctx, t, MAI + .5, "+ UN DRON NAVAL", x, cy_(y - 60), 42, CYA)
    src(ctx, "The New York Times, 22/12/2026 (vía CubaNet)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < CU - .2: slab(ctx, t, a + .02, "EL PENTÁGONO:", "«ES RUTINA»", 62, 140)
    elif t < NEG - .2: slab(ctx, t, CU - .2, "CUBA: MÁS VUELOS", "ESPÍA TODO EL AÑO", 60, 116, c2=YEL)
    else: slab(ctx, t, NEG - .2, "PERO NEGOCIA…", "«SIN PRESIÓN»", 62, 130, c2=YEL)
    if VUE + .3 < t < NEG - .2: poptag(ctx, t, VUE + .3, "DRONES MQ-4C Y AVIONES RC-135", 540, 1330, 40, SAN)
    s = "Pentágono vía NYT, 22/12" if t < CU - .2 else "Gral. Roberto Legrá, Asamblea Nacional, 17/12/2026" if t < NEG - .2 else "Díaz-Canel, diciembre de 2026 (vía El Observador)"
    src(ctx, s, popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < MIL3 - .3: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150, c2=YEL)
    elif t < ENE - .2: slab(ctx, t, MIL3 - .3, "ADENTRO DE CUBA:", f"≈ {cnt(t, MIL3 - .2, MIL3 + 1.2, 0, 3000)} MILITARES", 60, 116, c2=YEL)
    else: slab(ctx, t, ENE - .2, "DEMÓCRATAS, EN ENERO:", "BLOQUEAR LA PLATA", 58, 116, c2=YEL)
    if MIL3 + 1.3 < t < ENE - .2: poptag(ctx, t, MIL3 + 1.3, "DE EE.UU., EN LA BASE", 540, 1330, 44, SAN)
    if t > BLO + .5: poptag(ctx, t, BLO + .5, "PARA UNA GUERRA CON CUBA", 540, 1330, 44, SAN)
    src(ctx, "ABC News vía Reuters, 22/12 · Rep. Gregory Meeks (El Observador, 22/12/2026)" if t > ENE - .2 else "≈3.000 militares, ≈6.000 personas en total (ABC News vía Reuters)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(FOR if on else CYA), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CRE if on else INK, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); hx_, hy_ = 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62
            ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(i); ctx.rectangle(-14 * q, -18 * q, 28 * q + .1, 36 * q + .1); ctx.set_source_rgba(*(CYA, SAN, YEL)[i % 3], q); ctx.fill(); ctx.restore()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*OLI, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1110, bounce(t, TOD), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1110, 44, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿RUTINA", "O ALGO MÁS?", 64, 130, c2=YEL)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, CYA, b=SEG - .05); follow(ctx, t)

BOOMS = [(P["ramp"] + .45, 10), (P["stamp"] + .25, 6), (P["rut"] + .25, 6), (P["cap"] + .6, 10)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "MAÑANA, OTRO CONFLICTO", 540, 1330, 46, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "tape", "swish", "slide", "tape")[j - 1], S[j] - .36, .24), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "guantanamo2", "Guantanamo parte 2 marines",
           cut + [E("blip", .25, .2), E("riser_short", P["ramp"] - .7, .2), E("impact", P["ramp"] + .45, .34), E("pop", MAR, .2), E("thump", P["chk"] + .3, .26)]
           + [E("click", S[1] + .4, .2), E("swish", P["rc"] + .2, .2), E("glitch", P["stamp"], .22), E("pop", COB + .3, .2)]
           + [E("blip", S[2] + .3, .2), E("sparkle", RES, .2), E("chime", INT, .2), E("pop", EVA, .22)]
           + [E("click", S[3] + .4, .2), E("swish", P["plane"] + 1.5, .22), E("pop", FUE, .2), E("slide", MAI, .22), E("chime", MAI + .5, .2)]
           + [E("click", S[4] + .3, .2), E("thump", P["rut"] + .25, .3), E("swish", CU, .2), E("glitch", VUE + .3, .2), E("sparkle", NEG, .22)]
           + [E("glitch", LOC, .22), E("riser_short", MIL3 - .9, .2)] + [E("tick", MIL3 - .2 + k * .12, .12) for k in range(12)] + [E("chime", MIL3 + 1.3, .2), E("gong", P["cap"] + .6, .22), E("pop", ENE, .24), E("pop", BLO + .5, .22)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="synthwave", seed=481,
           stills=[0.0, .7, 1.6, 2.6, ALQ + .3, S[1] + .4, S[1] + 2.5, COB + .5, S[2] + .5, RES + .5, INT + .5, EVA + .6, S[3] + .5, FUE + .4, MAI + .7, S[4] + .4, RUT + .5, CU + .6, VUE + .7, NEG + .5, S[5] + .4, MIL3 + .5, MIL3 + 1.6, ENE + .4, BLO + .9, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, TOD + .5, TEND + .2, TEND + .9])
