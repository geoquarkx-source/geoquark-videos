"""Reel 19/12/2026 — Esequibo, PARTE 1: el sobre secreto. Ver shotlist.md."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text
from script import SPOKEN, DISPLAY, NUMS, HL
from params import build
OUT = HERE; W, H = rk.W, rk.H
INK = (.11, .16, .42); CREAM = (1, .965, .88); RED = (.89, .20, .15); KRAFT = (.93, .77, .52); MUST = (.98, .74, .16); MINT = (.62, .92, .83); WHITE = (1, 1, 1); DK = (.03, .10, .14); GREEN = (.10, .62, .37)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl, P, X = build(durs); S, D, TOTAL = tl.starts, tl.durs, tl.total
globals().update(X)
NS = len(S)
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, maxc=24, nums=NUMS, minc=3), HL, y=1580, size=56, box=MUST)
def warp_caps(anch):
    for i, lst in anch.items():
        it = [k for k, x in enumerate(caps.items) if x[4] == i]; xs, ys = [S[i]], [S[i]]
        for wd, sec in lst:
            q = next(wt for k in it for wd_, wt in zip(caps.items[k][2], caps.items[k][3]) if wd_ == wd and wt > xs[-1]); xs.append(q); ys.append(S[i] + sec)
        xs.append(S[i] + D[i]); ys.append(S[i] + D[i]); m = lambda v: float(np.interp(v, xs, ys))
        for k in it: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (m(a), m(b), ws, [m(v) for v in wt], li)
warp_caps({0: [("¡Y", 2.86)], 1: [("La", 1.28), ("¡Y", 5.6)], 2: [("Cinco", 2.28), ("¡Ningún", 6.06)], 3: [("¿El", 2.72)], 4: [("Y", 3.42), ("publicar", 4.72)], 5: [("creo", 1.02), ("Para", 3.6), ("Para", 5.5), ("Venezuela", 7.22)], 6: [("Frente", .92)], 7: [("Te", 1.26), ("Y", 2.28)]})
for k in range(len(caps.items) - 1):
    if caps.items[k + 1][4] != caps.items[k][4]: a, b, ws, wt, li = caps.items[k]; caps.items[k] = (a, min(b, caps.items[k + 1][0] - .36), ws, wt, li)
gq.enable_fx(tl, W, H, caps, seed=301, flash=0.0)
class _Stub:
    def frame_bgra(self, t): a = np.zeros((H, W, 4), np.uint8); a[..., :3] = (150, 160, 30); a[..., 3] = 255; return a
    def anchor(self, t, n): return (540, 900, True)
SC = _Stub() if os.environ.get("NO3D") else gq3d.SceneClip("esequibo", TOTAL + 0.1, W, H, P)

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
def stripes(ctx, x0, y0, x1, y1, off=0, w=46):
    """franjas de correo aéreo dentro del recorte actual"""
    ctx.set_source_rgba(*CREAM, 1); ctx.paint(); h = y1 - y0; x = x0 - h - w * 4 + (off % (w * 4)); i = 0
    while x < x1 + h:
        if i % 2 == 0: poly(ctx, [(x, y1), (x + w, y1), (x + w + h * .6, y0), (x + h * .6, y0)]); ctx.set_source_rgba(*(RED if i % 4 == 0 else INK), 1); ctx.fill()
        x += w; i += 1
def slab(ctx, t, a, l1, l2, s1=84, s2=116, c1=INK, c2=RED, b=None, h=322, still=False, side=1):
    """cartel = sobre de correo aéreo que cae girando y rebota; las franjas del borde avanzan"""
    u = t - a
    if u <= 0 or (b is not None and t >= b): return
    k = 1 if still else 1 - math.exp(-u * 8) * math.cos(u * 12); y = 205; x, w = 40, 1000
    ctx.save(); ctx.translate(540, y + h / 2 - (1 - k) * 620); ctx.rotate(side * (1 - k) * .28 + .006 * math.sin(t * 2.2)); ctx.translate(-540, -y - h / 2)
    gq.rrect(ctx, x + 6, y + 18, w, h, 26); ctx.set_source_rgba(0, .05, .08, .40); ctx.fill()
    ctx.save(); gq.rrect(ctx, x, y, w, h, 26); ctx.clip(); stripes(ctx, x, y, x + w, y + h, t * 40); ctx.restore()
    gq.rrect(ctx, x + 24, y + 24, w - 48, h - 48, 14); ctx.set_source_rgba(*CREAM, 1); ctx.fill_preserve(); ctx.save(); ctx.clip()
    ctx.set_source_rgba(*KRAFT, .55); ctx.set_line_width(5); ctx.move_to(x + 24, y + 24); ctx.line_to(540, y + h * .55); ctx.line_to(x + w - 24, y + 24); ctx.stroke(); ctx.restore()
    if l2 is None: st(ctx, l1, 540, y + h / 2 + s1 * .36 + 10, s1, c1, maxw=890)
    else: st(ctx, l1, 540, y + 130, s1 * .86, c1, maxw=870); st(ctx, l2, 540, y + 256, s2 * .98, c2, maxw=900)
    ctx.restore()
def part(ctx, t):
    """PARTE 1 fija arriba: matasellos"""
    ctx.save(); ctx.translate(540, 172); ctx.rotate(-.02); ctx.select_font_face(gq.FONT); gq.rrect(ctx, -178, -44, 356, 88, 44); ctx.set_source_rgba(*INK, 1); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 1); ctx.set_line_width(7); ctx.stroke()
    st(ctx, "PARTE 1", 0, 21, 58, MUST); ctx.restore()
def tag(ctx, s, x, y, size, fill, fg=INK):
    """etiqueta = estampilla con borde dentado"""
    ctx.select_font_face(gq.FONT); ctx.set_font_size(size); tw = min(960, ctx.text_extents(s)[4] + size * 1.1); h = size * 1.6
    x = min(max(x, tw / 2 + 40), W - 40 - tw / 2); x0, y0 = x - tw / 2, y - h / 2; r = 11
    def shape(dx, dy):
        ctx.new_path(); ctx.rectangle(x0 - 14 + dx, y0 - 14 + dy, tw + 28, h + 28)
        nx, ny = max(3, round((tw + 28) / 34)), max(2, round((h + 28) / 34))
        for i in range(nx + 1):
            for yy in (y0 - 14, y0 + h + 14): cx = x0 - 14 + (tw + 28) * i / nx; ctx.new_sub_path(); ctx.arc_negative(cx + dx, yy + dy, r, 6.2832, 0)
        for j in range(1, ny):
            for xx in (x0 - 14, x0 + tw + 14): cy = y0 - 14 + (h + 28) * j / ny; ctx.new_sub_path(); ctx.arc_negative(xx + dx, cy + dy, r, 6.2832, 0)
    shape(5, 12); ctx.set_source_rgba(0, .05, .08, .4); ctx.fill(); shape(0, 0); ctx.set_source_rgba(*CREAM, 1); ctx.fill()
    ctx.rectangle(x0, y0, tw, h); ctx.set_source_rgba(*fill, 1); ctx.fill(); st(ctx, s, x, y + size * 0.36, size, fg, maxw=tw - size * .5)
def poptag(ctx, t, a, s, x, y, size, fill, fg=INK, b=1e9):
    if a < t < b: scaled(ctx, x, y, bounce(t, a), lambda: tag(ctx, s, x, y, size, fill, fg))
def src(ctx, s, k):
    if k <= 0: return
    ctx.select_font_face(gq.FONT2); ctx.set_font_size(27); tw = min(1000, ctx.text_extents(s)[4]) + 40
    gq.rrect(ctx, 540 - tw / 2, 1418, tw, 44, 22); ctx.set_source_rgba(*DK, 0.84 * k); ctx.fill(); st(ctx, s, 540, 1449, 27, CREAM, k, font=gq.FONT2, maxw=1000)
# ---- transición SOBRE: cuatro solapas que se cierran, sello de lacre, y se abren
def flaps(ctx, t, tc):
    u = (t - tc) / .30
    if not -1 < u < 1: return
    k = ease(min(1, (1 - abs(u)) / .80)); cx, cy = W / 2, H / 2
    for pts, ap, c in (([(0, 0), (0, H)], (cx * k, cy), .90), ([(W, 0), (W, H)], (W - cx * k, cy), .86), ([(0, H), (W, H)], (cx, H - cy * k), .96), ([(0, 0), (W, 0)], (cx, cy * k), 1.04)):
        if k < .999 and k > 0: pass
        poly(ctx, [pts[0], pts[1], ap]); ctx.set_source_rgba(*(min(1, v * c) for v in KRAFT), 1); ctx.fill_preserve(); ctx.set_source_rgba(.55, .36, .18, 1); ctx.set_line_width(6); ctx.stroke()
    if k > .86:
        s = (k - .86) / .14; s = eout(s) * (1 + .1 * math.sin(s * 3.1))
        ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s); ctx.rotate(.2); ctx.set_source_rgba(*RED, 1)
        for i in range(9): ctx.new_path(); ctx.arc(math.cos(i * .698) * 128, math.sin(i * .698) * 128, 50, 0, 6.2832); ctx.fill()
        ctx.arc(0, 0, 150, 0, 6.2832); ctx.fill(); ctx.set_source_rgba(.66, .12, .10, 1); ctx.set_line_width(12); ctx.arc(0, 0, 108, 0, 6.2832); ctx.stroke(); st(ctx, "G", 0, 52, 146, (.66, .12, .10)); ctx.restore()
# ---- cortes dentro de la frase: banda de correo aéreo en diagonal
ADV = [SUY - .105, FAL - .055, MOT - .055, CRE + .785, PVE - .105]
def advance(t):
    for tc in ADV:
        u = (t - tc + .17) / .34
        if 0 < u < 1:
            a = SC.frame_bgra(min(t, tc - .04)); b = SC.frame_bgra(max(t, tc + .04)); sk = 420; x = -sk - 200 + ease(u) * (W + 2 * sk + 400)
            m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.array([(-3000, 0), (int(x + sk / 2), 0), (int(x - sk / 2), H), (-3000, H)], np.int32)], 255); out = np.where(m[..., None] > 0, b, a).astype(np.uint8); out = np.ascontiguousarray(out)
            sf = gq.surface(out); c = cairo.Context(sf)
            for j, (w0, col) in enumerate(((-150, RED), (-90, CREAM), (-30, INK), (30, CREAM), (90, RED))): poly(c, [(x + sk / 2 + w0, 0), (x + sk / 2 + w0 + 62, 0), (x - sk / 2 + w0 + 62, H), (x - sk / 2 + w0, H)]); c.set_source_rgba(*col, 1); c.fill()
            sf.flush(); return out
    return SC.frame_bgra(t)
def cnt(t, a, b, v0, v1, r=0): return gq.fmt(round(v0 + (v1 - v0) * ease(prog(t, a, b)), r))

# ------------------------------------------------ overlays
def over0(ctx, t):
    if t < REV - .05: slab(ctx, t, -1, "2/3 DE ESTE PAÍS", "¡EN DISPUTA!", 112, 142, still=True); poptag(ctx, t, .5, cnt(t, .5, 2.2, 0, 160000, -3) + " km²", 540, 1330, 84, MUST)
    else: slab(ctx, t, REV - .05, "TODO REVIVIÓ POR", "UN SOBRE SECRETO", 88, 112, side=-1)
    src(ctx, "≈160.000 km², unos dos tercios de Guyana (Infobae, nov. 2026) · Recreación 3D", popk(t, .3))
def over1(ctx, t):
    a = S[1]
    if t < URU - .05: slab(ctx, t, a + .02, "EL PAÍS: GUYANA", "LA ZONA: ESEQUIBO", 88, 104)
    elif t < SUY - .1: slab(ctx, t, URU - .05, "CASI UN", "URUGUAY ENTERO", 92, 118, side=-1)
    elif t < FAL - .05: slab(ctx, t, SUY - .1, "VENEZUELA DICE", "QUE ES SUYO", 88, 132)
    else: slab(ctx, t, FAL - .05, "EL FALLO PUEDE SALIR", "EN SEMANAS", 80, 138, side=-1); poptag(ctx, t, FAL + .5, "Corte Internacional de Justicia", 540, 1335, 54, MINT)
    for q, n, l, c, f, e in ((a + .35, "gy", "Guyana", GREEN, WHITE, URU - .1), (ZON + .45, "es", "Esequibo", RED, WHITE, URU - .1), (URU + .55, "uru", "Uruguay", MINT, INK, SUY - .12)):
        if q < t < e: x, y, v = SC.anchor(t, n); poptag(ctx, t, q, l, x + (40 if n == "gy" else 0), y + (90 if n == "es" else 60 if n == "gy" else 0), 46, c, f)
    src(ctx, "Guyana espera el fallo a comienzos de 2027; no hay fecha oficial (CNW, 13/12/2026)" if t > FAL else "Países a la misma escala · El río Esequibo está dibujado de forma aproximada", popk(t, a + .3))
def over2(ctx, t):
    a = S[2]
    if t < JUE - .05: slab(ctx, t, a + .02, "PARÍS,", "1899", 88, 170)
    elif t < NIN - .05:
        n = sum(t > q for q in P["seats"]); slab(ctx, t, JUE - .05, "¿QUIÉN DECIDE?", f"{n} JUEZ" if n == 1 else f"{n} JUECES", 88, 142, side=-1)
        for q, l, c, e in ((BRI, "2 británicos", INK, EST), (EST, "2 estadounidenses", RED, RUS), (RUS, "1 ruso", (.12, .30, .69), 1e9)): poptag(ctx, t, q + .1, l, 540, 1335, 68, c, WHITE, b=e)
    else: slab(ctx, t, NIN - .05, "VENEZOLANOS:", "¡NINGUNO!", 88, 150)
    src(ctx, "A Venezuela la representaban abogados estadounidenses · Personajes inventados" if t > NIN else "Tribunal Arbitral de París: 2 británicos, 2 estadounidenses y un presidente ruso", popk(t, a + .3))
def over3(ctx, t):
    a = S[3]
    if t < MOT - .05: slab(ctx, t, a + .02, "PARA LONDRES, CASI", "EL " + cnt(t, NOV - .7, NOV + .15, 0, 90) + " %", 84, 160)
    elif t < NOE - .05: slab(ctx, t, MOT - .05, "¿EL MOTIVO?", None, 128, c1=RED, side=-1)
    else: slab(ctx, t, NOE - .05, "¿EL MOTIVO?", "NO LO EXPLICARON", 88, 106)
    poptag(ctx, t, NOV + 1.0, "Venezuela: la boca del Orinoco", 540, 1335, 50, MUST, b=MOT - .1)
    src(ctx, "≈90 % del territorio en disputa (CRHoy, AJIL) · El laudo fue unánime y no dio razones", popk(t, a + .3))
def over4(ctx, t):
    a = S[4]
    if t < MUE - .05: slab(ctx, t, a + .02, "CASI", cnt(t, a, MUE - .2, 0, 50) + " AÑOS DESPUÉS", 92, 122)
    elif t < APA - .05: slab(ctx, t, MUE - .05, "MUERE UN ABOGADO", "DE VENEZUELA", 88, 122, side=-1)
    elif t < PUB - .05: slab(ctx, t, APA - .05, "Y APARECE", "SU SOBRE", 92, 146)
    else: slab(ctx, t, PUB - .05, "“PUBLICAR SOLO", "DESPUÉS DE MI MUERTE”", 92, 92, side=-1)
    poptag(ctx, t, MUE + .5, "Severo Mallet-Prevost", 540, 1335, 58, MINT, b=APA - .1); poptag(ctx, t, PUB + .9, "lo dejó escrito en 1944", 540, 1335, 54, MUST)
    src(ctx, "Murió en dic. de 1948; se publicó en julio de 1949 (Schoenrich, AJIL) · Frase resumida", popk(t, a + .3))
def over5(ctx, t):
    a = S[5]
    if t < CRE - .05: slab(ctx, t, a + .02, "¿QUÉ DECÍA", "ADENTRO?", 92, 140)
    elif t < PVE - .1: slab(ctx, t, CRE - .05, "“CREO QUE HUBO", "UN TRATO”", 88, 142, side=-1); poptag(ctx, t, CRE + 1.45, "Londres + Rusia", 540, 1335, 66, MUST)
    elif t < PGY - .05: slab(ctx, t, PVE - .1, "PARA VENEZUELA", "ANULA TODO", 88, 132, c2=(.80, .50, .02))
    elif t < ACE - .05: slab(ctx, t, PGY - .05, "PARA GUYANA", "NO PRUEBA NADA", 88, 116, c2=GREEN, side=-1)
    else: slab(ctx, t, ACE - .05, "ACEPTÓ ESA FRONTERA", cnt(t, ACE + .1, SES + .3, 0, 60) + " AÑOS", 92, 150, c2=GREEN)
    if t > PVE + .1:
        for n, l, c, f in (("pl", "Venezuela", MUST, INK), ("pr", "Guyana", GREEN, WHITE)): x, y, v = SC.anchor(t, n); poptag(ctx, t, PVE + .25, l, min(max(x, 170), 910), max(1150, y + 330), 46, c, f)
    src(ctx, "Era la creencia del autor: no mostró pruebas directas (AJIL, 1949 y 1950)" if t < PVE - .1 else "“Ni una pizca de evidencia” del trato, dijo la defensa de Guyana (La Haya, mayo 2026)" if t > PGY else "Venezuela: el laudo es nulo y vale el Acuerdo de Ginebra de 1966", popk(t, a + .3))
def over6(ctx, t):
    a = S[6]
    if t < PET - .05: slab(ctx, t, a + .02, "¿Y LO MÁS LOCO?", None, 106, c1=RED) if t < FRE - .05 else slab(ctx, t, FRE - .05, "FRENTE A", "ESA COSTA...", 92, 136, side=-1)
    else: slab(ctx, t, PET - .05, "¡PETRÓLEO!", None, 170, c1=INK); poptag(ctx, t, PET + .45, "hallazgo: 2015", 540, 1335, 66, MUST)
    src(ctx, "Hallazgos en el mar de Guyana desde 2015 (CRHoy) · Esquema, no a escala", popk(t, a + .3))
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
        for i in range(14): a_ = i * .449; r = 250 + 420 * eout((t - tap) / .6); q = 1 - prog(t, tap + .1, tap + .7); ctx.new_path(); ctx.arc(540 + math.cos(a_) * r * 1.1, cy + math.sin(a_) * r * .62, 15 * q + .1, 0, 6.2832); ctx.set_source_rgba(*(MUST if i % 2 else CREAM), q); ctx.fill()
    k = ease(prog(t, SEG + .35, tap)); hx, hy = 760 + 260 * (1 - k), cy + 70 + 420 * (1 - k)
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-.35); gq.rrect(ctx, -30, 0, 60, 190, 30); ctx.set_source_rgba(.72, .48, .28, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.set_line_width(7); ctx.stroke(); gq.rrect(ctx, -44, 130, 88, 130, 26); ctx.set_source_rgba(*INK, 1); ctx.fill_preserve(); ctx.set_source_rgba(*DK, 1); ctx.stroke(); gq.rrect(ctx, -17, 12, 34, 40, 15); ctx.set_source_rgba(.22, .13, .12, 1); ctx.fill(); ctx.restore()
    if t > MAN: scaled(ctx, 540, 1030, bounce(t, MAN), lambda: tag(ctx, "MAÑANA: PARTE 2", 540, 1030, 84, MUST))
def over7(ctx, t):
    a = S[7]
    if t < SEG - .05: slab(ctx, t, a + .02, "¿DE QUIÉN ES", "EL ESEQUIBO?", 92, 128)
    else: slab(ctx, t, SEG - .05, "SEGUÍ A", "GEOQUARK", 92, 146, side=-1)
    poptag(ctx, t, TE, "TE LEO EN LOS COMENTARIOS", 540, 1335, 52, MINT); follow(ctx, t)

TEND = S[7] + D[7] + .05
BOOMS = [(URU + .30, 12), (NIN + .33, 14), (PET + .08, 14), (APA + .1, 8)]
FS = [over0, over1, over2, over3, over4, over5, over6, over7]
def frame(t):
    arr = advance(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    i = max(j for j in range(NS) if j == 0 or t >= S[j])
    g = cairo.LinearGradient(0, 1440, 0, H); g.add_color_stop_rgba(0, *DK, 0); g.add_color_stop_rgba(0.35, *DK, 0.50); g.add_color_stop_rgba(1, *DK, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1440, W, H - 1440); ctx.fill(); FS[i](ctx, t); part(ctx, t)
    for j in range(1, NS): flaps(ctx, t, S[j] - .04)
    sf.flush()
    for tb, amp in BOOMS:
        e = t - tb
        if 0 < e < 0.7: a = amp * math.exp(-e * 5.5); arr = np.ascontiguousarray(np.roll(np.roll(arr, int(a * math.sin(e * 75)), 1), int(a * math.cos(e * 60)), 0))
    arr = np.ascontiguousarray(arr); sf = gq.surface(arr); ctx = cairo.Context(sf)
    gq.end_card(ctx, t, TEND, W, H, cy=900)
    if t > TEND + .25: scaled(ctx, 540, 1330, bounce(t, TEND + .25), lambda: tag(ctx, "MAÑANA: PARTE 2", 540, 1330, 88, MUST))
    if t < TEND: caps.draw(ctx, t, W)
    if t > 1: rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr

if __name__ == "__main__":
    E = lambda k, t, v=.24: (k, t, v)
    cut = [x for j in range(1, NS) for x in (E(("swish", "slide", "whoosh", "sweep_down")[j % 4], S[j] - .30, .24), E("thump", S[j] - .05, .34))] + [E(("swish", "slide", "tape", "whoosh", "swish")[i], q - .15, .24) for i, q in enumerate(ADV)]
    rk.run(frame, tl, OUT, "esequibo", "Esequibo parte 1",
           cut + [E("impact", .04, .28)] + [E("tick", .55 + i * .14, .16) for i in range(12)] + [E("sparkle", REV + .2), E("slide", REV + .45, .2), E("pop", S[1] + .35), E("click", ZON + .45), E("boom", URU + .30, .42), E("pop", URU + .55), E("thump", SUY + .05, .3), E("slide", SUY + .5, .14), E("chime", FAL + .25)]
           + [E("tick", FAL + .6 + i * .25, .2) for i in range(5)] + [E("gong", S[2] + .15, .26)] + [E("pop" if i % 2 else "thump", q + .06, .3) for i, q in enumerate(P["seats"])]
           + [E("impact", NIN + .32, .4), E("swish", NOV - .25, .22)] + [E("pop" if i % 2 else "click", P["split"] + .25 + i * .09, .2) for i in range(9)] + [E("ding", P["vf"], .2), E("glitch", NOE + .05, .22)]
           + [E("tick", S[4] + .15 + i * .12, .2) for i in range(12)] + [E("gong", MUE, .22), E("pop", MUE + .5, .2), E("click", APA - .7, .24), E("click", APA - .4, .24), E("impact", APA + .06, .32), E("sparkle", APA + .3, .24), E("whoosh", PUB - .35, .2), E("pop", PUB + .9)]
           + [E("tape", S[5] + .15, .2), E("swish", CRE - .05, .2), E("thump", P["meet"] + .5, .36), E("ding", P["meet"] + .62, .2), E("slide", P["left"], .26), E("pop", PVE + .25, .2), E("slide", P["right"], .26), E("thump", P["right"] + .5, .24)] + [E("tick", ACE + .15 + i * .14, .18) for i in range(11)]
           + [E("riser_short", FRE, .2), E("boom", PET + .08, .5), E("blip", PET + .45, .2)] + [E("thump" if i % 2 else "pop", P["gush"] + .85 + i * .13, .16) for i in range(6)]
           + [E("blip", S[7] + .2), E("pop", TE, .24), E("swish", SEG, .22), E("click", SEG + 1.15, .4), E("sparkle", SEG + 1.22, .34), E("thump", MAN, .3), E("chime", TEND + .25, .26)],
           style="synthwave", seed=301,
           stills=[0.0, 1.4, REV + .1, S[1] - .5, S[1] - .05, ZON + .7, URU + 1.1, SUY - .1, SUY + .7, FAL + .9, S[2] + .6, EST + .6, RUS + .5, NIN + .6, NOV + .7, MOT - .15, NOE + .4, S[4] + .8, MUE + .8, APA + .5, PUB + 1.2, S[5] + .6, CRE + .4, CRE + 1.7, PVE + .6, PGY + 1, SES + .5, S[6] + .5, FRE + .6, PET + .8, S[7] + .7, TE + .5, SEG + .7, MAN + .5, TEND + .8])
