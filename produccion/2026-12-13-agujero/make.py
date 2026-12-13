import sys, math, os
sys.path.insert(0, "/home/claude/gqlib")
import numpy as np, cairocffi as cairo
import gq, reelkit as rk
from gq import ease, eout, prog, text, chip, glow, YELLOW, CYAN, WHITE

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = rk.W, rk.H; BX, BY = 540, 900
ORANGE = (1, 0.62, 0.25); RED = (1, 0.32, 0.28); PINK = (1, 0.45, 0.7)
SPOKEN = [
    "¿Qué te pasaría si cayeras en un agujero negro?",
    "Depende del tamaño. En uno chico, de unas diez veces la masa del Sol, la gravedad en tus pies sería muchísimo más fuerte que en tu cabeza.",
    "Esa diferencia te estiraría como un fideo. Los científicos lo llaman, literalmente, espaguetización.",
    "Pero en uno gigante, como Sagitario A, en el centro de nuestra galaxia, con la masa de unos cuatro millones de soles, podrías cruzar el horizonte sin sentir nada raro... al principio.",
    "Mientras tanto, alguien que te mire de lejos te vería ir cada vez más lento, más rojo... hasta quedar casi congelado en el borde, y desaparecer.",
    "Y adentro, todos los caminos van hacia un solo lugar: el centro. No hay vuelta atrás. Ni siquiera para la luz.",
    "¿Saltarías? Contame en los comentarios. Y seguí a GeoCuark.",
]
DISPLAY = [
    "¿Qué te pasaría si cayeras en un agujero negro?",
    "Depende del tamaño. En uno chico, de unas 10 veces la masa del Sol, la gravedad en tus pies sería muchísimo más fuerte que en tu cabeza.",
    "Esa diferencia te estiraría como un fideo. Los científicos lo llaman, literalmente, espaguetización.",
    "Pero en uno gigante, como Sagitario A*, en el centro de nuestra galaxia, con la masa de unos 4 millones de soles, podrías cruzar el horizonte sin sentir nada raro... al principio.",
    "Mientras tanto, alguien que te mire de lejos te vería ir cada vez más lento, más rojo... hasta quedar casi congelado en el borde, y desaparecer.",
    "Y adentro, todos los caminos van hacia un solo lugar: el centro. No hay vuelta atrás. Ni siquiera para la luz.",
    "¿Saltarías? Contame en los comentarios. Y seguí a GeoQuark.",
]
NUMS = {"10 veces": "diez veces", "4 millones": "cuatro millones", "A*,": "A,"}
HL = {"agujero", "negro?", "tamaño.", "10", "pies", "cabeza.", "fideo.", "espaguetización.", "gigante,", "Sagitario", "4", "millones", "horizonte", "lento,", "rojo...", "congelado", "centro.", "atrás.", "luz.", "¿Saltarías?", "GeoQuark."}

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.3, 0.35, 0.35, 0.35, 0.35, 0.4])
S = tl.starts; TOTAL = tl.total
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1640, size=64)
gq.enable_fx(tl, W, H, caps, seed=24)
BG = gq.background(W, H, seed=77, nebula=(0.35, 0.15, 0.4))
rng = np.random.default_rng(9)
SPECK = [(rng.uniform(1.15, 2.2), rng.uniform(0, 2 * math.pi), rng.uniform(0.5, 1.3)) for _ in range(140)]


def key(t, keys):
    for (t0, z0), (t1, z1) in zip(keys[:-1], keys[1:]):
        if t0 <= t < t1: return z0 + (z1 - z0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1]


def rad_at(t): return key(t, [(0, 60), (2.2, 150), (S[1], 150), (S[1] + 0.8, 95), (S[3] - 0.2, 95), (S[3] + 1.2, 260), (S[5] - 0.2, 260), (S[5] + 1.0, 200), (TOTAL, 200)])


def disk_half(ctx, r, t, front):
    a0, a1 = (0, math.pi) if front else (math.pi, 2 * math.pi)
    for j in range(14):
        rr = r * (1.25 + j * 0.075); al = 0.55 * (1 - j / 14)
        ctx.new_path(); ctx.save(); ctx.translate(BX, BY); ctx.scale(1, 0.22); ctx.arc(0, 0, rr, a0, a1); ctx.restore()
        ctx.set_source_rgba(1, 0.55 + 0.3 * (1 - j / 14), 0.25, al); ctx.set_line_width(r * 0.09); ctx.stroke()
    for (k, ph, s) in SPECK:
        a = (ph + t * s * 0.9) % (2 * math.pi)
        if (a < math.pi) != front: continue
        x, y = BX + math.cos(a) * r * k, BY + math.sin(a) * r * k * 0.22
        ctx.new_path(); ctx.arc(x, y, 2.5 + 2 * s, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.92, 0.75, 0.7); ctx.fill()


def black_hole(ctx, r, t):
    glow(ctx, BX, BY, r * 0.9, r * 3.2, ORANGE, 0.35)
    disk_half(ctx, r, t, False)
    for j in range(6):   # anillo de fotones / disco curvado por la gravedad
        ctx.new_path(); ctx.arc(BX, BY, r * (1.05 + j * 0.05), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 0.75, 0.4, 0.5 * (1 - j / 6)); ctx.set_line_width(r * 0.05); ctx.stroke()
    ctx.new_path(); ctx.arc(BX, BY, r, 0, 2 * math.pi); ctx.set_source_rgb(0, 0, 0); ctx.fill()
    disk_half(ctx, r, t, True)


def frame(t):
    arr = BG.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
    r = rad_at(t)
    black_hole(ctx, r, t)
    # 1: tirón diferente en pies y cabeza
    if S[1] <= t < S[2]:
        k = eout(prog(t, S[1] + 0.6, S[1] + 1.0)) * (1 - ease(prog(t, S[2] - 0.2, S[2])))
        fx, fy = BX, BY - 330
        gq.figure(ctx, fx, fy + 20, 1.6, 0.2, 0, k, (1, 0.95, 0.85))   # cabeza abajo: pies hacia arriba? cae de cabeza
        chip(ctx, "10 × SOL", BX, BY + 180, 34, ORANGE, alpha=k)
        ka = eout(prog(t, S[1] + 4.5, S[1] + 5.0)) * k
        for (yy, L, lab) in ((fy + 90, 170, "MUCHO MÁS FUERTE"), (fy - 95, 50, "MÁS DÉBIL")):
            ctx.new_path(); ctx.set_source_rgba(*RED, ka); ctx.set_line_width(8); ctx.move_to(fx + 110, yy - L / 2); ctx.line_to(fx + 110, yy + L / 2); ctx.stroke()
            ctx.move_to(fx + 92, yy + L / 2 - 16); ctx.line_to(fx + 110, yy + L / 2 + 4); ctx.line_to(fx + 128, yy + L / 2 - 16); ctx.stroke()
            chip(ctx, lab, fx + 150, yy, 26, RED, alpha=ka, anchor="l")
    # 2: espaguetización
    if S[2] <= t < S[3]:
        k = eout(prog(t, S[2] + 0.2, S[2] + 0.6)) * (1 - ease(prog(t, S[3] - 0.3, S[3])))
        st = 1 + 1.8 * ease(prog(t, S[2] + 0.5, S[2] + 3.5))
        fy = BY - 300 + 120 * ease(prog(t, S[2] + 0.5, S[3]))
        ctx.save(); ctx.translate(BX, fy); ctx.scale(1 / math.sqrt(st), st); ctx.translate(-BX, -fy)
        gq.figure(ctx, BX, fy, 1.4, 0.2, 0, k, (1, 0.9, 0.7)); ctx.restore()
        ks = eout(prog(t, S[2] + 3.4, S[2] + 3.8)) * k
        text(ctx, "ESPAGUETIZACIÓN", W / 2, 1380, 84, (*YELLOW, ks))
    # 3: supermasivo
    if S[3] <= t < S[4]:
        k = eout(prog(t, S[3] + 1.2, S[3] + 1.6)) * (1 - ease(prog(t, S[4] - 0.2, S[4])))
        chip(ctx, "SAGITARIO A* · 4 MILLONES DE SOLES", W / 2, BY + 340, 30, ORANGE, alpha=k)
        kh = eout(prog(t, S[3] + 6.0, S[3] + 6.5)) * k
        ctx.new_path(); ctx.set_source_rgba(*CYAN, kh); ctx.set_line_width(4); ctx.set_dash([14, 10], -t * 30); ctx.arc(BX, BY, r * 1.02, 0, 2 * math.pi); ctx.stroke(); ctx.set_dash([])
        chip(ctx, "HORIZONTE DE SUCESOS", W / 2, BY - r - 50, 30, CYAN, alpha=kh)
        u = ease(prog(t, S[3] + 2.0, S[4] - 0.3))
        gq.figure(ctx, BX + 330 - 330 * u, BY - 520 + 520 * u * 0.85, 0.9 - 0.4 * u, 0.6, -0.3 + u, k * (1 - 0.6 * ease(prog(u, 0.85, 1))), (1, 0.95, 0.85))
    # 4: visto desde lejos
    if S[4] <= t < S[5]:
        k = eout(prog(t, S[4] + 0.2, S[4] + 0.6)) * (1 - ease(prog(t, S[5] - 0.2, S[5])))
        u = 1 - math.exp(-(t - S[4]) * 0.9)
        red = ease(prog(t, S[4] + 1.0, S[4] + 6.0))
        fade_ = 1 - ease(prog(t, S[4] + 6.5, S[5] - 0.4))
        col = (1, 0.95 - 0.7 * red, 0.85 - 0.75 * red)
        gq.figure(ctx, BX + 260 - 120 * u, BY - 330 + 60 * u, 0.7, 0.6, 0.4, k * fade_, col)
        cx, cy, rc = 200, 520, 80
        ctx.new_path(); ctx.set_source_rgba(1, 1, 1, k); ctx.set_line_width(6); ctx.arc(cx, cy, rc, 0, 2 * math.pi); ctx.stroke()
        a = 6 * (1 - math.exp(-(t - S[4]) * 0.5)); ctx.set_source_rgba(*YELLOW, k); ctx.move_to(cx, cy); ctx.line_to(cx + math.sin(a) * rc * 0.8, cy - math.cos(a) * rc * 0.8); ctx.stroke()
        chip(ctx, "SU RELOJ, VISTO DE LEJOS", cx + 110, cy, 26, (1, 1, 1), alpha=k, anchor="l")
    # 5: todo va al centro
    if S[5] <= t < S[6]:
        k = eout(prog(t, S[5] + 0.3, S[5] + 0.8)) * (1 - ease(prog(t, S[6] - 0.2, S[6])))
        ctx.save(); ctx.new_path(); ctx.arc(BX, BY, r * 0.98, 0, 2 * math.pi); ctx.clip()
        for j in range(16):
            a = j * math.pi / 8 + t * 0.2; ph = ((t - S[5]) * 0.7 + j * 0.13) % 1
            x0, y0 = BX + math.cos(a) * r * (1 - ph * 0.9), BY + math.sin(a) * r * (1 - ph * 0.9)
            ctx.new_path(); ctx.set_source_rgba(1, 0.8, 0.5, k * (1 - ph)); ctx.set_line_width(4); ctx.move_to(x0, y0); ctx.line_to(x0 - math.cos(a) * 40, y0 - math.sin(a) * 40); ctx.stroke()
        glow(ctx, BX, BY, 0, 30, (1, 0.9, 0.7), k * (0.5 + 0.5 * math.sin(t * 6)))
        ctx.restore()
        kl = eout(prog(t, S[5] + 5.0, S[5] + 5.4)) * k
        text(ctx, "NI LA LUZ ESCAPA", W / 2, 1360, 80, (*YELLOW, kl))
    # 6: pregunta
    if t >= S[6]:
        k = eout(prog(t, S[6] + 0.2, S[6] + 0.6)) * (1 - ease(prog(t, S[6] + 3.0, S[6] + 3.4)))
        if k > 0:
            gq.rrect(ctx, W / 2 - 300, 1250, 600, 110, 55); ctx.set_source_rgba(1, 1, 1, k); ctx.fill()
            text(ctx, "¿SALTARÍAS? 👇" if False else "¿SALTARÍAS?", W / 2, 1322, 52, (0.05, 0.05, 0.1, k), shadow=False)
    rk.bands(ctx)
    rk.headline(ctx, "¿Y SI CAYERAS EN", 0.1, S[1], t, WHITE, 92, 250)
    rk.headline(ctx, "UN AGUJERO NEGRO?", 0.25, S[1], t, ORANGE, 92, 360)
    rk.headline(ctx, "UNO CHICO", S[1], S[2], t, ORANGE, 110, 300, sub="la gravedad tira distinto en cada parte")
    rk.headline(ctx, "TE ESTIRA", S[2], S[3], t, YELLOW, 110, 300, sub="como un fideo")
    rk.headline(ctx, "UNO GIGANTE", S[3], S[4], t, CYAN, 110, 300, sub="el del centro de la Vía Láctea")
    rk.headline(ctx, "DESDE AFUERA", S[4], S[5], t, PINK, 104, 300, sub="el tiempo se estira")
    rk.headline(ctx, "SIN SALIDA", S[5], S[6], t, RED, 110, 300)
    gq.end_card(ctx, t, S[6] + 3.2, W, H, cy=930)
    caps.draw(ctx, t, W)
    rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    rk.run(frame, tl, OUT, "agujero", "Si cayeras en un agujero negro",
           [("whoosh", 0.0, 0.3), ("boom", 1.6, 0.35), ("pop", S[1] + 4.5, 0.3), ("riser", S[2] + 0.5, 0.2), ("ding", S[2] + 3.4, 0.2), ("boom", S[3] + 0.3, 0.35), ("ding", S[5] + 5.0, 0.2)],
           style="synthwave", seed=124,
           stills=[2.0, S[1] + 5.5, S[2] + 3.8, S[3] + 7.0, S[4] + 4.0, S[5] + 5.5, S[6] + 1.5, S[6] + 4.5])
