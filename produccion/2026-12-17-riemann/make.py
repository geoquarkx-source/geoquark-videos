"""Reel 17/12/2026 — La IA y la hipótesis de Riemann: el problema de 167 años y un millón de dólares. Ver shotlist.md."""
import sys, math, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
BOARD = (.065, .175, .15); BOARD2 = (.11, .33, .28); INK = (.05, .13, .115); CHALK = (.97, .96, .90); YEL = (1, .86, .36); PINK = (1, .60, .68); SKY = (.58, .87, 1); ORA = (1, .55, .25); TEAL = (.18, .70, .67); GREEN = (.22, .78, .46); RED = (.93, .30, .33)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
w = lambda i, f: S[i] + D[i] * f
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=21, nums=NUMS), HL, y=1585, size=64, box=YEL)
gq.enable_fx(tl, W, H, caps, seed=231, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (120, 140, 90); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("riemann", TOTAL + 0.1, W, H, P)

# ------------------------------------------------ helpers
def st(ctx, s, x, y, size, col=CHALK, a=1.0, font=None, anchor="c", sh=False, maxw=860):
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
def card(ctx, x, y, w_, h, r=22, hdr=None):
    """tarjeta 'pizarrón': marco de madera y pizarra oscura con polvo de tiza"""
    gq.rrect(ctx, x + 5, y + 16, w_, h, r); ctx.set_source_rgba(0, 0, 0, .34); ctx.fill()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, .86, .58, .34); g.add_color_stop_rgb(1, .62, .37, .20); gq.rrect(ctx, x, y, w_, h, r); ctx.set_source(g); ctx.fill()
    ctx.save(); gq.rrect(ctx, x + 14, y + 14, w_ - 28, h - 28, 12); ctx.clip(); ctx.set_source_rgb(*BOARD); ctx.paint(); ctx.translate(x + w_ * .4, y + h * .5); ctx.rotate(-.12)
    for i in range(5): ctx.rectangle(-w_, -h * .5 + i * h * .25, w_ * 2, h * .09); ctx.set_source_rgba(1, 1, 1, .022); ctx.fill()
    ctx.restore()
def slide(ctx, t, a, b, dx, dy, fn):
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 - math.exp(-u * 9) * math.cos(u * 13); out = ease(prog(t, b - 0.22, b)) if b is not None else 0
    ctx.save(); ctx.translate((1 - k + out) * dx, (1 - k + out) * dy); fn(); ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = ctx.text_extents(s)[4] + size * 0.95; h = size * 1.5
    gq.rrect(ctx, x - tw / 2 + 3, y - h / 2 + 9, tw, h, h * .28); ctx.set_source_rgba(0, 0, 0, .32); ctx.fill()
    gq.rrect(ctx, x - tw / 2, y - h / 2, tw, h, h * .28); ctx.set_source_rgba(*fill, 1); ctx.fill(); st(ctx, s, x, y + size * 0.36, size, fg)
def stamp(ctx, s, x, y, size, col, t, a0, rot=-0.06, fg=CHALK):
    if t < a0: return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); z = 1 + 1.7 * (1 - eout(prog(t, a0, a0 + 0.2))); ctx.scale(z, z); tag(ctx, s, 0, 0, size, col, fg); ctx.restore()
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = ctx.text_extents(s)[4] + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.78 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CHALK, k, font=gq.FONT2, maxw=1000)
def eraser(ctx, t, tc, sgn=1):
    """borrador de pizarra que barre la pantalla: la tapa de verde y la destapa dejando polvo de tiza"""
    u = (t - (tc - 0.30)) / 0.62
    if not 0 <= u <= 1: return
    ctx.save()
    if sgn < 0: ctx.translate(W, 0); ctx.scale(-1, 1)
    a = ease(min(1, u / .5)); b = ease(max(0, (u - .5) / .5)); sk = 260; x1 = -sk - 320 + a * (W + 2 * sk + 420); x0 = -sk - 320 + b * (W + 2 * sk + 420)
    wob = lambda y, s: 26 * math.sin(y * .013 + s) + 14 * math.sin(y * .041 + s * 2)
    for d, c, al in ((46, CHALK, .55), (22, CHALK, .9), (0, BOARD2, 1)):
        ctx.new_path(); [ctx.line_to(x1 + sk * (1 - y / H) + wob(y, 1) * (d > 0) + d, y) for y in range(-20, H + 41, 40)]; [ctx.line_to(x0 + sk * (1 - y / H) + wob(y, 4) - d, y) for y in range(H + 20, -41, -40)]; ctx.close_path(); ctx.set_source_rgba(*c, al); ctx.fill()
    for i in range(9):
        y = i * 230 + 40; ctx.save(); ctx.translate((x0 + x1) / 2 + sk * (1 - y / H), y); ctx.rotate(.14); ctx.rectangle(-(x1 - x0) / 2 + 30, -30, max(0, x1 - x0 - 60), 60); ctx.set_source_rgba(1, 1, 1, .06); ctx.fill(); ctx.restore()
    for xe, on in ((x1, u < .5), (x0, u >= .5)):
        if on:
            ctx.save(); ctx.translate(xe + sk * .5, H / 2); ctx.rotate(math.atan2(-sk, H) * -1); gq.rrect(ctx, -70, -430, 150, 860, 26); ctx.set_source_rgb(.93, .62, .30); ctx.fill(); gq.rrect(ctx, 34, -430, 60, 860, 18); ctx.set_source_rgb(.27, .22, .26); ctx.fill(); ctx.restore()
            for i in range(26):
                q = (i * .618 + t * 3) % 1; ctx.new_path(); ctx.arc(xe + sk * .5 - 60 - 260 * q, (i * 331) % H, 5 + 12 * q, 0, 7); ctx.set_source_rgba(*CHALK, .6 * (1 - q)); ctx.fill()
    ctx.restore()

def pad(ctx, x, y, s, col, open_=0):
    """candado dibujado"""
    ctx.new_path(); ctx.arc(x, y - s * .35 - open_ * s * .25, s * .38, math.pi, 0); ctx.line_to(x + s * .38, y); ctx.move_to(x - s * .38, y - s * .35 - open_ * s * .25); ctx.line_to(x - s * .38, y - open_ * s * .2); ctx.set_line_width(s * .17); ctx.set_source_rgba(*CHALK, 1); ctx.stroke()
    gq.rrect(ctx, x - s * .62, y - s * .1, s * 1.24, s * .95, s * .18); ctx.set_source_rgba(*col, 1); ctx.fill(); ctx.new_path(); ctx.arc(x, y + s * .3, s * .12, 0, 7); ctx.set_source_rgba(*INK, 1); ctx.fill(); ctx.rectangle(x - s * .05, y + s * .3, s * .1, s * .27); ctx.fill()
def check(ctx, x, y, s, col, k, lw=.2):
    if k <= 0: return
    p = [(-.5, .02), (-.13, .38), (.55, -.42)]; ctx.new_path(); ctx.move_to(x + p[0][0] * s, y + p[0][1] * s); a = min(1, k / .35); ctx.line_to(x + (p[0][0] + (p[1][0] - p[0][0]) * a) * s, y + (p[0][1] + (p[1][1] - p[0][1]) * a) * s)
    if k > .35: b = (k - .35) / .65; ctx.line_to(x + (p[1][0] + (p[2][0] - p[1][0]) * b) * s, y + (p[1][1] + (p[2][1] - p[1][1]) * b) * s)
    ctx.set_source_rgba(*col, 1); ctx.set_line_width(s * lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

# ------------------------------------------------ overlays sobre el 3D
def over_hook(ctx, t):
    if t < YR - .05:
        e = 1 + .05 * math.exp(-t * 6) * math.sin(t * 30) if t > 0 else 1
        scaled(ctx, 540, 330, e, lambda: (card(ctx, 50, 160, 980, 350), st(ctx, "ESTE PROBLEMA VALE", 540, 258, 70), st(ctx, "US$ 1.000.000", 540, 412, 136, YEL), st(ctx, "¡Y NADIE LO COBRÓ!", 540, 475, 46, PINK)))
    elif t < IA - .1:
        k = ease(prog(t, YR + .1, YR + 2.1)); y = round(1859 + 167 * k)
        def f():
            card(ctx, 50, 160, 980, 350); st(ctx, f"{round(167 * k)} AÑOS", 540, 338, 150, YEL); st(ctx, "SIN RESPUESTA", 540, 408, 62)
            x0, l = 130, 820; ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(12); ctx.set_source_rgba(1, 1, 1, .2); ctx.move_to(x0 + 110, 452); ctx.line_to(x0 + l - 110, 452); ctx.stroke(); ctx.set_source_rgba(*PINK, 1); ctx.move_to(x0 + 110, 452); ctx.line_to(x0 + 110 + (l - 220) * k + .1, 452); ctx.stroke()
            st(ctx, "1859", x0 + 35, 467, 44, PINK); st(ctx, str(y), x0 + l - 35, 467, 44, PINK)
        slide(ctx, t, YR - .05, None, 1000, 0, f)
    else:
        def f(): card(ctx, 50, 160, 980, 290); st(ctx, "¿LO RESOLVIÓ UNA", 540, 265, 78); st(ctx, "INTELIGENCIA ARTIFICIAL?", 540, 375, 84, YEL, maxw=880)
        slide(ctx, t, IA - .1, None, 0, -460, f)
    src(ctx, "Fuentes: Quanta, The Decoder/BBC, dic. 2026 · Recreación 3D", popk(t, .4))
def over_primes(ctx, t):
    a = S[1]
    if t < AZ - .1:
        def f():
            card(ctx, 50, 160, 980, 330); st(ctx, "NÚMEROS PRIMOS", 540, 262, 88, YEL); st(ctx, "solo se dividen por 1 y por sí mismos", 540, 318, 42, font=gq.FONT2)
            k = prog(t, a + 1.5, a + 1.7)
            if k > 0:
                k2 = prog(t, a + 2.3, a + 2.6); st(ctx, "61 × 53 = 3.233", 440, 425, 74, SKY, k); scaled(ctx, 890, 405, bounce(t, a + 2.1), lambda: pad(ctx, 890, 400, 78, PINK if k2 < .5 else GREEN, 1 - k2))
        slide(ctx, t, a + .02, None, 0, -480, f)
        if t > a + 2.2: scaled(ctx, 540, 1330, bounce(t, a + 2.2), lambda: tag(ctx, "¡así cuidan tus compras!", 540, 1335, 54, YEL))
    else:
        b = OR - .1
        def f(): card(ctx, 50, 160, 980, 270); st(ctx, "¿APARECEN AL AZAR…" if t < b else "¿…O HAY UN ORDEN?", 540, 275, 84, CHALK if t < b else YEL); st(ctx, "25 primos del 1 al 100", 540, 365, 60, SKY)
        slide(ctx, t, AZ - .1, None, 1000, 0, f)
        if t > b:
            for i, (x, y) in enumerate(((190, 620), (880, 560), (560, 690))):
                if t > b + i * .14: scaled(ctx, x, y, bounce(t, b + i * .14), lambda: st(ctx, "?", x, y + 60 + 14 * math.sin(t * 5 + i * 2), 190, (YEL, PINK, SKY)[i] if i else RED, sh=True))
    src(ctx, "Ejemplo del cifrado RSA con primos chicos; los reales tienen cientos de cifras", popk(t, a + .3))
def over_zeta(ctx, t):
    a = S[2]
    def f():
        card(ctx, 50, 160, 980, 280)
        if t < LN - .1: st(ctx, "HIPÓTESIS DE RIEMANN", 540, 262, 76, YEL); st(ctx, "1859 · relieve real de la función zeta", 540, 322, 42, font=gq.FONT2); st(ctx, f"pozos: {min(20, max(0, sum(t > v for v in ZT)))}… y siguen sin fin", 540, 395, 50, SKY)
        else: st(ctx, "¡TODOS EN LA MISMA LÍNEA!", 540, 275, 72, YEL); st(ctx, "si es cierto, los primos siguen un orden", 540, 360, 48)
    slide(ctx, t, a + .02, None, 0, -480, f)
    if t < LN - .2 and t > a + .25:
        for i in range(5):
            x, y, v = SC.anchor(t, f"z{i}")
            if v and t > ZT[i] + .1 and 560 < y < 1250 and 120 < x < 960: rk.callout(ctx, x, y, f"{ZR[i]}".replace(".", ","), popk(t, ZT[i] + .1), col=YEL, side=-1 if x > 500 else 1, dx=120, dy=-60, size=40); break
    if t > NP: stamp(ctx, "PERO NO PUDO PROBARLO", 540, 1290, 66, RED, t, NP, -.05)
    src(ctx, "Pozos = ceros no triviales, calculados para este video", popk(t, a + .3))
ZR = [14.13, 21.02, 25.01, 30.42, 32.94, 37.59, 40.92, 43.33, 48.01, 49.77, 52.97, 56.45, 59.35, 60.83, 65.11, 67.08, 69.55, 72.07, 75.70, 77.14]
ZT = [P["fly"][0] + (P["fly"][1] - P["fly"][0]) * min(1, (z - 12) / 50) * .8 for z in ZR]
def over_tower(ctx, t):
    a = S[3]
    if t < CL - .15:
        slide(ctx, t, a + .02, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 290), st(ctx, "20 DE NOVIEMBRE", 540, 255, 62, PINK), st(ctx, "UN MATEMÁTICO + UNA IA", 540, 340, 72), st(ctx, "Levent Alpöge (Anthropic) y Claude", 540, 408, 46, YEL, font=gq.FONT2)))
    elif t < RD - .05:
        n = 17 * ease(prog(t, CL, MIL + .6)); slide(ctx, t, CL - .15, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 270), st(ctx, f"{round(n)} MILLONES", 540, 300, 134, YEL), st(ctx, "de líneas de código", 540, 378, 60)))
        if t > MIL + .55:
            x, y, _ = SC.anchor(t, "bot"); scaled(ctx, 300, 900, bounce(t, MIL + .55), lambda: tag(ctx, "34 m", 190, 860, 84, YEL)); scaled(ctx, 300, 900, bounce(t, MIL + .75), lambda: tag(ctx, "¡11 PISOS!", 800, 1330, 64, PINK))
    else:
        k = prog(t, RD + .1, MES + .9); d = round(197 * k)
        def f():
            card(ctx, 50, 160, 980, 310); st(ctx, "1 LÍNEA POR SEGUNDO, SIN DORMIR", 540, 245, 52); st(ctx, f"DÍA {d}", 540, 385, 140, YEL); x0, l = 130, 820
            for i in range(7): gq.rrect(ctx, x0 + i * l / 7 + 4, 408, l / 7 - 8, 28, 8); ctx.set_source_rgba(1, 1, 1, .16); ctx.fill(); q = min(1, max(0, d / 30.4 - i)); (gq.rrect(ctx, x0 + i * l / 7 + 4, 408, max(10, (l / 7 - 8) * q), 28, 8), ctx.set_source_rgba(*PINK, 1), ctx.fill()) if q > .05 else None
        slide(ctx, t, RD - .05, None, 0, -480, f)
        if t > MES + .35: stamp(ctx, "¡MÁS DE 6 MESES!", 540, 1310, 80, RED, t, MES + .35, -.04)
    src(ctx, "Fuentes: Quanta, Infobae · Impresa a 50 líneas por hoja (cálculo propio)", popk(t, a + .3))
def over_check(ctx, t):
    a = S[4]; n = sum(t > c for c in P["checks"])
    if t < SAB - .1:
        def f():
            card(ctx, 50, 160, 980, 290); st(ctx, "REVISIÓN AUTOMÁTICA", 540, 255, 72)
            for i in range(5): gq.rrect(ctx, 120 + i * 172, 290, 152, 120, 20); ctx.set_source_rgba(*(GREEN if i < n else (.5, .56, .55)), 1 if i < n else .35); ctx.fill(); check(ctx, 196 + i * 172, 352, 78, CHALK, prog(t, P["checks"][i], P["checks"][i] + .25))
        slide(ctx, t, a + .02, None, 0, -480, f)
        if n == 5: stamp(ctx, "0 ERRORES", 540, 1320, 88, GREEN, t, P["checks"][4] + .15, -.05, INK)
    else:
        slide(ctx, t, SAB - .1, None, 1000, 0, lambda: (card(ctx, 50, 160, 980, 290), st(ctx, "SÁBADO 12 DE DICIEMBRE", 540, 252, 58, PINK), st(ctx, "¡OTRA PRUEBA!", 540, 350, 108, YEL), st(ctx, "de OpenAI · 145 páginas", 540, 412, 48, font=gq.FONT2)))
        if t > SAB + .9: scaled(ctx, 540, 1330, bounce(t, SAB + .9), lambda: tag(ctx, "todavía sin revisión humana", 540, 1335, 54, CHALK))
    src(ctx, "Fuentes: The Decoder, XenoSpectrum, DEV, CellCog (dic. 2026)", popk(t, a + .3))
def over_locks(ctx, t):
    a = S[5]
    if t < FA - .1:
        def f(): card(ctx, 50, 160, 980, 270); st(ctx, "¿LO MÁS LOCO?", 540, 262, 78); st(ctx, "NADIE COBRÓ EL MILLÓN", 540, 375, 78, YEL)
        slide(ctx, t, a + .02, None, 0, -480, f)
    else:
        def f():
            card(ctx, 50, 160, 980, 390); st(ctx, "PARA COBRARLO HACE FALTA:", 540, 248, 54, YEL)
            for i, (s, c) in enumerate((("Publicarla en una revista", PINK), ("Esperar 2 años", SKY), ("Que los expertos la acepten", YEL))):
                q = P["locks"][i]; k = popk(t, q, d=.25)
                if k > 0: pad(ctx, 135, 312 + i * 84, 50, c); st(ctx, s, 195 + (1 - k) * 60, 332 + i * 84, 54, CHALK, k, anchor="l", maxw=780)
        slide(ctx, t, FA - .1, None, 1000, 0, f)
    src(ctx, "Reglas del Instituto Clay (2018) · ya la evalúa, sin decisión", popk(t, a + .3))
def over_end(ctx, t):
    a = S[6]
    if t < WHO - .2:
        slide(ctx, t, a + .02, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 270), st(ctx, "TUS CLAVES", 540, 265, 88), st(ctx, "SIGUEN A SALVO", 540, 380, 96, GREEN)))
        scaled(ctx, 840, 1190, bounce(t, a + .75), lambda: (ctx.new_path(), ctx.arc(840, 1190, 115, 0, 7), ctx.set_source_rgba(*GREEN, 1), ctx.fill_preserve(), ctx.set_source_rgba(*CHALK, 1), ctx.set_line_width(10), ctx.stroke(), check(ctx, 840, 1195, 115, CHALK, prog(t, a + .8, a + 1.05)))) if t > a + .75 else None
        src(ctx, "La prueba no da ningún atajo para romper cifrados (Cyber Ridge; SMC NZ)", popk(t, a + .2))
    else:
        slide(ctx, t, WHO - .2, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 290), st(ctx, "¿QUIÉN MERECE", 540, 278, 96), st(ctx, "EL PREMIO?", 540, 400, 124, YEL)))
        for n, s, c, q in (("eA", "¿LA IA?", ORA, WHO + .25), ("eB", "¿LA OTRA IA?", TEAL, WHO + .95), ("hum", "¿LOS HUMANOS?", CHALK, WHO + 1.65)):
            if t > q: x, y, _ = SC.anchor(t, n); x = min(max(x, 175 if n == "eA" else 215), 825 if n == "eB" else 900); y = {"eA": 640, "eB": 850, "hum": 985}[n]; scaled(ctx, x, y, bounce(t, q) * (1 + .03 * math.sin((t - q) * 6)), lambda: tag(ctx, s, x, y, 52, c))
        if t > TE: scaled(ctx, 540, 1395, bounce(t, TE), lambda: tag(ctx, "TE LEO EN LOS COMENTARIOS", 540, 1395, 48, YEL))

TEND = S[6] + D[6] - 0.62
CUTS = [S[1], S[2], S[3], RD, S[4], S[5], S[6]]; WIPES = [(S[1], 1), (S[2], -1), (S[3], 1), (S[4], -1), (S[5], 1), (S[6], -1)]
BOOMS = [(IA, 18), (P["landB"] + .34, 13)] + [(q + .28, 8) for q in P["locks"]] + [(MES + .45, 7)]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    f = over_hook if t < S[1] else over_primes if t < S[2] else over_zeta if t < S[3] else over_tower if t < S[4] else over_check if t < S[5] else over_locks if t < S[6] else over_end
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *INK, 0); g.add_color_stop_rgba(0.35, *INK, 0.50); g.add_color_stop_rgba(1, *INK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); f(ctx, t)
    gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    for tc, sg in WIPES: eraser(ctx, t, tc, sg)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.6: a = amp * math.exp(-e * 6); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    return arr

if __name__ == "__main__":
    ck, lk = P["checks"], P["locks"]
    rk.run(frame, tl, OUT, "riemann", "Riemann",
           [("ding", .1, 0.22), ("whoosh", YR - .05, 0.25)] + [("pop", q + .3, 0.26) for q in P["jumps"]] + [("riser", IA - 1.5, 0.12), ("boom", IA, 0.6), ("whoosh", IA + .1, 0.2), ("ding", IA + .7, 0.24),
            ("whoosh", S[1], 0.25)] + [("pop", S[1] + .2 + i * .32, 0.14) for i in range(10)] + [("ding", S[1] + 2.5, 0.2), ("whoosh", AZ, 0.22), ("pop", OR - .1, 0.2), ("pop", OR + .05, 0.2), ("pop", OR + .2, 0.2),
            ("whoosh", S[2], 0.25)] + [("ding", ZT[i] + .3, 0.12) for i in range(0, 12, 2)] + [("riser", LN - 1.4, 0.12), ("boom", LN + .1, 0.35), ("boom", NP + .1, 0.4),
            ("whoosh", S[3], 0.25), ("whoosh", CL - .15, 0.2), ("riser", MIL - 1.6, 0.12), ("boom", MIL + .55, 0.45), ("pop", MIL + .75, 0.2), ("whoosh", RD, 0.28), ("boom", MES + .4, 0.45),
            ("whoosh", S[4], 0.22)] + [("pop", q, 0.26) for q in ck] + [("ding", ck[4] + .15, 0.26), ("whoosh", SAB - .1, 0.25), ("boom", P["landB"] + .34, 0.55), ("pop", SAB + .9, 0.2),
            ("whoosh", S[5], 0.22), ("whoosh", FA - .1, 0.2)] + [("boom", q + .28, 0.42) for q in lk] + [("whoosh", S[6], 0.22), ("ding", S[6] + .75, 0.26), ("whoosh", WHO - .2, 0.24), ("pop", WHO + .25, 0.28), ("pop", WHO + .95, 0.28), ("pop", WHO + 1.65, 0.28), ("ding", TE, 0.18)],
           style="lofi", seed=231,
           stills=[0.0, 1.0, YR + 1.3, IA + .05, IA + .9, S[1] + .02, S[1] + 2.9, AZ + .5, OR + .6, S[2] + 1.3, LN + .8, NP + .5, S[3] + 1.2, CL - .3, MIL + 1.1, RD + .8, MES + .8, S[4] + 1.5, SAB - .25, SAB + .5,
                   SAB + 1.6, S[5] + 1.2, FA + 1.6, FA + 3.2, S[6] + 1.1, WHO + .5, TE + .5, TEND + 1.2])
