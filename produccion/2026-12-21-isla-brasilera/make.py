"""Reel 21/12/2026 — Isla Brasilera, PARTE 2 de la serie Uruguay–Brasil. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "río al atardecer": azul profundo, teal de río, arena, naranja atardecer, verde camalote, crema
DEEP = (.07, .16, .27); TEAL = (.16, .58, .62); SAND = (.95, .82, .56); ORG = (.98, .52, .2); CAM = (.45, .72, .3); CRE = (1, .96, .88); INK = (.07, .12, .19)
RED = (.86, .25, .2); ARC = (.455, .725, .918); BRG = (.07, .61, .28); WHITE = (1, 1, 1); DK = DEEP; AMA = ORG; MUS = ORG

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=ORG)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
WARP = {0: [("Uruguay", 3.7)], 1: [("Parte", 1.93), ("donde", 3.68)], 2: [("dice:", 2.32), ("boca", 3.74)], 3: [("Lo", 2.67), ("Brasil:", 5.33)], 4: [("En", .74), ("Bomberos", 4.66), ("¡y", 7.48)], 5: [("Hoy,", 2.46)], 6: [("Te", .7), ("Y", 2.29), ("¡todos", 3.37)]}
warp_caps(WARP)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=421, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 40, 60); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("isla", TOTAL + 0.1, W, H, P)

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
def slab(ctx, t, a, l1, l2, s1=66, s2=124, b=None, still=False, c2=INK):
    """cartel = BOLETO DE LANCHA: ticket crema con troquel a la izquierda (talón naranja con ancla), borde de olas abajo; cae desde arriba con balanceo"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 8) * math.cos(u * 12); y = 230; x, w, h = 50, 980, 280
    ctx.save(); ctx.translate(0, (1 - k) * -600); ctx.translate(540, y); ctx.rotate(.02 * math.sin(t * 2.1) + (0 if still else .15 * math.exp(-u * 5) * math.sin(u * 14))); ctx.translate(-540, -y)
    gq.rrect(ctx, x + 10, y + 14, w, h, 22); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 22); ctx.set_source_rgba(*CRE, 1); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 22); ctx.clip(); ctx.rectangle(x, y, 150, h); ctx.set_source_rgba(*ORG, 1); ctx.fill()
    ctx.new_path(); ctx.move_to(x, y + h)
    for i in range(41): xx = x + i * w / 40; ctx.line_to(xx, y + h - 26 + 9 * math.sin(i * .9 + t * 4))
    ctx.line_to(x + w, y + h); ctx.close_path(); ctx.set_source_rgba(*TEAL, 1); ctx.fill(); ctx.restore()
    for i in range(12): ctx.new_path(); ctx.arc(x + 150, y + 14 + i * 23.5, 6, 0, 6.3); ctx.set_source_rgba(*DEEP, 1); ctx.fill()
    # ancla
    ax, ay = x + 75, y + h / 2 - 10; ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(9); ctx.new_path(); ctx.arc(ax, ay - 44, 13, 0, 6.3); ctx.stroke(); ctx.move_to(ax, ay - 31); ctx.line_to(ax, ay + 44); ctx.stroke(); ctx.move_to(ax - 26, ay - 10); ctx.line_to(ax + 26, ay - 10); ctx.stroke(); ctx.new_path(); ctx.arc(ax, ay + 10, 36, .35, 2.8); ctx.stroke()
    gq.rrect(ctx, x, y, w, h, 22); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(6); ctx.stroke()
    st(ctx, l1, 615, y + 70 + s1 * .36 * .78, s1 * .78, INK, maxw=760)
    st(ctx, l2, 615, y + 190 + s2 * .36 * .85, s2 * .85, c2, maxw=790)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = BOYA: píldora con franjas, aro blanco y anillo de agua abajo"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 1.9); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    ctx.save(); ctx.translate(x, y + h * .62); ctx.scale(1, .22); ctx.new_path(); ctx.arc(0, 0, tw * .55, 0, 6.3); ctx.restore(); ctx.set_source_rgba(*CRE, .55); ctx.set_line_width(4); ctx.stroke()
    for dx, dy, c in ((5, 8, (0, 0, 0, .4)), (0, 0, (*fill, 1))): gq.rrect(ctx, x0 + dx, y0 + dy, tw, h, h / 2); ctx.set_source_rgba(*c); ctx.fill()
    ctx.save(); gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.clip(); ctx.rectangle(x0, y0, size * .55, h); ctx.rectangle(x0 + tw - size * .55, y0, size * .55, h); ctx.set_source_rgba(*RED, 1); ctx.fill(); ctx.restore()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    st(ctx, s, x, y + size * 0.38, size, fg, maxw=tw - size * 1.3)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CRE, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "URUGUAY–BRASIL · PARTE 2"; ctx.select_font_face(gq.FONT); ctx.set_font_size(34); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*DEEP, .92); ctx.fill_preserve(); ctx.set_source_rgba(*ORG, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 172, 34, CRE); ctx.restore()
# ---- transición OLA DE RÍO: tres bandas onduladas (teal, arena, naranja) suben desde abajo, tapan y siguen hacia arriba
def sweepT(ctx, t, tc, n):
    u = (t - tc) / .4
    if not -1 < u < 1: return
    for j, c in enumerate((TEAL, SAND, ORG) if n % 2 else (DEEP, TEAL, CRE)):
        e = ease(min(1, max(0, (u + 1) / 2 * 1.2 - j * .08)))
        top = H + 200 - e * (H * 2 + 500) + j * 120; bot = top + H + 260
        ctx.new_path(); ctx.move_to(0, bot)
        for i in range(25): ctx.line_to(i * W / 24, top + 50 * math.sin(i * .8 + t * 9 + j))
        ctx.line_to(W, bot); ctx.close_path(); ctx.set_source_rgba(*c, 1); ctx.fill()
# ---- corte dentro de la frase: ONDAS en el agua (elipses que se abren desde el centro)
ADV = [URU - .1, RIO - .1, BOM - .1]
def glitch(arr, t): return arr
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for j in range(4):
            r = 80 + 1200 * ease(min(1, max(0, u * 1.2 - j * .1)))
            ctx.save(); ctx.translate(540, 1000); ctx.scale(1, .45); ctx.new_path(); ctx.arc(0, 0, r, 0, 6.3); ctx.restore(); ctx.set_source_rgba(*CRE, .6 * (1 - u)); ctx.set_line_width(14 - j * 3); ctx.stroke()
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
TEND = S[6] + D[6] + .05
def cy_(y): return min(max(y, 640), 1330)

#OVERLAYS
REDT = (.8, .18, .12)
def over0(ctx, t):
    if t < URU - .1: slab(ctx, t, -1, "ISLA BRASILERA:", "1 HABITANTE, 2 DUEÑOS", 66, 112, still=True)
    else: slab(ctx, t, URU - .1, "Y URUGUAY DICE:", "¡ES MÍA!", 66, 160, c2=(.12, .37, .77))
    if HOM - .1 < t < URU - .1:
        x, y = at("man", t); n = cnt(t, HOM, ANO + .2, 0, 40); poptag(ctx, t, HOM - .1, f"+{n} AÑOS AHÍ", x + 60, cy_(y - 110), 52, ORG)
    src(ctx, "Un solo habitante de 1964 a 2011 (G1 y Central Sul de Jornais; PUCRS, 2025)", popk(t, 1.0))
def over1(ctx, t):
    a = S[1]
    if t < PAR - .1: slab(ctx, t, a + .02, "AYER, PARTE 1:", "RINCÓN DE ARTIGAS", 62, 116)
    elif t < TOC - .1: slab(ctx, t, PAR - .1, "PARTE 2:", "ISLA BRASILERA", 62, 130, c2=REDT)
    else: slab(ctx, t, TOC - .1, "DONDE SE TOCAN", "3 PAÍSES", 62, 150)
    if t < PAR + .3: x, y = at("rin", t); poptag(ctx, t, RIN, "Rincón de Artigas", x, cy_(y - 70), 40, CRE)
    if t > IBR: x, y = at("pin", t); poptag(ctx, t, IBR, "Isla Brasilera", x, cy_(y - 70), 44, ORG)
    for k, nm, tt, c in (("mUY", "URUGUAY", U1, ARC), ("mBR", "BRASIL", B1, CAM), ("mAR", "ARGENTINA", A1, SAND)):
        if t > tt: x, y = at(k, t); poptag(ctx, t, tt, nm, x, cy_(y), 40, c)
    src(ctx, "Mapa: Natural Earth · la isla está en la desembocadura del Cuareim en el río Uruguay", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < BOC - .1: slab(ctx, t, a + .02, "TRATADO DE 1851:", "LAS ISLAS DE LA BOCA", 66, 104)
    else: slab(ctx, t, BOC - .1, "DE LA BOCA DEL CUAREIM...", "¡PARA BRASIL!", 56, 140, c2=BRG)
    src(ctx, "Tratado de Límites Brasil–Uruguay, 12/10/1851, art. III", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < RIO - .1: slab(ctx, t, a + .02, "URUGUAY RESPONDE:", "NO ESTÁ EN LA BOCA", 62, 112, c2=REDT)
    elif t < M40 - .1: slab(ctx, t, RIO - .1, "ESTÁ EN EL", "RÍO URUGUAY", 66, 140, c2=(.12, .37, .77))
    elif t < BRS - .1: slab(ctx, t, M40 - .1, "LA RECLAMA DESDE", str(round(1851 + 89 * ease(prog(t, M40 - .1, M40 + .5)))), 62, 160)
    else: slab(ctx, t, BRS - .1, "BRASIL:", "LÍMITE CERRADO", 66, 136, c2=BRG)
    if a + .3 < t < RIO + .2: x, y = at("boca", t); poptag(ctx, t, a + .3, "Boca del Cuareim", x, cy_(y - 90), 40, SAND)
    if RIO < t < BRS - .1: x, y = at("isl", t); poptag(ctx, t, RIO + .1, "Río Uruguay", x - 290, cy_(y + 330), 44, ARC)
    src(ctx, "Uruguay: nota de 1940 y notas de 1988–1997 · Brasil: nota de 1989 (tesis UnB, 2025)", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < INC - .1: slab(ctx, t, a + .02, "¿LO MÁS", "LOCO?", 66, 150, c2=REDT)
    elif t < BOM - .1: slab(ctx, t, INC - .1, "2009: UN INCENDIO", f"CERCA DEL {cnt(t, INC, P40 + .3, 0, 40)} %", 62, 128, c2=REDT)
    elif t < CAS - .3: slab(ctx, t, BOM - .1, "BOMBEROS DE", "URUGUAY Y BRASIL", 66, 118, c2=(.12, .37, .77))
    else: slab(ctx, t, CAS - .3, "¡Y LA CASA", "QUEDÓ EN PIE!", 66, 136, c2=BRG)
    if t > JUN - .2 and t < CAS - .3: poptag(ctx, t, JUN - .2, "¡JUNTOS!", 540, 1300, 56, ORG)
    src(ctx, "7/8/2009 · bomberos de Barra do Quaraí y Bella Unión (G1, 8/8/2009)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < HOY - .1: slab(ctx, t, a + .02, "SU ÚNICO HABITANTE", "SE FUE EN 2011", 62, 128)
    else: slab(ctx, t, HOY - .1, "HOY, LA ISLA", "ESTÁ VACÍA", 66, 150, c2=REDT)
    src(ctx, "Se mudó por salud con su familia a Uruguaiana (Brasil) y murió poco después", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEG
    if u <= 0 or t > TEND: return
    tap = SEG + .95; on = t > tap; cy = 820; s = bounce(t, SEG) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .05, .08, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(CAM if on else ORG), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CRE, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK if on else CRE, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(ORG if i % 2 else TEAL), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CRE, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*TEAL, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > TOD: scaled(ctx, 540, 1080, bounce(t, TOD), lambda: tag(ctx, "TODOS LOS DÍAS, UNA FRONTERA RARA", 540, 1080, 44, SAND))
def over6(ctx, t):
    a = S[6]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿DE QUIÉN", "ES LA ISLA?", 66, 140, c2=REDT)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, ORG, b=SEG - .05); follow(ctx, t)

BOOMS =  [(P["uyf"] + .3, 10), (P["pin"], 7), (P["seal"] + .28, 12), (P["lock"] + .3, 12), (P["fire"] + .2, 9), (P["casa"], 7)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): sweepT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "UNA FRONTERA RARA CADA DÍA", 540, 1330, 48, SAND))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("slide", "swish", "sweep_down")[j % 3], S[j] - .36, .26), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "isla", "Isla Brasilera parte 2",
           cut + [E("blip", .25, .2), E("pop", HOM - .1, .22)] + [E("tick", HOM + k * .25, .12) for k in range(6)] + [E("riser_short", URU - .9, .2), E("thump", P["uyf"] + .3, .34), E("chime", URU + .4, .18)]
           + [E("pop", RIN, .2), E("swish", PAR, .22), E("sparkle", IBR, .26)] + [E("pop", x, .2) for x in (U1, B1, A1)]
           + [E("tape", S[2] + .2, .22), E("slide", S[2] + .6, .2), E("click", BOC, .2), E("impact", P["seal"] + .28, .34)]
           + [E("blip", S[3] + .3, .22), E("glitch", RIO - .1, .2), E("swish", RIO + .1, .2)] + [E("tick", M40 + k * .12, .12) for k in range(5)] + [E("thump", P["lock"] + .3, .36), E("click", P["lock"] + .6, .22)]
           + [E("chime", LOC, .2), E("boom", P["fire"] + .2, .3), E("tick", P40, .16), E("slide", BOM - .1, .22), E("sparkle", JUN - .2, .26), E("pop", CAS, .24)]
           + [E("tape", S[5] + .3, .2), E("sweep_down", HOY - .2, .24), E("chime", VAC, .2)]
           + [E("blip", S[6] + .1, .24), E("pop", LEO, .24), E("slide", SEG, .22), E("click", SEG + .95, .4), E("sparkle", SEG + 1.02, .3), E("thump", TOD, .26), E("pop", TEND + .25, .26)],
           style="afro", seed=421,
           stills=[0.0, .7, 1.6, 2.6, URU + .4, S[1] + .4, PAR + .3, IBR + .4, A1 + .3, S[2] + .5, BOC + .2, BRA + .3, S[3] + .4, RIO + .4, M40 + .5, BRS + .4, S[4] + .3, INC + .6, P40 + .4, BOM + .8, JUN, CAS + .4, S[5] + .5, FUE + .4, HOY + .5, S[6] + .4, LEO + .6, SEG + .5, SEG + 1.3, TOD + .5, TEND + .2, TEND + .9])
