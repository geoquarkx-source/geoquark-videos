import sys, math, os
sys.path.insert(0, "/home/claude/geoquark-videos/tools")
import numpy as np, cairocffi as cairo
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text, chip, WHITE

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
ORANGE = (1, 0.62, 0.2); CYAN = (0.35, 0.82, 1.0)
SPOKEN = [
    "Un submarino es, básicamente, una botella que se llena de agua.",
    "Mirá. Tiene un casco resistente, y a los costados, unos tanques enormes. Se llaman tanques de lastre.",
    "Cuando están llenos de aire, el submarino pesa menos que el agua que desplaza. Y flota.",
    "Para sumergirse, abre unas válvulas. Entra agua, sale el aire, y se vuelve más pesado que el agua. Entonces baja.",
    "Para volver a subir, sopla aire comprimido dentro de los tanques. El agua sale, y el submarino sube.",
    "Y para moverse con precisión, usa estas aletas, como las alas de un avión.",
    "Así, un submarino nuclear puede quedarse escondido en el océano durante meses.",
    "¿Te animarías a vivir ahí adentro? Te leo en los comentarios. Seguí a GeoCuark.",
]
DISPLAY = [
    "Un submarino es básicamente una botella que se llena de agua",
    "Mirá: un casco resistente y a los costados tanques enormes. Se llaman tanques de lastre",
    "Llenos de aire, pesa menos que el agua que desplaza. Y flota",
    "Para sumergirse abre válvulas. Entra agua, sale el aire, pesa más que el agua. Y baja",
    "Para subir, sopla aire comprimido en los tanques. El agua sale y sube",
    "Para moverse con precisión usa aletas, como las alas de un avión",
    "Así un submarino nuclear puede esconderse en el océano durante meses",
    "¿Te animarías a vivir ahí adentro? Te leo en los comentarios",
]
HL = {"submarino", "botella", "agua", "casco", "lastre", "aire,", "aire", "flota", "válvulas.", "agua,", "baja", "comprimido", "sube", "aletas,", "avión", "nuclear", "meses", "animarías", "comentarios"}

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.35] * (len(SPOKEN) - 1))
S = tl.starts; TOTAL = tl.total
caps = rk.top_captions(tl, DISPLAY, HL, y=300, size=88)
gq.enable_fx(tl, W, H, None, seed=31)
P = dict(build0=0.5, fill0=S[3] + 1.2, fill1=S[3] + 4.5, blow0=S[4] + 1.5, blow1=S[4] + 4.5, fins0=S[5] + 0.8, end=TOTAL)
P["cam"] = [[0, 16, 7, 0.9, 2.2], [S[1], 7.2, 3.6, 0.55, 2.9], [S[2] + 0.5, 6.4, 3.2, 1.05, 2.9], [S[3], 10, 4.2, 0.25, 2.2],
            [S[4], 8.5, 3.4, -0.35, 2.0], [S[5], 6.3, 3.2, 0.75, 2.6], [S[6], 12, 6.2, 1.2, 2.2], [TOTAL, 15, 7.5, 1.5, 2.2]]
SC = gq3d.SceneClip("submarino", TOTAL + 0.1, W, H, P)


def frame(t):
    arr = SC.frame_bgra(t); sf = gq.surface(arr); ctx = cairo.Context(sf)
    # etiquetas pegadas a la escena
    def lab(name, txt, a, b, col=ORANGE, side=1, dx=170, dy=-160):
        k = eout(prog(t, a, a + 0.35)) * (1 - ease(prog(t, b - 0.3, b)))
        x, y, vis = SC.anchor(t, name)
        if vis: rk.callout(ctx, x, y, txt, k, col=col, side=side, dx=dx, dy=dy)
    lab("casco", "casco resistente", S[1] + 0.9, S[1] + 4.0, CYAN, side=1)
    lab("tanque", "tanques de lastre", S[1] + 3.6, S[2] + 2.5, ORANGE, side=-1, dy=170)
    lab("tanque", "agua", S[3] + 2.0, S[3] + tl.durs[3], CYAN, side=-1, dy=170)
    lab("aire", "aire comprimido", S[4] + 0.6, S[4] + tl.durs[4], ORANGE, side=1, dy=-190)
    lab("aletas", "aletas", S[5] + 1.0, S[5] + tl.durs[5], ORANGE, side=1, dy=150)
    # medidor simple de "pesa más / pesa menos"
    if S[2] <= t < S[5]:
        fill = ease(prog(t, P["fill0"], P["fill1"])) * (1 - ease(prog(t, P["blow0"], P["blow1"])))
        k = eout(prog(t, S[2] + 0.3, S[2] + 0.7)) * (1 - ease(prog(t, S[5] - 0.3, S[5])))
        bx, by, bw, bh = 80, 1260, 52, 300
        gq.rrect(ctx, bx, by, bw, bh, 26); ctx.set_source_rgba(0.1, 0.12, 0.16, 0.8 * k); ctx.fill()
        hh = (bh - 12) * (0.15 + 0.85 * fill)
        gq.rrect(ctx, bx + 6, by + bh - 6 - hh, bw - 12, hh, 20); ctx.set_source_rgba(0.25, 0.65, 1, k); ctx.fill()
        text(ctx, "agua" if fill > 0.5 else "aire", bx + bw / 2, by - 22, 34, (1, 1, 1, k), font=gq.FONT2)
    rk.watermark(ctx)
    gq.end_card(ctx, t, S[7] + 2.2, W, H, cy=930)
    if t < S[7] + 2.2: caps.draw(ctx, t, W)
    rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    rk.run(frame, tl, OUT, "submarino", "Un submarino es una botella que se llena de agua",
           [("pop", S[1] + 0.9, 0.25), ("pop", S[1] + 3.6, 0.25), ("whoosh", P["fill0"], 0.3), ("whoosh", P["blow0"], 0.35), ("ding", S[5] + 1.0, 0.2), ("boom", S[6] + 0.2, 0.3)],
           style="lofi", seed=131,
           stills=[1.0, S[1] + 3.0, S[1] + 5.0, S[2] + 2.0, S[3] + 4.0, S[4] + 3.0, S[5] + 2.0, S[6] + 2.0])
