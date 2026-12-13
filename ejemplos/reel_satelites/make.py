import sys, math, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import numpy as np, cairocffi as cairo
import gq
from gq import ease, eout, prog, clamp, text, chip, glow, YELLOW, CYAN, WHITE, RED

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920; CX, CY = 540, 1000; R = 330
SPOKEN = [
    "¿Por qué los satélites no se caen? Spoiler: sí se caen. Todo el tiempo.",
    "Imaginá un cañón en la cima de una montaña altísima.",
    "Si disparás despacio, la bala cae cerca. Más fuerte, cae más lejos.",
    "Pero si la disparás a unos veintiocho mil kilómetros por hora, el suelo se curva tan rápido como cae la bala... y nunca lo toca.",
    "Eso es una órbita: caer, y caer, sin llegar nunca.",
    "La Estación Espacial lo hace a unos cuatrocientos kilómetros de altura, y da una vuelta cada noventa minutos. Sus astronautas ven dieciséis amaneceres por día.",
    "Y flotan, no porque no haya gravedad, sino porque están cayendo junto con la estación.",
    "Seguí a GeoCuark, para más ciencia y geopolítica.",
]
CAPS = [
    [("¿Por qué los satélites", None), ("no se caen?", None), ("Spoiler: sí se caen.", None), ("Todo el tiempo.", None)],
    [("Imaginá un cañón", None), ("en la cima de una", None), ("montaña altísima.", None)],
    [("Si disparás despacio,", None), ("la bala cae cerca.", None), ("Más fuerte,", None), ("cae más lejos.", None)],
    [("Pero si la disparás", None), ("a unos 28.000 km/h,", "a unos veintiocho mil kilómetros por hora,"), ("el suelo se curva", None), ("tan rápido como", None), ("cae la bala...", None), ("y nunca lo toca.", None)],
    [("Eso es una órbita:", None), ("caer, y caer,", None), ("sin llegar nunca.", None)],
    [("La Estación Espacial", None), ("lo hace a unos 400 km", "lo hace a unos cuatrocientos kilómetros"), ("de altura,", None), ("y da una vuelta", None), ("cada 90 minutos.", "cada noventa minutos."), ("Sus astronautas ven", None), ("16 amaneceres por día.", "dieciséis amaneceres por día.")],
    [("Y flotan, no porque", None), ("no haya gravedad,", None), ("sino porque están cayendo", None), ("junto con la estación.", None)],
    [("Seguí a GeoQuark", None), ("para más ciencia y geopolítica.", None)],
]
HL = {"satélites", "caen.", "tiempo.", "cañón", "montaña", "28.000", "km/h,", "nunca", "toca.", "órbita:", "400", "km", "90", "16", "amaneceres", "gravedad,", "cayendo", "GeoQuark", "ciencia", "geopolítica."}

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.4, 0.3, 0.3, 0.4, 0.4, 0.4, 0.4])
S = tl.starts; TOTAL = tl.total
caps = gq.Captions(tl, CAPS, HL, y=1640)
BG = gq.background(W, H, seed=9)
G = gq.Globe(R, lat0=20, light=(-0.85, 0.2, 0.5), borders=0.2)

# Newton's cannon trajectories
R0 = R + 110
GM = 1.0
def traj(f):
    vc = math.sqrt(GM / R0); x, y = 0.0, -R0; vx, vy = vc * f, 0.0; pts = [(x, y)]; dt = 0.4
    for _ in range(40000):
        r = math.hypot(x, y); ax, ay = -GM * x / r ** 3, -GM * y / r ** 3
        vx += ax * dt; vy += ay * dt; x += vx * dt; y += vy * dt; pts.append((x, y))
        if math.hypot(x, y) <= R + 2: break
        ang = math.atan2(x, -y)
        if f >= 1 and len(pts) > 100 and abs(ang) < 0.02: break
    return np.array(pts)
SHOTS = [(traj(0.45), S[2] + 0.3, 1.4), (traj(0.72), S[2] + 2.3, 2.0), (traj(1.0), S[3] + 2.0, 3.2)]

def draw_path(ctx, pts, k, col, width=5, trail=None):
    n = max(2, int(len(pts) * k)); p = pts[:n]
    start = 0 if trail is None else max(0, n - trail)
    ctx.set_line_width(width); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*col, 0.9); ctx.move_to(CX + p[start][0], CY + p[start][1])
    for q in p[start + 1::4]: ctx.line_to(CX + q[0], CY + q[1])
    ctx.line_to(CX + p[-1][0], CY + p[-1][1]); ctx.stroke()
    glow(ctx, CX + p[-1][0], CY + p[-1][1], 0, 26, (1, 0.9, 0.6), 0.9)
    ctx.set_source_rgb(1, 1, 0.95); ctx.arc(CX + p[-1][0], CY + p[-1][1], 9, 0, 2 * math.pi); ctx.fill()

def mountain(ctx, a):
    if a <= 0: return
    top = CY - R
    ctx.move_to(CX - 120, top + 30); ctx.line_to(CX - 18, top - 112); ctx.line_to(CX + 18, top - 112); ctx.line_to(CX + 120, top + 30); ctx.close_path()
    g = cairo.LinearGradient(0, top - 110, 0, top + 30); g.add_color_stop_rgba(0, 0.55, 0.5, 0.48, a); g.add_color_stop_rgba(1, 0.25, 0.22, 0.2, a)
    ctx.set_source(g); ctx.fill()
    ctx.move_to(CX - 40, top - 80); ctx.line_to(CX - 18, top - 112); ctx.line_to(CX + 18, top - 112); ctx.line_to(CX + 40, top - 80); ctx.close_path()
    ctx.set_source_rgba(0.95, 0.97, 1, a); ctx.fill()
    # cannon
    ctx.save(); ctx.translate(CX, top - 112); ctx.set_source_rgba(0.2, 0.22, 0.28, a)
    gq.rrect(ctx, -10, -26, 70, 22, 8); ctx.fill(); ctx.arc(0, -8, 14, 0, 2 * math.pi); ctx.fill(); ctx.restore()

def satellite(ctx, x, y, ang, sc=1.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(sc, sc)
    ctx.set_source_rgba(0.35, 0.6, 0.95, a); ctx.rectangle(-58, -10, 40, 20); ctx.fill(); ctx.rectangle(18, -10, 40, 20); ctx.fill()
    ctx.set_source_rgba(0.8, 0.85, 0.9, a); ctx.rectangle(-18, -2, 36, 4); ctx.fill()
    gq.rrect(ctx, -14, -12, 28, 24, 5); ctx.set_source_rgba(0.92, 0.92, 0.95, a); ctx.fill()
    ctx.restore()

def headline(ctx, s_, a, b, col=WHITE, size=92, y=300, sub=None, t=0):
    k = eout(prog(t, a, a + 0.35)) * (1 - ease(prog(t, b - 0.25, b)))
    if k <= 0: return
    text(ctx, s_, W / 2, y + (1 - k) * 30, size, (*col, k))
    if sub: text(ctx, sub, W / 2, y + 64, 38, (0.8, 0.85, 1, k * 0.9), font=gq.FONT2)

def frame(t):
    arr = BG.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
    lon = -70 + t * 1.5
    glow(ctx, CX, CY, R * 0.95, R * 1.3, (0.3, 0.6, 1.0), 0.4)
    gq.paint_globe(ctx, G, CX, CY, lon)
    # intro satellites orbiting
    if t < S[1] + 0.3:
        k = 1 - ease(prog(t, S[1] - 0.3, S[1] + 0.3))
        for j, (rr, sp, ph) in enumerate(((R + 90, 0.9, 0.0), (R + 160, 0.6, 2.2), (R + 230, 0.4, 4.0))):
            th = ph + t * sp
            ctx.set_source_rgba(0.6, 0.8, 1, 0.18 * k); ctx.set_line_width(2); ctx.arc(CX, CY, rr, 0, 2 * math.pi); ctx.stroke()
            satellite(ctx, CX + rr * math.cos(th), CY + rr * math.sin(th), th + math.pi / 2, 0.8, k)
    # mountain + shots
    ma = ease(prog(t, S[1] + 0.2, S[1] + 0.8)) * (1 - ease(prog(t, S[5] - 0.3, S[5] + 0.2)))
    mountain(ctx, ma)
    if S[1] <= t < S[5] + 0.2:
        for i, (pts, t0, dur) in enumerate(SHOTS):
            if t < t0: continue
            k = clamp((t - t0) / dur)
            fade = 1 - ease(prog(t, S[5] - 0.3, S[5] + 0.2))
            if i < 2:
                draw_path(ctx, pts, k, (1, 0.7, 0.3) if i == 0 else (1, 0.85, 0.4))
                if k >= 1:
                    p = pts[-1]; glow(ctx, CX + p[0], CY + p[1], 0, 40, (1, 0.5, 0.2), 0.8 * (1 - prog(t, t0 + dur, t0 + dur + 0.8)))
            else:
                laps = (t - t0) / dur
                kk = laps % 1.0
                trail = None if laps < 1 else int(len(pts) * 0.6)
                pts2 = pts if laps < 1 else np.vstack([pts[int(len(pts) * kk):], pts[:int(len(pts) * kk) + 1]])
                if laps < 1: draw_path(ctx, pts, kk, CYAN, 6)
                else:
                    ctx.set_source_rgba(*CYAN, 0.35 * fade); ctx.set_line_width(4); ctx.arc(CX, CY, R0, 0, 2 * math.pi); ctx.stroke()
                    q = pts[int(len(pts) * kk) % len(pts)]
                    glow(ctx, CX + q[0], CY + q[1], 0, 26, (0.6, 0.95, 1), 0.9 * fade); ctx.set_source_rgba(1, 1, 1, fade); ctx.arc(CX + q[0], CY + q[1], 9, 0, 2 * math.pi); ctx.fill()
                if laps < 1.2 and S[3] + 2.4 < t:
                    chip(ctx, "28.000 km/h", CX + 140, CY - R0 - 40, 36, CYAN, alpha=ease(prog(t, t0 + 0.2, t0 + 0.6)) * fade)
    # ISS section
    if t >= S[5] - 0.2:
        k = ease(prog(t, S[5], S[5] + 0.6)) * (1 - ease(prog(t, S[7] - 0.3, S[7])))
        ro = R + 60
        ctx.set_source_rgba(1, 1, 1, 0.3 * k); ctx.set_line_width(2); ctx.set_dash([8, 8]); ctx.arc(CX, CY, ro, 0, 2 * math.pi); ctx.stroke(); ctx.set_dash([])
        th = -math.pi / 2 + (t - S[5]) * 1.9
        sx, sy = CX + ro * math.cos(th), CY + ro * math.sin(th)
        lit = math.cos(th) < 0.15
        if not lit: glow(ctx, sx, sy, 0, 30, (0.4, 0.6, 1), 0.3 * k)
        else: glow(ctx, sx, sy, 0, 50, (1, 0.9, 0.6), 0.5 * k)
        satellite(ctx, sx, sy, th + math.pi / 2, 0.9, k)
        laps = (t - S[5]) * 1.9 / (2 * math.pi)
        sunrises = min(16, int(1 + laps * 16 / 2.0)) if t >= S[5] + 5.5 else int(laps + (1 if laps > 0.25 else 0))
        cards = [("ALTURA", "400", "km", CYAN, S[5] + 1.6), ("UNA VUELTA", "90", "min", YELLOW, S[5] + 4.0), ("AMANECERES", str(16 if t > S[5] + 7.6 else max(1, sunrises)), "por día", (1, 0.6, 0.35), S[5] + 6.8)]
        for i, (lab, val, unit, col, at) in enumerate(cards):
            kc = eout(prog(t, at, at + 0.4)) * k * (1 - ease(prog(t, S[6] - 0.3, S[6] + 0.1)))
            if kc <= 0: continue
            x0 = 40 + i * 340
            gq.rrect(ctx, x0, 170, 320, 210, 28); ctx.set_source_rgba(1, 1, 1, 0.07 * kc); ctx.fill_preserve()
            ctx.set_source_rgba(*col, 0.5 * kc); ctx.set_line_width(3); ctx.stroke()
            text(ctx, lab, x0 + 160, 225, 30, (0.8, 0.85, 1, kc), font=gq.FONT2, shadow=False)
            text(ctx, val, x0 + 160, 322, 92, (*col, kc))
            text(ctx, unit, x0 + 160, 362, 28, (0.8, 0.85, 1, kc * 0.8), font=gq.FONT2, shadow=False)
    # astronaut floating in falling cabin
    if S[6] - 0.2 <= t < S[7]:
        k = ease(prog(t, S[6], S[6] + 0.5)) * (1 - ease(prog(t, S[7] - 0.3, S[7])))
        bx, by = CX, 400 + (t - S[6]) * 14
        gq.rrect(ctx, bx - 200, by - 130, 400, 260, 40); ctx.set_source_rgba(0.08, 0.12, 0.22, 0.92 * k); ctx.fill_preserve()
        ctx.set_source_rgba(*CYAN, 0.7 * k); ctx.set_line_width(4); ctx.stroke()
        gq.figure(ctx, bx + 30 * math.sin(t * 1.3), by + 30 + 12 * math.sin(t * 2), 0.9, 0.6, 0.6 * math.sin(t * 0.9), k)
        for j in range(3):
            ctx.set_source_rgba(1, 1, 1, 0.4 * k); ctx.set_line_width(3)
            ctx.move_to(bx - 60 + j * 60, by + 150); ctx.line_to(bx - 60 + j * 60, by + 210); ctx.stroke()
        chip(ctx, "CAYENDO JUNTOS", bx, by - 170, 36, YELLOW, alpha=k)
    headline(ctx, "¿POR QUÉ NO SE CAEN?", 0.1, S[1], YELLOW, 84, 300, sub="spoiler: sí se caen", t=t)
    headline(ctx, "EL CAÑÓN DE NEWTON", S[1], S[3], WHITE, 84, 300, sub="una idea de Isaac Newton", t=t)
    headline(ctx, "VELOCIDAD ORBITAL", S[3], S[4], CYAN, 84, 300, t=t)
    headline(ctx, "ÓRBITA =", S[4], S[5], WHITE, 92, 260, t=t)
    headline(ctx, "CAER SIN LLEGAR", S[4] + 0.2, S[5], YELLOW, 92, 370, t=t)
    gq.end_card(ctx, t, S[7] - 0.1, W, H, cy=1000)
    caps.draw(ctx, t, W)
    fo = min(prog(t, 0, 0.3), 1 - prog(t, TOTAL - 0.5, TOTAL))
    if fo < 1:
        ctx.identity_matrix(); ctx.set_source_rgba(0, 0, 0, 1 - fo); ctx.paint()
    sf.flush(); return arr

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stills":
        import cv2
        ts = [float(x) for x in sys.argv[2:]] or [1.5, S[1] + 1.5, S[2] + 3.5, S[3] + 4.5, S[4] + 1.5, S[5] + 8, S[6] + 2, S[7] + 1.5]
        ims = [cv2.resize(frame(tt)[..., :3], (360, 640)) for tt in ts]
        cv2.imwrite(os.path.join(OUT, "sheet.jpg"), np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, 8, 4)]))
        print([round(x, 2) for x in tl.starts], round(TOTAL, 2))
    else:
        bounds = [0] + tl.starts[1:] + [TOTAL]
        files = gq.render(frame, W, H, TOTAL, bounds, OUT, "sat")
        gq.mix_audio(tl, os.path.join(OUT, "aud"), os.path.join(OUT, "mix.wav"),
                     sfx=[("whoosh", 0.0, 0.2), ("pop", SHOTS[0][1], 0.5), ("pop", SHOTS[1][1], 0.5), ("boom", SHOTS[0][1] + SHOTS[0][2], 0.25),
                          ("boom", SHOTS[1][1] + SHOTS[1][2], 0.25), ("pop", SHOTS[2][1], 0.6), ("whoosh", SHOTS[2][1] + 0.2, 0.3),
                          ("ding", S[5] + 1.6, 0.15), ("ding", S[5] + 4.0, 0.15), ("ding", S[5] + 6.8, 0.2), ("ding", S[7], 0.2)], seed=4)
        gq.assemble(files, os.path.join(OUT, "mix.wav"), os.path.join(OUT, "GeoQuark - Por que los satelites no se caen.mp4"))
        print("done", TOTAL)
