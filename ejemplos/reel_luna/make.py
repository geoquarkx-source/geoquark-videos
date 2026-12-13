import sys, math, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import numpy as np, cairocffi as cairo
import gq
from gq import ease, eout, prog, clamp, text, chip, glow, YELLOW, CYAN, WHITE, RED

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920; CX, CY = 540, 930
SPOKEN = [
    "¿Qué pasaría si mañana... la Luna desapareciera?",
    "Lo primero que notarías: las noches serían mucho más oscuras.",
    "Después, el mar. La Luna es la que más tira de los océanos. Sin ella, solo quedarían las mareas del Sol, menos de la mitad de fuertes.",
    "Pero lo más grave tarda más en llegar: la Luna estabiliza la inclinación de la Tierra.",
    "Sin ella, a lo largo de millones de años, el eje podría tambalearse muchísimo... y con él, las estaciones y el clima.",
    "Así que sí: esa piedra en el cielo nos cuida más de lo que pensás.",
    "Seguí a GeoCuark, para más ciencia y geopolítica.",
]
CAPS = [
    [("¿Qué pasaría si mañana...", None), ("la Luna desapareciera?", None)],
    [("Lo primero que notarías:", None), ("las noches serían", None), ("mucho más oscuras.", None)],
    [("Después, el mar.", None), ("La Luna es la que más", None), ("tira de los océanos.", None), ("Sin ella, solo quedarían", None), ("las mareas del Sol,", None), ("menos de la mitad de fuertes.", None)],
    [("Pero lo más grave", None), ("tarda más en llegar:", None), ("la Luna estabiliza", None), ("la inclinación de la Tierra.", None)],
    [("Sin ella, a lo largo", None), ("de millones de años,", None), ("el eje podría", None), ("tambalearse muchísimo...", None), ("y con él, las estaciones", None), ("y el clima.", None)],
    [("Así que sí:", None), ("esa piedra en el cielo", None), ("nos cuida más", None), ("de lo que pensás.", None)],
    [("Seguí a GeoQuark", None), ("para más ciencia y geopolítica.", None)],
]
HL = {"Luna", "oscuras.", "mar.", "océanos.", "Sol,", "mitad", "inclinación", "Tierra.", "millones", "tambalearse", "clima.", "cuida", "GeoQuark", "ciencia", "geopolítica."}

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.6, 0.4, 0.4, 0.3, 0.4, 0.4])
S = tl.starts; TOTAL = tl.total
caps = gq.Captions(tl, CAPS, HL, y=1560)
BG = gq.background(W, H, seed=3)
G = gq.Globe(330, lat0=15, light=(-0.85, 0.15, 0.5), borders=0.25)
MOON = gq.Moon(64, light=(-0.85, 0.15, 0.5))
ORX, ORY = 470, 120

def moon_pos(t):
    th = 0.6 * t + 0.4
    return CX + ORX * math.cos(th), CY + ORY * math.sin(th), math.sin(th)

def headline(ctx, s_, a, b, col=WHITE, size=92, y=300, sub=None, t=0):
    k = eout(prog(t, a, a + 0.35)) * (1 - ease(prog(t, b - 0.25, b)))
    if k <= 0: return
    text(ctx, s_, W / 2, y + (1 - k) * 30, size, (*col, k))
    if sub: text(ctx, sub, W / 2, y + 64, 38, (0.8, 0.85, 1, k * 0.9), font=gq.FONT2)

def frame(t):
    arr = BG.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
    shake = 0
    if S[0] + 2.6 <= t < S[0] + 3.2: shake = 10 * (1 - (t - S[0] - 2.6) / 0.6)
    if shake: ctx.translate(math.sin(t * 90) * shake, math.cos(t * 77) * shake)
    lon = -40 + t * 2.0
    vanish = S[0] + 2.6
    # moon presence: gone after vanish, returns in line 5
    m_alpha = 1.0 if t < vanish else ease(prog(t, S[5], S[5] + 1.0))
    # tilt state
    tilt = 0.0
    if t >= S[3]:
        base = math.radians(23.4) * ease(prog(t, S[3] + 0.3, S[3] + 1.3))
        wob = 0.0
        if S[4] <= t < S[5] + 0.6:
            k = ease(prog(t, S[4], S[4] + 1.2)) * (1 - ease(prog(t, S[5], S[5] + 0.6)))
            wob = k * (0.55 * math.sin((t - S[4]) * 2.3) + 0.25 * math.sin((t - S[4]) * 5.1))
        tilt = base + wob
        if t >= S[5] + 0.6: tilt = math.radians(23.4)
    zoom = 1.0
    if S[1] <= t < S[2]:
        zoom = 1 + 0.25 * ease(prog(t, S[1], S[1] + 1.0)) * (1 - ease(prog(t, S[2] - 0.6, S[2])))
    mx, my, mz = moon_pos(t)
    # orbit line
    show_orbit = (t < vanish + 0.4) or t >= S[5]
    if show_orbit:
        oa = (1 - prog(t, vanish, vanish + 0.4)) if t < S[5] else ease(prog(t, S[5], S[5] + 1))
        ctx.save(); ctx.translate(CX, CY); ctx.scale(1, ORY / ORX); ctx.arc(0, 0, ORX, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.6, 0.8, 1, 0.25 * oa); ctx.set_line_width(2); ctx.stroke()
    if mz < 0 and m_alpha > 0: MOON.paint(ctx, mx, my, m_alpha)
    glow(ctx, CX, CY, 330 * 0.95 * zoom, 330 * 1.3 * zoom, (0.3, 0.6, 1.0), 0.4)
    # tides bulge (behind globe? drawn around globe as translucent ellipse)
    if S[2] <= t < S[3] + 0.3:
        ka = ease(prog(t, S[2] + 0.2, S[2] + 0.8)) * (1 - ease(prog(t, S[3] - 0.2, S[3] + 0.3)))
        shrink = ease(prog(t, S[2] + 3.6, S[2] + 5.2))
        ang = math.atan2(my - CY, mx - CX) * (1 - shrink) + math.pi * shrink  # toward moon -> toward sun (left)
        e = 0.22 * (1 - shrink) + 0.10 * shrink
        ctx.save(); ctx.translate(CX, CY); ctx.rotate(ang); ctx.scale(1 + e, 1 - e * 0.3)
        ctx.arc(0, 0, 340, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.3, 0.75, 1, 0.45 * ka); ctx.fill()
    ctx.save(); ctx.translate(CX, CY); ctx.rotate(tilt); ctx.translate(-CX, -CY)
    gq.paint_globe(ctx, G, CX, CY, lon, scale=zoom)
    if tilt != 0 or t >= S[3]:
        ka = ease(prog(t, S[3] + 0.2, S[3] + 0.8))
        ctx.set_source_rgba(*YELLOW, 0.95 * ka); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(CX, CY - 470); ctx.line_to(CX, CY + 470); ctx.stroke()
    ctx.restore()
    if t >= S[3]:
        ka = ease(prog(t, S[3] + 0.8, S[3] + 1.3)) * (1 - ease(prog(t, S[4] - 0.2, S[4] + 0.2)))
        if ka > 0:
            ctx.set_source_rgba(1, 1, 1, 0.5 * ka); ctx.set_line_width(3); ctx.set_dash([10, 10])
            ctx.move_to(CX, CY - 470); ctx.line_to(CX, CY + 470); ctx.stroke(); ctx.set_dash([])
            ctx.set_source_rgba(*YELLOW, ka); ctx.set_line_width(4); ctx.arc(CX, CY, 420, -math.pi / 2, -math.pi / 2 + math.radians(23.4)); ctx.stroke()
            chip(ctx, "23,4°", CX + 120, CY - 470, 40, YELLOW, alpha=ka)
        # ghost trails during wobble
        if S[4] <= t < S[5]:
            kk = ease(prog(t, S[4], S[4] + 1)) * (1 - ease(prog(t, S[5] - 0.4, S[5])))
            for j in range(1, 7):
                tt = t - j * 0.12
                w_ = 0.55 * math.sin((tt - S[4]) * 2.3) + 0.25 * math.sin((tt - S[4]) * 5.1)
                a_ = math.radians(23.4) + w_ * ease(prog(tt, S[4], S[4] + 1.2))
                ctx.set_source_rgba(1, 0.6, 0.3, 0.25 * kk * (1 - j / 7)); ctx.set_line_width(5)
                ctx.move_to(CX + 470 * math.sin(a_), CY - 470 * math.cos(a_)); ctx.line_to(CX - 470 * math.sin(a_), CY + 470 * math.cos(a_)); ctx.stroke()
    if mz >= 0 and m_alpha > 0: MOON.paint(ctx, mx, my, m_alpha)
    # vanish flash
    if vanish - 0.05 <= t < vanish + 0.9 and t < S[5]:
        k = prog(t, vanish, vanish + 0.9)
        glow(ctx, mx, my, 0, 60 + 260 * k, (1, 1, 0.9), 0.9 * (1 - k))
        rng = np.random.default_rng(4)
        for _ in range(40):
            a = rng.uniform(0, 2 * math.pi); sp = rng.uniform(80, 320)
            ctx.set_source_rgba(0.85, 0.85, 0.9, 1 - k); ctx.arc(mx + math.cos(a) * sp * k, my + math.sin(a) * sp * k, rng.uniform(2, 6), 0, 2 * math.pi); ctx.fill()
    # sun icon for tides
    if S[2] + 3.4 <= t < S[3] + 0.3:
        ka = ease(prog(t, S[2] + 3.4, S[2] + 4.0)) * (1 - ease(prog(t, S[3] - 0.2, S[3] + 0.3)))
        glow(ctx, 60, CY, 0, 160, (1, 0.8, 0.3), 0.9 * ka); glow(ctx, 60, CY, 0, 50, (1, 1, 0.85), ka)
        chip(ctx, "SOL", 90, CY + 120, 34, YELLOW, alpha=ka, anchor="l")
    # night: darken sky & show "no moonlight"
    # headlines
    headline(ctx, "¿Y SI LA LUNA", 0.1, vanish + 0.2, YELLOW, 100, 250, t=t)
    headline(ctx, "DESAPARECE?", 0.25, vanish + 0.2, YELLOW, 100, 360, t=t)
    headline(ctx, "PUF.", vanish + 0.1, S[1], WHITE, 120, 320, t=t)
    headline(ctx, "NOCHES MÁS OSCURAS", S[1], S[2], (0.7, 0.8, 1), 84, 300, sub="sin luz de Luna llena, nunca", t=t)
    if S[2] <= t < S[3]:
        k = eout(prog(t, S[2] + 0.2, S[2] + 0.6)) * (1 - ease(prog(t, S[3] - 0.25, S[3])))
        text(ctx, "MAREAS", W / 2, 250, 96, (*CYAN, k))
        for i, (lab, val, col, at) in enumerate((("Luna", 1.0, (0.85, 0.88, 0.95), S[2] + 1.0), ("Sol", 0.46, YELLOW, S[2] + 3.6))):
            kb = ease(prog(t, at, at + 0.8)) * k
            y = 320 + i * 70
            text(ctx, lab, 170, y + 14, 36, (1, 1, 1, k), anchor="r", font=gq.FONT2, shadow=False)
            gq.rrect(ctx, 190, y - 18, 680, 40, 20); ctx.set_source_rgba(1, 1, 1, 0.08 * k); ctx.fill()
            if kb > 0:
                gq.rrect(ctx, 190, y - 18, max(40, 680 * val * kb), 40, 20); ctx.set_source_rgba(*col, 0.95 * k); ctx.fill()
                text(ctx, f"{int(round(val * 100 * kb))}%", 190 + 680 * val * kb + 16, y + 14, 34, (*col, k), anchor="l", font=gq.FONT2, shadow=False)
    headline(ctx, "EL EJE DE LA TIERRA", S[3], S[4] + 0.1, YELLOW, 84, 300, sub="hoy, estable gracias a la Luna", t=t)
    headline(ctx, "SIN LUNA: CAOS", S[4], S[5], (1, 0.55, 0.35), 96, 300, sub="en escalas de millones de años", t=t)
    headline(ctx, "GRACIAS, LUNA", S[5], S[6], WHITE, 100, 300, t=t)
    if S[1] <= t < S[2]:  # darken overlay for night feel
        k = ease(prog(t, S[1] + 0.3, S[1] + 1.2)) * (1 - ease(prog(t, S[2] - 0.5, S[2])))
        ctx.save(); ctx.identity_matrix(); ctx.set_source_rgba(0, 0, 0.02, 0.3 * k); ctx.paint(); ctx.restore()
    gq.end_card(ctx, t, S[6] - 0.1, W, H, cy=930)
    caps.draw(ctx, t, W)
    fo = min(prog(t, 0, 0.3), 1 - prog(t, TOTAL - 0.5, TOTAL))
    if fo < 1:
        ctx.identity_matrix(); ctx.set_source_rgba(0, 0, 0, 1 - fo); ctx.paint()
    sf.flush(); return arr

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stills":
        import cv2
        ts = [float(x) for x in sys.argv[2:]] or [1.0, S[0] + 3.0, S[1] + 2, S[2] + 2, S[2] + 5.5, S[3] + 2.5, S[4] + 3, S[6] + 1.5]
        ims = []
        for tt in ts:
            a = frame(tt)[..., :3]; ims.append(cv2.resize(a, (360, 640)))
        rows = [np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]
        if len(rows) > 1 and rows[-1].shape != rows[0].shape:
            rows[-1] = np.hstack([rows[-1], np.zeros((640, rows[0].shape[1] - rows[-1].shape[1], 3), np.uint8)])
        cv2.imwrite(os.path.join(OUT, "sheet.jpg"), np.vstack(rows)); print([round(x, 2) for x in tl.starts], round(TOTAL, 2))
    else:
        bounds = [0] + tl.starts[1:] + [TOTAL]
        files = gq.render(frame, W, H, TOTAL, bounds, OUT, "luna")
        gq.mix_audio(tl, os.path.join(OUT, "aud"), os.path.join(OUT, "mix.wav"),
                     sfx=[("whoosh", 0.0, 0.2), ("boom", S[0] + 2.6, 0.6), ("whoosh", S[2] - 0.2, 0.2), ("ding", S[2] + 3.5, 0.15),
                          ("whoosh", S[4] - 0.2, 0.25), ("ding", S[5], 0.2), ("ding", S[6], 0.2)])
        gq.assemble(files, os.path.join(OUT, "mix.wav"), os.path.join(OUT, "GeoQuark - Si la Luna desapareciera.mp4"))
        print("done", TOTAL)
