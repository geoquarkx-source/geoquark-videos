"""Reel 25/12/2026 — Beagle 1978, PARTE 1: la Navidad en que Argentina y Chile casi van a la guerra. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "Navidad en el Beagle": azul noche polar, rojo Navidad, verde abeto, dorado, nieve, papel de telegrama
NAV = (.06, .12, .26); RED = (.85, .2, .25); FIR = (.12, .5, .31); GOLD = (.96, .76, .3); SNOW = (.96, .97, .99); PAP = (1, .97, .88); INK = (.08, .08, .12)
WHITE = (1, 1, 1); DK = (.03, .05, .12); CYA = (.37, .9, 1)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=GOLD)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=511, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 40, 20); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("beagle", TOTAL + 0.1, W, H, P)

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
BC = [(1, .3, .3), GOLD, CYA, (.5, 1, .5)]
def garland(ctx, x0, x1, y, t, n=13, sag=18):
    """guirnalda de luces de Navidad: cable que cuelga y lamparitas que titilan"""
    ctx.new_path(); seg = (x1 - x0) / (n - 1)
    for i in range(n - 1):
        xa = x0 + i * seg; ctx.move_to(xa, y); ctx.curve_to(xa + seg * .3, y + sag, xa + seg * .7, y + sag, xa + seg, y)
    ctx.set_source_rgba(.1, .25, .15, 1); ctx.set_line_width(5); ctx.stroke()
    for i in range(n - 1):
        bx = x0 + i * seg + seg / 2; by = y + sag * .75; on = math.sin(t * 6 + i * 1.7) > -.2; c = BC[i % 4]
        if on: ctx.arc(bx, by + 16, 22, 0, 6.3); ctx.set_source_rgba(*c, .35); ctx.fill()
        ctx.save(); ctx.translate(bx, by + 14); ctx.scale(1, 1.35); ctx.arc(0, 0, 11, 0, 6.3); ctx.restore(); ctx.set_source_rgba(*(c if on else tuple(v * .45 for v in c)), 1); ctx.fill()
        ctx.rectangle(bx - 6, by - 2, 12, 8); ctx.set_source_rgba(.6, .6, .55, 1); ctx.fill()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=RED):
    """cartel = TELEGRAMA de 1978 (papel con franja azul y sello) con una guirnalda de luces arriba; baja desenrollándose"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 232, 980, 280
    k = 1 if still else eout(min(1, u / .28)); hh = h * k
    ctx.save(); ctx.translate(0, 3 * math.sin(t * 1.3))
    gq.rrect(ctx, x + 12, y + 14, w, hh, 12); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    ctx.save(); ctx.rectangle(x - 20, y - 40, w + 40, hh + 40); ctx.clip()
    gq.rrect(ctx, x, y, w, h, 12); ctx.set_source_rgba(*PAP, .98); ctx.fill()
    ctx.rectangle(x, y + 8, w, 40); ctx.set_source_rgba(*NAV, 1); ctx.fill()
    st(ctx, "TELEGRAMA · URGENTE", x + 30, y + 40, 28, GOLD, font=gq.FONT2, anchor="l", maxw=500)
    for i in range(12): ctx.rectangle(x + 600 + i * 30, y + 22, 18, 12); ctx.set_source_rgba(*(RED if i % 2 else SNOW), 1); ctx.fill()
    for i in range(3): ctx.rectangle(x + 40, y + h - 26 - i * 0, w - 80, 2); ctx.set_source_rgba(*NAV, .15); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 12); ctx.set_source_rgba(*NAV, 1); ctx.set_line_width(6); ctx.stroke()
    st(ctx, l1, 540, y + 108 + s1 * .36 * .95, s1 * .95, INK, maxw=880)
    st(ctx, l2, 540, y + 212 + s2 * .36 * .9, s2 * .9, c2, maxw=900)
    ctx.restore()
    if k > .6: garland(ctx, x - 10, x + w + 10, y - 34, t)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = ADORNO: píldora con una bolita de Navidad colgando a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.4); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, by = x0 + size * .85, y; ctx.arc(bx, by, size * .38, 0, 6.3); ctx.set_source_rgba(*(RED if fill != RED else GOLD), 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(bx - size * .12, by - size * .12, size * .1, 0, 6.3); ctx.set_source_rgba(1, 1, 1, .8); ctx.fill()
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
    s = "BEAGLE 1978 · PARTE 1"; ctx.select_font_face(gq.FONT); ctx.set_font_size(36); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*RED, .95); ctx.fill_preserve(); ctx.set_source_rgba(*SNOW, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 173, 36, SNOW); ctx.restore()
# ---- transición RELOJ: barrido radial como una aguja de reloj (azul noche con copos), tapa y destapa
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .36
    if not -1 < u < 1: return
    a0 = -math.pi / 2; R = 1400
    ctx.save(); ctx.new_path(); ctx.move_to(540, 960)
    if u < 0: ctx.arc(540, 960, R, a0, a0 + 2 * math.pi * (1 + u))
    else: ctx.arc(540, 960, R, a0 + 2 * math.pi * u, a0 + 2 * math.pi)
    ctx.close_path(); ctx.set_source_rgba(*(NAV if n % 2 else (.5, .1, .14)), 1); ctx.fill_preserve(); ctx.clip()
    for i in range(26):
        fx, fy = (i * 397) % 1080, (i * 613 + t * 160) % 1920; ctx.arc(fx, fy, 6 + (i % 3) * 4, 0, 6.3); ctx.set_source_rgba(*SNOW, .8); ctx.fill()
    ctx.restore()
    ang = a0 + 2 * math.pi * (1 + u if u < 0 else u)
    ctx.move_to(540, 960); ctx.line_to(540 + math.cos(ang) * R, 960 + math.sin(ang) * R); ctx.set_source_rgba(*GOLD, 1); ctx.set_line_width(26); ctx.stroke()
    ctx.arc(540, 960, 40, 0, 6.3); ctx.set_source_rgba(*GOLD, 1); ctx.fill()
# ---- corte dentro de la frase: COPOS que estallan desde el centro
ADV = [ARG - .1, BEA - .2, PIC - .2, ACE - .2, JUN - .2, NUL - .1, ISL - .2, MED - .2, POS - .2, V22 - .2, VUE - .2, VAT - .2]
def flake(ctx, x, y, r, a, al):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    for i in range(6):
        ctx.rotate(math.pi / 3); ctx.move_to(0, 0); ctx.line_to(r, 0); ctx.move_to(r * .55, 0); ctx.line_to(r * .8, r * .2); ctx.move_to(r * .55, 0); ctx.line_to(r * .8, -r * .2)
    ctx.set_source_rgba(*SNOW, al); ctx.set_line_width(max(2, r * .09)); ctx.stroke(); ctx.restore()
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for k in range(10):
            a = k * .628 + tc; r = 120 + 760 * eout(u); flake(ctx, 540 + math.cos(a) * r, 960 + math.sin(a) * r * 1.3, 34 + 20 * (k % 3), u * 3 + k, (1 - u) * .85)
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[6] + D[6] + .05

def over0(ctx, t):
    slab(ctx, t, -1, "ARGENTINA Y CHILE, NAVIDAD DE 1978:", "¡A HORAS DE LA GUERRA!", 54, 112, still=True)
    if t > ARG - .05: x, y = at("hA", t); poptag(ctx, t, ARG - .05, "ARGENTINA", x, cy_(y - 40), 44, (.55, .8, .97))
    if t > CHI - .05: x, y = at("pA", t); poptag(ctx, t, CHI - .05, "CHILE", x, cy_(y - 40), 44, SNOW)
    poptag(ctx, t, 1.0, "VIDELA vs. PINOCHET · DOS DICTADURAS", 540, 1330, 40, GOLD)
    src(ctx, "BioBioChile, 21/12/2018 · Wikipedia: Operación Soberanía", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < BEA - .25: slab(ctx, t, a + .02, "¿POR QUÉ? POR", "3 ISLAS CHIQUITAS", 62, 116)
    elif t < PIC - .2: slab(ctx, t, BEA - .25, "EN LA BOCA DEL", "CANAL BEAGLE", 62, 124, c2=NAV)
    else: slab(ctx, t, PIC - .2, "LAS TRES ISLAS:", "PICTON, LENNOX Y NUEVA", 62, 100)
    if BEA < t < PIC - .3: x, y = at("bea", t); poptag(ctx, t, BEA, "CANAL BEAGLE", x, cy_(y - 50), 42, CYA)
    for tt, n, lab, dy in ((PIC, "pic", "PICTON", -70), (LEN, "len", "LENNOX", 70), (NUE, "nue", "NUEVA", -130)):
        if t > tt + .05: x, y = at(n, t); poptag(ctx, t, tt + .05, lab, x + (120 if n == "nue" else -60), cy_(y + dy), 42, GOLD)
    src(ctx, "Wikipedia: Beagle Channel arbitration · Conflicto del Beagle", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < ACE - .2: slab(ctx, t, a + .02, "1977: UN ARBITRAJE", "SE LAS DIO A CHILE", 62, 112, c2=FIR)
    elif t < JUN - .2: slab(ctx, t, ACE - .2, "CHILE:", "LO ACEPTÓ", 62, 130, c2=FIR)
    elif t < ERR - .2: slab(ctx, t, JUN - .2, "JUNTA MILITAR ARGENTINA, 1978:", "¡ES NULO!", 54, 140)
    else: slab(ctx, t, ERR - .2, "DIJO QUE TENÍA", "ERRORES", 62, 140)
    poptag(ctx, t, ARB, "5 JUECES · CORONA BRITÁNICA", 540, 1330, 42, GOLD, b=ACE - .2)
    poptag(ctx, t, NUL + .3, "25 DE ENERO DE 1978", 540, 1330, 42, GOLD)
    src(ctx, "Laudo del 22/5/1977 y nulidad del 25/1/1978 (Wikipedia; BioBioChile)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < ISL - .35: slab(ctx, t, a + .02, "15 DE DICIEMBRE DE 1978:", "VIDELA FIRMÓ LA ORDEN", 56, 104)
    elif t < MED - .2: slab(ctx, t, ISL - .35, "PRIMERO:", "LAS ISLAS", 62, 136)
    else: slab(ctx, t, MED - .2, "Y A LA MEDIANOCHE:", "CHILE CONTINENTAL", 62, 112)
    if t > P["ar1"] + .3: x, y = at("pic", t); poptag(ctx, t, P["ar1"] + .3, "ISLAS · 22 HS", x - 80, cy_(y - 70), 40, GOLD)
    if t > MED + .3: x, y = at("pa", t); poptag(ctx, t, MED + .3, "PUNTA ARENAS · 0 HS", x + 60, cy_(y + 70), 40, SNOW)
    if t > CON + .3: x, y = at("pn", t); poptag(ctx, t, CON + .3, "PUERTO NATALES", x + 80, cy_(y - 70), 40, SNOW)
    src(ctx, "Plan del 22/12/1978 según Wikipedia (Operation Soberanía)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < DIA - .3: slab(ctx, t, a + .02, "UNA TORMENTA TREMENDA:", "ATAQUE POSTERGADO", 58, 112)
    else: slab(ctx, t, DIA - .3, "DEL 21 DE DICIEMBRE", "AL 22", 60, 140, c2=NAV)
    poptag(ctx, t, a + .6, "ERA EL 21 DIC · 4:30", 540, 1330, 42, GOLD, b=DIA - .3)
    src(ctx, "Wikipedia: Operación Soberanía", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < V22 - .1: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150)
    elif t < VUE - .4: slab(ctx, t, V22 - .1, "22 DE DICIEMBRE:", "LA FLOTA, EN EL MAR", 62, 108, c2=NAV)
    else: slab(ctx, t, VUE - .4, "A HORAS DEL DESEMBARCO…", "¡DIO LA VUELTA!", 56, 130)
    if FLO < t < VUE - .4: x, y = at("shF", t); poptag(ctx, t, FLO, "FLOTA ARGENTINA", x, cy_(y - 60), 42, (.55, .8, .97))
    src(ctx, "BioBioChile, 21/12/2018 · Wikipedia: Operación Soberanía", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(FIR if on else RED), 1); ctx.fill_preserve(); ctx.set_source_rgba(*SNOW, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, SNOW, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14):
            a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); hx_, hy_ = 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62
            flake(ctx, hx_, hy_, 30 * q + .1, i, q)
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*SNOW, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*RED, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > MAN: scaled(ctx, 540, 1110, bounce(t, MAN), lambda: tag(ctx, "MAÑANA, LA PARTE 2", 540, 1110, 44, GOLD))
def over6(ctx, t):
    a = S[6]
    if t < SAB - .2: slab(ctx, t, a + .02, "ESE DÍA LLEGÓ UN MENSAJE", "DESDE EL VATICANO", 58, 112, c2=NAV)
    elif t < SEG - .05: slab(ctx, t, SAB - .2, "¿SABÍAS QUE ESTUVIERON", "TAN CERCA?", 58, 140)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    if VAT + .3 < t < LEO - .1: x, y = at("dvF", t); poptag(ctx, t, VAT + .3, "¿QUÉ PASÓ? PARTE 2", x, cy_(y + 120), 42, GOLD)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, GOLD, b=SEG - .05); follow(ctx, t)
    src(ctx, "El papa Juan Pablo II envió al cardenal Samoré (Wikipedia; BioBioChile)", popk(t, a + .4, SAB - .1))

BOOMS = [(P["nul"] + .2, 10), (P["bolt"], 12), (P["turn"] + .2, 6)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "MAÑANA, LA PARTE 2", 540, 1330, 46, GOLD))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "tape", "swish", "slide", "tape")[j - 1], S[j] - .36, .24), E("tick", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "beagle", "Beagle 1978 parte 1",
           cut + [E("chime", .15, .2)] + [E("tick", .5 + k * .5, .1) for k in range(8)] + [E("pop", ARG, .22), E("pop", CHI, .22), E("thump", GUE, .3)]
           + [E("blip", TRES, .2), E("sparkle", BEA, .2), E("thump", PIC + .05, .24), E("thump", LEN + .05, .22), E("thump", NUE + .05, .24)]
           + [E("click", ARB, .2), E("slide", DIO, .22), E("chime", ACE, .24), E("glitch", JUN, .2), E("impact", P["nul"] + .15, .34), E("pop", ERR, .2), E("pop", ERR + .12, .18), E("pop", ERR + .24, .2)]
           + [E("tape", VID, .2), E("sparkle", ORD, .2), E("swish", P["ar1"], .22), E("riser_short", MED - .5, .2), E("boom", MED + .2, .3), E("thump", CON + .3, .24)]
           + [E("boom", P["bolt"], .42), E("glitch", POS, .2), E("slide", P["flip"], .24)]
           + [E("glitch", LOC, .22), E("blip", V22, .2), E("riser_short", VUE - 1.0, .22), E("sweep_down", VUE, .26), E("thump", VUE + .4, .2)]
           + [E("sparkle", VAT, .26), E("chime", VAT + .3, .2), E("pop", SAB, .22), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", MAN, .26), E("pop", TEND + .25, .26)],
           style="cinematic", seed=511,
           stills=[0.0, 1.2, 2.6, 3.6, S[1] + .4, BEA + .4, PIC + .4, NUE + .5, S[2] + .5, DIO + .6, ACE + .4, JUN + .8, NUL + .4, ERR + .5, S[3] + .5, ORD + .3, ISL + .4, MED + .5, CON + .5, S[4] + .5, TOR + .3, DIA + .4, S[5] + .4, V22 + .5, FLO + .6, VUE + .3, S[6] + .5, VAT + .5, SAB + .5, LEO + .4, SEG + .5, SEG + 1.3, TEND + .2, TEND + .9])
