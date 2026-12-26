"""Reel 26/12/2026 — Google y el agua de Santiago, PARTE 1 de "La sed de la IA" (Cerrillos 169 l/s, fallo 2024, rediseño por aire, regla del diésel, denuncia de Quilicura 17/12). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "smog y cobre": violeta de smog, cobre, azul acuífero, nieve, rojo Chile, verde LED
VIO = (.2, .16, .36); VIO2 = (.33, .26, .55); COP = (.86, .5, .27); AQU = (.2, .63, .96); SNOW = (.97, .97, 1); INK = (.08, .08, .14)
CRED = (.86, .2, .25); LED = (.24, 1, .69); WHITE = (1, 1, 1); DK = (.05, .04, .1); GOLD = (1, .8, .25)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=COP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=571, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 40, 50); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("googlecl", TOTAL + 0.1, W, H, P)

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
def gauge(ctx, cx, cy, r, ang, col=COP):
    """caudalímetro redondo con aguja"""
    ctx.arc(cx, cy, r, 0, 6.3); ctx.set_source_rgba(*SNOW, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(r * .14); ctx.stroke()
    for i in range(9):
        a = math.pi * (.75 + i * .1875); ctx.move_to(cx + math.cos(a) * r * .66, cy + math.sin(a) * r * .66); ctx.line_to(cx + math.cos(a) * r * .84, cy + math.sin(a) * r * .84)
    ctx.set_line_width(r * .07); ctx.stroke()
    ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(ang) * r * .72, cy + math.sin(ang) * r * .72); ctx.set_source_rgba(*CRED, 1); ctx.set_line_width(r * .1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(cx, cy, r * .12, 0, 6.3); ctx.set_source_rgba(*INK, 1); ctx.fill()
    st(ctx, "L/S", cx, cy + r * .55, r * .32, AQU)
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=COP):
    """cartel = MEDIDOR DE AGUA: panel violeta con borde cobre, caudalímetro a la izquierda cuya aguja sube, banda de LEDs arriba; entra deslizando desde la izquierda con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 232, 980, 280
    k = 1 if still else eout(min(1, u / .3)); dx = (1 - k) * -1100 + (0 if still else 18 * math.exp(-max(0, u - .3) * 9) * math.sin(max(0, u - .3) * 30))
    ctx.save(); ctx.translate(dx, 0)
    gq.rrect(ctx, x + 12, y + 16, w, h, 26); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*VIO, .97); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 26); ctx.clip(); ctx.rectangle(x, y, w, 44); ctx.set_source_rgba(*INK, .7); ctx.fill(); ctx.restore()
    for i in range(16):
        on = math.sin(t * (5 + i % 5) + i * 1.7) > -.2; ctx.rectangle(x + 30 + i * 22, y + 17, 12, 10); ctx.set_source_rgba(*(LED if on else (.1, .3, .25)), 1); ctx.fill()
    st(ctx, "SANTIAGO DE CHILE", x + w - 30, y + 33, 26, COP, font=gq.FONT2, anchor="r", maxw=420)
    ang = math.pi * (.75 + 1.5 * (min(1, (u if not still else 1) / .6) * (.85 + .05 * math.sin(t * 9))))
    gauge(ctx, x + 130, y + 162, 86, ang)
    gq.rrect(ctx, x, y, w, h, 26); ctx.set_source_rgba(*COP, 1); ctx.set_line_width(7); ctx.stroke()
    st(ctx, l1, 640, y + 116 + s1 * .36 * .95, s1 * .95, SNOW, maxw=730)
    st(ctx, l2, 645, y + 214 + s2 * .36 * .9, s2 * .9, c2, maxw=720)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con una gota a la izquierda"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, by, r = x0 + size * .85, y + size * .08, size * .3
    ctx.move_to(bx, by - r * 1.9); ctx.curve_to(bx + r * .4, by - r, bx + r, by - r * .3, bx + r, by + r * .2); ctx.arc(bx, by + r * .2, r, 0, math.pi); ctx.curve_to(bx - r, by - r * .3, bx - r * .4, by - r, bx, by - r * 1.9); ctx.close_path()
    ctx.set_source_rgba(*(AQU if fill != AQU else SNOW), 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(3.5); ctx.stroke()
    st(ctx, s, x + size * .35, y + size * 0.38, size, fg, maxw=tw - size * 2.0)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, SNOW, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "LA SED DE LA IA · PARTE 1"; ctx.select_font_face(gq.FONT); ctx.set_font_size(36); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*AQU, .97); ctx.fill_preserve(); ctx.set_source_rgba(*SNOW, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 173, 36, INK); ctx.restore()
# ---- transición PERSIANA DE SERVIDOR: lamas oscuras con LEDs que se cierran desde arriba y abajo y se abren
def blindT(ctx, t, tc, n):
    u = (t - tc) / .34
    if not -1 < u < 1: return
    c = eout(u + 1) if u < 0 else 1 - ease(u); NL = 12; hl = H / NL
    for i in range(NL):
        d = abs(i - (NL - 1) / 2) / ((NL - 1) / 2); kk = min(1, max(0, c * 1.4 - d * .4))
        if kk <= 0: continue
        hh = hl * kk; yy = i * hl + (hl - hh) / 2
        ctx.rectangle(0, yy, W, hh + 1); ctx.set_source_rgba(*(VIO if (i + n) % 2 else (.12, .1, .22)), 1); ctx.fill()
        if kk > .6:
            for j in range(9):
                on = math.sin(t * 9 + i * 1.3 + j * 2.1) > 0; ctx.rectangle(80 + j * 110, yy + hh / 2 - 6, 40, 12); ctx.set_source_rgba(*(LED if on else COP), .95); ctx.fill()
# ---- corte dentro de la frase: GOTAS que salen disparadas del centro
ADV = [N169 - .1, LIT - .2, SUB - .2, SEQ - .2, FRE - .2, CLIM - .2, M63 - .2, REG - .2, SINE - .2, QUI - .2, C50 - .2, EST - .2]
def drop(ctx, x, y, r, col, al):
    ctx.move_to(x, y - r * 1.9); ctx.curve_to(x + r * .4, y - r, x + r, y - r * .3, x + r, y + r * .2); ctx.arc(x, y + r * .2, r, 0, math.pi); ctx.curve_to(x - r, y - r * .3, x - r * .4, y - r, x, y - r * 1.9); ctx.close_path()
    ctx.set_source_rgba(*col, al); ctx.fill_preserve(); ctx.set_source_rgba(*INK, al); ctx.set_line_width(4); ctx.stroke()
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for k in range(10):
            a = k * .628 + tc; r = 140 + 720 * eout(u); drop(ctx, 540 + math.cos(a) * r, 960 + math.sin(a) * r * 1.3, 22 + 8 * (k % 3), (AQU, SNOW, COP)[k % 3], (1 - u) * .9)
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[7] + D[7] + .05

def over0(ctx, t):
    slab(ctx, t, -1, "GOOGLE QUERÍA SACARLE A SANTIAGO", "169 LITROS POR SEGUNDO", 52, 96, still=True, c2=AQU)
    lit = int(169 * max(0, t)); poptag(ctx, t, -.1, f"{lit:,} LITROS".replace(",", "."), 720, 1330, 46, AQU)
    poptag(ctx, t, .5, "VECINOS VS. GOOGLE", 540, 610, 40, COP, b=3.3)
    if t > SANT and t < LIT: x, y = at("cityA", t); poptag(ctx, t, SANT, "SANTIAGO, CHILE", 540, 700, 40, SNOW)
    poptag(ctx, t, LIT, "AGUA SUBTERRÁNEA", 330, 1190, 42, SNOW)
    if t > ENF - .1: x, y = at("dcA", t); poptag(ctx, t, ENF - .1, "PARA ENFRIAR SERVIDORES", x, cy_(y - 60), 40, COP)
    src(ctx, "Proyecto Cerrillos 2020 · CIPER 25/5/2020 · El Desconcierto 25/10/2026", popk(t, .9))
def over1(ctx, t):
    a = S[1]
    if t < SUB - .2: slab(ctx, t, a + .02, "SERIE NUEVA:", "LA SED DE LA IA", 62, 118, c2=AQU)
    elif t < SEQ - .25: slab(ctx, t, SUB - .2, "169 L/S DURANTE UN DÍA =", "≈ 6 PISCINAS OLÍMPICAS", 54, 100, c2=AQU)
    else: slab(ctx, t, SEQ - .25, "Y SANTIAGO LLEVA", "+10 AÑOS DE SEQUÍA", 62, 116, c2=CRED)
    if t > SUB + .4: x, y = at("poolB", t); poptag(ctx, t, SUB + .4, "≈ 14,6 MILLONES DE LITROS", 540, cy_(y + 200), 40, SNOW)
    src(ctx, "Cálculo propio: 169 L/s × 86.400 s · Megasequía desde 2010 (CR2)", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < MED - .25: slab(ctx, t, a + .02, "2024: UN TRIBUNAL", "LO FRENÓ", 62, 140, c2=CRED)
    else: slab(ctx, t, MED - .25, "NO MIDIERON EL EFECTO DEL", "CAMBIO CLIMÁTICO", 52, 108, c2=GOLD)
    if TRIB < t < FRE + .05: x, y = at("jC", t); poptag(ctx, t, TRIB, "SEGUNDO TRIBUNAL AMBIENTAL", 540, cy_(y - 70), 38, SNOW)
    if t > ACU - .6: x, y = at("aqC", t); poptag(ctx, t, ACU - .6, "ACUÍFERO SANTIAGO CENTRAL", 540, cy_(y + 120), 38, AQU)
    src(ctx, "Sentencia R-271-2020, 26/2/2024 (BioBioChile, 27/2/2024)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < M63 - .25: slab(ctx, t, a + .02, "NUEVO PLAN:", "ENFRIAR CON AIRE", 62, 120, c2=AQU)
    else: slab(ctx, t, M63 - .25, "63 ENFRIADORES POR AIRE", "US$ 200 MILLONES", 54, 108, c2=GOLD)
    if AIRE - .2 < t < M63: x, y = at("vD", t); poptag(ctx, t, AIRE, "CHAU AGUA PARA ENFRIAR", x, cy_(y + 150), 40, CRED, SNOW)
    if t > M63 + .4: x, y = at("chD", t); poptag(ctx, t, M63 + .4, "+ 44 GENERADORES DIÉSEL", 540, 1330, 40, SNOW)
    src(ctx, "Proyecto presentado en julio de 2026 (El Desconcierto, 25/10/2026)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < REG - .25: slab(ctx, t, a + .02, "LOS VECINOS:", "¿EL MISMO PROYECTO?", 62, 110, c2=GOLD)
    elif t < SINE - .25: slab(ctx, t, REG - .25, "REGLA DE 2025: EL LÍMITE DE DIÉSEL", "80 → 1.000 TONELADAS", 46, 100, c2=GOLD)
    else: slab(ctx, t, SINE - .25, "Y ASÍ SE CONSTRUYE", "SIN EVALUACIÓN", 62, 120, c2=CRED)
    if t > MISMO: x, y = at("drE", t); poptag(ctx, t, MISMO, "≈ 700 T DE DIÉSEL", x + 80, cy_(y + 260), 42, GOLD)
    if VEC + .2 < t < REG: poptag(ctx, t, VEC + .2, "VECINOS: MOSACAT Y OLCA", 540, 640, 40, SNOW)
    src(ctx, "Cambio de reglamento 2025 · El Desconcierto 25/10/2026 · Google no respondió", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < GOO: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "17/12: QUILICURA", 62, 120, c2=GOLD)
    elif t < INF - .3: slab(ctx, t, GOO, "OTRO CENTRO DE GOOGLE:", "HASTA 50 L/S", 56, 130, c2=AQU)
    else: slab(ctx, t, INF - .3, "LOS VECINOS DICEN:", "¡NO INFORMA CUÁNTO!", 60, 108, c2=CRED)
    if QUI < t < GOO: poptag(ctx, t, QUI, "HUMEDAL DE QUILICURA", 540, 650, 40, SNOW)
    if DEN < t < GOO: poptag(ctx, t, DEN + .3, "DENUNCIA ANTE LA DGA Y LA SMA", 540, 1330, 38, GOLD)
    if t > C50: x, y = at("w1", t); poptag(ctx, t, C50, "POZO CON PERMISO", x - 60, cy_(y - 90), 40, AQU)
    if t > INF + .2: x, y = at("w2", t); poptag(ctx, t, INF + .2, "¿SIN CAUDALÍMETRO?", x - 120, cy_(y + 230), 40, CRED, SNOW)
    src(ctx, "Resistencia Socioambiental Quilicura + UDP (El Desconcierto, 17/12/2026)", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < EST - .25: slab(ctx, t, a + .02, "GOOGLE DICE:", "USA AGUA DE LA RED", 62, 110, c2=AQU)
    else: slab(ctx, t, EST - .25, "AHORA LE TOCA", "AL ESTADO REVISAR", 62, 110, c2=GOLD)
    if t > RED - .5: x, y = at("twG", t); poptag(ctx, t, RED - .5, "AGUAS ANDINAS", x + 60, cy_(y - 40), 40, SNOW)
    if t > EST + .4: x, y = at("lG", t); poptag(ctx, t, EST + .4, "DGA · SMA", x, cy_(y + 80), 44, GOLD)
    src(ctx, "Blog de Google, 31/3/2026 · DGA y SMA, sin respuesta pública", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEGU
    if u <= 0 or t > TEND: return
    tap = SEGU + .95; on = t > tap; cy = 820; s = bounce(t, SEGU) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(AQU if on else COP), 1); ctx.fill_preserve(); ctx.set_source_rgba(*SNOW, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(12):
            a_ = i * .524; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: drop(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 30 * q + 1, (AQU, SNOW, COP)[i % 3], q)
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*SNOW, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*VIO2, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > MAN: scaled(ctx, 540, 1110, bounce(t, MAN), lambda: tag(ctx, "MAÑANA, LA PARTE 2: OTRO PAÍS", 540, 1110, 42, GOLD))
def over7(ctx, t):
    a = S[7]
    if t < SEGU - .05: slab(ctx, t, a + .02, "DATA CENTERS EN CHILE:", "¿PROGRESO O RIESGO?", 54, 106, c2=GOLD)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    if t < SEGU:
        x, y = at("panL", t); poptag(ctx, t, PROG + .1, "PROGRESO", x, cy_(y - 230), 42, LED)
        x, y = at("panR", t); poptag(ctx, t, PROG + .45, "RIESGO", x, cy_(y - 230), 42, AQU)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, GOLD, b=SEGU - .05); follow(ctx, t)

BOOMS = [(FRE + .05, 10), (SINE + .05, 8), (INF + .05, 7)]
FS = [over0, over1, over2, over3, over4, over5, over6, over7]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "MAÑANA, LA PARTE 2", 540, 1330, 44, GOLD))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "tape", "swish", "slide", "tape", "swish", "slide")[j - 1], S[j] - .36, .24), E("click", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "googlecl", "Google y el agua de Santiago",
           cut + [E("blip", .15, .2), E("tick", SANT, .18), E("thump", N169, .26), E("sparkle", LIT, .2), E("glitch", ENF, .2)]
           + [E("pop", SUB + .1, .22), E("pop", SUB + .3, .2), E("sweep_down", SEQ - .2, .24)]
           + [E("tick", TRIB, .18), E("impact", FRE + .02, .34), E("blip", MED, .2), E("swish", CLIM - .1, .2), E("pop", MED + .2, .2)]
           + [E("click", AIRE - .3, .24), E("thump", AIRE + .1, .24)] + [E("tick", M63 + k * .09, .13) for k in range(8)] + [E("chime", M63 + .9, .2)]
           + [E("pop", VEC, .2), E("tape", MISMO, .2), E("riser_short", REG - .3, .2), E("impact", SINE + .02, .3)]
           + [E("glitch", LOCO, .2), E("pop", QUI, .2), E("thump", DEN, .26), E("tick", C50, .2), E("blip", INF, .22)]
           + [E("swish", RED - .3, .2), E("sparkle", EST, .22)]
           + [E("pop", PROG + .1, .22), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", MAN, .26), E("pop", TEND + .25, .26)],
           style="trap", seed=571,
           stills=[0.0, 1.0, 2.6, 4.0, ENF + .3, S[1] + .5, SUB + .6, SEQ + .5, S[2] + .5, FRE + .4, MED + .5, ACU, S[3] + .5, AIRE + .3, M63 + .8, S[4] + .5, MISMO + .3, REG + .7, SINE + .3, S[5] + .5, QUI + .4, DEN + .5, C50 + .4, INF + .5, S[6] + .5, RED + .2, EST + .7, S[7] + .5, LEO + .4, SEGU + .5, SEGU + 1.3, TEND + .2, TEND + .9])
