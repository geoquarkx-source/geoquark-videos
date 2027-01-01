"""Reel 01/01/2027 — El submarino nuclear de Brasil (Álvaro Alberto). PARTE 2 de "Submarinos de Sudamérica". Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "Cherenkov": azul abismo, azul Cherenkov, verde Brasil, amarillo, grafito, blanco
OCE = (.03, .1, .2); BRG = (0, .61, .23); YEL = (1, .82, .12); SKY = (.23, .84, 1); CORAL = (1, .35, .35); CREAM = (.97, .98, 1); INK = (.06, .09, .14); DK = (.02, .05, .1)
TEAL = (.11, .13, .17); SON = (.23, .84, 1); ORG = (1, .54, .12); GRN = (.13, .63, .42); FOAM = (.9, 1, .98); SLATE = (.2, .24, .32); RED = (.85, .2, .25); MET = (.55, .6, .68); USB = (.24, .23, .43)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=SKY)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=711, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (170, 120, 50); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("subnuclear", TOTAL + 0.1, W, H, P)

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
SIDES = {"us": ("EE.UU.", USB, CREAM), "br": ("BRASIL", BRG, CREAM), "fr": ("FRANCIA", (0, .33, .64), CREAM), None: ("SUBMARINOS", YEL, INK)}
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=YEL, side=None):
    """cartel = PANEL DE REACTOR: grafito con franja de peligro amarilla/negra abajo, medidor de aguja a la derecha y luz azul Cherenkov que late; baja desde arriba y se traba"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf = SIDES[side]
    k = 1 if still else eout(min(1, u / .3)); dy = 0 if still else -(1 - k) * 300; rot = 0 if still else .03 * math.exp(-u * 5) * math.sin(u * 14)
    ctx.save(); ctx.translate(540, y + h / 2 + dy); ctx.rotate(rot); ctx.translate(-540, -(y + h / 2))
    gq.rrect(ctx, x + 10, y + 16, w, h, 26); ctx.set_source_rgba(0, 0, 0, .5); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*TEAL, .97); ctx.fill_preserve(); ctx.set_source_rgba(*SKY, .55 + .35 * math.sin(t * 5) ** 2); ctx.set_line_width(8); ctx.stroke()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 26); ctx.clip()
    for i in range(-2, 26): ctx.move_to(x + i * 44, y + h); ctx.line_to(x + i * 44 + 22, y + h); ctx.line_to(x + i * 44 + 44, y + h - 22); ctx.line_to(x + i * 44 + 22, y + h - 22); ctx.close_path(); ctx.set_source_rgba(*YEL, .9); ctx.fill()
    gx, gy = x + w - 70, y + 70; ctx.arc(gx, gy, 38, math.pi, 2 * math.pi); ctx.set_source_rgba(*SKY, .3); ctx.set_line_width(6); ctx.stroke(); ang = math.pi + math.pi * (.5 + .4 * math.sin(t * 2.3)); ctx.move_to(gx, gy); ctx.line_to(gx + 34 * math.cos(ang), gy + 34 * math.sin(ang)); ctx.set_source_rgba(*YEL, 1); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(x + 60, y + 60, 12, 0, 6.3); ctx.set_source_rgba(*SKY, .6 + .4 * math.sin(t * 6) ** 2); ctx.fill()
    ctx.restore()
    ctx.select_font_face(gq.FONT); ctx.set_font_size(30); tw = ctx.text_extents(lab)[4] + 44
    gq.rrect(ctx, 540 - tw / 2, y - 26, tw, 52, 26); ctx.set_source_rgba(*tc, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke(); st(ctx, lab, 540, y + 11, 30, tf, maxw=tw - 20)
    st(ctx, l1, 540, y + 90 + s1 * .36 * .95, s1 * .95, CREAM, maxw=820)
    st(ctx, l2, 540, y + 186 + s2 * .36 * .85, s2 * .85, c2, maxw=860)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un submarinito"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.5); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, r = x0 + size * .95, size * .42; ic = INK if fill in (YEL, CREAM, MET, SKY, SON) else CREAM
    ctx.set_line_width(3)
    for q in range(3): ctx.save(); ctx.translate(bx, y); ctx.rotate(q * 1.05); ctx.scale(1, .38); ctx.arc(0, 0, r, 0, 6.3); ctx.restore(); ctx.set_source_rgba(*ic, 1); ctx.stroke()
    ctx.arc(bx, y, r * .22, 0, 6.3); ctx.fill()
    st(ctx, s, x + size * .45, y + size * 0.38, size, fg, maxw=tw - size * 2.2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición BARRAS DE CONTROL: 6 barras grafito con punta amarilla bajan desde arriba escalonadas, tapan el corte y suben
def rodsT(ctx, t, tc, n):
    u = (t - tc) / .3
    if not -1 < u < 1: return
    for i in range(6):
        v = u + (i if n % 2 else 5 - i) * .06
        k = eout(min(1, max(0, v + 1))) if v < 0 else 1 - eout(min(1, max(0, v)))
        if k <= 0: continue
        x = i * 180; hh = (H + 60) * k
        ctx.rectangle(x - 1, 0, 182, hh); ctx.set_source_rgba(*TEAL, 1); ctx.fill()
        ctx.rectangle(x - 1, hh - 40, 182, 40); ctx.set_source_rgba(*YEL, 1); ctx.fill()
        ctx.rectangle(x + 85, 0, 10, hh - 40); ctx.set_source_rgba(*SKY, .7); ctx.fill()
# ---- dentro de la frase: RESPLANDOR Cherenkov (anillos azules que se abren)
ADV = [NUC, PRIM, SINB, CIEN, CANCH, SEIS, BAT, ESTE, MES, REA, FRA, NONU, D19, BOM, N90, PLAT, ATR, H2038, MAR6, PRES, EEUU]
def pulse(ctx, t):
    for j, tc in enumerate(ADV):
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for q in range(3):
            v = u - q * .15
            if v <= 0: continue
            r = 80 + 600 * eout(v); a = (1 - v) * .6
            ctx.set_line_width(10); ctx.set_source_rgba(*(SKY if j % 2 else YEL), a); ctx.arc(540, 900, r, 0, 6.3); ctx.stroke()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[7] + D[7] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))
def serie(ctx, t):
    if 3.3 < t < TEND:
        k = popk(t, 3.3); ctx.select_font_face(gq.FONT); ctx.set_font_size(30); s = "SUBMARINOS DE SUDAMÉRICA · PARTE 2"; tw = ctx.text_extents(s)[4] + 40
        gq.rrect(ctx, 540 - tw / 2, 150, tw, 50, 25); ctx.set_source_rgba(*INK, .85 * k); ctx.fill(); st(ctx, s, 540, 186, 30, YEL, k)

def over0(ctx, t):
    if t < SINB - .15: slab(ctx, t, -1, "BRASIL ESTÁ FABRICANDO UN", "SUBMARINO NUCLEAR", 56, 128, still=True, c2=SON, side="br")
    else: slab(ctx, t, SINB - .15, "EL PRIMERO DE UN PAÍS", "¡SIN BOMBA ATÓMICA!", 60, 122, still=True, c2=YEL, side="br")
    if t > PRIM - .2: x, y = at("nA", t); poptag(ctx, t, PRIM - .2, "ÁLVARO ALBERTO", x, cy_(y + 260), 42, SKY, b=SINB + 1.2)
    src(ctx, "Marinha do Brasil vía Pesquisa FAPESP (ago. 2025)", popk(t, SINB))
def over1(ctx, t):
    a = S[1]
    if t < CANCH - .2: slab(ctx, t, a + .02, "MIDE", f"{counter(0, 100, CIEN - .1, CIEN + 1.0, t)} METROS", 62, 132, side="br")
    elif t < SEIS - .2: slab(ctx, t, CANCH - .2, "COMO UNA", "CANCHA DE FÚTBOL", 62, 118, side="br", still=True, c2=CREAM)
    else: slab(ctx, t, SEIS - .2, "Y PESARÍA", f"{counter(0, 6000, SEIS - .1, SEIS + .7, t):,}".replace(",", ".") + " TONELADAS", 62, 118, side="br", still=True)
    if 8.3 < t < 10.2:
        k = popk(t, 8.3, 10.2); ctx.select_font_face(gq.FONT); ctx.set_font_size(30); s = "EN LA PARTE 1: ARGENTINA, 0 SUBMARINOS"; tw = ctx.text_extents(s)[4] + 40
        gq.rrect(ctx, 540 - tw / 2, 560, tw, 50, 25); ctx.set_source_rgba(*SKY, .95 * k); ctx.fill(); st(ctx, s, 540, 596, 30, INK, k)
    src(ctx, "Marinha do Brasil (datos de diseño) vía Wikipedia", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < ESTE - .2: slab(ctx, t, a + .02, "UNO COMÚN SUBE", "A CARGAR BATERÍAS", 62, 112, side="br")
    else: slab(ctx, t, ESTE - .2, "EL NUCLEAR PODRÍA", "QUEDARSE MESES", 62, 118, side="br", still=True, c2=SON)
    if t > COM: x, y = at("cmC", t); poptag(ctx, t, COM, "COMÚN (DIÉSEL-ELÉCTRICO)", x, cy_(y + 130), 34, YEL, b=ESTE + .2)
    if t > ESTE + .2: x, y = at("nC", t); poptag(ctx, t, ESTE + .2, "NUCLEAR", x, cy_(y + 170), 40, SKY)
    src(ctx, "Sociedade Militar 20/12/2026", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < FRA - .2: slab(ctx, t, a + .02, "EL REACTOR LO DESARROLLA", "LA MARINA DE BRASIL", 54, 108, side="br")
    elif t < NONU - .2: slab(ctx, t, FRA - .2, "FRANCIA AYUDA", "CON EL BARCO", 62, 124, side="fr", still=True, c2=CREAM)
    else: slab(ctx, t, NONU - .2, "CON LO NUCLEAR:", "NO", 62, 150, side="fr", still=True, c2=CORAL)
    poptag(ctx, t, MAR3, "PROTOTIPO EN ARAMAR (SÃO PAULO) · 48 MW", 540, 1330, 34, SKY, b=FRA - .1)
    if t > FRA: x, y = at("cD", t); poptag(ctx, t, FRA + .2, "CASCO · AYUDA FRANCESA", 540, 1330, 36, CREAM, b=NONU)
    if t > NONU: x, y = at("lD", t); poptag(ctx, t, NONU + .1, "SOLO BRASIL", x, cy_(y + 160), 44, YEL)
    src(ctx, "Sociedade Militar 11/2026 (Marinha do Brasil)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < BOM - .2: slab(ctx, t, a + .02, "URANIO ENRIQUECIDO AL", f"{counter(0, 19, D19 - .1, D19 + .9, t)} %", 58, 150, side="br", c2=SON)
    else: slab(ctx, t, BOM - .2, "UNA BOMBA NECESITA", "MÁS DEL 90 %", 60, 136, side=None, still=True, c2=CORAL)
    for i, (lab, c, k) in enumerate((("NATURAL 0,7 %", CREAM, URA + .3), ("SUBMARINO 19 %", SKY, D19), ("BOMBA +90 %", CORAL, N90 - .3))):
        if t > k: x, y = at(f"t{i}E", t); poptag(ctx, t, k, lab, x, 1240 + (i % 2) * 70, 30, c, CREAM if c == CORAL else INK)
    poptag(ctx, t, N90 + .3, "EL OIEA CONTROLA EL PROCESO", 540, 1380, 34, YEL)
    src(ctx, "Pesquisa FAPESP (ago. 2025)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < PLAT - .2: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "SE ATRASÓ", 62, 132, side="br")
    elif t < H2038 - .2: slab(ctx, t, PLAT - .2, "FALTA DE PLATA", "Y PRUEBAS", 62, 132, side="br", still=True, c2=CORAL)
    else: slab(ctx, t, H2038 - .2, "BOTADURA PREVISTA:", "2038", 62, 150, side="br", still=True)
    src(ctx, "Jornal do Comércio 15/12/2026 · Sociedade Militar 20/12/2026", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < MED - .2: slab(ctx, t, a + .02, "BRASIL:", "«CUIDAR SU MAR»", 62, 124, side="br")
    else: slab(ctx, t, MED - .2, "MEDIOS BRASILEÑOS:", "PRESIÓN DE POTENCIAS", 60, 100, side="us", still=True, c2=CORAL)
    poptag(ctx, t, MAR6, "97 % DE SU COMERCIO EXTERIOR VA POR MAR", 540, 1330, 34, BRG, CREAM, b=MED)
    if t > EEUU - .2: x, y = at("eG", t); poptag(ctx, t, EEUU - .2, "COMO EE.UU.", x, cy_(y + 240), 42, CREAM)
    src(ctx, "Sociedade Militar 20/12/2026", popk(t, a + .4))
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
            if q > 0: ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 26 * q + 1, 0, 6.3); ctx.set_source_rgba(*((YEL, FOAM, SKY)[i % 3]), q); ctx.fill()
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*SLATE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > CONF - .3: scaled(ctx, 540, 1110, bounce(t, CONF - .3), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1110, 40, YEL))
def over7(ctx, t):
    a = S[7]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿SUDAMÉRICA NECESITA UNO,", "SÍ O NO?", 56, 140, c2=YEL)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=YEL)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(SINB, 6), (SEIS, 7), (BOM, 6)]
FS = [over0, over1, over2, over3, over4, over5, over6, over7]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): rodsT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 44, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "tape", "swish", "glitch", "slide", "tape", "swish")[j - 1], S[j] - .36, .2), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "subnuclear", "Submarino nuclear de Brasil",
           cut + [E("blip", .15, .24), E("sparkle", NUC, .24), E("chime", PRIM, .2), E("impact", SINB, .2)]
           + [E("tick", CIEN + k * .1, .08) for k in range(10)] + [E("pop", CANCH, .22), E("thump", SEIS + .3, .3)]
           + [E("swish", COM, .2), E("blip", BAT, .22)] + [E("tick", ESTE + .3 + k * .28, .1) for k in range(6)]
           + [E("sparkle", REA, .22), E("click", FRA, .22), E("thump", FRA + 1.3, .22), E("click", NONU + .1, .3)]
           + [E("slide", URA + .3, .16), E("sparkle", D19, .22)] + [E("tick", D19 + k * .05, .08) for k in range(19)] + [E("glitch", BOM, .18), E("pop", N90, .22)]
           + [E("tape", LOCO, .18), E("tick", PLAT + .3, .1), E("tick", PLAT + .4, .1), E("tick", PLAT + .5, .1)] + [E("tick", ATR + k * .22, .08) for k in range(12)] + [E("chime", H2038, .24)]
           + [E("sparkle", MAR6 - .3, .2), E("slide", MED, .2), E("blip", PRES, .22), E("pop", EEUU - .2, .22)]
           + [E("pop", ELEG, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", CONF - .3, .26), E("pop", TEND + .25, .26)],
           style="lofi", seed=711,
           stills=[0.0, 1.0, 2.5, NUC + .5, SINB + .6, S[1] + .5, CIEN + 1.0, CANCH + .5, SEIS + .8, 9.0, S[2] + .5, BAT + .5, ESTE + .9, S[3] + .5, MAR3 + .4, FRA + 1.5, NONU + .5, S[4] + .5, D19 + 1.1, BOM + .4, N90 + .5, S[5] + .5, PLAT + .5, H2038 + .5, S[6] + .5, MAR6 + .4, MED + .5, EEUU + .3, S[7] + .5, LEO + .4, SEGU + 1.3, CONF + .3, TEND + .9])
