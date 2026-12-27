"""Reel 27/12/2026 — Malvinas 2026, PARTE 1: el saludo de Navidad del primer ministro británico (Burnham) a Malvinas, 1833, referéndum 2013 (1.513 a 3), postura argentina y ONU 1965, puerto y recursos, Milei y EE.UU. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "faro y pingüino": azul petróleo profundo, crema, amarillo pico, rojo buzón, celeste, lavanda
PET = (.06, .22, .33); PET2 = (.03, .12, .2); YEL = (1, .78, .27); RED = (.84, .19, .17); CEL = (.45, .67, .87); LAV = (.73, .65, .88); CREAM = (1, .95, .86)
INK = (.08, .08, .14); WHITE = (1, 1, 1); DK = (.04, .06, .16); AQU = (.25, .66, .98)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=YEL)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=621, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (90, 160, 210); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("malvnav", TOTAL + 0.1, W, H, P)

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
def star5(ctx, x, y, r, col, al, rot=0):
    ctx.move_to(x + r * math.cos(rot - math.pi / 2), y + r * math.sin(rot - math.pi / 2))
    for i in range(1, 10): q = r if i % 2 == 0 else r * .42; a = rot - math.pi / 2 + i * math.pi / 5; ctx.line_to(x + q * math.cos(a), y + q * math.sin(a))
    ctx.close_path(); ctx.set_source_rgba(*col, al); ctx.fill_preserve(); ctx.set_source_rgba(*INK, al); ctx.set_line_width(4); ctx.stroke()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=YEL):
    """cartel = PANTALLA DE VIDEO: marco crema, pantalla petróleo, barra de reproducción con ▶ y progreso, punto EN VIVO; entra con zoom de "play" """
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 230, 980, 290
    k = 1 if still else eout(min(1, u / .26)); sc = .6 + .4 * k + (0 if still else .05 * math.exp(-max(0, u - .26) * 8) * math.sin(max(0, u - .26) * 26))
    ctx.save(); ctx.translate(540, y + h / 2); ctx.scale(sc, sc); ctx.translate(-540, -(y + h / 2))
    gq.rrect(ctx, x + 12, y + 16, w, h, 30); ctx.set_source_rgba(0, 0, 0, .45 * k); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 30); ctx.set_source_rgba(*CREAM, k); ctx.fill()
    gq.rrect(ctx, x + 18, y + 18, w - 36, h - 74, 20); ctx.set_source_rgba(*PET, .98 * k); ctx.fill()
    # barra de reproducción
    bx, by = x + 110, y + h - 30; ctx.move_to(x + 44, by - 16); ctx.line_to(x + 74, by); ctx.line_to(x + 44, by + 16); ctx.close_path(); ctx.set_source_rgba(*RED, k); ctx.fill()
    gq.rrect(ctx, bx, by - 6, w - 260, 12, 6); ctx.set_source_rgba(*INK, .25 * k); ctx.fill()
    pg = min(1, (u if not still else t) / 6); gq.rrect(ctx, bx, by - 6, max(12, (w - 260) * pg), 12, 6); ctx.set_source_rgba(*RED, k); ctx.fill(); ctx.arc(bx + (w - 260) * pg, by, 12, 0, 6.3); ctx.fill()
    if (t * 1.6) % 1 < .6: ctx.arc(x + w - 120, by, 9, 0, 6.3); ctx.set_source_rgba(*RED, k); ctx.fill()
    st(ctx, "EN VIVO", x + w - 102, by + 10, 26, INK, k, font=gq.FONT, anchor="l", maxw=200)
    st(ctx, l1, 540, y + 92 + s1 * .36 * .95, s1 * .95, CREAM, k, maxw=900)
    st(ctx, l2, 540, y + 182 + s2 * .36 * .85, s2 * .85, c2, k, maxw=900)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = píldora con triangulito ▶"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 2.2); x = min(max(x, tw / 2 + 30), W - 30 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    gq.rrect(ctx, x0 + 5, y0 + 8, tw, h, h / 2); ctx.set_source_rgba(0, 0, 0, .4); ctx.fill()
    gq.rrect(ctx, x0, y0, tw, h, h / 2); ctx.set_source_rgba(*fill, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(5); ctx.stroke()
    bx, r = x0 + size * .8, size * .34; ctx.move_to(bx - r * .7, y - r); ctx.line_to(bx + r, y); ctx.line_to(bx - r * .7, y + r); ctx.close_path(); ctx.set_source_rgba(*(RED if fill != RED else CREAM), 1); ctx.fill()
    st(ctx, s, x + size * .35, y + size * 0.38, size, fg, maxw=tw - size * 1.9)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "MALVINAS 2026 · PARTE 1"; ctx.select_font_face(gq.FONT); ctx.set_font_size(36); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*RED, .97); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 173, 36, CREAM); ctx.restore()
# ---- transición CAMBIO DE CANAL: franjas horizontales de estática + barras de color que barren de arriba abajo
BARS = [CREAM, YEL, CEL, (.4, .8, .5), LAV, RED, PET]
def chanT(ctx, t, tc, n):
    u = (t - tc) / .34
    if not -1 < u < 1: return
    cov = 1 - abs(u)  # 0 → 1 → 0
    hh = H * eout(cov * 1.15)
    for i, c in enumerate(BARS):
        bw = W / len(BARS); ctx.rectangle(i * bw, (H - hh) / 2, bw + 1, hh); ctx.set_source_rgba(*c, 1); ctx.fill()
    rng = np.random.default_rng(int(t * 60) + n)
    for k in range(26):
        yy = rng.uniform(0, H); hb = rng.uniform(6, 40); ctx.rectangle(0, yy, W, hb); g_ = rng.uniform(.2, 1); ctx.set_source_rgba(g_, g_, g_, .55 * cov); ctx.fill()
# ---- corte dentro de la frase: ESTRELLITAS/COPOS que estallan del centro
ADV = [MAL - .15, SEG - .2, ARG1 - .2, V1513 - .2, TRES - .2, DISP - .2, ONU - .3, APOYO - .2, PETRO - .5, ALIA - .2, RECUP - .2]
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for k in range(14):
            a = k * .449 + tc; r = 140 + 720 * eout(u); xx, yy = 540 + math.cos(a) * r, 960 + math.sin(a) * r * 1.3
            star5(ctx, xx, yy, 20 + 8 * (k % 3), (YEL, CREAM, CEL, LAV)[k % 4], (1 - u) * .9, rot=u * 3 + k)
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[6] + D[6] + .05

def over0(ctx, t):
    if t < SEG - .25: slab(ctx, t, -1, "EN NAVIDAD, LONDRES A MALVINAS:", "«SEGUIRÁN SIENDO BRITÁNICAS»", 56, 90, still=True, c2=YEL)
    else: slab(ctx, t, SEG - .25, "«SEGUIRÁN SIENDO BRITÁNICAS", "MIENTRAS USTEDES QUIERAN»", 60, 82, c2=YEL)
    if t < BRIT - .6: poptag(ctx, t, -.1, "VIDEO DEL 24/12 · LONDRES", 540, 600, 42, YEL)
    if t > BRIT + .3: x, y = at("ukA", t); poptag(ctx, t, BRIT + .3, "ISLAS MALVINAS", 540, 1330, 44, CREAM)
    src(ctx, "Ámbito 24/12/2026 · Emol 25/12/2026", popk(t, .9))
def over1(ctx, t):
    a = S[1]
    if t < ARG1 - .25: slab(ctx, t, a + .02, "ANDY BURNHAM,", "PRIMER MINISTRO BRITÁNICO", 64, 84, c2=CREAM)
    else: slab(ctx, t, ARG1 - .25, "LA ARGENTINA LAS RECLAMA", "DESDE 1833", 58, 126, c2=YEL)
    if t > Y1833:
        yr = 1833 + int(round((2026 - 1833) * eout(prog(t, Y1833, Y1833 + 1.3)))); poptag(ctx, t, Y1833, f"1833 → {yr}: {yr - 1833} AÑOS", 540, 1330, 44, YEL)
    if t > a + .6: x, y = at("isB", t); poptag(ctx, t, a + .6, "MALVINAS", x, cy_(y - 150), 40, CREAM)
    if t > ARG1: x, y = at("arB", t); poptag(ctx, t, ARG1, "ARGENTINA", x + 60, cy_(y - 60), 40, CEL)
    src(ctx, "Perfil 4/9/2026", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < V1513 - .25: slab(ctx, t, a + .02, "LONDRES SE APOYA EN", "EL REFERÉNDUM DE 2013", 60, 104, c2=YEL)
    elif t < TRES - .25:
        n = int(round(1513 * eout(prog(t, V1513, V1513 + 1.6)))); slab(ctx, t, V1513 - .25, "POR SEGUIR SIENDO BRITÁNICOS:", f"{n:,}".replace(",", ".") + " VOTOS", 56, 122, c2=YEL)
    else: slab(ctx, t, TRES - .25, "Y POR EL NO:", "SOLO 3", 64, 140, c2=RED)
    if t > V1513 + 1.7 and t < TRES - .3: x, y = at("siC", t); poptag(ctx, t, V1513 + 1.7, "SÍ · 1.513", x + 120, cy_(y), 44, (.4, .8, .5))
    if t > TRES + .5: poptag(ctx, t, TRES + .5, "NO · 3", 540, 1330, 46, RED, CREAM)
    src(ctx, "Referéndum de marzo de 2013 (NPR, 11/3/2013)", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < DISP - .25: slab(ctx, t, a + .02, "LA ARGENTINA:", "«ESE VOTO NO DECIDE»", 62, 110, c2=CEL)
    elif t < ONU - .3: slab(ctx, t, DISP - .25, "ES UNA DISPUTA", "ENTRE DOS PAÍSES", 66, 118, c2=YEL)
    else: slab(ctx, t, ONU - .3, "LA ONU PIDE NEGOCIAR", "DESDE 1965", 62, 126, c2=YEL)
    if t > a + .5 and t < ONU - .3: x, y = at("hD", t); poptag(ctx, t, a + .5, "ARGENTINA", x + 40, cy_(y - 40), 40, CEL)
    src(ctx, "Res. 2065 (XX) de la Asamblea General de la ONU", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < APOYO - .25: slab(ctx, t, a + .02, "BURNHAM PROMETIÓ", "UN PUERTO NUEVO", 64, 120, c2=YEL)
    elif t < PETRO - .5: slab(ctx, t, APOYO - .25, "Y APOYO PARA EXPLOTAR", "SUS RECURSOS", 62, 124, c2=YEL)
    else: slab(ctx, t, PETRO - .5, "JUSTO DONDE AVANZA", "UN PROYECTO DE PETRÓLEO", 62, 96, c2=YEL)
    if PARG < t < PETRO - .5: x, y = at("townE", t); poptag(ctx, t, PARG, "PUERTO ARGENTINO (STANLEY)", 540, cy_(y - 120), 38, CREAM)
    if t > PETRO + .2: x, y = at("platE", t); poptag(ctx, t, PETRO + .2, "PROYECTO SEA LION", x, cy_(y - 60), 40, YEL)
    src(ctx, "Ámbito 24/12/2026 · Conclusión 25/12/2026", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < ALIA - .25: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "MILEI Y EE.UU.", 62, 124, c2=YEL)
    else: slab(ctx, t, ALIA - .25, "MILEI: LA ALIANZA CON EE.UU.", "VA A RECUPERAR LAS ISLAS", 54, 88, c2=YEL)
    x, y = at("hF", t); poptag(ctx, t, a + .3, "ARGENTINA", x - 30, cy_(y - 20), 40, CEL, b=RECUP - .2)
    x, y = at("eF", t); poptag(ctx, t, a + .5, "EE.UU.", x + 40, cy_(y - 20), 40, CREAM, b=RECUP - .2)
    if t > RECUP + .3: poptag(ctx, t, RECUP + .3, "¿CAMBIA ALGO? → PARTE 2", 540, 1330, 42, YEL)
    src(ctx, "Conclusión 25/12/2026 (declaraciones en la Casa Rosada)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEGU
    if u <= 0 or t > TEND: return
    tap = SEGU + .95; on = t > tap; cy = 820; s = bounce(t, SEGU) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(YEL if on else RED), 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK if on else CREAM, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(12):
            a_ = i * .524; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: star5(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 34 * q + 1, (YEL, CREAM, CEL)[i % 3], q, rot=t * 4)
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*PET, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > MAN - .5: scaled(ctx, 540, 1110, bounce(t, MAN - .5), lambda: tag(ctx, "LA PARTE 2 SALE MAÑANA", 540, 1110, 46, YEL))
def over6(ctx, t):
    a = S[6]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿DECIDEN LOS ISLEÑOS", "O SE NEGOCIA ENTRE PAÍSES?", 60, 84, c2=YEL)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 160, b=TEND)
    if t < SEGU:
        x, y = at("panL", t); poptag(ctx, t, ISLE, "ISLEÑOS", x, cy_(y - 210), 42, CREAM)
        x, y = at("panR", t); poptag(ctx, t, NEGO, "PAÍSES", x, cy_(y - 210), 42, CEL)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, YEL, b=SEGU - .05); follow(ctx, t)

BOOMS = [(BRIT + .3, 9), (TRES + .35, 7)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): chanT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "LA PARTE 2 SALE MAÑANA", 540, 1330, 44, YEL))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("glitch", "tape", "glitch", "tape", "glitch", "tape")[j - 1], S[j] - .36, .2), E("click", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "malvnav", "Malvinas 2026 parte 1",
           cut + [E("blip", .15, .2), E("chime", NAV, .2), E("pop", VID, .2), E("sparkle", MAL, .2), E("swish", BRIT - .4, .2), E("thump", BRIT + .3, .3), E("impact", BRIT + .32, .22)]
           + [E("pop", BUR, .2), E("slide", ARG1, .2)] + [E("tick", Y1833 + k * .1, .12) for k in range(12)] + [E("chime", Y1833 + 1.3, .2)]
           + [E("pop", REF, .2), E("riser_short", V1513 - .2, .18)] + [E("tick", V1513 + k * .12, .12) for k in range(13)] + [E("sparkle", V1513 + 1.7, .24)] + [E("pop", TRES + k * .22, .2) for k in range(3)] + [E("thump", TRES + .35, .26)]
           + [E("blip", ARG3, .2), E("slide", DISP - .2, .2), E("swish", ONU - .3, .2), E("thump", ONU + .2, .26), E("chime", NEG, .2)]
           + [E("pop", PUERTO, .2)] + [E("thump", PUERTO + .1 + k * .12, .14) for k in range(9)] + [E("sparkle", RECU, .2), E("sweep_down", PETRO - .4, .2), E("boom", PETRO, .16)]
           + [E("swish", LOCO, .2), E("pop", ALIA, .22), E("click", EEUU, .2), E("riser_short", RECUP - .3, .18), E("pop", RECUP + .3, .24)]
           + [E("pop", ISLE, .22), E("pop", NEGO, .22), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("thump", MAN - .5, .26), E("pop", TEND + .25, .26)],
           style="lofi", seed=621,
           stills=[0.0, 1.0, 2.6, MAL + .3, SEG + .3, BRIT + .5, QUI, S[1] + .5, ARG1 + .4, Y1833 + 1.0, S[2] + .5, V1513 + .6, V1513 + 2.0, TRES + .6, S[3] + .5, DISP + .3, ONU + .6, NEG + 1.0, S[4] + .5, PARG + .6, APOYO + .4, PETRO + .6, S[5] + .5, ALIA + .5, RECUP + .7, S[6] + .5, LEO + .4, SEGU + .5, SEGU + 1.3, MAN, TEND + .2, TEND + .9])
