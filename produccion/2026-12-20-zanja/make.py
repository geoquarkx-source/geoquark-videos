"""Reel 20/12/2026 — Chile, la zanja en la frontera con Perú y Bolivia. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
NAV = (.075, .14, .23); CREAM = (1, .955, .86); YEL = (1, .76, .10); SKY = (.36, .80, .96); ORG = (1, .48, .12); GREEN = (.10, .58, .36); RED = (.91, .22, .15); CHO = NAV; AMA = YEL; AQU = SKY; DK = (.04, .08, .14); INK = DK; DIRT = (.66, .36, .18); DIRT2 = (.48, .24, .13)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=24, nums=NUMS, minc=3), HL, y=1580, size=56, box=YEL)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("en", 1.7), ("¡Y", 3.69)], 1: [("Ya", 2.17), ("¡y", 3.91)], 2: [("los", 1.91), ("86%.", 3.9), ("Sus", 5.64), ("¡Y", 8.41)], 3: [("¡Pero", 1.52)], 4: [("Acá", .95), ("Las", 2.69), ("las", 3.6), ("Pero", 5.45), ("¡todavía", 6.4)], 5: [("La", 1.44), ("Con", 4.2), ("¡apenas", 5.34)], 6: [("Te", 1.11), ("Y", 2.16), ("¡todos", 3.24)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=361, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (110, 180, 235); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("zanja", TOTAL + 0.1, W, H, P)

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
def poly(ctx, pts): ctx.new_path(); [ctx.line_to(*p) for p in pts]; ctx.close_path()
def hazard(ctx, x, y, w, h, off, c1=YEL, c2=DK, st_=64):
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); ctx.set_source_rgba(*c1, 1); ctx.paint(); ctx.set_source_rgba(*c2, 1); o = off % (2 * st_)
    q = x - 2 * st_ - h + o
    while q < x + w + st_: poly(ctx, [(q, y + h), (q + st_, y + h), (q + st_ + h, y), (q + h, y)]); ctx.fill(); q += 2 * st_
    ctx.restore()
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=CREAM, c2=YEL, b=None, h=300, still=False):
    """cartel = valla de obra: tablero azul con franjas de peligro que corren y dos balizas que titilan; entra girando como una hoja de valla"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 13); y = 212; x, w = 46, 988
    ctx.save(); ctx.translate(540, y + h); ctx.scale(1, max(.02, k)); ctx.rotate(.004 * math.sin(t * 2.6)); ctx.translate(-540, -y - h)
    for i, bx in enumerate((x + 92, x + w - 92)):
        on = math.sin(t * 9 + i * math.pi) > 0; ctx.rectangle(bx - 22, y - 16, 44, 22); ctx.set_source_rgba(*DK, 1); ctx.fill()
        if on:
            g = cairo.RadialGradient(bx, y - 36, 4, bx, y - 36, 96); g.add_color_stop_rgba(0, *ORG, .75); g.add_color_stop_rgba(1, *ORG, 0); ctx.set_source(g); ctx.arc(bx, y - 36, 96, 0, 7); ctx.fill()
        ctx.new_path(); ctx.arc(bx, y - 36, 30, 0, 7); ctx.set_source_rgba(*((1, .66, .22) if on else (.62, .22, .06)), 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(7); ctx.stroke(); ctx.arc(bx - 9, y - 46, 7, 0, 7); ctx.set_source_rgba(1, 1, 1, .8); ctx.fill()
    gq.rrect(ctx, x - 4, y + 10, w + 8, h + 8, 24); ctx.set_source_rgba(*DK, .40); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 22); ctx.clip(); ctx.set_source_rgba(*NAV, 1); ctx.paint(); hazard(ctx, x, y, w, 34, t * 60); hazard(ctx, x, y + h - 34, w, 34, -t * 60)
    gx = x + ((t * .33) % 1.6) * w - 100; poly(ctx, [(gx, y + 34), (gx + 70, y + 34), (gx - 30, y + h - 34), (gx - 100, y + h - 34)]); ctx.set_source_rgba(1, 1, 1, .07); ctx.fill(); ctx.restore()
    gq.rrect(ctx, x, y, w, h, 22); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(8); ctx.stroke()
    if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .36, s1, c1, maxw=900)
    else: st(ctx, l1, 540, y + 110, min(s1, 92) * .80, c1, maxw=880); st(ctx, l2, 540, y + 248, min(s2, 146) * .96, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=DK):
    """etiqueta = cartel vial con bulones"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.7; tw = min(960, ctx.text_extents(s)[4] + size * 2.0); x = min(max(x, tw / 2 + 26), W - 26 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 - 2, y0 + 8, tw + 4, h + 4, 18); ctx.set_source_rgba(*DK, .42); ctx.fill(); gq.rrect(ctx, x0, y0, tw, h, 18); ctx.set_source_rgba(*DK, 1); ctx.fill(); gq.rrect(ctx, x0 + 6, y0 + 6, tw - 12, h - 12, 13); ctx.set_source_rgba(*fill, 1); ctx.fill(); gq.rrect(ctx, x0 + 13, y0 + 13, tw - 26, h - 26, 9); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(3.5); ctx.stroke()
    for xx in (x0 + size * .52, x0 + tw - size * .52): ctx.new_path(); ctx.arc(xx, y, size * .13, 0, 7); ctx.set_source_rgba(*DK, 1); ctx.fill()
    st(ctx, s, x, y + size * 0.36, size, fg, maxw=tw - size * 1.6)
def poptag(ctx, t, a, s, x, y, size, fill, fg=DK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición PALA: una pala gigante empuja una ola de tierra que tapa todo y sigue de largo
ROCKS = [(np.random.default_rng(3).uniform(size=(90, 4)))][0]
def flaps(ctx, t, tc, n):
    u = (t - tc) / .33
    if not -1 < u < 1: return
    ctx.save()
    if n % 2: ctx.translate(W, 0); ctx.scale(-1, 1)
    L = W + 1300; hd = -420 + (ease(u + 1) if u < 0 else 1) * L; tl_ = -420 + (ease(u) if u > 0 else 0) * L
    ed = lambda i: 46 * math.sin(i * 1.7 + n) + 30 * math.sin(i * 3.1)
    ctx.new_path(); ctx.move_to(tl_ - (500 if u < 0 else 0), -20); [ctx.line_to(tl_ + (ed(i) if u > 0 else -500), i * 80) for i in range(26)]; [ctx.line_to(hd + 20, i * 80) for i in range(25, -1, -1)]; ctx.close_path(); ctx.set_source_rgba(*DIRT, 1); ctx.fill_preserve(); ctx.save(); ctx.clip()
    for j, (rx, ry, rs, rc) in enumerate(ROCKS):
        cx, cy, r = hd - 60 - rx * (W + 350), ry * H, 26 + 74 * rs; c = [DIRT2, (.84, .54, .28), (.58, .30, .16), (.95, .72, .40)][j % 4]; poly(ctx, [(cx + r * math.cos(q * 1.047 + rc * 6 + hd / 260) * (1 - .25 * ((q + j) % 2)), cy + r * math.sin(q * 1.047 + rc * 6 + hd / 260)) for q in range(6)]); ctx.set_source_rgba(*c, 1); ctx.fill()
    ctx.restore()
    for i in range(16):      # piedras que saltan adelante
        rr = ROCKS[i]; cx, cy, r = hd + 330 + 260 * rr[0], (i + .5) * H / 16 + 60 * math.sin(i * 5 + t * 20), 14 + 30 * rr[2]; poly(ctx, [(cx + r * math.cos(q * 1.257 + t * 9), cy + r * math.sin(q * 1.257 + t * 9)) for q in range(5)]); ctx.set_source_rgba(*(DIRT if i % 2 else DIRT2), 1); ctx.fill()
    for (off, col) in ((0, DK), (14, YEL)):      # hoja curva
        ctx.new_path(); ctx.move_to(hd + 280 - off, -60 + off); ctx.curve_to(hd - 40 + off, 500, hd - 40 + off, 1420, hd + 280 - off, H + 60 - off); ctx.line_to(hd + 190 - off, H + 60); ctx.curve_to(hd - 170 + off, 1420, hd - 170 + off, 500, hd + 190 - off, -60); ctx.close_path(); ctx.set_source_rgba(*col, 1); ctx.fill()
    for i in range(7): yy = 60 + i * 300; q = 1 - ((yy - H / 2) / (H / 2)) ** 2; xx = hd + 255 - 235 * max(0, q); poly(ctx, [(xx, yy - 60), (xx + 130, yy), (xx, yy + 60)]); ctx.set_source_rgba(.80, .86, .91, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()
# ---- cortes dentro de la frase: CINTAS DE PELIGRO que cruzan en diagonal, tapan y se sueltan
ADV = [YA - .055, CRI - .055]
def advance(t): return SC.frame_bgra(t)
def tapes(ctx, t):
    for n, tc in enumerate(ADV):
        u = (t - tc) / .30
        if not -1 < u < 1: continue
        ctx.save(); ctx.translate(W / 2, H / 2); ctx.rotate(-.42 if n % 2 else .42); N_ = 8; B_ = 2500 / N_
        for i in range(N_):
            d = .10 * (i % 4); e = ease(min(1, max(0, (u + 1 - d) / (1 - .34)))) if u < 0 else 1; f = ease(min(1, max(0, (u - d * .8) / .7))) if u > 0 else 0; s = 1 if i % 2 else -1; x0 = (-1500 + f * 3100) if s > 0 else (1500 - e * 3000); x1 = (-1500 + e * 3000) if s > 0 else (1500 - f * 3100); y = -1250 + i * B_
            if x1 > x0: hazard(ctx, x0, y, x1 - x0, B_ + 2, s * t * 500, *((YEL, DK) if i % 2 else (CREAM, RED)), st_=150); ctx.rectangle(x0, y, x1 - x0, 9); ctx.set_source_rgba(*DK, .55); ctx.fill()
        ctx.restore()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))

# ------------------------------------------------ overlays
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def over0(ctx, t):
    if t < FRO - .05: slab(ctx, t, -1, "¡CHILE ESTÁ CAVANDO", "UNA ZANJA!", 92, 146, still=True)
    elif t < MES - .05: slab(ctx, t, FRO - .05, "EN SU FRONTERA CON", "PERÚ Y BOLIVIA", 92, 136, c2=SKY)
    else: slab(ctx, t, MES - .05, "¡Y ESTE MES", "LA AGRANDA!", 92, 146)
    src(ctx, "Plan Escudo Fronterizo · 2.ª etapa desde el 9/12/2026 (The Clinic) · Recreación 3D", popk(t, .5))
def over1(ctx, t):
    a = S[1]
    if t < TRES - .05: slab(ctx, t, a + .02, "TIENE", "HASTA...", 92, 150)
    elif t < YA - .05: slab(ctx, t, TRES - .05, "¡3 METROS", "DE PROFUNDIDAD!", 100, 134)
    elif t < AHO - .05: slab(ctx, t, YA - .05, "YA HIZO", cnt(t, YA, YA + 1.0, 0, 26) + " KILÓMETROS", 92, 134)
    else: slab(ctx, t, AHO - .05, "¡Y AHORA SUMA", "+" + cnt(t, DIE - .3, DIE + .3, 0, 16) + " KM!", 92, 160, c2=SKY)
    if t > YA:
        for i, (n, s, c) in enumerate([("m0", "9,5 km", YEL), ("m1", "13,2 km", YEL), ("m2", "3,8 km", YEL)]):
            x, y = at(n, t); poptag(ctx, t, YA + .3 + i * .2, s, x - 205, y - 10, 46, c, b=AHO)
        for i, (n, s) in enumerate([("m3", "+2 km"), ("m4", "+2,2 km"), ("m5", "+12 km")]):
            x, y = at(n, t); poptag(ctx, t, AHO + .15 + i * .18, s, x + 190, y - 10, 46, SKY)
    src(ctx, "Mongabay, 1/4/2026 · Ancho: 3 metros" if t < YA - .05 else "Zanjas y camellones de tierra · Marcas fuera de escala · The Clinic y 24 Horas, 9/12/2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < ING - .05: slab(ctx, t, a + .02, "EL GOBIERNO DICE", "QUE FUNCIONA", 92, 140, c2=SKY)
    elif t < BAJ - .05: slab(ctx, t, ING - .05, "LOS INGRESOS", "IRREGULARES...", 92, 140)
    elif t < CRI - .05: slab(ctx, t, BAJ - .05, "BAJARON UN", cnt(t, BAJ, OCH + .3, 0, 86) + " %", 92, 170)
    elif t < NOF - .05: slab(ctx, t, CRI - .05, "SUS CRÍTICOS", "DICEN...", 92, 150, c2=SKY)
    elif t < VIC - .05: slab(ctx, t, NOF - .05, "QUE NO FRENA", "LA MIGRACIÓN", 92, 142, c2=SKY)
    else: slab(ctx, t, VIC - .05, "¡Y QUE PUEDE", "ATRAPAR VICUÑAS!", 92, 126)
    if t < CRI - .1:
        x, y = at("t1", t); poptag(ctx, t, ING + .1, "8.127", x, y + 70, 74, CREAM)
        x, y = at("t2", t); poptag(ctx, t, ING + .25, "?", x, y + 70, 74, CREAM, b=BAJ - .05); poptag(ctx, t, BAJ + .5, "1.144", x, 610, 80, CREAM)
    src(ctx, "Según el Gobierno: 8 meses de 2026 contra los mismos de 2025 (24 Horas, 9/12)" if t < CRI - .05 else "Académicos de la U. Alberto Hurtado: bajó por la coordinación policial (La Tercera, 27/3)" if t < VIC - .05 else "Riesgo señalado por especialistas en fauna (Mongabay, 1/4/2026)", popk(t, a + .3))
def over3(ctx, t):
    a = S[3]
    if t < CAM - .05: slab(ctx, t, a + .02, "PERÚ TAMBIÉN", "CAVÓ UNA", 92, 156)
    else: slab(ctx, t, CAM - .05, "¡PERO PARA", "ORDENAR CAMIONES!", 92, 124, c2=SKY)
    poptag(ctx, t, a + .5, "200 metros, en Tacna", 540, 1352, 54, YEL)
    src(ctx, "Gobierno Regional de Tacna, marzo de 2026 (CNN Chile, Andina)", popk(t, a + .3))
def over4(ctx, t):
    a = S[4]
    if t < ACA - .05: slab(ctx, t, a + .02, "¿Y LO", "MÁS LOCO?", 92, 162)
    elif t < MIN - .05: slab(ctx, t, ACA - .05, "ACÁ YA HUBO", "OTRA BARRERA", 92, 142, c2=SKY)
    elif t < ANT - .05: slab(ctx, t, MIN - .05, "¡CAMPOS DE", "MINAS!", 92, 176, c2=(1, .42, .30))
    elif t < SAC - .05: slab(ctx, t, ANT - .05, "LAS", "ANTIPERSONALES", 92, 136)
    elif t < TAN - .05: slab(ctx, t, SAC - .05, "LAS SACARON", "EN 2020", 92, 160, c2=SKY)
    elif t < TOD - .05: slab(ctx, t, TAN - .05, "PERO LAS", "ANTITANQUE...", 92, 146)
    else: slab(ctx, t, TOD - .05, "¡TODAVÍA", "ESTÁN!", 92, 170, c2=(1, .42, .30))
    poptag(ctx, t, ANT + .5, "177.725 en todo el país", 540, 1352, 52, YEL, b=TAN - .1)
    src(ctx, "Minas de los años 70 · Convención de Ottawa, 3/3/2020" if t < TAN - .05 else "Quedan zonas señalizadas cerca de Perú (El Dínamo, 14/9/2026)", popk(t, a + .3))
def over5(ctx, t):
    a = S[5]
    if t < FRM - .05: slab(ctx, t, a + .02, "¿Y CUÁNTO TAPA", "LA ZANJA?", 92, 156)
    elif t < CON - .05: slab(ctx, t, FRM - .05, "LA FRONTERA MIDE", "≈ " + cnt(t, FRM + .1, MIL + .9, 0, 1030) + " KM", 92, 154, c2=SKY)
    elif t < APE - .05: slab(ctx, t, CON - .05, "CON TODO", "LO NUEVO...", 92, 150)
    else: slab(ctx, t, APE - .05, "¡APENAS", "EL 4 %!", 92, 176, c2=(1, .62, .22))
    if t > APE: x, y = at("one", t); poptag(ctx, t, APE + .3, "1 de cada 25 km", x - 60, y + 210, 60, ORG)
    src(ctx, "Cuenta propia: (26,5 + 16,2) ÷ 1.030 km (170 con Perú + 860 con Bolivia, CIPER)", popk(t, a + .4))
def follow(ctx, t):
    """botón Seguir grande con dedo que lo toca"""
    u = t - SEG
    if u <= 0: return
    tap = SEG + 1.15; on = t > tap; cy = 800; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GREEN if on else RED), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CREAM, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(AMA if i % 2 else CREAM), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*AMA, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > DIA: scaled(ctx, 540, 1060, bounce(t, DIA), lambda: tag(ctx, "TODOS LOS DÍAS, UN CONFLICTO NUEVO", 540, 1060, 50, AMA))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿SIRVE", "O NO SIRVE?", 92, 156)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 92, 150)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1335, 52, SKY); follow(ctx, t)

TEND = S[6] + D[6] + .05
BOOMS = [(P["drop"] + .55, 18), (P["fall"] + .42, 14), (P["min"], 10), (P["at"], 14), (P["one"] + .05, 14)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = advance(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t)
    tapes(ctx, t)
    for j in range(1, NS): flaps(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN VIDEO NUEVO CADA DÍA", 540, 1330, 56, AMA))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "whoosh", "sweep_down")[j % 3], S[j] - .34, .26), E("thump", S[j] - .04, .28))] + [E("tape", ADV[0] - .22, .34), E("swish", ADV[1] - .22, .30), E("tape", ADV[1] + .05, .24)]
    rk.run(frame, tl, OUT, "zanja", "La zanja de Chile",
           cut + [E("thump", .75, .36), E("slide", 1.35, .2), E("blip", FRO, .2), E("thump", 2.9, .3), E("chime", MES, .24)]
           + [E("slide", P["rul"], .26)] + [E("tick", P["rul"] + .05 + i * .06, .2) for i in range(6)] + [E("ding", TRES + .25, .24)]
           + [E("tick", YA + i * .08, .16) for i in range(12)] + [E("pop", P["done"] + i * .18, .28) for i in range(3)] + [E("blip", P["more"] + i * .16, .28) for i in range(3)] + [E("impact", DIE + .3, .26)]
           + [E("thump", P["col"], .3), E("pop", ING + .1, .22), E("sweep_down", P["drop"], .34), E("boom", P["drop"] + .55, .5), E("sparkle", P["drop"] + .8, .2)]
           + [E("click", P["arr"] + i * .1, .2) for i in range(8)] + [E("swish", P["fall"] - .05, .3), E("thump", P["fall"] + .42, .5), E("pop", P["fall"] + .6, .26)]
           + [E("blip", S[3] + .5, .22), E("slide", P["trk"], .22), E("chime", CAM + .1, .24), E("chime", CAM + .35, .2)]
           + [E("glitch", ACA, .2)] + [E("pop" if i % 2 else "click", P["min"] + i * .09, .28) for i in range(5)] + [E("tick" if i % 2 else "pop", P["out"] + .1 + i * .085, .22) for i in range(12)] + [E("ding", SAC + .5, .24), E("swish", P["at"] - .4, .24), E("boom", P["at"], .44)] + [E("blip", P["at"] + .3 + i * .28, .24) for i in range(4)] + [E("impact", TOD, .3)]
           + [E("tick", P["seg"] + i * .055, .18) for i in range(25)] + [E("blip", CON, .2), E("impact", P["one"], .4), E("boom", P["one"] + .05, .34), E("sparkle", APE + .5, .24)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("swish", SEG, .22), E("click", SEG + 1.15, .4), E("sparkle", SEG + 1.22, .34), E("thump", DIA, .26), E("chime", TEND + .25, .26)],
           style="electro", seed=361,
           stills=[0.0, 1.0, FRO + .6, MES + .7, S[1] - .2, S[1] - .04, S[1] + .12, TRES + .6, YA - .16, YA - .03, YA + .12, YA + 1.2, DIE + .5, S[2] + .9, ING + .7, BAJ + .25, OCH + .6, CRI + .9, NOF + .8, VIC + .3, VIC + .8, VIC + 1.3, S[3] + .7, CAM + .8, S[4] + .5, MIN + .4, ANT + .6, SAC + .5, TOD + .5, S[5] + .6, MIL + .9, APE - .2, APE + .6, APE + 1.1, S[6] + .7, SEG + .7, SEG + 1.5, TEND + .8])
