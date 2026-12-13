import sys, math, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import numpy as np, cairocffi as cairo, cv2
import gq
from gq import ease, eout, prog, clamp, text, chip, glow, YELLOW, CYAN, WHITE, RED

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920; CX, CY = 540, 930
BLUE = (0.35, 0.62, 1.0); ORANGE = (1, 0.6, 0.3); GREEN = (0.35, 0.95, 0.6)
SPOKEN = [
    "El presidente de El Salvador mandó más de dos mil soldados a otro país. ¿Qué está haciendo Bukele en Haití?",
    "Todo empezó el dieciocho de octubre: en una emboscada de pandillas, fueron secuestrados cuatro técnicos salvadoreños de la fuerza internacional contra las pandillas.",
    "Tres días después, Bukele lanzó una operación militar para rescatarlos, y desplegó más de dos mil soldados en Haití.",
    "Su gobierno dice que paga el noventa por ciento de la misión. Y en diciembre anunció que, junto con fuerzas haitianas, recuperó una planta eléctrica y la base de la guardia costera, cerca de la capital.",
    "Hay haitianos que marcharon a favor, y el primer ministro dijo que Bukele vino a ponerse del lado del pueblo haitiano.",
    "Pero también hay críticas: se cuestiona la falta de transparencia, la fuerza de la ONU tomó distancia, y un registro independiente contó al menos cien muertos en las primeras semanas.",
    "Es, básicamente, su modelo contra las pandillas de El Salvador... exportado a otro país. ¿Funciona, o es un riesgo? Contame qué pensás.",
    "Seguí a GeoCuark, para entender lo que pasa en el mundo.",
]
CAPS = [
    [("El presidente de El Salvador", None), ("mandó más de 2.000 soldados", "mandó más de dos mil soldados"), ("a otro país.", None), ("¿Qué está haciendo", None), ("Bukele en Haití?", None)],
    [("Todo empezó el 18 de octubre:", "Todo empezó el dieciocho de octubre:"), ("en una emboscada de pandillas,", None), ("fueron secuestrados", None), ("cuatro técnicos salvadoreños", None), ("de la fuerza internacional", None), ("contra las pandillas.", None)],
    [("Tres días después,", None), ("Bukele lanzó una operación militar", None), ("para rescatarlos, y desplegó", None), ("más de 2.000 soldados en Haití.", "más de dos mil soldados en Haití.")],
    [("Su gobierno dice que paga", None), ("el 90% de la misión.", "el noventa por ciento de la misión."), ("Y en diciembre anunció que,", None), ("junto con fuerzas haitianas,", None), ("recuperó una planta eléctrica", None), ("y la base de la guardia costera,", None), ("cerca de la capital.", None)],
    [("Hay haitianos que marcharon a favor,", None), ("y el primer ministro dijo que Bukele", None), ("vino a ponerse del lado", None), ("del pueblo haitiano.", None)],
    [("Pero también hay críticas:", None), ("se cuestiona la falta de transparencia,", None), ("la fuerza de la ONU tomó distancia,", None), ("y un registro independiente contó", None), ("al menos 100 muertos", "al menos cien muertos"), ("en las primeras semanas.", None)],
    [("Es, básicamente, su modelo", None), ("contra las pandillas de El Salvador...", None), ("exportado a otro país.", None), ("¿Funciona, o es un riesgo?", None), ("Contame qué pensás.", None)],
    [("Seguí a GeoQuark", None), ("para entender lo que pasa en el mundo.", None)],
]
HL = {"2.000", "soldados", "Bukele", "Haití?", "18", "secuestrados", "técnicos", "militar", "Haití.", "90%", "diciembre", "eléctrica", "costera,", "favor,", "críticas:", "transparencia,", "ONU", "100", "muertos", "modelo", "exportado", "riesgo?", "pensás.", "GeoQuark"}

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.35, 0.35, 0.35, 0.4, 0.35, 0.4, 0.4])
S = tl.starts; TOTAL = tl.total
caps = gq.Captions(tl, CAPS, HL, y=1640, size=64)
gq.enable_fx(tl, W, H, caps, seed=7)
BG = gq.background(W, H, seed=31)
G = gq.Globe(760, lat0=16, light=(-0.45, 0.45, 0.75), borders=0.6)
G.add_overlay(gq.country_mask(isos=["SLV"]), (0.3, 0.6, 1.0), 0); G.add_overlay(gq.country_mask(isos=["HTI"]), (1.0, 0.75, 0.4), 0)
LONC = -80.0
SLV = (-88.9, 13.7); HTI = (-72.3, 18.6); PAP = (-72.34, 18.54)

def lon_at(t):
    keys = [(0, -80.0), (S[1], -80.0), (S[1] + 1.5, -72.8), (S[2] - 0.3, -72.8), (S[2] + 0.8, -80.0), (S[3] - 0.3, -80.0), (S[3] + 1.0, -72.6), (TOTAL, -72.6)]
    for (t0, z0), (t1, z1) in zip(keys[:-1], keys[1:]):
        if t0 <= t < t1: return z0 + (z1 - z0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1]

def zoom_at(t):
    keys = [(0, 0.45), (2.4, 1.0), (S[1], 1.0), (S[1] + 1.5, 2.2), (S[2] - 0.3, 2.2), (S[2] + 0.8, 1.0), (S[3] - 0.3, 1.0), (S[3] + 1.0, 2.6), (S[4], 2.6), (S[4] + 0.8, 1.4), (S[6], 1.4), (S[6] + 1.5, 0.9), (TOTAL, 0.9)]
    for (t0, z0), (t1, z1) in zip(keys[:-1], keys[1:]):
        if t0 <= t < t1: return z0 + (z1 - z0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1]

def scr(lon, lat, sc, lonc, cy=CY):
    dx, dy, z = G.project(lon, lat, lonc); return CX + dx * sc, cy + dy * sc, z

def headline(ctx, s_, a, b, t, col=WHITE, size=88, y=290, sub=None):
    k = eout(prog(t, a, a + 0.35)) * (1 - ease(prog(t, b - 0.25, b)))
    if k <= 0: return
    text(ctx, s_, W / 2, y + (1 - k) * 30, size, (*col, k))
    if sub: text(ctx, sub, W / 2, y + 62, 36, (0.8, 0.85, 1, 0.9 * k), font=gq.FONT2)

def soldier_row(ctx, x0, y, n, k, col):
    for j in range(n):
        kj = ease(prog(k * n - j, 0, 1))
        if kj <= 0: continue
        x = x0 + j * 44
        ctx.set_source_rgba(*col, kj); ctx.arc(x, y - 30, 9, 0, 2 * math.pi); ctx.fill()
        gq.rrect(ctx, x - 12, y - 18, 24, 34, 8); ctx.fill()

def frame(t):
    arr = BG.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
    sc = zoom_at(t); lonc = lon_at(t)
    ov = [0.75 * ease(prog(t, 0.8, 1.6)), 0.6 * ease(prog(t, 1.4, 2.2))]
    glow(ctx, CX, CY, 760 * sc * 0.95, 760 * sc * 1.25, (0.3, 0.6, 1.0), 0.35)
    gq.paint_globe(ctx, G, CX, CY, lonc, scale=sc, overlay_alphas=ov, cloud_drift=t * 0.0006)
    # arc El Salvador -> Haiti
    ka = ease(prog(t, 1.2, 2.6)) * (1 - ease(prog(t, S[1] - 0.2, S[1] + 0.3)))
    kb = ease(prog(t, S[2] + 0.6, S[2] + 2.2)) * (1 - ease(prog(t, S[3] - 0.2, S[3] + 0.3)))
    karc = max(ka, kb)
    if karc > 0:
        x0, y0, _ = scr(*SLV, sc, lonc); x1, y1, _ = scr(*HTI, sc, lonc)
        mx, my = (x0 + x1) / 2, min(y0, y1) - 160 * sc
        prg = ease(prog(t, 1.2, 2.6)) if t < S[1] else ease(prog(t, S[2] + 0.6, S[2] + 2.2))
        n = 60; pts = [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1) for u in np.linspace(0, prg, n)]
        ctx.new_path(); ctx.set_source_rgba(*ORANGE, 0.95 * karc); ctx.set_line_width(7); ctx.set_dash([16, 10], -t * 50); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.stroke(); ctx.set_dash([])
        glow(ctx, pts[-1][0], pts[-1][1], 0, 30, (1, 0.8, 0.5), karc)
        chip(ctx, "EL SALVADOR", x0 - 20, y0 + 60, 30, ORANGE, alpha=karc)
        chip(ctx, "HAITÍ", x1 + 10, y1 + 60, 30, (0.4, 0.8, 1), alpha=karc)
    # ambush marker
    if S[1] <= t < S[2]:
        k = ease(prog(t, S[1] + 1.5, S[1] + 2.0)) * (1 - ease(prog(t, S[2] - 0.3, S[2])))
        x, y, _ = scr(*PAP, sc, lonc)
        glow(ctx, x, y, 0, 80, (1, 0.3, 0.25), 0.7 * k)
        ctx.new_path(); ctx.set_source_rgba(1, 0.35, 0.3, k); ctx.set_line_width(5); ctx.arc(x, y, 34 + 5 * math.sin(t * 5), 0, 2 * math.pi); ctx.stroke()
        chip(ctx, "PUERTO PRÍNCIPE", x, y - 70, 30, (1, 1, 1), alpha=k)
        for j in range(4):
            kj = ease(prog(t, S[1] + 4.0 + j * 0.25, S[1] + 4.3 + j * 0.25)) * k
            gq.figure(ctx, W / 2 - 150 + j * 100, 1330, 0.8, 0.2, 0, kj, (1, 0.85, 0.6))
        if t > S[1] + 4.0: text(ctx, "4 técnicos secuestrados", W / 2, 1440, 40, (1, 0.85, 0.6, k * ease(prog(t, S[1] + 5, S[1] + 5.5))), font=gq.FONT2)
    # troops
    if S[2] <= t < S[3]:
        k = ease(prog(t, S[2] + 1.0, S[2] + 1.5)) * (1 - ease(prog(t, S[3] - 0.3, S[3])))
        soldier_row(ctx, W / 2 - 10 * 44 / 2 * 2 + 22, 1350, 20, ease(prog(t, S[2] + 2.0, S[2] + 5.0)) / 1.0, (1, 0.75, 0.4)) if False else None
        for r in range(2):
            soldier_row(ctx, 140, 1300 + r * 80, 19, ease(prog(t, S[2] + 2.0 + r * 0.6, S[2] + 4.5 + r * 0.6)) * k, (1, 0.75, 0.4))
    # Haiti close: infrastructure markers
    if S[3] <= t < S[4] + 0.2:
        k = ease(prog(t, S[3] + 4.0, S[3] + 4.6)) * (1 - ease(prog(t, S[4] - 0.2, S[4] + 0.2)))
        x, y, _ = scr(*PAP, sc, lonc)
        for j, (dx_, dy_, lab) in enumerate(((-26, 12, "PLANTA ELÉCTRICA"), (16, -18, "GUARDIA COSTERA"))):
            kj = ease(prog(t, S[3] + 4.0 + j * 1.6, S[3] + 4.5 + j * 1.6)) * k
            glow(ctx, x + dx_, y + dy_, 0, 40, (0.4, 0.9, 1), kj); ctx.set_source_rgba(1, 1, 1, kj); ctx.arc(x + dx_, y + dy_, 9, 0, 2 * math.pi); ctx.fill()
            chip(ctx, lab, x + dx_ + (-30 if j == 0 else 30), y + dy_ + (60 if j == 0 else -55), 26, CYAN, alpha=kj, anchor="r" if j == 0 else "l")
        chip(ctx, "según el gobierno salvadoreño", W / 2, 1380, 26, (1, 1, 1), alpha=k * 0.9)
    # dark panel for the debate
    if t >= S[4] - 0.2:
        k = ease(prog(t, S[4], S[4] + 0.5)) * (1 - ease(prog(t, S[7] - 0.3, S[7])))
        ctx.set_source_rgba(0.01, 0.02, 0.05, 0.6 * k); ctx.paint()
        if t < S[6] + 0.3:
            kf = eout(prog(t, S[4] + 0.2, S[4] + 0.7)) * (1 - ease(prog(t, S[6] - 0.3, S[6] + 0.3)))
            kc = eout(prog(t, S[5] + 0.2, S[5] + 0.7)) * (1 - ease(prog(t, S[6] - 0.3, S[6] + 0.3)))
            for (y, col, ttl, items, kk, at) in ((520, GREEN, "A FAVOR", ["Marchas de apoyo en Haití", "El primer ministro lo respalda", "Recuperan zonas clave"], kf, S[4]),
                                                  (900, ORANGE, "EN CONTRA", ["Falta de transparencia", "La fuerza de la ONU toma distancia", "Al menos 100 muertos (ACLED)"], kc, S[5])):
                if kk <= 0: continue
                gq.rrect(ctx, 90, y, 900, 330, 30); ctx.set_source_rgba(1, 1, 1, 0.07 * kk); ctx.fill_preserve(); ctx.set_source_rgba(*col, 0.7 * kk); ctx.set_line_width(4); ctx.stroke()
                text(ctx, ttl, 140, y + 80, 56, (*col, kk), anchor="l")
                for j, it in enumerate(items):
                    kj = eout(prog(t, at + 1.0 + j * 1.8, at + 1.4 + j * 1.8)) * kk
                    text(ctx, "•  " + it, 150, y + 160 + j * 62, 36, (1, 1, 1, kj), anchor="l", font=gq.FONT2, shadow=False)
        if S[6] <= t < S[7]:
            kq = eout(prog(t, S[6] + 0.3, S[6] + 0.8)) * (1 - ease(prog(t, S[7] - 0.3, S[7])))
            text(ctx, "¿FUNCIONA", W / 2, 720, 110, (*YELLOW, kq)); text(ctx, "O ES UN RIESGO?", W / 2, 840, 96, (1, 1, 1, kq))
            kc = eout(prog(t, S[6] + 4.5, S[6] + 5.0)) * (1 - ease(prog(t, S[7] - 0.3, S[7])))
            if kc > 0:
                gq.rrect(ctx, W / 2 - 300, 940, 600, 110, 55); ctx.set_source_rgba(1, 1, 1, kc); ctx.fill()
                text(ctx, "COMENTÁ 👇" if False else "DEJÁ TU OPINIÓN", W / 2, 1010, 46, (0.05, 0.05, 0.1, kc), shadow=False)
    # legibility band
    g = cairo.LinearGradient(0, 0, 0, 520); g.add_color_stop_rgba(0, 0.01, 0.02, 0.05, 0.85); g.add_color_stop_rgba(0.75, 0.01, 0.02, 0.05, 0.5); g.add_color_stop_rgba(1, 0.01, 0.02, 0.05, 0)
    ctx.set_source(g); ctx.rectangle(0, 0, W, 520); ctx.fill()
    g = cairo.LinearGradient(0, 1480, 0, H); g.add_color_stop_rgba(0, 0.01, 0.02, 0.05, 0); g.add_color_stop_rgba(0.35, 0.01, 0.02, 0.05, 0.7); g.add_color_stop_rgba(1, 0.01, 0.02, 0.05, 0.85)
    ctx.set_source(g); ctx.rectangle(0, 1480, W, H - 1480); ctx.fill()
    headline(ctx, "¿QUÉ HACE BUKELE", 0.15, S[1], t, YELLOW, 92, 250)
    headline(ctx, "EN HAITÍ?", 0.3, S[1], t, YELLOW, 92, 350)
    headline(ctx, "18 · OCT · 2026", S[1], S[2], t, (1, 0.45, 0.4), 100, 300, sub="emboscada y secuestro")
    headline(ctx, "+2.000 SOLDADOS", S[2], S[3], t, ORANGE, 100, 300, sub="desde el 21 de octubre")
    headline(ctx, "90%", S[3], S[3] + 4.0, t, YELLOW, 130, 300, sub="del costo, según El Salvador")
    headline(ctx, "DICIEMBRE", S[3] + 4.0, S[4], t, CYAN, 100, 300, sub="anuncian avances cerca de la capital")
    headline(ctx, "EL DEBATE", S[4], S[6], t, WHITE, 100, 300)
    headline(ctx, "EL «MODELO BUKELE»", S[6], S[6] + 3.6, t, YELLOW, 80, 300, sub="¿exportable a otro país?")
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
        ts = [float(x) for x in sys.argv[2:]] or [1.5, S[1] + 5.5, S[2] + 4.5, S[3] + 2, S[3] + 7.5, S[4] + 5, S[5] + 7, S[6] + 6]
        ims = [cv2.resize(gq._apply_fx(frame(tt), tt)[..., :3], (360, 640)) for tt in ts]
        cv2.imwrite(os.path.join(OUT, "sheet.jpg"), np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]))
        print([round(x, 2) for x in S], round(TOTAL, 2))
    elif mode == "render":
        only = set(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 else None
        gq.render(frame, W, H, TOTAL, bounds, OUT, "bukele", only=only)
    elif mode == "final":
        files = [os.path.join(OUT, "scenes", f"s{i:02d}.mp4") for i in range(len(bounds) - 1)]
        gq.mix_audio(tl, os.path.join(OUT, "aud"), os.path.join(OUT, "mix.wav"), style="trap", music_level=0.55,
                     sfx=[("whoosh", 0.0, 0.2), ("whoosh", 1.2, 0.2), ("boom", S[1] + 1.5, 0.35), ("whoosh", S[2] + 0.6, 0.25), ("ding", S[3] + 4.0, 0.15),
                          ("pop", S[4] + 0.2, 0.4), ("pop", S[5] + 0.2, 0.4), ("ding", S[6] + 4.5, 0.2), ("ding", S[7], 0.2)], seed=13)
        gq.assemble(files, os.path.join(OUT, "mix.wav"), os.path.join(OUT, "GeoQuark - Bukele en Haiti.mp4"))
        print("done", TOTAL)
