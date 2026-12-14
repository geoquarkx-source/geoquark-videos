"""Reel 14/12/2026 — El Canal de Panamá se queda sin agua.
Paleta "selva y sequía": verde selva, turquesa agua, amarillo sol, terracota (alerta), fondo verde-petróleo con curvas de nivel.
Apertura: PREGUNTA EN PANTALLA sobre una escena 3D en corte (esclusa que se vacía al mar). Mezcla 3D (modelo nuevo
tools/3d/models/canal.js: escalera de esclusas, barco, carga, valle del río Indio) con 2D (globo, mapa de Panamá, grilla de barcos,
pantalla dividida). Transiciones: barrido diagonal turquesa/amarillo. Música base afro."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text, chip, glow, WHITE
from script import SPOKEN, DISPLAY, NUMS, HL

OUT = HERE
W, H = rk.W, rk.H
WATER = (0.22, 0.80, 0.88); SUN = (1.0, 0.80, 0.22); TERRA = (0.95, 0.45, 0.26); JUNGLE = (0.40, 0.80, 0.40)
CREAM = (1.0, 0.96, 0.88); INK = (0.03, 0.08, 0.09)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.3] * (len(SPOKEN) - 1), tail=1.8)
S = tl.starts; D = tl.durs; TOTAL = tl.total
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1585, size=64, box=SUN)
gq.enable_fx(tl, W, H, caps, seed=52, flash=0.2)

# ---------------------------------------------------------------- escena 3D
P = dict(desc=[[0.2, S[1] - 0.4], [S[3] + 0.15, S[3] + 2.5]], asc=[S[2] - 0.25, S[3] - 0.15],
         cargo=[S[6] + 1.6, S[6] + 4.2], lakeDrop=[S[6] + 0.3, S[6] + 3.0, 0.4],
         valley=[S[7] + 1.0, S[7] + 2.3, S[7] + 4.2, S[7] + 6.4, S[7] + 8.6])
CUT = 'cut'
P["cam"] = [
    [0, -7.5, 2.0, 8.0, -8.0, 0.9, 0], [S[1], -12.5, 3.2, 10.5, -8.2, 0.8, 0],
    [S[2] - 0.25, -14.0, 5.2, 10.0, -3.0, 1.2, 0, CUT], [S[3] - 0.05, -4.5, 6.0, 12.0, 2.0, 2.0, -1],
    [S[3] - 0.05, -17.5, 3.4, 9.5, -9.0, 0.6, 0, CUT], [S[4], -18.5, 4.4, 12.5, -8.5, 0.6, 0],
    [S[6] - 0.05, 5.8, 4.7, 6.6, 1.0, 3.0, 0, CUT], [S[7] - 0.05, 4.3, 4.3, 5.0, 1.0, 3.2, 0],
    [S[7] - 0.05, 53.5, 12.5, 9.5, 60.0, 0.0, -6.0, CUT], [S[8], 51.5, 10.0, 12.5, 60.0, 0.6, -6.0],
    [S[9] - 0.05, 43.0, 10.0, 17.0, 60.0, 1.0, -6.0, CUT], [TOTAL + 0.1, 41.0, 11.0, 19.0, 60.0, 1.0, -6.0]]
SC = gq3d.SceneClip("canal", TOTAL + 0.1, W, H, P)
IS3D = lambda t: t < S[1] or S[2] <= t < S[4] or S[6] <= t < S[8] or t >= S[9]

# ---------------------------------------------------------------- fondo 2D: verde petróleo con curvas de nivel
def make_bg():
    yy = np.linspace(0, 1, H + 200)[:, None]
    base = np.array((0.09, 0.13, 0.03), np.float32)[None, None] * (1 - yy[..., None]) + np.array((0.05, 0.07, 0.01), np.float32)[None, None] * yy[..., None]
    base = np.broadcast_to(base, (H + 200, W + 200, 3)).copy()  # BGR
    rng = np.random.default_rng(7); n = np.zeros((H + 200, W + 200), np.float32)
    for o, a in ((6, 1), (12, .5), (24, .25)):
        sm = rng.random((o * 2, o)).astype(np.float32); n += cv2.resize(sm, (W + 200, H + 200), interpolation=cv2.INTER_CUBIC) * a
    lv = (n * 9) % 1.0; lines = np.exp(-((lv - 0.5) ** 2) / 0.0009)
    base += lines[..., None] * np.array((0.20, 0.26, 0.10), np.float32) * 0.55
    g = np.exp(-(((np.arange(W + 200) - 600)[None] / 700.0) ** 2 + ((np.arange(H + 200) - 800)[:, None] / 900.0) ** 2))
    base += g[..., None] * np.array((0.10, 0.12, 0.02), np.float32)
    out = np.zeros((H + 200, W + 200, 4), np.uint8); out[..., :3] = np.clip(base * 255, 0, 255); out[..., 3] = 255
    return out
BG = make_bg()

def bg2d(t):
    ox = int(100 + 60 * math.sin(t * 0.25)); oy = int(100 + 60 * math.cos(t * 0.2))
    return np.ascontiguousarray(BG[oy:oy + H, ox:ox + W])

# ---------------------------------------------------------------- helpers
def stext(ctx, s, x, y, size, col, a=1.0, font=None, anchor="c"):
    text(ctx, s, x, y, size, (*col, a), font=font or gq.FONT, anchor=anchor)

def pill(ctx, s, x, y, size, fill, fg=INK, a=1.0):
    chip(ctx, s, x, y, size, fill, fg=fg, alpha=a)

def pop_k(t, a, b=None, d=0.35):
    k = eout(prog(t, a, a + d))
    if b is not None: k *= 1 - ease(prog(t, b - 0.25, b))
    return k

def bounce(t, a):
    u = t - a
    if u < 0: return 0.02
    return 1 + 0.25 * math.exp(-u * 7) * math.sin(u * 22) if u > 0.12 else max(0.02, eout(u / 0.12))

def scaled(ctx, x, y, s, fn):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.translate(-x, -y); fn(); ctx.restore()

def wipe(ctx, t, tc):
    u = (t - (tc - 0.22)) / 0.44
    if not (0 <= u <= 1): return
    for off, col in ((0.0, WATER), (0.12, SUN)):
        v = ease(min(1, max(0, (u - off) / 0.88)))
        x = W + 900 - v * (W + 2200)
        ctx.new_path(); ctx.move_to(x, -50); ctx.line_to(x + 700, -50); ctx.line_to(x + 300, H + 50); ctx.line_to(x - 400, H + 50); ctx.close_path()
        ctx.set_source_rgba(*col, 1); ctx.fill()

def ship_icon(ctx, x, y, s, col, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-40, 0); ctx.line_to(44, 0); ctx.line_to(34, 16); ctx.line_to(-34, 16); ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill()
    for i in range(4):
        gq.rrect(ctx, -22 + i * 13, -12, 11, 11, 2); ctx.set_source_rgba(*col, a * 0.75); ctx.fill()
    gq.rrect(ctx, -36, -20, 10, 20, 2); ctx.set_source_rgba(*col, a); ctx.fill()
    ctx.restore()

def person(ctx, x, y, s, col, a=1.0, fill=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, c in ((1.0, (0.25, 0.3, 0.3)), (fill, col)):
        if k <= 0: continue
        ctx.save(); ctx.rectangle(-40, 60 - 125 * k, 80, 125 * k); ctx.clip()
        ctx.new_path(); ctx.arc(0, -40, 17, 0, 6.2832); ctx.set_source_rgba(*c, a); ctx.fill()
        gq.rrect(ctx, -26, -18, 52, 76, 22); ctx.set_source_rgba(*c, a); ctx.fill(); ctx.restore()
    ctx.restore()

def drop_icon(ctx, x, y, s, col, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.new_path()
    ctx.move_to(0, -40); ctx.curve_to(18, -14, 30, 4, 30, 18); ctx.curve_to(30, 36, 16, 46, 0, 46); ctx.curve_to(-16, 46, -30, 36, -30, 18); ctx.curve_to(-30, 4, -18, -14, 0, -40)
    ctx.set_source_rgba(*col, a); ctx.fill(); ctx.restore()

def house_icon(ctx, x, y, s, col, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.new_path()
    ctx.move_to(-34, -4); ctx.line_to(0, -36); ctx.line_to(34, -4); ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill()
    ctx.rectangle(-24, -6, 48, 38); ctx.fill(); ctx.rectangle(-7, 12, 14, 20); ctx.set_source_rgba(*INK, a); ctx.fill(); ctx.restore()

def sun_icon(ctx, x, y, r, t, a=1.0):
    glow(ctx, x, y, r * 0.8, r * 2.4, SUN, 0.35 * a)
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.6)
    for i in range(12):
        ctx.save(); ctx.rotate(i * math.pi / 6); gq.rrect(ctx, r * 1.2, -7, r * 0.5, 14, 7); ctx.set_source_rgba(*SUN, a); ctx.fill(); ctx.restore()
    ctx.restore(); ctx.new_path(); ctx.arc(x, y, r, 0, 6.2832); ctx.set_source_rgba(*SUN, a); ctx.fill()

# ---------------------------------------------------------------- globo y mapa
GLB = gq.Globe(470, lat0=14, light=(-0.4, 0.5, 0.77), borders=0.5)
M_PAN = gq.country_mask(isos=["PAN"]); GLB.add_overlay(M_PAN, (0.3, 0.85, 1.0)[::-1], 0.9)
WORLD = gq._world()
def poly(iso):
    g = WORLD[WORLD.iso_a3 == iso].geometry.iloc[0]
    return [np.array(p.exterior.coords) for p in ([g] if g.geom_type == "Polygon" else g.geoms)]
PAN, CRI, COL = poly("PAN"), poly("CRI"), poly("COL")
MLON, MLAT, MS, MX0, MY0 = -80.1, 8.55, 165.0, 540, 960
def mp(lon, lat): return MX0 + (lon - MLON) * MS, MY0 - (lat - MLAT) * MS

def draw_poly(ctx, rings, col, a, dy=0):
    for r in rings:
        ctx.new_path()
        for i, (lo, la) in enumerate(r):
            x, y = mp(lo, la); (ctx.move_to if i == 0 else ctx.line_to)(x, y + dy)
        ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill()

# ---------------------------------------------------------------- segmentos 2D
def seg_globe(ctx, t):
    k = pop_k(t, S[1] - 0.1)
    u = eout(prog(t, S[1], S[1] + 1.6)); lonc = -20 + (-79.5 + 20) * u + 2 * math.sin(t * 0.3)
    cx, cy, sc = 540, 1020, 0.85 + 0.25 * u
    gq.paint_globe(ctx, GLB, cx, cy, lonc, scale=sc, alpha=k, cloud_drift=t * 0.0006)
    px, py, z = GLB.project(-79.7, 9.0, lonc); px, py = cx + px * sc, cy + py * sc
    if z > 0:
        for i in range(3):
            ph = (t * 0.8 + i / 3) % 1
            ctx.new_path(); ctx.arc(px, py, 14 + ph * 90, 0, 6.2832); ctx.set_source_rgba(*SUN, (1 - ph) * k); ctx.set_line_width(5); ctx.stroke()
        # rutas que salen del canal
        for (lo, la), col in (((-125, 30), TERRA), ((-40, 33), WATER), ((-110, -5), TERRA), ((-55, 15), WATER)):
            qx, qy, qz = GLB.project(lo, la, lonc); qx, qy = cx + qx * sc, cy + qy * sc
            r = eout(prog(t, S[1] + 1.2, S[1] + 2.2))
            if r <= 0: continue
            mx, my = (px + qx) / 2, (py + qy) / 2 - 120
            ctx.new_path(); ctx.set_dash([18, 12], -t * 60); ctx.set_line_width(6); ctx.set_source_rgba(*col, 0.9 * k * r)
            ctx.move_to(px, py); ctx.curve_to(px + (mx - px) * r, py + (my - py) * r, mx + (qx - mx) * r, my + (qy - my) * r, px + (qx - px) * r, py + (qy - py) * r); ctx.stroke(); ctx.set_dash([])
        ctx.new_path(); ctx.arc(px, py, 12, 0, 6.2832); ctx.set_source_rgba(*SUN, k); ctx.fill()
        kk = pop_k(t, S[1] + 0.9)
        pill(ctx, "Canal de Panamá", px + 40, py - 60, 40, CREAM, a=kk * (1 - prog(t, S[1] + 3.2, S[1] + 3.5)))
    # 5 %
    kp = pop_k(t, S[1] + 0.6, S[1] + 3.6)
    if kp > 0:
        v = 5 * eout(prog(t, S[1] + 0.6, S[1] + 1.8))
        scaled(ctx, 540, 330, bounce(t, S[1] + 0.6), lambda: stext(ctx, f"≈{v:.0f}%", 540, 380, 190, SUN, kp))
        stext(ctx, "del comercio marítimo mundial", 540, 460, 50, CREAM, kp, font=gq.FONT2)
    # tarjeta noviembre
    t1 = S[1] + 3.0
    kc = eout(prog(t, t1, t1 + 0.3))
    if kc > 0:
        ctx.set_source_rgba(0.01, 0.03, 0.02, 0.55 * kc); ctx.paint()
        ctx.save(); ctx.translate(540, 900 - (1 - kc) * 900); ctx.rotate(-0.06 * (1 - kc) + 0.015 * math.sin((t - t1) * 3) * math.exp(-(t - t1) * 2))
        gq.rrect(ctx, -330, -300, 660, 600, 40); ctx.set_source_rgba(*CREAM, 1); ctx.fill()
        ctx.save(); gq.rrect(ctx, -330, -300, 660, 150, 40); ctx.clip(); ctx.rectangle(-330, -300, 660, 150); ctx.set_source_rgba(*TERRA, 1); ctx.fill(); ctx.restore()
        for xx in (-200, 200):
            gq.rrect(ctx, xx - 14, -330, 28, 70, 14); ctx.set_source_rgba(0.2, 0.2, 0.2, 1); ctx.fill()
        stext(ctx, "NOVIEMBRE 2026", 0, -205, 62, (1, 1, 1))
        sun_icon(ctx, 0, -10, 70, t)
        stext(ctx, "EL MES MÁS SECO", 0, 170, 66, INK)
        stext(ctx, "de la historia del Canal", 0, 232, 42, (0.25, 0.25, 0.25), font=gq.FONT2)
        ctx.restore()
        stext(ctx, "Fuente: Autoridad del Canal de Panamá (2/12/2026)", 540, 1290, 30, CREAM, 0.8 * kc, font=gq.FONT2)

def seg_map(ctx, t):
    a0 = S[4]; k = pop_k(t, a0 - 0.05)
    sc = 0.94 + 0.06 * eout(prog(t, a0, a0 + 3.5))
    ctx.save(); ctx.translate(540, 960); ctx.scale(sc, sc); ctx.translate(-540, -960)
    draw_poly(ctx, CRI, (0.16, 0.24, 0.12), k); draw_poly(ctx, COL, (0.16, 0.24, 0.12), k)
    draw_poly(ctx, PAN, (0.10, 0.25, 0.10), k, dy=22)
    draw_poly(ctx, PAN, JUNGLE, k)
    # lagos
    pulse = 0.5 + 0.5 * math.sin(t * 5)
    for lo, la, rx, ry, nm, dx, dy in ((-79.93, 9.17, 0.20, 0.10, "Lago Gatún", -250, -150), (-79.58, 9.25, 0.08, 0.05, "Lago Alhajuela", 170, -170)):
        x, y = mp(lo, la)
        glow(ctx, x, y, 20, 110, WATER, (0.4 + 0.3 * pulse) * k)
        ctx.save(); ctx.translate(x, y); ctx.scale(rx * MS, ry * MS); ctx.new_path(); ctx.arc(0, 0, 1, 0, 6.2832); ctx.restore()
        ctx.set_source_rgba(*WATER, k); ctx.fill()
        kl = pop_k(t, a0 + 0.3)
        ctx.new_path(); ctx.move_to(x, y); ctx.line_to(x + dx * 0.6, y + dy); ctx.set_source_rgba(1, 1, 1, 0.8 * kl); ctx.set_line_width(3); ctx.stroke()
        pill(ctx, nm, x + dx * 0.6, y + dy - 10, 36, CREAM, a=kl)
    # canal
    pts = [mp(*p) for p in ((-79.92, 9.38), (-79.93, 9.2), (-79.75, 9.1), (-79.6, 8.98), (-79.53, 8.9))]
    ctx.new_path(); [(ctx.move_to if i == 0 else ctx.line_to)(*p) for i, p in enumerate(pts)]
    ctx.set_dash([10, 8], -t * 40); ctx.set_source_rgba(1, 1, 1, 0.9 * k); ctx.set_line_width(5); ctx.stroke(); ctx.set_dash([])
    # ciudades y gotas que viajan
    for (lo, la, nm, dx) in ((-79.52, 8.98, "Ciudad de Panamá", 150), (-79.9, 9.36, "Colón", -150)):
        x, y = mp(lo, la); kc = pop_k(t, a0 + 0.8)
        ctx.new_path(); ctx.arc(x, y, 12 * kc, 0, 6.2832); ctx.set_source_rgba(*SUN, k); ctx.fill()
        stext(ctx, nm, x + dx, y + (55 if dx > 0 else 10), 32, CREAM, kc, font=gq.FONT2)
        lx, ly = mp(-79.93, 9.17)
        for i in range(5):
            ph = (t * 0.7 + i / 5) % 1
            if t < a0 + 0.8: continue
            drop_icon(ctx, lx + (x - lx) * ph, ly + (y - ly) * ph - math.sin(ph * 3.14) * 50, 0.32, WATER, kc * math.sin(ph * 3.14))
    ctx.restore()
    # personas: más de la mitad
    kp = pop_k(t, a0 + 0.2)
    stext(ctx, "+ DE LA MITAD", 540, 330, 112, WATER, kp)
    stext(ctx, "de Panamá toma agua de estos lagos", 540, 405, 44, CREAM, kp, font=gq.FONT2)
    for i in range(10):
        kk = eout(prog(t, a0 + 0.4 + i * 0.07, a0 + 0.7 + i * 0.07))
        f = 1.0 if i < 5 else (0.35 * eout(prog(t, a0 + 1.6, a0 + 2.2)) if i == 5 else 0.0)
        f = min(f, eout(prog(t, a0 + 0.9 + i * 0.1, a0 + 1.4 + i * 0.1))) if i < 5 else f
        person(ctx, 135 + i * 90, 1340 + (1 - kk) * 40, 0.7, WATER, kk, fill=f)
    stext(ctx, "Fuente: La Prensa (Panamá) / ACP", 540, 1445, 28, CREAM, 0.7 * kp, font=gq.FONT2)

def seg_ships(ctx, t):
    a0 = S[5]; tcut = S[5] + D[5] * 0.86
    kt = pop_k(t, a0)
    pill(ctx, "SEQUÍA 2023", 540, 290, 56, TERRA, fg=(1, 1, 1), a=kt)
    sun_icon(ctx, 900, 230, 36, t, 0.9 * kt)
    n = 36 if t < tcut else int(round(36 - 12 * eout(prog(t, tcut, tcut + 0.6))))
    scaled(ctx, 540, 430, bounce(t, tcut) if t > tcut else 1, lambda: stext(ctx, f"{n}", 540, 470, 150, SUN if t < tcut else TERRA, kt))
    stext(ctx, "barcos por día", 540, 545, 46, CREAM, kt, font=gq.FONT2)
    for i in range(36):
        r, c = divmod(i, 6); x, y = 170 + c * 148, 700 + r * 118
        kk = eout(prog(t, a0 + 0.2 + i * 0.03, a0 + 0.5 + i * 0.03))
        gone = i >= 24
        if gone and t > tcut:
            u = prog(t, tcut + (i - 24) * 0.04, tcut + 0.9 + (i - 24) * 0.04)
            col = TERRA; y += 900 * u * u; x += (i % 3 - 1) * 60 * u
            ctx.save(); ctx.translate(x, y); ctx.rotate(u * (1.5 if i % 2 else -1.5)); ship_icon(ctx, 0, 0, 1.2, col, kk * (1 - u)); ctx.restore()
        else:
            ship_icon(ctx, x, y + (1 - kk) * 50, 1.2, WATER if not (gone and t > tcut - 0.6) else TERRA, kk)
    kf = pop_k(t, tcut + 0.4)
    pill(ctx, "−12 cruces por día", 540, 1450, 48, TERRA, fg=(1, 1, 1), a=kf)

def seg_split(ctx, t):
    a0 = S[8]; b0 = S[8] + D[8] * 0.47
    kl = eout(prog(t, a0, a0 + 0.45)); kr = eout(prog(t, b0, b0 + 0.45))
    # izquierda (canal), entra desde la izquierda
    ctx.save(); ctx.translate(-(1 - kl) * 900, 0)
    ctx.new_path(); ctx.move_to(0, 0); ctx.line_to(640, 0); ctx.line_to(440, H); ctx.line_to(0, H); ctx.close_path()
    ctx.set_source_rgba(0.04, 0.30, 0.34, 0.95); ctx.fill()
    drop_icon(ctx, 270, 700, 2.4, WATER); stext(ctx, "EL CANAL", 270, 470, 74, (1, 1, 1))
    stext(ctx, "agua por", 270, 960, 52, CREAM, font=gq.FONT2); stext(ctx, "50 años", 270, 1060, 100, WATER)
    stext(ctx, "(ACP)", 270, 1130, 34, CREAM, 0.8, font=gq.FONT2)
    ctx.restore()
    ctx.save(); ctx.translate((1 - kr) * 1000, 0)
    ctx.new_path(); ctx.move_to(660, 0); ctx.line_to(W, 0); ctx.line_to(W, H); ctx.line_to(460, H); ctx.close_path()
    ctx.set_source_rgba(0.36, 0.13, 0.06, 0.95); ctx.fill()
    house_icon(ctx, 820, 720, 2.6, TERRA); stext(ctx, "CAMPESINOS", 800, 470, 64, (1, 1, 1))
    stext(ctx, "perder", 800, 960, 52, CREAM, font=gq.FONT2); stext(ctx, "su tierra", 800, 1060, 84, TERRA)
    stext(ctx, "(Coordinadora Campesina)", 790, 1130, 30, CREAM, 0.8, font=gq.FONT2)
    ctx.restore()
    if kr > 0.5:
        kv = pop_k(t, b0 + 0.3)
        ctx.new_path(); ctx.arc(550, 830, 70 * kv, 0, 6.2832); ctx.set_source_rgba(*SUN, 1); ctx.fill()
        stext(ctx, "VS", 550, 855, 60 * kv + 1, INK)

# ---------------------------------------------------------------- capas sobre el 3D
def over_hook(ctx, t):
    k1 = pop_k(t, 0.05, S[0] + D[0] * 0.6)
    if k1 > 0:
        scaled(ctx, 540, 300, bounce(t, 0.05), lambda: (stext(ctx, "¿CUÁNTA AGUA", 540, 270, 96, (1, 1, 1), k1),
                                                       stext(ctx, "GASTA UN BARCO?", 540, 380, 96, SUN, k1)))
    tn = S[0] + D[0] * 0.62
    k2 = pop_k(t, tn)
    if k2 > 0:
        v = 190e6 * eout(prog(t, tn, tn + 1.3))
        gq.rrect(ctx, 60, 190, 960, 300, 40); ctx.set_source_rgba(0.02, 0.1, 0.12, 0.6 * k2); ctx.fill()
        scaled(ctx, 540, 320, bounce(t, tn + 1.3) if t > tn + 1.3 else 1, lambda: stext(ctx, gq.fmt(v), 540, 345, 128, SUN, k2))
        stext(ctx, "LITROS DE AGUA DULCE", 540, 430, 52, (1, 1, 1), k2)
        kp = pop_k(t, tn + 1.4)
        if kp > 0:
            pill(ctx, "≈ 76 piletas olímpicas", 540, 560, 48, WATER, a=kp)
    rk.callout(ctx, *SC.anchor(t, "barco")[:2], "barco bajando", pop_k(t, 1.0, S[0] + 2.6), col=SUN, side=-1, dx=80, dy=-260)

def over_asc(ctx, t):
    a0 = S[2]
    xb, yb, vb = SC.anchor(t, "base"); xt, yt, vt = SC.anchor(t, "tope")
    kr = pop_k(t, a0 + 2.0)
    if kr > 0 and vb and vt:
        g = eout(prog(t, a0 + 2.0, a0 + 3.0)); ye = yb + (yt - yb) * g
        ctx.new_path(); ctx.move_to(xb, yb); ctx.line_to(xt, ye); ctx.set_source_rgba(*SUN, kr); ctx.set_line_width(8); ctx.stroke()
        for yy in (yb, ye):
            ctx.new_path(); ctx.move_to(xb - 26, yy); ctx.line_to(xb + 26, yy); ctx.stroke()
        pill(ctx, "26 m", xb - 100, (yb + ye) / 2, 54, SUN, a=kr)
    x, y, v = SC.anchor(t, "lago")
    if v: rk.callout(ctx, x, y, "lago Gatún", pop_k(t, a0 + 3.2), col=WATER, side=-1, dx=60, dy=-220)
    kt = pop_k(t, a0 + 0.1)
    stext(ctx, "UNA ESCALERA", 540, 280, 92, (1, 1, 1), kt); stext(ctx, "DE AGUA", 540, 380, 92, WATER, kt)

def over_desc(ctx, t):
    a0 = S[3]
    x, y, v = SC.anchor(t, "mar")
    if v: rk.callout(ctx, x, y, "al mar", pop_k(t, a0 + 0.6), col=WATER, side=1, dx=120, dy=-260)
    k = pop_k(t, a0 + 0.3)
    if k > 0:
        scaled(ctx, 540, 320, bounce(t, a0 + 0.3), lambda: pill(ctx, "−190 millones de litros", 540, 320, 62, TERRA, fg=(1, 1, 1), a=k))
        stext(ctx, "en cada cruce", 540, 420, 48, (1, 1, 1), k)

def over_cargo(ctx, t):
    a0 = S[6]
    k = pop_k(t, a0 + 0.2)
    ctx.save(); ctx.translate((1 - k) * 700, 0)
    gq.rrect(ctx, 250, 190, 580, 220, 34); ctx.set_source_rgba(*CREAM, k); ctx.fill()
    ctx.save(); gq.rrect(ctx, 250, 190, 580, 70, 34); ctx.clip(); ctx.rectangle(250, 190, 580, 70); ctx.set_source_rgba(*TERRA, k); ctx.fill(); ctx.restore()
    stext(ctx, "DESDE EL", 540, 243, 44, (1, 1, 1), k); stext(ctx, "27 DIC 2026", 540, 360, 92, INK, k)
    ctx.restore()
    k2 = pop_k(t, a0 + 1.2)
    pill(ctx, "calado máximo: 49 pies (14,9 m)", 540, 480, 40, SUN, a=k2)
    x, y, v = SC.anchor(t, "calado")
    if v: rk.callout(ctx, x, y, "menos carga", pop_k(t, a0 + 2.4), col=TERRA, side=-1, dx=260, dy=-110)

def over_valley(ctx, t):
    a0 = S[7]
    k = pop_k(t, a0 + 0.2)
    ctx.save(); ctx.translate(-(1 - k) * 700, 0)
    gq.rrect(ctx, 60, 200, 520, 130, 30); ctx.set_source_rgba(0.04, 0.3, 0.34, 0.92 * k); ctx.fill()
    stext(ctx, "RÍO INDIO", 320, 278, 70, (1, 1, 1), k)
    stext(ctx, "nuevo lago · obra desde 2028", 320, 370, 36, CREAM, k, font=gq.FONT2)
    ctx.restore()
    x, y, v = SC.anchor(t, "presa")
    if v: rk.callout(ctx, x, y, "presa", pop_k(t, a0 + 1.2, a0 + 4.2), col=SUN, side=-1, dx=120, dy=-140)
    tm = a0 + D[7] * 0.5
    km = pop_k(t, tm)
    if km > 0:
        v = 1500 * eout(prog(t, tm, tm + 1.0))
        gq.rrect(ctx, 140, 1200, 800, 140, 36); ctx.set_source_rgba(0.02, 0.06, 0.06, 0.75 * km); ctx.fill()
        scaled(ctx, 540, 1270, bounce(t, tm), lambda: stext(ctx, f"US$ {gq.fmt(v)} millones", 540, 1300, 76, SUN, km))
    tf = a0 + D[7] * 0.74
    kf = pop_k(t, tf)
    if kf > 0:
        gq.rrect(ctx, 610, 410, 410, 120, 30); ctx.set_source_rgba(*CREAM, kf); ctx.fill()
        house_icon(ctx, 680, 478, 0.9, TERRA, kf); stext(ctx, "550 familias", 850, 490, 46, INK, kf)

def over_end(ctx, t):
    a0 = S[9]
    ctx.set_source_rgba(0.01, 0.05, 0.05, 0.55); ctx.paint()
    k = pop_k(t, a0 + 0.05)
    scaled(ctx, 540, 700, bounce(t, a0 + 0.05), lambda: (stext(ctx, "¿VALE", 540, 690, 150, (1, 1, 1), k), stext(ctx, "LA PENA?", 540, 840, 150, SUN, k)))
    kb = pop_k(t, a0 + 1.0)
    if kb > 0:
        ctx.save(); ctx.translate(540, 1110); ctx.scale(kb, kb)
        gq.rrect(ctx, -380, -80, 760, 150, 75); ctx.set_source_rgba(*CREAM, 1); ctx.fill()
        ctx.new_path(); ctx.move_to(-200, 60); ctx.line_to(-250, 130); ctx.line_to(-140, 66); ctx.fill()
        stext(ctx, "TE LEO EN LOS COMENTARIOS", 0, 14, 46, INK)
        ctx.restore()

# ---------------------------------------------------------------- cuadro
def frame(t):
    if IS3D(t): arr = SC.frame_bgra(t)
    else: arr = bg2d(t)
    if t >= S[9]:
        arr = cv2.GaussianBlur(arr, (0, 0), 9)
    sf = gq.surface(arr); ctx = cairo.Context(sf)
    if t < S[1]: over_hook(ctx, t)
    elif t < S[2]: seg_globe(ctx, t)
    elif t < S[3]: over_asc(ctx, t)
    elif t < S[4]: over_desc(ctx, t)
    elif t < S[5]: seg_map(ctx, t)
    elif t < S[6]: seg_ships(ctx, t)
    elif t < S[7]: over_cargo(ctx, t)
    elif t < S[8]: over_valley(ctx, t)
    elif t < S[9]: seg_split(ctx, t)
    else: over_end(ctx, t)
    # banda inferior suave para los subtítulos
    g = cairo.LinearGradient(0, 1400, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.5, 0.0, 0.03, 0.03, 0.55); g.add_color_stop_rgba(1, 0, 0.02, 0.02, 0.75)
    ctx.set_source(g); ctx.rectangle(0, 1400, W, H - 1400); ctx.fill()
    rk.watermark(ctx)
    tend = S[9] + 2.3
    gq.end_card(ctx, t, tend, W, H, cy=930)
    if t < tend: caps.draw(ctx, t, W)
    for i in (1, 2, 4, 5, 6, 7, 8, 9): wipe(ctx, t, S[i] - 0.12)
    rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    tn = S[0] + D[0] * 0.62
    rk.run(frame, tl, OUT, "canal", "El Canal de Panamá se queda sin agua",
           [("ding", tn + 1.3, 0.22), ("pop", tn + 1.4, 0.25), ("pop", S[1] + 0.6, 0.25), ("boom", S[1] + 3.0, 0.3),
            ("pop", S[2] + 2.0, 0.2), ("ding", S[2] + 3.0, 0.2), ("pop", S[3] + 0.3, 0.25), ("pop", S[4] + 0.3, 0.2),
            ("pop", S[5] + 0.1, 0.2), ("boom", S[5] + D[5] * 0.86, 0.25), ("pop", S[6] + 0.2, 0.25), ("pop", S[6] + 1.2, 0.2),
            ("whoosh", S[6] + 1.6, 0.2), ("pop", S[7] + 0.2, 0.2), ("ding", S[7] + D[7] * 0.5 + 1.0, 0.2), ("whoosh", S[7] + D[7] * 0.74, 0.25),
            ("pop", S[8] + D[8] * 0.47, 0.25), ("pop", S[9] + 1.0, 0.25)],
           style="afro", seed=152,
           stills=[1.0, S[0] + 4.6, S[1] + 2.2, S[1] + 4.6, S[2] + 1.8, S[2] + 4.3, S[3] + 1.5, S[4] + 2.5,
                   S[5] + 1.5, S[5] + 4.9, S[6] + 2.0, S[6] + 4.3, S[7] + 3.0, S[7] + 7.5, S[8] + 3.5, S[9] + 1.5])
