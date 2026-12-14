"""Reel 14/12/2026 — ¿Por qué todos quieren Groenlandia?
Paleta "hielo y aurora": fondo azul ártico profundo con auroras verdes, hielo celeste-blanco, ámbar para minerales,
rojo para tensión, azul para EE.UU. Apertura: contador grande sobre la silueta de la isla (no globo).
Títulos: etiqueta lateral numerada que entra desde la izquierda (nuevo diseño). Música base cinematic."""
import sys, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "tools")); sys.path.insert(0, HERE)
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, reelkit as rk
from gq import ease, eout, prog, text, chip, glow, WHITE
from script import SPOKEN, DISPLAY, NUMS, HL

OUT = HERE
W, H = rk.W, rk.H
ICE = (0.80, 0.95, 1.0); AUR = (0.40, 1.0, 0.70); AMB = (1.0, 0.72, 0.30); RED = (1.0, 0.34, 0.34); USB = (0.45, 0.62, 1.0)
NAVY = (0.01, 0.04, 0.07)

durs = gq.tts(SPOKEN, os.path.join(OUT, "aud"))
tl = gq.Timeline(durs, gaps=[0.3] * 8, tail=1.7)
S = tl.starts; D = tl.durs; TOTAL = tl.total
caps = gq.Captions(tl, rk.auto_caps(DISPLAY, nums=NUMS), HL, y=1650, size=62, box=AUR)
gq.enable_fx(tl, W, H, caps, seed=41, flash=0.25)
BG = gq.background(W, H, seed=141, nebula=(0.05, 0.3, 0.35))

# ---------------------------------------------------------------- máscaras y siluetas
WORLD = gq._world()
AFR_NAMES = WORLD[WORLD.continent == "Africa"].name.tolist()
M_GRL = gq.country_mask(isos=["GRL"]); M_AFR = gq.country_mask(names=AFR_NAMES)
M_RUS = gq.country_mask(isos=["RUS"]); M_USA = gq.country_mask(isos=["USA"])
TW, TH = gq.TW, gq.TH


def ll2px(lon, lat): return (lon + 180) / 360 * TW, (90 - lat) / 180 * TH


def silhouette(mask, lon0, lon1, lat1, lat0, xscale, top, bot, glow_col=None):
    """recorte BGRA premultiplicado de un país, ancho corregido por xscale (≈ área real). top/bot: colores RGB."""
    x0, y0 = ll2px(lon0, lat1); x1, y1 = ll2px(lon1, lat0)
    m = mask[int(y0):int(y1), int(x0):int(x1)]
    m = cv2.resize(m, (max(2, int(m.shape[1] * xscale)), m.shape[0]), interpolation=cv2.INTER_AREA)
    h, w = m.shape; pad = 40
    a = np.zeros((h + 2 * pad, w + 2 * pad), np.float32); a[pad:pad + h, pad:pad + w] = m / 255.0
    g = np.linspace(0, 1, h + 2 * pad)[:, None]
    rgb = np.array(top, np.float32)[None, None] * (1 - g[..., None]) + np.array(bot, np.float32)[None, None] * g[..., None]
    rgb = np.broadcast_to(rgb, (h + 2 * pad, w + 2 * pad, 3)).copy()
    noise = cv2.GaussianBlur(np.random.default_rng(3).random((h + 2 * pad, w + 2 * pad)).astype(np.float32), (0, 0), 2)
    rgb *= (0.88 + 0.24 * noise[..., None])
    out = np.zeros((h + 2 * pad, w + 2 * pad, 4), np.float32)
    if glow_col is not None:
        gl = cv2.GaussianBlur(a, (0, 0), 14) * 0.8
        out[..., :3] = np.array(glow_col[::-1], np.float32) * gl[..., None]; out[..., 3] = gl
    out[..., :3] = out[..., :3] * (1 - a[..., None]) + rgb[..., ::-1] * a[..., None]
    out[..., 3] = np.maximum(out[..., 3] * (1 - a), 0) + a
    img = (np.clip(out, 0, 1) * 255).astype(np.uint8)
    return np.ascontiguousarray(img)


def surf_of(img):
    return cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, img.shape[1], img.shape[0], img.shape[1] * 4)


SIL_GRL = silhouette(M_GRL, -74, -10, 84, 59, math.cos(math.radians(72)), (0.95, 0.99, 1), (0.55, 0.78, 0.95), glow_col=ICE)
SIL_GRL_A = silhouette(M_GRL, -74, -10, 84, 59, math.cos(math.radians(72)), (1.0, 0.85, 0.5), (0.7, 0.42, 0.15), glow_col=AMB)
SIL_AFR = silhouette(M_AFR, -19, 53, 38, -36, 1.0, (1.0, 0.78, 0.38), (0.85, 0.45, 0.18), glow_col=AMB)
SF_GRL, SF_GRL_A, SF_AFR = surf_of(SIL_GRL), surf_of(SIL_GRL_A), surf_of(SIL_AFR)


def put(ctx, sf, img, cx, cy, sc, alpha, rot=0.0):
    if alpha <= 0.003: return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.set_source_surface(sf, -img.shape[1] / 2, -img.shape[0] / 2); ctx.paint_with_alpha(min(1, alpha)); ctx.restore()


# ---------------------------------------------------------------- mapa Mercator (la ilusión)
def mercator_map(width=700, lon0=-75, lon1=55, lat_top=84, lat_bot=-35):
    eq = np.zeros((TH, TW, 3), np.float32); eq[:] = (0.16, 0.09, 0.04)
    land = gq.country_mask().astype(np.float32)[..., None] / 255
    eq = eq * (1 - land) + np.array((0.42, 0.36, 0.30), np.float32) * land
    for m, rgb in ((M_GRL, ICE), (M_AFR, AMB)):
        mm = m.astype(np.float32)[..., None] / 255; eq = eq * (1 - mm) + np.array(rgb[::-1], np.float32) * mm
    b = gq.textures()["borders"].astype(np.float32)[..., None] / 255 * 0.3; eq = eq * (1 - b) + 0.85 * b
    eq = (eq * 255).astype(np.uint8)
    yt = math.log(math.tan(math.pi / 4 + math.radians(lat_top) / 2)); yb = math.log(math.tan(math.pi / 4 + math.radians(lat_bot) / 2))
    ppr = width / math.radians(lon1 - lon0); hgt = int((yt - yb) * ppr)
    rows = np.arange(hgt, dtype=np.float32); lat = np.degrees(np.arctan(np.sinh(yt - rows / ppr)))
    cols = np.arange(width, dtype=np.float32); lon = lon0 + cols / width * (lon1 - lon0)
    MX = np.broadcast_to(((lon + 180) / 360 * TW)[None, :], (hgt, width)).astype(np.float32)
    MY = np.broadcast_to(((90 - lat) / 180 * TH)[:, None], (hgt, width)).astype(np.float32)
    img = cv2.remap(eq, MX, MY, cv2.INTER_AREA if False else cv2.INTER_LINEAR)
    # paralelos cada 20° (se ve cómo se estiran hacia el norte)
    par = []
    for la in (-20, 0, 20, 40, 60, 80):
        y = int((yt - math.log(math.tan(math.pi / 4 + math.radians(la) / 2))) * ppr)
        if 0 <= y < hgt: cv2.line(img, (0, y), (width, y), (200, 220, 235), 1, cv2.LINE_AA); par.append((la, y))
    bgra = np.dstack([img, np.full((hgt, width), 255, np.uint8)])
    return np.ascontiguousarray(bgra), par, (lon0, lon1, yt, ppr)


MERC, MERC_PAR, MERC_P = mercator_map()
SF_MERC = surf_of(MERC)


def merc_xy(lon, lat, x0, y0):
    lon0, lon1, yt, ppr = MERC_P
    return x0 + (lon - lon0) / (lon1 - lon0) * MERC.shape[1], y0 + (yt - math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))) * ppr


# ---------------------------------------------------------------- globos
G1 = gq.Globe(700, lat0=62, light=(-0.35, 0.55, 0.76), borders=0.45)       # ubicación (vista ártica)
G1.add_overlay(M_GRL, (1.0, 0.95, 0.8), 0); G1.add_overlay(M_RUS, (0.35, 0.35, 1.0), 0); G1.add_overlay(M_USA, (1.0, 0.62, 0.45), 0)
G2 = gq.Globe(700, lat0=58, light=(-0.2, 0.6, 0.77), borders=0.45)         # rutas árticas
G2.add_overlay(M_GRL, (1.0, 0.95, 0.8), 0)

RADAR = gq3d.Clip("radar", secs=9, size=720, params={"spin": 0.22})
PITUFFIK = (-68.7, 76.5)


def key(t, keys):
    for (t0, z0), (t1, z1) in zip(keys[:-1], keys[1:]):
        if t0 <= t < t1: return z0 + (z1 - z0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1] if t >= keys[-1][0] else keys[0][1]


def gproj(G, ll, lonc, cx, cy, sc):
    dx, dy, z = G.project(ll[0], ll[1], lonc); return cx + dx * sc, cy + dy * sc, z


def slerp_path(a, b, n=80, lift=0.0):
    def v(ll):
        lo, la = map(math.radians, ll); return np.array([math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la)])
    A, B = v(a), v(b); om = math.acos(np.clip(A @ B, -1, 1)); pts = []
    for i in range(n + 1):
        f = i / n; p = (math.sin((1 - f) * om) * A + math.sin(f * om) * B) / math.sin(om)
        pts.append((math.degrees(math.atan2(p[1], p[0])), math.degrees(math.asin(np.clip(p[2], -1, 1))), lift * math.sin(math.pi * f)))
    return pts


MISSILE = slerp_path((37.6, 55.7), (-111.0, 47.5), 90, lift=0.12)   # cerca de Moscú → silos de Montana
ARCTIC = [(139.7, 35.4), (150, 45), (165, 58), (-172, 65.5), (-175, 70), (170, 71.5), (150, 74), (120, 77.5), (100, 78), (75, 74), (55, 72), (33, 70.5), (15, 70), (5, 62), (4.5, 52)]
SUEZ = [(139.7, 35.4), (125, 25), (114, 12), (104, 1.3), (95, 5.5), (80, 6), (60, 12), (45, 12.5), (38, 21), (32.5, 30), (20, 34), (5, 37.5), (-6, 36), (-10, 40), (-6, 46), (4.5, 52)]


def densify(pts, k=8):
    out = []
    for (a, b) in zip(pts[:-1], pts[1:]):
        dl = ((b[0] - a[0] + 180) % 360) - 180
        for i in range(k): out.append((a[0] + dl * i / k, a[1] + (b[1] - a[1]) * i / k))
    out.append(pts[-1]); return out


ARCTIC_D, SUEZ_D = densify(ARCTIC), densify(SUEZ)


def draw_path(ctx, G, pts, frac, lonc, cx, cy, sc, col, width=7, dash=None, alpha=1.0, lift=False, head=True):
    n = max(2, int(len(pts) * frac)); prev = None; last = None
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for j in range(n):
        p = pts[j]; dx, dy, z = G.project(p[0], p[1], lonc)
        l = 1 + (p[2] if lift and len(p) > 2 else 0)
        x, y = cx + dx * sc * l, cy + dy * sc * l
        if prev and (z > -0.05 or l > 1.04):
            for wdt, a in ((width * 3, 0.18), (width, 1.0)):
                ctx.new_path(); ctx.move_to(*prev); ctx.line_to(x, y); ctx.set_line_width(wdt)
                if dash and wdt == width: ctx.set_dash(dash)
                ctx.set_source_rgba(*col, a * alpha); ctx.stroke(); ctx.set_dash([])
        prev = (x, y); last = (x, y)
    if head and last and frac < 0.999:
        glow(ctx, last[0], last[1], 0, 40, col, 0.8 * alpha)
        ctx.new_path(); ctx.arc(last[0], last[1], 9, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, alpha); ctx.fill()
    return last


# ---------------------------------------------------------------- piezas gráficas
def aurora(ctx, t, k=1.0, base=330):
    if k <= 0: return
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    for i, (col, amp, f, w, off, hh) in enumerate(((AUR, 60, 0.006, 0.5, 0, 260), ((0.3, 0.75, 1.0), 45, 0.009, -0.35, 80, 200), ((0.75, 0.45, 1.0), 35, 0.004, 0.25, 150, 160))):
        y0 = base + off
        ctx.new_path(); xs = range(-40, W + 80, 40)
        top = [(x, y0 + amp * math.sin(x * f + t * w + i) + 20 * math.sin(x * f * 2.7 - t * 0.6)) for x in xs]
        ctx.move_to(*top[0])
        for p in top[1:]: ctx.line_to(*p)
        for x, y in reversed(top): ctx.line_to(x, y + hh)
        ctx.close_path()
        g = cairo.LinearGradient(0, y0 - amp, 0, y0 + hh + amp)
        g.add_color_stop_rgba(0, *col, 0.0); g.add_color_stop_rgba(0.25, *col, 0.22 * k); g.add_color_stop_rgba(1, *col, 0.0)
        ctx.set_source(g); ctx.fill()
    ctx.restore()


def tag(ctx, num, title, a, b, t, col, y=250):
    k = eout(prog(t, a, a + 0.45)); ko = ease(prog(t, b - 0.3, b))
    if k <= 0 or ko >= 1: return
    dx = -520 * (1 - k) - 620 * ko; al = 1 - ko
    ctx.save(); ctx.translate(dx, 0)
    tw = gq.text_w(ctx, title, 70)
    x0 = 60
    if num:
        ctx.new_path(); ctx.arc(x0 + 55, y - 24, 55, 0, 2 * math.pi); ctx.set_source_rgba(*col, al); ctx.fill()
        text(ctx, num, x0 + 55, y + 2, 78, (*NAVY, al), shadow=False); x1 = x0 + 135
    else: x1 = x0
    text(ctx, title, x1, y + 2, 70, (1, 1, 1, al), anchor="l")
    gq.rrect(ctx, x1, y + 22, (tw + 10) * eout(prog(t, a + 0.2, a + 0.7)), 9, 4.5); ctx.set_source_rgba(*col, al); ctx.fill()
    ctx.restore()


def magnet(ctx, x, y, s, k):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.arc(0, 0, 42, math.pi, 2 * math.pi); ctx.set_line_width(30); ctx.set_source_rgba(0.9, 0.25, 0.25, k); ctx.stroke()
    for sx in (-42, 42):
        ctx.new_path(); ctx.move_to(sx, 0); ctx.line_to(sx, 34); ctx.set_source_rgba(0.9, 0.25, 0.25, k); ctx.stroke()
        ctx.new_path(); ctx.move_to(sx, 34); ctx.line_to(sx, 58); ctx.set_source_rgba(0.85, 0.88, 0.92, k); ctx.stroke()
    ctx.restore()


def car(ctx, x, y, s, k, col=AUR):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    gq.rrect(ctx, -70, -10, 140, 38, 14); ctx.set_source_rgba(*col, k); ctx.fill()
    ctx.new_path(); ctx.move_to(-42, -10); ctx.line_to(-24, -40); ctx.line_to(28, -40); ctx.line_to(48, -10); ctx.close_path(); ctx.fill()
    for wx in (-40, 40):
        ctx.new_path(); ctx.arc(wx, 30, 17, 0, 2 * math.pi); ctx.set_source_rgba(0.1, 0.12, 0.16, k); ctx.fill()
        ctx.new_path(); ctx.arc(wx, 30, 7, 0, 2 * math.pi); ctx.set_source_rgba(0.8, 0.85, 0.9, k); ctx.fill()
    # rayito eléctrico
    ctx.new_path(); ctx.move_to(4, -34); ctx.line_to(-8, -14); ctx.line_to(2, -14); ctx.line_to(-6, 4); ctx.line_to(14, -20); ctx.line_to(4, -20); ctx.close_path()
    ctx.set_source_rgba(*NAVY, k); ctx.fill(); ctx.restore()


def missile_icon(ctx, x, y, s, k, rot=-0.6):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    gq.rrect(ctx, -12, -50, 24, 90, 10); ctx.set_source_rgba(0.85, 0.88, 0.92, k); ctx.fill()
    ctx.new_path(); ctx.move_to(-12, -48); ctx.line_to(0, -78); ctx.line_to(12, -48); ctx.close_path(); ctx.set_source_rgba(*RED, k); ctx.fill()
    for sx in (-1, 1):
        ctx.new_path(); ctx.move_to(sx * 12, 20); ctx.line_to(sx * 30, 44); ctx.line_to(sx * 12, 40); ctx.close_path(); ctx.set_source_rgba(*RED, k); ctx.fill()
    ctx.restore()


def flag_grl(ctx, x, y, w, k, t):
    """bandera de Groenlandia (Erfalasorput) ondeando: mitad blanca/mitad roja, círculo invertido."""
    h = w * 2 / 3; n = 36; ctx.save()
    for i in range(n):
        u0 = i / n; xx = x - w / 2 + u0 * w; off = 10 * math.sin(u0 * 5 - t * 4) * u0; sh = 0.85 + 0.15 * math.sin(u0 * 5 - t * 4 + 1)
        ctx.save(); ctx.rectangle(xx, y - h / 2 + off - 2, w / n + 1, h + 4); ctx.clip()
        for top in (True, False):
            ctx.rectangle(x - w / 2, y - h / 2 + off + (0 if top else h / 2), w, h / 2)
            c = (1, 1, 1) if top else (0.82, 0.07, 0.2)
            ctx.set_source_rgba(c[0] * sh, c[1] * sh, c[2] * sh, k); ctx.fill()
        cx_, cy_, r = x - w / 2 + w * 7 / 18, y + off, h * 4 / 12
        ctx.new_path(); ctx.arc(cx_, cy_, r, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgba(0.82 * sh, 0.07 * sh, 0.2 * sh, k); ctx.fill()
        ctx.new_path(); ctx.arc(cx_, cy_, r, 0, math.pi); ctx.close_path(); ctx.set_source_rgba(sh, sh, sh, k); ctx.fill()
        ctx.restore()
    ctx.restore()


def flag_dnk(ctx, x, y, w, k, t):
    h = w * 28 / 37; n = 36; ctx.save()
    for i in range(n):
        u0 = i / n; xx = x - w / 2 + u0 * w; off = 10 * math.sin(u0 * 5 - t * 4 + 2) * u0; sh = 0.85 + 0.15 * math.sin(u0 * 5 - t * 4 + 3)
        ctx.save(); ctx.rectangle(xx, y - h / 2 + off - 2, w / n + 1, h + 4); ctx.clip()
        ctx.rectangle(x - w / 2, y - h / 2 + off, w, h); ctx.set_source_rgba(0.78 * sh, 0.06 * sh, 0.18 * sh, k); ctx.fill()
        ctx.rectangle(x - w / 2 + w * 12 / 37, y - h / 2 + off, w * 4 / 37, h); ctx.rectangle(x - w / 2, y - h / 2 + off + h * 12 / 28, w, h * 4 / 28)
        ctx.set_source_rgba(sh, sh, sh, k); ctx.fill(); ctx.restore()
    ctx.restore()


def shield(ctx, x, y, s, col, k, label=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(0, -60); ctx.line_to(50, -42); ctx.line_to(46, 10); ctx.curve_to(40, 40, 18, 56, 0, 66); ctx.curve_to(-18, 56, -40, 40, -46, 10); ctx.line_to(-50, -42); ctx.close_path()
    ctx.set_source_rgba(*col, 0.25 * k); ctx.fill_preserve(); ctx.set_source_rgba(*col, k); ctx.set_line_width(6); ctx.stroke()
    # estrella de 4 puntas genérica
    ctx.new_path()
    for i in range(8):
        r = 32 if i % 2 == 0 else 10; a = i * math.pi / 4 - math.pi / 2; ctx.line_to(r * math.cos(a), 2 + r * math.sin(a))
    ctx.close_path(); ctx.set_source_rgba(*col, k); ctx.fill(); ctx.restore()


def scene_k(t, i, fin=0.35, fout=0.3):
    a, b = S[i], (S[i + 1] if i + 1 < len(S) else TOTAL)
    return eout(prog(t, a - 0.15, a + fin)) * (1 - ease(prog(t, b - fout, b - 0.02)))


# ---------------------------------------------------------------- cuadro
def frame(t):
    arr = BG.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
    draw3d = []
    aurora(ctx, t, 1.0 if not (S[2] <= t < S[5]) else 0.45)
    rk.bands(ctx, top=470, bot=1500)

    # ---- 0: gancho — contador sobre la silueta
    if t < S[1] + 0.2:
        k = scene_k(t, 0); kk = eout(prog(t, 0.0, 0.6))
        sc = 2.7 + 0.3 * ease(prog(t, 0, S[1])) ; rise = (1 - kk) * 220
        put(ctx, SF_GRL, SIL_GRL, W / 2, 960 + rise, sc, 0.6 * kk * k, rot=-0.04 + 0.03 * math.sin(t * 0.5))
        v = 57000 * ease(prog(t, 0.15, 1.7))
        kc = eout(prog(t, 0.1, 0.4)) * k
        bump = 1 + 0.12 * math.exp(-max(0, t - 1.7) * 8) * (t > 1.7)
        ctx.save(); ctx.translate(W / 2, 880); ctx.scale(bump, bump); ctx.translate(-W / 2, -880)
        text(ctx, gq.fmt(v), W / 2, 930, 210, (*ICE, kc)); ctx.restore()
        chip(ctx, "HABITANTES", W / 2, 1010, 40, ICE, alpha=kc)
        for j in range(7):
            kj = eout(prog(t, 0.5 + j * 0.12, 0.8 + j * 0.12)) * k
            if kj > 0: gq.figure(ctx, W / 2 - 270 + j * 90, 1150 + (1 - kj) * 60, 0.8, 0.0, 0.0, alpha=kj, col=ICE)
        # crisis
        a2 = S[0] + D[0] * 0.40
        kr = eout(prog(t, a2, a2 + 0.25)) * k
        if kr > 0:
            shake = 12 * math.exp(-(t - a2) * 6) * math.sin(t * 70)
            ctx.save(); ctx.translate(shake, 0)
            ctx.save(); ctx.translate(W / 2, 1290); ctx.rotate(-0.05); sc2 = 1 + 0.6 * (1 - kr); ctx.scale(sc2, sc2)
            chip(ctx, "CRISIS EN LA OTAN", 0, 0, 60, RED, fg=(1, 1, 1), alpha=kr); ctx.restore(); ctx.restore()
        rk.headline(ctx, "¿POR QUÉ TODOS", 0.05, S[1], t, WHITE, 78, 250)
        rk.headline(ctx, "QUIEREN GROENLANDIA?", 0.2, S[1], t, ICE, 82, 345)

    # ---- 1: Mercator vs tamaño real
    if S[1] - 0.2 <= t < S[2] + 0.2:
        k = scene_k(t, 1); split = S[1] + D[1] * 0.47
        km = eout(prog(t, S[1] - 0.15, S[1] + 0.45)) * (1 - ease(prog(t, split - 0.1, split + 0.35)))
        if km > 0:
            mx = W / 2 - MERC.shape[1] / 2 + (1 - km) * 500; my = 450
            zs = 1.0 + 0.06 * prog(t, S[1], split)
            ctx.save(); ctx.translate(W / 2, 960); ctx.scale(zs, zs); ctx.translate(-W / 2, -960)
            ctx.save(); gq.rrect(ctx, mx, my, MERC.shape[1], MERC.shape[0], 26); ctx.clip()
            ctx.set_source_surface(SF_MERC, mx, my); ctx.paint_with_alpha(km); ctx.restore()
            gq.rrect(ctx, mx, my, MERC.shape[1], MERC.shape[0], 26); ctx.set_source_rgba(*ICE, 0.5 * km); ctx.set_line_width(3); ctx.stroke()
            gx, gy = merc_xy(-42, 73, mx, my); ax, ay = merc_xy(18, 5, mx, my)
            kl = eout(prog(t, S[1] + 0.5, S[1] + 0.9)) * km
            chip(ctx, "GROENLANDIA", gx, gy, 34, ICE, alpha=kl)
            chip(ctx, "ÁFRICA", ax, ay, 40, AMB, alpha=eout(prog(t, S[1] + 1.0, S[1] + 1.4)) * km)
            ke = eout(prog(t, S[1] + 1.5, S[1] + 1.9)) * km
            if ke > 0:
                text(ctx, "≈ ?", (gx + ax) / 2 + 150, (gy + ay) / 2 - 40, 110, (1, 1, 1, ke))
            ctx.restore()
            chip(ctx, "MAPA MERCATOR (EL DE LA ESCUELA)", W / 2, 440 - 10, 30, (1, 1, 1), alpha=km * eout(prog(t, S[1] + 0.3, S[1] + 0.7)))
        kt = eout(prog(t, split, split + 0.5)) * k
        if kt > 0:
            # tamaño real: África (≈1:1 cerca del ecuador) y Groenlandia con el ancho corregido, misma escala
            sc = 0.95
            put(ctx, SF_AFR, SIL_AFR, W / 2 + 60, 1000, sc * (0.85 + 0.15 * kt), kt)
            gx = W / 2 - 300 + 120 * ease(prog(t, split + 0.4, split + 1.4)); gy = 640
            put(ctx, SF_GRL, SIL_GRL, gx, gy, sc * (0.85 + 0.15 * kt), kt)
            chip(ctx, "GROENLANDIA", gx, gy + 190, 30, ICE, alpha=kt)
            chip(ctx, "TAMAÑO REAL", W / 2, 440, 34, AUR, alpha=kt)
            kx = eout(prog(t, split + 0.9, split + 1.3)) * k
            if kx > 0:
                v = 1 + 13 * ease(prog(t, split + 0.9, split + 1.9))
                bump = 1 + 0.25 * math.exp(-max(0, t - split - 1.9) * 7) * (t > split + 1.9)
                ctx.save(); ctx.translate(W / 2 + 60, 1020); ctx.scale(bump, bump)
                text(ctx, f"×{int(v)}", 0, 60, 230, (*NAVY, kx * 0.6), shadow=False)
                text(ctx, f"×{int(v)}", 0, 50, 220, (1, 1, 1, kx)); ctx.restore()

    # ---- 2: ubicación — globo ártico, misil, radar 3D
    if S[2] - 0.2 <= t < S[3] + 0.2:
        k = scene_k(t, 2)
        lonc = key(t, [(S[2], -10), (S[2] + 2.0, -45), (S[2] + D[2] * 0.68, -60), (S[3], -66)])
        sc = key(t, [(S[2], 0.62), (S[2] + 2.0, 0.78), (S[2] + D[2] * 0.68, 0.82), (S[3], 1.25)])
        cx, cy = W / 2, key(t, [(S[2], 1050), (S[2] + D[2] * 0.68, 1000), (S[3], 1060)])
        glow(ctx, cx, cy, 700 * sc * 0.9, 700 * sc * 1.25, (0.3, 0.9, 1), 0.28 * k)
        ov = [0.9 * ease(prog(t, S[2] + 0.4, S[2] + 1.0)), 0.55 * ease(prog(t, S[2] + 1.6, S[2] + 2.2)), 0.55 * ease(prog(t, S[2] + 1.6, S[2] + 2.2))]
        ctx.save(); ctx.translate(0, (1 - k) * 300)
        gq.paint_globe(ctx, G1, cx, cy, lonc, scale=sc, alpha=k, overlay_alphas=ov, cloud_drift=t * 0.0005)
        a3 = S[2] + 2.0; fr = ease(prog(t, a3, a3 + 2.6))
        km = k * (1 - 0.5 * ease(prog(t, S[2] + D[2] * 0.68, S[2] + D[2] * 0.68 + 0.5)))
        if fr > 0:
            draw_path(ctx, G1, MISSILE, fr, lonc, cx, cy, sc, RED, width=6, alpha=km, lift=True)
        for ll, lab, col, dy in (((40, 58), "RUSIA", RED, 0), ((-100, 44), "EE.UU.", USB, 0)):
            x, y, z = gproj(G1, ll, lonc, cx, cy, sc)
            if z > 0: chip(ctx, lab, x, y + dy, 34, col, fg=(1, 1, 1), alpha=k * eout(prog(t, S[2] + 1.8, S[2] + 2.3)))
        kd = eout(prog(t, a3 + 1.0, a3 + 1.4)) * k * (1 - ease(prog(t, S[2] + D[2] * 0.68, S[2] + D[2] * 0.68 + 0.4)))
        chip(ctx, "LA RUTA MÁS CORTA CRUZA EL ÁRTICO", W / 2, 470, 32, RED, fg=(1, 1, 1), alpha=kd)
        px, py, pz = gproj(G1, PITUFFIK, lonc, cx, cy, sc)
        a4 = S[2] + D[2] * 0.68
        kp = eout(prog(t, a4 - 0.2, a4 + 0.2)) * k
        if kp > 0 and pz > 0:
            for j in range(3):
                ph = ((t - a4) * 0.8 + j / 3) % 1
                ctx.new_path(); ctx.arc(px, py, 20 + ph * 220, 0, 2 * math.pi); ctx.set_source_rgba(*AUR, kp * (1 - ph) * 0.9); ctx.set_line_width(4); ctx.stroke()
            ctx.new_path(); ctx.arc(px, py, 11, 0, 2 * math.pi); ctx.set_source_rgba(*AUR, kp); ctx.fill()
        ctx.restore()
        kr = eout(prog(t, a4 + 0.1, a4 + 0.7)) * k
        if kr > 0:
            ry = 760 - 120 * (1 - kr)
            draw3d.append((RADAR, t - a4, W / 2 + 10, ry, 0.8 * (0.7 + 0.3 * kr), kr))
            draw3d.append(("label", lambda c, kr=kr, ry=ry: chip(c, "RADAR DE PITUFFIK · EE.UU.", W / 2, ry + 250, 36, AUR, alpha=kr)))
        tag(ctx, "1", "UBICACIÓN", S[2] - 0.1, S[3], t, RED)

    # ---- 3: tierras raras
    if S[3] - 0.2 <= t < S[4] + 0.2:
        k = scene_k(t, 3)
        ks = eout(prog(t, S[3] - 0.1, S[3] + 0.6)) * k
        put(ctx, SF_GRL_A, SIL_GRL_A, W / 2 - 220, 840 - (1 - ks) * 200, 2.3 + 0.12 * prog(t, S[3], S[4]), 0.9 * ks, rot=-0.03)
        # yacimientos del sur (Kvanefjeld / Tanbreez, cerca de Narsaq)
        sx, sy = W / 2 - 220 - 40, 840 + 345
        for j in range(3):
            ph = (t * 0.9 + j / 3) % 1
            ctx.new_path(); ctx.arc(sx, sy, 10 + ph * 90, 0, 2 * math.pi); ctx.set_source_rgba(*AMB, ks * (1 - ph)); ctx.set_line_width(4); ctx.stroke()
        ctx.new_path(); ctx.arc(sx, sy, 12, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, ks); ctx.fill()
        kc = eout(prog(t, S[3] + 1.2, S[3] + 1.5)) * k
        v = 1.5 * ease(prog(t, S[3] + 1.2, S[3] + 2.6))
        text(ctx, f"{v:.1f}".replace(".", ","), W / 2 + 230, 820, 200, (*AMB, kc))
        text(ctx, "MILLONES", W / 2 + 230, 890, 56, (1, 1, 1, kc))
        text(ctx, "DE TONELADAS", W / 2 + 230, 945, 40, (1, 1, 1, 0.85 * kc), font=gq.FONT2)
        chip(ctx, "8.ª RESERVA DEL MUNDO · USGS", W / 2 + 230, 1015, 26, AMB, alpha=kc * eout(prog(t, S[3] + 2.4, S[3] + 2.8)))
        a5 = S[3] + D[3] * 0.55
        for j, (fn, lab) in enumerate(((magnet, "IMANES"), (car, "AUTOS ELÉCTRICOS"), (missile_icon, "ARMAS"))):
            kj = eout(prog(t, a5 + j * 0.45, a5 + 0.35 + j * 0.45)) * k
            if kj <= 0: continue
            ix = 200 + j * 340; iy = 1330 + (1 - kj) * 80
            ctx.new_path(); ctx.set_source_rgba(*AMB, 0.5 * kj); ctx.set_line_width(4); ctx.set_dash([10, 8], -t * 40); ctx.move_to(sx, sy + 20); ctx.line_to(ix, iy - 80); ctx.stroke(); ctx.set_dash([])
            ctx.new_path(); ctx.arc(ix, iy, 92, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.08 * kj); ctx.fill_preserve(); ctx.set_source_rgba(*AMB, kj); ctx.set_line_width(4); ctx.stroke()
            fn(ctx, ix, iy, 0.9 * (0.6 + 0.4 * kj), kj) if fn is not car else car(ctx, ix, iy - 4, 0.85 * (0.6 + 0.4 * kj), kj, AUR)
            chip(ctx, lab, ix, iy + 128, 30, (1, 1, 1), alpha=kj)
        tag(ctx, "2", "TIERRAS RARAS", S[3] - 0.1, S[4], t, AMB)

    # ---- 4: rutas árticas
    if S[4] - 0.2 <= t < S[5] + 0.2:
        k = scene_k(t, 4)
        lonc = key(t, [(S[4] - 0.2, 40), (S[5], 85)]); sc = key(t, [(S[4] - 0.2, 0.85), (S[5], 0.95)]); cx, cy = W / 2, 1010
        glow(ctx, cx, cy, 700 * sc * 0.9, 700 * sc * 1.25, (0.3, 0.9, 1), 0.25 * k)
        ctx.save(); rot = (1 - k) * 0.3
        gq.paint_globe(ctx, G2, cx, cy, lonc, scale=sc, alpha=k, overlay_alphas=[0.85], cloud_drift=t * 0.0005)
        # casquete de hielo que se achica
        melt = ease(prog(t, S[4] + 0.6, S[4] + 2.6)); lat_ice = 72 + 12 * melt
        ctx.new_path()
        for i in range(73):
            x, y, z = gproj(G2, (i * 5, lat_ice), lonc, cx, cy, sc); ctx.line_to(x, y)
        ctx.close_path(); ctx.set_source_rgba(0.92, 0.97, 1, 0.55 * k * (1 - 0.6 * melt)); ctx.fill()
        a6 = S[4] + D[4] * 0.42
        fs = ease(prog(t, a6, a6 + 2.2)); fa = ease(prog(t, a6 + 0.3, a6 + 1.5))
        if fs > 0: draw_path(ctx, G2, SUEZ_D, fs, lonc, cx, cy, sc, RED, width=6, dash=[14, 10], alpha=k)
        if fa > 0: draw_path(ctx, G2, ARCTIC_D, fa, lonc, cx, cy, sc, AUR, width=8, alpha=k)
        for ll, lab, col in (((128, 38), "ASIA", (1, 1, 1)), ((10, 50), "EUROPA", (1, 1, 1))):
            x, y, z = gproj(G2, ll, lonc, cx, cy, sc)
            if z > 0: chip(ctx, lab, x, y - 50, 30, col, alpha=k * eout(prog(t, S[4] + 0.8, S[4] + 1.2)))
        kd = eout(prog(t, a6 + 1.6, a6 + 2.0)) * k
        if kd > 0:
            chip(ctx, "VÍA SUEZ", 250, 1500, 30, RED, fg=(1, 1, 1), alpha=kd)
            chip(ctx, "VÍA ÁRTICO: 10–15 DÍAS MENOS", 680, 1500, 30, AUR, alpha=kd)
        ctx.restore()
        tag(ctx, "3", "RUTAS NUEVAS", S[4] - 0.1, S[5], t, AUR)

    # ---- 5: línea de tiempo — enero (fuerza) / septiembre (acuerdo, +2 bases)
    if S[5] - 0.2 <= t < S[6] + 0.2:
        k = scene_k(t, 5); split = S[5] + D[5] * 0.40
        pan = -380 * ease(prog(t, split - 0.2, split + 0.8))
        ctx.save(); ctx.translate(pan + (1 - k) * 600, 0)
        ly = 640
        ctx.new_path(); ctx.move_to(120, ly); ctx.line_to(120 + 1500 * eout(prog(t, S[5] - 0.1, S[5] + 0.9)), ly); ctx.set_source_rgba(1, 1, 1, 0.5 * k); ctx.set_line_width(5); ctx.stroke()
        for x, lab, col, a in ((300, "ENE 2026", RED, S[5] + 0.2), (680, "SEP 2026", AUR, split), (1060, "HOY", ICE, split + 1.8)):
            kk = eout(prog(t, a, a + 0.3)) * k
            ctx.new_path(); ctx.arc(x, ly, 18 * kk, 0, 2 * math.pi); ctx.set_source_rgba(*col, kk); ctx.fill()
            text(ctx, lab, x, ly - 45, 44, (1, 1, 1, kk))
        # enero
        kj = eout(prog(t, S[5] + 0.5, S[5] + 0.9)) * k
        if kj > 0:
            shake = 6 * math.sin(t * 50) * math.exp(-(t - S[5] - 0.5) * 3)
            gq.rrect(ctx, 300 - 210 + shake, 720, 420, 300, 28); ctx.set_source_rgba(*RED, 0.18 * kj); ctx.fill_preserve(); ctx.set_source_rgba(*RED, kj); ctx.set_line_width(4); ctx.stroke()
            ctx.new_path(); ctx.move_to(300 + shake, 760); ctx.line_to(355 + shake, 860); ctx.line_to(245 + shake, 860); ctx.close_path(); ctx.set_source_rgba(*RED, kj); ctx.fill()
            text(ctx, "!", 300 + shake, 850, 70, (1, 1, 1, kj), shadow=False)
            text(ctx, "TRUMP NO", 300 + shake, 930, 44, (1, 1, 1, kj)); text(ctx, "DESCARTA LA FUERZA", 300 + shake, 980, 34, (1, 1, 1, kj))
        # septiembre
        ks = eout(prog(t, split + 0.2, split + 0.6)) * k
        if ks > 0:
            gq.rrect(ctx, 680 - 230, 720, 460, 300, 28); ctx.set_source_rgba(*AUR, 0.14 * ks); ctx.fill_preserve(); ctx.set_source_rgba(*AUR, ks); ctx.set_line_width(4); ctx.stroke()
            text(ctx, "ACUERDO", 680, 800, 56, (*AUR, ks)); text(ctx, "EE.UU. · DINAMARCA", 680, 860, 34, (1, 1, 1, ks)); text(ctx, "· GROENLANDIA", 680, 905, 34, (1, 1, 1, ks))
            text(ctx, "22 DE SEPTIEMBRE", 680, 975, 30, (1, 1, 1, 0.7 * ks), font=gq.FONT2)
        ctx.restore()
        # bases: 1 existente (radar 3D) + 2 nuevas (contorno)
        kb = eout(prog(t, split + 1.4, split + 1.8)) * k
        if kb > 0:
            draw3d.append((RADAR, t - split, 250, 1250, 0.55, kb))
            draw3d.append(("label", lambda c, kb=kb: chip(c, "BASE ACTUAL", 250, 1450, 28, ICE, alpha=kb)))
            for j in range(2):
                kn = eout(prog(t, split + 2.1 + j * 0.4, split + 2.5 + j * 0.4)) * k
                bx = 620 + j * 270; by = 1250 + (1 - kn) * 60
                gq.rrect(ctx, bx - 105, by - 105, 210, 210, 30); ctx.set_source_rgba(*AUR, 0.1 * kn); ctx.fill_preserve()
                ctx.set_dash([16, 10], t * 20); ctx.set_source_rgba(*AUR, kn); ctx.set_line_width(5); ctx.stroke(); ctx.set_dash([])
                text(ctx, "+1", bx, by + 25, 90, (*AUR, kn))
            chip(ctx, "2 BASES NUEVAS · SIN FECHA AÚN", 755, 1450, 28, AUR, alpha=eout(prog(t, split + 2.9, split + 3.3)) * k)

    # ---- 6: el giro — banderas y frases
    if S[6] - 0.2 <= t < S[7] + 0.2:
        k = scene_k(t, 6)
        kg = eout(prog(t, S[6] + 0.1, S[6] + 0.6)) * k
        a7 = S[6] + D[6] * 0.62
        sep = ease(prog(t, a7, a7 + 0.6))
        flag_grl(ctx, W / 2 - 230 * sep - (1 - kg) * 700, 700, 360, kg, t)
        kd = eout(prog(t, a7, a7 + 0.5)) * k
        if kd > 0:
            flag_dnk(ctx, W / 2 + 230 + (1 - kd) * 700, 700, 340, kd, t)
            text(ctx, "+", W / 2, 730, 110, (1, 1, 1, kd))
        km = eout(prog(t, S[6] + D[6] * 0.25, S[6] + D[6] * 0.25 + 0.4)) * k
        if km > 0:
            shield(ctx, 210, 1060, 1.0 * (0.7 + 0.3 * km), USB, km)
            text(ctx, "BUSCA UNA MISIÓN", 300, 1050, 52, (1, 1, 1, km), anchor="l")
            text(ctx, "DE LA OTAN", 300, 1110, 52, (*USB, km), anchor="l")
        if kd > 0:
            text(ctx, "PREFIERE SEGUIR", 300, 1260, 52, (1, 1, 1, kd), anchor="l")
            text(ctx, "CON DINAMARCA", 300, 1320, 52, (1, 0.45, 0.5, kd), anchor="l")
            ctx.new_path(); ctx.arc(210, 1265, 48, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.45, 0.5, 0.25 * kd); ctx.fill_preserve(); ctx.set_source_rgba(1, 0.45, 0.5, kd); ctx.set_line_width(5); ctx.stroke()
            text(ctx, "DK", 210, 1283, 44, (1, 1, 1, kd), shadow=False)
        chip(ctx, "PRIMER MINISTRO J.-F. NIELSEN · REUTERS, 9/12", W / 2, 1450, 24, (1, 1, 1), alpha=0.85 * eout(prog(t, S[6] + 1.0, S[6] + 1.4)) * k)
        tag(ctx, "", "EL GIRO", S[6] - 0.1, S[7], t, RED)

    # ---- 7: las dos posturas (pantalla dividida)
    if S[7] - 0.2 <= t < S[8] + 0.2:
        k = scene_k(t, 7)
        kl = eout(prog(t, S[7] - 0.1, S[7] + 0.5)) * k; kr2 = eout(prog(t, S[7] + D[7] * 0.45, S[7] + D[7] * 0.45 + 0.5)) * k
        ctx.save(); ctx.translate(-(1 - kl) * 600, 0)
        ctx.new_path(); ctx.move_to(0, 520); ctx.line_to(600, 520); ctx.line_to(480, 1480); ctx.line_to(0, 1480); ctx.close_path()
        ctx.set_source_rgba(*USB, 0.16 * kl); ctx.fill()
        shield(ctx, 270, 830, 1.5, USB, kl)
        text(ctx, "WASHINGTON", 270, 1060, 58, (1, 1, 1, kl)); text(ctx, "SEGURIDAD", 270, 1135, 52, (*USB, kl))
        ctx.restore()
        ctx.save(); ctx.translate((1 - kr2) * 600, 0)
        ctx.new_path(); ctx.move_to(620, 520); ctx.line_to(W, 520); ctx.line_to(W, 1480); ctx.line_to(500, 1480); ctx.close_path()
        ctx.set_source_rgba(*AUR, 0.14 * kr2); ctx.fill()
        flag_grl(ctx, 800, 830, 260, kr2, t)
        text(ctx, "GROENLANDIA", 800, 1060, 54, (1, 1, 1, kr2)); text(ctx, "DECIDIR", 800, 1135, 52, (*AUR, kr2)); text(ctx, "SU FUTURO", 800, 1190, 52, (*AUR, kr2))
        ctx.restore()
        rk.headline(ctx, "DOS MIRADAS", S[7], S[8], t, WHITE, 84, 300)

    # ---- 8: cierre
    if t >= S[8] - 0.2:
        k = eout(prog(t, S[8] - 0.1, S[8] + 0.4))
        put(ctx, SF_GRL, SIL_GRL, W / 2, 900, 2.0 + 0.1 * prog(t, S[8], TOTAL), 0.35 * k)
        text(ctx, "¿VOS QUÉ", W / 2, 820, 120, (1, 1, 1, k)); text(ctx, "PENSÁS?", W / 2, 950, 130, (*AUR, k))
        kc = eout(prog(t, S[8] + 0.8, S[8] + 1.2))
        if kc > 0:
            gq.rrect(ctx, W / 2 - 330, 1080, 660, 110, 55); ctx.set_source_rgba(1, 1, 1, kc); ctx.fill()
            ctx.new_path(); ctx.move_to(W / 2 - 200, 1185); ctx.line_to(W / 2 - 230, 1230); ctx.line_to(W / 2 - 160, 1188); ctx.close_path(); ctx.fill()
            text(ctx, "TE LEO EN LOS COMENTARIOS", W / 2, 1150, 38, (*NAVY, kc), shadow=False)
    gq.end_card(ctx, t, S[8] + D[8] * 0.62, W, H, cy=930)

    # 3D y etiquetas que van encima del 3D
    if draw3d:
        sf.flush()
        for it in draw3d:
            if it[0] != "label": it[0].draw(arr, max(0, it[1]), it[2], it[3], scale=it[4], alpha=it[5])
        sf.mark_dirty()
        for it in draw3d:
            if it[0] == "label": it[1](ctx)
    rk.bands(ctx, top=1, bot=1520)
    caps.draw(ctx, t, W)
    rk.fade(ctx, t, TOTAL)
    sf.flush(); return arr


SFX = [("boom", 1.7, 0.3), ("boom", S[0] + D[0] * 0.40, 0.4), ("whoosh", S[1] - 0.2, 0.3), ("ding", S[1] + D[1] * 0.47 + 1.9, 0.25),
       ("whoosh", S[2] + 2.0, 0.3), ("pop", S[2] + D[2] * 0.68, 0.3), ("ding", S[3] + 2.6, 0.2), ("pop", S[3] + D[3] * 0.55, 0.25),
       ("whoosh", S[4] + D[4] * 0.42 + 0.3, 0.25), ("boom", S[5] + 0.5, 0.3), ("pop", S[5] + D[5] * 0.4 + 0.2, 0.25), ("pop", S[6] + D[6] * 0.62, 0.25),
       ("whoosh", S[7] + D[7] * 0.45, 0.25), ("ding", S[8] + 0.8, 0.2)]

if __name__ == "__main__":
    rk.run(frame, tl, OUT, "groenlandia", "Por que todos quieren Groenlandia", SFX, style="cinematic", seed=214,
           stills=[1.0, 2.0, S[0] + 3.2, S[1] + 1.8, S[1] + 4.2, S[2] + 1.5, S[2] + 4.2, S[2] + 6.8,
                   S[3] + 2.0, S[3] + 5.0, S[4] + 2.0, S[4] + 4.8, S[5] + 1.6, S[5] + 5.6, S[6] + 2.5, S[6] + 5.5,
                   S[7] + 1.0, S[7] + 3.5, S[8] + 1.5, S[8] + 3.2])
