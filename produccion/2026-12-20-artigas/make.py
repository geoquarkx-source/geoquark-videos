"""Reel 20/12/2026 — Rincón de Artigas (Uruguay–Brasil), PARTE 1. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
NAV = (.05, .27, .24); CREAM = (1, .965, .88); LIME = (.76, .93, .28); SKY = (.40, .82, .98); YEL = (1, .83, .25); GRN = (.07, .58, .30); GREEN = (.07, .60, .32); RED = (.89, .20, .36); AMA = LIME; DK = (.03, .14, .13); INK = DK; GR = [(.62, .83, .30), (.43, .72, .26), (.22, .52, .28)]

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=24, nums=NUMS, minc=3), HL, y=1580, size=56, box=LIME)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("¿El", 2.38), ("Uruguay", 3.22), ("¡es", 4.75)], 1: [("237", 1.57), ("¡Más", 4.49)], 2: [("Según", .79), ("confundieron", 3.4), ("¡Y", 5.27)], 3: [("Lo", .89), ("78", 1.95), ("Brasil", 4.02), ("ya", 5.4)], 4: [("Brasil", 1.9), ("¿Quiénes", 3.7), ("Según", 4.78), ("¡más", 5.75)], 5: [("72", .95), ("Y", 2.48), ("¡eso", 3.43)], 6: [("Te", .64), ("Y", 1.58), ("mañana,", 2.52), ("la", 3.22), ("¡La", 4.03)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=371, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (110, 180, 235); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("artigas", TOTAL + 0.1, W, H, P)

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
def mini(ctx, x, y, r, t, dr=1):
    """molinito que gira arriba del cartel"""
    poly(ctx, [(x - 7, y), (x + 7, y), (x + 12, y + 96), (x - 12, y + 96)]); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(12); ctx.stroke_preserve(); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    for c, lw in ((DK, 12), (None, 0)):
        for i in range(3):
            ctx.save(); ctx.translate(x, y); ctx.rotate(dr * t * 4.2 + i * 2.0944); poly(ctx, [(-5, 0), (-15, -r * .34), (-3, -r), (4, -r), (6, 0)])
            if c: ctx.set_source_rgba(*c, 1); ctx.set_line_width(lw); ctx.stroke()
            else: ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); poly(ctx, [(-5, -r * .82), (4, -r * .82), (4, -r), (-3, -r)]); ctx.set_source_rgba(*RED, 1); ctx.fill()
            ctx.restore()
    ctx.new_path(); ctx.arc(x, y, 12, 0, 7); ctx.set_source_rgba(*YEL, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(5); ctx.stroke()
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=CREAM, c2=LIME, b=None, h=300, still=False):
    """cartel = tranquera de campo: tablero verde botella con pasto que se mueve abajo y dos molinitos girando; entra de costado, empujado por el viento"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 10) * math.cos(u * 14); y = 218; x, w = 46, 988
    ctx.save(); ctx.translate((1 - k) * -700, 0); ctx.translate(540, y + h / 2); ctx.rotate(.005 * math.sin(t * 2.4) + (1 - k) * .10); ctx.translate(-540, -y - h / 2)
    mini(ctx, x + 96, y - 66, 74, t); mini(ctx, x + w - 96, y - 66, 74, t + .4, -1)
    gq.rrect(ctx, x - 2, y + 12, w + 4, h + 6, 34); ctx.set_source_rgba(*DK, .40); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 32); ctx.clip(); ctx.set_source_rgba(*NAV, 1); ctx.paint()
    for q in range(3): yy = y + 60 + q * 80; off = (t * (260 + 70 * q) + q * 400) % (w + 500) - 250; ctx.move_to(x + off - 190, yy); ctx.curve_to(x + off - 60, yy - 26, x + off + 40, yy + 26, x + off + 190, yy - 4); ctx.set_source_rgba(1, 1, 1, .10); ctx.set_line_width(9); ctx.stroke()
    for q in range(62): gx = x + q * 16.2; hh = 24 + 16 * math.sin(q * 2.7) ** 2; sw = 9 * math.sin(t * 6 + q * .35); poly(ctx, [(gx - 8, y + h), (gx + 12, y + h), (gx + 4 + sw, y + h - hh)]); ctx.set_source_rgba(*GR[q % 3], 1); ctx.fill()
    ctx.restore()
    gq.rrect(ctx, x, y, w, h, 32); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(13); ctx.stroke_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(4); ctx.stroke()
    if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .36, s1, c1, maxw=900)
    else: st(ctx, l1, 540, y + 100, min(s1, 92) * .80, c1, maxw=880); st(ctx, l2, 540, y + 240, min(s2, 146) * .96, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=DK):
    """etiqueta = veleta: flecha con cola"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.62; tw = min(920, ctx.text_extents(s)[4] + size * 1.3); p = h * .42; x = min(max(x, tw / 2 + p + 22), W - 22 - p - tw / 2); x0, x1, y0, y1 = x - tw / 2, x + tw / 2, y - h / 2, y + h / 2
    for dy, c, lw in ((9, (*DK, .42), 10), (0, (*DK, 1), 14), (0, (*fill, 1), 0)):
        poly(ctx, [(x0 - p, y0 + dy), (x1, y0 + dy), (x1 + p, y + dy), (x1, y1 + dy), (x0 - p, y1 + dy), (x0 - p * .25, y + dy)]); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(*c)
        if lw: ctx.set_line_width(lw); ctx.stroke_preserve()
        ctx.fill()
    st(ctx, s, x + p * .1, y + size * 0.36, size, fg, maxw=tw - size * .5)
def poptag(ctx, t, a, s, x, y, size, fill, fg=DK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición ASPA: un aspa gigante barre la pantalla como un abanico y la destapa en la segunda vuelta
def flaps(ctx, t, tc, n):
    u = (t - tc) / .32
    if not -1 < u < 1: return
    ctx.save()
    if n % 2: ctx.translate(W, 0); ctx.scale(-1, 1)
    px, py, R = -160, H + 260, 2700; a0, a1 = -1.72, .12; lead = a0 + (a1 - a0) * (ease(u + 1) if u < 0 else 1); tail = a0 + (a1 - a0) * (ease(u) if u > 0 else 0)
    ctx.new_path(); ctx.move_to(px, py); ctx.arc(px, py, R, tail, max(lead, tail + .001)); ctx.close_path(); ctx.save(); ctx.clip(); ctx.set_source_rgba(*GR[1], 1); ctx.paint()
    for i in range(13): r = 260 + i * 190; ctx.new_path(); ctx.arc(px, py, r, a0, a1); ctx.set_source_rgba(*[GR[0], SKY, GR[2], LIME][i % 4], 1); ctx.set_line_width(70 + 30 * math.sin(i * 2.2)); ctx.stroke()
    for i in range(40): r = 400 + (i * 397) % 2000; an = a0 + ((i * .173 + t * 1.6) % 1) * (a1 - a0); ctx.new_path(); ctx.arc(px, py, r, an, an + .16); ctx.set_source_rgba(1, 1, 1, .85); ctx.set_line_width(11); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    for an in ([lead] if u < 0 else [tail]):
        ctx.save(); ctx.translate(px, py); ctx.rotate(an); poly(ctx, [(0, -70), (700, -190), (R, -26), (R, 30), (0, 70)]); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(26); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve(); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
        for xx in (1500, 1760): poly(ctx, [(xx, -190 + (xx - 700) * .082), (xx + 130, -190 + (xx - 570) * .082), (xx + 130, 34), (xx, 38)]); ctx.set_source_rgba(*RED, 1); ctx.fill()
        ctx.restore()
    ctx.restore()
# ---- cortes dentro de la frase: RÁFAGA de viento, cintas onduladas que cruzan
ADV = [KM - .055, RES - .055]
def advance(t): return SC.frame_bgra(t)
def tapes(ctx, t):
    for n, tc in enumerate(ADV):
        u = (t - tc) / .28
        if not -1 < u < 1: continue
        ctx.save()
        if n % 2: ctx.translate(W, 0); ctx.scale(-1, 1)
        N_ = 9; B_ = H / N_
        for i in range(N_):
            d = .09 * (i * 5 % 4); e = ease(min(1, max(0, (u + 1 - d) / (1 - .30)))) if u < 0 else 1; f = ease(min(1, max(0, (u - d * .8) / .74))) if u > 0 else 0; x0, x1 = -300 + f * (W + 600), -300 + e * (W + 600)
            if x1 - x0 < 2: continue
            wv = lambda x, y: y + 34 * math.sin(x * .006 + i + t * 9); xs = np.linspace(x0, x1, 24)
            poly(ctx, [(x, wv(x, i * B_ - 40)) for x in xs] + [(x1 + 130, wv(x1, i * B_ + B_ / 2))] + [(x, wv(x, i * B_ + B_ + 40)) for x in xs[::-1]]); ctx.set_source_rgba(*[SKY, CREAM, LIME, GR[1]][i % 4], 1); ctx.fill()
            ctx.new_path(); [ctx.line_to(x, wv(x, i * B_ + B_ * .45)) for x in xs]; ctx.set_source_rgba(1, 1, 1, .8); ctx.set_line_width(12); ctx.stroke()
        ctx.restore()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))

# ------------------------------------------------ overlays
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def part(ctx, t):
    """PARTE 1 fija arriba"""
    ctx.save(); ctx.translate(540, 152); ctx.rotate(-.02); gq.rrect(ctx, -178, -42, 356, 86, 43); ctx.set_source_rgba(*RED, 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(8); ctx.stroke(); st(ctx, "PARTE 1", 0, 22, 58, CREAM); ctx.restore()
def over0(ctx, t):
    if t < PRO - .05: slab(ctx, t, -1, "BRASIL LEVANTÓ UN", "PARQUE GIGANTE", 92, 146, still=True)
    elif t < URU - .05: slab(ctx, t, PRO - .05, "¿EL", "PROBLEMA?", 92, 160, c2=YEL)
    elif t < SUY - .05: slab(ctx, t, URU - .05, "URUGUAY DICE QUE", "PARTE DE LA TIERRA...", 92, 126, c2=SKY)
    else: slab(ctx, t, SUY - .05, "PARTE DE LA TIERRA", "¡ES SUYA!", 92, 172, c2=SKY)
    src(ctx, "Parque eólico Coxilha Negra (Eletrobras) · La República, 4/12/2026 · Recreación 3D", popk(t, .5))
def over1(ctx, t):
    a = S[1]
    if t < KM - .05: slab(ctx, t, a + .02, "ES EL RINCÓN", "DE ARTIGAS", 92, 156)
    elif t < BUE - .05: slab(ctx, t, KM - .05, "¡MIDE", cnt(t, KM, KM + 1.6, 0, 237) + " KM²!", 92, 170)
    else: slab(ctx, t, BUE - .05, "¡MÁS GRANDE QUE", "BUENOS AIRES!", 92, 144, c2=YEL)
    if t < KM - .3:
        x, y = at("uy", t); poptag(ctx, t, a + .25, "URUGUAY", x, min(y, 1340), 50, SKY, b=P["tri"] + .35)
        x, y = at("br", t); poptag(ctx, t, a + .35, "BRASIL", x, max(y, 640), 50, GRN, CREAM, b=P["tri"] + .35)
    if t > BUE + .3:
        x, y = at("c1", t); poptag(ctx, t, BUE + .3, "237 km²", 800, y + 30, 58, LIME); x, y = at("c2", t); poptag(ctx, t, BUE + .45, "204 km²", 800, min(y - 20, 1350), 58, YEL)
    src(ctx, "Tamaño real en el mapa · Superficie: El Observador, 12/5/2026" if t < BUE - .05 else "Ciudad de Buenos Aires: Estadística y Censos (GCBA) · Misma escala, formas esquemáticas", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < SEU - .05: slab(ctx, t, a + .02, "¿CÓMO", "EMPEZÓ?", 92, 160)
    elif t < CON - .05: slab(ctx, t, SEU - .05, "SEGÚN URUGUAY,", "EN 1856...", 92, 158, c2=SKY)
    elif t < COR - .05: slab(ctx, t, CON - .05, "¡CONFUNDIERON", "2 ARROYOS!", 92, 158)
    else: slab(ctx, t, COR - .05, "¡Y LA FRONTERA", "QUEDÓ CORRIDA!", 92, 140, c2=YEL)
    if t > CON:
        x, y = at("e1", t); poptag(ctx, t, CON + .55, "Arroyo Maneco", 285, 1365, 42, SKY, b=COR + .2); poptag(ctx, t, CON + .75, "Arroyo Moirões", 800, 1365, 42, SKY, b=COR + .2)
    poptag(ctx, t, COR + .75, "¡Esto quedó en Brasil!", 540, 1355, 52, LIME)
    src(ctx, "Versión uruguaya del error (tesis de la U. de Brasilia, 2025) · Esquema, no a escala", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < REC - .05: slab(ctx, t, a + .02, "¿Y LO", "MÁS LOCO?", 92, 162)
    elif t < RES - .05: slab(ctx, t, REC - .05, "LO RECLAMÓ RECIÉN", cnt(t, P["y0"], P["y1"], 0, 78) + " AÑOS DESPUÉS", 92, 138, c2=YEL)
    elif t < CER - .05: slab(ctx, t, RES - .05, "BRASIL RESPONDE:", "ESE LÍMITE...", 92, 146, c2=LIME)
    else: slab(ctx, t, CER - .05, "¡YA ESTÁ", "CERRADO!", 92, 168, c2=LIME)
    src(ctx, "Primera nota uruguaya: 10/8/1934 (El Observador)" if t < RES - .05 else "Brasil: lo fijaron el tratado de 1851 y las actas de 1853 a 1857 (nota de 1989)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < FUN - .05: slab(ctx, t, a + .02, "EN", "1985...", 92, 176, c2=YEL)
    elif t < QUI - .05: slab(ctx, t, FUN - .05, "BRASIL FUNDÓ", "UN PUEBLO AHÍ", 92, 144, c2=LIME)
    elif t < CRO - .05: slab(ctx, t, QUI - .05, "¿QUIÉNES", "LO LLENARON?", 92, 150)
    elif t < MAS - .05: slab(ctx, t, CRO - .05, "SEGÚN UNA", "CRÓNICA DE 2011...", 92, 134)
    else: slab(ctx, t, MAS - .05, "¡MÁS URUGUAYOS", "QUE BRASILEÑOS!", 92, 136, c2=SKY)
    src(ctx, "Vila Thomaz Albornoz · La cantidad de muñecos es ilustrativa" if t < CRO - .05 else "Crónica de Rodrigues y Mascarenhas, revista Fora de Pauta, 2011 · No es un censo", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < AVI - .05: slab(ctx, t, a + .02, "HOY EL PARQUE TIENE", cnt(t, a + .1, a + 1.3, 0, 72) + " MOLINOS", 92, 156)
    elif t < ESO - .05: slab(ctx, t, AVI - .05, "Y URUGUAY", "AVISÓ:", 92, 168, c2=SKY)
    else: slab(ctx, t, ESO - .05, "¡ESO NO TE", "DA LA RAZÓN!", 92, 154, c2=SKY)
    src(ctx, "72 = parque completo; una parte llega a la zona reclamada · La República y El Observador" if t < AVI - .05 else "Nota verbal de junio de 2025 (resumida) · Uruguay insistió en la 68.ª Comisión de Límites", popk(t, a + .3))
def follow(ctx, t):
    """botón Seguir grande con dedo que lo toca"""
    u = t - SEG
    if u <= 0 or t > ISL + .12: return
    out = ease(prog(t, ISL - .12, ISL + .12)); ctx.save(); ctx.translate(0, 1500 * out)
    tap = SEG + .95; on = t > tap; cy = 800; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GREEN if on else RED), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CREAM, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(AMA if i % 2 else CREAM), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*AMA, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > MAN: scaled(ctx, 540, 1060, bounce(t, MAN), lambda: tag(ctx, "MAÑANA: PARTE 2", 540, 1060, 78, YEL))
    ctx.restore()
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿DE QUIÉN", "ES?", 92, 176)
    elif t < MAN - .05: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 92, 150, c2=YEL)
    elif t < ISL - .05: slab(ctx, t, MAN - .05, "MAÑANA,", "LA PARTE 2", 92, 160, c2=YEL)
    else: slab(ctx, t, ISL - .05, "¡LA ISLA DONDE VIVIÓ", "UN SOLO HOMBRE!", 92, 136, c2=SKY)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, SKY, b=SEG - .05); follow(ctx, t)
    src(ctx, "Isla Brasilera: también la reclama Uruguay", popk(t, ISL + .2) if t > ISL else 0)

TEND = S[6] + D[6] + .05
BOOMS = [(P["flag"] + .28, 14), (P["c1"] + .34, 12), (P["c2"] + .34, 16), (P["pad"] + .26, 18), (P["stp"] + .13, 12), (P["fun"] + .28, 9)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = advance(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t)
    part(ctx, t) if t < TEND else None
    tapes(ctx, t)
    for j in range(1, NS): flaps(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "MAÑANA: PARTE 2", 540, 1330, 56, AMA))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "whoosh", "sweep_down")[j % 3], S[j] - .34, .26), E("thump", S[j] - .04, .28))] + [E("tape", ADV[0] - .22, .34), E("swish", ADV[1] - .22, .30), E("tape", ADV[1] + .05, .24)]
    rk.run(frame, tl, OUT, "artigas", "Rincón de Artigas, parte 1",
           cut + [E("swish", .12, .2)] + [E("pop" if i % 2 else "tick", P["grow"] + i * .15, .22) for i in range(8)] + [E("glitch", PRO, .22), E("slide", P["flag"], .24), E("boom", P["flag"] + .28, .44), E("chime", SUY, .26)]
           + [E("blip", S[1] + .25, .2), E("pop", S[1] + .38, .2), E("impact", P["tri"], .28), E("blip", P["tri"] + .6, .22), E("thump", P["c1"] + .34, .44)] + [E("tick", KM + .4 + i * .11, .16) for i in range(10)] + [E("slide", P["c2"], .22), E("boom", P["c2"] + .34, .44), E("sparkle", BUE + .6, .24)]
           + [E("click", P["put"] + i * .09, .18) for i in range(8)] + [E("pop", P["sig"], .3), E("blip", P["sig"] + .18, .28), E("glitch", P["sig"] + .6, .18)] + [E("swish", P["moj"], .26)] + [E("tick" if i % 2 else "pop", P["moj"] + .42 + i * .07, .2) for i in range(12)] + [E("impact", COR + .8, .3)]
           + [E("tape", P["y0"], .26)] + [E("tick", P["y0"] + i * .11, .18) for i in range(15)] + [E("ding", P["y1"], .3), E("boom", P["pad"] + .26, .5), E("click", P["clk"] + .06, .42)]
           + [E("pop" if i % 2 else "thump", P["hs"] + i * .12, .24) for i in range(6)] + [E("slide", P["fun"], .2), E("thump", P["fun"] + .28, .36), E("blip", QUI, .24)] + [E("pop" if i % 2 else "blip", P["ppl"] + i * .12, .26) for i in range(7)] + [E("sparkle", MAS + 1.0, .22)]
           + [E("tick" if i % 2 else "click", P["f0"] + .1 + i * .09, .2) for i in range(13)] + [E("ding", P["f0"] + 1.35, .24), E("swish", P["note"], .28), E("thump", P["stp"] + .13, .5)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", MAN, .26), E("swish", P["isl"], .3), E("chime", P["isl"] + .6, .3), E("pop", TEND + .25, .26)],
           style="trap", seed=371,
           stills=[0.0, 1.0, PRO + .4, URU + .7, SUY + .5, S[1] - .2, S[1] - .04, S[1] + .14, S[1] + .4, KM - .4, KM - .12, KM + .9, BUE + .9, S[2] + .5, SEU + 1.2, CON + 1, COR + .4, COR + 1.2, REC + 1, SET + 1.5, RES + .3, CER + .5, S[4] + .9, FUN + .8, QUI + .5, CRO + .5, MAS + 1.2, S[5] + 1.4, AVI + .4, ESO + .8, S[6] + .5, LEO + .6, SEG + .5, MAN + .5, ISL + .3, ISL + 1.3, TEND + .2, TEND + .9])
