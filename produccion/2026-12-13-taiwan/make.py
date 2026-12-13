import sys, math, os
sys.path.insert(0, "/home/claude/gqlib")
import numpy as np, cairocffi as cairo
import gq, reelkit as rk
from gq import ease, eout, prog, text, chip, glow, YELLOW, CYAN, WHITE

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = rk.W, rk.H; CX, CY = 540, 930
RED = (1, 0.32, 0.28); GREEN = (0.35, 0.95, 0.6); VIOLET = (0.7, 0.55, 1.0)
SPOKEN = [
    "Una isla más chica que Jujuy fabrica más del noventa por ciento de los chips más avanzados del mundo. ¿Qué pasaría si dejara de hacerlo?",
    "Esa isla es Taiwán, y la empresa clave se llama TSMC: se queda con casi tres de cada cuatro dólares que se pagan en el mundo por fabricar chips para otros.",
    "Apple, Nvidia, AMD: diseñan sus chips, pero los fabrica TSMC. Tu celular, las placas de video y los servidores de inteligencia artificial dependen de esa isla.",
    "Si Taiwán dejara de producir, por un bloqueo o una guerra, faltarían chips para autos, celulares, computadoras... y hasta para armas.",
    "Por eso Estados Unidos, Japón y Europa están construyendo fábricas nuevas. Pero las más avanzadas siguen en la isla.",
    "Y China, que considera a Taiwán parte de su territorio, está a menos de doscientos kilómetros, del otro lado del estrecho.",
    "Por eso hay quien dice que el chip más importante del mundo... es Taiwán. ¿Vos qué pensás?",
    "Seguí a GeoCuark, para entender lo que pasa en el mundo.",
]
DISPLAY = [
    "Una isla más chica que Jujuy fabrica más del 90% de los chips más avanzados del mundo. ¿Qué pasaría si dejara de hacerlo?",
    "Esa isla es Taiwán, y la empresa clave se llama TSMC: se queda con casi 3 de cada 4 dólares que se pagan en el mundo por fabricar chips para otros.",
    "Apple, Nvidia, AMD: diseñan sus chips, pero los fabrica TSMC. Tu celular, las placas de video y los servidores de inteligencia artificial dependen de esa isla.",
    "Si Taiwán dejara de producir, por un bloqueo o una guerra, faltarían chips para autos, celulares, computadoras... y hasta para armas.",
    "Por eso Estados Unidos, Japón y Europa están construyendo fábricas nuevas. Pero las más avanzadas siguen en la isla.",
    "Y China, que considera a Taiwán parte de su territorio, está a menos de 200 km, del otro lado del estrecho.",
    "Por eso hay quien dice que el chip más importante del mundo... es Taiwán. ¿Vos qué pensás?",
    "Seguí a GeoQuark, para entender lo que pasa en el mundo.",
]
NUMS = {"90%": "noventa por ciento", "3 de cada 4": "tres de cada cuatro", "200 km": "doscientos kilómetros"}
HL = {"Jujuy", "90%", "avanzados", "hacerlo?", "Taiwán,", "TSMC:", "3", "4", "TSMC.", "celular,", "inteligencia", "artificial", "bloqueo", "guerra,", "armas.", "nuevas.", "avanzadas", "China,", "200", "km,", "Taiwán.", "pensás?", "GeoQuark,"}

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.35, 0.35, 0.35, 0.35, 0.35, 0.4, 0.4])
S = tl.starts; TOTAL = tl.total
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1640, size=64)
gq.enable_fx(tl, W, H, caps, seed=23)
BG = gq.background(W, H, seed=63, nebula=(0.25, 0.12, 0.45))
G = gq.Globe(720, lat0=24, light=(-0.4, 0.5, 0.77), borders=0.5)
G.add_overlay(gq.country_mask(isos=["TWN"]), (0.3, 0.85, 1.0), 0)
G.add_overlay(gq.country_mask(isos=["CHN"]), (0.25, 0.3, 1.0), 0)
TWN = (121.0, 23.7); XIA = (118.1, 24.5)


def key(t, keys):
    for (t0, z0), (t1, z1) in zip(keys[:-1], keys[1:]):
        if t0 <= t < t1: return z0 + (z1 - z0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1]


def lonc_at(t): return key(t, [(0, 60), (2.8, 121), (TOTAL, 121)])
def zoom_at(t): return key(t, [(0, 0.5), (2.8, 3.2), (S[1], 3.2), (S[1] + 1.0, 2.2), (S[4] - 0.3, 2.2), (S[4] + 0.9, 0.95), (S[5] - 0.3, 0.95), (S[5] + 1.0, 3.6), (S[6] - 0.2, 3.6), (S[6] + 1.0, 2.0), (TOTAL, 2.0)])


def scr(ll, t):
    sc = zoom_at(t); dx, dy, z = G.project(*ll, lonc_at(t)); return CX + dx * sc, CY + dy * sc, z


def chip_icon(ctx, x, y, s, k, col=CYAN, t=0):
    ctx.save(); ctx.translate(x, y)
    for j in range(5):
        o = -s * 0.36 + j * s * 0.18
        for (a, b, c, d) in ((o, -s * 0.5, o, -s * 0.66), (o, s * 0.5, o, s * 0.66), (-s * 0.5, o, -s * 0.66, o), (s * 0.5, o, s * 0.66, o)):
            ctx.move_to(a, b); ctx.line_to(c, d)
    ctx.set_source_rgba(0.75, 0.78, 0.85, k); ctx.set_line_width(s * 0.05); ctx.stroke()
    gq.rrect(ctx, -s / 2, -s / 2, s, s, s * 0.08); ctx.set_source_rgba(0.08, 0.1, 0.16, k); ctx.fill_preserve(); ctx.set_source_rgba(*col, k); ctx.set_line_width(s * 0.03); ctx.stroke()
    gq.rrect(ctx, -s * 0.28, -s * 0.28, s * 0.56, s * 0.56, s * 0.05); ctx.set_source_rgba(*col, 0.25 * k + 0.15 * k * math.sin(t * 6)); ctx.fill()
    ctx.restore()


def frame(t):
    arr = BG.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
    sc, lonc = zoom_at(t), lonc_at(t)
    ov = [0.85 * ease(prog(t, 2.0, 2.8)), 0.55 * ease(prog(t, S[5] + 0.8, S[5] + 1.6)) * (1 - ease(prog(t, S[7] - 0.3, S[7])))]
    glow(ctx, CX, CY, 720 * sc * 0.95, 720 * sc * 1.3, (0.4, 0.4, 1.0), 0.3)
    gq.paint_globe(ctx, G, CX, CY, lonc, scale=sc, overlay_alphas=ov, cloud_drift=t * 0.0004)
    x, y, z = scr(TWN, t)
    # pulso sobre Taiwán
    if t < S[2] or S[5] <= t < S[7]:
        k = ease(prog(t, 2.2, 2.8))
        glow(ctx, x, y, 0, 110, (0.3, 0.9, 1), 0.5 * k)
        ctx.new_path(); ctx.set_source_rgba(0.5, 0.95, 1, k); ctx.set_line_width(4); ctx.arc(x, y, 70 + 10 * math.sin(t * 4), 0, 2 * math.pi); ctx.stroke()
    if t < S[1]:
        k = eout(prog(t, 2.6, 3.0)) * (1 - ease(prog(t, S[1] - 0.3, S[1])))
        v = 90 * ease(prog(t, 2.6, 4.4))
        text(ctx, f"+{int(v)}%", W / 2, 1330, 160, (*CYAN, k))
        chip(ctx, "DE LOS CHIPS MÁS AVANZADOS", W / 2, 1410, 30, CYAN, alpha=k)
    # 3 de cada 4 dólares
    if S[1] <= t < S[2]:
        k = eout(prog(t, S[1] + 2.5, S[1] + 3.0)) * (1 - ease(prog(t, S[2] - 0.3, S[2])))
        if k > 0:
            for j in range(4):
                kj = eout(prog(t, S[1] + 3.0 + j * 0.35, S[1] + 3.3 + j * 0.35)) * k
                bx = W / 2 - 330 + j * 220; col = YELLOW if j < 3 else (0.5, 0.5, 0.55)
                ctx.new_path(); ctx.arc(bx, 1330, 70 * (0.7 + 0.3 * kj), 0, 2 * math.pi); ctx.set_source_rgba(*col, kj); ctx.fill()
                text(ctx, "$", bx, 1355, 80, (0.1, 0.08, 0.02, kj), shadow=False)
            chip(ctx, "3 DE CADA 4 DÓLARES DEL MERCADO", W / 2, 1450, 30, YELLOW, alpha=k)
    # clientes
    if S[2] <= t < S[3]:
        k = eout(prog(t, S[2] + 0.1, S[2] + 0.5)) * (1 - ease(prog(t, S[3] - 0.3, S[3])))
        ctx.set_source_rgba(0.01, 0.02, 0.05, 0.6 * k); ctx.paint()
        chip_icon(ctx, W / 2, 860, 260 * (0.8 + 0.2 * k), k, CYAN, t); text(ctx, "TSMC", W / 2, 875, 56, (1, 1, 1, k))
        for j, (lab, px, py) in enumerate((("APPLE", 220, 560), ("NVIDIA", 860, 560), ("AMD", 540, 470))):
            kj = eout(prog(t, S[2] + 0.2 + j * 0.5, S[2] + 0.6 + j * 0.5)) * k
            ctx.new_path(); ctx.set_source_rgba(*CYAN, 0.6 * kj); ctx.set_line_width(4); ctx.set_dash([12, 10], -t * 40); ctx.move_to(px, py + 30); ctx.line_to(W / 2, 760); ctx.stroke(); ctx.set_dash([])
            chip(ctx, lab, px, py, 40, (1, 1, 1), alpha=kj)
        for j, (lab, px) in enumerate((("CELULARES", 200), ("PLACAS DE VIDEO", 540), ("SERVIDORES IA", 880))):
            kj = eout(prog(t, S[2] + 4.0 + j * 0.7, S[2] + 4.4 + j * 0.7)) * k
            ctx.new_path(); ctx.set_source_rgba(*GREEN, 0.6 * kj); ctx.set_line_width(4); ctx.move_to(W / 2, 1000); ctx.line_to(px, 1180); ctx.stroke()
            chip(ctx, lab, px, 1210, 30, GREEN, alpha=kj)
    # escasez
    if S[3] <= t < S[4]:
        k = eout(prog(t, S[3] + 0.1, S[3] + 0.5)) * (1 - ease(prog(t, S[4] - 0.3, S[4])))
        ctx.set_source_rgba(0.03, 0.0, 0.02, 0.6 * k); ctx.paint()
        for j, lab in enumerate(("AUTOS", "CELULARES", "COMPUTADORAS", "ARMAS")):
            kj = eout(prog(t, S[3] + 3.2 + j * 0.6, S[3] + 3.6 + j * 0.6)) * k
            yy = 640 + j * 170
            chip_icon(ctx, 300, yy, 110, kj, RED, t); text(ctx, lab, 390, yy + 16, 46, (1, 1, 1, kj), anchor="l")
            chip(ctx, "SIN CHIPS", 950, yy, 26, RED, alpha=kj * (0.6 + 0.4 * math.sin(t * 8 + j)))
    # fábricas nuevas
    if S[4] <= t < S[5]:
        k = eout(prog(t, S[4] + 1.0, S[4] + 1.4)) * (1 - ease(prog(t, S[5] - 0.3, S[5])))
        for j, lab in enumerate(("EE.UU. · ARIZONA", "JAPÓN · KUMAMOTO", "ALEMANIA · DRESDE")):
            kj = eout(prog(t, S[4] + 1.3 + j * 0.8, S[4] + 1.7 + j * 0.8)) * k
            chip(ctx, lab, W / 2, 1250 + j * 70, 36, (1, 1, 1), alpha=kj)
        kk = eout(prog(t, S[4] + 5.0, S[4] + 5.4)) * k
        chip(ctx, "LO MÁS AVANZADO: TAIWÁN", W / 2, 1480, 34, CYAN, alpha=kk)
    # el estrecho
    if S[5] <= t < S[6]:
        k = eout(prog(t, S[5] + 1.6, S[5] + 2.0)) * (1 - ease(prog(t, S[6] - 0.3, S[6])))
        x2, y2, _ = scr(XIA, t); x1, y1, _ = scr((120.2, 23.9), t)
        ctx.new_path(); ctx.set_source_rgba(*YELLOW, k); ctx.set_line_width(6); ctx.set_dash([14, 10]); ctx.move_to(x2, y2); ctx.line_to(x1, y1); ctx.stroke(); ctx.set_dash([])
        for (px, py) in ((x1, y1), (x2, y2)):
            ctx.new_path(); ctx.arc(px, py, 10, 0, 2 * math.pi); ctx.set_source_rgba(*YELLOW, k); ctx.fill()
        chip(ctx, "< 200 KM", (x1 + x2) / 2, (y1 + y2) / 2 - 60, 40, YELLOW, alpha=k)
        chip(ctx, "CHINA", x2 - 160, y2 - 120, 36, (0.6, 0.65, 1), alpha=k)
        chip(ctx, "TAIWÁN", x + 140, y + 40, 36, CYAN, alpha=k)
    # cierre
    if S[6] <= t < S[7]:
        k = eout(prog(t, S[6] + 1.5, S[6] + 2.0)) * (1 - ease(prog(t, S[7] - 0.3, S[7])))
        ctx.set_source_rgba(0.01, 0.02, 0.05, 0.55 * k); ctx.paint()
        chip_icon(ctx, W / 2, 900, 360 * (0.85 + 0.15 * k), k, CYAN, t); text(ctx, "TAIWÁN", W / 2, 925, 72, (1, 1, 1, k))
        kc = eout(prog(t, S[6] + 4.0, S[6] + 4.4)) * (1 - ease(prog(t, S[7] - 0.3, S[7])))
        if kc > 0:
            gq.rrect(ctx, W / 2 - 300, 1200, 600, 110, 55); ctx.set_source_rgba(1, 1, 1, kc); ctx.fill()
            text(ctx, "DEJÁ TU OPINIÓN", W / 2, 1270, 46, (0.05, 0.05, 0.1, kc), shadow=False)
    rk.bands(ctx)
    rk.headline(ctx, "¿Y SI TAIWÁN", 0.1, S[1], t, YELLOW, 100, 250)
    rk.headline(ctx, "DEJA DE HACER CHIPS?", 0.25, S[1], t, WHITE, 84, 360)
    rk.headline(ctx, "TSMC", S[1], S[2], t, CYAN, 130, 300, sub="la fábrica de chips del mundo")
    rk.headline(ctx, "TODOS DEPENDEN DE ELLA", S[2], S[3], t, WHITE, 76, 300)
    rk.headline(ctx, "SE CORTA EL SUMINISTRO", S[3], S[4], t, RED, 76, 300, sub="por un bloqueo o una guerra")
    rk.headline(ctx, "EL PLAN B", S[4], S[5], t, GREEN, 110, 300, sub="fábricas fuera de Taiwán")
    rk.headline(ctx, "EL ESTRECHO", S[5], S[6], t, YELLOW, 104, 300, sub="China reclama la isla")
    rk.headline(ctx, "EL CHIP MÁS IMPORTANTE", S[6], S[7], t, CYAN, 76, 300)
    gq.end_card(ctx, t, S[7] - 0.1, W, H, cy=930)
    caps.draw(ctx, t, W)
    rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    rk.run(frame, tl, OUT, "taiwan", "Si Taiwan dejara de fabricar chips",
           [("whoosh", 0.0, 0.25), ("boom", 2.6, 0.35), ("ding", S[1] + 3.0, 0.2), ("pop", S[2] + 0.2, 0.3), ("boom", S[3] + 3.2, 0.4), ("pop", S[4] + 1.3, 0.25), ("whoosh", S[5] + 0.2, 0.3), ("ding", S[6] + 1.5, 0.2)],
           style="trap", seed=123,
           stills=[3.5, S[1] + 4.5, S[2] + 5.5, S[3] + 5.5, S[4] + 5.5, S[5] + 3.5, S[6] + 4.5, S[7] + 1.5])
