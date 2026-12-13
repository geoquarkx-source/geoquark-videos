import sys, math, os
sys.path.insert(0, "/home/claude/gqlib")
import numpy as np, cairocffi as cairo
import gq, reelkit as rk
from gq import ease, eout, prog, text, chip, glow, YELLOW, CYAN, WHITE

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = rk.W, rk.H; CX, CY = 540, 930
RED = (1, 0.35, 0.3); BLUE = (0.35, 0.65, 1.0); SAND = (0.85, 0.65, 0.4)
SPOKEN = [
    "¿Qué pasaría si la Tierra dejara de girar... de golpe?",
    "Ahora mismo, si estás cerca del ecuador, vas a más de mil seiscientos kilómetros por hora. Y no lo sentís, porque todo gira con vos.",
    "Si la Tierra frenara en seco, el aire, los océanos y vos seguirían a esa velocidad. Vientos más rápidos que cualquier huracán barrerían el planeta.",
    "Y si frenara despacito, igual sería rarísimo: un día duraría un año entero. Seis meses de sol, y seis meses de noche.",
    "Los océanos, que hoy se abultan en el ecuador por el giro, se irían hacia los polos. Y quedaría un continente gigante en el medio.",
    "Tranquilo: no hay forma conocida de que pase. Pero la Tierra sí frena un poquito: el día se alarga unos dos milésimos de segundo por siglo.",
    "¿Sabías que ibas tan rápido? Seguí a GeoCuark para más preguntas locas.",
]
DISPLAY = [
    "¿Qué pasaría si la Tierra dejara de girar... de golpe?",
    "Ahora mismo, si estás cerca del ecuador, vas a más de 1.600 km/h. Y no lo sentís, porque todo gira con vos.",
    "Si la Tierra frenara en seco, el aire, los océanos y vos seguirían a esa velocidad. Vientos más rápidos que cualquier huracán barrerían el planeta.",
    "Y si frenara despacito, igual sería rarísimo: un día duraría un año entero. 6 meses de sol, y 6 meses de noche.",
    "Los océanos, que hoy se abultan en el ecuador por el giro, se irían hacia los polos. Y quedaría un continente gigante en el medio.",
    "Tranquilo: no hay forma conocida de que pase. Pero la Tierra sí frena un poquito: el día se alarga unos 2 milésimos de segundo por siglo.",
    "¿Sabías que ibas tan rápido? Seguí a GeoQuark para más preguntas locas.",
]
NUMS = {"1.600 km/h": "mil seiscientos kilómetros por hora", "6 meses": "seis meses", "2 milésimos": "dos milésimos"}
HL = {"girar...", "golpe?", "1.600", "km/h.", "seco,", "huracán", "año", "sol,", "noche.", "polos.", "continente", "gigante", "frena", "2", "siglo.", "rápido?", "GeoQuark"}

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.3, 0.35, 0.35, 0.35, 0.35, 0.35])
S = tl.starts; TOTAL = tl.total
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1640, size=64)
gq.enable_fx(tl, W, H, caps, seed=21)
BG = gq.background(W, H, seed=44, nebula=(0.1, 0.2, 0.5))
G = gq.Globe(700, lat0=12, light=(-0.5, 0.4, 0.77), borders=0.4)
GS = gq.Globe(700, lat0=12, light=(-1.0, 0.05, 0.08), borders=0.4)   # sol de costado: medio día, medio noche
rng = np.random.default_rng(3)
STREAKS = [(rng.uniform(0, W), rng.uniform(250, 1500), rng.uniform(80, 340), rng.uniform(0.6, 1.4)) for _ in range(70)]
STOP = S[2] + 2.3   # momento del frenazo


def lon_at(t):
    if t < STOP:
        sp = 40 + 260 * ease(prog(t, 0, 1.5))      # grados por segundo: muy rápido para que se note
        return -60 - sp * t
    return -60 - 300 * STOP


def shake(t):
    k = math.exp(-(t - STOP) * 4) if t >= STOP else 0
    return 26 * k * math.sin(t * 70), 18 * k * math.cos(t * 55)


def frame(t):
    arr = BG.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
    dx, dy = shake(t); ctx.translate(dx, dy)
    zoom = 0.55 + 0.45 * eout(prog(t, 0, 1.4))
    if t >= S[4] - 0.3: zoom = 1.0 - 0.1 * ease(prog(t, S[4], S[4] + 1))
    side = S[3] - 0.2 <= t < S[4] - 0.2
    glob = GS if side else G
    glow(ctx, CX, CY, 700 * zoom * 0.95, 700 * zoom * 1.3, (0.3, 0.6, 1.0), 0.35)
    gq.paint_globe(ctx, glob, CX, CY, lon_at(t), scale=zoom, cloud_drift=t * 0.002)
    R = 700 * zoom
    # ecuador + velocidad
    if t < S[2] + 0.2:
        k = ease(prog(t, S[1] + 0.3, S[1] + 1.0)) * (1 - ease(prog(t, S[2] - 0.1, S[2] + 0.2)))
        if k > 0:
            ctx.new_path(); ctx.set_source_rgba(*YELLOW, 0.9 * k); ctx.set_line_width(5); ctx.set_dash([18, 12], -t * 120)
            ctx.save(); ctx.translate(CX, CY + R * math.sin(math.radians(12))); ctx.scale(1, 0.2); ctx.arc(0, 0, R * math.cos(math.radians(12)), 0, math.pi); ctx.restore(); ctx.stroke(); ctx.set_dash([])
            v = 1670 * ease(prog(t, S[1] + 1.2, S[1] + 3.0))
            text(ctx, gq.fmt(v) + " km/h", W / 2, 1360, 110, (*YELLOW, k))
            chip(ctx, "VELOCIDAD EN EL ECUADOR", W / 2, 1430, 30, YELLOW, alpha=k)
    # vientos tras el frenazo
    if S[2] <= t < S[3]:
        k = ease(prog(t, STOP - 0.1, STOP + 0.2)) * (1 - ease(prog(t, S[3] - 0.4, S[3])))
        if k > 0:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for (x0, y0, L, s) in STREAKS:
                x = (x0 + (t - STOP) * 2600 * s) % (W + 400) - 200
                ctx.new_path(); ctx.set_source_rgba(0.85, 0.92, 1, 0.55 * k); ctx.set_line_width(3 + 3 * s)
                ctx.move_to(x, y0); ctx.line_to(x - L, y0 + 8 * math.sin(y0)); ctx.stroke()
            fx = W / 2 + (t - STOP) * 900; fy = 1250 - 200 * (t - STOP)
            gq.figure(ctx, fx, fy, 1.1, 0.8, (t - STOP) * 6, k, (1, 0.9, 0.7))
            ctx.set_source_rgba(1, 1, 1, 0.8 * math.exp(-(t - STOP) * 6)); ctx.paint()
    # día / noche
    if side:
        k = ease(prog(t, S[3] + 2.6, S[3] + 3.2)) * (1 - ease(prog(t, S[4] - 0.6, S[4] - 0.2)))
        glow(ctx, -40, CY, 0, 420, (1, 0.85, 0.5), 0.9 * ease(prog(t, S[3], S[3] + 0.6)))
        chip(ctx, "6 MESES DE DÍA", 270, 1360, 34, YELLOW, alpha=k)
        chip(ctx, "6 MESES DE NOCHE", 810, 1360, 34, (0.6, 0.7, 1), alpha=k)
        kd = ease(prog(t, S[3] + 1.2, S[3] + 1.8)) * (1 - ease(prog(t, S[4] - 0.6, S[4] - 0.2)))
        text(ctx, "1 DÍA = 1 AÑO", W / 2, 1460, 70, (1, 1, 1, kd))
    # océanos a los polos
    if S[4] - 0.2 <= t < S[5]:
        k = ease(prog(t, S[4] + 0.5, S[4] + 3.0)) * (1 - ease(prog(t, S[5] - 0.3, S[5])))
        if k > 0:
            ctx.save(); ctx.arc(CX, CY, R, 0, 2 * math.pi); ctx.clip()
            g = cairo.LinearGradient(0, CY - R * 0.5, 0, CY + R * 0.5)
            for o, a in ((0, 0), (0.25, 0.6), (0.75, 0.6), (1, 0)): g.add_color_stop_rgba(o, *SAND, a * k)
            ctx.set_source(g); ctx.rectangle(0, CY - R * 0.5, W, R); ctx.fill()
            for sgn in (-1, 1):
                g = cairo.LinearGradient(0, CY + sgn * R * 0.85, 0, CY + sgn * R * 0.4)
                g.add_color_stop_rgba(0, 0.1, 0.35, 0.95, 0.75 * k); g.add_color_stop_rgba(1, 0.1, 0.35, 0.95, 0)
                ctx.set_source(g); ctx.rectangle(0, min(CY + sgn * R * 0.85, CY + sgn * R * 0.4) - (R * 0.3 if sgn < 0 else 0), W, R * 0.75); ctx.fill()
            ctx.restore()
            chip(ctx, "OCÉANO NORTE", CX, CY - R * 0.78, 30, BLUE, alpha=k)
            chip(ctx, "SUPERCONTINENTE", CX, CY, 34, SAND, alpha=k)
            chip(ctx, "OCÉANO SUR", CX, CY + R * 0.78, 30, BLUE, alpha=k)
    # reloj: +2 ms por siglo
    if S[5] <= t < S[6]:
        k = eout(prog(t, S[5] + 3.2, S[5] + 3.7)) * (1 - ease(prog(t, S[6] - 0.3, S[6])))
        if k > 0:
            ctx.set_source_rgba(0.01, 0.02, 0.05, 0.55 * k); ctx.paint()
            cx, cy, r = W / 2, 900, 190
            ctx.new_path(); ctx.set_source_rgba(1, 1, 1, k); ctx.set_line_width(10); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.stroke()
            for j in range(12):
                a = j * math.pi / 6; ctx.move_to(cx + math.cos(a) * r * 0.85, cy + math.sin(a) * r * 0.85); ctx.line_to(cx + math.cos(a) * r * 0.95, cy + math.sin(a) * r * 0.95)
            ctx.set_line_width(6); ctx.stroke()
            a = (t - S[5]) * 3; ctx.set_source_rgba(*YELLOW, k); ctx.set_line_width(8); ctx.move_to(cx, cy); ctx.line_to(cx + math.sin(a) * r * 0.8, cy - math.cos(a) * r * 0.8); ctx.stroke()
            text(ctx, "+2 ms", W / 2, 1230, 120, (*YELLOW, k)); text(ctx, "por siglo", W / 2, 1310, 50, (1, 1, 1, k), font=gq.FONT2)
    ctx.identity_matrix()
    rk.bands(ctx)
    rk.headline(ctx, "¿Y SI LA TIERRA", 0.1, S[1], t, YELLOW, 96, 250)
    rk.headline(ctx, "DEJARA DE GIRAR?", 0.25, S[1], t, WHITE, 96, 360)
    rk.headline(ctx, "VAS RAPIDÍSIMO", S[1], S[2], t, YELLOW, 96, 300, sub="y no lo sentís")
    rk.headline(ctx, "FRENO EN SECO", S[2], STOP + 0.2, t, (1, 0.5, 0.45), 100, 300)
    rk.headline(ctx, "VIENTOS EXTREMOS", STOP + 0.2, S[3], t, CYAN, 96, 300, sub="más rápidos que un huracán")
    rk.headline(ctx, "FRENO LENTO", S[3], S[4], t, YELLOW, 100, 300, sub="el sol tarda un año en dar la vuelta")
    rk.headline(ctx, "LOS OCÉANOS SE MUDAN", S[4], S[5], t, BLUE, 74, 300, sub="hacia los polos")
    rk.headline(ctx, "¿PASA DE VERDAD?", S[5], S[6], t, WHITE, 96, 300, sub="no... pero algo sí")
    gq.end_card(ctx, t, S[6] + 1.6, W, H, cy=930)
    caps.draw(ctx, t, W)
    rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    rk.run(frame, tl, OUT, "tierra", "Si la Tierra dejara de girar",
           [("whoosh", 0.0, 0.25), ("boom", STOP, 0.6), ("whoosh", STOP + 0.1, 0.4), ("ding", S[3] + 1.2, 0.2), ("pop", S[4] + 0.5, 0.3), ("ding", S[5] + 3.2, 0.2)],
           style="cinematic", seed=121,
           stills=[1.2, S[1] + 3.2, STOP + 0.4, S[3] + 3.5, S[4] + 3.4, S[5] + 4.5, S[6] + 2.5, S[2] + 1.0])
