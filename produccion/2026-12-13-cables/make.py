import sys, math, os
sys.path.insert(0, "/home/claude/gqlib")
import numpy as np, cairocffi as cairo
import gq, reelkit as rk
from gq import ease, eout, prog, text, chip, glow, YELLOW, CYAN, WHITE

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = rk.W, rk.H; CX, CY = 540, 930
RED = (1, 0.32, 0.28); TEAL = (0.3, 0.95, 1.0)
SPOKEN = [
    "¿Qué pasaría si mañana se cortaran todos los cables del fondo del mar?",
    "Sí, cables. Cerca del noventa y nueve por ciento del tráfico de internet entre continentes no va por satélites: va por unos quinientos cables submarinos.",
    "Muchos son apenas del grosor de una manguera, y cruzan océanos enteros con fibra óptica que lleva tus datos con pulsos de luz.",
    "Si se cortaran todos, cada continente quedaría como una isla. Llamadas, pagos y servicios en la nube de otros países dejarían de andar.",
    "Y los satélites no alcanzarían para reemplazarlos.",
    "No es tan teórico: cuando se cortaron cables en el Mar Rojo, el tráfico entre Europa, Asia y Medio Oriente tuvo que dar la vuelta por otras rutas.",
    "Por eso hoy los cables submarinos son un tema de seguridad nacional... y de geopolítica.",
    "¿Sabías que internet estaba bajo el agua? Seguí a GeoCuark.",
]
DISPLAY = [
    "¿Qué pasaría si mañana se cortaran todos los cables del fondo del mar?",
    "Sí, cables. Cerca del 99% del tráfico de internet entre continentes no va por satélites: va por unos 500 cables submarinos.",
    "Muchos son apenas del grosor de una manguera, y cruzan océanos enteros con fibra óptica que lleva tus datos con pulsos de luz.",
    "Si se cortaran todos, cada continente quedaría como una isla. Llamadas, pagos y servicios en la nube de otros países dejarían de andar.",
    "Y los satélites no alcanzarían para reemplazarlos.",
    "No es tan teórico: cuando se cortaron cables en el Mar Rojo, el tráfico entre Europa, Asia y Medio Oriente tuvo que dar la vuelta por otras rutas.",
    "Por eso hoy los cables submarinos son un tema de seguridad nacional... y de geopolítica.",
    "¿Sabías que internet estaba bajo el agua? Seguí a GeoQuark.",
]
NUMS = {"99%": "noventa y nueve por ciento", "500": "quinientos"}
HL = {"cortaran", "cables", "mar?", "99%", "satélites:", "500", "manguera,", "luz.", "isla.", "Llamadas,", "pagos", "nube", "reemplazarlos.", "Mar", "Rojo,", "vuelta", "seguridad", "nacional...", "geopolítica.", "agua?", "GeoQuark."}

P = dict(NY=(-74, 40.5), COR=(-5.5, 50.1), VA=(-76, 36.9), BIL=(-3, 43.4), FOR=(-38.5, -3.7), SIN=(-8.9, 37.9), LT=(-56.7, -36.5), RIO=(-43.2, -22.9),
         MIA=(-80.2, 25.8), LA=(-118.2, 34), TOK=(139.8, 35), ORE=(-124, 45), MAR=(5.4, 43.3), SUE=(32.5, 30), JED=(39.2, 21.5), DJI=(43.1, 11.6),
         MUM=(72.8, 19), SGP=(103.8, 1.3), HK=(114.2, 22.3), CPT=(18.4, -33.9), LAG=(3.4, 6.4), LIS=(-9.1, 38.7), SYD=(151.2, -33.8), HNL=(-158, 21.3), LUA=(13.2, -8.8))
ROUTES = [("NY", "COR"), ("VA", "BIL"), ("FOR", "SIN"), ("LT", "RIO"), ("RIO", "FOR"), ("FOR", "MIA"), ("LA", "TOK"), ("ORE", "TOK"), ("MAR", "SUE"), ("SUE", "JED"),
          ("JED", "DJI"), ("DJI", "MUM"), ("MUM", "SGP"), ("SGP", "HK"), ("HK", "TOK"), ("CPT", "LAG"), ("LAG", "LIS"), ("SYD", "HNL"), ("HNL", "LA"), ("FOR", "LUA"), ("NY", "LIS"), ("MIA", "NY")]
RED_SEA = {("SUE", "JED"), ("JED", "DJI")}


def gc(a, b, n=48):
    def v(lon, lat):
        lo, la = math.radians(lon), math.radians(lat); return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])
    p, q = v(*a), v(*b); om = math.acos(np.clip(p @ q, -1, 1)); out = []
    for u in np.linspace(0, 1, n):
        r = (math.sin((1 - u) * om) * p + math.sin(u * om) * q) / math.sin(om)
        out.append((math.degrees(math.atan2(r[1], r[0])), math.degrees(math.asin(np.clip(r[2], -1, 1)))))
    return out
PATHS = [(r, gc(P[r[0]], P[r[1]])) for r in ROUTES]
AROUND = gc(P["MAR"], P["LIS"], 20) + gc(P["LIS"], P["LAG"], 30) + gc(P["LAG"], P["CPT"], 30) + gc(P["CPT"], (55, -20), 30) + gc((55, -20), P["MUM"], 30)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.3, 0.35, 0.35, 0.3, 0.35, 0.35, 0.35])
S = tl.starts; TOTAL = tl.total
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1640, size=64)
gq.enable_fx(tl, W, H, caps, seed=22)
BG = gq.background(W, H, seed=52, nebula=(0.05, 0.25, 0.4))
G = gq.Globe(700, lat0=18, light=(-0.45, 0.45, 0.77), borders=0.35)
CUT = S[3] + 0.6


def key(t, keys):
    for (t0, z0), (t1, z1) in zip(keys[:-1], keys[1:]):
        if t0 <= t < t1: return z0 + (z1 - z0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1]


def lonc_at(t): return key(t, [(0, -35), (S[2], -10), (S[3], -20), (S[5] - 0.2, 0), (S[5] + 1.2, 38), (S[6] - 0.2, 38), (S[6] + 1.2, 20), (TOTAL, 35)])
def zoom_at(t): return key(t, [(0, 0.5), (1.6, 0.95), (S[5] - 0.2, 0.95), (S[5] + 1.2, 1.45), (S[6] - 0.2, 1.45), (S[6] + 1.2, 0.95), (TOTAL, 0.95)])


def poly(ctx, pts, sc, lonc, upto=1.0):
    n = max(2, int(len(pts) * upto)); ctx.new_path(); pen = False
    for lon, lat in pts[:n]:
        dx, dy, z = G.project(lon, lat, lonc); x, y = CX + dx * sc, CY + dy * sc
        if z <= 0.02: pen = False; continue
        (ctx.line_to if pen else ctx.move_to)(x, y); pen = True


def at(pts, u, sc, lonc):
    i = min(len(pts) - 1, int(u * (len(pts) - 1))); dx, dy, z = G.project(*pts[i], lonc); return CX + dx * sc, CY + dy * sc, z


def frame(t):
    arr = BG.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
    sc, lonc = zoom_at(t), lonc_at(t)
    dim = 0.55 * ease(prog(t, CUT, CUT + 0.6)) * (1 - ease(prog(t, S[5] - 0.4, S[5])))
    glow(ctx, CX, CY, 700 * sc * 0.95, 700 * sc * 1.3, (0.2, 0.7, 1.0), 0.35)
    gq.paint_globe(ctx, G, CX, CY, lonc, scale=sc, cloud_drift=t * 0.0005)
    if dim > 0: ctx.set_source_rgba(0.0, 0.0, 0.03, dim); ctx.paint()
    # cables
    grow = ease(prog(t, 0.6, 3.2))
    cut = ease(prog(t, CUT, CUT + 0.5)) * (1 - ease(prog(t, S[5] - 0.4, S[5])))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, (r, pts) in enumerate(PATHS):
        u = clampu = min(1, max(0, grow * 1.4 - i * 0.02))
        if u <= 0: continue
        redsea = r in RED_SEA and S[5] + 1.0 <= t < S[6]
        col = RED if (cut > 0.5 or redsea) else TEAL
        a = 1 - 0.7 * cut
        for wdt, al in ((12, 0.18), (4, 0.95)):
            poly(ctx, pts, sc, lonc, u); ctx.set_source_rgba(*col, al * a); ctx.set_line_width(wdt * (1.3 if sc > 1.5 else 1)); ctx.stroke()
        if cut < 0.5 and not redsea:
            for j in range(2):
                x, y, z = at(pts, ((t * 0.35 + i * 0.13 + j * 0.5) % 1) * u, sc, lonc)
                if z > 0.02: glow(ctx, x, y, 0, 16, (0.8, 1, 1), 0.9)
        if cut > 0:
            x, y, z = at(pts, 0.5, sc, lonc)
            if z > 0.05:
                k = cut; ctx.set_source_rgba(*RED, k); ctx.set_line_width(6)
                ctx.move_to(x - 14, y - 14); ctx.line_to(x + 14, y + 14); ctx.move_to(x + 14, y - 14); ctx.line_to(x - 14, y + 14); ctx.stroke()
    # 99% / 500
    if S[1] <= t < S[2]:
        k = eout(prog(t, S[1] + 1.0, S[1] + 1.5)) * (1 - ease(prog(t, S[2] - 0.3, S[2])))
        v = 99 * ease(prog(t, S[1] + 1.0, S[1] + 3.2))
        text(ctx, f"{int(v)}%", W / 2, 1330, 170, (*TEAL, k))
        chip(ctx, "DEL TRÁFICO ENTRE CONTINENTES", W / 2, 1410, 30, TEAL, alpha=k)
        ks = eout(prog(t, S[1] + 5.0, S[1] + 5.5)) * (1 - ease(prog(t, S[2] - 0.3, S[2])))
        chip(ctx, "~500 CABLES", W / 2, 1480, 40, YELLOW, alpha=ks)
    # corte transversal del cable
    if S[2] <= t < S[3]:
        k = eout(prog(t, S[2] + 0.2, S[2] + 0.7)) * (1 - ease(prog(t, S[3] - 0.3, S[3])))
        ctx.set_source_rgba(0.01, 0.02, 0.05, 0.8 * k); ctx.paint()
        cx, cy = W / 2, 900
        for r_, col, lab in ((250, (0.15, 0.17, 0.2), "PROTECCIÓN"), (190, (0.55, 0.45, 0.3), "ACERO"), (130, (0.75, 0.55, 0.25), "COBRE"), (80, (0.3, 0.33, 0.4), "")):
            ctx.new_path(); ctx.arc(cx, cy, r_ * (0.7 + 0.3 * k), 0, 2 * math.pi); ctx.set_source_rgba(*col, k); ctx.fill()
        for j in range(8):
            a = j * math.pi / 4 + t * 0.3; x, y = cx + 42 * math.cos(a), cy + 42 * math.sin(a)
            pul = 0.5 + 0.5 * math.sin(t * 9 + j * 1.7)
            glow(ctx, x, y, 0, 30, (0.6, 1, 1), k * (0.5 + 0.5 * pul)); ctx.new_path(); ctx.arc(x, y, 8, 0, 2 * math.pi); ctx.set_source_rgba(0.85, 1, 1, k); ctx.fill()
        for j, (lab, yy) in enumerate((("FIBRA ÓPTICA", 900), ("COBRE", 900 - 110), ("ACERO", 900 - 165), ("PROTECCIÓN", 900 - 225))):
            kj = eout(prog(t, S[2] + 1.0 + j * 0.4, S[2] + 1.4 + j * 0.4)) * k
            ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.6 * kj); ctx.set_line_width(2); ctx.move_to(cx + (50 if j == 0 else 0), yy); ctx.line_to(cx + 300, yy); ctx.stroke()
            chip(ctx, lab, cx + 300, yy, 26, TEAL if j == 0 else (0.9, 0.9, 0.95), alpha=kj, anchor="l")
        kh = eout(prog(t, S[2] + 1.0, S[2] + 1.5)) * k
        text(ctx, "~ grosor de una manguera", W / 2, 1260, 48, (1, 1, 1, kh), font=gq.FONT2)
    # islas
    if S[3] <= t < S[4]:
        k = eout(prog(t, S[3] + 3.0, S[3] + 3.4)) * (1 - ease(prog(t, S[4] - 0.3, S[4])))
        for j, lab in enumerate(("SIN LLAMADAS", "SIN PAGOS", "SIN NUBE")):
            kj = eout(prog(t, S[3] + 3.6 + j * 0.7, S[3] + 4.0 + j * 0.7)) * k
            chip(ctx, lab, W / 2, 1300 + j * 72, 38, RED, alpha=kj)
    # satélites
    if S[4] <= t < S[5]:
        k = eout(prog(t, S[4] + 0.2, S[4] + 0.6)) * (1 - ease(prog(t, S[5] - 0.3, S[5])))
        for j in range(6):
            a = t * 0.8 + j * math.pi / 3; x, y = CX + 760 * math.cos(a) * 0.62, CY + 760 * math.sin(a) * 0.62 * 0.45 - 40
            ctx.save(); ctx.translate(x, y); ctx.rotate(a)
            ctx.set_source_rgba(0.85, 0.88, 0.95, k); ctx.rectangle(-10, -10, 20, 20); ctx.fill()
            ctx.set_source_rgba(0.3, 0.55, 1, k); ctx.rectangle(-36, -6, 22, 12); ctx.fill(); ctx.rectangle(14, -6, 22, 12); ctx.fill(); ctx.restore()
        text(ctx, "NO ALCANZAN", W / 2, 1380, 90, (*RED, eout(prog(t, S[4] + 1.0, S[4] + 1.4)) * k))
    # Mar Rojo
    if S[5] <= t < S[6]:
        k = eout(prog(t, S[5] + 1.2, S[5] + 1.6)) * (1 - ease(prog(t, S[6] - 0.3, S[6])))
        dx, dy, z = G.project(38.5, 20.5, lonc_at(t)); x, y = CX + dx * sc, CY + dy * sc
        glow(ctx, x, y, 0, 120, (1, 0.3, 0.25), 0.6 * k)
        ctx.new_path(); ctx.set_source_rgba(*RED, k); ctx.set_line_width(5); ctx.arc(x, y, 60 + 8 * math.sin(t * 5), 0, 2 * math.pi); ctx.stroke()
        chip(ctx, "MAR ROJO", x + 80, y - 80, 34, RED, alpha=k, anchor="l")
        kr = ease(prog(t, S[5] + 3.5, S[5] + 6.5)) * k
        if kr > 0:
            poly(ctx, AROUND, sc, lonc, kr); ctx.set_source_rgba(*YELLOW, 0.95 * k); ctx.set_line_width(6); ctx.set_dash([18, 12], -t * 60); ctx.stroke(); ctx.set_dash([])
    rk.bands(ctx)
    rk.headline(ctx, "¿Y SI SE CORTAN", 0.1, S[1], t, YELLOW, 96, 250)
    rk.headline(ctx, "LOS CABLES DEL MAR?", 0.25, S[1], t, WHITE, 86, 360)
    rk.headline(ctx, "INTERNET VA BAJO EL AGUA", S[1], S[2], t, TEAL, 72, 300)
    rk.headline(ctx, "ASÍ ES POR DENTRO", S[2], S[3], t, WHITE, 90, 300)
    rk.headline(ctx, "TODO CORTADO", S[3], S[4], t, RED, 100, 300, sub="cada continente, una isla")
    rk.headline(ctx, "¿Y LOS SATÉLITES?", S[4], S[5], t, WHITE, 92, 300)
    rk.headline(ctx, "YA PASÓ", S[5], S[6], t, YELLOW, 110, 300, sub="cortes en el Mar Rojo")
    rk.headline(ctx, "SEGURIDAD NACIONAL", S[6], S[7], t, TEAL, 84, 300, sub="la nueva geopolítica")
    gq.end_card(ctx, t, S[7] + 1.3, W, H, cy=930)
    caps.draw(ctx, t, W)
    rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    rk.run(frame, tl, OUT, "cables", "Si se cortaran los cables submarinos",
           [("whoosh", 0.0, 0.25), ("ding", S[1] + 1.0, 0.2), ("pop", S[2] + 1.0, 0.3), ("boom", CUT, 0.5), ("pop", S[3] + 3.6, 0.25), ("ding", S[5] + 1.2, 0.2), ("whoosh", S[6] + 0.1, 0.3)],
           style="electro", seed=122,
           stills=[2.5, S[1] + 3.5, S[2] + 3.0, S[3] + 4.5, S[4] + 1.5, S[5] + 6.0, S[6] + 2.0, S[7] + 2.5])
