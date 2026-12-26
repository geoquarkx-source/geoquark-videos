"""Reel 26/12/2026 — Campo de Hielo Sur, PARTE 3: Chile mandó la nota de protesta por la patrulla de Gendarmería (11–14/12). Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
# paleta "correo y glaciar": papel kraft, lacre rojo, azul glaciar, nieve, tinta azul marino, verde musgo
KR = (.89, .70, .48); KR2 = (.79, .56, .32); WAX = (.77, .08, .18); GLA = (.25, .62, .95); SNOW = (.98, .98, 1); INK = (.10, .12, .22)
MOSS = (.33, .42, .23); GOLD = (1, .82, .25); WHITE = (1, 1, 1); DK = (.06, .07, .14); COP = KR2; AQU = GLA; CRED = WAX; VIO2 = MOSS; LED = (.55, .85, .4)
durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=22, nums=NUMS, minc=3), HL, y=1580, size=56, box=GLA)
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=581, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (200, 160, 120); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("hielo3", TOTAL + 0.1, W, H, P)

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
def seal(ctx, cx, cy, r, rot=0):
    """lacre rojo con estrella"""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    for i in range(14):
        a = i / 14 * 6.283; ctx.arc(math.cos(a) * r * .92, math.sin(a) * r * .92, r * .22, 0, 6.3); ctx.close_path()
    ctx.set_source_rgba(*WAX, 1); ctx.fill(); ctx.arc(0, 0, r, 0, 6.3); ctx.fill(); ctx.arc(0, 0, r * .74, 0, 6.3); ctx.set_source_rgba(.6, .04, .13, 1); ctx.fill()
    ctx.move_to(0, -r * .55)
    for i in range(1, 10): a = -math.pi / 2 + i * math.pi / 5; q = r * (.55 if i % 2 == 0 else .22); ctx.line_to(math.cos(a) * q, math.sin(a) * q)
    ctx.close_path(); ctx.set_source_rgba(*SNOW, 1); ctx.fill(); ctx.restore()
def slab(ctx, t, a, l1, l2, s1=62, s2=118, b=None, still=False, c2=WAX):
    """cartel = SOBRE: papel kraft con la solapa dibujada en V, lacre rojo a la izquierda y estampilla; cae desde arriba con rebote"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    x, y, w, h = 50, 232, 980, 280
    k = 1 if still else eout(min(1, u / .28)); dy = (1 - k) * -620 + (0 if still else 20 * math.exp(-max(0, u - .28) * 9) * math.sin(max(0, u - .28) * 28))
    rot = 0 if still else .05 * math.exp(-u * 5) * math.sin(u * 17)
    ctx.save(); ctx.translate(540, y + h / 2 + dy); ctx.rotate(rot); ctx.translate(-540, -(y + h / 2))
    gq.rrect(ctx, x + 12, y + 16, w, h, 14); ctx.set_source_rgba(0, 0, 0, .42); ctx.fill()
    gq.rrect(ctx, x, y, w, h, 14); ctx.set_source_rgba(*KR, 1); ctx.fill()
    ctx.move_to(x + 8, y + 8); ctx.line_to(x + w / 2, y + h * .55); ctx.line_to(x + w - 8, y + 8); ctx.set_source_rgba(*KR2, .9); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(x + 8, y + h - 8); ctx.line_to(x + w * .3, y + h * .62); ctx.move_to(x + w - 8, y + h - 8); ctx.line_to(x + w * .7, y + h * .62); ctx.set_source_rgba(*KR2, .55); ctx.set_line_width(4); ctx.stroke()
    gq.rrect(ctx, x + 150, y + 34, w - 190, h - 68, 12); ctx.set_source_rgba(1, .98, .93, .93); ctx.fill()
    seal(ctx, x + 86, y + h / 2 + 6, 56, .2 * math.sin(t * 2))
    for i in range(6): ctx.rectangle(x + w - 96 + (i % 2) * 0, y - 14 + i * 0, 0, 0)
    gq.rrect(ctx, x + w - 92, y - 22, 74, 88, 6); ctx.set_source_rgba(*SNOW, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(x + w - 84, y - 14, 58, 36); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill(); ctx.rectangle(x + w - 84, y + 22, 58, 36); ctx.set_source_rgba(.84, .17, .12, 1); ctx.fill(); ctx.rectangle(x + w - 84, y - 14, 22, 36); ctx.set_source_rgba(0, .22, .65, 1); ctx.fill()
    st(ctx, l1, 600, y + 104 + s1 * .36 * .95, s1 * .95, INK, maxw=740)
    st(ctx, l2, 605, y + 204 + s2 * .36 * .9, s2 * .9, c2, maxw=740)
    ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = ESTAMPILLA: rectángulo con borde dentado"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); h = size * 1.6; tw = min(960, ctx.text_extents(s)[4] + size * 1.4); x = min(max(x, tw / 2 + 34), W - 34 - tw / 2); x0, y0 = x - tw / 2, y - h / 2
    ctx.rectangle(x0 + 6, y0 + 8, tw, h); ctx.set_source_rgba(0, 0, 0, .38); ctx.fill()
    ctx.rectangle(x0, y0, tw, h); ctx.set_source_rgba(*fill, 1); ctx.fill()
    r = 7; n = int(tw / 22)
    for i in range(n + 1):
        for yy in (y0, y0 + h): ctx.arc(x0 + i * tw / n, yy, r, 0, 6.3); ctx.close_path()
    m = int(h / 22)
    for j in range(m + 1):
        for xx in (x0, x0 + tw): ctx.arc(xx, y0 + j * h / m, r, 0, 6.3); ctx.close_path()
    ctx.set_source_rgba(*DK, 1); ctx.fill()
    ctx.rectangle(x0 + 9, y0 + 9, tw - 18, h - 18); ctx.set_source_rgba(*INK, .9); ctx.set_line_width(3); ctx.stroke()
    st(ctx, s, x, y + size * 0.38, size, fg, maxw=tw - size * 1.0)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*INK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, SNOW, k, font=gq.FONT2, maxw=1000)
def serie(ctx, t):
    if t < 3.3 or t > TEND: return
    k = eout(prog(t, 3.3, 3.7)); ctx.save(); ctx.translate(0, (1 - k) * -90)
    s = "CAMPO DE HIELO SUR · PARTE 3"; ctx.select_font_face(gq.FONT); ctx.set_font_size(36); tw = ctx.text_extents(s)[4] + 50
    gq.rrect(ctx, 540 - tw / 2, 132, tw, 56, 28); ctx.set_source_rgba(*GLA, .97); ctx.fill_preserve(); ctx.set_source_rgba(*SNOW, 1); ctx.set_line_width(4); ctx.stroke()
    st(ctx, s, 540, 173, 36, INK); ctx.restore()
# ---- transición MATASELLOS: franja de papel con ondas de matasellos que barre en diagonal + sello redondo
def postT(ctx, t, tc, n):
    u = (t - tc) / .36
    if not -1 < u < 1: return
    c = eout(u + 1) if u < 0 else 1 - ease(u); d = 1 if n % 2 == 0 else -1
    ctx.save(); ctx.translate(540, 960); ctx.rotate(-.35 * d); hw = 1500 * c
    ctx.rectangle(-hw, -1300, 2 * hw, 2600); ctx.set_source_rgba(*(KR if n % 2 else (.97, .94, .86)), 1); ctx.fill()
    if c > .5:
        for j in range(-9, 10):
            ctx.move_to(-1400, j * 120)
            for xx in range(-1400, 1401, 40): ctx.line_to(xx, j * 120 + 18 * math.sin(xx / 60 + t * 6))
            ctx.set_source_rgba(*INK, .22); ctx.set_line_width(8); ctx.stroke()
        ctx.arc(0, 0, 210, 0, 6.3); ctx.set_source_rgba(*WAX, .85); ctx.set_line_width(16); ctx.stroke(); ctx.arc(0, 0, 160, 0, 6.3); ctx.set_line_width(6); ctx.stroke()
        st(ctx, "CORREO", 0, -30, 70, WAX); st(ctx, ("26 DIC 2026", "SANTIAGO", "BUENOS AIRES")[n % 3], 0, 60, 46, WAX)
    ctx.restore()
# ---- corte dentro de la frase: SOBRECITOS que salen volando del centro
ADV = [CAMI - .2, CHI - .2, FRO - .2, RED - .2, ESP - .2, M98 - .2, PATR - .2, RESC - .2, NOR - .2, SEN - .2, ENE - .2]
def mini(ctx, x, y, s, rot, al):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.rectangle(-s, -s * .65, 2 * s, 1.3 * s); ctx.set_source_rgba(*KR, al); ctx.fill_preserve(); ctx.set_source_rgba(*INK, al); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-s, -s * .65); ctx.line_to(0, s * .1); ctx.line_to(s, -s * .65); ctx.stroke(); ctx.arc(0, s * .05, s * .22, 0, 6.3); ctx.set_source_rgba(*WAX, al); ctx.fill(); ctx.restore()
def pulse(ctx, t):
    for tc in ADV:
        u = (t - tc) / .55
        if not 0 < u < 1: continue
        for k in range(9):
            a = k * .698 + tc; r = 140 + 720 * eout(u); mini(ctx, 540 + math.cos(a) * r, 960 + math.sin(a) * r * 1.3, 26 + 8 * (k % 3), a + u * 3, (1 - u) * .9)
def at(n, t): x, y, v = SC.anchor(t, n); return x, y
def cy_(y): return min(max(y, 640), 1330)
TEND = S[6] + D[6] + .05

def over0(ctx, t):
    slab(ctx, t, -1, "CHILE LE MANDÓ A ARGENTINA", "NOTA DE PROTESTA", 54, 104, still=True)
    poptag(ctx, t, .35, "CHILE VS. ARGENTINA", 540, 590, 40, GLA, b=3.3)
    poptag(ctx, t, CAMI, "¿POR UNA CAMINATA?", 540, 1300, 48, GOLD, b=DIAS + .1)
    poptag(ctx, t, DIAS, "11–14 DE DICIEMBRE: 4 DÍAS", 540, 1300, 44, GOLD)
    if t > CHI + .1: x, y = at("puA", t); poptag(ctx, t, CHI + .1, "CHILE", x, cy_(y - 150), 40, SNOW)
    if t > CHI + .3: x, y = at("hoA", t); poptag(ctx, t, CHI + .3, "GENDARMERÍA", x + 40, cy_(y - 150), 38, MOSS, SNOW)
    src(ctx, "Cancillería de Chile vía Radio Bío Bío · Infobae 24/12/2026", popk(t, .9))
def over1(ctx, t):
    a = S[1]
    if t < FRO - .2: slab(ctx, t, a + .02, "PARTE 3 · LO QUE PASÓ:", "PATRULLA A PIE", 56, 112, c2=MOSS)
    else: slab(ctx, t, FRO - .2, "EN LA FRONTERA QUE", "NUNCA SE DIBUJÓ", 56, 112)
    if t > GEN + .3: x, y = at("pc", t); poptag(ctx, t, GEN + .3, "CIRCO DE LOS ALTARES (APROX.)", 540, cy_(y - 110), 36, SNOW)
    if t > a + .5 and t < GEN + .2: x, y = at("mcl", t); poptag(ctx, t, a + .5, "CHILE", x - 60, cy_(y), 38, SNOW); x, y = at("mar", t); poptag(ctx, t, a + .7, "ARGENTINA", x + 60, cy_(y), 38, GLA)
    if t > NUN: x, y = at("rc", t); poptag(ctx, t, NUN, "ZONA SIN DEMARCAR DESDE 1998", 540, cy_(y + 260), 36, GOLD)
    poptag(ctx, t, RED - .1, "Y LO SUBIERON A REDES", 540, 650, 42, (1, .35, .55), SNOW)
    src(ctx, "Gendarmería Argentina (redes) · Emol 21/12/2026 · Ley 25.110", popk(t, a + .4))
def over2(ctx, t):
    a = S[2]
    if t < ESP - .25: slab(ctx, t, a + .02, "CHILE: TENÍAN QUE", "AVISAR ANTES", 62, 120)
    else: slab(ctx, t, ESP - .25, "POR EL «ESPÍRITU» DEL", "ACUERDO DE 1998", 54, 112, c2=GLA)
    if t > ESP + .3: x, y = at("gh", t); poptag(ctx, t, ESP + .3, "EL ESPÍRITU DEL ACUERDO", 540, 1310, 40, SNOW)
    if a + .5 < t < ESP: x, y = at("bk", t); poptag(ctx, t, a + .5, "ACUERDO MENEM–FREI (1998)", 540, cy_(y + 120), 38, GOLD)
    src(ctx, "Nota diplomática de Chile (texto no publicado) · elDiarioAR 26/12/2026", popk(t, a + .4))
def over3(ctx, t):
    a = S[3]
    if t < NOH - .25: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", "EL ACUERDO…", 62, 120, c2=WAX)
    elif t < NID - .1: slab(ctx, t, NOH - .25, "EL ACUERDO", "NO HABLA DE PATRULLAS", 62, 96)
    else: slab(ctx, t, NID - .1, "NI DICE QUE", "HAY QUE AVISAR", 62, 120)
    src(ctx, "Acuerdo del 16/12/1998 (Ley 25.110) · elDiarioAR 26/12/2026", popk(t, a + .4))
def over4(ctx, t):
    a = S[4]
    if t < YARG - .25: slab(ctx, t, a + .02, "GENDARMERÍA:", "PATRULLAMOS SIEMPRE", 62, 104, c2=MOSS)
    else: slab(ctx, t, YARG - .25, "ARGENTINA, HASTA HOY:", "SIN RESPUESTA", 58, 120)
    if SIEM < t < YARG - .3: x, y = at("rs", t); poptag(ctx, t, SIEM, "CONTROL Y RESCATE", x, cy_(y + 160), 42, (1, .45, .15), SNOW)
    if t > NOR: x, y = at("mb", t); poptag(ctx, t, NOR, "LA NOTA ESPERA RESPUESTA", 540, 1320, 40, SNOW)
    if t > HOY: poptag(ctx, t, HOY, "EN PÚBLICO, AL 26/12", 540, 650, 38, GOLD)
    src(ctx, "Gendarmería vía Emol 21/12 · Canciller Quirno, sin respuesta pública (elDiarioAR 26/12)", popk(t, a + .4))
def over5(ctx, t):
    a = S[5]
    if t < SEN - .25: slab(ctx, t, a + .02, "ES EL SEGUNDO", "RECLAMO DE CHILE", 62, 112)
    elif t < ENE - .25: slab(ctx, t, SEN - .25, "SENADO DE CHILE:", "SESIÓN SECRETA", 60, 116, c2=INK)
    else: slab(ctx, t, ENE - .25, "LO TRATA EL", "4 DE ENERO", 62, 130, c2=GLA)
    if SEG2 + .6 < t < SEN - .2: poptag(ctx, t, SEG2 + .6, "N.º 1: EJERCICIOS CON TROPAS DE ITALIA (2025)", 540, 1320, 34, SNOW); poptag(ctx, t, ZON, "N.º 2: LA PATRULLA DE GENDARMERÍA", 540, 650, 36, GOLD)
    src(ctx, "Cancillería de Chile (9/12) · Senado, sesión secreta del 4/1/2027 (elDiarioAR)", popk(t, a + .4))
def follow(ctx, t):
    u = t - SEGU
    if u <= 0 or t > TEND: return
    tap = SEGU + .95; on = t > tap; cy = 820; s = bounce(t, SEGU) * (1 - .10 * math.exp(-((t - tap) / .07) ** 2)) * (1 + .025 * math.sin(t * 8))
    def b():
        gq.rrect(ctx, 130, cy - 98, 820, 210, 60); ctx.set_source_rgba(0, .0, .05, .45); ctx.fill(); gq.rrect(ctx, 130, cy - 110, 820, 206, 60); ctx.set_source_rgba(*(AQU if on else COP), 1); ctx.fill_preserve(); ctx.set_source_rgba(*SNOW, 1); ctx.set_line_width(12); ctx.stroke()
        st(ctx, "¡SIGUIENDO!" if on else "SEGUIR", 540, cy + 36, 126, INK, maxw=720)
    scaled(ctx, 540, cy, s, b)
    if on:
        for i in range(12):
            a_ = i * .524; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7)
            if q > 0: mini(ctx, 540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 30 * q + 1, a_ + t * 4, q)
    k = ease(prog(t, SEGU + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(*SNOW, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*VIO2, 1); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.95, .75, .66, 1); ctx.fill(); ctx.restore()
    if t > RESP: scaled(ctx, 540, 1110, bounce(t, RESP), lambda: tag(ctx, "SI ARGENTINA RESPONDE, TE LO CUENTO", 540, 1110, 42, GOLD))
def over6(ctx, t):
    a = S[6]
    if t < SEGU - .05: slab(ctx, t, a + .02, "¿CHILE EXAGERA O", "¿HABÍA QUE AVISAR?", 56, 104, c2=WAX)
    else: slab(ctx, t, SEGU - .05, "SEGUÍ A", "GEOQUARK", 66, 150, b=TEND, c2=GLA)
    if t < SEGU:
        poptag(ctx, t, EXA - .1, "CHILE EXAGERA", 250, 1180, 40, (.84, .17, .12), SNOW)
        poptag(ctx, t, AVI3 - .2, "HABÍA QUE AVISAR", 830, 1180, 40, GLA)
    poptag(ctx, t, LEO, "TE LEO EN LOS COMENTARIOS", 540, 1345, 52, GOLD, b=SEGU - .05); follow(ctx, t)

BOOMS = [(a_ + .05, 8) for a_ in (P["land"], NOR)]
FS = [over0, over1, over2, over3, over4, over5, over6]
def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); pulse(ctx, t); FS[i](ctx, t); serie(ctx, t)
    for j in range(1, NS): postT(ctx, t, S[j] - .04, j - 1)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "SI RESPONDE, TE LO CUENTO", 540, 1330, 44, GOLD))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("tape", "swish", "slide", "tape", "swish", "slide")[j - 1], S[j] - .36, .24), E("thump", S[j] - .02, .2))]
    rk.run(frame, tl, OUT, "hielo3", "Campo de Hielo Sur parte 3",
           cut + [E("swish", .1, .2), E("thump", P["land"], .34), E("pop", CAMI, .22), E("tick", DIAS, .2), E("tape", CHI - .1, .22), E("pop", CHI + .1, .2)]
           + [E("blip", GEN, .2), E("pop", GEN + .3, .2), E("sweep_down", FRO, .2), E("sparkle", RED - .1, .22)]
           + [E("chime", ESP - .1, .24), E("pop", ESP + .55, .2)]
           + [E("glitch", LOCO, .2), E("click", NOH - .2, .2), E("thump", PATR, .26), E("sweep_down", AVI2 - .3, .2)]
           + [E("slide", SIEM, .2), E("click", YARG, .22), E("impact", NOR + .02, .28)] + [E("tick", HOY + k * .25, .14) for k in range(8)]
           + [E("thump", SEG2, .24), E("thump", SEG2 + .45, .24), E("riser_short", SEN - .3, .2), E("click", SECR, .2), E("thump", ENE - .1, .26)]
           + [E("pop", EXA - .1, .22), E("pop", AVI3 - .2, .22), E("pop", LEO, .24), E("slide", SEGU, .22), E("click", SEGU + .95, .4), E("sparkle", SEGU + 1.02, .3), E("pop", TEND + .25, .26)],
           style="cinematic", seed=581,
           stills=[0.0, 1.0, 2.0, CHI + .6, ARG + .3, S[1] + .5, GEN + .6, NUN + .4, RED + .3, S[2] + .5, ESP + .7, M98, S[3] + .4, PATR + .4, AVI2 + .3, S[4] + .5, RESC, YARG + .4, HOY + .6, S[5] + .5, ZON + .3, SEN + .5, ENE + .4, S[6] + .5, AVI3, LEO + .4, SEGU + .5, SEGU + 1.3, TEND + .2, TEND + .9])
