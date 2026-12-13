"""Motor de videos largos 16:9 de GeoQuark: cada línea del guion trae su texto hablado, su texto en pantalla y una escena."""
import math, os, re
import numpy as np, cairocffi as cairo, cv2
import gq
from gq import ease, eout, prog, clamp, text, chip, glow, YELLOW, CYAN, WHITE

W, H = 1920, 1080
BLUE = (0.35, 0.62, 1.0); CRED = (1.0, 0.33, 0.30); ORANGE = (1, 0.6, 0.3); GREEN = (0.35, 0.95, 0.6); GREY = (0.8, 0.85, 1.0)
COLS = dict(blue=BLUE, red=CRED, orange=ORANGE, green=GREEN, yellow=YELLOW, cyan=CYAN, white=WHITE)
def C(c): return COLS.get(c, c) if isinstance(c, str) else c
def BGR(c): c = C(c); return (c[2], c[1], c[0])

def chunks_of(show, n=6):
    words = show.split(); out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= n or (w[-1] in ",.:;?!" and len(cur) >= 3): out.append(" ".join(cur)); cur = []
    if cur:
        if out and len(cur) <= 2: out[-1] += " " + " ".join(cur)
        else: out.append(" ".join(cur))
    return [(c, None) for c in out]

class Long:
    def __init__(self, lines, outdir, seed=1, music_style=None):
        self.L = lines; self.out = outdir; self.seed = seed; self.music_style = music_style
        says = [l["say"] for l in lines]
        durs = gq.tts(says, os.path.join(outdir, "aud"))
        self.tl = gq.Timeline(durs, lead=0.6, gap=0.5, tail=4.0)
        self.S = self.tl.starts; self.total = self.tl.total
        hl = set()
        for l in lines: hl |= set(l.get("hl", []))
        self.caps = gq.Captions(self.tl, [chunks_of(l.get("show", l["say"])) for l in lines], hl, size=50, y=1000, maxw=1600)
        self.bg = gq.background(W, H, seed=seed)
        self._globes = {}; self._moons = {}; self._maps = {}
        gq.enable_fx(self.tl, W, H, self.caps, seed=seed, punch=0.04, flash=0.22, grain=False)

    # ---------- cached assets
    def globe(self, R, lat0, overlays, light=(-0.7, 0.35, 0.6)):
        key = (R, lat0, tuple((tuple(o[0]), tuple(C(o[1]))) for o in overlays), light)
        if key not in self._globes:
            g = gq.Globe(R, lat0=lat0, light=light, borders=0.4)
            for isos, col in overlays: g.add_overlay(gq.country_mask(isos=list(isos)), BGR(col), 0.0)
            self._globes[key] = g
        return self._globes[key]
    def moon(self, R, lat0, light=(0.75, 0.45, 0.45)):
        key = (R, lat0, light)
        if key not in self._moons: self._moons[key] = gq.Moon(R, light=light, lat0=lat0)
        return self._moons[key]
    def wmap(self, width, overlays):
        key = (width, tuple((tuple(o[0]), tuple(C(o[1]))) for o in overlays))
        if key not in self._maps:
            self._maps[key] = gq.world_map(width, [(gq.country_mask(isos=list(i)), BGR(c)) for i, c in overlays])
        return self._maps[key]

    # ---------- helpers
    def title(self, ctx, s_, k, col=WHITE, size=60, y=125, sub=None):
        if k <= 0 or not s_: return
        text(ctx, s_, W / 2, y + (1 - k) * 24, size, (*C(col), k))
        if sub: text(ctx, sub, W / 2, y + 50, 28, (*GREY, 0.9 * k), font=gq.FONT2)

    def card(self, ctx, x, y, w, h, lab, val, col, k, unit=None, vs=60):
        if k <= 0: return
        col = C(col); y += (1 - k) * 20
        gq.rrect(ctx, x, y, w, h, 24); ctx.set_source_rgba(1, 1, 1, 0.07 * k); ctx.fill_preserve()
        ctx.set_source_rgba(*col, 0.6 * k); ctx.set_line_width(3); ctx.stroke()
        text(ctx, lab, x + w / 2, y + 44, 24, (*GREY, k), font=gq.FONT2, shadow=False)
        text(ctx, val, x + w / 2, y + 44 + vs * 1.05, vs, (*col, k))
        if unit: text(ctx, unit, x + w / 2, y + h - 22, 22, (*GREY, 0.85 * k), font=gq.FONT2, shadow=False)

    # ---------- scenes
    def sc_globe(self, ctx, v, u, D, k):
        g = self.globe(v.get("R", 320), v.get("lat0", 20), v.get("overlays", []))
        lon = v.get("lon", 0) + v.get("spin", 4) * u
        zoom = v.get("zoom", 1.0) * (1 + 0.04 * u / max(D, 1))
        ova = [ease(prog(u, 0.6 + 0.8 * i, 1.4 + 0.8 * i)) * 0.8 for i in range(len(v.get("overlays", [])))]
        cx, cy = v.get("cx", W / 2), v.get("cy", 560)
        glow(ctx, cx, cy, g.R * zoom * 0.95, g.R * zoom * 1.35, (0.3, 0.6, 1.0), 0.4 * k)
        gq.paint_globe(ctx, g, cx, cy, lon, scale=zoom, alpha=k, overlay_alphas=ova)
        for j, (mlon, mlat, lab, col) in enumerate(v.get("marks", [])):
            dx, dy, z = g.project(mlon, mlat, lon)
            if z < 0.1: continue
            kj = ease(prog(u, 1.0 + 0.6 * j, 1.5 + 0.6 * j)) * k
            x, y = cx + dx * zoom, cy + dy * zoom
            glow(ctx, x, y, 0, 34, C(col), 0.9 * kj); ctx.set_source_rgba(1, 1, 1, kj); ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * math.pi); ctx.fill()
            chip(ctx, lab, x + 24, y - 30, 26, C(col), fg=(0.05, 0.05, 0.08), alpha=kj, anchor="l")
        self.side_cards(ctx, v, u, k)

    def side_cards(self, ctx, v, u, k):
        cards = v.get("cards", [])
        if not cards: return
        x = v.get("cards_x", 1400); y0 = v.get("cards_y", 230)
        for j, cd in enumerate(cards):
            lab, val, unit, col = (list(cd) + [None, None])[:4]
            at = cd[4] if len(cd) > 4 else 1.2 + j * 1.6
            self.card(ctx, x, y0 + j * 200, 420, 180, lab, val, col or YELLOW, eout(prog(u, at, at + 0.4)) * k, unit, 52)

    def sc_moon(self, ctx, v, u, D, k):
        m = self.moon(v.get("R", 380), v.get("lat0", -60))
        cx, cy = v.get("cx", 760), v.get("cy", 560); zoom = 1 + 0.06 * u / max(D, 1)
        glow(ctx, cx, cy, m.R * 0.98, m.R * 1.2, (0.8, 0.85, 1), 0.15 * k)
        m.paint(ctx, cx, cy, k, zoom)
        for j, (mlon, mlat, lab, col) in enumerate(v.get("marks", [])):
            dx, dy, z = m.project(mlon, mlat)
            kj = ease(prog(u, 1.0 + 0.8 * j, 1.5 + 0.8 * j)) * k
            x, y = cx + dx * zoom, cy + dy * zoom
            glow(ctx, x, y, 0, 46, C(col), 0.9 * kj); ctx.new_path(); ctx.set_source_rgba(*C(col), kj); ctx.set_line_width(4); ctx.arc(x, y, 30 + 4 * math.sin(u * 3), 0, 2 * math.pi); ctx.stroke()
            chip(ctx, lab, x, y + 70 + 50 * j, 26, C(col), alpha=kj)
        if v.get("ice"):
            px, py = cx + m.project(0, -90)[0] * zoom, cy + m.project(0, -90)[1] * zoom
            for j, (ox, oy, r) in enumerate(((-40, -10, 26), (35, 15, 20), (5, -45, 16), (-10, 40, 14))):
                kk = ease(prog(u, 1.5 + j * 0.3, 2.0 + j * 0.3)) * k
                ctx.new_path(); ctx.set_source_rgba(0, 0, 0, 0.85 * kk); ctx.arc(px + ox, py + oy, r, 0, 2 * math.pi); ctx.fill()
                glow(ctx, px + ox, py + oy, 0, r * 1.3, (0.5, 0.9, 1), 0.9 * kk)
        self.side_cards(ctx, v, u, k)

    def sc_traj(self, ctx, v, u, D, k):
        g = self.globe(150, 20, [], light=(0.6, 0.3, 0.7)); m = self.moon(58, 0, light=(-0.6, 0.3, 0.7))
        EX, EY, MX, MY = 430, 560, 1500, 520
        gq.paint_globe(ctx, g, EX, EY, -80 + u * 3, alpha=k); m.paint(ctx, MX, MY, k, 1.2)
        p0 = np.array([EX + 120, EY - 90.]); pa = np.array([MX, MY - 110.])
        def bez(a, b, c, d, n=80):
            t = np.linspace(0, 1, n)[:, None]; return (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t ** 2 * c + t ** 3 * d
        s1 = bez(p0, np.array([EX + 520, EY - 330.]), np.array([MX - 300, MY - 160.]), pa)
        ang = np.linspace(-math.pi / 2, math.pi / 2, 60); arc = np.stack([MX + 110 * np.cos(ang), MY + 110 * np.sin(ang)], 1)
        s3 = bez(np.array([MX, MY + 110.]), np.array([MX - 300, MY + 180.]), np.array([EX + 520, EY + 330.]), np.array([EX + 120, EY + 90.]))
        P = np.vstack([s1, arc, s3]); kp = ease(prog(u, 0.5, D * 0.85)); n = max(2, int(len(P) * kp))
        ctx.new_path(); ctx.set_line_width(4); ctx.set_source_rgba(*C(v.get("color", CYAN)), 0.9 * k); ctx.move_to(*P[0])
        for p in P[1:n]: ctx.line_to(*p)
        ctx.stroke(); glow(ctx, P[n - 1][0], P[n - 1][1], 0, 30, (1, 0.95, 0.8), 0.9 * k)
        for j, lab in enumerate(v.get("chips", [])):
            kj = ease(prog(u, 1.5 + j * 1.2, 1.9 + j * 1.2)) * k
            chip(ctx, lab, 520 + j * 300, 830, 24, (1, 1, 1), alpha=kj)
        if v.get("cards"):
            vv = dict(v); vv["cards_x"] = v.get("cards_x", 1430); vv["cards_y"] = v.get("cards_y", 650)
            for j, cd in enumerate(v["cards"]):
                lab, val, unit, col = cd[:4]; at = cd[4] if len(cd) > 4 else 1.2 + j * 1.6
                self.card(ctx, 380 + j * 300, 700, 270, 170, lab, val, col, eout(prog(u, at, at + 0.4)) * k, unit, 44)

    def sc_timeline(self, ctx, v, u, D, k):
        y0, y1 = v.get("range", (1960, 2030)); x0, x1, yl = 200, 1720, v.get("y", 560)
        def X(yr): return x0 + (yr - y0) / (y1 - y0) * (x1 - x0)
        ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.35 * k); ctx.set_line_width(4); ctx.move_to(x0, yl); ctx.line_to(x0 + (x1 - x0) * ease(prog(u, 0, 0.8)), yl); ctx.stroke()
        step = v.get("step", 10)
        for yr in range(y0, y1 + 1, step):
            kk = ease(prog(u, (yr - y0) / (y1 - y0) * 0.8, (yr - y0) / (y1 - y0) * 0.8 + 0.2)) * k
            ctx.new_path(); ctx.set_source_rgba(1, 1, 1, 0.5 * kk); ctx.move_to(X(yr), yl - 10); ctx.line_to(X(yr), yl + 10); ctx.stroke()
            text(ctx, str(yr), X(yr), yl + 46, 24, (*GREY, 0.8 * kk), font=gq.FONT2, shadow=False)
        for j, ev in enumerate(v.get("events", [])):
            a, b, lab, col = ev[:4]; at = ev[4] if len(ev) > 4 else 1.0 + j * 1.4
            kj = ease(prog(u, at, at + 0.5)) * k
            if kj <= 0: continue
            up = j % 2 == 0; xa, xb = X(a), X(b)
            gq.rrect(ctx, xa, yl - 16, max(12, (xb - xa) * ease(prog(u, at, at + 0.8))), 32, 10); ctx.set_source_rgba(*C(col), 0.95 * kj); ctx.fill()
            ly = yl - 90 if up else yl + 110
            ctx.new_path(); ctx.set_source_rgba(*C(col), 0.6 * kj); ctx.set_line_width(2); ctx.move_to((xa + xb) / 2, yl + (-16 if up else 16)); ctx.line_to((xa + xb) / 2, ly + (20 if up else -30)); ctx.stroke()
            text(ctx, lab, (xa + xb) / 2, ly, 30, (*C(col), kj))

    def sc_cards(self, ctx, v, u, D, k):
        cards = v["cards"]; n = len(cards); cw = min(420, (1700 - 40 * (n - 1)) / n); x0 = (W - (n * cw + (n - 1) * 40)) / 2
        for j, cd in enumerate(cards):
            lab, val, unit, col = cd[:4]; at = cd[4] if len(cd) > 4 else 0.6 + j * 1.3
            self.card(ctx, x0 + j * (cw + 40), v.get("y", 380), cw, 250, lab, val, col, eout(prog(u, at, at + 0.4)) * k, unit, v.get("vs", 64))

    def sc_bullets(self, ctx, v, u, D, k):
        cols = v["cols"]; n = len(cols); cw = (1700 - 60 * (n - 1)) / n; x0 = (W - (n * cw + (n - 1) * 60)) / 2
        for c, col in enumerate(cols):
            head, color, items = col[:3]; at = col[3] if len(col) > 3 else 0.5 + c * 3.0
            kc = eout(prog(u, at, at + 0.5)) * k
            if kc <= 0: continue
            x = x0 + c * (cw + 60); y = v.get("y", 230); h = v.get("h", 520)
            gq.rrect(ctx, x, y, cw, h, 30); ctx.set_source_rgba(1, 1, 1, 0.06 * kc); ctx.fill_preserve(); ctx.set_source_rgba(*C(color), 0.7 * kc); ctx.set_line_width(4); ctx.stroke()
            text(ctx, head, x + cw / 2, y + 85, 50, (*C(color), kc))
            for j, it in enumerate(items):
                kj = eout(prog(u, at + 0.8 + j * 1.2, at + 1.2 + j * 1.2)) * kc
                text(ctx, "•  " + it, x + 50, y + 180 + j * 78, 30, (1, 1, 1, kj), anchor="l", font=gq.FONT2, shadow=False)

    def sc_map(self, ctx, v, u, D, k):
        mw = 1500; img, (lt, lb) = self.wmap(mw, v.get("overlays", [])); mh = img.shape[0]
        x0, y0 = (W - mw) / 2, 190
        s = gq.surface(img); ctx.set_source_surface(s, x0, y0); ctx.paint_with_alpha(0.95 * k); s.finish()
        for j, (mlon, mlat, lab, col) in enumerate(v.get("marks", [])):
            kj = ease(prog(u, 1.0 + 0.7 * j, 1.5 + 0.7 * j)) * k
            x = x0 + (mlon + 180) / 360 * mw; y = y0 + (lt - mlat) / (lt - lb) * mh
            glow(ctx, x, y, 0, 34, C(col), 0.9 * kj); chip(ctx, lab, x + 26, y + 26, 22, C(col), alpha=kj, anchor="l")
        if v.get("note"): text(ctx, v["note"], x0 + mw, y0 - 14, 20, (0.7, 0.75, 0.9, 0.8 * k), anchor="r", font=gq.FONT2, shadow=False)
        self.side_cards(ctx, dict(v, cards_x=v.get("cards_x", 90), cards_y=v.get("cards_y", 690)), u, k)

    def sc_rockets(self, ctx, v, u, D, k):
        g = self.globe(150, 20, [], light=(0.6, 0.3, 0.7)); m = self.moon(58, 0, light=(-0.6, 0.3, 0.7))
        ex, ey, mx, my = 330, 620, 1560, 480
        gq.paint_globe(ctx, g, ex, ey, v.get("lon", 105), alpha=k); m.paint(ctx, mx, my, k, 1.4)
        ctx.new_path(); ctx.save(); ctx.translate(mx, my); ctx.scale(1, 0.35); ctx.arc(0, 0, 170, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.3 * k); ctx.set_line_width(2); ctx.stroke()
        def bez(a, b, c, d, n=80):
            t = np.linspace(0, 1, n)[:, None]; return (1 - t) ** 3 * a + 3 * (1 - t) ** 2 * t * b + 3 * (1 - t) * t ** 2 * c + t ** 3 * d
        paths = [bez(np.array([ex + 120, ey - 80.]), np.array([ex + 500, ey - 380.]), np.array([mx - 420, my - 220.]), np.array([mx - 170, my])),
                 bez(np.array([ex + 130, ey + 40.]), np.array([ex + 560, ey + 240.]), np.array([mx - 420, my + 200.]), np.array([mx - 120, my + 50.]))]
        for j, (lab, col) in enumerate(v.get("legs", [])):
            kp = ease(prog(u, 1.0 + j * 2.0, 3.5 + j * 2.0)); P = paths[j % 2]; n = max(2, int(len(P) * kp))
            if kp <= 0: continue
            ctx.new_path(); ctx.set_dash([12, 10]); ctx.set_line_width(4); ctx.set_source_rgba(*C(col), 0.9 * k); ctx.move_to(*P[0])
            for p in P[1:n]: ctx.line_to(*p)
            ctx.stroke(); ctx.set_dash([]); glow(ctx, P[n - 1][0], P[n - 1][1], 0, 26, (1, 0.95, 0.8), k)
            chip(ctx, lab, 820 + 40 * j, 300 if j == 0 else 820, 26, C(col), alpha=k * min(1, kp * 3))
        if v.get("meet"):
            kd = ease(prog(u, 6.5, 7.5)) * k
            if kd > 0: glow(ctx, mx - 140, my + 20, 0, 60, (1, 0.9, 0.6), 0.8 * kd); chip(ctx, v["meet"], mx - 140, my - 230, 26, (1, 1, 1), alpha=kd)

    def sc_refuel(self, ctx, v, u, D, k):
        def ship(x, y, a_):
            ctx.save(); ctx.translate(x, y); ctx.rotate(math.pi / 2); ctx.set_source_rgba(0.85, 0.87, 0.92, a_)
            gq.rrect(ctx, -30, -170, 60, 340, 30); ctx.fill(); ctx.move_to(-30, 135); ctx.line_to(-52, 170); ctx.line_to(-30, 170); ctx.fill(); ctx.move_to(30, 135); ctx.line_to(52, 170); ctx.line_to(30, 170); ctx.fill(); ctx.restore()
        ship(620, 560, k); ship(1300, 560, k)
        text(ctx, v.get("a", "Nave cisterna"), 620, 660, 28, (*GREY, k), font=gq.FONT2, shadow=False); text(ctx, v.get("b", "Nave lunar"), 1300, 660, 28, (*GREY, k), font=gq.FONT2, shadow=False)
        for j in range(8):
            ph = ((u * 1.2 + j / 8) % 1); ctx.new_path(); ctx.set_source_rgba(0.4, 0.9, 1, k * (1 - abs(ph - 0.5) * 2)); ctx.arc(800 + ph * 320, 560, 11, 0, 2 * math.pi); ctx.fill()
        if v.get("note"): chip(ctx, v["note"], W / 2, 790, 28, YELLOW, alpha=ease(prog(u, 2.0, 2.5)) * k)

    def sc_endcard(self, ctx, v, u, D, k):
        Dl = 420; sc = 0.7 + 0.3 * k
        glow(ctx, W / 2, 400, Dl * 0.3, Dl * 0.8, (0.2, 0.8, 1), 0.35 * k)
        ctx.save(); ctx.translate(W / 2, 400); ctx.scale(sc, sc); ctx.rotate(0.04 * u); ctx.set_source_surface(gq.logo_surface(Dl), -Dl / 2, -Dl / 2); ctx.paint_with_alpha(k); ctx.restore()
        gq.wordmark(ctx, W / 2, 720, 96, k)
        kb = eout(prog(u, 1.0, 1.4)) * k
        if kb > 0:
            gq.rrect(ctx, W / 2 - 170, 800, 340, 76, 38); ctx.set_source_rgba(0.9, 0.15, 0.15, kb); ctx.fill(); text(ctx, "SUSCRIBITE", W / 2, 852, 38, (1, 1, 1, kb), shadow=False)

    # ---------- frame
    def frame(self, t):
        arr = self.bg.copy(); sf = gq.surface(arr); ctx = cairo.Context(sf)
        S = self.S
        for i, l in enumerate(self.L):
            a = S[i] - 0.35; b = (S[i + 1] if i + 1 < len(S) else self.total + 1) + 0.05
            if not (a <= t < b + 0.35): continue
            v = l["vis"]; same_next = i + 1 < len(self.L) and self.L[i + 1]["vis"] is v
            same_prev = i > 0 and self.L[i - 1]["vis"] is v
            if same_prev: continue  # drawn by the first line that owns it
            # find extent of shared visual
            j = i
            while j + 1 < len(self.L) and self.L[j + 1]["vis"] is v: j += 1
            end = (S[j + 1] if j + 1 < len(S) else self.total + 1)
            k = ease(prog(t, S[i] - 0.35, S[i] + 0.25)) * (1 - ease(prog(t, end - 0.3, end + 0.2)))
            if k <= 0: continue
            u = t - S[i]; D = end - S[i]
            getattr(self, "sc_" + v["type"])(ctx, v, u, D, k)
            self.title(ctx, v.get("title"), eout(prog(u, 0.2, 0.6)) * (1 - ease(prog(t, end - 0.4, end))), v.get("tcol", WHITE), v.get("tsize", 60), sub=v.get("sub"))
            if l.get("section"): pass
        # section chip
        sec = None
        for i, l in enumerate(self.L):
            if l.get("section") and t >= S[i] - 0.3: sec = (l["section"], S[i])
        if sec and t < S[-1]:
            kk = eout(prog(t, sec[1], sec[1] + 0.4)); chip(ctx, sec[0], 60, 60, 26, (1, 1, 1), alpha=0.9 * kk, anchor="l")
        self.caps.draw(ctx, t, W)
        fo = min(prog(t, 0, 0.5), 1 - prog(t, self.total - 0.8, self.total))
        if fo < 1:
            ctx.identity_matrix(); ctx.set_source_rgba(0, 0, 0, 1 - fo); ctx.paint()
        sf.flush(); return arr

    def chapters(self):
        out = []
        for i, l in enumerate(self.L):
            if l.get("section"):
                s = int(self.S[i]) if i else 0; out.append(f"{s // 60}:{s % 60:02d} {l['section']}")
        return out
