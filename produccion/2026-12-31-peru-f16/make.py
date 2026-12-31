"""Reel 31/12/2026 — Perú compró 24 F-16 Block 70 y la «piconería» de Chile. PARTE 2 de "Cazas de Sudamérica". Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "Pacífico y desierto": rojo Perú, azul Chile, turquesa Pacífico, arena, mostaza, crema
PRED = (.85, .07, .15); CLB = (0, .22, .65); TURQ = (.16, .64, .74); SAND = (.93, .78, .55); MUST = (1, .78, .18); CREAM = (1, .96, .88); INK = (.08, .1, .15); DK = (.04, .06, .1)
YEL = MUST; ORG = (1, .54, .12); GRN = (.13, .63, .42); FOAM = (.9, 1, .98); SLATE = (.2, .24, .32); RED = PRED; MET = (.8, .83, .87)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=MUST)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=661, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (170, 120, 50); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("perucl", TOTAL + 0.1, W, H, P)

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
SIDES = {"pe": ("PERÚ", PRED, CREAM), "cl": ("CHILE", CLB, CREAM), "us": ("EE.UU.", SLATE, CREAM), None: ("CAZAS DE SUDAMÉRICA", TURQ, INK)}
def board(ctx, x, y, w, h):
    gq.rrect(ctx, x, y, w, h, 26)
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=PRED, side=None):
    """cartel = PLAN DE VUELO: tablilla crema con pinza metálica arriba, franja de color del país a la izquierda y renglones; cae desde arriba y se balancea"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 250, 980, 280; lab, tc, tf = SIDES[side]
    k = 1 if still else eout(min(1, u / .3)); dy = 0 if still else -(1 - k) * 500; rot = 0 if still else .06 * math.exp(-u * 5) * math.sin(u * 16)
    ctx.save(); ctx.translate(540, y + dy); ctx.rotate(rot); ctx.translate(-540, -y)
    board(ctx, x + 12, y + 16, w, h); ctx.set_source_rgba(0, 0, 0, .45); ctx.fill()
    board(ctx, x, y, w, h); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); board(ctx, x, y, w, h); ctx.clip(); ctx.rectangle(x, y, 26, h); ctx.set_source_rgba(*tc, 1); ctx.fill()
    for i in range(5): ctx.rectangle(x + 60, y + 62 + i * 46, w - 100, 2); ctx.set_source_rgba(.75, .8, .86, .7); ctx.fill()
    ctx.restore()
    gq.rrect(ctx, 540 - 120, y - 34, 240, 62, 14); ctx.set_source_rgba(*MET, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(540, y - 4, 12, 0, 6.3); ctx.set_source_rgba(*INK, 1); ctx.fill()
    ctx.select_font_face(gq.FONT); ctx.set_font_size(30); tw = ctx.text_extents(lab)[4] + 44
    gq.rrect(ctx, x + w - 40 - tw, y + 18, tw, 48, 12); ctx.set_source_rgba(*tc, 1); ctx.fill(); st(ctx, lab, x + w - 40 - tw / 2, y + 53, 30, tf, maxw=tw - 20)
    st(ctx, l1, 540, y + 92 + s1 * .36 * .95, s1 * .95, INK, maxw=880)
    st(ctx, l2, 540, y + 190 + s2 * .36 * .85, s2 * .85, c2, maxw=900)
    ctx.restore()
def hook(ctx, t):
    """gancho: plan de vuelo fijo desde el cuadro 0: PERÚ COMPRÓ 24 CAZAS NUEVOS… / ¿Y CHILE, CELOSO? → al decir piconería: UN GENERAL PERUANO: «ES PICONERÍA»"""
    if t < PIC - .2:
        slab(ctx, t, -1, "PERÚ COMPRÓ " + str(counter(0, 24, .2, .9, t) if t > .2 else 24) + " CAZAS NUEVOS…", "¿Y CHILE, CELOSO?", 64, 118, still=True, c2=CLB, side="pe")
    else: slab(ctx, t, PIC - .2, "UN GENERAL PERUANO:", "«ES PICONERÍA»", 64, 126, still=True, c2=PRED, side="pe")
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con un avioncito"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.3); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, r = x0 + size * .85, size * .42; ic = INK if fill in (MUST, CREAM, MET, SAND, TURQ) else CREAM
    ctx.move_to(bx + r, y); ctx.line_to(bx - r * .6, y - r); ctx.line_to(bx - r * .25, y); ctx.line_to(bx - r * .6, y + r); ctx.close_path(); ctx.set_source_rgba(*ic, 1); ctx.fill()
    st(ctx, s, x + size * .4, y + size * 0.38, size, fg, maxw=tw - size * 2)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición PISTA: una franja de asfalto con líneas blancas cruza en diagonal y tapa el corte
def trailT(ctx, t, tc, n):
    u = (t - tc) / .3
    if not -1 < u < 1: return
    ctx.save(); ctx.translate(540, 960); ctx.rotate(-.6 if n % 2 else .6); off = u * 2300
    ctx.rectangle(off - 900, -1600, 1800, 3200); ctx.set_source_rgba(.25, .28, .32, .98); ctx.fill()
    for i in range(9): ctx.rectangle(off - 40, -1500 + i * 360, 80, 200); ctx.set_source_rgba(1, 1, 1, .95); ctx.fill()
    for q in (-1, 1): ctx.rectangle(off + q * 860 - 20, -1600, 40, 3200); ctx.set_source_rgba(*MUST, .95); ctx.fill()
    ctx.restore()
# ---- dentro de la frase: MIRA de radar (anillos y cruz) que se cierra
ADV = [P24, CHI0, OCHO, TRES, N46, USAD, NUEV, REEM, FREN, EEUU, REN, NINO, INS, MOD, F5]
def pulse(ctx, t):
    for j, tc in enumerate(ADV):
        u = (t - tc) / .5
        if not 0 < u < 1: continue
        r = 520 - 380 * eout(u); cx, cy = 540, 860; a = (1 - u) * .8
        ctx.set_line_width(10); ctx.set_source_rgba(*(MUST if j % 2 else CREAM), a); ctx.arc(cx, cy, r, 0, 6.3); ctx.stroke()
        for k in range(4):
            ang = k * math.pi / 2 + u; ctx.move_to(cx + math.cos(ang) * (r + 40), cy + math.sin(ang) * (r + 40)); ctx.line_to(cx + math.cos(ang) * (r - 60), cy + math.sin(ang) * (r - 60)); ctx.stroke()
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 660), 1330)
TEND = S[7] + D[7] + .05
def counter(a, b, t0, t1, t): return int(round(a + (b - a) * eout(prog(t, t0, t1))))
def serie(ctx, t):
    if 3.3 < t < TEND:
        k = popk(t, 3.3); ctx.select_font_face(gq.FONT); ctx.set_font_size(30); s = "CAZAS DE SUDAMÉRICA · PARTE 2"; tw = ctx.text_extents(s)[4] + 40
        gq.rrect(ctx, 540 - tw / 2, 150, tw, 50, 25); ctx.set_source_rgba(*INK, .85 * k); ctx.fill(); st(ctx, s, 540, 186, 30, MUST, k)

def over0(ctx, t):
    hook(ctx, t)
    x, y = at("jA", t); poptag(ctx, t, .25, "F-16 BLOCK 70 (PERÚ)", x, cy_(y - 120), 42, PRED, CREAM, b=CHI0 + .3)
    if t > CHI0: x, y = at("puA", t); poptag(ctx, t, CHI0, "CHILE", x, cy_(y - 40), 44, CLB, CREAM)
    src(ctx, "BioBioChile 12/12/2026 (entrevista a un general retirado de la FAP)", popk(t, PIC))
def over1(ctx, t):
    a = S[1]
    if t < PERU1 - .2: slab(ctx, t, a + .02, "PARTE 2 DE LOS CAZAS:", "8 DE DICIEMBRE", 60, 120, side="pe")
    elif t < TRES - .25: slab(ctx, t, PERU1 - .2, "PERÚ COMPLETÓ LA COMPRA:", "24 F-16 BLOCK 70", 58, 116, side="pe", still=True)
    else: slab(ctx, t, TRES - .25, "EN TOTAL:", f"US$ {counter(0, 3500, TRES - .2, MILL + .4, t):,}".replace(",", ".") + " M", 64, 132, side="pe", still=True)
    if t > OCHO + .6: x, y = at("docB", t); poptag(ctx, t, OCHO + .6, "SEGUNDO LOTE: 12 MÁS", x, cy_(y - 110), 40, MUST, b=TRES)
    poptag(ctx, t, a + 1.4, "PARTE 1: SUDAMÉRICA SE PARTIÓ EN 2 BANDOS", 540, 1330, 36, TURQ, INK, b=a + 3.6)
    src(ctx, "Andina y El Peruano 7–8/12/2026 · EFE vía Correo del Sur 8/12/2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < CHI2 - .1: slab(ctx, t, a + .02, "¿«PICONERÍA»?", "O SEA, CELOS", 64, 124, c2=PRED, side=None)
    elif t < USAD - .25: slab(ctx, t, CHI2 - .1, "CHILE TIENE", f"{counter(0, 46, N46 - .2, N46 + 1.2, t)} F-16", 64, 136, c2=CLB, side="cl")
    else: slab(ctx, t, USAD - .25, "36 DE LOS 46:", "USADOS, DE HOLANDA", 62, 108, c2=ORG, side="cl", still=True)
    if t > USAD + .3: x, y = at("usedC", t); poptag(ctx, t, USAD + .3, "LLEGARON ENTRE 2006 Y 2011", 540, 1330, 40, MUST)
    if t > HOL: x, y = at("newC", t); poptag(ctx, t, HOL, "10 BLOCK 50", x, cy_(y + 90), 40, CLB, CREAM)
    src(ctx, "Meganoticias 17/10/2025 · 29 F-16AM + 7 BM (Holanda) y 10 Block 50", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < NUEV - .2: slab(ctx, t, a + .02, "LOS DE PERÚ SON", "BLOCK 70", 62, 136, side="pe")
    elif t < REEM - .2: slab(ctx, t, NUEV - .2, "LA VERSIÓN", "MÁS NUEVA", 64, 136, side="pe", still=True)
    else: slab(ctx, t, REEM - .2, "REEMPLAZAN A SUS VIEJOS", "MIRAGE Y MiG-29", 58, 116, side="pe", still=True)
    if t > MIR - .1: x, y = at("mirD", t); poptag(ctx, t, MIR - .1, "MIRAGE 2000", x, cy_(y - 90), 38, SAND, b=MIR + 1.2)
    if t > MIG - .1: x, y = at("migD", t); poptag(ctx, t, MIG - .1, "MiG-29", x, cy_(y - 90), 38, SAND, b=MIG + 1.2)
    if t > BLK + .4: x, y = at("jD", t); poptag(ctx, t, BLK + .4, "TANQUES EXTRA + RADAR NUEVO", 540, 1330, 38, CREAM)
    src(ctx, "BioBioChile 12/12/2026 · El Peruano 7/12/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < FREN - .2: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "ABRIL DE 2026", 62, 124, side=None)
    elif t < EEUU - .1: slab(ctx, t, FREN - .2, "EL PRESIDENTE DE PERÚ", "QUISO POSTERGARLO", 56, 108, side="pe", still=True)
    elif t < REN - .2: slab(ctx, t, EEUU - .1, "EL EMBAJADOR DE EE.UU.:", "«TODAS LAS HERRAMIENTAS»", 56, 98, c2=SLATE, side="us", still=True)
    else: slab(ctx, t, REN - .2, "Y RENUNCIARON", "2 MINISTROS", 62, 136, side="pe", still=True)
    if t > EEUU + .1: x, y = at("egE", t); poptag(ctx, t, EEUU + .1, "EMBAJADOR DE EE.UU.", x, cy_(y - 90), 38, CREAM, b=REN - .3)
    if t > REN + .3: poptag(ctx, t, REN + .3, "CANCILLERÍA Y DEFENSA · ABRIL 2026", 540, 1330, 38, MUST)
    src(ctx, "BioBioChile 23/4/2026", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < NINO - .2: slab(ctx, t, a + .02, "Y AHORA:", "INUNDACIONES", 64, 130, side="pe")
    elif t < INS - .2: slab(ctx, t, NINO - .2, "EL NIÑO, EN EL NORTE:", "PIURA Y TUMBES", 58, 120, side="pe", still=True)
    else: slab(ctx, t, INS - .2, "UN EXMINISTRO:", "«INSENSIBILIDAD»", 64, 118, side="pe", still=True)
    if t > INS + .5: poptag(ctx, t, INS + .5, "PROPUSO POSTERGAR US$ 1.000 M", 540, 1330, 40, MUST)
    src(ctx, "BioBioChile 12/12/2026 (Carlos Basombrío, exministro del Interior)", popk(t, a + .4))
def over6(ctx, t):
    a = S[6]
    if t < F5 - .25: slab(ctx, t, a + .02, "CHILE, EN CAMBIO,", "MODERNIZA SUS F-16", 60, 110, c2=CLB, side="cl")
    else: slab(ctx, t, F5 - .25, "Y QUIERE RETIRAR", "SUS F-5 HACIA 2030", 62, 112, c2=CLB, side="cl", still=True)
    if MOD < t < F5: x, y = at("gG", t); poptag(ctx, t, MOD, "ESTÁNDAR M6.6", x, cy_(y - 120), 40, MUST)
    if t > H2030 + .5: poptag(ctx, t, H2030 + .5, "¿MÁS F-16 O EVALUAR EL F-35?", 540, 1330, 40, CREAM)
    src(ctx, "Infodefensa 28/12/2026 (retiro de los F-5 entre 2030 y 2035)", popk(t, a + .4))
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
    if t > TODOS - .2: scaled(ctx, 540, 1110, bounce(t, TODOS - .2), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1110, 46, YEL))
def over7(ctx, t):
    a = S[7]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿CARRERA ARMAMENTISTA", "O RENOVACIÓN?", 58, 122, c2=TURQ)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND, c2=PRED)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(PIC, 7), (REN, 8)]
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
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN CONFLICTO NUEVO CADA DÍA", 540, 1330, 44, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "slide", "tape", "slide", "glitch", "tape", "slide")[j - 1], S[j] - .36, .2), E("blip", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "perucl", "Peru F-16 y Chile",
           cut + [E("swish", .1, .22), E("thump", .9, .26)] + [E("tick", .2 + k * .03, .08) for k in range(0, 24, 3)] + [E("thump", P24 + k * .07, .1) for k in range(0, 12, 3)] + [E("pop", CHI0, .22), E("glitch", PIC - .1, .16), E("impact", PIC, .18)]
           + [E("click", OCHO, .2), E("slide", OCHO + .2, .2)] + [E("thump", TRES - .3 + k * .1, .1) for k in range(0, 24, 3)] + [E("tick", TRES + k * .06, .1) for k in range(14)] + [E("chime", MILL + .4, .2)]
           + [E("pop", CELOS, .22)] + [E("thump", N46 - .2 + k * .12, .12) for k in range(6)] + [E("tick", N46 + k * .05, .1) for k in range(16)] + [E("sparkle", USAD, .2)]
           + [E("swish", BLK - .4, .22), E("sparkle", NUEV, .26), E("slide", MIR, .2), E("thump", MIR + .8, .2), E("slide", MIG, .2), E("thump", MIG + .8, .2)]
           + [E("click", ABR, .2), E("click", FREN, .3), E("swish", EEUU - .4, .22), E("thump", EEUU + .1, .26), E("glitch", HERR, .18), E("thump", REN + .5, .24), E("thump", REN + .85, .24)]
           + [E("tape", INUN, .18), E("swish", EXM, .2), E("impact", INS, .16)]
           + [E("click", MOD, .2), E("sparkle", MOD + .3, .2), E("slide", F5 - .6, .22), E("pop", H2030, .26)]
           + [E("pop", ELEG, .24), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", TODOS - .2, .26), E("pop", TEND + .25, .26)],
           style="trap", seed=661,
           stills=[0.0, 1.0, 2.5, CHI0 + .4, PIC + .5, S[1] + .5, OCHO + 1, PERU1 + .5, TRES + .9, S[2] + .5, N46 + .5, USAD + .5, S[3] + .5, NUEV + .3, MIR + .5, MIG + .7, S[4] + .5, FREN + .3, EEUU + .4, HERR + .3, REN + .7, S[5] + .5, NINO + .3, INS + .7, S[6] + .5, MOD + .5, H2030 + .7, S[7] + .5, LEO + .4, SEGU + 1.3, TEND + .9])
