"""Reel 14/12/2026 — ¿Qué pasaría si se derritiera todo el hielo del planeta?
Paleta "atardecer de deshielo": índigo profundo, coral, dorado, celeste hielo, lila.
Apertura: COLD OPEN 3D con medidor (el mar sube por una regla gigante en una ciudad de juguete y el nivel cuenta +0 → +65 m).
3D nuevo: tools/3d/models/deshielo.js (ciudad que se inunda + vaso con cubitos). 2D: mapa de Sudamérica que se inunda,
globo desde el sur con medidor apilado, gráfico 1993–2025, reloj de arena. Transición: ola que sube. Música base electro."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text, chip, glow, WHITE
from script import SPOKEN, DISPLAY, NUMS, HL

OUT = HERE
W, H = rk.W, rk.H
CORAL = (1.0, 0.42, 0.36); GOLD = (1.0, 0.80, 0.35); ICE = (0.62, 0.93, 1.0); SEA = (0.18, 0.62, 0.86)
LILAC = (0.80, 0.70, 0.98); CREAM = (1.0, 0.96, 0.90); INK = (0.06, 0.05, 0.16)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.3] * (len(SPOKEN) - 1), tail=1.8)
S = tl.starts; D = tl.durs; TOTAL = tl.total
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1590, size=64, box=ICE)
gq.enable_fx(tl, W, H, caps, seed=61, flash=0.18)

# ---------------------------------------------------------------- escena 3D
T_BAD = S[6] + D[6] * 0.62            # "La mala: ya empezó"
RISE_END = S[0] + D[0] - 0.15
P = dict(rise=[[0.35, RISE_END, 0.0, 6.5], [T_BAD - 0.06, T_BAD - 0.05, 0.0, 0.0], [T_BAD, S[7], 0.0, 0.18], [S[7], TOTAL, 0.18, 3.2]],
         melt=[S[4] + 1.3, S[4] + 4.4])
CUT = 'cut'
P["cam"] = [
    [0, -0.8, 0.75, 7.8, 1.0, 2.2, -1.6], [RISE_END + 0.2, 2.5, 9.6, 15.0, 1.4, 4.4, -2.0],
    [S[1] - 0.05, -2.2, 7.3, 3.6, 0.6, 5.8, -1.6, CUT], [S[2], -1.6, 7.9, 2.9, 0.6, 6.4, -1.6],
    [S[4] - 0.05, 83.2, 5.0, 6.2, 80, 1.4, 0, CUT], [S[5], 81.0, 4.3, 4.6, 80, 1.5, 0],
    [T_BAD - 0.05, -2.8, 0.9, 7.8, 0.6, 2.4, -2.0, CUT], [S[7], -1.0, 1.5, 9.4, 0.6, 3.0, -2.0],
    [TOTAL + 0.1, 3.0, 3.5, 13.5, 0.6, 3.6, -2.0]]
if os.environ.get("PREV"):
    import json; json.dump(dict(P=P, S=S, D=D, T_BAD=T_BAD, RISE_END=RISE_END, TOTAL=TOTAL), open("/tmp/claude-0/prev/p.json", "w")); sys.exit()
SC = gq3d.SceneClip("deshielo", TOTAL + 0.1, W, H, P)
IS3D = lambda t: t < S[2] or S[4] <= t < S[5] or t >= T_BAD

# ---------------------------------------------------------------- fondo 2D: índigo con líneas de agua
def make_bg():
    Hh, Ww = H + 200, W + 200
    yy = np.linspace(0, 1, Hh)[:, None, None]
    top = np.array((0.27, 0.10, 0.12), np.float32); bot = np.array((0.12, 0.03, 0.05), np.float32)  # BGR
    base = np.broadcast_to(top * (1 - yy) + bot * yy, (Hh, Ww, 3)).copy()
    xs = np.arange(Ww)[None]; ys = np.arange(Hh)[:, None]
    for i in range(16):
        y0 = 120 * i + 40; wave = y0 + 18 * np.sin(xs / 140.0 + i * 0.9)
        line = np.exp(-((ys - wave) ** 2) / 6.0)
        base += line[..., None] * np.array((0.30, 0.18, 0.16), np.float32) * 0.35
    g = np.exp(-(((xs - 650) / 650.0) ** 2 + ((ys - 760) / 800.0) ** 2))
    base += g[..., None] * np.array((0.16, 0.06, 0.12), np.float32)
    out = np.zeros((Hh, Ww, 4), np.uint8); out[..., :3] = np.clip(base * 255, 0, 255); out[..., 3] = 255
    return out
BG = make_bg()

def bg2d(t):
    ox = int(100 + 70 * math.sin(t * 0.22)); oy = int(100 + 50 * math.cos(t * 0.31))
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

def wave_path(ctx, y, amp, ph, x0=-20, x1=W + 20):
    ctx.move_to(x0, y)
    for x in range(x0, x1 + 1, 20): ctx.line_to(x, y + amp * math.sin(x / 90.0 + ph))

def wave_wipe(ctx, t, tc):
    u = (t - (tc - 0.26)) / 0.52
    if not (0 <= u <= 1): return
    yf = H + 100 - ease(u) * (H + 1700)
    ctx.new_path(); wave_path(ctx, yf, 30, t * 9); ctx.line_to(W + 20, yf + 1500); ctx.line_to(-20, yf + 1500); ctx.close_path()
    g = cairo.LinearGradient(0, yf, 0, yf + 1500); g.add_color_stop_rgba(0, *ICE, 1); g.add_color_stop_rgba(0.08, *SEA, 1); g.add_color_stop_rgba(1, 0.05, 0.2, 0.42, 1)
    ctx.set_source(g); ctx.fill()
    ctx.new_path(); wave_path(ctx, yf, 30, t * 9); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(14); ctx.stroke()

def level_tag(ctx, x, y, s, k, col=GOLD):
    if k <= 0.01: return
    ctx.select_font_face(gq.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64)
    x = min(x, 1040)
    if x > 500:
        tw = ctx.text_extents(s)[4]; x = x - 2 * 14 - 2 * 46 - tw - 50 + 28
        ctx.save(); ctx.translate(x, 0)
        ctx.new_path(); ctx.move_to(tw + 50 + 58 + 46, y); ctx.line_to(tw + 50 + 58 - 2, y - 24); ctx.line_to(tw + 50 + 58 - 2, y + 24); ctx.close_path(); ctx.set_source_rgba(*col, k); ctx.fill()
        gq.rrect(ctx, 58, y - 46, tw + 50, 92, 26); ctx.set_source_rgba(*col, k); ctx.fill()
        ctx.move_to(83, y + 23); ctx.set_source_rgba(*INK, k); ctx.show_text(s); ctx.restore(); return
    ctx.new_path(); ctx.move_to(x + 14, y); ctx.line_to(x + 60, y - 24); ctx.line_to(x + 60, y + 24); ctx.close_path(); ctx.set_source_rgba(*col, k); ctx.fill()
    ctx.select_font_face(gq.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(64)
    tw = ctx.text_extents(s)[4]
    gq.rrect(ctx, x + 58, y - 46, tw + 50, 92, 26); ctx.set_source_rgba(*col, k); ctx.fill()
    ctx.move_to(x + 83, y + 23); ctx.set_source_rgba(*INK, k); ctx.show_text(s)

# ---------------------------------------------------------------- mapa de Sudamérica
WORLD = gq._world()
SAM = WORLD[WORLD.continent == "South America"]
def rings_of(g): return [np.array(p.exterior.coords) for p in ([g] if g.geom_type == "Polygon" else g.geoms)]
SA_RINGS = [r for g in SAM.geometry for r in rings_of(g)]
def poly(iso): return rings_of(WORLD[WORLD.iso_a3 == iso].geometry.iloc[0])
PRY, URY, ARG = poly("PRY"), poly("URY"), poly("ARG")
AMAZ = [(-49.5, -0.2), (-51.5, -1.2), (-54.0, -2.2), (-56.5, -2.6), (-60.0, -3.1), (-63.0, -3.6), (-66.0, -3.3), (-69.0, -3.8), (-72.5, -4.2)]
PARAG = [(-58.5, -27.3), (-58.0, -25.8), (-57.6, -25.3), (-57.8, -23.5), (-57.9, -22.0), (-57.8, -20.0)]

class MapView:
    def __init__(self, lon, lat, s): self.lon, self.lat, self.s = lon, lat, s
    def p(self, lo, la): return 540 + (lo - self.lon) * self.s, 960 - (la - self.lat) * self.s * 1.08

def ring_path(ctx, mv, r):
    ctx.new_path()
    for i, (lo, la) in enumerate(r):
        x, y = mv.p(lo, la); (ctx.move_to if i == 0 else ctx.line_to)(x, y)
    ctx.close_path()

def seg_map(ctx, t):
    a0 = S[2]; tb = a0 + D[2] * 0.66
    u = ease(prog(t, tb - 0.4, tb + 0.9))
    mv = MapView(-59 + 2 * u, -31 + 26 * u, 58 - 28 * u)
    k = pop_k(t, a0 - 0.1)
    # tierra con sombra
    for r in SA_RINGS:
        ring_path(ctx, mv, r); ctx.translate(0, 14); ctx.set_source_rgba(0.04, 0.02, 0.08, 0.6 * k); ctx.fill(); ctx.translate(0, -14)
    for r in SA_RINGS:
        ring_path(ctx, mv, r); ctx.set_source_rgba(0.93, 0.72, 0.62, k); ctx.fill_preserve(); ctx.set_source_rgba(0.55, 0.32, 0.40, k); ctx.set_line_width(2); ctx.stroke()
    def flood(rings, tstart, dur, lat_lo, lat_hi):
        f = ease(prog(t, tstart, tstart + dur))
        if f <= 0: return
        ctx.save()
        for r in rings: ring_path(ctx, mv, r); ctx.clip_preserve()
        ctx.new_path()
        _, ylo = mv.p(0, lat_lo); _, yhi = mv.p(0, lat_hi); yw = ylo + (yhi - ylo) * f
        wave_path(ctx, yw, 8, t * 6); ctx.line_to(W + 20, H + 50); ctx.line_to(-20, H + 50); ctx.close_path()
        ctx.set_source_rgba(*SEA, 0.92); ctx.fill_preserve(); ctx.restore()
        ctx.save()
        for r in rings: ring_path(ctx, mv, r); ctx.clip()
        ctx.new_path(); wave_path(ctx, yw, 8, t * 6); ctx.set_source_rgba(*ICE, 1); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
    # Buenos Aires
    tba = a0 + 0.5
    bx, by = mv.p(-58.4, -34.6)
    fb = ease(prog(t, tba, tba + 1.2))
    if fb > 0:
        ctx.save()
        ctx.new_path()
        for r in ARG + URY:
            for i, (lo, la) in enumerate(r):
                x_, y_ = mv.p(lo, la); (ctx.move_to if i == 0 else ctx.line_to)(x_, y_)
            ctx.close_path()
        ctx.clip()
        sk = mv.s / 58
        path = [(-58.0, -34.9), (-59.3, -34.0), (-60.7, -32.9), (-60.6, -31.6), (-59.6, -29.5), (-58.8, -27.6)]
        pts = [mv.p(*q) for q in path]; n = 1 + fb * (len(pts) - 1)
        ctx.new_path(); ctx.move_to(*pts[0])
        for i_ in range(1, int(n)): ctx.line_to(*pts[i_])
        i_ = int(n)
        if i_ < len(pts): fr = n - i_; ctx.line_to(pts[i_ - 1][0] + (pts[i_][0] - pts[i_ - 1][0]) * fr, pts[i_ - 1][1] + (pts[i_][1] - pts[i_ - 1][1]) * fr)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgba(*SEA, 0.92); ctx.set_line_width(150 * sk); ctx.stroke()
        ctx.new_path(); ctx.arc(bx + 20 * sk, by + 10 * sk, 150 * sk * min(1, fb * 3), 0, 6.2832); ctx.fill()
        ctx.restore()
    flood(URY, a0 + 1.6, 1.4, -35.2, -33.6)
    flood(PRY, a0 + 2.6, 1.6, -27.7, -20.4)
    # ríos que se vuelven mar
    fa = ease(prog(t, tb + 0.3, tb + 1.8))
    if fa > 0:
        pts = [mv.p(*q) for q in AMAZ]; n = 1 + fa * (len(pts) - 1)
        ctx.new_path(); ctx.move_to(*pts[0])
        for i in range(1, int(n)): ctx.line_to(*pts[i])
        i = int(n); fr = n - i
        if i < len(pts): ctx.line_to(pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * fr, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * fr)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgba(*SEA, 0.95); ctx.set_line_width(70 * mv.s / 30); ctx.stroke_preserve()
        ctx.set_source_rgba(*ICE, 0.9); ctx.set_line_width(6); ctx.stroke()
    # etiquetas
    if fb > 0:
        for i in range(3):
            ph = (t * 0.9 + i / 3) % 1
            ctx.new_path(); ctx.arc(bx, by, 16 + ph * 80, 0, 6.2832); ctx.set_source_rgba(*GOLD, (1 - ph) * (1 - u)); ctx.set_line_width(5); ctx.stroke()
    kl = 1 - u
    pill(ctx, "Buenos Aires", bx - 250, by + 120, 44, GOLD, a=pop_k(t, tba + 0.3) * kl)
    ux, uy = mv.p(-55.5, -32.3); pill(ctx, "Uruguay", ux + 200, uy + 40, 44, CREAM, a=pop_k(t, a0 + 1.7) * kl)
    px, py = mv.p(-58.3, -23.0); pill(ctx, "Paraguay", px + 230, py - 20, 44, CREAM, a=pop_k(t, a0 + 2.7) * kl)
    if fa > 0:
        mx, my = mv.p(-62, -3.2); pill(ctx, "Amazonas → brazo del mar", min(max(mx + 60, 330), 750), my - 120, 44, ICE, a=pop_k(t, tb + 0.6))
    kt = pop_k(t, a0)
    gq.rrect(ctx, 150, 190, 780, 150, 34); ctx.set_source_rgba(*INK, 0.82 * kt); ctx.fill()
    stext(ctx, "BAJO EL MAR", 540, 290, 96, CORAL, kt)
    stext(ctx, "Esquema según el mapa de National Geographic (+66 m)", 540, 1440, 28, CREAM, 0.8 * kt, font=gq.FONT2)

# ---------------------------------------------------------------- globo desde el sur + medidor
GS = gq.Globe(400, lat0=-62, light=(-0.4, 0.5, 0.77), borders=0.3)
GS.add_overlay(gq.country_mask(isos=["ATA"]), (1.0, 0.97, 0.88), 0.9)
GN = gq.Globe(150, lat0=58, light=(-0.4, 0.5, 0.77), borders=0.3)
GN.add_overlay(gq.country_mask(isos=["GRL"]), (1.0, 0.97, 0.88), 0.9)

def seg_source(ctx, t):
    a0 = S[3]; ta = a0 + 2.0; tg = a0 + 4.1
    k = pop_k(t, a0 - 0.05)
    sc = 0.9 + 0.1 * eout(prog(t, a0, a0 + 1.0))
    glow(ctx, 420, 800, 250, 470, ICE, 0.25 * k * (0.6 + 0.4 * math.sin(t * 3)))
    gq.paint_globe(ctx, GS, 420, 800, -30 + t * 9, scale=sc * 0.82, alpha=k, cloud_drift=t * 0.0005)
    stext(ctx, "¿DE DÓNDE SALE?", 540, 290, 92, CREAM, pop_k(t, a0))
    pill(ctx, "ANTÁRTIDA", 420, 1180, 50, ICE, a=pop_k(t, ta - 0.3))
    # medidor vertical
    gx, gy0, gy1, gw = 830, 1360, 560, 170
    kg = pop_k(t, a0 + 0.3)
    gq.rrect(ctx, gx, gy1 - 20, gw, gy0 - gy1 + 40, 30); ctx.set_source_rgba(0.05, 0.04, 0.12, 0.75 * kg); ctx.fill_preserve()
    ctx.set_source_rgba(*CREAM, 0.8 * kg); ctx.set_line_width(4); ctx.stroke()
    pm = (gy0 - gy1) / 65.0
    va = 58 * eout(prog(t, ta, ta + 1.3)); vg = 7 * eout(prog(t, tg, tg + 0.8))
    if va > 0:
        gq.rrect(ctx, gx + 12, gy0 - va * pm, gw - 24, va * pm, 18); ctx.set_source_rgba(0.95, 0.98, 1.0, kg); ctx.fill()
        ctx.select_font_face(gq.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        stext(ctx, f"{va:.0f} m", gx + gw / 2, gy0 - va * pm / 2 + 20, 58, INK, kg)
    if vg > 0:
        gq.rrect(ctx, gx + 12, gy0 - (va + vg) * pm, gw - 24, vg * pm - 4, 12); ctx.set_source_rgba(*SEA, kg); ctx.fill()
        stext(ctx, f"+{vg:.0f}", gx + gw / 2, gy0 - (va + vg / 2) * pm + 16, 44, (1, 1, 1), kg)
    kt = pop_k(t, tg + 0.9)
    if kt > 0:
        scaled(ctx, gx + gw / 2, gy1 - 90, bounce(t, tg + 0.9), lambda: pill(ctx, "≈65 m", gx + gw / 2 - 20, gy1 - 90, 56, GOLD, a=kt))
    kn = pop_k(t, tg - 0.2)
    if kn > 0:
        cx, cy = 200 - (1 - kn) * 400, 1325
        gq.paint_globe(ctx, GN, cx, cy, -42 + 6 * math.sin(t), scale=0.68, alpha=kn)
        pill(ctx, "GROENLANDIA", cx + 300, cy, 42, SEA, fg=(1, 1, 1), a=kn)
    stext(ctx, "Fuente: NSIDC", 540, 1450, 28, CREAM, 0.75 * k, font=gq.FONT2)

# ---------------------------------------------------------------- gráfico 1993–2025
def seg_chart(ctx, t):
    a0 = S[4 + 1]
    k = pop_k(t, a0 - 0.05)
    stext(ctx, "¿YA ESTÁ PASANDO?", 540, 290, 88, CREAM, k)
    x0, x1, y0, y1 = 150, 960, 1250, 620
    ctx.set_source_rgba(*CREAM, 0.6 * k); ctx.set_line_width(4)
    ctx.new_path(); ctx.move_to(x0, y1 - 40); ctx.line_to(x0, y0); ctx.line_to(x1 + 20, y0); ctx.stroke()
    for cm in (0, 5, 10):
        yy = y0 - (y0 - y1) * cm / 10
        ctx.new_path(); ctx.move_to(x0, yy); ctx.line_to(x1, yy); ctx.set_source_rgba(*CREAM, 0.15 * k); ctx.set_line_width(2); ctx.stroke()
        stext(ctx, f"{cm} cm", x0 - 15, yy + 12, 30, CREAM, 0.8 * k, font=gq.FONT2, anchor="r")
    stext(ctx, "1993", x0, y0 + 55, 40, CREAM, k, font=gq.FONT2); stext(ctx, "2025", x1, y0 + 55, 40, CREAM, k, font=gq.FONT2)
    s0 = 0.195; b = 1.2 * s0 / 64
    f = lambda yr: s0 * yr + b * yr * yr
    pr = ease(prog(t, a0 + 0.6, a0 + 3.4)); yrs = 32 * pr
    pts = [(x0 + (x1 - x0) * (yr / 32), y0 - (y0 - y1) * f(yr) / 10) for yr in np.linspace(0, yrs, 60)]
    if pr > 0:
        ctx.new_path(); ctx.move_to(x0, y0)
        for p in pts: ctx.line_to(*p)
        ctx.line_to(pts[-1][0], y0); ctx.close_path()
        g = cairo.LinearGradient(0, y1, 0, y0); g.add_color_stop_rgba(0, *SEA, 0.55 * k); g.add_color_stop_rgba(1, *SEA, 0.05 * k); ctx.set_source(g); ctx.fill()
        ctx.new_path(); [(ctx.move_to if i == 0 else ctx.line_to)(*p) for i, p in enumerate(pts)]
        ctx.set_source_rgba(*ICE, k); ctx.set_line_width(9); ctx.stroke()
        ex, ey = pts[-1]; glow(ctx, ex, ey, 8, 60, ICE, 0.7 * k)
        ctx.new_path(); ctx.arc(ex, ey, 14, 0, 6.2832); ctx.set_source_rgba(1, 1, 1, k); ctx.fill()
        stext(ctx, f"+{f(yrs):.0f} cm", ex - 20, ey - 50, 64, GOLD, k, anchor="r" if pr > 0.5 else "c")
    tr = a0 + D[5] * 0.7
    kr = pop_k(t, tr)
    if kr > 0:
        for yr, lab in ((2, "antes"), (30, "ahora")):
            xx = x0 + (x1 - x0) * yr / 32; yy = y0 - (y0 - y1) * f(yr) / 10; sl = (s0 + 2 * b * yr) / 10 * (y0 - y1) / ((x1 - x0) / 32)
            L = 130 * kr
            ctx.new_path(); ctx.move_to(xx - L, yy + sl * L); ctx.line_to(xx + L, yy - sl * L); ctx.set_source_rgba(*CORAL, kr); ctx.set_line_width(7); ctx.set_dash([16, 10]); ctx.stroke(); ctx.set_dash([])
        scaled(ctx, 540, 1390, bounce(t, tr), lambda: pill(ctx, "el ritmo se duplicó ×2", 540, 1390, 52, CORAL, fg=(1, 1, 1), a=kr))
    stext(ctx, "Fuente: NASA / JPL (enero 2026)", 540, 1460, 28, CREAM, 0.75 * k, font=gq.FONT2)

# ---------------------------------------------------------------- reloj de arena (5.000 años)
def seg_time(ctx, t):
    a0 = S[6]
    k = pop_k(t, a0 - 0.05)
    stext(ctx, "LA BUENA NOTICIA", 540, 290, 80, GOLD, k)
    cx, cy, hw, hh = 540, 870, 200, 300
    u = ease(prog(t, a0 + 0.3, T_BAD))
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(0.04 * math.sin(t * 2))
    for sgn in (-1, 1):
        ctx.new_path(); ctx.move_to(-hw, sgn * hh); ctx.line_to(hw, sgn * hh); ctx.line_to(14, 0); ctx.line_to(-14, 0); ctx.close_path()
        ctx.set_source_rgba(0.85, 0.95, 1, 0.12 * k); ctx.fill_preserve(); ctx.set_source_rgba(*CREAM, 0.9 * k); ctx.set_line_width(6); ctx.stroke()
    top_h = hh * (0.85 - 0.5 * u); w_at = lambda y: 14 + (hw - 14) * (abs(y) / hh)
    yt = -top_h
    ctx.new_path(); ctx.move_to(-w_at(yt) + 8, yt); ctx.line_to(w_at(yt) - 8, yt); ctx.line_to(14, -4); ctx.line_to(-14, -4); ctx.close_path(); ctx.set_source_rgba(0.92, 0.98, 1, k); ctx.fill()
    bh = hh * (0.1 + 0.45 * u); yb = hh - bh
    ctx.new_path(); ctx.move_to(-w_at(yb) + 8, yb); ctx.line_to(w_at(yb) - 8, yb); ctx.line_to(hw - 8, hh - 6); ctx.line_to(-hw + 8, hh - 6); ctx.close_path(); ctx.set_source_rgba(*SEA, k); ctx.fill()
    for i in range(6):
        ph = (t * 2 + i / 6) % 1; ctx.new_path(); ctx.arc(0, ph * (yb - 4), 6, 0, 6.2832); ctx.set_source_rgba(*ICE, k); ctx.fill()
    for sgn in (-1, 1):
        gq.rrect(ctx, -hw - 40, sgn * hh - 18 + (sgn > 0) * 0, 2 * hw + 80, 36, 14); ctx.set_source_rgba(*CORAL, k); ctx.fill()
    ctx.restore()
    tn = a0 + D[6] * 0.25
    kn = pop_k(t, tn)
    if kn > 0:
        v = 5000 * eout(prog(t, tn, tn + 1.1))
        gq.rrect(ctx, 150, 1230, 780, 170, 40); ctx.set_source_rgba(*INK, 0.85 * kn); ctx.fill()
        scaled(ctx, 540, 1315, bounce(t, tn + 1.1) if t > tn + 1.1 else 1, lambda: stext(ctx, f"+ de {gq.fmt(v)} años", 540, 1345, 100, GOLD, kn))
    stext(ctx, "Fuente: National Geographic", 540, 1460, 28, CREAM, 0.75 * k, font=gq.FONT2)

# ---------------------------------------------------------------- capas sobre el 3D
def over_hook(ctx, t):
    k1 = pop_k(t, 0.05, RISE_END - 0.2)
    if k1 > 0:
        gq.rrect(ctx, 70, 170, 940, 250, 40); ctx.set_source_rgba(*INK, 0.55 * k1); ctx.fill()
        scaled(ctx, 540, 280, bounce(t, 0.05), lambda: (stext(ctx, "SI SE DERRITIERA", 540, 270, 92, CREAM, k1),
                                                       stext(ctx, "TODO EL HIELO...", 540, 380, 104, ICE, k1)))
    x, y, v = SC.anchor(t, "nivel")
    lvl = max(0, min(65, (SC_LEVEL(t)) * 10))
    if v and t < S[1]: level_tag(ctx, x, y, f"+{lvl:.0f} m", pop_k(t, 0.4, RISE_END - 0.1))
    tb = RISE_END - 0.2
    kb = pop_k(t, tb)
    if kb > 0:
        ctx.set_source_rgba(*INK, 0.35 * kb); ctx.paint()
        scaled(ctx, 540, 620, bounce(t, tb), lambda: stext(ctx, "+65 m", 540, 680, 230, GOLD, kb))
        stext(ctx, "el nivel del mar", 540, 770, 54, CREAM, kb, font=gq.FONT2)

def SC_LEVEL(t):
    y = 0
    for a, b, y0, y1 in P["rise"]:
        if t >= a: y = y0 + (y1 - y0) * ease((t - a) / max(0.01, b - a))
    return y

def over_tower(ctx, t):
    a0 = S[1]
    k = pop_k(t, a0 - 0.05)
    n = int(round(1 + 19 * eout(prog(t, a0, a0 + 1.2))))
    gq.rrect(ctx, 240, 200, 600, 230, 40); ctx.set_source_rgba(*INK, 0.7 * k); ctx.fill()
    stext(ctx, "PISO", 540, 280, 56, CREAM, k, font=gq.FONT2)
    scaled(ctx, 540, 360, bounce(t, a0 + 1.2) if t > a0 + 1.2 else 1, lambda: stext(ctx, f"{n}", 540, 400, 150, CORAL, k))
    x, y, vis = SC.anchor(t, "torre")
    if vis: rk.callout(ctx, x, y, "bajo el agua", pop_k(t, a0 + 0.9), col=ICE, side=1, dx=60, dy=330)

def over_glass(ctx, t):
    a0 = S[4]
    k = pop_k(t, a0)
    gq.rrect(ctx, 110, 180, 860, 240, 40); ctx.set_source_rgba(*INK, 0.82 * k); ctx.fill()
    stext(ctx, "EL HIELO QUE FLOTA", 540, 275, 80, ICE, k)
    stext(ctx, "(Polo Norte) casi no sube el mar", 540, 360, 46, CREAM, k, font=gq.FONT2)
    x, y, v = SC.anchor(t, "vaso")
    if v: rk.callout(ctx, x, y, "el nivel no cambia", pop_k(t, a0 + 1.6), col=CORAL, side=-1, dx=40, dy=330)
    kc = pop_k(t, a0 + 2.8)
    pill(ctx, "≈ 3 % del efecto del hielo en tierra (NASA)", 540, 1450, 34, GOLD, a=kc)

def over_bad(ctx, t):
    k = pop_k(t, T_BAD)
    if k <= 0 or t >= S[7]: return
    ctx.save(); ctx.translate(540, 560); ctx.rotate(-0.12); s = 1 + 1.2 * (1 - eout(prog(t, T_BAD, T_BAD + 0.25))); ctx.scale(s, s)
    gq.rrect(ctx, -380, -110, 760, 220, 30); ctx.set_source_rgba(*CORAL, 0.95 * k); ctx.fill()
    gq.rrect(ctx, -360, -92, 720, 184, 22); ctx.set_source_rgba(1, 1, 1, k); ctx.set_line_width(7); ctx.stroke()
    stext(ctx, "LA MALA:", 0, -15, 54, (1, 1, 1), k); stext(ctx, "YA EMPEZÓ", 0, 70, 104, (1, 1, 1), k)
    ctx.restore()

def over_end(ctx, t):
    a0 = S[7]
    ctx.set_source_rgba(0.05, 0.03, 0.12, 0.5); ctx.paint()
    k = pop_k(t, a0 + 0.05)
    scaled(ctx, 540, 620, bounce(t, a0 + 0.05), lambda: (stext(ctx, "¿TU CIUDAD?", 540, 600, 130, CREAM, k),
                                                         stext(ctx, "¿ARRIBA O ABAJO", 540, 740, 100, ICE, k), stext(ctx, "DEL AGUA?", 540, 850, 100, ICE, k)))
    kb = pop_k(t, a0 + 2.8)
    if kb > 0:
        ctx.save(); ctx.translate(540, 1110); ctx.scale(kb, kb)
        gq.rrect(ctx, -380, -80, 760, 150, 75); ctx.set_source_rgba(*GOLD, 1); ctx.fill()
        ctx.new_path(); ctx.move_to(-200, 60); ctx.line_to(-250, 130); ctx.line_to(-140, 66); ctx.fill()
        stext(ctx, "TE LEO EN LOS COMENTARIOS", 0, 14, 46, INK)
        ctx.restore()

# ---------------------------------------------------------------- cuadro
TEND = S[7] + D[7] - 1.05
def frame(t):
    arr = SC.frame_bgra(t) if IS3D(t) else bg2d(t)
    if t >= S[7]: arr = cv2.GaussianBlur(arr, (0, 0), 8)
    sf = gq.surface(arr); ctx = cairo.Context(sf)
    if t < S[1]: over_hook(ctx, t)
    elif t < S[2]: over_tower(ctx, t)
    elif t < S[3]: seg_map(ctx, t)
    elif t < S[4]: seg_source(ctx, t)
    elif t < S[5]: over_glass(ctx, t)
    elif t < S[6]: seg_chart(ctx, t)
    elif t < T_BAD: seg_time(ctx, t)
    elif t < S[7]: over_bad(ctx, t)
    else: over_end(ctx, t)
    g = cairo.LinearGradient(0, 1420, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.5, 0.04, 0.02, 0.10, 0.55); g.add_color_stop_rgba(1, 0.03, 0.01, 0.08, 0.78)
    ctx.set_source(g); ctx.rectangle(0, 1420, W, H - 1420); ctx.fill()
    rk.watermark(ctx)
    gq.end_card(ctx, t, TEND, W, H, cy=930)
    if t < TEND: caps.draw(ctx, t, W)
    for tc in (S[1], S[2], S[3], S[4], S[5], S[6], T_BAD, S[7]): wave_wipe(ctx, t, tc - 0.1)
    rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


if __name__ == "__main__":
    rk.run(frame, tl, OUT, "deshielo", "Qué pasaría si se derritiera todo el hielo",
           [("riser", 0.3, 0.15), ("boom", RISE_END - 0.2, 0.3), ("ding", S[1] + 1.2, 0.22), ("pop", S[2] + 0.5, 0.2), ("pop", S[2] + 1.7, 0.2),
            ("pop", S[2] + 2.7, 0.2), ("whoosh", S[2] + D[2] * 0.66 + 0.3, 0.22), ("pop", S[3] + 2.0, 0.2), ("ding", S[3] + 3.3, 0.2),
            ("pop", S[3] + 4.1, 0.22), ("pop", S[4] + 1.6, 0.2), ("ding", S[4] + 2.8, 0.18), ("ding", S[5] + 3.4, 0.2),
            ("pop", S[5] + D[5] * 0.7, 0.25), ("ding", S[6] + D[6] * 0.25 + 1.1, 0.22), ("boom", T_BAD, 0.3), ("pop", S[7] + 2.8, 0.25)],
           style="electro", seed=161,
           stills=[0.6, 2.8, RISE_END, S[1] + 1.4, S[2] + 1.0, S[2] + 3.6, S[2] + 6.0, S[3] + 2.6, S[3] + 5.6, S[4] + 0.8, S[4] + 3.8,
                   S[5] + 3.0, S[5] + 5.6, S[6] + 2.2, T_BAD + 0.8, S[7] + 3.5])
