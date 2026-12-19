"""GeoQuark video toolkit: realistic Earth, captions, voice, music, rendering."""
import math, os, sys, json, subprocess, warnings
import numpy as np, cv2, cairocffi as cairo
warnings.filterwarnings("ignore")

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache"); os.makedirs(CACHE, exist_ok=True)
FPS = 30

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)

# ---------------------------------------------------------------- textures
TW, TH = 4096, 2048
def _fbm(seed, octs=7, base=4, w=TW, h=TH):
    r = np.random.default_rng(seed); acc = np.zeros((h, w), np.float32); amp = 1; tot = 0
    for o in range(octs):
        n = base * 2 ** o
        small = r.random((max(2, n // 2), n)).astype(np.float32)
        small = np.concatenate([small, small[:, :1]], 1)
        big = cv2.resize(small, (w + w // n, h), interpolation=cv2.INTER_CUBIC)[:, :w]
        acc += big * amp; tot += amp; amp *= 0.5
    return acc / tot

def _world():
    import geopandas as gpd
    return gpd.read_file(gpd.datasets.get_path("naturalearth_lowres"))

def _ll2px(lon, lat):
    return (lon + 180) / 360 * TW, (90 - lat) / 180 * TH

def _rings(geom):
    polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    for p in polys:
        yield np.array(p.exterior.coords)
        for i in p.interiors: yield np.array(i.coords)

def country_mask(isos=None, names=None):
    w = _world(); m = np.zeros((TH, TW), np.uint8)
    sel = w if isos is None and names is None else w[w.iso_a3.isin(isos or []) | w.name.isin(names or [])]
    for g in sel.geometry:
        polys = [g] if g.geom_type == "Polygon" else list(g.geoms)
        for p in polys:
            ext = np.array(p.exterior.coords); x, y = _ll2px(ext[:, 0], ext[:, 1])
            cv2.fillPoly(m, [np.stack([x, y], 1).astype(np.int32)], 255, lineType=cv2.LINE_AA)
            for i in p.interiors:
                a = np.array(i.coords); x, y = _ll2px(a[:, 0], a[:, 1])
                cv2.fillPoly(m, [np.stack([x, y], 1).astype(np.int32)], 0, lineType=cv2.LINE_AA)
    return m

def borders_mask():
    w = _world(); m = np.zeros((TH, TW), np.uint8)
    for g in w.geometry:
        for ring in _rings(g):
            x, y = _ll2px(ring[:, 0], ring[:, 1])
            pts = np.stack([x, y], 1)
            # skip segments crossing the dateline
            seg = [pts[0]]
            for p in pts[1:]:
                if abs(p[0] - seg[-1][0]) > TW / 2:
                    if len(seg) > 1: cv2.polylines(m, [np.array(seg, np.int32)], False, 255, 2, cv2.LINE_AA)
                    seg = []
                seg.append(p)
            if len(seg) > 1: cv2.polylines(m, [np.array(seg, np.int32)], False, 255, 2, cv2.LINE_AA)
    return m

def textures():
    f = os.path.join(CACHE, "tex.npz")
    if os.path.exists(f):
        d = np.load(f); return {k: d[k] for k in d.files}
    land = country_mask().astype(np.float32) / 255
    lat = np.linspace(90, -90, TH, dtype=np.float32)[:, None] * np.ones((1, TW), np.float32)
    n1 = _fbm(3, 7, 6); n2 = _fbm(7, 6, 8)
    dist = cv2.distanceTransform((land < 0.5).astype(np.uint8), cv2.DIST_L2, 5)  # ocean distance to land
    dd = np.clip(dist / 50, 0, 1)[..., None]
    shallow = np.array([0.52, 0.30, 0.07], np.float32); deep = np.array([0.30, 0.12, 0.03], np.float32)  # BGR
    ocean = shallow * (1 - dd) + deep * dd
    alat = np.abs(lat)
    desert = np.clip(1 - np.abs(alat - 24) / 12, 0, 1) * np.clip((n1 - 0.38) * 3, 0, 1)
    forest = np.clip(1 - alat / 25, 0, 1) * 0.8 + np.clip(1 - np.abs(alat - 52) / 14, 0, 1) * 0.6
    green = np.array([0.18, 0.40, 0.20], np.float32); dark = np.array([0.10, 0.26, 0.12], np.float32)
    sand = np.array([0.46, 0.66, 0.80], np.float32); tundra = np.array([0.40, 0.48, 0.52], np.float32)
    lc = green * (1 - forest[..., None]) + dark * forest[..., None]
    lc = lc * (1 - desert[..., None]) + sand * desert[..., None]
    tun = np.clip((alat - 58) / 10, 0, 1)[..., None]; lc = lc * (1 - tun) + tundra * tun
    lc *= (0.85 + 0.3 * n2)[..., None]
    col = ocean * (1 - land[..., None]) + lc * land[..., None]
    ice = np.clip((alat - 72 + 5 * n1) / 3, 0, 1)
    ice = np.maximum(ice, land * np.clip((lat - 60) / 4, 0, 1) * (np.abs(np.linspace(-180, 180, TW)[None, :] + 42) < 30))  # greenland
    col = col * (1 - ice[..., None]) + np.array([0.97, 0.95, 0.93], np.float32) * ice[..., None]
    tex = np.clip(col * 255, 0, 255).astype(np.uint8)
    cl = _fbm(99, 7, 6); cloud = (np.clip((cl - 0.57) * 3.0, 0, 1) * 190).astype(np.uint8)
    rng = np.random.default_rng(8)
    lights = (_fbm(42, 5, 10) > 0.52) & (rng.random((TH, TW)) > 0.92) & (land > 0.5) & (alat < 65)
    lights = (cv2.GaussianBlur(lights.astype(np.float32), (5, 5), 0) * 255 * 2.5).clip(0, 255).astype(np.uint8)
    spec = ((1 - land) * 255).astype(np.uint8)
    borders = borders_mask()
    np.savez(f, tex=tex, cloud=cloud, lights=lights, spec=spec, borders=borders)
    return dict(tex=tex, cloud=cloud, lights=lights, spec=spec, borders=borders)

# ---------------------------------------------------------------- globe
class Globe:
    """Orthographic globe of pixel radius R. lat0 = latitude at center. lon changes per frame cheaply."""
    def __init__(self, R, lat0=10, light=(-0.55, 0.45, 0.70), night=True, borders=0.0, atmos=True):
        self.T = textures(); self.R = R; self.lat0 = lat0; self.night = night; self.borders = borders
        D = self.D = 2 * R + 4
        yy, xx = np.mgrid[0:D, 0:D].astype(np.float32)
        u = (xx - D / 2 + .5) / R; v = (yy - D / 2 + .5) / R
        rr = np.sqrt(u * u + v * v); z = np.sqrt(np.clip(1 - rr * rr, 0, 1))
        y = -v; ph = math.radians(lat0)
        p1y = y * math.cos(ph) + z * math.sin(ph); p1z = -y * math.sin(ph) + z * math.cos(ph)
        self.lat = np.arcsin(np.clip(p1y, -1, 1)); lon = np.arctan2(u, np.maximum(p1z, -1))
        self.MX0 = ((lon / (2 * np.pi) + .5) * TW).astype(np.float32); self.MY = ((.5 - self.lat / np.pi) * TH).astype(np.float32)
        Lv = np.array(light, np.float32); Lv /= np.linalg.norm(Lv)
        nd = u * Lv[0] + y * Lv[1] + z * Lv[2]
        diff = np.clip(nd, 0, 1); day = np.clip((nd + 0.08) / 0.25, 0, 1)
        self.shade = cv2.merge([((0.04 + 1.0 * diff ** 0.8).clip(0, 1) * 255).astype(np.uint8)] * 3)
        Hh = Lv + np.array([0, 0, 1], np.float32); Hh /= np.linalg.norm(Hh)
        sp = np.clip(u * Hh[0] + y * Hh[1] + z * Hh[2], 0, 1) ** 90 * 110
        self.specg = sp.astype(np.uint8)
        self.nightw = ((1 - day) * 255).astype(np.uint8)
        rim = np.clip((1 - z) ** 2.5 * 1.4, 0, 1) * (0.15 + 0.85 * np.clip(nd + 0.3, 0, 1)) * (1 if atmos else 0)
        self.rim = np.dstack([rim * 255, rim * 160, rim * 76]).astype(np.uint8)
        self.mask = (np.clip(R - rr * R + .5, 0, 1) * 255).astype(np.uint8)
        self.overlays = []  # (mask_tex uint8 TWxTH, BGR color, alpha)

    def add_overlay(self, mask_tex, bgr, alpha=0.75):
        self.overlays.append([mask_tex, np.array(bgr, np.float32), alpha])

    def rgba(self, lon_center=0.0, cloud_drift=0.0, overlay_alphas=None):
        T = self.T
        off = (lon_center / 360.0) * TW
        MX = self.MX0 + off
        def rm(img, mx=None):
            return cv2.remap(img, MX if mx is None else mx, self.MY, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        px = rm(T["tex"])
        for i, (mt, bgr, al) in enumerate(self.overlays):
            a = overlay_alphas[i] if overlay_alphas else al
            if a <= 0: continue
            m = rm(mt)
            m3 = cv2.merge([m] * 3)
            colimg = np.empty_like(px); colimg[:] = (bgr * 255).astype(np.uint8)
            blend = cv2.addWeighted(px, 1 - a, colimg, a, 0)
            px = np.where(m3 > 0, (px * (1 - m3 / 255.0) + blend * (m3 / 255.0)).astype(np.uint8), px)
        if self.borders > 0:
            b = rm(T["borders"]); b = (b.astype(np.float32) * self.borders).astype(np.uint8)
            px = cv2.add(px, cv2.merge([b, b, b]) // 2)
        c = rm(T["cloud"], MX + cloud_drift * TW)
        c3 = cv2.merge([c] * 3)
        px = cv2.subtract(px, cv2.multiply(px, c3, scale=1 / 255)); px = cv2.add(px, c3)
        px = cv2.multiply(px, self.shade, scale=1 / 255)
        s = cv2.multiply(rm(T["spec"]), self.specg, scale=1 / 255); s = cv2.multiply(s, 255 - c, scale=1 / 255)
        px = cv2.add(px, cv2.merge([s, s, s]))
        if self.night:
            lg = cv2.multiply(rm(T["lights"]), self.nightw, scale=1 / 255)
            lg = cv2.multiply(lg, 255 - c, scale=1 / 400)
            px = cv2.add(px, cv2.merge([(lg * 0.45).astype(np.uint8), (lg * 0.8).astype(np.uint8), lg]))
        px = cv2.add(px, self.rim)
        m3 = cv2.merge([self.mask] * 3); px = cv2.multiply(px, m3, scale=1 / 255)
        return np.ascontiguousarray(cv2.merge([px[..., 0], px[..., 1], px[..., 2], self.mask]))

    def project(self, lon, lat, lon_center):
        """screen offset (dx,dy) from globe center and visibility z for a lon/lat point."""
        la, lo = math.radians(lat), math.radians(lon - lon_center)
        x = math.cos(la) * math.sin(lo); y = math.sin(la); z = math.cos(la) * math.cos(lo)
        ph = math.radians(self.lat0)
        y2 = y * math.cos(ph) - z * math.sin(ph); z2 = y * math.sin(ph) + z * math.cos(ph)
        return x * self.R, -y2 * self.R, z2

def surface(arr):
    h, w = arr.shape[:2]
    return cairo.ImageSurface.create_for_data(memoryview(arr.reshape(-1)), cairo.FORMAT_ARGB32, w, h, w * 4)

def paint_globe(ctx, globe, cx, cy, lon, scale=1.0, alpha=1.0, **kw):
    arr = globe.rgba(lon, **kw); s = surface(arr)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(scale, scale)
    ctx.set_source_surface(s, -globe.D / 2, -globe.D / 2); ctx.paint_with_alpha(alpha); ctx.restore(); s.finish()

class Moon:
    def __init__(self, R, light=(-0.55, 0.45, 0.70), lat0=0.0):
        self.R = R; D = self.D = 2 * R + 4
        n = _fbm(55, 6, 4, 1024, 512)
        tex = (0.55 + 0.35 * n)
        r = np.random.default_rng(9)
        for _ in range(90):
            cx, cy, rad = r.uniform(0, 1024), r.uniform(60, 452), r.uniform(4, 40)
            cv2.circle(tex, (int(cx), int(cy)), int(rad), float(r.uniform(0.35, 0.55)), -1, cv2.LINE_AA)
            cv2.circle(tex, (int(cx), int(cy)), int(rad), 0.85, max(1, int(rad / 6)), cv2.LINE_AA)
        mare = (_fbm(77, 4, 3, 1024, 512) > 0.55)
        tex = np.where(mare, tex * 0.6, tex); tex = cv2.GaussianBlur(tex, (3, 3), 0)
        yy, xx = np.mgrid[0:D, 0:D].astype(np.float32)
        u = (xx - D / 2 + .5) / R; v = (yy - D / 2 + .5) / R; rr = np.sqrt(u * u + v * v); z = np.sqrt(np.clip(1 - rr * rr, 0, 1))
        ph = math.radians(lat0); yy_ = -v
        p1y = yy_ * math.cos(ph) + z * math.sin(ph); p1z = -yy_ * math.sin(ph) + z * math.cos(ph)
        lat = np.arcsin(np.clip(p1y, -1, 1)); lon = np.arctan2(u, p1z)
        self.lat0 = lat0
        mx = ((lon / (2 * np.pi) + .5) * 1024).astype(np.float32); my = ((.5 - lat / np.pi) * 512).astype(np.float32)
        g = cv2.remap(tex.astype(np.float32), mx, my, cv2.INTER_LINEAR)
        Lv = np.array(light, np.float32); Lv /= np.linalg.norm(Lv)
        diff = np.clip(u * Lv[0] - v * Lv[1] + z * Lv[2], 0, 1)
        c = np.clip(g * (0.05 + 1.0 * diff ** 0.9), 0, 1)
        self.latmap = lat
        m = np.clip(R - rr * R + .5, 0, 1)
        self.arr = np.ascontiguousarray(np.dstack([c * m * 0.95 * 255, c * m * 0.97 * 255, c * m * 255, m * 255]).astype(np.uint8))
    def project(self, lon, lat):
        la, lo = math.radians(lat), math.radians(lon)
        x = math.cos(la) * math.sin(lo); y = math.sin(la); z = math.cos(la) * math.cos(lo)
        ph = math.radians(self.lat0)
        y2 = y * math.cos(ph) - z * math.sin(ph); z2 = y * math.sin(ph) + z * math.cos(ph)
        return x * self.R, -y2 * self.R, z2
    def paint(self, ctx, cx, cy, alpha=1.0, scale=1.0):
        s = surface(self.arr); ctx.save(); ctx.translate(cx, cy); ctx.scale(scale, scale)
        ctx.set_source_surface(s, -self.D / 2, -self.D / 2); ctx.paint_with_alpha(alpha); ctx.restore(); s.finish()

# ---------------------------------------------------------------- background & text
def background(W, H, seed=1, nebula=(0.15, 0.25, 0.55)):
    arr = np.zeros((H, W, 4), np.uint8); s = surface(arr); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.02, 0.03, 0.07); g.add_color_stop_rgb(0.5, 0.03, 0.05, 0.12); g.add_color_stop_rgb(1, 0.01, 0.02, 0.05)
    c.set_source(g); c.paint()
    n = cairo.RadialGradient(W / 2, H * 0.45, 0, W / 2, H * 0.45, max(W, H) * 0.6)
    n.add_color_stop_rgba(0, *nebula, 0.22); n.add_color_stop_rgba(1, 0.05, 0.05, 0.15, 0)
    c.set_source(n); c.paint()
    rng = np.random.default_rng(seed)
    for _ in range(int(W * H / 5000)):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        r = rng.choice([0.8, 1.1, 1.6, 2.2], p=[.5, .3, .15, .05]); a = rng.uniform(.2, .9)
        c.set_source_rgba(1, 1, 1, a); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    s.flush(); return arr

FONT = "Inter Display Black"; FONT2 = "Inter Display SemiBold"
def text(ctx, s, x, y, size, rgba=(1, 1, 1, 1), anchor="c", font=FONT, shadow=True):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    xa = ctx.text_extents(s)[4]
    x0 = x - xa / 2 if anchor == "c" else (x if anchor == "l" else x - xa)
    if shadow:
        ctx.set_source_rgba(0, 0, 0, 0.55 * rgba[3]); ctx.move_to(x0 + 3, y + 5); ctx.show_text(s)
    ctx.set_source_rgba(*rgba); ctx.move_to(x0, y); ctx.show_text(s); return xa

def text_w(ctx, s, size, font=FONT):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    return ctx.text_extents(s)[4]

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def chip(ctx, s, x, y, size, fill, fg=(0.05, 0.05, 0.08), alpha=1.0, anchor="c"):
    w = text_w(ctx, s, size) + size * 0.9; h = size * 1.45
    x0 = x - w / 2 if anchor == "c" else (x if anchor == "l" else x - w)
    rrect(ctx, x0, y - h / 2, w, h, h / 2); ctx.set_source_rgba(*fill, alpha); ctx.fill()
    text(ctx, s, x0 + w / 2, y + size * 0.36, size, (*fg, alpha), shadow=False); return x0, w

def glow(ctx, cx, cy, r0, r1, rgb, a):
    g = cairo.RadialGradient(cx, cy, r0, cx, cy, r1)
    g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(1, *rgb, 0)
    ctx.set_source(g); ctx.arc(cx, cy, r1, 0, 2 * math.pi); ctx.fill()

def figure(ctx, x, y, sc, pose, ang, alpha=1.0, col=(1, 1, 1)):
    p = pose
    def L(a, b): return (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)
    head = L((0, -64), (0, -66)); sh = (0, -44)
    hl = L((-20, -8), (-34, -84)); hr = L((22, -6), (34, -84)); el = L((-14, -26), (-24, -62)); er = L((15, -25), (24, -62))
    kl = L((-8, 18), (-26, 14)); kr = L((8, 18), (24, 18)); fl = L((-12, 40), (-30, 40)); fr = L((12, 40), (36, 36))
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(sc, sc)
    for wdt, a, cc in ((16, 0.18, (0.5, 0.8, 1)), (8, 1.0, col)):
        ctx.set_line_width(wdt); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgba(*cc, a * alpha)
        ctx.move_to(*sh); ctx.line_to(0, 0); ctx.stroke()
        ctx.move_to(*sh); ctx.line_to(*el); ctx.line_to(*hl); ctx.stroke()
        ctx.move_to(*sh); ctx.line_to(*er); ctx.line_to(*hr); ctx.stroke()
        ctx.move_to(0, 0); ctx.line_to(*kl); ctx.line_to(*fl); ctx.stroke()
        ctx.move_to(0, 0); ctx.line_to(*kr); ctx.line_to(*fr); ctx.stroke()
        ctx.arc(head[0], head[1], 14, 0, 2 * math.pi); ctx.stroke()
    ctx.restore()

def fmt(n): return f"{int(round(n)):,}".replace(",", ".")

YELLOW = (1, 0.82, 0.25); CYAN = (0.35, 0.9, 1.0); RED = (1, 0.38, 0.35); WHITE = (1, 1, 1)

# ---------------------------------------------------------------- voice
VOICE = None
def liven(a, sr, semis=0.0):
    """voz con más energía: más presencia y compresión. NO cambiar el tono (semis): el pitch-shift suena a voces encimadas."""
    import librosa
    from scipy.signal import butter, lfilter
    a = a.astype(np.float32)
    if semis: a = librosa.effects.pitch_shift(a, sr=sr, n_steps=semis)
    b, c = butter(2, [1800 / (sr / 2), 6000 / (sr / 2)], btype="band"); a = a + 0.45 * lfilter(b, c, a)  # presencia
    b, c = butter(2, 90 / (sr / 2), btype="high"); a = lfilter(b, c, a)
    env = np.sqrt(np.convolve(a * a, np.ones(int(sr * 0.02)) / int(sr * 0.02), "same")) + 1e-4
    g = np.minimum(1.0, (0.08 / env) ** 0.45); a = a * g  # compresión suave
    return (a / (np.abs(a).max() + 1e-6) * 0.95).astype(np.float32)

def tts(lines, outdir, speed=1.04, lively=True, lang=None):
    """lines: list of spoken strings. returns durations. lang: "es" (pronuncia c/z a la española) o "es-419" (latino: c/z como s); también por GQ_LANG."""
    lang = lang or os.environ.get("GQ_LANG", "es")
    import soundfile as sf
    from kokoro_onnx import Kokoro
    global VOICE
    os.makedirs(outdir, exist_ok=True)
    VD = os.environ.get("GQ_VOICES", "/home/claude/voices")
    k = Kokoro(os.path.join(VD, "kokoro.onnx"), os.path.join(VD, "voices.bin"))
    st = np.load(os.path.join(HERE, "assets", "geoquark_voice.npy"))
    durs = []
    for i, t in enumerate(lines):
        f = os.path.join(outdir, f"l{i}.wav"); tf = f + ".txt"
        key = f"{t}|{speed}|{lively}|v2" + ("" if lang == "es" else f"|{lang}")
        # caché por contenido: insertar o mover frases no obliga a regenerar las demás
        import hashlib, shutil
        hd = os.path.join(outdir, "bytext"); os.makedirs(hd, exist_ok=True)
        hf = os.path.join(hd, hashlib.md5(key.encode()).hexdigest()[:16] + ".wav")
        if os.path.exists(f) and os.path.exists(tf) and open(tf).read() == key:
            a, sr = sf.read(f)
            if not os.path.exists(hf): shutil.copy(f, hf)
        elif os.path.exists(hf):
            shutil.copy(hf, f); open(tf, "w").write(key); a, sr = sf.read(f)
        else:
            a, sr = k.create(t, voice=st, speed=speed, lang=lang)
            if lively: a = liven(a, sr)
            sf.write(f, a, sr); open(tf, "w").write(key); shutil.copy(f, hf)
        # trim silence
        durs.append(len(a) / sr)
    return durs

class Timeline:
    def __init__(self, durs, lead=0.4, gap=0.4, tail=1.6, gaps=None):
        self.durs = durs; self.starts = []; t = lead
        for i, d in enumerate(durs):
            self.starts.append(t); t += d + (gaps[i] if gaps and i < len(gaps) else gap)
        self.total = self.starts[-1] + durs[-1] + tail
    def S(self, i): return self.starts[i]
    def E(self, i): return self.starts[i] + self.durs[i]

# ---------------------------------------------------------------- captions
class Captions:
    """chunks: per line, list of (display_text, spoken_text_or_None)."""
    def __init__(self, tl, chunks, highlight=(), size=70, y=1500, maxw=900, box=(1, 0.82, 0.25), upper=True, hlcols=None, dim=0.45):
        self.size, self.y, self.maxw, self.box = size, y, maxw, box
        self.upper, self.hlcols, self.dim = upper, hlcols, dim
        self.hl = set(highlight); self.items = []
        for i, ch in enumerate(chunks):
            parts = [(d.replace("...", "…").split(), len(s or d) + 1) for d, s in ch]
            total = sum(n for _, n in parts); acc = 0
            for ws, n in parts:
                a = tl.S(i) + tl.durs[i] * acc / total; b = tl.S(i) + tl.durs[i] * (acc + n) / total
                L = sum(len(w) + 1 for w in ws); wt = []; wa = 0
                for w in ws: wt.append(a + (b - a) * wa / L); wa += len(w) + 1
                self.items.append((a, b, ws, wt, i)); acc += n
    def draw(self, ctx, t, W):
        size = self.size; sp = size * 0.42
        for k, (a, b, ws, wt, li) in enumerate(self.items):
            nb = self.items[k + 1][0] if k + 1 < len(self.items) and self.items[k + 1][4] == li else b + 0.35
            if not (a <= t < nb): continue
            lines, cur, cw = [], [], 0
            for j, w in enumerate(ws):
                wd = w.upper() if self.upper else w
                ww = text_w(ctx, wd, size)
                if cur and cw + sp + ww > self.maxw: lines.append(cur); cur, cw = [], 0
                cur.append((j, wd, ww)); cw += (sp if len(cur) > 1 else 0) + ww
            lines.append(cur)
            pop = eout(prog(t, a, a + 0.15)); y0 = self.y - (len(lines) - 1) * size * 0.63
            for li_, ln in enumerate(lines):
                tw = sum(x[2] for x in ln) + sp * (len(ln) - 1); x = W / 2 - tw / 2; y = y0 + li_ * size * 1.26 + (1 - pop) * 20
                for j, w, ww in ln:
                    said = t >= wt[j]; curw = said and (j + 1 >= len(wt) or t < wt[j + 1])
                    key = ws[j] in self.hl or ws[j].strip("¿?¡!.,…:") in self.hl
                    colr = ((self.hlcols[sum(1 for q in ws[:j] if q in self.hl or q.strip('¿?¡!.,…:') in self.hl) % len(self.hlcols)] if self.hlcols else YELLOW) if (key and said) else WHITE)
                    al = pop * (1.0 if said else self.dim)
                    ctx.save()
                    if said and j < len(wt):
                        bt = t - wt[j]; bnc = 1 + 0.18 * math.exp(-bt * 12) * math.cos(bt * 30) if bt < 0.4 else 1.0
                        ctx.translate(x + ww / 2, y - size * .35); ctx.scale(bnc * (1.06 if curw else 1), bnc * (1.06 if curw else 1)); ctx.translate(-(x + ww / 2), -(y - size * .35))
                    if curw and self.box:
                        rrect(ctx, x - size * 0.16, y - size * 0.86, ww + size * 0.32, size * 1.08, size * 0.18)
                        ctx.set_source_rgba(*self.box, 0.95 * pop); ctx.fill(); colr = (0.04, 0.04, 0.08)
                    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
                    ctx.move_to(x, y); ctx.text_path(w); ctx.set_line_width(size * 0.17); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
                    if not (curw and self.box):
                        ctx.set_source_rgba(0, 0, 0, 0.85 * pop * (1.0 if said else self.dim)); ctx.stroke_preserve()
                    ctx.set_source_rgba(*colr, al if not (curw and self.box) else pop); ctx.fill(); ctx.restore()
                    x += ww + sp

# ---------------------------------------------------------------- end card
_LOGO = {}
def logo_surface(D):
    if D not in _LOGO:
        lg = cv2.imread(os.path.join(HERE, "assets", "logo_perfil.png")); lg = cv2.resize(lg, (D, D), interpolation=cv2.INTER_AREA)
        yy, xx = np.mgrid[0:D, 0:D]; r = np.hypot(xx - D / 2 + .5, yy - D / 2 + .5); a = np.clip((D / 2 - r) / 2 + .5, 0, 1)
        arr = np.ascontiguousarray(np.dstack([lg * a[..., None], a * 255]).astype(np.uint8))
        _LOGO[D] = (arr, surface(arr))
    return _LOGO[D][1]

def wordmark(ctx, cx, y, size, alpha=1.0, sub=True):
    ctx.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(size)
    w1 = ctx.text_extents("GEO")[4]; w2 = ctx.text_extents("QUARK")[4]; x0 = cx - (w1 + w2) / 2
    ctx.set_source_rgba(1, 1, 1, alpha); ctx.move_to(x0, y); ctx.show_text("GEO")
    ctx.set_source_rgba(0.25, 0.9, 1, alpha); ctx.move_to(x0 + w1, y); ctx.show_text("QUARK")
    if sub:
        ctx.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size * 0.35)
        s = "GEOPOLÍTICA & CIENCIA"; ws = ctx.text_extents(s)[4]
        ctx.set_source_rgba(0.9, 0.95, 1, 0.9 * alpha); ctx.move_to(cx - ws / 2, y + size * 0.6); ctx.show_text(s)

def end_card(ctx, t, t0, W, H, cy=None, ylogo_text=290, D=560):
    k = eout(prog(t, t0, t0 + 0.5))
    if k <= 0: return
    cy = cy or H / 2
    ctx.save(); ctx.set_source_rgba(0.02, 0.03, 0.07, 0.85 * k); ctx.paint(); ctx.restore()
    sc = 0.6 + 0.4 * k
    glow(ctx, W / 2, cy, D * 0.3 * sc, D * 0.75 * sc, (0.2, 0.8, 1), 0.35 * k)
    ctx.save(); ctx.translate(W / 2, cy); ctx.scale(sc, sc); ctx.rotate(0.05 * (t - t0))
    ctx.set_source_surface(logo_surface(D), -D / 2, -D / 2); ctx.paint_with_alpha(k); ctx.restore()
    wordmark(ctx, W / 2, ylogo_text + (1 - k) * 40, 120 if W < H else 110, k)

# ---------------------------------------------------------------- FX (edición)
FX = None
def enable_fx(tl, W, H, caps=None, seed=0, punch=0.07, flash=0.35, grain=True, leaks=True):
    """efectos globales de edición: punch-in en cada frase, flash, viñeta, grano, destellos de luz y movimiento de cámara."""
    global FX
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    vig = np.clip(1.0 - 0.38 * np.clip(r - 0.55, 0, 1) ** 1.6, 0, 1)
    vig3 = cv2.merge([(vig * 255).astype(np.uint8)] * 3)
    grains = []
    if grain:
        for _ in range(4):
            g = cv2.resize(rng.normal(0, 3.5, (H // 2, W // 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST)
            gp = np.clip(g, 0, 255).astype(np.uint8); gn = np.clip(-g, 0, 255).astype(np.uint8)
            grains.append((cv2.merge([gp] * 3), cv2.merge([gn] * 3)))
    chunk_starts = [it[0] for it in caps.items] if caps is not None else []
    FX = dict(starts=list(tl.starts), chunks=chunk_starts, W=W, H=H, punch=punch, flash=flash, vig=vig3, grains=grains, leaks=leaks, seed=seed)

def _apply_fx(arr, t):
    F = FX; W, H = F["W"], F["H"]
    img = arr[..., :3]
    # cámara: punch-in al empezar cada frase y un leve rebote en cada bloque de subtítulos
    sc = 1.0; dx = 6 * math.sin(t * 0.9 + F["seed"]); dy = 5 * math.sin(t * 0.7 + 1.3)
    for s0 in F["starts"][1:]:
        if 0 <= t - s0 < 0.6: sc += F["punch"] * (1 - ease((t - s0) / 0.6))
    for c0 in F["chunks"]:
        if 0 <= t - c0 < 0.25: sc += 0.012 * (1 - (t - c0) / 0.25)
    sc += 0.02 * (0.5 + 0.5 * math.sin(t * 0.35))
    M = np.float32([[sc, 0, (1 - sc) * W / 2 + dx], [0, sc, (1 - sc) * H / 2 + dy]])
    img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # flash blanco en cada cambio de frase
    for s0 in F["starts"][1:]:
        if 0 <= t - s0 < 0.18:
            a = F["flash"] * (1 - (t - s0) / 0.18)
            img = cv2.addWeighted(img, 1 - a, np.full_like(img, 255), a, 0)
    # destello de luz (light leak) que cruza la pantalla cada tanto
    if F["leaks"]:
        for k, s0 in enumerate(F["starts"][1::2]):
            u = (t - s0) / 1.2
            if 0 <= u < 1:
                w8, h8 = W // 8, H // 8; x = int((-0.4 + u * 1.8) * w8); band = np.zeros((h8, w8), np.float32)
                cv2.ellipse(band, (x, int(h8 * (0.3 + 0.4 * ((k * 37) % 10) / 10))), (int(w8 * 0.35), int(h8 * 0.6)), 25, 0, 360, 1.0, -1)
                band = cv2.GaussianBlur(band, (0, 0), 12) * math.sin(u * math.pi) * 0.35
                col = np.array([60, 150, 255] if k % 2 else [255, 180, 80], np.float32)
                small = np.clip(band[..., None] * col, 0, 255).astype(np.uint8)
                img = cv2.add(img, cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR))
    img = cv2.multiply(img, F["vig"], scale=1 / 255)
    if F["grains"]:
        gp, gn = F["grains"][int(t * 10) % len(F["grains"])]
        img = cv2.subtract(cv2.add(img, gp), gn)
    out = np.empty_like(arr); out[..., :3] = img; out[..., 3] = 255
    return out

# ---------------------------------------------------------------- render
def render(frame_fn, W, H, total, scenes, outdir, name, only=None, threads=2, crf=21, maxrate="6M"):
    """scenes: list of boundary times [0, t1, ..., total]. Writes outdir/scenes/sN.mp4 and returns list."""
    sd = os.path.join(outdir, "scenes"); os.makedirs(sd, exist_ok=True)
    files = []
    for i in range(len(scenes) - 1):
        f = os.path.join(sd, f"s{i:02d}.mp4"); files.append(f)
        if only is not None and i not in only: continue
        a, b = scenes[i], scenes[i + 1]; n0, n1 = round(a * FPS), round(b * FPS)
        tmp = f[:-4] + ".tmp.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "veryfast", "-crf", str(crf), "-maxrate", maxrate, "-bufsize", "12M", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
        for n in range(n0, n1):
            fr = frame_fn(n / FPS)
            if FX is not None: fr = _apply_fx(fr, n / FPS)
            p.stdin.write(fr.tobytes())
        p.stdin.close()
        if p.wait() == 0: os.replace(tmp, f)
        print("scene", i, n1 - n0, flush=True)
    return files

def still(frame_fn, t, path):
    a = frame_fn(t)
    if FX is not None: a = _apply_fx(a, t)
    cv2.imwrite(path, a[..., :3])

# ---------------------------------------------------------------- audio
def mix_audio(tl, voicedir, out, sfx=(), music_level=0.9, seed=1, mood="curious", style=None, auto_sfx=True, section_styles=None, music_db=-15.0, chapter_starts=None):
    import soundfile as sf
    from scipy.signal import resample_poly, butter, lfilter
    SR = 44100; T = tl.total; N = int(T * SR) + SR; t = np.arange(N) / SR; rng = np.random.default_rng(seed)
    sys.path.insert(0, HERE); import music as _m
    # música por secciones: cambia de patrón/estilo cada ~2 frases, con fundido sobre el whoosh del corte
    rng0 = np.random.default_rng(seed)
    base = style or str(rng0.choice(list(_m.STYLES)))
    others = [k for k in _m.STYLES if k != base]; rng0.shuffle(others)
    cyc = [base, others[0], base, others[1], others[2]]
    # chapter_starts: una sección de música por capítulo (videos largos); si no, cambia cada 2 frases
    cuts = ([0.0] + [c for c in chapter_starts if c > 1] if chapter_starts else [0.0] + [tl.starts[i] for i in range(2, len(tl.starts), 2)]) + [T + 1]
    mus = np.zeros(N); XF = int(0.5 * SR); infos = []
    for k in range(len(cuts) - 1):
        a, b = cuts[k], cuts[k + 1]
        seg, info = _m.make_music(b - a + 1.0, seed * 7 + k * 13, style=section_styles[k % len(section_styles)] if section_styles else cyc[k % len(cyc)])
        seg = seg / (np.sqrt(np.mean(seg ** 2)) + 1e-9) * 0.1; infos.append(info["style"])
        s0 = int(a * SR); n = min(len(seg), N - s0)
        if n <= 0: continue
        w = np.ones(n)
        if k > 0: w[:XF] = np.linspace(0, 1, XF)
        e0 = int((b - a) * SR)
        if e0 < n: w[e0:] = 0; w[max(0, e0 - XF):e0] *= np.linspace(1, 0, min(XF, e0))
        if k > 0: mus[max(0, s0 - XF):s0] *= 1  # el fade out del anterior ya cae dentro de su tramo
        mus[s0:s0 + n] += seg[:n] * w[:n]
    print("música por secciones:", infos)
    fx = np.zeros(N)
    def add(s0, x):
        s0 = int(s0 * SR); n = min(len(x), N - s0)
        if n > 0: fx[s0:s0 + n] += x[:n]
    sfx = list(sfx)
    if auto_sfx:
        # efectos VARIADOS (pedido de Baltasar 19/12: nada de "shh" igual en cada frase):
        # ~1 de cada 2 frases lleva efecto, elegido al azar sin repetir el anterior; los capítulos llevan uno fuerte.
        soft = ["whoosh", "swish", "click", "tick", "pop", "blip", "sparkle", "slide", "thump", "glitch", "chime", "tape"]
        strong = ["boom", "impact", "riser_short", "sweep_down", "gong"]
        chs = set(round(c, 1) for c in (chapter_starts or []))
        last = None
        for i, st0 in enumerate(tl.starts[1:], 1):
            if round(st0, 1) in chs or any(abs(st0 - c) < 0.4 for c in (chapter_starts or [])):
                k = str(rng.choice([x for x in strong if x != last])); sfx.append((k, st0 - 0.3, 0.22)); last = k; continue
            if rng.random() < 0.5: continue
            k = str(rng.choice([x for x in soft if x != last])); last = k
            sfx.append((k, st0 - (0.25 if k in ("whoosh", "swish", "slide", "tape") else 0.02), 0.10 + 0.08 * rng.random()))
        sfx += [("riser", tl.starts[-1] - 1.6, 0.18)]
    for kind, at, amp in sfx:
        if kind == "riser":
            n = int(1.6 * SR); tp = np.arange(n) / SR; nz = rng.standard_normal(n)
            bb, aa = butter(2, 2500 / (SR / 2), btype="high"); o = lfilter(bb, aa, nz) * (tp / tp[-1]) ** 2
            o += 0.4 * np.sin(2 * np.pi * (200 + 600 * (tp / tp[-1]) ** 2) * tp) * (tp / tp[-1]) ** 2
            add(at, o * amp / np.abs(o).max()); continue
        if kind == "whoosh":
            n = int(0.9 * SR); nz = rng.standard_normal(n); tp = np.arange(n) / SR; o = np.zeros(n)
            for i, fc in enumerate(np.linspace(400, 3000, 6)):
                bb, aa = butter(2, [fc * .7 / (SR / 2), min(.99, fc * 1.3 / (SR / 2))], btype="band")
                o += lfilter(bb, aa, nz) * np.exp(-((tp / 0.9 - i / 6) ** 2) / 0.02)
            add(at, o * amp / np.abs(o).max())
        elif kind == "boom":
            n = int(1.5 * SR); tp = np.arange(n) / SR
            x = np.sin(2 * np.pi * (40 + 60 * np.exp(-tp * 8)) * tp) * np.exp(-tp * 3)
            bb, aa = butter(2, 300 / (SR / 2)); nz = lfilter(bb, aa, rng.standard_normal(n)) * np.exp(-tp * 5) * 0.4
            add(at, amp * (x + nz))
        elif kind == "ding":
            n = int(1.2 * SR); tp = np.arange(n) / SR
            add(at, amp * np.exp(-tp * 4) * (np.sin(2 * np.pi * 1318 * tp) + 0.5 * np.sin(2 * np.pi * 1976 * tp)))
        elif kind == "swish":  # barrido corto y agudo, de arriba hacia abajo
            n = int(0.35 * SR); tp = np.arange(n) / SR; nz = rng.standard_normal(n); o = np.zeros(n)
            for i, fc in enumerate(np.linspace(5000, 1200, 5)):
                bb, aa = butter(2, [fc * .8 / (SR / 2), min(.99, fc * 1.2 / (SR / 2))], btype="band")
                o += lfilter(bb, aa, nz) * np.exp(-((tp / 0.35 - i / 5) ** 2) / 0.015)
            add(at, o * amp / np.abs(o).max())
        elif kind == "slide":  # deslizamiento grave, como un objeto que entra
            n = int(0.6 * SR); tp = np.arange(n) / SR; bb, aa = butter(2, [150 / (SR / 2), 900 / (SR / 2)], btype="band")
            o = lfilter(bb, aa, rng.standard_normal(n)) * np.sin(np.pi * tp / tp[-1]) ** 2
            o += 0.3 * np.sin(2 * np.pi * (120 + 200 * tp / tp[-1]) * tp) * np.sin(np.pi * tp / tp[-1])
            add(at, o * amp / np.abs(o).max())
        elif kind == "click":
            n = int(0.05 * SR); tp = np.arange(n) / SR
            add(at, amp * 0.8 * np.exp(-tp * 120) * (np.sin(2 * np.pi * 2400 * tp) + 0.5 * rng.standard_normal(n)))
        elif kind == "tick":  # dos tics de reloj
            for j in (0, 0.12):
                n = int(0.04 * SR); tp = np.arange(n) / SR; add(at + j, amp * 0.7 * np.exp(-tp * 150) * np.sin(2 * np.pi * 3200 * tp))
        elif kind == "blip":  # bip digital que sube
            n = int(0.18 * SR); tp = np.arange(n) / SR
            add(at, amp * 0.6 * np.exp(-tp * 14) * np.sign(np.sin(2 * np.pi * (600 + 2500 * tp) * tp)) * 0.5)
        elif kind == "sparkle":  # brillitos (notas agudas rápidas)
            for j, f in enumerate(rng.choice([1568, 1760, 2093, 2349, 2637], 4)):
                n = int(0.4 * SR); tp = np.arange(n) / SR; add(at + j * 0.05, amp * 0.5 * np.exp(-tp * 9) * np.sin(2 * np.pi * f * tp))
        elif kind == "thump":  # golpe suave grave
            n = int(0.4 * SR); tp = np.arange(n) / SR
            add(at, amp * 1.2 * np.sin(2 * np.pi * (70 + 90 * np.exp(-tp * 25)) * tp) * np.exp(-tp * 12))
        elif kind == "glitch":  # pedacitos de ruido cortados
            for j in range(5):
                n = int((0.015 + 0.02 * rng.random()) * SR); tp = np.arange(n) / SR
                add(at + j * 0.035, amp * 0.5 * np.sign(np.sin(2 * np.pi * rng.uniform(300, 3000) * tp)))
        elif kind == "chime":  # campanita de dos notas
            for j, f in enumerate((1046, 1568)):
                n = int(0.9 * SR); tp = np.arange(n) / SR; add(at + j * 0.09, amp * 0.6 * np.exp(-tp * 5) * (np.sin(2 * np.pi * f * tp) + 0.3 * np.sin(2 * np.pi * 2 * f * tp)))
        elif kind == "tape":  # cinta que frena
            n = int(0.45 * SR); tp = np.arange(n) / SR; ph = np.cumsum(500 * (1 - tp / tp[-1]) ** 2) / SR
            add(at, amp * 0.5 * np.sin(2 * np.pi * ph) * (1 - tp / tp[-1]))
        elif kind == "impact":  # golpe cinematográfico (grave + crack)
            n = int(1.8 * SR); tp = np.arange(n) / SR
            x = np.sin(2 * np.pi * (35 + 80 * np.exp(-tp * 10)) * tp) * np.exp(-tp * 2.5)
            bb, aa = butter(2, 1500 / (SR / 2), btype="high"); cr = lfilter(bb, aa, rng.standard_normal(n)) * np.exp(-tp * 30) * 0.5
            add(at, amp * (x + cr))
        elif kind == "riser_short":
            n = int(0.8 * SR); tp = np.arange(n) / SR; r = (tp / tp[-1]) ** 2
            add(at - 0.5, amp * 0.6 * r * np.sin(2 * np.pi * (300 + 1200 * r) * tp))
        elif kind == "sweep_down":  # barrido grave que baja
            n = int(1.0 * SR); tp = np.arange(n) / SR; ph = np.cumsum(900 * np.exp(-tp * 3) + 60) / SR
            add(at, amp * 0.6 * np.sin(2 * np.pi * ph) * np.exp(-tp * 2.5))
        elif kind == "gong":
            n = int(2.0 * SR); tp = np.arange(n) / SR
            add(at, amp * 0.5 * np.exp(-tp * 1.8) * sum(np.sin(2 * np.pi * f * tp) / (k + 1) for k, f in enumerate((180, 271, 393, 517))))
        elif kind == "pop":
            n = int(0.15 * SR); tp = np.arange(n) / SR
            add(at, amp * np.exp(-tp * 40) * np.sin(2 * np.pi * (900 - 2000 * tp) * tp))
    voice = np.zeros(N)
    for i, st in enumerate(tl.starts):
        v, sr = sf.read(os.path.join(voicedir, f"l{i}.wav"))
        if v.ndim > 1: v = v.mean(1)
        v = resample_poly(v, SR, sr); s0 = int(st * SR); voice[s0:s0 + len(v)] += v[:N - s0]
    voice *= 0.9 / np.abs(voice).max()
    env = np.convolve(np.abs(voice), np.ones(int(.2 * SR)) / int(.2 * SR), "same"); duck = 1 - 0.6 * np.clip(env * 14, 0, 1)
    # la voz siempre manda: la música queda ~music_db por debajo de la voz mientras se habla
    act = env > 0.02
    v_rms = np.sqrt(np.mean(voice[act] ** 2)) if act.any() else 0.1
    m_rms = np.sqrt(np.mean((mus * duck)[act] ** 2)) + 1e-9
    gain = v_rms * 10 ** (music_db / 20) / m_rms * min(1.0, music_level / 0.55)
    mix = voice + mus * duck * gain + fx * 0.8
    mix *= np.clip(np.minimum(t / 0.3, (T - t) / 0.8), 0, 1); mix = mix[:int(T * SR)]
    mix = np.tanh(mix * 1.1) / np.tanh(1.1) * 0.95
    sf.write(out, np.stack([mix, mix], 1), SR)

def assemble(files, audio, out):
    d = os.path.dirname(out); lst = os.path.join(d, "list.txt")
    open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    v = os.path.join(d, "v.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", v], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)

def world_map(width, overlays=(), ocean=(0.10, 0.06, 0.03), land=(0.32, 0.26, 0.22), lat_top=80, lat_bot=-58):
    """flat equirectangular map (BGRA) of given width; overlays = [(mask_tex, bgr)]."""
    T = textures(); y0 = int((90 - lat_top) / 180 * TH); y1 = int((90 - lat_bot) / 180 * TH)
    landm = country_mask().astype(np.float32)[y0:y1] / 255
    col = np.empty((y1 - y0, TW, 3), np.float32); col[:] = ocean
    col = col * (1 - landm[..., None]) + np.array(land, np.float32) * landm[..., None]
    for m, bgr in overlays:
        mm = m.astype(np.float32)[y0:y1, :, None] / 255; col = col * (1 - mm) + np.array(bgr, np.float32) * mm
    b = T["borders"].astype(np.float32)[y0:y1, :, None] / 255 * 0.35
    col = col * (1 - b) + 0.9 * b
    img = (col * 255).clip(0, 255).astype(np.uint8)
    h = int(width * (y1 - y0) / TW); img = cv2.resize(img, (width, h), interpolation=cv2.INTER_AREA)
    return np.ascontiguousarray(cv2.merge([img[..., 0], img[..., 1], img[..., 2], np.full(img.shape[:2], 255, np.uint8)])), (lat_top, lat_bot)

def fit_size(path, max_mb=95, height=None, two_pass=False, preset="medium", abr=128):
    """si el video pasa max_mb (límite de GitHub y de la subida a YouTube por Windsor), lo recomprime al bitrate justo.
    Videos largos (20+ min): con 95 MB quedan ~500 kbps; conviene height=720 y two_pass=True (se ve mucho mejor que 1080p a ese bitrate)."""
    size = os.path.getsize(path) / 1e6
    if size <= max_mb: return size
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)
    kbps = int(max_mb * 8000 / dur * 0.94) - abr - 8
    tmp = path[:-4] + ".fit.mp4"; vf = ["-vf", f"scale=-2:{height}:flags=lanczos"] if height else []
    base = ["ffmpeg", "-y", "-loglevel", "error", "-i", path] + vf + ["-c:v", "libx264", "-preset", preset, "-b:v", f"{kbps}k", "-maxrate", f"{int(kbps*1.6)}k", "-bufsize", f"{kbps*3}k", "-pix_fmt", "yuv420p"]
    if two_pass:
        plog = path[:-4] + ".2pass"
        subprocess.run(base + ["-pass", "1", "-passlogfile", plog, "-an", "-f", "mp4", "/dev/null"], check=True)
        subprocess.run(base + ["-pass", "2", "-passlogfile", plog, "-c:a", "aac", "-b:a", f"{abr}k", "-movflags", "+faststart", tmp], check=True)
        for f in os.listdir(os.path.dirname(os.path.abspath(path))):
            if f.startswith(os.path.basename(plog)): os.remove(os.path.join(os.path.dirname(os.path.abspath(path)), f))
    else:
        subprocess.run(base + ["-c:a", "aac", "-b:a", f"{abr}k", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, path); return os.path.getsize(path) / 1e6
