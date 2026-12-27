"""Reel 26/12/2026 — EE.UU. bloquea a Cuba desde 1962… y en 2026 es su principal proveedor. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "atardecer habanero": coral, turquesa, mostaza, azul marino, naranja diésel, crema, verde billete
CORAL = (1, .48, .40); TQ = (.18, .78, .75); MUS = (.96, .77, .19); NAVY = (.16, .25, .47); ORG = (1, .54, .12); CREAM = (1, .96, .86); BILL = (.44, .81, .50)
RED = (.88, .19, .25); INK = (.08, .12, .18); WHITE = (1, 1, 1); DK = (.06, .08, .16); GOLD = MUS
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=MUS)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=601, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (150, 170, 60); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("cubaeeuu", TOTAL + 0.1, W, H, P)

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

def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=ORG):
    """cartel = ETIQUETA DE ADUANA: panel azul marino con franja naranja, código de barras y esquina troquelada; entra deslizando desde la derecha con un leve giro y rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 232, 980, 280
    k = 1 if still else eout(min(1, u / .28)); dx = (1 - k) * 1100; rot = 0 if still else -.06 * math.exp(-max(0, u) * 6) * math.cos(u * 18)
    ctx.save(); ctx.translate(540 + dx, y + h / 2); ctx.rotate(rot); ctx.translate(-540, -(y + h / 2))
    gq.rrect(ctx, x + 10, y + 16, w, h, 16); ctx.set_source_rgba(0, 0, 0, .42); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 16); ctx.set_source_rgba(*NAVY, 1); ctx.fill()
    ctx.rectangle(x, y + 54, w, 12); ctx.set_source_rgba(*ORG, 1); ctx.fill()
    ctx.move_to(x + w - 70, y); ctx.line_to(x + w, y); ctx.line_to(x + w, y + 70); ctx.close_path(); ctx.set_source_rgba(*CREAM, 1); ctx.fill()
    for i in range(22): bw = (3, 6, 2, 8)[i % 4]; ctx.rectangle(x + 34 + i * 11, y + 16, bw, 30); ctx.set_source_rgba(*CREAM, .85); ctx.fill()
    st(ctx, "CARGA · LA HABANA", x + w - 100, y + 42, 26, MUS, font=gq.FONT2, anchor="r", maxw=400)
    for i in range(14): ctx.arc(x + 40 + i * 70, y + h - 4, 9, 0, 6.3); ctx.set_source_rgba(*DK, 1); ctx.fill()
    st(ctx, l1, 540, y + 120 + s1 * .36 * .95, s1 * .95, CREAM, maxw=860)
    st(ctx, l2, 540, y + 214 + s2 * .36 * .9, s2 * .9, c2, maxw=880)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = PRECINTO: píldora con agujero y cordón"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.55; tw = min(980, ctx.text_extents(s)[4] + size * 1.9); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 6, y0 + 8, tw, h, h * .3); ctx.set_source_rgba(0, 0, 0, .38); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h * .3); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(x0 + size * .55, y, size * .2, 0, 6.3); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(3); ctx.stroke()
    st(ctx, s, x + size * .4, y + size * 0.37, size, fg, maxw=tw - size * 1.6)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición PUERTAS DE CONTENEDOR: dos hojas corrugadas que se cierran desde los costados y se abren
def doorsT(ctx, t, tc, n):
    u = (t - tc) / .34
    if not -1 < u < 1: return
    c = eout(u + 1) if u < 0 else 1 - ease(u); col = (ORG, TQ, CORAL, NAVY)[n % 4]; hw = 545 * c
    for q in (-1, 1):
        x0 = 0 if q < 0 else W - hw
        ctx.rectangle(x0, 0, hw, H); ctx.set_source_rgba(*col, 1); ctx.fill()
        for j in range(int(hw // 46) + 1):
            xx = x0 + j * 46 + (0 if q < 0 else (hw % 46)); ctx.rectangle(xx, 0, 14, H); ctx.set_source_rgba(0, 0, 0, .16); ctx.fill()
        bx = hw - 70 if q < 0 else W - hw + 50
        for yy in (500, 1420): ctx.rectangle(bx, yy - 120, 20, 240); ctx.set_source_rgba(*CREAM, .9); ctx.fill()
    if c > .6: st(ctx, ("CARGA", "ADUANA", "EMBARGO", "LICENCIA")[n % 4], 540, 990, 120, CREAM)
# ---- dentro de la frase: BILLETES que vuelan
ADV = [YEA - .2, PRI - .2, MIL - .2, REC - .2, QUI - .2, MEX - .2, NOV - .2, LIC - .2, PRZ - .2, CUL - .2, PAR - .2, TAN - .2]
def billf(ctx, x, y, s, rot, al):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.rectangle(-s, -s * .5, 2 * s, s); ctx.set_source_rgba(*BILL, al); ctx.fill(); ctx.arc(0, 0, s * .3, 0, 6.3); ctx.set_source_rgba(.24, .6, .34, al); ctx.fill(); ctx.restore()
def conf(ctx, x, y, s, rot, al, col):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.rectangle(-s, -s * .45, 2 * s, .9 * s); ctx.set_source_rgba(*col, al); ctx.fill(); ctx.restore()
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .6
        if not 0 < u < 1: continue
        for k in range(10):
            a = k * .628 + tc; r = 140 + 700 * eout(u); billf(ctx, 540 + math.cos(a) * r, 960 + math.sin(a) * r * 1.3 + 160 * u * u, 22 + 6 * (k % 3), a + u * 5, (1 - u) * .9)
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[7] + D[7] + .05
def counter(t, a, b, v): return v * ease(prog(t, a, b))

def over0(ctx, t):
    slab(ctx, t, -1, "EE.UU. BLOQUEA A CUBA DESDE 1962", "…Y LE VENDE MÁS QUE NADIE", 52, 98, still=True, c2=MUS)
    poptag(ctx, t, .3, "EE.UU. VS. CUBA", 540, 590, 40, CORAL, WHITE, b=SES - .1)
    if t > SES: x, y = at("lock", t); poptag(ctx, t, SES, "EMBARGO: MÁS DE 60 AÑOS", x, cy_(y - 120), 38, RED, WHITE, b=PRI - .2)
    poptag(ctx, t, PRI - .1, "2026: SU PRINCIPAL PROVEEDOR", 540, 650, 42, MUS)
    src(ctx, "EFE 26/12/2026 · BBC Mundo 14/10/2026", popk(t, .9))
def over1(ctx, t):
    a = S[1]
    if t < REC - .25: v = counter(t, ENE, MIL + .9, 1307); slab(ctx, t, a + .02, "EXPORTACIONES DE EE.UU. A CUBA", f"US$ {int(v):,} M".replace(",", "."), 50, 124, c2=BILL)
    else: slab(ctx, t, REC - .25, "ENERO–OCTUBRE 2026: US$ 1.307 M", "RÉCORD", 50, 140, c2=MUS)
    poptag(ctx, t, ENE + .2, "ENERO A OCTUBRE", 540, 650, 40, TQ, b=REC - .3)
    src(ctx, "Oficina del Censo de EE.UU., vía EFE/Portafolio 26/12/2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < QUI - .25: slab(ctx, t, a + .02, "¿QUÉ LE VENDE?", "COMBUSTIBLE", 62, 124, c2=ORG)
    else: slab(ctx, t, QUI - .25, "GASOLINA Y DIÉSEL POR DÍA:", "15.000 BARRILES", 54, 112, c2=MUS)
    poptag(ctx, t, COMB, "MÁS DE UN TERCIO DE LO QUE LE VENDE", 540, 650, 34, CREAM, b=QUI - .3)
    poptag(ctx, t, DIA, "EN AGOSTO Y SEPTIEMBRE", 540, 650, 40, TQ)
    src(ctx, "EIA vía EFE 26/12/2026 · BBC Mundo (agosto)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < MEX - .25: slab(ctx, t, a + .02, "WASHINGTON FRENÓ", "EL PETRÓLEO DE OTROS", 62, 100, c2=ORG)
    else: slab(ctx, t, MEX - .25, "VENTAS DE MÉXICO A CUBA", "−97 %", 56, 140, c2=CORAL)
    if t > NOV: x, y = at("barD", t); poptag(ctx, t, NOV, "MÉXICO: −97,1 %", x, cy_(y - 120), 40, CORAL, WHITE)
    poptag(ctx, t, MEN + .1, "BRASIL Y LA UE: CERCA DE −40 %", 540, 1320, 34, CREAM)
    src(ctx, "Banco de México vía EFE · BBC Mundo 14/10/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < LIC - .25: slab(ctx, t, a + .02, "¿CÓMO PUEDE SER?", "EL EMBARGO SIGUE", 62, 116, c2=CORAL)
    else: slab(ctx, t, LIC - .25, "CON LICENCIAS, SOLO AL", "SECTOR PRIVADO", 56, 118, c2=BILL)
    if t > VDR + 1.0: x, y = at("shop", t); poptag(ctx, t, VDR + 1.0, "EMPRESAS PRIVADAS CUBANAS", x - 120, cy_(y - 100), 36, TQ)
    src(ctx, "BBC Mundo 14/10/2026 (licencias y excepciones del embargo)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < GOB - .25: slab(ctx, t, a + .02, "WASHINGTON:", "«LA MAYOR PRIVATIZACIÓN»", 62, 96, c2=TQ)
    else: slab(ctx, t, GOB - .25, "GOBIERNO CUBANO:", "LA CULPA ES DEL EMBARGO", 60, 96, c2=CORAL)
    if t > CRI: poptag(ctx, t, CRI, "APAGONES Y ESCASEZ", 540, 650, 40, MUS)
    src(ctx, "Depto. de Estado y Díaz-Canel, vía BBC Mundo 14/10/2026", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < TAN - .25: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "«EL GOBIERNO PARTICIPA»", 62, 98, c2=MUS)
    else: slab(ctx, t, TAN - .25, "TANQUES Y DISTRIBUCIÓN", "SON DEL ESTADO", 56, 120, c2=CORAL)
    poptag(ctx, t, TEX, "JORGE PIÑÓN · UNIV. DE TEXAS EN AUSTIN", 540, 650, 34, ORG, WHITE, b=TAN - .3)
    poptag(ctx, t, EST + .1, "CUBA: LO PRIVADO ES UNA PARTE CHICA", 540, 650, 34, CREAM)
    src(ctx, "BBC Mundo 14/10/2026 · Gobierno cubano vía EFE 26/12/2026", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEGU
    if u <= 0 or t > TEND: return
    tap = SEGU + .95; on = t > tap; cy = 820; s = bounce(t, SEGU) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(TQ if on else ORG), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CREAM if on else INK, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(16):
            a_ = i * .393; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: conf(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 22 * q + 1, a_ + t * 4, q, (MUS, TQ, CORAL, CREAM)[i % 4])
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*NAVY, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1110, bounce(t, TOD), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1110, 42, MUS))
def over7(ctx, t):
    a = S[7]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿EMBARGO", "O NEGOCIO?", 66, 128, c2=MUS)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND, c2=ORG)
    poptag(ctx, t, LEO, "TE LEO Y TE RESPONDO", 540, 1345, 52, MUS, b=SEGU - .05); follow(ctx, t)

BOOMS = [(a_ + .05, 8) for a_ in (P["open"], NOV)]
FS = [over0, over1, over2, over3, over4, over5, over6, over7]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t)
    for j in range(1, NS): doorsT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 44, MUS))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "tape", "slide", "swish", "tape", "slide")[j - 1], S[j] - .36, .24), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "cubaeeuu", "EE.UU. bloquea a Cuba y es su principal proveedor",
           cut + [E("sparkle", .05, .2), E("slide", .3, .18), E("glitch", BLO, .2), E("thump", SES, .24), E("impact", P["open"], .3), E("chime", PRI, .22), E("pop", P["dock"] + .2, .2)]
           + [E("tick", ENE + k * .14, .12) for k in range(10)] + [E("sparkle", REC, .28)]
           + [E("click", COMB, .2), E("blip", QUI, .22), E("pop", DIA, .2)]
           + [E("thump", FRE, .26), E("glitch", MEX, .22), E("sweep_down", NOV, .24), E("pop", MEN + .1, .2)]
           + [E("click", SIG, .2), E("thump", LIC, .3), E("slide", VDR, .2), E("chime", VDR + 1.0, .2)]
           + [E("pop", PRZ, .22), E("glitch", GOB, .24), E("thump", CUL, .24)]
           + [E("blip", EXP, .2), E("pop", TEX, .2), E("impact", PAR - .05, .26), E("tick", TAN, .2), E("slide", DIS, .2)]
           + [E("pop", EOM, .22), E("pop", NEG, .22), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("chime", TOD, .24), E("pop", TEND + .25, .26)],
           style="synthwave", seed=601,
           stills=[0.0, 1.0, SES + .4, YEA + .5, PRI + .5, S[1] + .5, MIL + .8, REC + .4, S[2] + .5, QUI + .4, S[3] + .5, MEX + .4, NOV + .6, S[4] + .5, LIC + .4, VDR + 1.3, S[5] + .5, GOB + .4, CRI + .4, S[6] + .5, TEX + .4, TAN + .4, EST + .4, S[7] + .5, LEO + .4, SEGU + .5, SEGU + 1.3, TOD + .4, TEND + .2, TEND + .9])
