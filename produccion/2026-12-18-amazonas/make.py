"""Reel 18/12/2026 — El Amazonas se aleja de Leticia y la isla Santa Rosa (Colombia–Perú). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (.20, .10, .06); CREAM = (1, .955, .83); PINK = (1, .28, .50); MANGO = (1, .70, .16); TEAL = (.06, .55, .52); LEAF = (.10, .50, .28); WHITE = (1, 1, 1); YEL = (1, .82, .12); RED = (.83, .13, .18); DK = (.05, .16, .12)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=21, nums=NUMS), HL, y=1585, size=64, box=MANGO)
def warp_caps(anch):
    """corrige el tiempo de los subtítulos: {frase: [(primera palabra de la oración, segundo real en el wav)]}"""
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("¡Y", 3.5)], 1: [("Y", 2.95)], 2: [("Hoy,", 4.1)], 4: [("¡Y", 5.3)], 5: [("Colombia", 2.46), ("es", 3.4)], 7: [("Te", 2.1)]})
gq.enable_fx(tl, W, H, caps, seed=261, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (80, 140, 200); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("amazonas", TOTAL + 0.1, W, H, P)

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
def sign(ctx, t, a, l1, l2, s1=88, s2=122, c1=INK, c2=PINK, b=None, h=310, still=False):
    """cartel de puerto: tablones pintados que cuelgan de dos sogas y se hamacan al llegar"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    if still: drop, rot = 0, .010 * math.sin(t * 2.2)
    else: drop = (1 - (1 - math.exp(-u * 10) * math.cos(u * 12))) * -560; rot = .085 * math.exp(-u * 2.6) * math.sin(u * 9) + .010 * math.sin(t * 2.2)
    x, y, w_ = 50, 165, 980; ctx.save(); ctx.translate(540, -60 + drop); ctx.rotate(rot); ctx.translate(-540, 60)
    for sx in (190, 890):
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for c, lw in (((.35, .20, .10), 20), ((.90, .72, .42), 13)): ctx.set_source_rgba(*c, 1); ctx.set_line_width(lw); ctx.move_to(sx, -700); ctx.line_to(sx, y + 40); ctx.stroke()
        ctx.set_source_rgba(.55, .36, .18, 1); ctx.set_line_width(4)
        for j in range(30): yy = y + 34 - j * 26; ctx.move_to(sx - 6, yy); ctx.line_to(sx + 6, yy - 12); ctx.stroke()
    gq.rrect(ctx, x + 6, y + 18, w_, h, 26); ctx.set_source_rgba(0, .05, .03, .38); ctx.fill()
    gq.rrect(ctx, x, y, w_, h, 26); ctx.set_source_rgba(.42, .23, .12, 1); ctx.fill()
    gq.rrect(ctx, x + 13, y + 13, w_ - 26, h - 26, 16); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.save(); ctx.clip()
    n = 3 if h > 220 else 2; ph = (h - 26) / n
    for j in range(n):
        if j % 2: ctx.rectangle(x, y + 13 + j * ph, w_, ph); ctx.set_source_rgba(.97, .89, .72, 1); ctx.fill()
        ctx.set_source_rgba(.62, .42, .24, .22); ctx.set_line_width(3)
        for q in range(3): yy = y + 13 + j * ph + (q + .8) * ph / 4; ctx.move_to(x + 40 + 170 * ((j + q) % 3), yy); ctx.curve_to(x + 300, yy + 8, x + 500, yy - 8, x + 640 + 100 * q, yy + 3); ctx.stroke()
        if j: ctx.set_source_rgba(.55, .34, .18, .55); ctx.set_line_width(4); ctx.move_to(x, y + 13 + j * ph); ctx.line_to(x + w_, y + 13 + j * ph); ctx.stroke()
    ctx.restore()
    for sx in (190, 890): ctx.new_path(); ctx.arc(sx, y + 40, 15, 0, 7); ctx.set_source_rgba(.30, .17, .09, 1); ctx.fill(); ctx.new_path(); ctx.arc(sx - 4, y + 36, 5, 0, 7); ctx.set_source_rgba(1, .9, .7, .9); ctx.fill()
    if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .36, s1, c1, maxw=890)
    else: st(ctx, l1, 540, y + 128, s1, c1, maxw=(640 if len(l1) < 16 else 860)); st(ctx, l2, 540, y + 256, s2, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK, maxw=None):
    """etiqueta = tablita pintada con borde crema"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = ctx.text_extents(s)[4] + size * 0.95; h = size * 1.5
    x = min(max(x, tw / 2 + 26), W - 26 - tw / 2)
    gq.rrect(ctx, x - tw / 2 + 2, y - h / 2 + 10, tw, h, h * .2); ctx.set_source_rgba(0, .08, .05, .38); ctx.fill()
    gq.rrect(ctx, x - tw / 2, y - h / 2, tw, h, h * .2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*(CREAM if fill != CREAM else INK), 1); ctx.set_line_width(5); ctx.stroke(); st(ctx, s, x, y + size * 0.36, size, fg, maxw=1000)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def stamp(ctx, s, x, y, size, col, t, a0, rot=-0.06, fg=WHITE, b=1e9):
    if not a0 <= t < b: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); z = 1 + 1.7 * (1 - eout(prog(t, a0, a0 + 0.2))); ctx.scale(z, z); tag(ctx, s, 0, 0, size, col, fg)
    ctx.restore()
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
def leaf(ctx, L, wd, c, c2):
    """hoja tropical con nervaduras: nace en (0,0) y apunta a +x"""
    ctx.new_path(); ctx.move_to(0, 0); ctx.curve_to(L * .22, -wd, L * .72, -wd * .9, L, 0); ctx.curve_to(L * .72, wd * .9, L * .22, wd, 0, 0); ctx.close_path(); ctx.set_source_rgba(*c, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, .55); ctx.set_line_width(7); ctx.stroke()
    ctx.set_source_rgba(*c2, 1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(12); ctx.move_to(0, 0); ctx.line_to(L * .95, 0); ctx.stroke(); ctx.set_line_width(6)
    for i in range(1, 8):
        u = i / 8.5; e = wd * .78 * math.sin(math.pi * min(1, u * .95 + .05)) ** .7
        for s in (-1, 1): ctx.move_to(L * u, 0); ctx.line_to(L * (u + .09), s * e * .86); ctx.stroke()
LV = [((.05, .42, .25), (.16, .62, .36)), ((.10, .55, .30), (.34, .78, .42)), ((.20, .66, .34), (.52, .88, .45)), ((.03, .34, .24), (.12, .52, .34))]
def sweep(ctx, t, tc, sg=1):
    """transición SELVA: hojas gigantes que se cierran desde los dos lados y se vuelven a abrir"""
    u = (t - (tc - 0.34)) / 0.72
    if not 0 <= u <= 1: return
    k = 1 - abs(2 * u - 1); k = ease(min(1, k * 1.45))
    for j in range(16):
        s = 1 if (j % 2) == (sg > 0) else -1; y = -60 + (j // 2) * 290 + (70 if s > 0 else -60); d = max(0, min(1, k * 1.25 - .04 * ((j * 5) % 4)))
        ctx.save(); ctx.translate(W / 2 + s * (W / 2 + 120 + (1 - d) * 1250), y); ctx.rotate((math.pi if s > 0 else 0) + s * (.22 + .35 * (1 - d)) * (1 if (j // 2) % 2 else -1)); leaf(ctx, 1230, 300, *LV[(j * 3 + j // 4) % 4]); ctx.restore()

# ------------------------------------------------ overlays
def over_hook(ctx, t):
    if t < MED - .12: sign(ctx, t, -1, "EL AMAZONAS SE", "ALEJA DE UN PAÍS", 84, 112, still=True); src(ctx, "Fuentes: Universidad Nacional de Colombia y EFE, 2025 · Esquema 3D, no a escala", popk(t, .3))
    else:
        sign(ctx, t, MED - .12, "Y EN EL MEDIO", "¡APARECIÓ UNA ISLA!", 84, 108, c2=TEAL); src(ctx, "Fuentes: BBC Mundo y La Tercera, 2025 · Esquema 3D, no a escala", 1)
        if t > ISL + .35: poptag(ctx, t, ISL + .35, "SANTA ROSA", 640, 1330, 74, PINK, WHITE)
    if .15 < t < ALE + 1.6 and t < MED - .12:
        poptag(ctx, t, .15, "el río más caudaloso del mundo", 540, 1345, 52, CREAM, b=ALE - .1); poptag(ctx, t, ALE - .05, "COLOMBIA", 200, 1330, 56, YEL, b=MED - .12); poptag(ctx, t, ALE + .1, "PERÚ", 890, 1330, 56, RED, WHITE, b=MED - .12)
def over_map(ctx, t):
    a = S[1]
    if t < LET - .15:
        sign(ctx, t, a + .02, "DONDE SE TOCAN", "TRES PAÍSES", 84, 122, c2=TEAL)
        for q, n, s, c, f, dx in ((CO, "mCO", "COLOMBIA", YEL, INK, 0), (PE, "mPE", "PERÚ", RED, WHITE, 0), (BR, "mBR", "BRASIL", LEAF, WHITE, -40)):
            x, y, v = SC.anchor(t, n)
            if v: poptag(ctx, t, q + .05, s, x + dx, max(y - 20, 545), 50, c, f)
        s_ = "Mapa: Natural Earth 1:10m · Río: trazo aproximado"
    else:
        sign(ctx, t, LET - .15, "LETICIA, COLOMBIA", "NO TIENE RUTAS" if 0 else "SOLO POR AGUA O AIRE", 84, 92, c2=PINK)
        poptag(ctx, t, LET + .25, "≈ 55.000 habitantes", 540, 1345, 60, CREAM, b=SOLO + .2)
        poptag(ctx, t, AG, "POR AGUA", 290, 1335, 64, MANGO); poptag(ctx, t, AI, "POR AIRE", 790, 1335, 64, TEAL, WHITE)
        s_ = "Sin carretera al resto del país (Asocapitales, 2026) · Población: Semana, 2025"
    src(ctx, s_, popk(t, a + .3))
def over_jars(ctx, t):
    a = S[2]
    if t < HOY - .2:
        sign(ctx, t, a + .02, "HACE 30 AÑOS", "3 DE CADA 10 LITROS", 88, 104, c2=TEAL); pc, pp = 30, 70
    else:
        sign(ctx, t, HOY - .2, "HOY", "MENOS DE 2", 100, 134); k = eout(prog(t, HOY + .3, HOY + 1.2)); pc, pp = 30 - 10.5 * k, 70 + 10.5 * k
    f = lambda v: (f"{v:.1f}".replace(".", ",").replace(",0", "")) + " %"
    if t > TRES:
        x, y, _ = SC.anchor(t, "jCO"); scaled(ctx, x, 1290, bounce(t, TRES), lambda: tag(ctx, f(pc), max(x, 190), 1290, 84, YEL))
        poptag(ctx, t, COL, "lado colombiano", max(x, 250), 1385, 42, CREAM)
        x, y, _ = SC.anchor(t, "jPE"); scaled(ctx, x, 1290, bounce(t, TRES + .3), lambda: tag(ctx, f(pp), min(x, 860), 1290, 84, RED, WHITE)); poptag(ctx, t, COL + .25, "lado peruano", min(x, 860), 1385, 42, CREAM)
    src(ctx, "Años 90 vs. medición del 25/6/2025: 10.900 de 55.900 m³ por segundo (UNAL, vía EFE)", popk(t, a + .3))
def over_mud(ctx, t):
    a = S[3]
    if t < ACU - .1:
        sign(ctx, t, a + .02, "¿LA CULPA?", "EL BARRO DE LOS ANDES", 92, 96, c2=(.62, .34, .14))
    elif t < OTR - .05: sign(ctx, t, ACU - .1, "DE UN LADO", "SE ACUMULA", 88, 124, c2=(.62, .34, .14))
    else: sign(ctx, t, OTR - .05, "DEL OTRO LADO", "SE COME LA ORILLA", 88, 106)
    if ACU + .2 < t < OTR + .15: x, y, v = SC.anchor(t, "barro"); rk.callout(ctx, x, y, "barro que se asienta", popk(t, ACU + .2, OTR + .15), col=MANGO, side=1, dx=90, dy=250, size=44)
    if t > COM: x, y, v = SC.anchor(t, "orilla"); rk.callout(ctx, x, y, "la orilla cae al río", popk(t, COM), col=PINK, side=-1, dx=170, dy=330, size=44)
    src(ctx, "Suman deforestación, minería y sequías, según la UNAL (2025) · Corte esquemático", popk(t, a + .3))
def over_border(ctx, t):
    a = S[4]
    if t < FRO - .08: sign(ctx, t, a + .02, "¿LO MÁS LOCO?", None, 100, c1=PINK, h=190)
    elif t < STA - .15:
        sign(ctx, t, FRO - .08, "LA FRONTERA, POR", "LO MÁS PROFUNDO", 84, 112)
        if t > HON + .3: x, y, v = SC.anchor(t, "hondo"); rk.callout(ctx, x, y, "el canal más hondo", popk(t, HON + .3, STA - .2), col=PINK, side=1, dx=120, dy=-190, size=44)
    else:
        sign(ctx, t, STA - .15, "¡Y SALIÓ LA ISLA", "SANTA ROSA!", 84, 124, c2=TEAL)
    if t > A22 - .1:
        yr = 1922 if t < STA else 1922 + round(50 * ease(prog(t, STA, APA + .35)))
        s = str(yr) if t < APA + .4 else "≈ 1970"; z = bounce(t, A22 - .1) if t < APA else 1 + (.2 * math.exp(-(t - APA - .4) * 6) * math.cos((t - APA - .4) * 22) if t > APA + .4 else 0)
        scaled(ctx, 250 if t < STA else 540, 1335, z, lambda: tag(ctx, s, 540 if t >= STA else 250, 1335, 100, MANGO if t < APA + .4 else PINK, INK if t < APA + .4 else WHITE))
    src(ctx, "Tratado de 1922 y origen de la isla: BBC Mundo y La Tercera, 2025 · Corte esquemático", popk(t, a + .3))
def over_duel(ctx, t):
    a = S[5]
    if t < COD - .1:
        sign(ctx, t, a + .02, "PERÚ DICE:", "YA ERA MÍA", 92, 126, c1=RED, c2=RED)
        x, y, v = SC.anchor(t, "bigN"); poptag(ctx, t, a + .45, "isla CHINERÍA", x + 30, y + 30, 50, RED, WHITE, b=MIA + .5); poptag(ctx, t, MIA + .55, "asignada a Perú en 1929, según Lima", 540, 1370, 46, CREAM)
        x, y, v = SC.anchor(t, "smlN"); poptag(ctx, t, a + .7, "SANTA ROSA", x - 30, y + (30 if t < MIA else 30), 50, MANGO, b=MIA + .25)
    else:
        sign(ctx, t, COD - .1, "COLOMBIA DICE:", "NUNCA SE REPARTIÓ", 92, 104, c1=(.10, .24, .60), c2=(.10, .24, .60))
        x, y, v = SC.anchor(t, "sml"); 
        if t > NUE + .15: scaled(ctx, x, y - 60, bounce(t, NUE + .15) * (1 + .05 * math.sin(t * 7)), lambda: tag(ctx, "¿?", x, y - 60, 96, YEL))
        poptag(ctx, t, REP, "isla nueva: pide definirla en comisión", 540, 1370, 46, CREAM)
    src(ctx, "Posturas oficiales (EFE, 13/9/2025) · La cumbre del 3/12/2026 se aplazó, sin nueva fecha", popk(t, a + .3))
def over_2030(ctx, t):
    a = S[6]
    if t < SIN - .25: sign(ctx, t, a + .02, "PRONÓSTICO", "PARA 2030", 92, 134)
    else: sign(ctx, t, SIN - .25, "LETICIA PODRÍA", "QUEDARSE SIN RÍO", 88, 108)
    if t > GRA - .25:
        def cal():
            x0, y0, w_, h_ = 116, 1150, 848, 236; gq.rrect(ctx, x0 + 4, y0 + 14, w_, h_, 24); ctx.set_source_rgba(0, .06, .03, .4); ctx.fill(); gq.rrect(ctx, x0, y0, w_, h_, 24); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(.42, .23, .12, 1); ctx.set_line_width(9); ctx.stroke()
            for i in range(12):
                x, y = x0 + 22 + (i % 6) * 135, y0 + 20 + (i // 6) * 102; dry = 4 <= i; k = eout(prog(t, GRA + .05 + (i - 4) * .085, GRA + .2 + (i - 4) * .085)) if dry else 0
                gq.rrect(ctx, x, y, 128, 94, 14); c = [TEAL[j] + ((.72, .42, .20)[j] - TEAL[j]) * k for j in range(3)]; ctx.set_source_rgba(*c, 1); ctx.fill()
                if k > .5:
                    ctx.set_source_rgba(.36, .19, .08, .9); ctx.set_line_width(5); ctx.move_to(x + 20, y + 18); ctx.line_to(x + 52, y + 44); ctx.line_to(x + 44, y + 78); ctx.move_to(x + 52, y + 44); ctx.line_to(x + 88, y + 38); ctx.line_to(x + 110, y + 66); ctx.stroke()
                else:
                    ctx.set_source_rgba(1, 1, 1, .9); ctx.set_line_width(6)
                    for q in (34, 60): ctx.move_to(x + 22, y + q); ctx.curve_to(x + 46, y + q - 18, x + 72, y + q + 18, x + 106, y + q - 4); ctx.stroke()
        scaled(ctx, 540, 1268, bounce(t, GRA - .25), cal)
        poptag(ctx, t, GRA + .75, "hasta 8 de 12 meses al año", 540, 1100, 56, PINK, WHITE)
    src(ctx, "Pronóstico, no un hecho: Armada de Colombia (vía EFE) e Instituto Sinchi (Semana), 2025", popk(t, a + .3))
def over_end(ctx, t):
    a = S[7]
    sign(ctx, t, a + .02, "SI EL RÍO SE MUDA...", "¿Y LA FRONTERA?", 80, 112)
    for x, s, c, q in ((290, "SE MUDA", MANGO, MUD + .1), (790, "SE QUEDA", TEAL, MUD + .5)):
        if t > q: scaled(ctx, x, 1235, bounce(t, q) * (1 + .03 * math.sin((t - q) * 6)), lambda: (gq.rrect(ctx, x - 224, 1172, 456, 146, 30), ctx.set_source_rgba(0, .06, .03, .45), ctx.fill(), gq.rrect(ctx, x - 228, 1158, 456, 146, 30), ctx.set_source_rgba(*c, 1), ctx.fill_preserve(), ctx.set_source_rgba(*CREAM, 1), ctx.set_line_width(9), ctx.stroke(), st(ctx, s, x, 1255, 70, INK if x < 500 else WHITE)))
    if t > TE: scaled(ctx, 540, 1385, bounce(t, TE), lambda: tag(ctx, "TE LEO EN LOS COMENTARIOS", 540, 1385, 50, PINK, WHITE))

TEND = S[7] + D[7] - 1.0
SWEEPS = [(S[i], 1 if i % 2 else -1) for i in range(1, 8)]
BOOMS = [(ISL, 16), (HOY + 1.2, 12), (APA + .15, 16), (MIA + .55, 18), (NUE + .05, 10), (SIN, 6)]
FS = [over_hook, over_map, over_jars, over_mud, over_border, over_duel, over_2030, over_end]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(8) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t)
    gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    for tc, sg in SWEEPS: sweep(ctx, t, tc, sg)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.6: a = amp * math.exp(-e * 6); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    return arr

if __name__ == "__main__":
    W_ = lambda t, v=.25: ("whoosh", t, v)
    P_ = lambda t, v=.22: ("pop", t, v)
    rk.run(frame, tl, OUT, "amazonas", "Amazonas",
           [("ding", .1, .18), P_(.15), W_(.9, .18), P_(ALE - .05), P_(ALE + .1), W_(1.8, .16), W_(MED - .12), ("riser", ISL - 1.1, .12), ("boom", ISL, .55), P_(ISL + .35),
            W_(S[1]), W_(S[1] + .35, .24), P_(CO + .05), P_(PE + .05), P_(BR + .05), W_(LET - .15, .22), ("ding", LET + .25, .22), P_(AG, .25), W_(AI - .5, .2), P_(AI, .25),
            W_(S[2])] + [P_(S[2] + .3 + i * .07, .12) for i in range(10)] + [P_(TRES), P_(TRES + .3), P_(COL, .16), W_(HOY - .3, .28), ("riser", HOY + .2, .1), ("boom", HOY + 1.2, .45), ("ding", HOY + 1.25, .24),
            W_(S[3]), ("boom", BAR, .3), W_(ACU - .1, .22), P_(ACU + .2), W_(OTR - .05, .24), ("boom", COM + .1, .4), ("boom", COM + .7, .25), P_(COM),
            W_(S[4]), W_(FRO - .08, .22), ("pop", A22 - .1, .28), ("riser", HON - .6, .1), ("ding", HON + .4, .24), W_(STA - .15, .24), ("riser", STA, .13), ("boom", APA + .15, .55), ("ding", APA + .4, .26),
            W_(S[5]), P_(S[5] + .45), P_(S[5] + .7), ("boom", MIA + .55, .5), P_(MIA + .6), W_(COD - .1, .26), ("boom", NUE + .05, .35), P_(NUE + .15, .26), P_(REP),
            W_(S[6]), ("riser", A30, .12), W_(SIN - .25, .24), ("boom", SIN, .35), P_(GRA - .25)] + [P_(GRA + .05 + i * .085, .13) for i in range(8)] + [("ding", GRA + .8, .22),
            W_(S[7]), W_(MUD - .4, .2), P_(MUD + .1, .28), P_(MUD + .5, .28), ("ding", TE, .2)],
           style="lofi", seed=261,
           stills=[0.0, 1.2, ALE + .5, ISL + .7, S[1], BR + .5, LET + .7, AI + .4, COL + .4, HOY + .45, HOY + 1.5, S[3] + .4, ACU + .6, COM + .6, S[4] + .4, A22 + .5, HON + 1.1, APA - .2, APA + 1, S[5] + 1, MIA + .8, NUE + .4, REP + .6, S[6] + .5, SIN + .5, GRA + 1.1, S[7] + .6, MUD + .9, TE + .4, TEND + 1.1])
