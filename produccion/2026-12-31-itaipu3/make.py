"""Reel 31/12/2026 — Itaipú PARTE 2: el acuerdo vence hoy y 2027 arranca sin precio acordado. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "Año Nuevo eléctrico": azul noche, dorado, magenta fuego artificial, cian eléctrico, rojo Paraguay, verde Brasil, crema
NAVY = (.05, .07, .2); GOLD = (1, .82, .25); MAG = (1, .31, .58); CYAN = (.37, .94, 1); PYR = (.86, .17, .19); BRG = (.07, .62, .3); CREAM = (1, .97, .9); INK = (.06, .07, .14); DK = (.03, .04, .12)
YEL = GOLD; ORG = (1, .58, .18); GRN = (.13, .7, .42); FOAM = (.9, 1, .98); SLATE = (.2, .24, .38); RED = PYR; MET = (.8, .83, .9); MUST = GOLD
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=CYAN)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=671, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 30, 20); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("itaipu3", TOTAL + 0.1, W, H, P)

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
SIDES = {"py": ("PARAGUAY", PYR, CREAM), "br": ("BRASIL", BRG, CREAM), None: ("31/12/2026", MAG, CREAM)}
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=GOLD, side=None):
    """cartel = TABLERO LED DE CUENTA REGRESIVA: panel azul noche con borde de foquitos que se encienden en cadena, pestaña del país arriba; baja desde arriba y rebota"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf = SIDES[side]
    k = 1 if still else eout(min(1, u / .28)); dy = 0 if still else -(1 - k) * 420 + (0 if u > .6 else 18 * math.sin(min(u, .6) * 16) * math.exp(-u * 6))
    sc = 1 if still else 1 + .05 * math.exp(-u * 7) * math.sin(u * 25)
    ctx.save(); ctx.translate(540, y + h / 2 + dy); ctx.scale(sc, sc); ctx.translate(-540, -(y + h / 2))
    gq.rrect(ctx, x + 10, y + 16, w, h, 34); ctx.set_source_rgba(0, 0, 0, .5); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 34); ctx.set_source_rgba(*NAVY, .97); ctx.fill_preserve(); ctx.set_source_rgba(*tc, 1); ctx.set_line_width(8); ctx.stroke()
    n = 34; per = 2 * (w + h) - 80
    for i in range(n):
        q = i / n * per; px, py = x + 20, y + 20
        if q < w - 40: px += q
        elif q < w - 40 + h - 40: px += w - 40; py += q - (w - 40)
        elif q < 2 * (w - 40) + h - 40: px += w - 40 - (q - (w - 40) - (h - 40)); py += h - 40
        else: py += h - 40 - (q - 2 * (w - 40) - (h - 40))
        on = (i + int(t * 14)) % 3 == 0
        ctx.arc(px, py, 7 if on else 5, 0, 6.3); ctx.set_source_rgba(*(GOLD if on else (.45, .4, .25)), 1); ctx.fill()
    ctx.select_font_face(gq.FONT); ctx.set_font_size(30); tw = ctx.text_extents(lab)[4] + 44
    gq.rrect(ctx, 540 - tw / 2, y - 30, tw, 52, 14); ctx.set_source_rgba(*tc, 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(4); ctx.stroke(); st(ctx, lab, 540, y + 7, 30, tf, maxw=tw - 20)
    st(ctx, l1, 540, y + 96 + s1 * .36 * .95, s1 * .95, CREAM, maxw=860)
    st(ctx, l2, 540, y + 196 + s2 * .36 * .85, s2 * .85, c2, maxw=880)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un ENCHUFE"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, r = x0 + size * .85, size * .36; ic = INK if fill in (GOLD, CREAM, MET, CYAN) else CREAM
    gq.rrect(ctx, bx - r, y - r * .55, r * 1.5, r * 1.3, r * .3); ctx.set_source_rgba(*ic, 1); ctx.fill()
    for q in (-1, 1): ctx.rectangle(bx + r * .5, y + q * r * .35 - r * .1, r * .7, r * .22); ctx.fill()
    ctx.rectangle(bx - r * 1.6, y - r * .1, r * .7, r * .2); ctx.fill()
    st(ctx, s, x + size * .4, y + size * 0.38, size, fg, maxw=tw - size * 2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición CONFETI: una franja diagonal de serpentinas y papelitos de colores cruza y tapa el corte
CONF = [((i * 97) % 1800 - 900, (i * 211) % 3000 - 1500, (MAG, GOLD, CYAN, CREAM, PYR, BRG)[i % 6], (i * 37) % 6 * .5) for i in range(170)]
def trailT(ctx, t, tc, n):
    u = (t - tc) / .3
    if not -1 < u < 1: return
    ctx.save(); ctx.translate(540, 960); ctx.rotate(-.55 if n % 2 else .55); off = u * 2300
    ctx.rectangle(off - 820, -1600, 1640, 3200); ctx.set_source_rgba(*NAVY, .97); ctx.fill()
    for (cx, cy, col, r) in CONF:
        ctx.save(); ctx.translate(off + cx * .9, cy); ctx.rotate(r + u * 3); ctx.rectangle(-26, -12, 52, 24); ctx.set_source_rgba(*col, 1); ctx.fill(); ctx.restore()
    for q in (-1, 1): ctx.rectangle(off + q * 800 - 22, -1600, 44, 3200); ctx.set_source_rgba(*(MAG if q < 0 else CYAN), .95); ctx.fill()
    ctx.restore()
# ---- dentro de la frase: CHISPAS de bengala (rayos que salen y se apagan)
ADV = [BRA0, SIN, MIT, N87, VEN, RESP, P12, P19, Q500, BRA4, CADA, CUEN, DOB, FACT]
def pulse(ctx, t):
    for j, tc in enumerate(ADV):
        u = (t - tc) / .45
        if not 0 < u < 1: continue
        cx, cy = 540, 880; a = (1 - u) * .85; ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(16):
            ang = k * math.pi / 8 + j; r0 = 180 + 420 * eout(u); r1 = r0 + 90 * (1 - u)
            ctx.move_to(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0 * .9); ctx.line_to(cx + math.cos(ang) * r1, cy + math.sin(ang) * r1 * .9); ctx.set_source_rgba(*((GOLD, MAG, CYAN)[k % 3]), a); ctx.stroke()
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[7] + D[7] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))
def serie(ctx, t):
    if 3.3 < t < TEND:
        k = popk(t, 3.3); ctx.select_font_face(gq.FONT); ctx.set_font_size(30); s = "ITAIPÚ · PARTE 2"; tw = ctx.text_extents(s)[4] + 40
        gq.rrect(ctx, 540 - tw / 2, 150, tw, 50, 25); ctx.set_source_rgba(*INK, .85 * k); ctx.fill(); st(ctx, s, 540, 186, 30, GOLD, k)

def over0(ctx, t):
    if t < SIN - .15: slab(ctx, t, -1, "ITAIPÚ ARRANCA 2027…", "¡SIN PRECIO!", 66, 132, still=True, c2=GOLD)
    else: slab(ctx, t, SIN - .15, "BRASIL Y PARAGUAY PAGAN", "SIN PRECIO ACORDADO", 54, 104, still=True, c2=MAG)
    if t > BRA0 - .1: x, y = at("tA", t); poptag(ctx, t, BRA0 - .1, "BRASIL", x, cy_(y - 70), 44, BRG, CREAM)
    if t > PAR0 - .1: x, y = at("yA", t); poptag(ctx, t, PAR0 - .1, "PARAGUAY", x, cy_(y - 70), 44, PYR, CREAM)
    if t > MAN: x, y = at("calA", t); poptag(ctx, t, MAN, "MAÑANA", x - 40, cy_(y - 60), 38, GOLD)
    src(ctx, "Última Hora (Paraguay) 31/12/2026", popk(t, SIN))
def over1(ctx, t):
    a = S[1]
    if t < N87 - .3: slab(ctx, t, a + .02, "LA REPRESA ES", "MITAD Y MITAD", 62, 128, c2=GOLD)
    else: slab(ctx, t, N87 - .3, "LUZ DE PARAGUAY QUE DA ITAIPÚ:", f"{counter(0, 87, N87 - .1, N87 + 1.2, t)} %", 52, 150, side="py", c2=GOLD, still=True)
    if t > MIT + .2: x, y = at("itB", t); poptag(ctx, t, MIT + .2, "TRATADO DE 1973", x, cy_(y - 140), 38, CREAM, b=N87 - .2)
    src(ctx, "Tratado de Itaipú (1973) · RTP: 87 % del consumo de Paraguay en 2025", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < BRA2 - .2: slab(ctx, t, a + .02, "HOY, 31 DE DICIEMBRE:", "VENCE EL ACUERDO", 60, 112, c2=GOLD)
    else: slab(ctx, t, BRA2 - .2, "BRASIL, AL PEDIDO DE PY:", "SIN RESPUESTA PÚBLICA", 56, 100, side="br", c2=MAG, still=True)
    poptag(ctx, t, a + .3, "PARTE 1: EL PRECIO VENCÍA HOY", 540, 1330, 36, CYAN, INK, b=a + 2.2)
    if t > PED - .1: poptag(ctx, t, PED - .1, "PARAGUAY PIDIÓ SEGUIR 1 AÑO EN 19,28", 540, 1330, 36, GOLD)
    src(ctx, "Última Hora 31/12/2026 · ABC Color 15/12/2026", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < PAR3 - .2: slab(ctx, t, a + .02, "BRASIL PLANTEA BAJARLO A", "US$ 12,76", 56, 140, side="br", c2=(.35, 1, .55))
    else: slab(ctx, t, PAR3 - .2, "PARAGUAY PIDE SEGUIR EN", "US$ 19,28", 56, 140, side="py", c2=(1, .45, .45), still=True)
    if t > P12 + .5: x, y = at("twBR", t); poptag(ctx, t, P12 + .5, "−33,8 %", x, cy_(y - 60), 44, BRG, CREAM)
    poptag(ctx, t, a + .6, "POR KILOVATIO AL MES", 540, 1330, 38, CREAM, b=PAR3 - .2)
    if t > P19 + .3: poptag(ctx, t, P19 + .3, "EL PRECIO DE 2024–2026", 540, 1330, 38, GOLD)
    src(ctx, "ABC Color 15/12/2026 (Nota Técnica ANEEL 223/2026)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < BRA4 - .2:
        if t < Q500 - .2: slab(ctx, t, a + .02, "PARAGUAY DICE QUE EL", "PRECIO ALTO LE DEJA…", 56, 106, side="py", c2=GOLD)
        else: slab(ctx, t, Q500 - .2, "PARA OBRAS SOCIALES:", f"US$ {counter(0, 500, Q500, Q500 + 1.0, t)} M", 58, 140, side="py", c2=GOLD, still=True)
    else: slab(ctx, t, BRA4 - .2, "BRASIL:", "LA REPRESA YA ESTÁ PAGADA", 62, 96, side="br", c2=(.35, 1, .55))
    if t > PAG + .1: poptag(ctx, t, PAG + .1, "LA DEUDA DE LA OBRA SE SALDÓ EN 2023", 540, 1330, 36, CREAM)
    src(ctx, "Marco Riquelme (Última Hora 31/12/2026) · Gazeta do Povo 7/5/2024", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < CADA - .2: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "MIENTRAS TANTO…", 62, 124, c2=GOLD)
    elif t < CUEN - .2: slab(ctx, t, CADA - .2, "CADA PAÍS PAGA", "LO QUE CREE CORRECTO", 62, 100, c2=MAG, still=True)
    else: slab(ctx, t, CUEN - .2, "¿Y LA DIFERENCIA?", "LAS CUENTAS, DESPUÉS", 62, 100, c2=CYAN, still=True)
    if t > MIN - .1: poptag(ctx, t, MIN - .1, "MARCO RIQUELME, MINISTRO DE PARAGUAY", 540, 1330, 34, GOLD, b=CADA + .4)
    if t > PAGA + .2: x, y = at("rgPY", t); poptag(ctx, t, PAGA + .2, "PY: 19,28", x, cy_(y - 70), 40, PYR, CREAM)
    if t > PAGA + .55: x, y = at("rgBR", t); poptag(ctx, t, PAGA + .55, "BR: 12,76", x, cy_(y - 70), 40, BRG, CREAM)
    src(ctx, "Última Hora 31/12/2026", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < BAJE - .25: slab(ctx, t, a + .02, "PERO OJO: DESDE 2027", "CASI EL DOBLE DE POTENCIA", 60, 94, side="py", c2=GOLD)
    else: slab(ctx, t, BAJE - .25, "AUNQUE BAJE EL PRECIO,", "LA FACTURA SUBE", 58, 116, side="py", c2=MAG, still=True)
    if t > DOB + .3: poptag(ctx, t, DOB + .3, "MW-MES: 34.404 → 65.441 (+90 %)", 540, 1330, 38, CREAM, b=BAJE - .2)
    if t > FACT - .1: poptag(ctx, t, FACT - .1, f"US$ {counter(663, 835, FACT, FACT + 1.2, t)} M (ANTES 663 M)", 540, 1330, 38, GOLD)
    src(ctx, "ABC Color 15/12/2026 (cálculo con 12,76; entendimiento de 2024, punto 4)", popk(t, a + .4))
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
    if t > ENE - .2: scaled(ctx, 540, 1110, bounce(t, ENE - .2), lambda: tag(ctx, "EN ENERO TE CUENTO CÓMO TERMINA", 540, 1110, 44, YEL))
def over7(ctx, t):
    a = S[7]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿PRECIO AL COSTO", "O PLATA PARA PARAGUAY?", 62, 98, c2=GOLD)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=GOLD)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(SIN, 6), (FACT, 7)]
FS = [over0, over1, over2, over3, over4, over5, over6, over7]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): trailT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "PARTE 3: CUANDO HAYA PRECIO", 540, 1330, 44, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "tape", "slide", "glitch", "slide", "tape", "slide")[j - 1], S[j] - .36, .2), E("blip", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "itaipu3", "Itaipu arranca 2027 sin precio",
           cut + [E("sparkle", .05, .2), E("pop", .5, .16), E("pop", 1.3, .14), E("pop", 2.2, .14), E("click", MAN, .2), E("slide", MAN + .1, .18), E("pop", BRA0, .2), E("pop", PAR0, .2), E("glitch", SIN - .1, .16), E("impact", SIN, .18), E("pop", ACO, .14)]
           + [E("chime", MIT, .2)] + [E("tick", N87 + k * .05, .1) for k in range(18)] + [E("sparkle", N87 + 1.2, .2)]
           + [E("thump", VEN + .28, .3), E("tick", VEN + .7, .12), E("tick", VEN + 1.2, .12), E("pop", RESP, .22), E("blip", RESP + .4, .14), E("slide", PED, .22)]
           + [E("click", BAJ, .2), E("swish", BAJ + .2, .2), E("thump", BAJ + .7, .2), E("pop", P12 + .5, .22), E("slide", PAR3 - .2, .2), E("chime", P19 + .2, .2)]
           + [E("tick", Q500 + k * .06, .09) for k in range(16)] + [E("pop", OBR, .22), E("pop", OBR + .35, .22), E("swish", BRA4 - .3, .2), E("thump", PAG - .02, .3)]
           + [E("click", LOCO, .2), E("tape", CADA - .2, .16), E("chime", PAGA + .1, .24), E("chime", PAGA + .45, .2)] + [E("tick", PAGA + .2 + k * .1, .1) for k in range(8)] + [E("pop", CUEN - .2, .22)]
           + [E("glitch", OJO, .14)] + [E("thump", CONT - .6 + k * .1, .08) for k in range(0, 34, 4)] + [E("thump", DOB - .4 + k * .1, .08) for k in range(0, 65, 5)] + [E("impact", FACT - .3, .16)] + [E("tick", FACT + k * .07, .1) for k in range(12)]
           + [E("pop", COST, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", ENE - .2, .26), E("pop", TEND + .25, .26)],
           style="afro", seed=671,
           stills=[0.0, 1.0, 2.5, SIN + .4, S[1] + .5, MIT + .5, N87 + .6, N87 + 1.5, S[2] + .5, VEN + .5, RESP + .4, PED + .6, S[3] + .5, BAJ + .8, P12 + .7, P19 + .5, S[4] + .5, Q500 + .8, OBR + .5, PAG + .4, S[5] + .5, MIN + .3, PAGA + .8, CUEN + .4, S[6] + .5, CONT + .5, DOB + 1.2, FACT + .8, S[7] + .5, LEO + .4, SEGU + 1.3, TEND + .9])
