import sys, math, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import numpy as np, cairocffi as cairo, cv2
import gq
from gq import ease, eout, prog, clamp, text, chip, glow, YELLOW, CYAN, WHITE, RED

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920; CX, CY = 540, 930
ORANGE = (1, 0.6, 0.3)
SPOKEN = [
    "Por este pasillo de agua, de apenas unos cincuenta kilómetros de ancho, pasaba una de cada cinco gotas del petróleo del mundo.",
    "Es el Estrecho de Ormuz, entre Irán y la península arábiga. Por acá sale el petróleo de Arabia Saudita, Irak, Kuwait, Emiratos, Catar, e Irán.",
    "Antes de la crisis, eran unos veinte millones de barriles por día. Y la mayor parte iba hacia Asia.",
    "Y casi no hay rutas alternativas: solo Arabia Saudita y Emiratos tienen oleoductos para esquivarlo.",
    "El veintiocho de febrero de dos mil veintiséis, tras los ataques de Estados Unidos e Israel contra Irán, Irán cerró el estrecho a los barcos que considera hostiles.",
    "Más de nueve meses después, pasan apenas unos pocos barcos por día. Antes de la crisis, pasaban unos ochenta y cinco.",
    "Por eso, un lugar que casi nadie sabe ubicar en el mapa puede cambiar lo que pagás por la nafta... en cualquier parte del mundo.",
    "Seguí a GeoCuark, para entender lo que pasa en el mundo.",
]
CAPS = [
    [("Por este pasillo de agua,", None), ("de apenas unos 50 km de ancho,", "de apenas unos cincuenta kilómetros de ancho,"), ("pasaba una de cada cinco gotas", None), ("del petróleo del mundo.", None)],
    [("Es el Estrecho de Ormuz,", None), ("entre Irán y la península arábiga.", None), ("Por acá sale el petróleo", None), ("de Arabia Saudita, Irak, Kuwait,", None), ("Emiratos, Catar, e Irán.", None)],
    [("Antes de la crisis, eran unos", None), ("20 millones de barriles por día.", "veinte millones de barriles por día."), ("Y la mayor parte iba hacia Asia.", None)],
    [("Y casi no hay rutas alternativas:", None), ("solo Arabia Saudita y Emiratos", None), ("tienen oleoductos para esquivarlo.", None)],
    [("El 28 de febrero de 2026,", "El veintiocho de febrero de dos mil veintiséis,"), ("tras los ataques de Estados Unidos", None), ("e Israel contra Irán,", None), ("Irán cerró el estrecho a los barcos", None), ("que considera hostiles.", None)],
    [("Más de nueve meses después,", None), ("pasan apenas unos pocos barcos por día.", None), ("Antes de la crisis,", None), ("pasaban unos 85.", "pasaban unos ochenta y cinco.")],
    [("Por eso, un lugar que casi nadie", None), ("sabe ubicar en el mapa", None), ("puede cambiar lo que pagás por la nafta...", None), ("en cualquier parte del mundo.", None)],
    [("Seguí a GeoQuark", None), ("para entender lo que pasa en el mundo.", None)],
]
HL = {"pasillo", "50", "km", "cinco", "petróleo", "Ormuz,", "Irán", "20", "millones", "Asia.", "oleoductos", "28", "2026,", "cerró", "pocos", "85.", "nafta...", "mundo.", "GeoQuark"}

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.35, 0.35, 0.35, 0.4, 0.4, 0.4])
S = tl.starts; TOTAL = tl.total
caps = gq.Captions(tl, CAPS, HL, y=1640, size=66)
BG = gq.background(W, H, seed=12)
G = gq.Globe(760, lat0=26, light=(-0.5, 0.45, 0.75), borders=0.6)
PROD = gq.country_mask(isos=["SAU", "IRQ", "KWT", "ARE", "QAT"]); IRN = gq.country_mask(isos=["IRN"])
G.add_overlay(PROD, (0.3, 0.75, 1.0), 0); G.add_overlay(IRN, (0.3, 0.3, 0.95), 0)
LON0 = 53.5
ROUTE = [(49.5, 28.3), (51.5, 27.4), (53.5, 26.6), (55.6, 26.5), (56.45, 26.55), (56.9, 26.1), (57.6, 25.4), (59.0, 24.4), (61.5, 23.2), (64.0, 22.0)]
PIPES = [[(49.7, 25.9), (45.0, 25.0), (41.0, 24.4), (38.1, 24.1)], [(54.0, 23.7), (55.2, 24.3), (56.3, 25.1)]]

def scr(lon, lat, sc, cx=CX, cy=CY):
    dx, dy, z = G.project(lon, lat, LON0); return cx + dx * sc, cy + dy * sc, z

def zoom_at(t):
    keys = [(0, 0.42), (2.6, 1.0), (S[0] + 3.4, 1.0), (S[0] + 5.0, 1.55), (S[2] - 0.2, 1.55), (S[2] + 0.8, 0.78), (S[3] - 0.2, 0.78), (S[3] + 0.8, 1.15),
            (S[4] - 0.2, 1.15), (S[4] + 1.2, 1.55), (S[6], 1.55), (S[6] + 2.0, 0.55), (TOTAL, 0.55)]
    for (t0, z0), (t1, z1) in zip(keys[:-1], keys[1:]):
        if t0 <= t < t1: return z0 + (z1 - z0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1]

def headline(ctx, s_, a, b, t, col=WHITE, size=88, y=290, sub=None):
    k = eout(prog(t, a, a + 0.35)) * (1 - ease(prog(t, b - 0.25, b)))
    if k <= 0: return
    text(ctx, s_, W / 2, y + (1 - k) * 30, size, (*col, k))
    if sub: text(ctx, sub, W / 2, y + 62, 36, (0.8, 0.85, 1, 0.9 * k), font=gq.FONT2)

def tanker(ctx, x, y, ang, a, col=(0.95, 0.95, 0.98)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.set_source_rgba(*col, a); ctx.move_to(-18, -6); ctx.line_to(14, -6); ctx.line_to(20, 0); ctx.line_to(14, 6); ctx.line_to(-18, 6); ctx.close_path(); ctx.fill()
    ctx.restore()

def route_pts(sc):
    pts = []
    for (a, b), (c, d) in zip(ROUTE[:-1], ROUTE[1:]):
        for s in np.linspace(0, 1, 12, endpoint=False):
            x, y, _ = scr(a + (c - a) * s, b + (d - b) * s, sc); pts.append((x, y))
    x, y, _ = scr(*ROUTE[-1], sc); pts.append((x, y)); return np.array(pts)

def frame(t):
    arr = BG.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
    sc = zoom_at(t)
    ov = [ease(prog(t, S[1] + 2.5, S[1] + 3.5)) * 0.55 * (1 - ease(prog(t, S[4] - 0.3, S[4] + 0.3))),
          ease(prog(t, S[1] + 0.6, S[1] + 1.4)) * 0.55 if t < S[4] + 0.3 else 0.6 * ease(prog(t, S[4] + 0.2, S[4] + 1.0))]
    glow(ctx, CX, CY, 760 * sc * 0.95, 760 * sc * 1.25, (0.3, 0.6, 1.0), 0.35)
    gq.paint_globe(ctx, G, CX, CY, LON0, scale=sc, overlay_alphas=ov, cloud_drift=t * 0.0008)
    closed = ease(prog(t, S[4] + 3.0, S[4] + 4.5))
    # tankers along route
    P = route_pts(sc); seglen = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; L = seglen[-1]
    n_ships = 14
    for j in range(n_ships):
        if closed > 0 and j % 7 != 0 and t > S[4] + 3.0:
            vis = 1 - closed
        else: vis = 1.0
        if t < S[0] + 1.0: vis *= ease(prog(t, 0.6, 1.4))
        if t >= S[6] + 1.0: vis *= 1 - ease(prog(t, S[6] + 1.0, S[6] + 2.0))
        if vis <= 0: continue
        speed = 0.045 * (1 - 0.9 * closed)
        f = ((j / n_ships) + t * speed) % 1.0
        d = f * L; i = min(len(P) - 2, np.searchsorted(seglen, d) - 1); i = max(i, 0)
        r = (d - seglen[i]) / max(1e-6, seglen[i + 1] - seglen[i]); x = P[i][0] + (P[i + 1][0] - P[i][0]) * r; y = P[i][1] + (P[i + 1][1] - P[i][1]) * r
        ang = math.atan2(P[i + 1][1] - P[i][1], P[i + 1][0] - P[i][0])
        ctx.save(); ctx.translate(x, y); ctx.scale(0.8 + 0.6 * sc, 0.8 + 0.6 * sc); ctx.translate(-x, -y)
        tanker(ctx, x, y, ang, vis * 0.95, (0.95, 0.95, 0.98) if closed < 0.5 else (1, 0.7, 0.5)); ctx.restore()
    # strait marker
    hx, hy, _ = scr(56.45, 26.55, sc)
    km = ease(prog(t, S[0] + 1.5, S[0] + 2.2)) * (1 - ease(prog(t, S[2] - 0.3, S[2])))
    if km > 0:
        ctx.new_path(); ctx.set_source_rgba(*YELLOW, km); ctx.set_line_width(5); ctx.arc(hx, hy, 46 + 4 * math.sin(t * 4), 0, 2 * math.pi); ctx.stroke()
        chip(ctx, "~50 km", hx + 60, hy - 60, 34, YELLOW, alpha=km, anchor="l")
    if S[1] <= t < S[2]:
        k = ease(prog(t, S[1] + 0.2, S[1] + 0.7)) * (1 - ease(prog(t, S[2] - 0.3, S[2])))
        chip(ctx, "ESTRECHO DE ORMUZ", hx + 30, hy + 80, 32, YELLOW, alpha=k, anchor="l")
        ix, iy, _ = scr(54.0, 32.0, sc); chip(ctx, "IRÁN", ix, iy, 34, (1, 0.35, 0.3), fg=(1, 1, 1), alpha=k * ease(prog(t, S[1] + 0.8, S[1] + 1.3)))
        sx, sy, _ = scr(45.0, 23.0, sc); chip(ctx, "PENÍNSULA ARÁBIGA", sx, sy, 30, (0.4, 0.85, 1), alpha=k * ease(prog(t, S[1] + 1.3, S[1] + 1.8)))
    # flows to Asia arrow
    if S[2] <= t < S[3]:
        k = ease(prog(t, S[2] + 0.5, S[2] + 1.0)) * (1 - ease(prog(t, S[3] - 0.3, S[3])))
        ax0, ay0, _ = scr(60.0, 23.5, sc); ax1, ay1, _ = scr(80.0, 12.0, sc)
        ctx.new_path(); ctx.set_source_rgba(*ORANGE, 0.9 * k); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(ax0, ay0); ctx.curve_to(ax0 + 120, ay0 + 40, ax1 - 120, ay1 - 60, ax1, ay1); ctx.stroke()
        chip(ctx, "HACIA ASIA", ax1 - 40, ay1 + 60, 32, ORANGE, alpha=k)
    # pipelines
    if S[3] <= t < S[4] + 0.3:
        k = ease(prog(t, S[3] + 0.8, S[3] + 1.6)) * (1 - ease(prog(t, S[4] - 0.3, S[4] + 0.3)))
        for pl in PIPES:
            pts = [scr(a, b, sc)[:2] for a, b in pl]
            ctx.new_path(); ctx.set_line_width(9); ctx.set_source_rgba(0.3, 1, 0.6, 0.9 * k); ctx.set_dash([18, 10], -t * 40)
            ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.stroke(); ctx.set_dash([])
        px_, py_, _ = scr(41.0, 22.0, sc); chip(ctx, "OLEODUCTOS", px_, py_ + 40, 30, (0.3, 1, 0.6), alpha=k)
    # closure barrier
    if t >= S[4] + 2.8:
        k = ease(prog(t, S[4] + 2.8, S[4] + 3.4)) * (1 - ease(prog(t, S[6] + 1.0, S[6] + 2.0)))
        ctx.new_path(); ctx.set_source_rgba(1, 0.25, 0.2, k); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(hx - 40, hy - 40); ctx.line_to(hx + 40, hy + 40); ctx.stroke(); ctx.move_to(hx + 40, hy - 40); ctx.line_to(hx - 40, hy + 40); ctx.stroke()
        glow(ctx, hx, hy, 0, 120, (1, 0.2, 0.15), 0.4 * k)
    # legibility bands
    g = cairo.LinearGradient(0, 0, 0, 560); g.add_color_stop_rgba(0, 0.01, 0.02, 0.05, 0.85); g.add_color_stop_rgba(0.75, 0.01, 0.02, 0.05, 0.55); g.add_color_stop_rgba(1, 0.01, 0.02, 0.05, 0)
    ctx.set_source(g); ctx.rectangle(0, 0, W, 560); ctx.fill()
    g = cairo.LinearGradient(0, 1380, 0, H); g.add_color_stop_rgba(0, 0.01, 0.02, 0.05, 0); g.add_color_stop_rgba(0.35, 0.01, 0.02, 0.05, 0.7); g.add_color_stop_rgba(1, 0.01, 0.02, 0.05, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1380, W, H - 1380); ctx.fill()
    # headlines / cards
    headline(ctx, "1 DE CADA 5", 0.15, S[1], t, YELLOW, 120, 300, sub="barriles de petróleo del mundo")
    headline(ctx, "ORMUZ", S[1], S[2], t, WHITE, 120, 300, sub="el paso más importante del petróleo")
    if S[2] <= t < S[3]:
        k = eout(prog(t, S[2] + 0.3, S[2] + 0.7)) * (1 - ease(prog(t, S[3] - 0.25, S[3])))
        text(ctx, "20 MILLONES", W / 2, 300, 120, (*ORANGE, k)); text(ctx, "de barriles por día (2025)", W / 2, 362, 36, (0.85, 0.9, 1, k), font=gq.FONT2)
    headline(ctx, "SIN PLAN B", S[3], S[4], t, (0.3, 1, 0.6), 110, 300, sub="pocas rutas para esquivarlo")
    headline(ctx, "28 · FEB · 2026", S[4], S[5], t, (1, 0.4, 0.35), 100, 300, sub="Irán cierra el estrecho")
    if S[5] <= t < S[6]:
        k = eout(prog(t, S[5] + 0.2, S[5] + 0.6)) * (1 - ease(prog(t, S[6] - 0.25, S[6])))
        text(ctx, "BARCOS POR DÍA", W / 2, 230, 56, (1, 1, 1, k))
        for j, (lab, val, col, at) in enumerate((("ANTES", 85, (0.4, 0.85, 1), S[5] + 0.5), ("HOY", 3, (1, 0.4, 0.35), S[5] + 2.0))):
            kb = ease(prog(t, at, at + 1.0)) * k
            y = 290 + j * 80
            text(ctx, lab, 210, y + 16, 36, (1, 1, 1, k), anchor="r", font=gq.FONT2, shadow=False)
            gq.rrect(ctx, 230, y - 22, 700, 46, 23); ctx.set_source_rgba(1, 1, 1, 0.08 * k); ctx.fill()
            wbar = max(46, 700 * val / 85 * kb); gq.rrect(ctx, 230, y - 22, wbar, 46, 23); ctx.set_source_rgba(*col, 0.95 * k); ctx.fill()
            text(ctx, ("~" if j == 0 else "") + str(int(round(val * kb))) if j == 0 else "2-3", 230 + wbar + 18, y + 16, 38, (*col, k), anchor="l", shadow=False)
        text(ctx, "Fuente: IMF PortWatch, dic. 2026", W / 2, 470, 24, (0.7, 0.75, 0.9, 0.8 * k), font=gq.FONT2, shadow=False)
    headline(ctx, "¿Y A VOS QUÉ?", S[6], S[7], t, YELLOW, 110, 300, sub="el precio del combustible, en todo el mundo")
    gq.end_card(ctx, t, S[7] - 0.1, W, H, cy=930)
    caps.draw(ctx, t, W)
    fo = min(prog(t, 0, 0.3), 1 - prog(t, TOTAL - 0.5, TOTAL))
    if fo < 1:
        ctx.identity_matrix(); ctx.set_source_rgba(0, 0, 0, 1 - fo); ctx.paint()
    sf.flush(); return arr

if __name__ == "__main__":
    mode = sys.argv[1]
    bounds = [0] + S[1:] + [TOTAL]
    if mode == "stills":
        ts = [float(x) for x in sys.argv[2:]] or [1.0, S[0] + 3, S[1] + 3.5, S[2] + 2, S[3] + 2.5, S[4] + 5, S[5] + 3.5, S[6] + 2.5]
        ims = [cv2.resize(frame(tt)[..., :3], (360, 640)) for tt in ts]
        cv2.imwrite(os.path.join(OUT, "sheet.jpg"), np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]))
        print([round(x, 2) for x in S], round(TOTAL, 2))
    elif mode == "render":
        only = set(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 else None
        gq.render(frame, W, H, TOTAL, bounds, OUT, "ormuz", only=only)
    elif mode == "final":
        files = [os.path.join(OUT, "scenes", f"s{i:02d}.mp4") for i in range(len(bounds) - 1)]
        gq.mix_audio(tl, os.path.join(OUT, "aud"), os.path.join(OUT, "mix.wav"), mood="epic", music_level=0.8,
                     sfx=[("whoosh", 0.0, 0.2), ("ding", S[0] + 1.5, 0.15), ("whoosh", S[2] - 0.3, 0.2), ("boom", S[4] + 3.0, 0.5), ("ding", S[5] + 2.0, 0.15), ("whoosh", S[6], 0.2), ("ding", S[7], 0.2)], seed=11)
        gq.assemble(files, os.path.join(OUT, "mix.wav"), os.path.join(OUT, "GeoQuark - Estrecho de Ormuz.mp4"))
        print("done", TOTAL)
