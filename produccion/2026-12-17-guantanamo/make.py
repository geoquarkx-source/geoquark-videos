"""Reel 17/12/2026 — Guantánamo: la base de EE.UU. dentro de Cuba y los cheques que nadie cobra. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (.085, .155, .36); PAPER = (.995, .965, .87); CORAL = (1, .30, .41); TEAL = (.06, .56, .55); SUN = (1, .81, .25); WHITE = (1, 1, 1); NAVY = (.03, .05, .17); GREEN = (.13, .64, .36); MINT = (.62, .93, .88)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
w = lambda i, f: S[i] + D[i] * f
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=21, nums=NUMS), HL, y=1585, size=64, box=SUN)
gq.enable_fx(tl, W, H, caps, seed=241, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (170, 160, 90); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("guantanamo", TOTAL + 0.1, W, H, P)

# ------------------------------------------------ helpers
def st(ctx, s, x, y, size, col=INK, a=1.0, font=None, anchor="c", sh=False, maxw=860):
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
def slip(ctx, x, y, w_, h, seed=0):
    """papel de cheque: guilloché de ondas turquesa y coral, borde doble y talón perforado"""
    gq.rrect(ctx, x, y, w_, h, 14); ctx.set_source_rgba(*PAPER, 1); ctx.fill_preserve(); ctx.save(); ctx.clip(); ctx.set_line_width(2)
    for k in range(int(h / 17) + 5):
        ctx.new_path(); [ctx.line_to(x + i, y + (k - 2) * 17 + 15 * math.sin(i * .017 + k * .5 + seed)) for i in range(0, int(w_) + 12, 12)]
        ctx.set_source_rgba(*(TEAL if k % 2 else CORAL), .17); ctx.stroke()
    ctx.restore(); gq.rrect(ctx, x + 9, y + 9, w_ - 18, h - 18, 8); ctx.set_source_rgba(*TEAL, 1); ctx.set_line_width(7); ctx.stroke()
def card(ctx, x, y, w_, h, rot=0):
    ctx.save(); ctx.translate(x + w_ / 2, y + h / 2); ctx.rotate(rot); ctx.translate(-x - w_ / 2, -y - h / 2)
    gq.rrect(ctx, x + 8, y + 16, w_, h, 14); ctx.set_source_rgba(*NAVY, .38); ctx.fill(); slip(ctx, x, y, w_, h)
    for s in (x, x + w_):   # muescas de talonario
        for j in range(int(h / 34)): ctx.new_path(); ctx.arc(s, y + 24 + j * 34, 7, 0, 7); ctx.set_source_rgba(*TEAL, 1); ctx.fill()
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
def sweep(ctx, t, tc, sg=1):
    """transición TALONARIO: seis cheques gigantes cruzan la pantalla en fila, la tapan y siguen de largo"""
    u = (t - (tc - 0.32)) / 0.66
    if not 0 <= u <= 1: return
    n = 6; h = H / n
    for i in range(n):
        q = u * 1.3 - .3 * ((i * 5) % n) / n; a = ease(min(1, max(0, q / .5))); b = ease(min(1, max(0, (q - .5) / .5))); d = sg * (1 if i % 2 else -1)
        x = d * (-(1 - a) * 1300 + b * 1300)
        if abs(x) >= 1290: continue
        ctx.save(); ctx.translate(x, 0); gq.rrect(ctx, -60, i * h + 8, W + 120, h + 10, 14); ctx.set_source_rgba(*NAVY, .4); ctx.fill(); slip(ctx, -60, i * h - 4, W + 120, h + 10, i)
        ctx.rectangle(-60, i * h + 14, W + 120, 62); ctx.set_source_rgba(*(INK if i % 2 else CORAL), 1); ctx.fill(); st(ctx, "US$ 4.085", 540, i * h + 235, 150, CORAL if i % 2 else INK); ctx.restore()
def route(n, w0=0): pass
def arrow(ctx, x0, y0, x1, y1, col, k, lw=13):
    if k <= 0: return
    x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k; a = math.atan2(y1 - y0, x1 - x0); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*col, 1); ctx.set_line_width(lw)
    ctx.new_path(); ctx.move_to(x0, y0); ctx.line_to(x, y); ctx.stroke()
    for s in (-1, 1): ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x - 46 * math.cos(a + s * .55), y - 46 * math.sin(a + s * .55)); ctx.stroke()

# ------------------------------------------------ overlays
def over_hook(ctx, t):
    if t < NC - .05:
        e = 1 + .05 * math.exp(-t * 6) * math.sin(t * 30)
        scaled(ctx, 540, 320, e, lambda: (card(ctx, 50, 160, 980, 310, -.012), st(ctx, "EE.UU. LE PAGA", 540, 290, 104), st(ctx, "ALQUILER A CUBA", 540, 410, 104, CORAL)))
    else:
        slide(ctx, t, NC - .05, None, 1100, 0, lambda: (card(ctx, 50, 160, 980, 310, .012), st(ctx, "¡Y CUBA NO COBRA", 540, 285, 92), st(ctx, "LOS CHEQUES!", 540, 415, 120, CORAL)))
    src(ctx, "Fuentes: Star Tribune, NZ Herald, Diario Las Américas (2026) · Dibujo 3D", popk(t, .4))
def over_map(ctx, t):
    a = S[1]
    if t < SO - .1:
        def f(): card(ctx, 50, 160, 980, 290); st(ctx, "GUANTÁNAMO", 540, 290, 124, CORAL); st(ctx, "base de EE.UU. adentro de Cuba", 540, 385, 54, INK)
        slide(ctx, t, a + .02, SO - .1, 0, -480, f)
        x, y, v = SC.anchor(t, "base"); k = popk(t, a + .45)
        if v and k > 0:
            for r in range(3): e = (t * .9 + r / 3) % 1; ctx.new_path(); ctx.arc(x, y, 18 + 95 * e, 0, 7); ctx.set_source_rgba(*CORAL, .9 * (1 - e) * k); ctx.set_line_width(9); ctx.stroke()
            if t < w(1, .26): tag(ctx, "¡ACÁ!", min(x, 900), y + 130, 64, CORAL, WHITE)
        hx, hy, hv = SC.anchor(t, "habana")
        if hv and t < w(1, .17): rk.callout(ctx, hx, hy, "La Habana", popk(t, a + .5), col=SUN, dx=40, dy=-120, size=42)
        poptag(ctx, t, w(1, .34), "desde 1903", 540, 1335, 76, SUN)
    else:
        def f(): card(ctx, 50, 160, 980, 320); st(ctx, "PLAN DEL PENTÁGONO", 540, 250, 62, TEAL); st(ctx, "+ CIENTOS DE", 540, 350, 98, CORAL); st(ctx, "SOLDADOS", 540, 445, 98, CORAL)
        slide(ctx, t, SO - .1, None, 1100, 0, f)
        poptag(ctx, t, w(1, .88), "dice que son ejercicios", 540, 1335, 56, PAPER)
    src(ctx, "Mapa: Natural Earth" if t < SO - .1 else "Fuentes: CBS News y NBC News, 16/12/2026 · Ya hay unos 3.000 militares", popk(t, a + .3))
def over_rent(ctx, t):
    a = S[2]; n = 4085 * eout(prog(t, w(2, .13), w(2, .40)))
    if t < CAN - .05:
        slide(ctx, t, a + .02, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 310), st(ctx, f"US$ {gq.fmt(round(n))}", 540, 325, 164, CORAL), st(ctx, "POR AÑO", 540, 425, 78)))
        if t > a + .5: scaled(ctx, 540, 1290, bounce(t, a + .5), lambda: (tag(ctx, "la base: 117 km²", 540, 1225, 64, PAPER), tag(ctx, "≈ 16.000 canchas de fútbol", 540, 1335, 60, SUN)))
    else:
        c = t > CO + .05; slide(ctx, t, CAN - .05, None, 1100, 0, lambda: (card(ctx, 50, 160, 980, 310), st(ctx, "CADA CANCHA:" if not c else "¡25 CENTAVOS", 540, 285, 106, INK if not c else CORAL), st(ctx, "¿CUÁNTO?" if not c else "POR AÑO!", 540, 415, 120, CORAL if not c else INK)))
    src(ctx, "Cálculo propio: US$ 4.085 ÷ (117 km² ÷ 7.140 m²) · Incluye tierra y agua", popk(t, a + .3))
def over_fidel(ctx, t):
    a = S[3]
    if t < CJ - .1:
        def f(): card(ctx, 50, 160, 980, 310); st(ctx, "SOLO COBRÓ" if t < UP else "DIJO QUE FUE", 540, 285, 104); st(ctx, "1 CHEQUE" if t < UP else "UNA CONFUSIÓN", 540, 415, 124, CORAL)
        slide(ctx, t, a + .02, None, 0, -480, f) if t < UP - .02 else slide(ctx, t, UP - .02, None, 1100, 0, f)
        if t > UP: stamp(ctx, "¡UPS!", 790, 620, 110, SUN, t, UP + .25, .10, INK)
    else:
        slide(ctx, t, CJ - .1, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 310), st(ctx, "¿Y LOS DEMÁS?", 540, 285, 104), st(ctx, "¡AL CAJÓN!", 540, 415, 124, CORAL)))
    src(ctx, "Fuente: Fidel Castro en Granma, 2007 (vía NZ Herald) · Now I Know", popk(t, a + .3))
def over_treaty(ctx, t):
    a = S[4]
    if t < CU - .1: slide(ctx, t, a + .02, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 230), st(ctx, "¿POR QUÉ SIGUE AHÍ?", 540, 310, 92, CORAL)))
    elif t < US - .1:
        slide(ctx, t, CU - .1, None, -1100, 0, lambda: (card(ctx, 50, 160, 980, 300), gq.rrect(ctx, 100, 196, 880, 76, 16), ctx.set_source_rgba(.25, .56, .82, 1), ctx.fill(), st(ctx, "CUBA DICE", 540, 253, 56, WHITE), st(ctx, "OCUPACIÓN ILEGAL", 540, 385, 100)))
    elif t < DOS - .1:
        slide(ctx, t, US - .1, None, 1100, 0, lambda: (card(ctx, 50, 160, 980, 300), gq.rrect(ctx, 100, 196, 880, 76, 16), ctx.set_source_rgba(*CORAL, 1), ctx.fill(), st(ctx, "ESTADOS UNIDOS DICE", 540, 253, 56, WHITE), st(ctx, "HAY UN TRATADO", 540, 385, 100)))
    else:
        slide(ctx, t, DOS - .1, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 300), st(ctx, "HACEN FALTA", 540, 278, 92), st(ctx, "LAS 2 LLAVES", 540, 400, 116, CORAL)))
        poptag(ctx, t, DOS + .5, "o que EE.UU. se vaya", 540, 1345, 58, PAPER)
    src(ctx, "Fuentes: Tratado de 1934, art. III (Yale) · Cancillería de Cuba", popk(t, a + .3))
def over_water(ctx, t):
    a = S[5]
    if t < PL - .12:
        slide(ctx, t, a + .02, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 300), st(ctx, "1964", 540, 300, 150, CORAL), st(ctx, "CUBA LE CORTA EL AGUA" if t > AG - .5 else "¿LO MÁS LOCO?", 540, 405, 70)))
        stamp(ctx, "¡CORTADA!", 540, 1330, 92, CORAL, t, AG + .35, -.05)
        s_ = "Fuentes: GlobalSecurity; Diario Las Américas"
    elif t < LU - .25:
        slide(ctx, t, PL - .12, None, 1100, 0, lambda: (card(ctx, 50, 160, 980, 300), st(ctx, "AHORA LA SACA", 540, 285, 96), st(ctx, "¡DEL MAR!", 540, 405, 124, TEAL)))
        n = 12.9 * eout(prog(t, PL + .25, PL + 1.5)); poptag(ctx, t, PL + .25, f"{n:.1f} millones de litros por día".replace(".", ","), 540, 1340, 56, MINT)
        s_ = "Planta desalinizadora: 3,4 millones de galones por día (GlobalSecurity)"
    elif t < AP - .12:
        slide(ctx, t, LU - .25, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 240), st(ctx, "¡Y LUZ PROPIA!", 540, 318, 116, CORAL)))
        x, y, v = SC.anchor(t, "burger")
        if v and 60 < x < 1000: rk.callout(ctx, x, y, "único McDonald's de Cuba", popk(t, LU + .15), col=SUN, side=1, dx=10, dy=-150, size=40)
        s_ = "Fuentes: EFE / Diario Las Américas y Expreso, 2026"
    else:
        slide(ctx, t, AP - .12, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 300), st(ctx, "AFUERA:", 540, 275, 78), st(ctx, "¡APAGONES!", 540, 405, 130, CORAL)))
        x, y, v = SC.anchor(t, "base"); k = eout(prog(t, AP + .55, AP + .8))
        if k > 0: arrow(ctx, 740, 1190, x - 8, y + 62, SUN, k); scaled(ctx, 640, 1235, bounce(t, AP + .55), lambda: tag(ctx, "LA BASE, CON LUZ", 620, 1245, 64, SUN))
        s_ = "Déficit previsto en Cuba el 17/12/2026: 1.665 MW (Cubadebate) · Luces: dibujo"
    src(ctx, s_, popk(t, a + .3))
def over_end(ctx, t):
    a = S[6]; si, no, te = w(6, .39), w(6, .48), w(6, .60)
    slide(ctx, t, a + .02, None, 0, -480, lambda: (card(ctx, 50, 160, 980, 300), st(ctx, "¿EE.UU. TIENE QUE", 540, 275, 84), st(ctx, "DEVOLVERLA?", 540, 405, 126, CORAL)))
    for x, s, c, q in ((290, "SÍ", TEAL, si), (790, "NO", CORAL, no)):
        if t > q: scaled(ctx, x, 1230, bounce(t, q) * (1 + .03 * math.sin((t - q) * 6)), lambda: (gq.rrect(ctx, x - 186, 1153, 380, 190, 95), ctx.set_source_rgba(*NAVY, .4), ctx.fill(), gq.rrect(ctx, x - 190, 1138, 380, 190, 95), ctx.set_source_rgba(*c, 1), ctx.fill_preserve(), ctx.set_source_rgba(*PAPER, 1), ctx.set_line_width(10), ctx.stroke(), st(ctx, s, x, 1276, 124, WHITE)))
    if t > te: scaled(ctx, 540, 1385, bounce(t, te), lambda: tag(ctx, "TE LEO EN LOS COMENTARIOS", 540, 1378, 46, SUN))

TEND = S[6] + D[6] - 0.62
SWEEPS = [(S[1], 1), (S[2], -1), (S[3], 1), (S[4], -1), (S[5], 1), (S[6], -1)]; PUSH = [SO - .15, PL - .15, AP - .12]
BOOMS = [(SL + .2, 18), (CO + .02, 14), (ST, 15), (SL2 + .2, 12), (LK + .28, 18), (CU + .7, 7)]
def push(arr, t, tc):
    u = abs(t - tc) / .12
    if u >= 1: return arr
    d = int(220 * (1 - u) ** 2 * (1 if t < tc else -1)); return np.ascontiguousarray(np.roll(arr, d, 1)) if d else arr
def frame(t):
    arr = SC.frame_bgra(t)
    for tc in PUSH: arr = push(arr, t, tc)
    sf = gq.surface(arr); ctx = cairo.Context(sf)
    f = over_hook if t < S[1] else over_map if t < S[2] else over_rent if t < S[3] else over_fidel if t < S[4] else over_treaty if t < S[5] else over_water if t < S[6] else over_end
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
    dr = P["drop"]
    rk.run(frame, tl, OUT, "guantanamo", "Guantanamo",
           [("ding", .1, 0.22), ("whoosh", .9, 0.14), ("whoosh", 2.0, 0.14), ("whoosh", NC - .05, 0.25), ("riser", SL - 1.4, 0.12), ("boom", SL + .18, 0.6), ("whoosh", SL + .3, 0.2),
            ("whoosh", S[1], 0.26), ("pop", S[1] + .5, 0.24), ("whoosh", w(1, .12), 0.2), ("pop", w(1, .34), 0.22), ("whoosh", SO - .12, 0.26)] + [("pop", dr[0] + 1.1 + i * .22, 0.14) for i in range(9)] + [("pop", w(1, .88), 0.2),
            ("whoosh", S[2], 0.25), ("ding", w(2, .40), 0.22), ("riser", CO - 1.5, 0.13), ("whoosh", CAN, 0.22), ("boom", CO, 0.4), ("ding", CO + .12, 0.28),
            ("whoosh", S[3], 0.25), ("boom", ST, 0.55), ("whoosh", UP, 0.22), ("pop", UP + .25, 0.28), ("whoosh", CJ - .4, 0.25), ("whoosh", CJ + .5, 0.15), ("boom", SL2 + .18, 0.5),
            ("whoosh", S[4], 0.22), ("boom", LK + .28, 0.5), ("whoosh", CU - .1, 0.2), ("pop", CU + .5, 0.28), ("pop", CU + .75, 0.2), ("whoosh", US - .1, 0.2), ("whoosh", DOS - .1, 0.2), ("ding", DOS + .2, 0.2), ("pop", DOS + .5, 0.2),
            ("whoosh", S[5], 0.22), ("riser", AG - .9, 0.12), ("boom", AG + .35, 0.42), ("whoosh", PL - .12, 0.25), ("pop", PL + .25, 0.22), ("whoosh", LU - .3, 0.2), ("ding", LU + .05, 0.28), ("whoosh", AP - .12, 0.26), ("boom", AP + .35, 0.3), ("pop", AP + .55, 0.26),
            ("whoosh", S[6], 0.24), ("riser", S[6] + .25, 0.1), ("pop", w(6, .39), 0.28), ("pop", w(6, .48), 0.28), ("ding", w(6, .60), 0.2)],
           style="afro", seed=241,
           stills=[0.0, 1.5, NC + .4, SL + .35, S[1], S[1] + .9, w(1, .3), w(1, .46), SO + 1.1, w(1, .95), S[2] + .8, w(2, .45), CAN + .5, CO + .5, ST - .1, ST + .4, UP + .5, CJ + .6, SL2 + .3, S[4] + .7, CU + .6, US + .6, DOS + .8,
                   S[5] + .8, AG + .6, PL + .7, LU + .4, AP - .25, AP + .5, AP + 1.0, w(6, .25), w(6, .7), TEND + 1.2])
