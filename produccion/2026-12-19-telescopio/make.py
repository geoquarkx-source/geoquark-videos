"""Reel 19/12/2026 — el radiotelescopio chino frenado en San Juan. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
UVA = (.23, .09, .30); CREAM = (1, .97, .88); NAR = (1, .42, .12); AMA = (1, .83, .14); CEL = (.42, .82, .98); MEN = (.40, .90, .72); PNK = (1, .42, .64); WHITE = (1, 1, 1); DK = (.15, .06, .21); GREEN = (.05, .66, .42); RED = (.90, .22, .18); INK = UVA; KRA = (.87, .66, .42)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=24, nums=NUMS, minc=3), HL, y=1580, size=56, box=AMA)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("¿Y", 3.14), ("¡Zapatillas", 4.32)], 1: [("Su", 2.61), ("¡Y", 4.89)], 2: [("para", 1.72), ("¡milímetro", 4.72)], 3: [("sospechan", 1.97), ("China", 4.25), ("¡es", 6.26)], 4: [("y", 2.38), ("Según", 4.14), ("por", 5.23)], 5: [("Para", .62), ("otro", 2.75), ("más", 3.45), ("y", 4.1), ("¡del", 5.71)], 6: [("Te", 1.1), ("Y", 2.16), ("¡mañana,", 3.3)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=341, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (120, 190, 250); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("telescopio", TOTAL + 0.1, W, H, P)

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
    """cartel = etiqueta de valija: ojal con cordón, franja de código de barras que corre y borde picado"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 8) * math.cos(u * 12); y = 208; x, w = 44, 992
    ctx.save(); ctx.translate(x + 40, y + 60); ctx.rotate(-.10 * (1 - k) + .004 * math.sin(t * 3)); ctx.scale(max(.02, k), max(.02, k)); ctx.translate(-x - 40, -y - 60)
    ctx.new_path(); ctx.move_to(x + 62, y + 66); ctx.curve_to(x - 10, y - 60, x + 60, y - 130, x - 70, y - 190 + 10 * math.sin(t * 3)); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(20); ctx.stroke_preserve(); ctx.set_source_rgba(*NAR, 1); ctx.set_line_width(11); ctx.stroke()
    def shape(g): poly(ctx, [(x + 74 - g * .4, y - g), (x + w + g, y - g), (x + w + g, y + h + g), (x + 74 - g * .4, y + h + g), (x - g, y + h - 70 + g * .4), (x - g, y + 70 - g * .4)])
    ctx.translate(0, 12); shape(10); ctx.set_source_rgba(*DK, .40); ctx.fill(); ctx.translate(0, -12); shape(10); ctx.set_source_rgba(*CREAM, 1); ctx.fill(); shape(0); ctx.set_source_rgba(*UVA, 1); ctx.fill()
    ctx.save(); shape(0); ctx.clip(); ctx.set_source_rgba(*CREAM, 1); ctx.rectangle(x + w - 76, y, 76, h); ctx.fill(); ctx.set_source_rgba(*DK, 1); yy = y - 120 + (t * 34) % 111; i = 0
    while yy < y + h:
        q = (7, 4, 12, 5, 9, 4, 15, 6)[i % 8]; ctx.rectangle(x + w - 60, yy, 46, q); yy += q + (8, 5, 7, 10, 5, 7, 4, 3)[i % 8]; i += 1
    ctx.fill(); ctx.restore()
    ctx.new_path(); ctx.arc(x + 62, y + 66, 24, 0, 7); ctx.set_source_rgba(*NAR, 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(8); ctx.stroke()
    if l2 is None: st(ctx, l1, 515, y + h / 2 + s1 * .36, s1, c1, maxw=780)
    else: st(ctx, l1, 515, y + 104, min(s1, 92) * .80, c1, maxw=730); st(ctx, l2, 515, y + 256, min(s2, 148) * .98, c2, maxw=800)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=DK):
    """etiqueta = sello de goma / estampilla con borde dentado"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.62; tw = min(900, ctx.text_extents(s)[4] + size * 1.2); x = min(max(x, tw / 2 + 40), W - 40 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    for d, c, al in ((10, DK, .42), (0, CREAM, 1)):
        ctx.set_source_rgba(*c, al); ctx.rectangle(x0 - 8, y0 - 8 + d, tw + 16, h + 16); ctx.fill(); nx = int(tw // 22); ny = int(h // 22)
        for i in range(nx + 1):
            for yy in (y0 - 8, y0 + h + 8): ctx.new_path(); ctx.arc(x0 + i * tw / nx, yy + d, 7, 0, 7); ctx.fill()
        for i in range(ny + 1):
            for xx in (x0 - 8, x0 + tw + 8): ctx.new_path(); ctx.arc(xx, y0 + i * h / ny + d, 7, 0, 7); ctx.fill()
    ctx.set_source_rgba(*fill, 1); ctx.rectangle(x0, y0, tw, h); ctx.fill(); st(ctx, s, x, y + size * 0.36, size, fg, maxw=tw - size * .6)
def poptag(ctx, t, a, s, x, y, size, fill, fg=DK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición CIERRE DE VALIJA: dos telas se cierran con un cierre que baja y se vuelven a abrir
def flaps(ctx, t, tc, n):
    u = (t - tc) / .36
    if not -1 < u < 1: return
    cols = [(NAR, AMA), (CEL, UVA), (PNK, CREAM), (MEN, NAR), (AMA, PNK), (UVA, CEL)][n % 6]; yz = (-.15 + 1.35 * ease(1 + u)) * H if u < 0 else (-.15 + 1.35 * ease(u)) * H; close = u < 0
    def off(y):   # media abertura a la altura y
        q = (y - yz) / 700; return 0 if (q <= 0) == close and (close or q > 0) and (q <= 0 if close else q > 0) else (min(1, max(0, q)) ** .7 if close else min(1, max(0, -q)) ** .7) * 620
    ys = [i * 40 for i in range(-1, 50)]
    for s in (-1, 1):
        ctx.new_path(); ctx.move_to(540 + s * 1300, -60); [ctx.line_to(540 + s * off(y), y) for y in ys]; ctx.line_to(540 + s * 1300, H + 60); ctx.close_path(); ctx.set_source_rgba(*cols[0 if s < 0 else 1], 1); ctx.fill()
        ctx.new_path(); [ctx.line_to(540 + s * (off(y) + 90), y) for y in ys]; ctx.set_source_rgba(*WHITE, .55); ctx.set_line_width(8); ctx.set_dash([34, 22]); ctx.stroke(); ctx.set_dash([])
        ctx.new_path(); [ctx.line_to(540 + s * (off(y) + 26), y) for y in ys]; ctx.set_source_rgba(*DK, 1); ctx.set_line_width(52); ctx.stroke()
        for i, y in enumerate(range(0, H + 40, 40)): yy = y + (20 if s > 0 else 0); gq.rrect(ctx, 540 + s * (off(yy) + 4) - 22, yy - 11, 44, 22, 7); ctx.set_source_rgba(*AMA, 1); ctx.fill()
    gq.rrect(ctx, 480, yz - 70, 120, 130, 26); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(10); ctx.stroke(); gq.rrect(ctx, 510, yz + 30, 60, 190, 28); ctx.set_source_rgba(*RED, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.stroke()
# ---- cortes dentro de la frase: barra de ESCÁNER de aduana; lo que toca se ve en rayos X
ADV = [PLA - .055, MED - .055, CHI + .295]
def advance(t):
    for n, tc in enumerate(ADV):
        u = (t - tc + .17) / .36
        if 0 < u < 1:
            a = SC.frame_bgra(min(t, tc - .004)); b = SC.frame_bgra(max(t, tc + .04)); e = ease(u); bw = 250
            p = int(-bw + e * ((W if n % 2 == 0 else H) + 2 * bw)); out = a.copy(); L = W if n % 2 == 0 else H; q0, q1 = min(L, max(0, p - bw)), min(L, max(0, p))
            if n % 2 == 0: out[:, :q0] = b[:, :q0]; z = b[:, q0:q1]
            else: out[:q0] = b[:q0]; z = b[q0:q1]
            if z.size:
                g = 255 - z[..., :3].mean(-1); xr = np.stack([np.clip(90 + g * .9, 0, 255), np.clip(40 + g * .75, 0, 255), g * .35, np.full_like(g, 255)], -1).astype(np.uint8)
                if n % 2 == 0: out[:, q0:q1] = xr
                else: out[q0:q1] = xr
            out = np.ascontiguousarray(out); sf = gq.surface(out); x = cairo.Context(sf)
            for q in (p, p - bw):
                for c, lw in ((MEN, 44), (AMA, 26), (WHITE, 10)):
                    x.set_source_rgba(*c, 1); x.rectangle(*((q - lw / 2, 0, lw, H) if n % 2 == 0 else (0, q - lw / 2, W, lw))); x.fill()
            sf.flush(); return out
    return SC.frame_bgra(t)
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))

# ------------------------------------------------ overlays
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def over0(ctx, t):
    if t < FRE - .1: slab(ctx, t, -1, "¿POR QUÉ FRENARON", "ESTE TELESCOPIO?", 92, 128, still=True)
    elif t < ADU - .05: slab(ctx, t, FRE - .1, "FRENADO HACE", "1 AÑO Y MEDIO", 92, 136)
    elif t < ZAP - .05: slab(ctx, t, ADU - .05, "¿Y QUÉ HAY", "EN LA ADUANA?", 92, 138)
    else: slab(ctx, t, ZAP - .05, "¡ZAPATILLAS Y", "AFEITADORAS!", 92, 144, c2=CEL)
    src(ctx, "Parado desde junio de 2025 · Personajes inventados, recreación 3D" if t < ADU else "Venían con piezas del telescopio, sin declarar (Diario de Cuyo; Chequeado)", popk(t, .3))
def over1(ctx, t):
    a = S[1]
    if t < AND - .05: slab(ctx, t, a + .02, "ESTÁ EN", "SAN JUAN", 92, 164)
    elif t < PLA - .05: slab(ctx, t, AND - .05, "EN LOS ANDES", "ARGENTINOS", 92, 146, c2=CEL)
    elif t < TRE - .05: slab(ctx, t, PLA - .05, "SU PLATO:", "40 METROS", 92, 158)
    elif t < NOV - .05: slab(ctx, t, TRE - .05, "¡COMO 3 CANCHAS", "DE BÁSQUET!", 92, 146)
    else: slab(ctx, t, NOV - .05, "¡YA ESTÁ", "AL " + cnt(t, NOV, NOV + 1.0, 0, 90) + " %!", 92, 170, c2=MEN)
    if t < PLA - .25: x, y = at("sj", t); poptag(ctx, t, AND + .1, "San Juan, Argentina", 540, 1335, 54, AMA)
    poptag(ctx, t, NOV + .35, "falta el 10 % final", 540, 1335, 54, NAR, CREAM)
    src(ctx, "Observatorio Cesco, Calingasta · Mapa: Natural Earth" if t < PLA - .05 else "Misma superficie que 3 canchas de 28 × 15 m · Piezas faltantes, ilustrativas", popk(t, a + .3))
def over2(ctx, t):
    a = S[2]
    if t < ESC - .05: slab(ctx, t, a + .02, "LO HACEN", "CHINA Y ARGENTINA", 92, 128)
    elif t < MED - .05: slab(ctx, t, ESC - .05, "PARA ESCUCHAR", "GALAXIAS", 92, 160, c2=PNK)
    elif t < MIL - .05: slab(ctx, t, MED - .05, "Y MEDIR CÓMO SE", "MUEVE LA TIERRA", 92, 136)
    else: slab(ctx, t, MIL - .05, "¡MILÍMETRO", "A MILÍMETRO!", 92, 144)
    src(ctx, "Academia China de Ciencias, Univ. de San Juan, provincia y CONICET" if t < ESC - .05 else "Capta ondas de radio del espacio profundo" if t < MED - .05 else "Precisión de la técnica (VLBI): unos 3 mm en posición (Podestá et al., SIRGAS)", popk(t, a + .3))
def over3(ctx, t):
    a = S[3]
    if t < a + 1.92: slab(ctx, t, a + .02, "EN EL CONGRESO DE", "ESTADOS UNIDOS", 88, 136)
    elif t < UNI - .05: slab(ctx, t, a + 1.92, "SOSPECHAN QUE SIRVA", "¿PARA ESPIAR?", 84, 142, c2=PNK)
    elif t < CIE - .05: slab(ctx, t, UNI - .05, "CHINA Y LA UNIVERSIDAD", "RESPONDEN...", 84, 140)
    else: slab(ctx, t, CIE - .05, "¡ES SOLO", "CIENCIA!", 92, 166, c2=MEN)
    src(ctx, "Informe de un comité de la Cámara de Representantes (26/2/2026)" if t < UNI - .05 else "Embajada china (Chequeado) · Consejo Superior de la UNSJ", popk(t, a + .3))
def over4(ctx, t):
    a = S[4]
    if t < VEN - .02: slab(ctx, t, a + .02, "JUNIO DE", "2025", 92, 170)
    elif t < REN - .05: slab(ctx, t, VEN - .02, "VENCIÓ", "EL CONVENIO", 92, 146, c2=PNK)
    elif t < GOB - .05: slab(ctx, t, REN - .05, "Y ARGENTINA", "NO LO RENOVÓ", 92, 142)
    elif t < a + 5.18: slab(ctx, t, GOB - .05, "SEGÚN", "EL GOBIERNO...", 92, 142)
    else: slab(ctx, t, a + 5.18, "SEGÚN EL GOBIERNO, UN", "TEMA DE PAPELES", 92, 152, c2=CEL)
    src(ctx, "Convenio de 4 partes, firmado en 2015" if t < GOB - .05 else "Dijo el entonces jefe de Gabinete, Manuel Adorni; la universidad lo rechaza", popk(t, a + .3))
def over5(ctx, t):
    a = S[5]
    if t < SAL - .05: slab(ctx, t, a + .02, "¿Y EL", "GIRO?", 92, 170)
    elif t < NOM - .05: slab(ctx, t, SAL - .05, "PARA SALVARLO, LA", "UNIVERSIDAD PROPONE", 88, 116)
    elif t < PAI - .05: slab(ctx, t, NOM - .05, "OTRO", "NOMBRE", 92, 164)
    elif t < CHI + .25: slab(ctx, t, PAI - .05, "MÁS", "PAÍSES", 92, 164, c2=MEN)
    elif t < SES - .05: slab(ctx, t, CHI + .25, "Y QUE CHINA", "LO USE MENOS", 92, 142, c2=PNK)
    else: slab(ctx, t, SES - .05, "TIEMPO DE CHINA:", "60 %" if t < CIN else "60 → 50 %", 88, 168)
    poptag(ctx, t, PAI + .15, "España, Sudáfrica e Italia", 540, 1366, 54, AMA, b=CHI + .15)
    src(ctx, "Enviada a Defensa en octubre de 2026 (Diario La Provincia SJ)" if t < PAI - .05 else "Es una propuesta: sin acuerdos cerrados ni respuesta oficial a fines de noviembre", popk(t, a + .7))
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
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*UVA, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*CEL, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > MAN2: scaled(ctx, 540, 1060, bounce(t, MAN2), lambda: tag(ctx, "MAÑANA: ESEQUIBO, PARTE 2", 540, 1060, 54, AMA))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿VOS LO", "TERMINARÍAS?", 92, 150)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 92, 150)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1335, 52, CEL); follow(ctx, t)

TEND = S[6] + D[6] + .05
BOOMS = [(P["stop"] + .25, 12), (P["map"] + .6, 8), (P["asm"] + .28, 10), (P["asm"] + .44, 9), (P["spy"] + .28, 10), (P["sci"] + .5, 8), (P["exp"], 16), (P["nam"] + .25, 8), (P["cut"] + .4, 8)]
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
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "whoosh", "sweep_down")[j % 4], S[j] - .34, .26), E("pop", S[j] - .04, .26))] + [E(("glitch", "sparkle", "swish", "glitch", "slide")[i], x - .12, .26) for i, x in enumerate(ADV)]
    rk.run(frame, tl, OUT, "telescopio", "El telescopio chino frenado en San Juan",
           cut + [E("swish", .05, .22), E("thump", P["stop"] + .05, .34), E("impact", P["stop"] + .24, .36), E("glitch", FRE + .5, .2), E("blip", ADU, .24)] + [E("pop" if i % 2 else "click", ZAP + i * .2, .22) for i in range(7)] + [E("sparkle", ZAP + .7, .2)]
           + [E("slide", P["map"], .24), E("thump", P["map"] + .62, .34), E("chime", P["map"] + .85, .2), E("impact", P["asm"] + .28, .34), E("click", P["asm"] + .44, .3), E("thump", P["asm"] + .6, .3)] + [E("tick", P["asm"] + .7 + i * .06, .17) for i in range(14)]
           + [E("swish" if i % 2 else "slide", P["cou"] + i * .22, .24) for i in range(3)] + [E("thump", P["cou"] + .8 + i * .63, .24) for i in range(3)] + [E("tick", NOV + i * .08, .17) for i in range(12)] + [E("ding", NOV + 1.0, .3)]
           + [E("pop", P["lo"] + .1, .24), E("blip", P["lo"] + .52, .22), E("sparkle", P["gal"], .28), E("chime", P["gal"] + .6, .2), E("sweep_down", P["pla"], .22), E("gong", P["pla"] + .3, .2)] + [E("tick", P["mm"] + i * .1, .2) for i in range(8)] + [E("ding", P["mm"] + .9, .28)]
           + [E("blip", S[3] + .3, .2), E("thump", P["spy"] + .28, .36), E("glitch", P["spy"] + .6, .24), E("swish", P["sci"], .28), E("thump", P["sci"] + .5, .3), E("chime", CIE, .3)]
           + [E("click", S[4] + .3, .2), E("boom", P["exp"], .46), E("impact", P["exp"] + .02, .3), E("slide", REN, .22), E("tape", REN + .8, .26)] + [E("swish" if i % 2 else "slide", P["pap"] + i * .24, .18) for i in range(6)]
           + [E("riser_short", S[5] + .05, .2), E("whoosh", P["nam"], .28), E("impact", P["nam"] + .28, .3)] + [E("pop", P["fla"] + .05 + i * .16, .28) for i in range(3)] + [E("click", P["blk"] + .25 + i * .055, .18) for i in range(10)] + [E("swish", P["cut"], .28), E("ding", P["cut"] + .42, .34)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("swish", SEG, .22), E("click", SEG + 1.15, .4), E("sparkle", SEG + 1.22, .34), E("thump", MAN2, .26), E("chime", TEND + .25, .26)],
           style="cinematic", seed=341,
           stills=[0.0, 1.2, FRE + .6, ADU + .6, ZAP + .7, S[1] - .24, S[1] - .04, S[1] + .16, S[1] + .6, AND + .8, PLA - .05, PLA + .45, TRE + .6, NOV + .2, NOV + 1.3, S[2] + 1.0, ESC + .7, MED - .03, MED + .8, MIL + .8, S[3] + 1.0, ESP + .5, UNI + .4, CIE + .5, S[4] + .8, VEN + .5, REN + .7, GOB + .6, S[5] - .4, S[5] + .5, SAL + 1.0, NOM + .5, PAI + .55, SES + .2, CIN + .6, S[6] + .7, LEO + .5, SEG + .8, SEG + 1.5, TEND + .8])
