"""Reel 20/12/2026 — Esequibo, PARTE 2: petróleo, Washington y La Haya. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
CHO = (.20, .07, .11); CREAM = (1, .95, .86); CER = (.89, .14, .36); AMA = (1, .75, .24); ROS = (1, .60, .72); AQU = (.45, .90, .84); WHITE = (1, 1, 1); DK = (.13, .04, .07); GREEN = (.05, .60, .40); RED = CER; INK = DK

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=24, nums=NUMS, minc=3), HL, y=1580, size=56, box=ROS)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("por", 2.0), ("¡Y", 3.74)], 1: [("¿Te", .72), ("Venezuela", 2.16), ("2/3:", 3.33), ("¡el", 3.9)], 2: [("apareció", .95), ("Una", 2.6), ("frente", 3.45), ("Hoy", 5.15), ("¡más", 6.1)], 3: [("según", .95), ("un", 1.71), ("le", 2.97), ("ceder", 3.97), ("Después,", 5.66), ("nuestra", 7.42)], 4: [("¡quizás", 1.75), ("Guyana", 2.76), ("Venezuela,", 4.49), ("quiere", 5.5)], 5: [("Si", .85), ("el", 2.05), ("¡Y", 4.29), ("Estados", 4.6), ("tiene", 5.2)], 6: [("Te", 1.79), ("Y", 2.86), ("¡cuando", 4.03), ("sale", 5.0)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=351, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (160, 130, 250); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("esequibo2", TOTAL + 0.1, W, H, P)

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
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=CREAM, c2=AMA, b=None, h=300, still=False):
    """cartel = chapa de barril: aros de metal arriba y abajo con remaches, y petróleo que chorrea del borde"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 13); y = 212; x, w = 46, 988
    ctx.save(); ctx.translate(540, y + h / 2); ctx.scale(1 + .10 * (1 - k), max(.02, k)); ctx.rotate(.004 * math.sin(t * 2.6)); ctx.translate(-540, -y - h / 2)
    gq.rrect(ctx, x - 6, y + 8, w + 12, h + 12, 40); ctx.set_source_rgba(*DK, .38); ctx.fill()
    ctx.set_source_rgba(*CHO, 1)          # gotas
    for i, (dx, ln, r) in enumerate([(70, 44, 15), (128, 20, 11), (300, 30, 12), (560, 22, 11), (742, 52, 16), (800, 26, 11), (930, 38, 14)]):
        q = (ln + 16 * math.sin(t * 1.7 + i * 1.9)) * min(1, u * 1.6 if not still else 1); ctx.rectangle(x + dx - r, y + h - 10, 2 * r, q + 10); ctx.fill(); ctx.new_path(); ctx.arc(x + dx, y + h + q, r * 1.18, 0, 7); ctx.fill()
        f = (t * .55 + i * .31) % 1
        if f > .55 and i in (0, 4): g = (f - .55) / .45; ctx.new_path(); ctx.arc(x + dx, y + h + q + 120 * g * g, r * .7 * (1 - g * .6), 0, 7); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 34); ctx.set_source_rgba(*CHO, 1); ctx.fill()
    for yy in (y + 6, y + h - 32):
        gq.rrect(ctx, x - 12, yy, w + 24, 26, 13); ctx.set_source_rgba(*CER, 1); ctx.fill(); ctx.rectangle(x - 4, yy + 5, w + 8, 4); ctx.set_source_rgba(1, 1, 1, .35); ctx.fill()
        for i in range(9): ctx.new_path(); ctx.arc(x + 40 + i * (w - 80) / 8, yy + 13, 6, 0, 7); ctx.set_source_rgba(*AMA, 1); ctx.fill()
    gx = x + ((t * .33) % 1.6) * w - 100; ctx.save(); ctx.rectangle(x, y + 34, w, h - 68); ctx.clip(); ctx.new_path(); [ctx.line_to(*p) for p in ((gx, y), (gx + 70, y), (gx - 30, y + h), (gx - 100, y + h))]; ctx.close_path(); ctx.set_source_rgba(1, 1, 1, .07); ctx.fill(); ctx.restore()
    if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .36, s1, c1, maxw=900)
    else: st(ctx, l1, 540, y + 108, min(s1, 92) * .80, c1, maxw=880); st(ctx, l2, 540, y + 248, min(s2, 146) * .96, c2, maxw=900)
    ctx.restore()
def part(ctx, t):
    """PARTE 2 fija arriba: gota/etiqueta"""
    ctx.save(); ctx.translate(540, 168); ctx.rotate(.02); gq.rrect(ctx, -178, -42, 356, 86, 43); ctx.set_source_rgba(*AQU, 1); ctx.fill_preserve(); ctx.set_source_rgba(*CHO, 1); ctx.set_line_width(8); ctx.stroke(); st(ctx, "PARTE 2", 0, 22, 58, CHO); ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=DK):
    """etiqueta = barrilito acostado: cuerpo con dos aros"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.66; tw = min(920, ctx.text_extents(s)[4] + size * 2.1); x = min(max(x, tw / 2 + 34), W - 34 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 - 5, y0 + 5, tw + 10, h + 8, 26); ctx.set_source_rgba(*DK, .42); ctx.fill(); gq.rrect(ctx, x0, y0, tw, h, 24); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*CHO, 1); ctx.set_line_width(7); ctx.stroke()
    for xx in (x0 + size * .34, x0 + tw - size * .34 - 14): gq.rrect(ctx, xx, y0 - 7, 14, h + 14, 7); ctx.set_source_rgba(*CHO, 1); ctx.fill()
    st(ctx, s, x, y + size * 0.36, size, fg, maxw=tw - size * 1.5)
def poptag(ctx, t, a, s, x, y, size, fill, fg=DK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición BARRILES: una fila de barriles gigantes rueda y arrastra una ola de petróleo
def flaps(ctx, t, tc, n):
    u = (t - tc) / .33
    if not -1 < u < 1: return
    dr = 1 if n % 2 == 0 else -1; ctx.save()
    if dr < 0: ctx.translate(W, 0); ctx.scale(-1, 1)
    R = 250; L = W + 2 * R + 260; hd = -R + (ease((u + 1) / 1) if u < 0 else 1) * L; tl_ = -R + (ease(u) if u > 0 else 0) * L - 60
    ctx.new_path(); ctx.move_to(tl_, -20); [ctx.line_to(tl_ + (60 * math.sin(i * .9 + t * 16) if u > 0 else -400), i * 80) for i in range(26)]; [ctx.line_to(hd, i * 80) for i in range(25, -1, -1)]; ctx.close_path(); ctx.set_source_rgba(*CHO, 1); ctx.fill()
    ctx.set_source_rgba(*ROS, .20)
    for j in range(5):
        for i in range(9):
            dx, dy = 110 + j * 215 + (i % 2) * 107, 60 + i * 225 + 260 * u
            if tl_ + 90 < dx < hd - 60: ctx.new_path(); ctx.move_to(dx, dy - 62); ctx.curve_to(dx + 40, dy - 6, dx + 42, dy + 12, dx + 36, dy + 26); ctx.arc(dx, dy + 22, 37, .1, math.pi - .1); ctx.curve_to(dx - 42, dy + 12, dx - 40, dy - 6, dx, dy - 62); ctx.set_source_rgba(*(CER, AMA, ROS, AQU)[(i + j + n) % 4], 1); ctx.fill()
    ctx.set_source_rgba(*ROS, .20)
    for i in range(7): yy = 130 + i * 290 + 40 * math.sin(i * 3); ctx.rectangle(max(tl_, hd - 900 - 60 * (i % 3)), yy, max(0, hd - max(tl_, hd - 900 - 60 * (i % 3))), 16); ctx.fill()
    for i in range(4):
        cx, cy = hd, 240 + i * 480; col = (CER, AMA, ROS, AQU)[(i + n) % 4]; ctx.save(); ctx.translate(cx, cy); ctx.rotate(hd / R)
        for r, c in ((R, CHO), (R - 16, col), (R - 62, CHO), (R - 74, col)): ctx.new_path(); ctx.arc(0, 0, r, 0, 7); ctx.set_source_rgba(*c, 1); ctx.fill()
        ctx.new_path(); ctx.arc(0, 0, 92, 0, 7); ctx.set_source_rgba(*CREAM, 1); ctx.fill(); ctx.new_path(); ctx.move_to(0, -70); ctx.curve_to(44, -8, 46, 14, 40, 30); ctx.arc(0, 26, 41, .1, math.pi - .1); ctx.curve_to(-46, 14, -44, -8, 0, -70); ctx.set_source_rgba(*CHO, 1); ctx.fill(); ctx.new_path(); ctx.arc(0, -R + 108, 20, 0, 7); ctx.fill(); ctx.restore()
    ctx.restore()
# ---- cortes dentro de la frase: TIJERETAZO; la imagen se parte en diagonal y las mitades se separan
ADV = [HOY - .055, WAS - .055]
def advance(t):
    for n, tc in enumerate(ADV):
        u = (t - tc + .13) / .46
        if 0 < u < 1:
            a = SC.frame_bgra(min(t, tc - .004)); b = SC.frame_bgra(max(t, tc + .04)); c = min(1, u / .30); e = ease(max(0, (u - .28) / .72)); s = 1 if n % 2 == 0 else -1; sl = .42 * s
            out = np.ascontiguousarray(b.copy()); sf = gq.surface(out); x = cairo.Context(sf); ia = gq.surface(np.ascontiguousarray(a)); yl = lambda X: H / 2 + sl * (X - W / 2)
            for q in (-1, 1):
                x.save(); x.translate(q * 260 * e * s, q * 1350 * e); x.rotate(q * .10 * e); x.new_path(); x.move_to(-900, yl(-900)); x.line_to(W + 900, yl(W + 900)); x.line_to(W + 900, H / 2 + q * 3000); x.line_to(-900, H / 2 + q * 3000); x.close_path(); x.clip(); x.set_source_surface(ia, 0, 0); x.paint()
                x.new_path(); x.move_to(-900, yl(-900)); x.line_to(W + 900, yl(W + 900)); x.set_source_rgba(*CREAM, min(1, c * 2)); x.set_line_width(34 * min(1, e * 8)); x.stroke(); x.restore()
            X = -200 + c * (W + 500)
            if e < .5:
                x.save(); x.translate(X + 900 * max(0, e), yl(X) + 900 * max(0, e) * sl); x.rotate(math.atan(sl))
                for q in (-1, 1):
                    x.save(); x.rotate(q * .24 * abs(math.cos(c * 9))); x.new_path(); x.move_to(60, 0); x.line_to(-430, -42 * q); x.line_to(-430, 12 * q); x.close_path(); x.set_source_rgba(.90, .93, .96, 1); x.fill_preserve(); x.set_source_rgba(*CHO, 1); x.set_line_width(8); x.stroke(); x.new_path(); x.arc(-540, -30 * q, 92, 0, 7); x.set_source_rgba(*CHO, 1); x.set_line_width(58); x.stroke_preserve(); x.set_source_rgba(*CER, 1); x.set_line_width(40); x.stroke(); x.restore()
                x.restore()
            sf.flush(); return out
    return SC.frame_bgra(t)
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))

# ------------------------------------------------ overlays
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def over0(ctx, t):
    if t < CED - .05: slab(ctx, t, -1, "CASI 1 BARRIL DE PETRÓLEO", "¡POR HABITANTE!", 92, 140, still=True)
    else: slab(ctx, t, CED - .05, "¡Y LE SUGIRIERON", "CEDER UN PEDAZO!", 92, 128, c2=ROS)
    poptag(ctx, t, .45, "por día", 540, 1335, 64, AMA, b=CED - .1)
    src(ctx, "Más de 1 millón de barriles/día y 1.025.334 habitantes (≈1 cada uno)" if t < CED - .05 else "Según Reuters, 19/11/2026 · Corte ilustrativo, personajes inventados", popk(t, .3))
def over1(ctx, t):
    a = S[1]
    if t < REC - .05: slab(ctx, t, a + .02, "ES", "GUYANA", 92, 170)
    elif t < VEN - .05: slab(ctx, t, REC - .05, "¿TE ACORDÁS DE LA", "PARTE 1?", 88, 160, c2=AQU)
    elif t < TER - .05: slab(ctx, t, VEN - .05, "VENEZUELA", "RECLAMA...", 92, 150)
    elif t < ESQ - .05: slab(ctx, t, TER - .05, "VENEZUELA RECLAMA", "2/3 DEL PAÍS", 88, 148, c2=ROS)
    else: slab(ctx, t, ESQ - .05, "¡EL", "ESEQUIBO!", 92, 160, c2=ROS)
    if t > VEN + .25:
        x, y = at("ve", t); poptag(ctx, t, VEN + .3, "VENEZUELA", max(210, x), y + 70, 46, AMA); x, y = at("gy", t); poptag(ctx, t, VEN + .45, "GUYANA", x + 60, y + 40, 46, AQU)
    src(ctx, "≈160.000 km², administrados por Guyana · Mapa: Natural Earth", popk(t, a + .3))
def over2(ctx, t):
    a = S[2]
    if t < APA - .05: slab(ctx, t, a + .02, "EN", "2015", 92, 176)
    elif t < UNA - .05: slab(ctx, t, APA - .05, "¡APARECIÓ", "PETRÓLEO!", 92, 156)
    elif t < HOY - .05: slab(ctx, t, UNA - .05, "UNA PARTE, FRENTE A LA", "ZONA EN DISPUTA", 88, 134, c2=ROS)
    elif t < PIS - .05: slab(ctx, t, HOY - .05, "HOY SACAN", "POR DÍA...", 92, 150)
    else: slab(ctx, t, PIS - .05, "¡MÁS DE 60 PISCINAS", "OLÍMPICAS!", 88, 150, c2=AQU)
    if UNA + .6 < t < HOY - .1:
        x, y = at("bw", t); poptag(ctx, t, UNA + .7, "frente al Esequibo", 400, y - 120, 44, ROS); x, y = at("be", t); poptag(ctx, t, UNA + .95, "frente al resto de Guyana", 660, y + 165, 44, AMA)
    if t > PIS - .1: v = int(min(63, max(0, prog(t, P["fill"][0], P["fill"][1]) * 63))); poptag(ctx, t, PIS - .05, f"{v} piscinas" if v < 63 else "≈ 63 piscinas por día", 540, 1366, 60, AMA)
    src(ctx, "Bloque Stabroek, dibujo esquemático (Modern Diplomacy, 13/12/2026)" if t < HOY - .05 else "1 millón de barriles × 159 litros ÷ 2,5 millones de litros por piscina", popk(t, a + .5))
def over3(ctx, t):
    a = S[3]
    if t < REU - .05: slab(ctx, t, a + .02, "EN", "SEPTIEMBRE", 92, 160)
    elif t < FUN - .05: slab(ctx, t, REU - .05, "SEGÚN", "REUTERS...", 92, 156)
    elif t < SUG - .05: slab(ctx, t, FUN - .05, "UN FUNCIONARIO DE", "ESTADOS UNIDOS", 88, 136)
    elif t < PAR - .05: slab(ctx, t, SUG - .05, "LE SUGIRIÓ", "A GUYANA", 92, 156, c2=AQU)
    elif t < WAS - .05: slab(ctx, t, PAR - .05, "¡CEDER", "UNA PARTE!", 92, 156, c2=ROS)
    elif t < NOC - .05: slab(ctx, t, WAS - .05, "DESPUÉS,", "WASHINGTON ACLARÓ", 92, 124)
    else: slab(ctx, t, NOC - .05, "“NUESTRA POSTURA", "NO CAMBIÓ”", 88, 156, c2=AQU)
    src(ctx, "Reuters, 19/11, con tres fuentes · Él habló de charlas “preliminares”" if t < WAS - .05 else "Departamento de Estado; Rubio lo repitió en diciembre (El Nacional, 4/12)", popk(t, a + .3))
def over4(ctx, t):
    a = S[4]
    if t < HAY - .05: slab(ctx, t, a + .02, "AHORA DECIDE", "LA CORTE", 92, 160)
    elif t < SEM - .05: slab(ctx, t, HAY - .05, "LA CORTE DE", "LA HAYA", 92, 170)
    elif t < GUY - .05: slab(ctx, t, SEM - .05, "¡QUIZÁS EN", "SEMANAS!", 92, 162, c2=ROS)
    elif t < VNO - .05: slab(ctx, t, GUY - .05, "GUYANA DICE QUE", "VA A CUMPLIR", 92, 142, c2=AQU)
    else: slab(ctx, t, VNO - .05, "VENEZUELA, QUE NO:", "QUIERE NEGOCIAR", 88, 136)
    src(ctx, "Sin fecha oficial · Audiencias: mayo de 2026" if t < GUY - .05 else "Venezuela no reconoce que la Corte pueda decidir (Diario las Américas, 26/9)", popk(t, a + .3))
def over5(ctx, t):
    a = S[5]
    if t < SIN - .05: slab(ctx, t, a + .02, "¿Y LO", "MÁS LOCO?", 92, 162, c2=ROS)
    elif t < a + 2.0: slab(ctx, t, SIN - .05, "SI ALGUIEN", "NO CUMPLE...", 92, 144)
    elif t < AHI - .05: slab(ctx, t, a + 2.0, "PUEDE IR AL CONSEJO", "DE SEGURIDAD", 88, 140)
    elif t < VET - .05: slab(ctx, t, AHI - .05, "¡Y AHÍ,", "ESTADOS UNIDOS", 92, 138)
    else: slab(ctx, t, VET - .05, "¡TIENE", "VETO!", 92, 176, c2=ROS)
    poptag(ctx, t, VET + .25, "China, Francia, R. Unido y Rusia, también", 540, 1366, 42, AQU)
    src(ctx, "Consejo de Seguridad de la ONU · Carta de la ONU, artículos 27 y 94", popk(t, a + .3))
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
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CHO, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*AMA, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > FAL: scaled(ctx, 540, 1060, bounce(t, FAL), lambda: tag(ctx, "CUANDO HAYA FALLO: PARTE 3", 540, 1060, 54, AMA))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿NEGOCIAR O QUE", "DECIDA LA CORTE?", 92, 132)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 92, 150)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1335, 52, AQU); follow(ctx, t)

TEND = S[6] + D[6] + .05
BOOMS = [(P["snip"], 14), (P["oil"] + .18, 12), (P["fill"][1], 8), (P["alr"], 8), (P["stamp"], 18), (P["gav"], 16), (P["neg"], 8), (P["veto"], 20)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = advance(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t)
    for j in range(1, NS): flaps(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UN VIDEO NUEVO CADA DÍA", 540, 1330, 56, AMA))
    if t < TEND: part(ctx, t); caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "whoosh", "sweep_down")[j % 4], S[j] - .34, .26), E("pop", S[j] - .04, .26))] + [E(("glitch", "sparkle", "swish", "glitch", "slide")[i], x - .12, .26) for i, x in enumerate(ADV)]
    rk.run(frame, tl, OUT, "esequibo2", "Esequibo, parte 2",
           cut + [E("pop" if i % 2 else "thump", .12 + i * .17, .24) for i in range(8)] + [E("slide", CED, .24), E("click", PED - .3, .3), E("tape", PED, .4), E("impact", PED + .05, .3)]
           + [E("swish", P["env"], .24), E("slide", REC + .3, .2), E("chime", VEN + .1, .2), E("pop", VEN + .3, .24), E("blip", VEN + .45, .22), E("sparkle", ESQ, .24)]
           + [E("thump", P["oil"] + .18, .4)] + [E("pop" if i % 2 else "blip", P["oil"] + .3 + i * .09, .18) for i in range(8)] + [E("slide", P["blk"], .22), E("click", UNA + .7, .24), E("pop", UNA + .95, .24)]
           + [E("tick", P["fill"][0] + i * .07, .16) for i in range(27)] + [E("ding", P["fill"][1], .32)]
           + [E("blip", REU, .2), E("swish", P["sug"], .26), E("glitch", P["alr"], .3), E("gong", P["alr"] + .1, .2), E("boom", P["stamp"], .46), E("impact", P["stamp"], .3)]
           + [E("impact", P["gav"], .4), E("boom", P["gav"] + .02, .34)] + [E("swish" if i % 2 else "slide", P["wk"] + i * .16, .18) for i in range(5)] + [E("pop", P["duo"] + .05, .28), E("ding", CUM, .24), E("thump", P["neg"] + .05, .34)]
           + [E("riser_short", S[5] + .05, .2), E("blip", SIN, .2), E("slide", CON, .22)] + [E("pop", P["perm"] + .05 + i * .1, .24) for i in range(5)] + [E("boom", P["veto"], .5), E("impact", P["veto"] + .02, .4)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("swish", SEG, .22), E("click", SEG + 1.15, .4), E("sparkle", SEG + 1.22, .34), E("thump", TRE, .26), E("chime", TEND + .25, .26)],
           style="afro", seed=351,
           stills=[0.0, 1.0, 2.6, CED + .3, PED + .4, S[1] - .24, S[1] - .04, S[1] + .16, REC + .6, VEN + .9, ESQ + .4, S[2] + .5, APA + .5, UNA + 1.3, HOY - .06, HOY + .04, HOY + .16, PIS + .3, PIS + 1.4, S[3] + .6, FUN + .5, SUG + .5, PAR + .8, WAS + .7, NOC + .75, S[4] - .03, S[4] + .5, HAY + .3, SEM + .6, GUY + .7, NEG + .4, S[5] + .5, CON + .6, AHI + .6, VET + .6, S[6] + .9, LEO + .4, SEG + .8, SEG + 1.5, TEND + .8])
