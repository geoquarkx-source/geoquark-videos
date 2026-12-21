"""Reel 20/12/2026 — Chile y Argentina, rehenes mutuos en la Patagonia. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
NAVY = (.114, .169, .31); CRE = (1, .957, .886); ORG = (1, .478, .184); TURQ = (.235, .776, .761); LILA = (.478, .294, .612); YEL = (1, .824, .247); CLR = (.91, .314, .29); ARC = (.455, .725, .918); INK = (.106, .114, .18); DK = NAVY; GREEN = (.17, .62, .40); AMA = YEL; WHITE = (1, 1, 1)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=YEL)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("¿Y", 3.42)], 1: [("Por", 3.31)], 2: [("y", 2.45)], 3: [("de", 4.33)], 4: [("unos", 3.44)], 5: [("justo", 2.69)], 6: [("Te", 1.56), ("Y", 3.14), ("¡todos", 4.34)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=391, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (150, 190, 235); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("rehenes", TOTAL + 0.1, W, H, P)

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
def slab(ctx, t, a, l1, l2, s1=70, s2=128, b=None, still=False, c2=INK):
    """cartel = PATENTE: chapa blanca con franja azul arriba (texto chico) y texto grande negro; cae y rebota, con tornillos"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 9) * math.cos(u * 13); y = 230; x, w, h = 60, 960, 270
    ctx.save(); ctx.translate(0, (1 - k) * -520); ctx.translate(540, y + h / 2); ctx.rotate(.008 * math.sin(t * 2.1) + (1 - min(1, k)) * .05); ctx.translate(-540, -y - h / 2)
    gq.rrect(ctx, x + 8, y + 16, w, h, 34); ctx.set_source_rgba(*INK, .35); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 34); ctx.set_source_rgba(*WHITE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(8); ctx.stroke()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 34); ctx.clip(); ctx.rectangle(x, y, w, 92); ctx.set_source_rgba(.16, .33, .66, 1); ctx.fill()
    for i in range(14): ctx.new_path(); ctx.arc(x + 40 + i * 70 + (t * 30) % 70, y + h - 16, 5, 0, 7); ctx.set_source_rgba(*TURQ, .55); ctx.fill()
    ctx.restore(); gq.rrect(ctx, x + 16, y + 102, w - 32, h - 118, 22); ctx.set_source_rgba(*INK, .25); ctx.set_line_width(3); ctx.stroke()
    for xx in (x + 40, x + w - 40): ctx.new_path(); ctx.arc(xx, y + 46, 13, 0, 7); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, l1, 540, y + 46 + s1 * .36 * .78, s1 * .78, WHITE, maxw=800)
    st(ctx, l2, 540, y + 190 + s2 * .36 * .85, s2 * .85, c2, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = MOJÓN de ruta: chapa con tapa naranja redondeada y patita"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(920, ctx.text_extents(s)[4] + size * 1.2); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    ctx.rectangle(x - 9, y + h / 2 - 4, 18, 40); ctx.set_source_rgba(*INK, 1); ctx.fill()
    for dx, dy, c in ((6, 9, (*INK, .4)), (0, 0, (*fill, 1))): gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, 22); ctx.set_source_rgba(*c); ctx.fill()
    ctx.save(); gq.rrect(ctx, x0, y0, tw, h, 22); ctx.clip(); ctx.rectangle(x0, y0, tw, h * .22); ctx.set_source_rgba(*ORG, 1); ctx.fill(); ctx.restore()
    gq.rrect(ctx, x0, y0, tw, h, 22); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    st(ctx, s, x, y + size * 0.42, size, fg, maxw=tw - size * .4)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
# ---- transición LIMPIAPARABRISAS: la escobilla barre trayendo una capa de nieve y la vuelve a barrer
def wiperT(ctx, t, tc, n):
    u = (t - tc) / .36
    if not -1 < u < 1: return
    ctx.save()
    if n % 2: ctx.translate(W, 0); ctx.scale(-1, 1)
    px, py, R = 540, 2150, 2700; A0, A1 = math.radians(-112), math.radians(112)
    th = A0 + (A1 - A0) * ease(u + 1 if u < 0 else u)
    a, b = (A0 - .1, th) if u < 0 else (th, A1 + .1)
    ctx.new_path(); ctx.move_to(px, py)
    for k in range(41): q = a + (b - a) * k / 40; ctx.line_to(px + R * math.sin(q), py - R * math.cos(q))
    ctx.close_path(); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.save(); ctx.clip()
    for i in range(70): x = (i * 173) % 1100; y = (i * 271) % 1920; ctx.new_path(); ctx.arc(x, y, 10 + (i % 4) * 7, 0, 7); ctx.set_source_rgba(*(TURQ if i % 3 else ARC), .55); ctx.fill()
    for i in range(6): ctx.new_path(); ctx.move_to(px, py); q = a + (b - a) * (i + .5) / 6; ctx.line_to(px + R * math.sin(q), py - R * math.cos(q)); ctx.set_source_rgba(*NAVY, .08); ctx.set_line_width(60); ctx.stroke()
    ctx.restore()
    ctx.save(); ctx.translate(px, py); ctx.rotate(th)
    ctx.rectangle(-22, -2350, 44, 2350); ctx.set_source_rgba(*INK, 1); ctx.fill(); ctx.rectangle(-34, -2350, 68, 1500); ctx.set_source_rgba(.22, .23, .3, 1); ctx.fill(); ctx.rectangle(-12, -2350, 24, 1500); ctx.set_source_rgba(*ORG, 1); ctx.fill()
    for k in range(12): ctx.new_path(); ctx.arc((-50 if u < 0 else 50) * 1, -900 - k * 120, 40 + (k % 3) * 15, 0, 7); ctx.set_source_rgba(*WHITE, 1); ctx.fill()
    ctx.restore(); ctx.restore()
# ---- corte dentro de la frase: RÁFAGA de viento patagónico (rayas y copos en diagonal)
ADV = [TDF - .15, UNO - .1]
def gust(ctx, t):
    for n, tc in enumerate(ADV):
        u = (t - tc) / .3
        if not -1 < u < 1: continue
        k = 1 - abs(u); ctx.save(); ctx.translate(540, 960); ctx.rotate(-.35 if n % 2 else .35); ctx.translate(-540, -960)
        for i in range(22):
            y = -200 + i * 105; ln = 500 + (i * 137) % 600; x = -1300 + 3600 * ((u + 1) / 2) + ((i * 311) % 700) - 350
            ctx.new_path(); ctx.move_to(x, y); ctx.curve_to(x + ln * .3, y - 30, x + ln * .6, y + 30, x + ln, y); ctx.set_source_rgba(*(WHITE if i % 3 else TURQ), .9 * k); ctx.set_line_width(14 + (i % 4) * 8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            ctx.new_path(); ctx.arc(x - 60, y + 40, 12, 0, 7); ctx.set_source_rgba(*WHITE, k); ctx.fill()
        ctx.restore()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y

# ------------------------------------------------ overlays
def over0(ctx, t):
    if t < YDE - .05: slab(ctx, t, -1, "CHILE, PARA IR A SU SUR...", "¡PASA POR ARGENTINA!", 74, 118, still=True)
    elif t < HAY - .05: slab(ctx, t, YDE - .05, "¿Y ARGENTINA, PARA IR A", "TIERRA DEL FUEGO?", 74, 126)
    else: slab(ctx, t, HAY - .05, "TAMBIÉN TIENE QUE...", "¡PASAR POR CHILE!", 74, 130, c2=CLR)
    if 1.9 < t < HAY + .3:
        x, y = at("chi", t); poptag(ctx, t, 1.9, "CHILE", x, min(max(y, 620), 1330), 52, CLR, WHITE)
        x, y = at("arg", t); poptag(ctx, t, 2.1, "ARGENTINA", x, min(max(y, 620), 1330), 52, ARC)
    if t > TDF: x, y = at("tdf", t); poptag(ctx, t, TDF + .1, "Tierra del Fuego", x, min(max(y + 40, 640), 1330), 46, CRE)
    src(ctx, "Mapa: Natural Earth · Recorridos por ruta, esquemáticos", popk(t, 1.2))
def over1(ctx, t):
    a = S[1]
    if t < COR - .05: slab(ctx, t, a + .02, "EN CHILE...", "LA RUTA SE CORTA", 74, 126)
    elif t < PAR - .05: slab(ctx, t, COR - .05, "ENTRE", "GLACIARES Y FIORDOS", 74, 118)
    else: slab(ctx, t, PAR - .05, "POR ARGENTINA, MÁS DE", cnt(t, P["h0"], P["h1"], 0, 20) + " HORAS", 74, 140, c2=ORG)
    x, y = at("fin", t); poptag(ctx, t, COR + .25, "Villa O'Higgins", x, min(max(y, 640), 1330), 44, YEL, b=PAR - .1)
    src(ctx, "La Carretera Austral termina en Villa O'Higgins · La Prensa Austral, 17/8/2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < EST - .05: slab(ctx, t, a + .02, "A TIERRA DEL FUEGO", "SE LLEGA POR CHILE", 74, 120, c2=CLR)
    else: slab(ctx, t, EST - .05, "...Y CRUZANDO EL ESTRECHO", "EN BARCAZA", 74, 140)
    x, y = at("brC", t); poptag(ctx, t, CRU, "≈2.150 personas por día", x, min(max(y - 30, 640), 1330), 44, CRE)
    src(ctx, "Por tierra: Ruta 3 → Chile → barcaza → San Sebastián (argentina.gob.ar)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < ANO - .05: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 74, 150)
    elif t < SEI - .05: slab(ctx, t, ANO - .05, "ABRIL DE 2021:", "RUTA CORTADA", 74, 140, c2=ORG)
    elif t < ISL - .05: slab(ctx, t, SEI - .05, "MÁS DE", cnt(t, P["q0"], P["q1"], 0, 600) + " CAMIONES", 74, 136)
    else: slab(ctx, t, ISL - .05, "Y LA ISLA,", "¡AISLADA!", 74, 150, c2=CLR)
    if t < ISL - .3: x, y = at("barr", t); poptag(ctx, t, P["bk"] + .3, "Punta Delgada (Chile)", x, min(max(y - 30, 640), 1330), 44, YEL)
    src(ctx, "614 camiones según el sindicato fueguino · La Nación, 27/4/2021", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < UNO - .05: slab(ctx, t, a + .02, "CHILE ESTUDIA UNIR SU SUR", "SIN PASAR POR ARGENTINA", 72, 112)
    else: slab(ctx, t, UNO - .05, "UNOS", cnt(t, UNO, KM + .5, 0, 700) + " KM POR HACER", 74, 136, c2=ORG)
    poptag(ctx, t, a + .9, "Proyecto «Chile x Chile», 3/12/2026", 540, 1330, 42, CRE, b=UNO - .1)
    src(ctx, "Exploración del Ejército, verano 2026–27 · Críticos: horizonte de ~100 años (La Prensa Austral)" if t > UNO else "ITV Patagonia, 3/12/2026 · Hoy no hay ruta continua por suelo chileno", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < JUS - .05: slab(ctx, t, a + .02, "MAGALLANES PROPONE", "UN TÚNEL BAJO EL ESTRECHO", 74, 104)
    else: slab(ctx, t, JUS - .05, "JUSTO DONDE CRUZAN", "LOS ARGENTINOS", 74, 136, c2=(.16, .45, .72))
    if t < JUS: poptag(ctx, t, TUN + .2, "≈3,7 km", 540, 1240, 60, YEL)
    src(ctx, "Gob. de Magallanes · US$ 500 a 1.500 millones según la estimación · iProfesional 23/6/2026", popk(t, a + .4))
TEND = S[6] + D[6] + .05
def follow(ctx, t):
    """botón Seguir grande con dedo que lo toca"""
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 800; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(GREEN if on else ORG), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, CRE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(AMA if i % 2 else CRE), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*AMA, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1060, bounce(t, TOD), lambda: tag(ctx, "1 FRONTERA RARA POR DÍA", 540, 1060, 62, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿CONVIENE DEPENDER", "DEL VECINO?", 74, 140)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 74, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, TURQ, b=SEG - .05); follow(ctx, t)

BOOMS = [(P["b1"], 10), (P["bk"] + .25, 16), (P["isl"] + .05, 10), (P["det"] + .65, 8)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t)
    gust(ctx, t)
    for j in range(1, NS): wiperT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "1 FRONTERA RARA POR DÍA", 540, 1330, 52, AMA))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("sweep_down", "slide", "swish")[j % 3], S[j] - .36, .26), E("tape", S[j] - .02, .2))] + [E("whoosh", ADV[0] - .2, .30), E("swish", ADV[1] - .2, .30)]
    rk.run(frame, tl, OUT, "rehenes", "Chile y Argentina, rehenes mutuos",
           cut + [E("pop", .2, .2), E("thump", .9, .22), E("click", 1.2, .2), E("pop", 1.9, .24), E("blip", 2.1, .24), E("chime", 2.9, .22), E("thump", HAY, .3), E("sparkle", TDF + .1, .24), E("click", P["a0"] + 1.0, .2), E("pop", CHL, .26)]
           + [E("impact", P["b1"], .4), E("glitch", P["b1"] + .1, .2), E("thump", P["gl"] + .4, .34), E("slide", P["det"], .26), E("thump", P["det"] + .65, .3)] + [E("tick", P["h0"] + i * (P["h1"] - P["h0"]) / 20, .14) for i in range(20)] + [E("ding", P["h1"], .26)]
           + [E("blip", CRU, .26), E("chime", EST, .22)] + [E("boom", P["bk"] + .25, .44), E("pop", ANO, .24)] + [E("tick", P["q0"] + i * (P["q1"] - P["q0"]) / 24, .14) for i in range(24)] + [E("thump", P["isl"] + .05, .36), E("click", P["isl"] + .2, .3)]
           + [E("pop", S[4] + .9, .26)] + [E("thump" if i % 2 else "tick", P["r0"] + (P["r1"] - P["r0"]) * i / 6, .2) for i in range(6)] + [E("sparkle", KM + .5, .26)]
           + [E("riser_short", P["tb0"], .2), E("sparkle", TUN + .2, .24), E("slide", P["ar"], .24), E("pop", JUS, .24)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="cinematic", seed=391,
           stills=[0.0, .7, 1.6, 2.6, 3.4, TDF + .4, HAY + .4, S[1] + .4, COR + .4, GLA + .5, PAR + .4, VEI + .5, S[2] + .4, CRU + .4, EST + .3, BAR + .3, S[3] + .3, ANO + .5, CRT + .4, SEI + .6, VAR + .3, ISL + .4, S[4] + .4, UNI + .5, UNO + .3, KM + .6, S[5] + .4, TUN + .4, JUS + .3, ARS + .2, ARS + .8, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, TOD + .5, TEND + .2, TEND + .9])
