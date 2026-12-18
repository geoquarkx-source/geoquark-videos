"""Reel 18/12/2026 — La "vaca de mar" china (Hainiu III) que perforó a 7.742 m de profundidad. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (.07, .05, .25); PAPER = (.97, .97, 1); LIME = (.85, .95, .21); MAG = (1, .25, .64); CY = (.27, .90, 1); ORG = (1, .56, .24); WHITE = (1, 1, 1); NAVY = (.04, .03, .20)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
w = lambda i, f: S[i] + D[i] * f
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=21, nums=NUMS), HL, y=1585, size=64, box=LIME)
def warp_caps(anch):
    """corrige el tiempo de los subtítulos: {frase: [(primera palabra de la oración, segundo real en el wav)]}"""
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("¡Y", 3.79)], 1: [("Se", 2.54)], 2: [("Si", 1.13)], 3: [("Y", 3.29)], 4: [("Y", 4.02)], 5: [("Unos", 6.22), ("Otros,", 8.35)], 6: [("Te", 1.74)]})
gq.enable_fx(tl, W, H, caps, seed=251, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (140, 60, 40); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("vacamarina", TOTAL + 0.1, W, H, P)

# ------------------------------------------------ helpers
def st(ctx, s, x, y, size, col=WHITE, a=1.0, font=None, anchor="c", sh=False, maxw=860):
    ctx.select_font_face(font or gq.FONT); ctx.set_font_size(size); size *= min(1, maxw / max(1, ctx.text_extents(s)[4]))
    text(ctx, s, x, y, size, (*col, a), font=font or gq.FONT, anchor=anchor, shadow=sh)
def popk(t, a, b=None, d=0.3):
    k = eout(prog(t, a, a + d))
    if b is not None: k *= 1 - ease(prog(t, b - 0.2, b))
    return k
def bounce(t, a):
    u = t - a
    if u <= 0: return 0.02
    return 1 + 0.25 * math.exp(-u * 7) * math.sin(u * 22) if u > 0.12 else max(0.02, eout(u / 0.12))
def scaled(ctx, x, y, s, fn): ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(-x, -y); fn(); ctx.restore()
def card(ctx, x, y, w_, h, col=LIME, rot=0):
    """ventana de batiscafo: vidrio azul noche, marco grueso de color, bulones y reflejo"""
    ctx.save(); ctx.translate(x + w_ / 2, y + h / 2); ctx.rotate(rot); ctx.translate(-x - w_ / 2, -y - h / 2)
    gq.rrect(ctx, x + 6, y + 16, w_, h, 62); ctx.set_source_rgba(0, 0, .06, .45); ctx.fill()
    gq.rrect(ctx, x, y, w_, h, 62); ctx.set_source_rgba(*col, 1); ctx.fill()
    gq.rrect(ctx, x + 20, y + 20, w_ - 40, h - 40, 44); g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, .15, .11, .48, 1); g.add_color_stop_rgba(1, .06, .04, .24, 1); ctx.set_source(g); ctx.fill_preserve(); ctx.save(); ctx.clip()
    ctx.new_path(); ctx.move_to(x + 90, y); ctx.line_to(x + 190, y); ctx.line_to(x + 60, y + h); ctx.line_to(x - 40, y + h); ctx.close_path(); ctx.set_source_rgba(1, 1, 1, .07); ctx.fill(); ctx.restore()
    for a in (x + 24, x + w_ - 24):
        for b in (y + 24, y + h - 24): ctx.new_path(); ctx.arc(a, b, 11, 0, 7); ctx.set_source_rgba(*INK, 1); ctx.fill(); ctx.new_path(); ctx.arc(a - 2, b - 3, 4, 0, 7); ctx.set_source_rgba(1, 1, 1, .8); ctx.fill()
    ctx.restore()
def slide(ctx, t, a, b, dx, dy, fn):
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 - math.exp(-u * 9) * math.cos(u * 13); out = ease(prog(t, b - 0.22, b)) if b is not None else 0
    ctx.save(); ctx.translate((1 - k + out) * dx, (1 - k + out) * dy); fn(); ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = ctx.text_extents(s)[4] + size * 0.95; h = size * 1.5
    gq.rrect(ctx, x - tw / 2 + 3, y - h / 2 + 9, tw, h, h * .28); ctx.set_source_rgba(*NAVY, .38); ctx.fill()
    gq.rrect(ctx, x - tw / 2, y - h / 2, tw, h, h * .28); ctx.set_source_rgba(*fill, 1); ctx.fill(); st(ctx, s, x, y + size * 0.36, size, fg, maxw=1000)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def stamp(ctx, s, x, y, size, col, t, a0, rot=-0.06, fg=WHITE, b=1e9):
    if not a0 <= t < b: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); z = 1 + 1.7 * (1 - eout(prog(t, a0, a0 + 0.2))); ctx.scale(z, z); tag(ctx, s, 0, 0, size, col, fg); ctx.restore()
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*NAVY, 0.80 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, PAPER, k, font=gq.FONT2, maxw=1000)
BUB = [((i * 137) % 1080, (i * 61 % 100) / 100, 120 + (i * 47) % 150, i % 4) for i in range(64)]
def sweep(ctx, t, tc, sg=1):
    """transición BURBUJAS: una cortina de burbujas gigantes sube, tapa la pantalla y sigue"""
    u = (t - (tc - 0.34)) / 0.70
    if not 0 <= u <= 1: return
    y0 = H + 350 - u * (2 * H + 1500); cols = [(.17, .13, .62), (.27, .20, .80), CY, (.80, .97, 1)]
    ctx.rectangle(0, y0 + 300, W, H + 500); ctx.set_source_rgba(.17, .13, .62, 1); ctx.fill()
    for x, f, r, c in BUB:
        x = x if sg > 0 else W - x
        y = y0 + f * (H + 1100); e = cols[c] if 0.12 < f < .88 else cols[2 + c % 2]
        if not -400 < y < H + 400: continue
        ctx.new_path(); ctx.arc(x, y, r, 0, 7); ctx.set_source_rgba(*e, 1); ctx.fill(); ctx.new_path(); ctx.arc(x, y, r * .86, 0, 7); ctx.set_source_rgba(*[min(1, v * 1.12 + .04) for v in e], 1); ctx.fill()
        ctx.new_path(); ctx.arc(x - r * .34, y - r * .38, r * .2, 0, 7); ctx.set_source_rgba(1, 1, 1, .85); ctx.fill()
def arrow(ctx, x0, y0, x1, y1, col, k, lw=13):
    if k <= 0: return
    x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k; a = math.atan2(y1 - y0, x1 - x0); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*col, 1); ctx.set_line_width(lw)
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x, y); ctx.stroke()
    for s in (-1, 1): ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x - 46 * math.cos(a + s * .55), y - 46 * math.sin(a + s * .55)); ctx.stroke()

# ------------------------------------------------ overlays
def two(ctx, l1, l2, s1=92, s2=120, c1=WHITE, c2=LIME, col=LIME, rot=0): card(ctx, 50, 160, 980, 310, col, rot); st(ctx, l1, 540, 288, s1, c1); st(ctx, l2, 540, 415, s2, c2)
def over_hook(ctx, t):
    y, v = 0, 0
    if t < DR - .1:
        e = 1 + .05 * math.exp(-t * 6) * math.sin(t * 30); scaled(ctx, 540, 320, e, lambda: two(ctx, "CHINA BAJÓ UNA", "VACA DE MAR", 98, 136, rot=-.012))
        n = 7742 if t >= LAND else 5200 + (7742 - 5200) * prog(t, 0, LAND) ** .9; z = 1 + (.16 * math.exp(-(t - LAND) * 6) * math.cos((t - LAND) * 22) if t > LAND else 0)
        scaled(ctx, 540, 1335, z, lambda: tag(ctx, f"-{gq.fmt(n)} metros", 540, 1335, 98, CY if t < LAND else LIME))
    else:
        slide(ctx, t, DR - .1, None, 1100, 0, lambda: two(ctx, "¡Y LA PUSO A", "PERFORAR ROCA!", 92, 124, c2=MAG, col=MAG))
        poptag(ctx, t, DR + .45, "récord mundial, según su universidad", 540, 1345, 48, PAPER)
    src(ctx, "Fuentes: China Daily y CGTN, 15 y 16/12/2026 · Recreación 3D", popk(t, .3))
def over_robot(ctx, t):
    a = S[1]
    if t < NM - .12:
        slide(ctx, t, a + .02, None, 0, -480, lambda: two(ctx, "ES UN ROBOT DE", "6 TONELADAS", 92, 128))
        for q, s, n, sd, dx, dy in ((.75, "tubos", "tubos para perforar", 1, 20, 190), (1.15, "mecha", "mecha", -1, 190, -150)):
            x, y, v = SC.anchor(t, s)
            if v: rk.callout(ctx, x, y, n, popk(t, a + q), col=LIME, side=sd, dx=dx, dy=dy, size=40)
    elif t < COW - .15:
        slide(ctx, t, NM - .12, None, 1100, 0, lambda: two(ctx, "SE LLAMA", "HAINIU III", 92, 136, c2=CY, col=CY))
        k = eout(prog(t, NM + .75, NM + 1.0))
        if k > 0: scaled(ctx, 540, 1290, bounce(t, NM + .75), lambda: (tag(ctx, "HAI = MAR", 285, 1330, 70, CY), None)); 
        if t > NM + 1.15: scaled(ctx, 790, 1330, bounce(t, NM + 1.15), lambda: tag(ctx, "NIU = VACA", 790, 1330, 70, MAG, WHITE))
    else:
        slide(ctx, t, COW - .15, None, 0, -480, lambda: two(ctx, "EN CHINO ES", "¡VACA DE MAR!", 92, 124, c2=MAG, col=MAG))
        stamp(ctx, "o sea: MANATÍ", 540, 1345, 78, LIME, t, COW + .35, -.04, INK)
    src(ctx, "5,975 t en el aire (CGTN) · Manatí y manchas: dibujo", popk(t, a + .3))
def over_mtn(ctx, t):
    a = S[2]
    if t < SK0 - .1: slide(ctx, t, a + .02, None, 0, -480, lambda: two(ctx, "¿QUÉ TAN HONDO", "LLEGÓ?", 92, 130))
    elif t < AG - .1:
        slide(ctx, t, SK0 - .1, None, 1100, 0, lambda: two(ctx, "SI HUNDIERAS EL", "ACONCAGUA...", 92, 128, c2=ORG, col=ORG))
        k = popk(t, SK1 - .35, AG - .15)
        if k > 0:
            for i in range(0, 8): x, y, v = SC.anchor(t, f"k{i}"); st(ctx, f"{i}" + (" km" if i else ""), x + 14, y + 12, 34, WHITE, k, anchor="l", sh=True)
        x, y, v = SC.anchor(t, "cumbre")
        if t > TOP - .1: scaled(ctx, 690, 1090, bounce(t, TOP - .1), lambda: tag(ctx, "6.961 m", 690, 1120, 70, ORG))
        x, y, v = SC.anchor(t, "robotB")
        if t > TOP + .15: scaled(ctx, 270, 1335, bounce(t, TOP + .15), lambda: tag(ctx, "robot: 7.742 m", 300, 1345, 52, LIME))
    else:
        slide(ctx, t, AG - .1, None, 0, -480, lambda: two(ctx, "¡LE SOBRAN 781", "METROS DE AGUA!", 100, 112))
        x, y, v = SC.anchor(t, "cumbre"); xs, ys, _ = SC.anchor(t, "sup"); k = eout(prog(t, AG + .15, AG + .5)); X0 = 330
        if k > 0:
            arrow(ctx, X0, (y + ys) / 2, X0, ys + 12, LIME, k); arrow(ctx, X0, (y + ys) / 2, X0, y - 8, LIME, k)
            for yy in (ys, y - 2): ctx.set_source_rgba(*LIME, k); ctx.set_line_width(7); ctx.set_dash([22, 14]); ctx.move_to(170, yy); ctx.line_to(170 + 470 * k, yy); ctx.stroke(); ctx.set_dash([])
        if t > AG + .4: scaled(ctx, 780, (y + ys) / 2, bounce(t, AG + .4), lambda: tag(ctx, "781 m", 815, (y + ys) / 2 + 4, 92, LIME))
    src(ctx, "Aconcagua: 6.961 m · 7.742 - 6.961 = 781 m · Ancho no a escala", popk(t, a + .3))
def over_nail(ctx, t):
    a = S[3]
    if t < DOWN - .12:
        if t < CAR: slide(ctx, t, a + .02, None, 0, -480, lambda: two(ctx, "LA PRESIÓN ES", "COMO...", 100, 130, col=CY, c2=CY))
        else:
            slide(ctx, t, CAR - .02, None, 1100, 0, lambda: two(ctx, "UN AUTO CHICO", "¡EN TU UÑA!", 104, 136, c2=MAG, col=MAG))
            n = 790 * eout(prog(t, CAR + .1, CAR + .8)); poptag(ctx, t, CAR + .1, f"≈ {round(n)} kilos por cm²", 540, 1345, 78, LIME)
        s_ = "Cálculo propio: agua de mar × 7.742 m ≈ 79 MPa"
    else:
        u = prog(t, DOWN, HRS + .35); m = 200 * ease(u)
        slide(ctx, t, DOWN - .12, None, 0, -480, lambda: two(ctx, "SOLO PARA BAJAR:", "MÁS DE 3 HORAS", 92, 118, col=CY, c2=CY))
        def clock():
            cx, cy, r = 205, 1165, 135; ctx.new_path(); ctx.arc(cx + 4, cy + 12, r + 16, 0, 7); ctx.set_source_rgba(0, 0, .06, .5); ctx.fill(); ctx.new_path(); ctx.arc(cx, cy, r + 14, 0, 7); ctx.set_source_rgba(*LIME, 1); ctx.fill(); ctx.new_path(); ctx.arc(cx, cy, r, 0, 7); ctx.set_source_rgba(*PAPER, 1); ctx.fill()
            ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r - 12, -math.pi / 2, -math.pi / 2 + m / 720 * 2 * math.pi); ctx.close_path(); ctx.set_source_rgba(*CY, .75); ctx.fill()
            for i in range(12): q = i * math.pi / 6; ctx.new_path(); ctx.arc(cx + (r - 20) * math.cos(q), cy + (r - 20) * math.sin(q), 7 if i % 3 == 0 else 4, 0, 7); ctx.set_source_rgba(*INK, 1); ctx.fill()
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for q, l, lw, c in ((m / 720 * 2 * math.pi, 70, 17, INK), (m / 60 * 2 * math.pi, 102, 10, MAG)): ctx.new_path(); ctx.move_to(cx, cy); ctx.line_to(cx + l * math.sin(q), cy - l * math.cos(q)); ctx.set_source_rgba(*c, 1); ctx.set_line_width(lw); ctx.stroke()
            ctx.new_path(); ctx.arc(cx, cy, 13, 0, 7); ctx.set_source_rgba(*INK, 1); ctx.fill()
        if t > DOWN + .1: scaled(ctx, 205, 1165, bounce(t, DOWN + .1), clock)
        poptag(ctx, t, DOWN + .2, f"-{gq.fmt(7742 * ease(prog(t, DOWN, S[4] - .25)))} m", 720, 1345, 84, CY)
        s_ = "Bajar o subir: 3 a 4 horas cada vez (Hunan Online, 2026)"
    src(ctx, s_, popk(t, a + .3))
def over_core(ctx, t):
    a = S[4]
    def one(s, c, sz=92): card(ctx, 50, 160, 980, 190, c); st(ctx, s, 540, 160 + 95 + sz * .36, sz, c)
    if t < CO1 + .2: slide(ctx, t, a + .02, None, 0, -480, lambda: one("¿Y PARA QUÉ?", LIME, 112))
    elif t < MN - .15:
        slide(ctx, t, CO1 + .2, None, 1100, 0, lambda: one("SACA ROCA EN CILINDROS" if t < SP - .02 else "¡LA HISTORIA DEL PLANETA!", CY, 72 if t < SP - .02 else 70))
        k = popk(t, SP + .45, MN - .15)
        if k > 0:
            for n, s, c in (("s0", "lo más nuevo", PAPER), ("s4", "lo más antiguo", ORG)): x, y, v = SC.anchor(t, n); y = min(y, 1330); x2 = 700; ctx.set_source_rgba(*c, k); ctx.set_line_width(7); ctx.move_to(670, y); ctx.line_to(x2 + 40, y); ctx.stroke(); scaled(ctx, 860, y, bounce(t, SP + .45 + (.25 if n == "s4" else 0)), lambda: tag(ctx, s, 850, y, 42, c))
    else:
        slide(ctx, t, MN - .15, None, 0, -480, lambda: one("Y AYUDA A BUSCAR MINERALES", ORG, 64))
    src(ctx, "Perfora hasta 46,8 m; cilindros de 5,3 cm (CGTN) · Capas y gemas: esquema", popk(t, a + .3))
def permit(ctx, t, x, y):
    """formulario de permiso con sello"""
    gq.rrect(ctx, x + 8, y + 14, 470, 400, 20); ctx.set_source_rgba(0, 0, .06, .45); ctx.fill(); gq.rrect(ctx, x, y, 470, 400, 20); ctx.set_source_rgba(*PAPER, 1); ctx.fill()
    gq.rrect(ctx, x, y, 470, 84, 20); ctx.set_source_rgba(*MAG, 1); ctx.fill(); st(ctx, "PERMISO MINERO", x + 235, y + 57, 42, WHITE, maxw=430)
    for i, l in enumerate(("Pedido completo", "Estudio ambiental", "Decisión final")):
        yy = y + 135 + i * 82; gq.rrect(ctx, x + 34, yy - 26, 52, 52, 10); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke(); st(ctx, l, x + 108, yy + 13, 38, INK, anchor="l", maxw=340)
        if i == 0 and t > PER + .35: k = eout(prog(t, PER + .35, PER + .6)); ctx.set_source_rgba(.1, .7, .35, 1); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_dash([130 * k, 200]); ctx.move_to(x + 42, yy - 4); ctx.line_to(x + 58, yy + 14); ctx.line_to(x + 98, yy - 36); ctx.stroke(); ctx.set_dash([])
        if i and t > PER + .6 + i * .15: st(ctx, "?", x + 60, yy + 17, 48, MAG)
def over_mine(ctx, t):
    a = S[5]
    if t < US - .1: slide(ctx, t, a + .02, None, 0, -480, lambda: two(ctx, "¿LO MÁS", "LOCO?", 100, 150, col=MAG, c2=MAG))
    elif t < OP - .94:
        slide(ctx, t, US - .1, None, 1100, 0, lambda: two(ctx, "ESE MISMO MARTES," if t < PER - .4 else "ESTADOS UNIDOS", "EN EE.UU..." if t < PER - .4 else "AVANZÓ CON ESTO", 92, 112, col=CY, c2=CY))
        if t > PER - .15: ctx.save(); k = 1 - math.exp(-(t - PER + .15) * 9) * math.cos((t - PER + .15) * 13); ctx.translate(540, 1150 + (1 - k) * 900); ctx.rotate(-.05); ctx.scale(1.05, 1.05); permit(ctx, t, -235, -210); ctx.restore()
        s_ = "Fuentes: NOAA / TMC, 15/12/2026; Star-Advertiser, 17/12/2026 · Aún NO está aprobado"
    elif t < PRO - .05:
        slide(ctx, t, OP - .94, None, 0, -480, lambda: two(ctx, "METALES DEL", "FONDO DEL MAR", 92, 120, col=ORG, c2=ORG))
        names(ctx, t)
    elif t < CON - .05:
        slide(ctx, t, PRO - .05, None, -1100, 0, lambda: (card(ctx, 50, 160, 980, 310, CY), tag(ctx, "A FAVOR", 540, 248, 56, CY), st(ctx, "HACEN FALTA", 540, 412, 120)))
        names(ctx, t)
        for i, s in enumerate(("baterías", "autos", "tecnología")): poptag(ctx, t, PRO + .35 + i * .28, s, (235, 530, 830)[i], 1345, 56, PAPER)
    else:
        slide(ctx, t, CON - .05, None, 1100, 0, lambda: (card(ctx, 50, 160, 980, 310, MAG), tag(ctx, "EN CONTRA", 540, 248, 56, MAG, WHITE), st(ctx, "DESTRUIRÍA VIDA", 540, 412, 106)))
        poptag(ctx, t, NOC, "≈ 9 de cada 10 especies, sin nombre", 540, 1345, 52, LIME)
    s_ = "Fuentes: NOAA y TMC, 15/12/2026; Star-Advertiser · Todavía NO está aprobado" if t < OP - .94 else "Nódulos de la zona Clarion-Clipperton, entre Hawái y México" if t < CON - .05 else "Especies de la zona Clarion-Clipperton: Museo de Historia Natural de Londres, 2023"
    src(ctx, s_, popk(t, a + .3))
def names(ctx, t):
    for i, (n, s) in enumerate((("mn", "manganeso"), ("cu", "cobre"), ("co", "cobalto"), ("ni", "níquel"))):
        x, y, v = SC.anchor(t, n)
        if t > OP + .25 + i * .12: scaled(ctx, x, y, bounce(t, OP + .25 + i * .12), lambda: tag(ctx, s, x, y, 40, PAPER))
def over_end(ctx, t):
    a = S[6]; q1, q2 = a + .12, a + .72
    slide(ctx, t, a + .02, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 300, LIME), st(ctx, "¿QUÉ HACEMOS CON", 540, 280, 84), st(ctx, "LOS METALES?", 540, 402, 116, LIME)))
    for x, s, c, q in ((290, "SACARLOS", CY, q1), (790, "NO TOCAR", MAG, q2)):
        if t > q: scaled(ctx, x, 1230, bounce(t, q) * (1 + .03 * math.sin((t - q) * 6)), lambda: (gq.rrect(ctx, x - 226, 1170, 460, 150, 75), ctx.set_source_rgba(0, 0, .06, .5), ctx.fill(), gq.rrect(ctx, x - 230, 1155, 460, 150, 75), ctx.set_source_rgba(*c, 1), ctx.fill_preserve(), ctx.set_source_rgba(*PAPER, 1), ctx.set_line_width(9), ctx.stroke(), st(ctx, s, x, 1254, 70, INK if x < 500 else WHITE)))
    if t > TE: scaled(ctx, 540, 1395, bounce(t, TE), lambda: tag(ctx, "TE LEO EN LOS COMENTARIOS", 540, 1395, 50, LIME))

TEND = S[6] + D[6] - 0.95
SWEEPS = [(S[1], 1), (S[2], -1), (S[3], 1), (S[4], -1), (S[5], 1), (S[6], -1)]; PUSH = [NM - .12, DOWN - .05, OP - .94, CON - .05]
BOOMS = [(LAND, 20), (DR + .3, 8), (SK0 + .83, 9), (SK1, 18), (CAR, 20), (PER + .35, 8), (OP, 12)]
def push(arr, t, tc):
    u = abs(t - tc) / .12
    if u >= 1: return arr
    d = int(220 * (1 - u) ** 2 * (1 if t < tc else -1)); return np.ascontiguousarray(np.roll(arr, d, 1)) if d else arr
def frame(t):
    arr = SC.frame_bgra(t)
    for tc in PUSH: arr = push(arr, t, tc)
    sf = gq.surface(arr); ctx = cairo.Context(sf)
    f = over_hook if t < S[1] else over_robot if t < S[2] else over_mtn if t < S[3] else over_nail if t < S[4] else over_core if t < S[5] else over_mine if t < S[6] else over_end
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *NAVY, 0); g.add_color_stop_rgba(0.35, *NAVY, 0.50); g.add_color_stop_rgba(1, *NAVY, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); f(ctx, t)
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
    rk.run(frame, tl, OUT, "vacamarina", "Vaca marina",
           [("ding", .1, 0.2), ("whoosh", .25, 0.16), ("riser", LAND - 1.5, 0.13), ("boom", LAND, 0.6), ("whoosh", LAND + .1, 0.18), ("whoosh", DR - .1, 0.24), ("boom", DR + .3, 0.35), ("pop", DR + .45, 0.22),
            ("whoosh", S[1], 0.26), ("pop", S[1] + .75, 0.22), ("pop", S[1] + 1.15, 0.22), ("whoosh", NM - .12, 0.24), ("pop", NM + .75, 0.24), ("pop", NM + 1.15, 0.24), ("whoosh", COW - .2, 0.22), ("boom", COW + .5, 0.35), ("ding", COW + .5, 0.2),
            ("whoosh", S[2], 0.25), ("whoosh", SK0, 0.22), ("boom", SK0 + .83, 0.4), ("riser", SK1 - 1.2, 0.12), ("boom", SK1, 0.5), ("pop", TOP - .1, 0.22), ("pop", TOP + .15, 0.22), ("whoosh", AG - .1, 0.24), ("ding", AG + .4, 0.28),
            ("whoosh", S[3], 0.25), ("whoosh", CAR - .5, 0.24), ("boom", CAR, 0.6), ("pop", CAR + .12, 0.22), ("whoosh", DOWN - .1, 0.25), ("pop", DOWN + .1, 0.22), ("riser", DOWN + .3, 0.1), ("ding", HRS + .35, 0.28),
            ("whoosh", S[4], 0.24), ("whoosh", CO1 + .2, 0.24), ("pop", CO1 + .6, 0.2), ("pop", SP, 0.28), ("pop", SP + .45, 0.22), ("pop", SP + .7, 0.22), ("whoosh", MN - .15, 0.22), ("ding", MN + .1, 0.26), ("ding", MN + .35, 0.16),
            ("whoosh", S[5], 0.24), ("whoosh", US - .1, 0.22), ("whoosh", PER - .15, 0.25), ("boom", PER + .4, 0.35), ("ding", PER + .5, 0.2), ("whoosh", OP - .94, 0.24), ("riser", OP - .9, 0.1), ("boom", OP, 0.45)] + [("pop", OP + .25 + i * .12, 0.2) for i in range(4)] + [
            ("whoosh", PRO - .05, 0.22)] + [("pop", PRO + .35 + i * .28, 0.2) for i in range(3)] + [("whoosh", CON - .05, 0.26), ("pop", CON + .1, 0.26), ("ding", NOC, 0.24),
            ("whoosh", S[6], 0.24), ("pop", S[6] + .12, 0.28), ("pop", S[6] + .72, 0.28), ("ding", TE, 0.2)],
           style="synthwave", seed=251,
           stills=[0.0, 1.3, LAND + .3, DR + .8, S[1], S[1] + 1.6, NM + 1.4, COW + .7, S[2] + .6, SK0 + .8, SK1 + .5, AG + .9, S[3] + .8, CAR + .1, CAR + 1.1, DOWN + .7, HRS + .6, S[4] + .5, CO1 + .7, SP + .9, MN + .8, S[5] + .7, US + .6, PER + .8, OP - .4, OP + .8, PRO + 1.2, CON + .5, NOC + .5, S[6] + 1, TE + .6, TEND + 1.2])
