"""Reel 18/12/2026 — La falla San Ramón bajo Santiago de Chile. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (.10, .09, .25); CREAM = (1, .965, .90); LAP = (.15, .29, .74); COP = (.86, .36, .14); MAG = (1, .33, .10); YEL = (1, .78, .14); CORAL = (1, .37, .43); SKY = (.35, .72, 1); WHITE = (1, 1, 1); DK = (.08, .07, .20)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=21, nums=NUMS), HL, y=1585, size=64, box=(1, .55, .22))
def warp_caps(anch):
    """corrige el tiempo de los subtítulos: {frase: [(primera palabra de la oración, segundo real en el wav)]}"""
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("¡Y", 3.47)], 1: [("Cerca", 5.08)], 2: [("Son", 1.0), ("La", 2.9), ("¡hasta", 5.1)], 3: [("Y", 1.88), ("más", 4.12)], 4: [("Soltaría", 1.0), ("Pero", 4.9), ("¡Porque", 7.2)], 5: [("¡Terremoto", 4.34)], 6: [("Nadie", .7), ("Mientras", 2.15)], 7: [("Te", 1.74)]})
for k in range(len(caps.items) - 1):   # que el último subtítulo de una frase no se encime con el primero de la siguiente
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=271, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (150, 100, 120); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("sanramon", TOTAL + 0.1, W, H, P)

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
ZZ = [(690, 100), (640, 190), (672, 236), (596, 330), (630, 372), (548, 470), (560, 560)]   # grieta que parte el cartel
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=INK, c2=COP, b=None, h=310, still=False):
    """cartel = placa de roca partida por una falla: las dos mitades se corren hasta encajar"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 0 if still else math.exp(-u * 11) * math.cos(u * 15); dx, dy = 620 * k, 440 * k
    x, y, w_ = 50, 165, 980
    for side in (0, 1):
        ctx.save(); sg = 1 if side else -1; ctx.translate(sg * dx, (-sg) * dy); ctx.new_path()
        ctx.move_to(*ZZ[0]); [ctx.line_to(*q) for q in ZZ[1:]]
        ex = W + 200 if side else -200; ctx.line_to(ex, 560); ctx.line_to(ex, 100); ctx.close_path(); ctx.clip()
        gq.rrect(ctx, x + 5, y + 16, w_, h, 30); ctx.set_source_rgba(.05, .03, .15, .42); ctx.fill()
        gq.rrect(ctx, x, y, w_, h, 30); ctx.set_source_rgba(*LAP, 1); ctx.fill()
        gq.rrect(ctx, x + 12, y + 12, w_ - 24, h - 24, 20); ctx.set_source_rgba(*CREAM, 1); ctx.fill()
        ctx.save(); gq.rrect(ctx, x + 12, y + 12, w_ - 24, h - 24, 20); ctx.clip()
        for j, c in enumerate((COP, YEL, CORAL)):
            ctx.set_source_rgba(*c, 1); ctx.rectangle(x, y + h - 12 - 10 * (j + 1), w_, 10.5); ctx.fill()
        ctx.restore()
        if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .30, s1, c1, maxw=890)
        else: st(ctx, l1, 540, y + 112, s1, c1, maxw=870); st(ctx, l2, 540, y + 236, s2, c2, maxw=890)
        ctx.restore()
    if not still and u < .55:   # resplandor de la grieta al encajar
        al = max(0, 1 - u / .55); ctx.save(); gq.rrect(ctx, x, y, w_, h, 30); ctx.clip(); ctx.move_to(*ZZ[0]); [ctx.line_to(*q) for q in ZZ[1:]]
        for lw, c, q in ((26, MAG, .5), (9, (1, .93, .6), 1)): ctx.set_source_rgba(*c, al * q); ctx.set_line_width(lw); ctx.stroke_preserve()
        ctx.new_path(); ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = piedra tallada (hexágono alargado)"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = ctx.text_extents(s)[4] + size * 1.25; h = size * 1.5; c = h * .30
    x = min(max(x, tw / 2 + 24), W - 24 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    def path(o=0): ctx.new_path(); [ctx.line_to(a + (2 if o else 0), b + o) for a, b in ((x0 + c, y0), (x0 + tw - c, y0), (x0 + tw, y), (x0 + tw - c, y0 + h), (x0 + c, y0 + h), (x0, y))]; ctx.close_path()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); path(10); ctx.set_source_rgba(.05, .03, .15, .42); ctx.fill(); path(); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*(CREAM if fill != CREAM else LAP), 1); ctx.set_line_width(6); ctx.stroke(); st(ctx, s, x, y + size * 0.36, size, fg, maxw=1000)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición FALLA: la pantalla se parte por una grieta a 45° y las dos mitades se corren
def _mk():
    h, w = H, W; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); s = (xx + yy) * .7071; n = (xx - yy) * .7071 - (540 - 960) * .7071
    r = np.random.default_rng(4); kn = np.arange(0, 2300, 95); jit = np.interp(s.ravel(), kn, [(1 if i % 2 else -1) * r.uniform(18, 46) for i in range(len(kn))]).reshape(h, w)
    sd = (n + jit).astype(np.float32); cols = np.array([(52, 26, 74), (40, 40, 120), (46, 70, 190), (60, 110, 225), (44, 52, 150), (60, 36, 96)], np.float32)
    idx = ((s + 26 * np.sin(n / 90)) / 120).astype(int) % len(cols); bg = cols[idx]; glow = np.exp(-np.abs(sd) / 85)[..., None]; bg = bg * (1 - glow) + np.array((40, 110, 255), np.float32) * glow; core = np.exp(-np.abs(sd) / 16)[..., None]; bg = bg * (1 - core) + np.array((170, 240, 255), np.float32) * core
    return sd, bg.clip(0, 255).astype(np.uint8)
SD, ROCK = _mk()
def crack(arr, t, tc, sg):
    u = (t - (tc - .32)) / .68
    if not 0 < u < 1: return arr
    k = 1 - abs(2 * u - 1); k = k * k * (3 - 2 * k); d = 1130 * min(1, k * 1.04); out = arr.copy(); out[..., :3] = ROCK
    for s in (1, -1):
        nx, ny = .7071 * s * d, -.7071 * s * d; shx, shy = .7071 * s * sg * d * .55, .7071 * s * sg * d * .55   # separación + corrimiento
        M = np.float32([[1, 0, nx + shx], [0, 1, ny + shy]]); im = cv2.warpAffine(arr, M, (W, H), flags=cv2.INTER_NEAREST); m = cv2.warpAffine(SD * s, M, (W, H), flags=cv2.INTER_NEAREST, borderValue=-999)
        q = m > 0; out[q] = im[q]; e = (m > 0) & (m < 13); out[e, :3] = (120, 215, 255)
    return out
def gauge(ctx, t, a, k):
    """manómetro de presión"""
    def f():
        x, y, w_, h = 130, 1276, 820, 92; gq.rrect(ctx, x + 4, y + 12, w_, h, 46); ctx.set_source_rgba(.05, .03, .15, .42); ctx.fill(); gq.rrect(ctx, x, y, w_, h, 46); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*LAP, 1); ctx.set_line_width(8); ctx.stroke()
        ctx.save(); gq.rrect(ctx, x + 14, y + 14, w_ - 28, h - 28, 32); ctx.clip(); ctx.set_source_rgba(.82, .80, .88, 1); ctx.paint(); g = cairo.LinearGradient(x, 0, x + w_, 0); g.add_color_stop_rgb(0, 1, .80, .2); g.add_color_stop_rgb(.6, 1, .45, .12); g.add_color_stop_rgb(1, .92, .10, .12); ctx.set_source(g); ctx.rectangle(x, y, 14 + (w_ - 28) * k, h); ctx.fill(); ctx.restore(); st(ctx, "PRESIÓN", 540, y + 64, 52, INK)
    sh = 7 * k * math.sin(t * 55); ctx.save(); ctx.translate(sh, 0); scaled(ctx, 540, 1320, bounce(t, a), f); ctx.restore()

# ------------------------------------------------ overlays
def over_hook(ctx, t):
    if t < CIU - .12:
        slab(ctx, t, -1, "≈ 8.000 AÑOS", "ACUMULANDO TENSIÓN", 98, 94, still=True)
        if t > 1.15: x, y, v = SC.anchor(t, "fal"); rk.callout(ctx, x, y, "la falla", popk(t, 1.15, CIU - .1), col=MAG, side=-1, dx=230, dy=-30, size=52)
        yr = 8000 * ease(prog(t, OCHO - .2, OCHO + 1.1)); poptag(ctx, t, .12, "hace " + gq.fmt(round(yr, -1)) + " años" if yr < 7990 else "hace ≈ 8.000 años", 540, 1340, 72, YEL)
        src(ctx, "Último gran terremoto de esta falla: hace ≈8.400 años (U. de Chile / EFE, 17/12/2026)", popk(t, .3))
    else:
        slab(ctx, t, CIU - .12, "Y HOY TIENE UNA", "¡CIUDAD ENCIMA!", 84, 116, c2=LAP); poptag(ctx, t, CIU + .25, "SANTIAGO DE CHILE", 540, 1340, 68, CORAL, WHITE); src(ctx, "Esquema 3D, no a escala", 1)
def over_map(ctx, t):
    a = S[1]
    if t < KM - .2:
        slab(ctx, t, a + .02, "SE LLAMA FALLA", "SAN RAMÓN", 84, 138)
        x, y, v = SC.anchor(t, "pin")
        if v and t > a + .45: poptag(ctx, t, a + .45, "SANTIAGO", max(x, 300), max(y - 60, 560), 58, CORAL, WHITE)
        src(ctx, "Mapa: Natural Earth 1:10m · Relieve ilustrativo", popk(t, a + .3))
    elif t < MILL - .12:
        slab(ctx, t, KM - .2, "AL PIE DE LOS ANDES", f"{max(1, round(50 * ease(prog(t, KM - .05, KM + 1.0))))} KILÓMETROS", 76, 124, c2=MAG)
        x, y, v = SC.anchor(t, "trM")
        if v: rk.callout(ctx, x, y, "la falla", popk(t, KM + .7, MILL - .1), col=MAG, side=-1, dx=150, dy=170, size=50)
        poptag(ctx, t, STG, "cruza 8 comunas", 540, 1345, 58, CREAM); src(ctx, "≥ 50 km al oriente de Santiago (U. de Chile / EFE, 17/12/2026) · Trazo esquemático", popk(t, KM + .2))
    else:
        v = 1.7 * ease(prog(t, MILL, MILL + 1.3)); slab(ctx, t, MILL - .12, "CERCA VIVEN MÁS DE", f"{v:.1f}".replace(".", ",") + " MILLONES", 74, 124, c2=LAP); src(ctx, "Más de 1,7 millones de habitantes en la zona (EFE, 17/12/2026)", 1)
def over_how(ctx, t):
    a = S[2]
    if t < DOS - .1: slab(ctx, t, a + .02, "¿CÓMO FUNCIONA?", None, 96, c1=LAP, h=210)
    elif t < PRE - .1: slab(ctx, t, DOS - .1, "DOS BLOQUES DE ROCA", "TRABADOS" if t > TRA - .05 else "QUE EMPUJAN", 76, 128)
    elif t < SAL - .05: slab(ctx, t, PRE - .1, "LA PRESIÓN", "SE ACUMULA", 92, 128, c2=MAG)
    else: slab(ctx, t, SAL - .05, "¡HASTA QUE", "SALTA!", 88, 160, c2=MAG)
    if DOS + .3 < t < TRA + .5: poptag(ctx, t, DOS + .3, "VALLE", 250, 1325, 60, LAP, WHITE); poptag(ctx, t, DOS + .5, "CORDILLERA", 780, 1325, 60, COP, WHITE)
    if PRE - .05 < t < SAL + .02: gauge(ctx, t, PRE - .05, ease(prog(t, PRE, SAL - .1)) * .97 + .03)
    src(ctx, "Falla inversa: la cordillera monta sobre el valle (U. de Chile) · Esquema 3D, no a escala", popk(t, a + .3))
def over_car(ctx, t):
    a = S[3]
    if t < MOD:
        slab(ctx, t, a + .02, "YA PASÓ", "AL MENOS 2 VECES", 92, 108); poptag(ctx, t, E1 + .05, "hace ≈ 17.000 años", 330, 1240, 52, YEL); poptag(ctx, t, E2 + .05, "hace ≈ 8.400 años", 740, 1345, 52, CORAL, WHITE); s_ = "Excavación en Peñalolén: Vargas et al., Geology 2014; U. de Chile"
    else:
        v = 5 * ease(prog(t, E3, E3 + .45)); slab(ctx, t, MOD + .02, "CADA VEZ SE CORRIÓ", ("≈ 5 METROS" if v > 4.95 else f"{v:.1f}".replace(".", ",") + " METROS") if t > E3 else "¿CUÁNTO?", 80, 130, c2=MAG)
        if t > E3 + .75: x, y, v_ = SC.anchor(t, "rul"); poptag(ctx, t, E3 + .75, "5 m", max(x - 70, 130), y - 20, 78, YEL)
        poptag(ctx, t, CAR + .55, "auto mediano: ≈ 4,3 m", 540, 1340, 58, CORAL, WHITE); s_ = "≈5 m por evento (Vargas et al., 2014) · Salto y auto a la misma escala"
    src(ctx, s_, popk(t, a + .3))
def over_energy(ctx, t):
    a = S[4]
    if t < NOV - .08: slab(ctx, t, a + .02, "¿LO MÁS LOCO?", None, 104, c1=COP, h=210)
    elif t < CITY - .1:
        v = round(90 * ease(prog(t, NOV, NOV + .9))); slab(ctx, t, NOV - .08, "SOLTARÍA", f"{max(v, 1)} VECES MENOS ENERGÍA", 82, 96, c2=LAP)
    else: slab(ctx, t, CITY - .1, "PERO EN LA CIUDAD", "PODRÍA DAÑAR MÁS", 80, 106, c2=MAG)
    if NOV + .5 < t < DAN - .1:
        x, y, v = SC.anchor(t, "smlE"); poptag(ctx, t, NOV + .5, "magnitud 7,5", min(x, 790), min(y + (190 if t < DIEZ - .6 else 150), 1340), 50, YEL)
    if DIEZ - .3 < t < DAN - .1: x, y, v = SC.anchor(t, "bigE"); poptag(ctx, t, DIEZ - .3, "2010: magnitud 8,8", x + 130, y - 190, 50, SKY); poptag(ctx, t, DIEZ + .5, "el volumen es la energía", 540, 1345, 50, CREAM)
    if DAN + .15 < t < ABJ: poptag(ctx, t, DAN + .15, "de 9 a 17 veces más daño*", 540, 1340, 62, CORAL, WHITE)
    if t > ABJ: x, y, v = SC.anchor(t, "smlE"); poptag(ctx, t, ABJ, "¡JUSTO ABAJO!", 540, 1330, 96, YEL)
    src(ctx, "Energía: 10^(1,5 × 1,3) ≈ 90 · Magnitud máxima estimada · Esquema, no a escala" if t < CITY - .1 else "*Fallas locales (M 6–7,5) vs. sismos M 8+ frente a la costa: Hussain et al., NHESS 2020", popk(t, a + .3))
JOLT = [LEV - .75, LEV - .25, LEV + .2, LEV + .62, LEV + 1.0, TER, TER2]; HM = [0, .16, .28, .41, .53, .64, .82, 1.0]
def over_mount(ctx, t):
    a = S[5]; n = sum(t >= j for j in JOLT); v = HM[n]
    if n: v = HM[n - 1] + (HM[n] - HM[n - 1]) * eout(prog(t, JOLT[n - 1], JOLT[n - 1] + .25))
    if t < VEN: slab(ctx, t, a + .02, "LA MISMA FALLA AYUDÓ A", "LEVANTAR LA MONTAÑA", 66, 94)
    elif t < TER - .1: slab(ctx, t, VEN + .02, "LO QUE SE VE", "POR LA VENTANA", 84, 112, c2=LAP)
    else: slab(ctx, t, TER - .1, "¡TERREMOTO", "A TERREMOTO!", 100, 122, c2=MAG)
    last = max([j for j in JOLT if j <= t], default=a); z = 1 + .16 * math.exp(-(t - last) * 8) * math.cos((t - last) * 24)
    s = "+ " + gq.fmt(round(2700 * v, -1)) + " m"; X0 = 540 if t < VEN else 735; scaled(ctx, X0, 1335, z * bounce(t, a + .2), lambda: tag(ctx, s, X0, 1335, 96, YEL))
    src(ctx, "Cerro San Ramón: 3.249 m; Santiago: ≈550 m (U. de Chile; Armijo et al., 2010) · Millones de años, no a escala", popk(t, a + .3))
def over_when(ctx, t):
    a = S[6]
    if t < MIE - .1:
        slab(ctx, t, a + .02, "¿CUÁNDO SERÁ?", "NADIE LO SABE" if t > NAD - .05 else "...", 88, 124, c2=LAP)
        for q, s, x, y, c, f in ((.15, "¿mañana?", 235, 620, CORAL, WHITE), (.65, "¿en 100 años?", 800, 690, YEL, INK), (1.15, "¿en 3.000?", 250, 1330, SKY, INK)): poptag(ctx, t, a + q, s, x + 8 * math.sin(t * 5 + q), y + 8 * math.cos(t * 4 + q * 3), 58, c, f)
        s_ = "Los terremotos no se pueden predecir (USGS)"
    else:
        slab(ctx, t, MIE - .1, "NUEVA NORMA SÍSMICA", "ESTUDIOS EXTRA" if t > EST - .1 else "EN CHILE", 78, 122); poptag(ctx, t, NOR + .2, "desde febrero de 2027", 540, 1345, 60, LAP, WHITE)
        s_ = "NCh433:2026: estudios especiales cerca de fallas activas identificadas (U. de Chile, Meteored)"
    src(ctx, s_, popk(t, a + .3))
def over_end(ctx, t):
    a = S[7]; slab(ctx, t, a + .02, "Y VOS...", "¿VIVIRÍAS AHÍ?", 84, 128)
    for x, s, c, q, f in ((290, "SÍ", YEL, SI, INK), (790, "NO", LAP, NO, WHITE)):
        if t > q: scaled(ctx, x, 1215, bounce(t, q) * (1 + .04 * math.sin((t - q) * 6)), lambda: tag(ctx, s, x, 1215, 118, c, f))
    if t > TE: scaled(ctx, 540, 1385, bounce(t, TE), lambda: tag(ctx, "TE LEO EN LOS COMENTARIOS", 540, 1385, 48, CORAL, WHITE))

TEND = S[7] + D[7] - 1.0
BOOMS = [(CIU, 8), (SAL, 30), (E1, 22), (E2, 22), (E3, 28), (DAN, 24), (S[7] + .6, 10)] + [(j, 14) for j in JOLT]
FS = [over_hook, over_map, over_how, over_car, over_energy, over_mount, over_when, over_end]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(8) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t)
    sf.flush()
    for j in range(1, 8): arr = crack(arr, t, S[j] - .02, 1 if j % 2 else -1) if abs(t - S[j]) < .5 else arr
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    W_ = lambda t, v=.25: ("whoosh", t, v)
    P_ = lambda t, v=.22: ("pop", t, v)
    cut = [x for j in range(1, 8) for x in (W_(S[j] - .02, .26), ("boom", S[j] + .02, .22))]
    rk.run(frame, tl, OUT, "sanramon", "Falla San Ramon",
           cut + [("boom", .08, .35), ("riser", OCHO - .2, .12), ("ding", OCHO + 1.1, .2), P_(1.15), ("riser", CIU - 1.0, .1), W_(CIU - .12), ("boom", CIU, .4), P_(CIU + .25),
            P_(S[1] + .2, .26), P_(S[1] + .45), W_(KM - .2, .24), ("riser", KM, .1), ("ding", KM + 1.0, .22), P_(STG), W_(MILL - .12, .2), ("ding", MILL + 1.3, .24),
            W_(DOS - .1, .2), P_(DOS + .3), P_(DOS + .5), ("pop", TRA, .34), W_(PRE - .1, .2), ("riser", SAL - 2.0, .16), ("riser", SAL - 1.0, .16), ("boom", SAL, .65), W_(SAL + .02, .3),
            ("boom", E1, .55), P_(E1 + .05), ("boom", E2, .55), P_(E2 + .05), W_(MOD, .22), ("riser", E3 - .7, .12), ("boom", E3, .6), ("ding", E3 + .75, .22), W_(CAR, .24), ("boom", CAR + .55, .25), P_(CAR + .6),
            W_(NOV - .08, .2), P_(NOV + .5), W_(DIEZ - 1.0, .24), ("boom", DIEZ - .9, .4), P_(DIEZ - .3), P_(DIEZ + .5, .16), W_(CITY - .1, .24), ("boom", DAN, .6), P_(DAN + .15), ("pop", ABJ, .34), ("boom", ABJ, .4)]
           + [("boom", j, .34) for j in JOLT] + [W_(VEN, .26), ("ding", TER2 + .3, .24)]
           + [("pop", S[6] + q, .2) for q in (.15, .65, 1.15)] + [W_(NAD - .05, .16), W_(MIE - .1, .26), P_(NOR + .2)] + [("pop", EST + i * .05, .12) for i in range(14)] + [("ding", EST + .8, .2), ("boom", S[7] + .6, .4), P_(SI, .3), P_(NO, .3), ("ding", TE, .2)],
           style="cinematic", seed=271,
           stills=[0.0, 2.2, CIU + .7, S[1], S[1] + .9, KM + .9, STG + .5, MILL + 1.4, S[2] + .4, TRA + .3, SAL - .5, SAL + .3, E1 + .3, E2 + .35, E3 + .9, CAR + .9, S[4] + .4, NOV + .8, DIEZ + .9, DAN + .6, ABJ + .5, LEV + .5, VEN + .6, TER2 + .4, S[6] + .25, NAD + .9, NOR + .5, EST + 1.2, S[7] + .9, TE + .4, TEND + 1.1, S[3] + .12])
