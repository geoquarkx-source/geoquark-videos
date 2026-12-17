"""Motor de videos largos v2 (GeoQuark): identidad visual por video (paleta P), títulos de capítulo, transiciones
distintas en cada capítulo, tomas 3D a pantalla completa, mapas vectoriales nítidos y diagramas animados.
Uso: V = Long2(LINES, HERE, P=PALETA, seed=..., transitions=[...]); ver ejemplos/largo_theline/make.py.
Cada línea: dict(say, vis, show, hl, section). Varias líneas seguidas con el MISMO dict vis forman una escena.
Tipos de escena nuevos (v["type"]): td (3D a pantalla completa), map (mapa regional vectorial con zoom),
bars, heights, density, donut, counter, commute, birds, quote, split, pizza, cities, stadium, menu, neo, ideas,
section (corte de la ciudad), train, recap, tl (línea de tiempo), money. También siguen globe, endcard, etc. de longform."""
import math, os
import numpy as np, cairocffi as cairo, cv2
import gq, gq3d, longform as lf
from gq import ease, eout, prog, clamp, glow

W, H = 1920, 1080
FA, FB, FC = "Anton", "Fira Sans SemiBold", "Inter Display Black"

def back(x, s=1.70158):  # easeOutBack: entrada con peso
    x = clamp(x) - 1; return max(1e-3, x * x * ((s + 1) * x + s) + 1) if x > -1 else 0.0  # nunca ~0 (cairo no admite escala 0)

def txt(ctx, s, x, y, size, col, a=1.0, anchor="l", font=FB, shadow=True, spacing=0):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size)
    if spacing:
        ws = [ctx.text_extents(ch)[4] + spacing for ch in s]; tw = sum(ws) - spacing
    else: tw = ctx.text_extents(s)[4]
    if a <= 0.004: return tw
    x0 = x - tw / 2 if anchor == "c" else (x if anchor == "l" else x - tw)
    for pas in ((1, 0, 0, 0, 0.45 * a), (0, *col, a)) if shadow else ((0, *col, a),):
        sh = pas[0]; ctx.set_source_rgba(*pas[1:])
        if spacing:
            xx = x0
            for ch, w_ in zip(s, ws): ctx.move_to(xx + 3 * sh, y + 4 * sh); ctx.show_text(ch); xx += w_
        else: ctx.move_to(x0 + 3 * sh, y + 4 * sh); ctx.show_text(s)
    return tw

def tw_(ctx, s, size, font=FB):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(size); return ctx.text_extents(s)[4]

def wrap(ctx, s, size, maxw, font=FB):
    out, cur = [], ""
    for w in s.split():
        c = (cur + " " + w).strip()
        if cur and tw_(ctx, c, size, font) > maxw: out.append(cur); cur = w
        else: cur = c
    if cur: out.append(cur)
    return out

def lonlat_poly(geom):
    polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    return [np.array(p.exterior.coords) for p in polys]

class Long2(lf.Long):
    def __init__(self, lines, outdir, P, seed=1, transitions=None, size3d=(1280, 720), gap=0.75, chapter_pause=1.6):
        self.P = P; self.size3d = size3d
        super().__init__(lines, outdir, seed=seed)
        # pausas: 0,75 s entre frases y un respiro extra antes de cada capítulo (el título se ve con la música)
        gaps = [gap for _ in lines]
        for i, l in enumerate(lines):
            if l.get("section") and i > 0: gaps[i - 1] = gap + chapter_pause
        self.tl = gq.Timeline(self.tl.durs, lead=0.6, gap=gap, tail=4.0, gaps=gaps)
        self.S = self.tl.starts; self.total = self.tl.total
        hl = set()
        for l in lines: hl |= set(l.get("hl", []))
        self.caps = gq.Captions(self.tl, [lf.chunks_of(l.get("show", l["say"])) for l in lines], hl, size=50, y=1000, maxw=1600)
        gq.enable_fx(self.tl, W, H, self.caps, seed=seed, punch=0.03, flash=0.10, grain=False)
        self.caps.box = P["gold"]
        self.bg = self.make_bg()
        self.chap = [i for i, l in enumerate(lines) if l.get("section")]
        self.trans = transitions or ["mirror", "blinds", "iris", "scan", "slice", "glitch", "sand", "zoom"]
        self._clips = {}; self._world = None
        rng = np.random.default_rng(seed); self.dust = rng.random((70, 4))

    # ------------------------------------------------------------------ fondo propio
    def make_bg(self):
        P = self.P; arr = np.zeros((H, W, 4), np.uint8); s = gq.surface(arr); c = cairo.Context(s)
        g = cairo.LinearGradient(0, 0, 0, H)
        for st, col in ((0, P["ink"]), (0.62, P["deep"]), (1, P["ink"])): g.add_color_stop_rgb(st, *col)
        c.set_source(g); c.paint()
        r = cairo.RadialGradient(W * 0.78, H * 0.18, 0, W * 0.78, H * 0.18, 900)
        r.add_color_stop_rgba(0, *P["sand"], 0.16); r.add_color_stop_rgba(1, *P["sand"], 0); c.set_source(r); c.paint()
        for k, (amp, base, a) in enumerate(((26, 905, 0.35), (40, 960, 0.55), (30, 1015, 0.8))):
            c.move_to(0, H)
            for x in range(0, W + 20, 20): c.line_to(x, base + amp * math.sin(x / (260 + 70 * k) + k * 1.7) + 0.4 * amp * math.sin(x / 97 + k))
            c.line_to(W, H); c.close_path(); c.set_source_rgba(*[v * 0.55 for v in P["deep"]], a); c.fill()
        # líneas finas de "horizonte" (motivo de la línea)
        for y in (300, 640):
            c.set_source_rgba(*P["mirror"], 0.035); c.set_line_width(1); c.move_to(0, y); c.line_to(W, y); c.stroke()
        s.flush(); return arr

    def draw_dust(self, ctx, t):
        P = self.P
        for (a, b, c_, d) in self.dust:
            x = (a * W + t * (18 + 40 * c_)) % (W + 40) - 20; y = b * H * 0.85 + 12 * math.sin(t * 0.6 + d * 6)
            ctx.set_source_rgba(*P["sand"], 0.10 + 0.25 * d); ctx.new_path(); ctx.arc(x, y, 1 + 2.2 * c_, 0, 2 * math.pi); ctx.fill()

    # ------------------------------------------------------------------ helpers de estilo
    def title(self, ctx, s_, k, col=None, size=64, y=128, sub=None):
        if k <= 0 or not s_: return
        P = self.P; x = 110
        ctx.save(); ctx.rectangle(0, 0, 110 + 1700 * eout(k), H); ctx.clip()
        w_ = txt(ctx, s_, x, y, size, col if col is not None else P["white"], k, font=FA)
        ctx.restore()
        ctx.set_source_rgba(*P["sand"], k); ctx.rectangle(x, y + 18, (w_ + 40) * eout(k), 5); ctx.fill()
        ctx.set_source_rgba(*P["mirror"], 0.8 * k); ctx.rectangle(x + (w_ + 40) * eout(k), y + 18, 14, 5); ctx.fill()
        if sub: txt(ctx, sub, x, y + 62, 28, P["dim"], 0.95 * k, font=FB, shadow=False)

    def card(self, ctx, x, y, w, h, lab, val, col, k, unit=None, vs=60):
        if k <= 0: return
        P = self.P; col = lf.C(col) if isinstance(col, str) else col
        kk = back(k); x += (1 - kk) * -60
        ctx.save(); ctx.push_group()
        gq.rrect(ctx, x, y, w, h, 18); ctx.set_source_rgba(*P["glass"], 0.78); ctx.fill_preserve()
        lg = cairo.LinearGradient(x, y, x + w, y + h); lg.add_color_stop_rgba(0, *P["mirror"], 0.75); lg.add_color_stop_rgba(0.5, *col, 0.35); lg.add_color_stop_rgba(1, *P["mirror"], 0.6)
        ctx.set_source(lg); ctx.set_line_width(2); ctx.stroke()
        ctx.rectangle(x, y + 18, 7, h - 36); ctx.set_source_rgba(*col, 1); ctx.fill()
        txt(ctx, lab.upper(), x + 30, y + 42, 22, P["dim"], 1, font=FB, shadow=False, spacing=1.5)
        vsz = vs
        while tw_(ctx, val, vsz, FA) > w - 50 and vsz > 24: vsz -= 2
        txt(ctx, val, x + 28, y + 50 + vsz * 0.98, vsz, col, 1, font=FA, shadow=False)
        if unit: txt(ctx, unit, x + 30, y + h - 20, 22, P["white"], 0.8, font=FB, shadow=False)
        # destello que cruza la tarjeta al entrar
        if k < 1:
            sx = x - 200 + (w + 400) * k
            lg2 = cairo.LinearGradient(sx - 80, y, sx + 80, y + h); lg2.add_color_stop_rgba(0, 1, 1, 1, 0); lg2.add_color_stop_rgba(0.5, 1, 1, 1, 0.22); lg2.add_color_stop_rgba(1, 1, 1, 1, 0)
            gq.rrect(ctx, x, y, w, h, 18); ctx.set_source(lg2); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(min(1, k * 1.6)); ctx.restore()

    def chipx(self, ctx, s, x, y, size, col, k, anchor="l", fg=None):
        if k <= 0: return
        P = self.P; fg = fg or P["ink"]
        w = tw_(ctx, s, size, FB) + size * 1.1; h = size * 1.6
        x0 = x if anchor == "l" else (x - w / 2 if anchor == "c" else x - w)
        sc = back(k)
        ctx.save(); ctx.translate(x0 + w / 2, y); ctx.scale(sc, sc); ctx.translate(-(x0 + w / 2), -y)
        gq.rrect(ctx, x0, y - h / 2, w, h, 6); ctx.set_source_rgba(*col, 0.95 * min(1, k * 2)); ctx.fill()
        txt(ctx, s, x0 + size * 0.55, y + size * 0.36, size, fg, min(1, k * 2), font=FB, shadow=False)
        ctx.restore()

    def side_cards(self, ctx, v, u, k):
        cards = v.get("cards", [])
        x = v.get("cards_x", 1400); y0 = v.get("cards_y", 230); ch = v.get("card_h", 170); cw = v.get("card_w", 420)
        for j, cd in enumerate(cards):
            lab, val, unit, col = (list(cd) + [None, None])[:4]
            at = cd[4] if len(cd) > 4 else 1.0 + j * 1.6
            self.card(ctx, x, y0 + j * (ch + 24), cw, ch, lab, val, col or self.P["gold"], eout(prog(u, at, at + 0.45)) * k, unit, v.get("vs", 54))

    def labels(self, ctx, v, u, k):
        for lb in v.get("labels", []):
            x, y, s_, at = lb[:4]; col = lb[4] if len(lb) > 4 else self.P["gold"]; until = lb[5] if len(lb) > 5 else 1e9
            if isinstance(at, tuple): at, col = col, at   # acepta (x, y, texto, color, t) además de (x, y, texto, t, color)
            kk = eout(prog(u, at, at + 0.4)) * (1 - ease(prog(u, until, until + 0.4))) * k
            if kk <= 0: continue
            ctx.set_source_rgba(*col, kk); ctx.new_path(); ctx.arc(x, y, 7, 0, 2 * math.pi); ctx.fill()
            ctx.set_line_width(2); ctx.move_to(x, y); ctx.line_to(x + 40, y - 40); ctx.line_to(x + 70, y - 40); ctx.stroke()
            self.chipx(ctx, s_, x + 70, y - 40, 26, col, kk)
        st = v.get("stamp")
        if st:
            s_, at = st[:2]; col = st[2] if len(st) > 2 else self.P["coral"]
            kk = prog(u, at, at + 0.35) * k
            if kk > 0:
                sc = 1 + 1.6 * (1 - eout(kk)); ctx.save(); ctx.translate(v.get("stamp_x", W / 2), v.get("stamp_y", 470)); ctx.rotate(-0.12); ctx.scale(sc, sc)
                w_ = tw_(ctx, s_, 120, FA) + 70
                gq.rrect(ctx, -w_ / 2, -95, w_, 140, 12); ctx.set_source_rgba(*col, 0.9 * kk); ctx.set_line_width(10); ctx.stroke()
                txt(ctx, s_, 0, 15, 120, col, kk, anchor="c", font=FA, shadow=False); ctx.restore()

    # ------------------------------------------------------------------ 3D
    def clip(self, key, model, secs, params, size=None):
        k = (key, model, round(secs, 1), str(params), size)
        if k not in self._clips: self._clips[k] = gq3d.Clip(model, secs=secs, size=size or self.size3d, params=params)
        return self._clips[k]

    def np_blit(self, ctx, fn):
        sf = ctx.get_target(); sf.flush(); fn(self._arr); sf.mark_dirty()

    def sc_td(self, ctx, v, u, D, k):
        if os.environ.get("GQ_NO3D"):
            ctx.set_source_rgba(0.3, 0.3, 0.3, k); ctx.paint(); txt(ctx, "3D " + v["clip"][0] + " " + str(v["clip"][1]), 100, 500, 40, (1, 1, 1), k)
            self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)
            for ct in v.get("counters", []): self.counter_draw(ctx, ct, u, k)
            return
        model, params = v["clip"]; cl = self.clip(id(v), model, D + 1.2 + v.get("off", 0), params)
        z = v.get("zoom", 1.0) + v.get("push", 0.05) * u / max(D, 1)
        self.np_blit(ctx, lambda arr: cl.full(arr, u + v.get("off", 0), alpha=k, zoom=z))
        if v.get("dim"):
            g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, v["dim"] * k); g.add_color_stop_rgba(0.35, 0, 0, 0, 0); g.add_color_stop_rgba(0.75, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, v["dim"] * 1.3 * k)
            ctx.set_source(g); ctx.paint()
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)
        for j, ct in enumerate(v.get("counters", [])):
            self.counter_draw(ctx, ct, u, k)

    def sc_inset(self, ctx, v, u, D, k):
        model, params = v["clip"]; size = v.get("csize", (1280, 720))
        cl = self.clip(id(v), model, D + 1.2, params, size=size)
        cx, cy, sc = v.get("cx", 760), v.get("cy", 540), v.get("scale", 1.0)
        kk = back(prog(u, 0, 0.8)) if k >= 1 else k
        glow(ctx, cx, cy + 40, 100, 650 * sc, self.P["teal"], 0.18 * k)
        self.np_blit(ctx, lambda arr: cl.draw(arr, u, cx + (1 - kk) * -300, cy, scale=sc, alpha=k))
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ mapa regional vectorial
    def world(self):
        if self._world is None:
            w = gq._world(); self._world = [(r.iso_a3, r.name, lonlat_poly(r.geometry)) for r in w.itertuples()]
        return self._world

    def sc_map(self, ctx, v, u, D, k):
        P = self.P
        (c0, s0), (c1, s1) = v["view"][0], v["view"][-1]
        e = ease(prog(u, v.get("move", (0.3, D * 0.7))[0], v.get("move", (0.3, D * 0.7))[1]))
        clon = c0[0] + (c1[0] - c0[0]) * e; clat = c0[1] + (c1[1] - c0[1]) * e
        span = s0 * (s1 / s0) ** e * (1 - 0.03 * u / max(D, 1))
        sc = W / span; cy = H / 2 + v.get("yoff", 0)
        mlat = math.cos(math.radians(clat))
        def X(lon, lat): return W / 2 + (lon - clon) * sc * mlat, cy - (lat - clat) * sc
        ctx.save(); ctx.push_group()
        ctx.set_source_rgb(*P["sea"]); ctx.paint()
        # retícula
        ctx.set_line_width(1); ctx.set_source_rgba(*P["mirror"], 0.08)
        for gl_ in range(-180, 181, 5):
            x, _ = X(gl_, clat); ctx.move_to(x, 0); ctx.line_to(x, H)
        for gl_ in range(-80, 81, 5):
            _, y = X(clon, gl_); ctx.move_to(0, y); ctx.line_to(W, y)
        ctx.stroke()
        hi = {iso: col for isos, col in v.get("overlays", []) for iso in isos}
        lon_min, lon_max = clon - span, clon + span
        for iso, name, polys in self.world():
            for pp in polys:
                if pp[:, 0].max() < lon_min or pp[:, 0].min() > lon_max: continue
                ctx.new_path()
                for j, (lo, la) in enumerate(pp):
                    x, y = X(lo, la); (ctx.move_to if j == 0 else ctx.line_to)(x, y)
                ctx.close_path()
                col = hi.get(iso)
                if col is not None:
                    ka = ease(prog(u, v.get("ov_at", 0.6), v.get("ov_at", 0.6) + 0.8))
                    base = P["land"]; cc = tuple(base[i] + (col[i] - base[i]) * ka * 0.75 for i in range(3))
                    ctx.set_source_rgb(*cc)
                else: ctx.set_source_rgb(*P["land"])
                ctx.fill_preserve(); ctx.set_source_rgba(*P["ink"], 0.6); ctx.set_line_width(1.2); ctx.stroke()
        # nombres de países / mares
        for (lo, la, s_, size) in v.get("names", []):
            x, y = X(lo, la); txt(ctx, s_, x, y, size, P["dim"], 0.75, anchor="c", font=FB, shadow=False, spacing=2)
        # áreas (polígonos lon/lat)
        for ar in v.get("areas", []):
            pts, col, at = ar[:3]; ka = ease(prog(u, at, at + 0.7))
            if ka <= 0: continue
            ctx.new_path()
            for j, (lo, la) in enumerate(pts):
                x, y = X(lo, la); (ctx.move_to if j == 0 else ctx.line_to)(x, y)
            ctx.close_path(); ctx.set_source_rgba(*col, 0.28 * ka); ctx.fill_preserve()
            ctx.set_dash([10, 6]); ctx.set_line_width(3); ctx.set_source_rgba(*col, 0.95 * ka); ctx.stroke(); ctx.set_dash([])
        # rutas animadas
        for pa in v.get("paths", []):
            pts, col, at, dur = pa[:4]; width = pa[4] if len(pa) > 4 else 6
            kp = ease(prog(u, at, at + dur))
            if kp <= 0: continue
            P2 = [X(lo, la) for lo, la in pts]
            seg = [math.dist(P2[i], P2[i + 1]) for i in range(len(P2) - 1)]; tot = sum(seg); goal = tot * kp
            ctx.new_path(); ctx.move_to(*P2[0]); acc = 0; end = P2[0]
            for i, s_ in enumerate(seg):
                if acc + s_ >= goal:
                    f = (goal - acc) / max(s_, 1e-6); end = (P2[i][0] + (P2[i + 1][0] - P2[i][0]) * f, P2[i][1] + (P2[i + 1][1] - P2[i][1]) * f); ctx.line_to(*end); break
                ctx.line_to(*P2[i + 1]); acc += s_; end = P2[i + 1]
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*col, 0.35); ctx.set_line_width(width * 3); ctx.stroke_preserve()
            ctx.set_source_rgba(*col, 1); ctx.set_line_width(width); ctx.stroke()
            glow(ctx, end[0], end[1], 0, 40, col, 0.9)
            # pulsos que recorren la ruta ya dibujada
            if kp >= 1:
                for q in range(3):
                    f = ((u * 0.35 + q / 3) % 1) * tot; acc = 0
                    for i, s_ in enumerate(seg):
                        if acc + s_ >= f:
                            ff = (f - acc) / s_; px = P2[i][0] + (P2[i + 1][0] - P2[i][0]) * ff; py = P2[i][1] + (P2[i + 1][1] - P2[i][1]) * ff
                            glow(ctx, px, py, 0, 18, (1, 1, 1), 0.8); break
                        acc += s_
        # X de cierre
        for (lo, la, at) in v.get("xs", []):
            kx = back(prog(u, at, at + 0.4))
            if kx <= 0: continue
            x, y = X(lo, la); r = 38 * kx
            glow(ctx, x, y, 0, 110, P["coral"], 0.5 * min(1, kx) * (0.7 + 0.3 * math.sin(u * 6)))
            ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*P["coral"], min(1, kx))
            ctx.move_to(x - r, y - r); ctx.line_to(x + r, y + r); ctx.move_to(x + r, y - r); ctx.line_to(x - r, y + r); ctx.stroke()
        # marcas
        for j, mk in enumerate(v.get("marks", [])):
            lo, la, s_, col = mk[:4]; at = mk[4] if len(mk) > 4 else 1.0 + 0.7 * j; side = mk[5] if len(mk) > 5 else "r"
            km = eout(prog(u, at, at + 0.4))
            if km <= 0: continue
            x, y = X(lo, la); pr = (u * 1.2) % 1
            ctx.set_source_rgba(*col, (1 - pr) * km); ctx.set_line_width(3); ctx.new_path(); ctx.arc(x, y, 10 + 34 * pr, 0, 2 * math.pi); ctx.stroke()
            ctx.set_source_rgba(1, 1, 1, km); ctx.new_path(); ctx.arc(x, y, 8, 0, 2 * math.pi); ctx.fill()
            ctx.set_source_rgba(*col, km); ctx.new_path(); ctx.arc(x, y, 5, 0, 2 * math.pi); ctx.fill()
            if side == "r": self.chipx(ctx, s_, x + 24, y - 30, 26, col, km)
            elif side == "l": self.chipx(ctx, s_, x - 24, y - 30, 26, col, km, anchor="r")
            else: self.chipx(ctx, s_, x, y + 46, 26, col, km, anchor="c")
        ctx.pop_group_to_source(); ctx.paint_with_alpha(k); ctx.restore()
        # viñeta del mapa
        g = cairo.RadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 1150); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, *P["ink"], 0.85 * k)
        ctx.set_source(g); ctx.paint()
        if v.get("note"): txt(ctx, v["note"], W - 60, 860, 20, P["dim"], 0.8 * k, anchor="r", shadow=False)
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ contadores
    def counter_draw(self, ctx, ct, u, k):
        P = self.P
        x, y, size, val, pre, suf, lab, at, dur, col = (ct + [None] * 10)[:10]
        col = col or P["gold"]; dec = ct[10] if len(ct) > 10 else 0
        kc = eout(prog(u, at, at + 0.4)) * k
        if kc <= 0: return
        f = eout(prog(u, at, at + dur)); vv = val * f
        if len(ct) > 11 and ct[11]:  # (valor final, t0, t1): el número baja/sube después de aparecer
            to, a0, a1 = ct[11]; vv = val + (to - val) * ease(prog(u, a0, a1))
        s_ = (f"{vv:,.{dec}f}").replace(",", "X").replace(".", ",").replace("X", ".")
        s_ = pre + s_ + suf
        glow(ctx, x, y - size * 0.35, 0, size * 2.2, col, 0.18 * kc)
        txt(ctx, s_, x, y, size, col, kc, anchor="c", font=FA)
        if lab: txt(ctx, lab, x, y + size * 0.55, max(24, size * 0.22), P["white"], 0.9 * kc, anchor="c", font=FB, shadow=False)

    def sc_counter(self, ctx, v, u, D, k):
        P = self.P
        if v.get("particles"):
            rng = np.random.default_rng(21); col = v["particles"]
            for q in range(60):
                ph = (u * (0.05 + 0.06 * rng.random()) + rng.random()) % 1; x = rng.random() * W + 30 * math.sin(u * 0.7 + q); y = H - ph * (H + 200)
                r = 20 + 70 * ph * rng.random(); ctx.set_source_rgba(*col, 0.10 * k * math.sin(ph * math.pi)); ctx.new_path(); ctx.arc(x, y, r, 0, 6.28); ctx.fill()
        if v.get("walker"):
            y0 = 760; x0, x1 = 260, 1660; f = min(1, u / max(D - 1, 1))
            ctx.set_source_rgba(*P["sand"], 0.5 * k); ctx.rectangle(x0, y0 + 8, x1 - x0, 4); ctx.fill()
            for q in range(8): txt(ctx, f"{q * 170 // 7} km" if q in (0, 7) else "", x0 + q * (x1 - x0) / 7, y0 + 50, 22, P["dim"], k, anchor="c", shadow=False)
            gq.figure(ctx, x0 + (x1 - x0) * f, y0, 0.4, 0.5 + 0.5 * math.sin(u * 7), 0, alpha=k, col=P["white"])
        for ct in v["items"]: self.counter_draw(ctx, list(ct), u, k)
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)
        if v.get("note"):
            kn = eout(prog(u, v.get("note_at", 2), v.get("note_at", 2) + 0.5)) * k
            for j, ln in enumerate(wrap(ctx, v["note"], 34, 1300)): txt(ctx, ln, W / 2, 790 + j * 46, 34, self.P["dim"], kn, anchor="c", shadow=False)

    # ------------------------------------------------------------------ barras comparativas
    def sc_bars(self, ctx, v, u, D, k):
        P = self.P; items = v["items"]; mx = v.get("max", max(it[1] for it in items))
        x0, x1 = v.get("x0", 420), v.get("x1", 1760); y0 = v.get("y0", 330); gap = v.get("gap", 150); bh = v.get("bh", 70)
        for j, it in enumerate(items):
            lab, val, s_, col, at = it[:5]; to = it[5] if len(it) > 5 else None
            kb = eout(prog(u, at, at + 1.2)) * k
            if kb <= 0: continue
            vv = val
            if to:
                kt = ease(prog(u, to[1], to[1] + to[2])); vv = val + (to[0] - val) * kt
                if kt > 0: s_ = to[3] if kt > 0.98 else s_
            y = y0 + j * gap; w = (x1 - x0) * vv / mx * kb
            txt(ctx, lab, x0 - 30, y + bh * 0.68, 34, P["white"], kb, anchor="r", font=FB)
            gq.rrect(ctx, x0, y, max(10, w), bh, 10); lg = cairo.LinearGradient(x0, y, x0, y + bh); lg.add_color_stop_rgba(0, *[min(1, c + 0.15) for c in col], kb); lg.add_color_stop_rgba(1, *col, kb)
            ctx.set_source(lg); ctx.fill()
            for seg in it[6] if len(it) > 6 else []:  # divisiones (p. ej. "2 canales")
                xs = x0 + (x1 - x0) * seg / mx * kb; ctx.set_source_rgba(*P["ink"], kb); ctx.rectangle(xs - 3, y, 6, bh); ctx.fill()
            lw_ = tw_(ctx, s_, 44, FA)
            if x0 + max(10, w) + 22 + lw_ > W - 50: txt(ctx, s_, x0 + max(10, w) - 22, y + bh * 0.72, 44, self.P["ink"], kb, anchor="r", font=FA, shadow=False)
            else: txt(ctx, s_, x0 + max(10, w) + 22, y + bh * 0.72, 44, col, kb, font=FA)
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ alturas (siluetas)
    def sc_heights(self, ctx, v, u, D, k):
        P = self.P; items = v["items"]; base = v.get("base", 840); sc = v.get("sc", 0.68)  # px por metro
        n = len(items); x0 = 260; dx = (W - 520) / max(1, n - 1)
        ctx.set_source_rgba(*P["sand"], 0.6 * k); ctx.rectangle(120, base, W - 240, 4); ctx.fill()
        for j, it in enumerate(items):
            lab, hm, col, at, kind = it[:5]; kb = back(prog(u, at, at + 1.0)) * k
            if kb <= 0: continue
            x = x0 + j * dx; h = hm * sc * min(1.05, kb); kk = min(1, kb)
            ctx.save()
            if kind == "line":  # The Line: muro largo que se pierde
                gw = 300; lg = cairo.LinearGradient(x - gw / 2, 0, x + gw / 2, 0)
                lg.add_color_stop_rgba(0, *P["mirror"], 0.95 * kk); lg.add_color_stop_rgba(0.5, 0.55, 0.72, 0.85, 0.95 * kk); lg.add_color_stop_rgba(1, *P["mirror"], 0.9 * kk)
                ctx.rectangle(x - gw / 2, base - h, gw, h); ctx.set_source(lg); ctx.fill()
                for q in range(1, 12): ctx.set_source_rgba(0.2, 0.3, 0.4, 0.25 * kk); ctx.rectangle(x - gw / 2 + q * gw / 12, base - h, 1.5, h); ctx.fill()
                txt(ctx, "→ 170 km", x + gw / 2 + 12, base - h + 40, 28, P["gold"], kk, font=FB)
            elif kind == "needle":  # Burj: aguja escalonada
                for q in range(6):
                    ww = 120 - q * 18; hh = h * (1 - q * 0.15)
                    ctx.rectangle(x - ww / 2, base - hh, ww, hh); ctx.set_source_rgba(*col, (0.55 + q * 0.07) * kk); ctx.fill()
                ctx.move_to(x - 4, base - h); ctx.line_to(x, base - h - 60 * kk); ctx.line_to(x + 4, base - h); ctx.fill()
            elif kind == "empire":
                for (ww, f) in ((150, 0.72), (110, 0.86), (70, 0.95), (30, 1.0)):
                    ctx.rectangle(x - ww / 2, base - h * f, ww, h * f); ctx.set_source_rgba(*col, 0.85 * kk); ctx.fill()
            else:  # torre
                ctx.move_to(x - 70, base); ctx.line_to(x - 52, base - h); ctx.line_to(x + 52, base - h); ctx.line_to(x + 70, base); ctx.close_path(); ctx.set_source_rgba(*col, 0.85 * kk); ctx.fill()
            for q in range(int(h / 28)):  # ventanas
                if kind != "line": ctx.set_source_rgba(1, 0.9, 0.6, 0.12 * kk); ctx.rectangle(x - 30, base - 18 - q * 28, 60, 4); ctx.fill()
            ctx.restore()
            txt(ctx, f"{hm} m", x, base - h - (80 if kind == "needle" else 22), 40, col, kk, anchor="c", font=FA)
            txt(ctx, lab, x, base + 44, 28, P["white"], kk, anchor="c", font=FB, shadow=False)
        # persona para escala
        gq.figure(ctx, 150, base - 6, 0.25, 0, 0, alpha=k, col=P["white"])
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ densidad
    def sc_density(self, ctx, v, u, D, k):
        P = self.P; rng = np.random.default_rng(3)
        for j, (lab, n, s_, col, at, cx) in enumerate(v["items"]):
            kb = eout(prog(u, at, at + 0.5)) * k
            if kb <= 0: continue
            sz = 420; x0, y0 = cx - sz / 2, 300
            gq.rrect(ctx, x0, y0, sz, sz, 14); ctx.set_source_rgba(*P["glass"], 0.7 * kb); ctx.fill_preserve(); ctx.set_source_rgba(*col, 0.8 * kb); ctx.set_line_width(3); ctx.stroke()
            nn = int(n * ease(prog(u, at + 0.3, at + 3.0)))
            pts = rng.random((n, 2))
            for q in range(nn):
                ctx.set_source_rgba(*col, 0.9 * kb); ctx.new_path(); ctx.arc(x0 + 12 + pts[q, 0] * (sz - 24), y0 + 12 + pts[q, 1] * (sz - 24), 4.5, 0, 2 * math.pi); ctx.fill()
            txt(ctx, lab, cx, y0 - 26, 34, P["white"], kb, anchor="c", font=FB)
            txt(ctx, s_, cx, y0 + sz + 70, 54, col, kb, anchor="c", font=FA)
        if v.get("note"): txt(ctx, v["note"], W / 2, 860, 26, P["dim"], 0.9 * k, anchor="c", shadow=False)
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ torta (porcentaje)
    def sc_donut(self, ctx, v, u, D, k):
        P = self.P; cx, cy, r = v.get("cx", 640), 540, 260; pct = v["pct"]
        f = ease(prog(u, 0.6, 2.6)) * pct / 100
        ctx.set_line_width(90); ctx.set_source_rgba(*P["mirror"], 0.15 * k); ctx.new_path(); ctx.arc(cx, cy, r, 0, 2 * math.pi); ctx.stroke()
        ctx.set_source_rgba(*v.get("col", P["coral"]), k); ctx.new_path(); ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * f); ctx.stroke()
        s_ = f"{f * 100:.1f}".replace(".", ",") + " %"
        txt(ctx, s_, cx, cy + 30, 110, P["white"], k, anchor="c", font=FA)
        txt(ctx, v.get("lab", ""), cx, cy + 90, 28, P["dim"], k, anchor="c", shadow=False)
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ línea vs círculo (viajes)
    def sc_commute(self, ctx, v, u, D, k):
        P = self.P; rng = np.random.default_rng(7)
        # línea
        lx0, lx1, ly = 140, 1780, 330
        kl = eout(prog(u, 0.3, 1.2)) * k
        ctx.set_source_rgba(*P["mirror"], 0.9 * kl); ctx.rectangle(lx0, ly - 9, (lx1 - lx0) * kl, 18); ctx.fill()
        txt(ctx, "THE LINE · 170 km", lx0, ly - 34, 28, P["mirror"], kl, font=FB)
        # círculo de igual superficie (34 km² → radio 3,3 km): a escala sería diminuto; lo mostramos agrandado ×6
        kc = eout(prog(u, v.get("circ_at", 4.0), v.get("circ_at", 4.0) + 0.8)) * k
        ccx, ccy, cr = 1560, 640, 120
        if kc > 0:
            ctx.set_source_rgba(*P["teal"], 0.35 * kc); ctx.new_path(); ctx.arc(ccx, ccy, cr * kc, 0, 2 * math.pi); ctx.fill_preserve(); ctx.set_source_rgba(*P["teal"], kc); ctx.set_line_width(4); ctx.stroke()
            txt(ctx, "MISMA SUPERFICIE EN CÍRCULO", ccx, ccy + cr + 50, 24, P["teal"], kc, anchor="c", font=FB, shadow=False)
            txt(ctx, "(radio 3,3 km)", ccx, ccy + cr + 82, 22, P["dim"], kc, anchor="c", shadow=False)
        # viajes aleatorios sobre la línea
        for q in range(9):
            ph = (u * 0.45 + q / 9) % 1; a_, b_ = rng.random(), rng.random()
            xa, xb = lx0 + a_ * (lx1 - lx0), lx0 + b_ * (lx1 - lx0)
            if kl < 1: break
            arc_h = abs(xb - xa) * 0.18
            ctx.new_path(); ctx.set_line_width(3); ctx.set_source_rgba(*P["gold"], 0.65 * (1 - ph) * k)
            ctx.move_to(xa, ly); ctx.curve_to(xa, ly + arc_h, xb, ly + arc_h, xb, ly); ctx.stroke()
            t_ = ph; px = (1 - t_) ** 3 * xa + 3 * (1 - t_) ** 2 * t_ * xa + 3 * (1 - t_) * t_ ** 2 * xb + t_ ** 3 * xb
            py = ly + 3 * (1 - t_) * t_ * arc_h
            glow(ctx, px, py, 0, 16, P["gold"], 0.9 * k)
        if kc > 0:
            for q in range(9):
                ph = (u * 0.8 + q / 9) % 1; a1, a2, r1, r2 = rng.random() * 6.28, rng.random() * 6.28, math.sqrt(rng.random()) * cr, math.sqrt(rng.random()) * cr
                x1_, y1_ = ccx + r1 * math.cos(a1), ccy + r1 * math.sin(a1); x2_, y2_ = ccx + r2 * math.cos(a2), ccy + r2 * math.sin(a2)
                ctx.set_source_rgba(1, 1, 1, 0.5 * kc * (1 - ph)); ctx.set_line_width(2); ctx.move_to(x1_, y1_); ctx.line_to(x2_, y2_); ctx.stroke()
        for ct in v.get("counters", []): self.counter_draw(ctx, list(ct), u, k)
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ aves migratorias
    def sc_birds(self, ctx, v, u, D, k):
        P = self.P; wall_x = 1250
        ctx.set_source_rgba(*P["mirror"], 0.85 * k); ctx.rectangle(wall_x, 200, 40, 660); ctx.fill()
        lg = cairo.LinearGradient(wall_x, 0, wall_x + 40, 0); lg.add_color_stop_rgba(0, 1, 1, 1, 0.5 * k); lg.add_color_stop_rgba(1, 0.4, 0.6, 0.8, 0.2 * k)
        ctx.set_source(lg); ctx.rectangle(wall_x, 200, 40, 660); ctx.fill()
        rng = np.random.default_rng(11)
        for q in range(46):
            ph = (u * 0.12 + rng.random()) % 1; y = 230 + rng.random() * 560
            x = -60 + ph * 1500
            if x > wall_x - 20: continue
            fl = math.sin(u * 9 + q) * 9; s_ = 0.7 + 0.6 * rng.random()
            ctx.set_source_rgba(*P["white"], 0.85 * k); ctx.set_line_width(3); ctx.move_to(x - 16 * s_, y - fl * s_); ctx.line_to(x, y); ctx.line_to(x - 16 * s_, y + 3 - fl * s_ + 12 * s_ * 0); ctx.stroke()
            ctx.move_to(x, y); ctx.line_to(x + 14 * s_, y - fl * s_); ctx.stroke()
        for ct in v.get("counters", []): self.counter_draw(ctx, list(ct), u, k)
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ cita / dos posturas
    def sc_quote(self, ctx, v, u, D, k):
        P = self.P; kq = eout(prog(u, 0.3, 1.0)) * k
        x, y, w = 260, 300, 1400
        txt(ctx, "“", x - 40, y + 80, 220, P["gold"], kq, font=FA, shadow=False)
        for j, ln in enumerate(wrap(ctx, v["q"], 52, w, FB)):
            kj = eout(prog(u, 0.5 + j * 0.35, 1.0 + j * 0.35)) * k
            txt(ctx, ln, x + 90, y + 40 + j * 70, 52, P["white"], kj, font=FB)
        ka = eout(prog(u, 2.0, 2.5)) * k
        txt(ctx, v.get("who", ""), x + 90, 680, 30, P["gold"], ka, font=FB, shadow=False)
        if v.get("note"): self.chipx(ctx, v["note"], x + 90, 760, 26, P["coral"], eout(prog(u, v.get("note_at", 4), v.get("note_at", 4) + 0.5)) * k)

    def sc_split(self, ctx, v, u, D, k):
        P = self.P; cols = v["cols"]; n = len(cols); cw = (1700 - 60 * (n - 1)) / n; x0 = (W - (n * cw + (n - 1) * 60)) / 2
        y = v.get("y", 230); h = v.get("h", 560)
        for c, col in enumerate(cols):
            head, color, items = col[:3]; at = col[3] if len(col) > 3 else 0.5 + c * 3.0
            kc = eout(prog(u, at, at + 0.6)) * k
            if kc <= 0: continue
            x = x0 + c * (cw + 60) + (1 - kc) * (-80 if c == 0 else 80)
            gq.rrect(ctx, x, y, cw, h, 20); ctx.set_source_rgba(*P["glass"], 0.8 * kc); ctx.fill_preserve(); ctx.set_source_rgba(*color, 0.8 * kc); ctx.set_line_width(3); ctx.stroke()
            ctx.rectangle(x, y, cw, 10); ctx.set_source_rgba(*color, kc); ctx.fill()
            txt(ctx, head, x + 40, y + 90, 54, color, kc, font=FA)
            yy = y + 160
            for j, it in enumerate(items):
                ita = it if isinstance(it, str) else it[0]; ia = at + 0.8 + j * 1.4 if isinstance(it, str) else it[1]
                kj = eout(prog(u, ia, ia + 0.4)) * kc
                lines_ = wrap(ctx, ita, 34, cw - 110)
                if kj > 0:
                    ctx.set_source_rgba(*color, kj); ctx.rectangle(x + 40, yy - 20, 14, 14); ctx.fill()
                    for q, ln in enumerate(lines_): txt(ctx, ln, x + 72 + (1 - kj) * 30, yy - 2 + q * 44, 34, P["white"], kj, shadow=False)
                yy += 44 * len(lines_) + 28
        self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ pizza (humor: 1,4 %)
    def sc_pizza(self, ctx, v, u, D, k):
        P = self.P; cx, cy, r = 620, 540, 270; frac = v.get("frac", 2.4 / 170)
        kz = ease(prog(u, v.get("at", 2.5), v.get("at", 2.5) + 2.5)); rem = 1 - (1 - frac) * kz
        kk = back(prog(u, 0.2, 1.0)) * k
        ctx.save(); ctx.translate(cx, cy); ctx.scale(kk, kk)
        a0 = -math.pi / 2; a1 = a0 + 2 * math.pi * rem
        ctx.new_path(); ctx.move_to(0, 0); ctx.arc(0, 0, r, a0, a1); ctx.close_path(); ctx.set_source_rgb(0.93, 0.66, 0.30); ctx.fill()
        ctx.new_path(); ctx.move_to(0, 0); ctx.arc(0, 0, r - 26, a0, a1); ctx.close_path(); ctx.set_source_rgb(0.98, 0.83, 0.45); ctx.fill()
        rng = np.random.default_rng(5)
        for q in range(26):
            a = rng.random() * 2 * math.pi; d = 40 + rng.random() * (r - 80)
            if ((a - a0) % (2 * math.pi)) > 2 * math.pi * rem: continue
            ctx.new_path(); ctx.arc(d * math.cos(a), d * math.sin(a), 18, 0, 2 * math.pi); ctx.set_source_rgb(0.80, 0.22, 0.18); ctx.fill()
        if rem < 1:
            ctx.new_path(); ctx.arc(0, 0, r, a1, a0 + 2 * math.pi); ctx.set_dash([10, 10]); ctx.set_source_rgba(*P["mirror"], 0.5); ctx.set_line_width(3); ctx.stroke(); ctx.set_dash([])
        ctx.restore()
        for ct in v.get("counters", []): self.counter_draw(ctx, list(ct), u, k)
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ cuatro ciudades desde cero
    def sc_cities(self, ctx, v, u, D, k):
        P = self.P; items = v["items"]; cw, ch = 400, 520; gap = 30; x0 = (W - (4 * cw + 3 * gap)) / 2; y0 = 230
        for j, it in enumerate(items):
            name, year, kind, note, col, at = it
            kc = back(prog(u, at, at + 0.7)) * k; kk = min(1, kc)
            if kc <= 0: continue
            x = x0 + j * (cw + gap); y = y0 + (1 - kk) * 80
            act = 1.0 if v.get("focus") is None else (1.0 if prog(u, at, at + 0.1) and (j == len([i for i in items if u >= i[5]]) - 1) else 0.55)
            gq.rrect(ctx, x, y, cw, ch, 18); ctx.set_source_rgba(*P["glass"], 0.85 * kk); ctx.fill_preserve(); ctx.set_source_rgba(*col, 0.8 * kk * act); ctx.set_line_width(3); ctx.stroke()
            txt(ctx, year, x + 26, y + 60, 40, col, kk, font=FA, shadow=False)
            txt(ctx, name, x + 26, y + 108, 34, P["white"], kk, font=FB, shadow=False)
            # mini dibujo
            cx, cy = x + cw / 2, y + 270; kd = ease(prog(u, at + 0.4, at + 2.2)) * kk
            ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            if kind == "lineal":
                ctx.set_source_rgba(*col, kd); ctx.set_line_width(6); ctx.move_to(x + 40, cy); ctx.line_to(x + 40 + (cw - 80) * kd, cy); ctx.stroke()
                for q in range(int(14 * kd)):
                    for s in (-1, 1): ctx.rectangle(x + 50 + q * 22, cy + s * 18 - (8 if s < 0 else 0), 14, 10); ctx.set_source_rgba(*P["sand"], kd); ctx.fill()
                tx = x + 40 + ((u * 60) % (cw - 80)); glow(ctx, tx, cy, 0, 18, P["gold"], kd)
            elif kind == "avion":  # Plano Piloto de Brasilia (forma de avión)
                ctx.set_source_rgba(*col, kd); ctx.set_line_width(7)
                ctx.move_to(cx - 150, cy - 30); ctx.curve_to(cx - 60, cy + 30 * kd, cx + 60, cy + 30 * kd, cx + 150, cy - 30); ctx.stroke()
                ctx.move_to(cx, cy - 110 * kd); ctx.line_to(cx, cy + 110 * kd); ctx.stroke()
                ctx.set_source_rgba(*P["teal"], 0.6 * kd); ctx.new_path(); ctx.arc(cx + 70, cy + 60, 34, 0, 6.28); ctx.fill()
            elif kind == "masdar":
                for q in range(int(25 * kd)):
                    gx, gy = q % 5, q // 5; full = (gx + gy) % 5 == 0
                    ctx.rectangle(cx - 110 + gx * 46, cy - 110 + gy * 46, 38, 38); ctx.set_source_rgba(*(col if full else P["mirror"]), (0.9 if full else 0.15) * kd); ctx.fill()
            elif kind == "nusa":
                ctx.set_source_rgba(*col, 0.25 * kd); ctx.new_path(); ctx.arc(cx, cy, 120, 0, 6.28); ctx.fill()
                ctx.set_source_rgba(*col, kd); ctx.set_line_width(5); ctx.new_path(); ctx.arc(cx, cy, 120, -1.57, -1.57 + 6.28 * 0.3 * kd); ctx.stroke()
                txt(ctx, "30 %", cx, cy + 16, 46, col, kd, anchor="c", font=FA, shadow=False)
            ctx.restore()
            for q, ln in enumerate(wrap(ctx, note, 26, cw - 50)):
                txt(ctx, ln, x + 26, y + 420 + q * 34, 26, P["white"], kk * 0.95, shadow=False)
        self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ estadio colgante
    def sc_stadium(self, ctx, v, u, D, k):
        P = self.P; base = 880; top = 220; wx0, wx1 = 300, 1620
        ke = eout(prog(u, 0.2, 1.0)) * k
        lg = cairo.LinearGradient(0, top, 0, base); lg.add_color_stop_rgba(0, *P["mirror"], 0.9 * ke); lg.add_color_stop_rgba(1, 0.45, 0.6, 0.72, 0.9 * ke)
        ctx.rectangle(wx0, top, wx1 - wx0, base - top); ctx.set_source(lg); ctx.fill()
        for q in range(1, 30): ctx.set_source_rgba(0.2, 0.3, 0.4, 0.2 * ke); ctx.rectangle(wx0 + q * (wx1 - wx0) / 30, top, 1.5, base - top); ctx.fill()
        # hueco con el estadio a 350 m (escala 660 px = 500 m)
        sy = base - 350 / 500 * (base - top); ks = back(prog(u, 1.0, 2.0)) * k; kk = min(1, ks)
        cx = (wx0 + wx1) / 2
        ctx.save(); ctx.translate(cx, sy); ctx.scale(ks, ks)
        ctx.new_path(); ctx.save(); ctx.scale(1, 0.32); ctx.arc(0, 0, 230, 0, 6.28); ctx.restore(); ctx.set_source_rgba(*P["ink"], 0.9); ctx.fill()
        ctx.new_path(); ctx.save(); ctx.scale(1, 0.32); ctx.arc(0, 0, 210, 0, 6.28); ctx.restore(); ctx.set_source_rgba(0.85, 0.85, 0.9, 1); ctx.set_line_width(14); ctx.stroke()
        ctx.new_path(); ctx.save(); ctx.scale(1, 0.32); ctx.arc(0, 0, 150, 0, 6.28); ctx.restore(); ctx.set_source_rgb(0.2, 0.62, 0.3); ctx.fill()
        ctx.restore()
        if kk > 0:
            ctx.set_source_rgba(*P["gold"], kk); ctx.set_line_width(3); ctx.move_to(wx1 + 40, base); ctx.line_to(wx1 + 40, sy); ctx.stroke()
            txt(ctx, "350 m", wx1 + 60, (base + sy) / 2, 40, P["gold"], kk, font=FA)
            gq.figure(ctx, wx0 - 60, base - 6, 0.25, 0, 0, alpha=k, col=P["white"])
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ menú del video
    def sc_menu(self, ctx, v, u, D, k):
        P = self.P; items = v["items"]; cols = 3; cw, ch = 520, 150; gx, gy = 40, 34
        x0 = (W - (cols * cw + (cols - 1) * gx)) / 2; y0 = 260
        for j, s_ in enumerate(items):
            at = 0.5 + j * v.get("step", 1.1); kc = back(prog(u, at, at + 0.6)) * k; kk = min(1, kc)
            if kc <= 0: continue
            x = x0 + (j % cols) * (cw + gx); y = y0 + (j // cols) * (ch + gy) + (1 - kk) * 60
            gq.rrect(ctx, x, y, cw, ch, 16); ctx.set_source_rgba(*P["glass"], 0.85 * kk); ctx.fill_preserve(); ctx.set_source_rgba(*P["mirror"], 0.5 * kk); ctx.set_line_width(2); ctx.stroke()
            txt(ctx, f"{j + 1:02d}", x + 28, y + 96, 72, P["gold"], kk, font=FA, shadow=False)
            for q, ln in enumerate(wrap(ctx, s_, 32, cw - 170)): txt(ctx, ln, x + 140, y + 66 + q * 40, 32, P["white"], kk, shadow=False)

    # ------------------------------------------------------------------ NEO + M
    def sc_neo(self, ctx, v, u, D, k):
        P = self.P; cy = 520
        kn = eout(prog(u, 0.3, 1.0)) * k; km = back(prog(u, v.get("m_at", 4.0), v.get("m_at", 4.0) + 0.7)) * k
        x = W / 2 - 330
        txt(ctx, "NEO", x - (1 - kn) * 200, cy + 90, 260, P["white"], kn, font=FA)
        txt(ctx, "griego: NUEVO", x + 20, cy + 190, 32, P["dim"], kn, font=FB, shadow=False)
        if km > 0:
            ctx.save(); ctx.translate(x + 470, cy); ctx.scale(km, km); txt(ctx, "M", 0, 90, 260, P["gold"], min(1, km), anchor="c", font=FA); ctx.restore()
            txt(ctx, "mustaqbal = FUTURO", x + 360, cy + 190, 32, P["gold"], min(1, km), font=FB, shadow=False)
        kf = eout(prog(u, v.get("f_at", 8.0), v.get("f_at", 8.0) + 0.6)) * k
        if kf > 0: self.chipx(ctx, "“NUEVO FUTURO”", W / 2, 840, 40, P["teal"], kf, anchor="c")

    # ------------------------------------------------------------------ ideas locas (luna, playa, dino)
    def sc_ideas(self, ctx, v, u, D, k):
        P = self.P; items = v["items"]; cw = 470; gap = 60; x0 = (W - (3 * cw + 2 * gap)) / 2; y0 = 260
        for j, (lab, kind, at) in enumerate(items):
            kc = back(prog(u, at, at + 0.7)) * k; kk = min(1, kc)
            if kc <= 0: continue
            x = x0 + j * (cw + gap); cx, cy = x + cw / 2, y0 + 230
            gq.rrect(ctx, x, y0 + (1 - kk) * 60, cw, 480, 22); ctx.set_source_rgba(*P["glass"], 0.85 * kk); ctx.fill()
            bob = 8 * math.sin(u * 2 + j)
            if kind == "moon":
                glow(ctx, cx, cy + bob, 60, 190, (1, 0.95, 0.8), 0.35 * kk)
                ctx.new_path(); ctx.arc(cx, cy + bob, 100, 0, 6.28); ctx.set_source_rgba(0.95, 0.93, 0.85, kk); ctx.fill()
                for (ox, oy, rr) in ((-30, -20, 18), (35, 25, 12), (10, -50, 10), (-20, 45, 9)):
                    ctx.new_path(); ctx.arc(cx + ox, cy + oy + bob, rr, 0, 6.28); ctx.set_source_rgba(0.78, 0.76, 0.7, kk); ctx.fill()
            elif kind == "beach":
                for q in range(5):
                    ctx.set_line_width(8); ctx.set_source_rgba(0.3, 1.0, 0.9, kk * (0.4 + 0.6 * abs(math.sin(u * 2 + q)))); ctx.new_path()
                    for xx in range(0, 300, 10): (ctx.move_to if xx == 0 else ctx.line_to)(cx - 150 + xx, cy - 60 + q * 34 + 10 * math.sin(xx / 30 + u * 2 + q))
                    ctx.stroke()
                glow(ctx, cx, cy, 20, 200, (0.2, 1, 0.9), 0.25 * kk)
            elif kind == "dino":
                ctx.save(); ctx.translate(cx, cy + 40 + bob * 0.4); ctx.scale(1.1, 1.1)
                ctx.set_source_rgba(0.55, 0.62, 0.7, kk); ctx.new_path()
                pts = [(-130, 20), (-60, -10), (-20, -30), (20, -32), (40, -80), (60, -110), (100, -112), (112, -95), (80, -86), (66, -70), (60, -30), (70, 40), (50, 40), (40, 0), (0, 10), (-10, 45), (-30, 45), (-30, 15), (-80, 20)]
                for q, (px, py) in enumerate(pts): (ctx.move_to if q == 0 else ctx.line_to)(px, py)
                ctx.close_path(); ctx.fill()
                ctx.set_source_rgba(1, 0.2, 0.2, kk * (0.6 + 0.4 * math.sin(u * 8))); ctx.new_path(); ctx.arc(95, -100, 6, 0, 6.28); ctx.fill()
                ctx.restore()
            txt(ctx, lab, cx, y0 + 440, 34, P["white"], kk, anchor="c", font=FB)
        self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ corte transversal de la ciudad
    def sc_section(self, ctx, v, u, D, k):
        P = self.P; g0 = 760; top = 200; xl, xr = 640, 1280; wt = 70  # 500 m = 560 px; 200 m = 640 px (esquema, no a escala)
        ke = eout(prog(u, 0.2, 1.2)) * k
        ctx.set_source_rgba(*P["sand"], 0.5 * ke); ctx.rectangle(0, g0, W, H - g0); ctx.fill()
        ctx.set_source_rgba(0.35, 0.24, 0.16, 0.9 * ke); ctx.rectangle(0, g0 + 6, W, 120); ctx.fill()
        hgt = (g0 - top) * ke
        for x in (xl - wt, xr):
            lg = cairo.LinearGradient(x, 0, x + wt, 0); lg.add_color_stop_rgba(0, *P["mirror"], 0.95 * k); lg.add_color_stop_rgba(1, 0.45, 0.6, 0.72, 0.95 * k)
            ctx.rectangle(x, g0 - hgt, wt, hgt); ctx.set_source(lg); ctx.fill()
        # capas: viviendas, oficinas, parques, escuelas…
        names = v.get("layers", ["Viviendas", "Oficinas", "Parques", "Escuelas", "Comercios"])
        cols_ = [P["sand"], P["teal"], (0.35, 0.75, 0.4), P["gold"], P["coral"]]
        nl = 8; lh = (g0 - top) / nl
        for q in range(nl):
            kq = back(prog(u, 1.0 + q * 0.35, 1.5 + q * 0.35)) * k
            if kq <= 0: continue
            y = g0 - (q + 1) * lh
            for side in (0, 1):
                ww = 120 + ((q * 7 + side * 3) % 4) * 30
                x = xl + 6 if side == 0 else xr - 6 - ww
                ctx.rectangle(x, y + 6, ww * min(1, kq), lh - 12); ctx.set_source_rgba(*cols_[(q + side) % 5], 0.8 * min(1, kq)); ctx.fill()
            if q % 2 == 0: ctx.rectangle(xl + 140, y + lh - 10, (xr - xl - 280) * min(1, kq), 6); ctx.set_source_rgba(*P["mirror"], 0.45 * min(1, kq)); ctx.fill()
        for j, nm in enumerate(names):
            kj = eout(prog(u, 2.0 + j * 0.5, 2.4 + j * 0.5)) * k
            self.chipx(ctx, nm, 360, 300 + j * 80, 26, cols_[j % 5], kj, anchor="r")
        # ascensor
        ka = eout(prog(u, 3.0, 3.5)) * k
        if ka > 0:
            ex = (xl + xr) / 2; ctx.set_source_rgba(*P["mirror"], 0.4 * ka); ctx.rectangle(ex - 3, top, 6, g0 - top); ctx.fill()
            ey = g0 - 40 - (0.5 - 0.5 * math.cos(u * 0.9)) * (g0 - top - 80)
            gq.rrect(ctx, ex - 22, ey - 22, 44, 44, 6); ctx.set_source_rgba(*P["gold"], ka); ctx.fill()
        # tren subterráneo
        kt = eout(prog(u, v.get("train_at", 5.0), v.get("train_at", 5.0) + 0.6)) * k
        if kt > 0:
            ty = g0 + 70; ctx.set_source_rgba(0.6, 0.85, 1, 0.35 * kt); ctx.new_path(); ctx.arc((xl + xr) / 2, ty, 44, 0, 6.28); ctx.fill()
            ctx.set_source_rgba(0.6, 0.95, 1, kt); ctx.new_path(); ctx.arc((xl + xr) / 2, ty, 30, 0, 6.28); ctx.fill()
            glow(ctx, (xl + xr) / 2, ty, 20, 90, (0.4, 0.9, 1), 0.6 * kt)
            self.chipx(ctx, "Tren de alta velocidad", (xl + xr) / 2 + 70, ty, 24, P["teal"], kt)
        # cotas
        kd = eout(prog(u, 1.5, 2.0)) * k
        if kd > 0:
            ctx.set_source_rgba(*P["gold"], kd); ctx.set_line_width(3)
            ctx.move_to(xr + wt + 50, g0); ctx.line_to(xr + wt + 50, top); ctx.stroke(); txt(ctx, "500 m", xr + wt + 70, (g0 + top) / 2, 46, P["gold"], kd, font=FA)
            ctx.move_to(xl - wt, top - 40); ctx.line_to(xr + wt, top - 40); ctx.stroke(); txt(ctx, "200 m", (xl + xr) / 2, top - 58, 40, P["gold"], kd, anchor="c", font=FA)
        # caminata de 5 minutos
        kw = eout(prog(u, v.get("walk_at", 99), v.get("walk_at", 99) + 0.5)) * k
        if kw > 0:
            px, py = (xl + xr) / 2 - 120, g0 - 3 * lh - 10
            for q in range(3):
                ph = (u * 0.6 + q / 3) % 1; ctx.set_source_rgba(*P["gold"], (1 - ph) * kw); ctx.set_line_width(3); ctx.new_path(); ctx.arc(px, py, 20 + ph * 220, 0, 6.28); ctx.stroke()
            gq.figure(ctx, px, py, 0.35, 0, 0, alpha=kw, col=P["white"]); self.chipx(ctx, "TODO A 5 MINUTOS", px, py - 270, 30, P["gold"], kw, anchor="c")
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ tren 170 km en 20 min
    def sc_train(self, ctx, v, u, D, k):
        P = self.P; x0, x1, y = 160, 1760, 470
        kl = eout(prog(u, 0.2, 1.0)) * k
        ctx.set_source_rgba(*P["mirror"], 0.8 * kl); ctx.rectangle(x0, y - 6, (x1 - x0) * kl, 12); ctx.fill()
        txt(ctx, "COSTA", x0, y + 60, 26, P["teal"], kl, font=FB, shadow=False); txt(ctx, "MONTAÑAS", x1, y + 60, 26, P["sand"], kl, anchor="r", font=FB, shadow=False)
        txt(ctx, "170 km", (x0 + x1) / 2, y - 40, 44, P["white"], kl, anchor="c", font=FA)
        f = (u * 0.22) % 1.15; f = min(1, f)
        tx = x0 + (x1 - x0) * ease(f)
        gq.rrect(ctx, tx - 90, y - 22, 180, 44, 22); ctx.set_source_rgba(*P["white"], k); ctx.fill()
        for q in range(6): ctx.set_source_rgba(0.4, 0.85, 1, 0.5 * k * (1 - q / 6)); ctx.rectangle(tx - 100 - q * 40, y - 4, 36, 8); ctx.fill()
        # reloj
        kc = eout(prog(u, 1.0, 1.5)) * k; cx, cy, r = 420, 720, 90
        if kc > 0:
            ctx.set_source_rgba(*P["glass"], 0.9 * kc); ctx.new_path(); ctx.arc(cx, cy, r, 0, 6.28); ctx.fill_preserve(); ctx.set_source_rgba(*P["gold"], kc); ctx.set_line_width(5); ctx.stroke()
            a = -math.pi / 2 + 2 * math.pi * (20 / 60) * ease(f)
            ctx.move_to(cx, cy); ctx.line_to(cx + r * 0.8 * math.cos(a), cy + r * 0.8 * math.sin(a)); ctx.stroke()
            ctx.new_path(); ctx.move_to(cx, cy); ctx.arc(cx, cy, r * 0.8, -math.pi / 2, a); ctx.close_path(); ctx.set_source_rgba(*P["gold"], 0.25 * kc); ctx.fill()
            txt(ctx, "20 min", cx + 130, cy + 20, 60, P["gold"], kc, font=FA)
        for ct in v.get("counters", []): self.counter_draw(ctx, list(ct), u, k)
        self.side_cards(ctx, v, u, k); self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ línea de tiempo propia
    def sc_tl(self, ctx, v, u, D, k):
        P = self.P; ev = v["events"]; x0, x1, y = 150, 1770, 560
        kl = eout(prog(u, 0, 0.8)) * k
        ctx.set_source_rgba(*P["sand"], 0.8 * kl); ctx.rectangle(x0, y - 3, (x1 - x0) * kl, 6); ctx.fill()
        n = len(ev); step = (x1 - x0) / max(1, n - 1) if n > 1 else 0
        for j, e in enumerate(ev):
            date, lab, col, at = e[:4]; kj = back(prog(u, at, at + 0.6)) * k; kk = min(1, kj)
            if kj <= 0: continue
            x = x0 + j * step if n > 1 else W / 2; up = j % 2 == 0
            ctx.save(); ctx.translate(x, y); ctx.rotate(math.pi / 4); ctx.scale(kj, kj); ctx.rectangle(-14, -14, 28, 28); ctx.set_source_rgba(*col, 1); ctx.fill(); ctx.restore()
            last = all(u < ee[3] for ee in ev[j + 1:])
            if last: glow(ctx, x, y, 0, 70, col, 0.6 * kk)
            cw = min(330, step * 1.6 if n > 1 else 400); cy = y - 230 if up else y + 60; cx = max(40, min(W - 40 - cw, x - cw / 2))
            ctx.set_source_rgba(*col, 0.6 * kk); ctx.set_line_width(2); ctx.move_to(x, y + (-18 if up else 18)); ctx.line_to(x, cy + (170 if up else 0)); ctx.stroke()
            gq.rrect(ctx, cx, cy + (1 - kk) * (30 if up else -30), cw, 170, 14); ctx.set_source_rgba(*P["glass"], 0.9 * kk); ctx.fill_preserve(); ctx.set_source_rgba(*col, 0.8 * kk); ctx.set_line_width(2); ctx.stroke()
            txt(ctx, date, cx + 20, cy + 50, 36, col, kk, font=FA, shadow=False)
            for q, ln in enumerate(wrap(ctx, lab, 25, cw - 36)[:3]): txt(ctx, ln, cx + 20, cy + 90 + q * 30, 25, P["white"], kk, shadow=False)
        self.labels(ctx, v, u, k)

    # ------------------------------------------------------------------ electrólisis (hidrógeno verde)
    def sc_electro(self, ctx, v, u, D, k):
        P = self.P
        # sol y molino
        ks = back(prog(u, 0.3, 1.0)) * k; kk = min(1, ks)
        if ks > 0:
            sx, sy = 300, 360; glow(ctx, sx, sy, 20, 140, P["gold"], 0.5 * kk)
            ctx.new_path(); ctx.arc(sx, sy, 60 * ks, 0, 6.28); ctx.set_source_rgba(*P["gold"], kk); ctx.fill()
            for q in range(10):
                a = q * 0.628 + u * 0.4; ctx.set_line_width(6); ctx.move_to(sx + 78 * math.cos(a), sy + 78 * math.sin(a)); ctx.line_to(sx + 104 * math.cos(a), sy + 104 * math.sin(a)); ctx.stroke()
            wx, wy = 300, 640; ctx.set_source_rgba(*P["mirror"], kk); ctx.set_line_width(8); ctx.move_to(wx, wy); ctx.line_to(wx, wy + 200); ctx.stroke()
            for q in range(3):
                a = u * 3 + q * 2.094; ctx.set_line_width(10); ctx.move_to(wx, wy); ctx.line_to(wx + 95 * math.cos(a), wy + 95 * math.sin(a)); ctx.stroke()
        # rayo hacia el tanque
        kb = eout(prog(u, 1.5, 2.2)) * k
        if kb > 0:
            ctx.set_source_rgba(*P["gold"], kb); ctx.set_line_width(7); ctx.set_line_join(cairo.LINE_JOIN_MITER)
            ctx.move_to(450, 500); ctx.line_to(560, 470); ctx.line_to(540, 540); ctx.line_to(660, 510); ctx.stroke()
            txt(ctx, "ELECTRICIDAD", 555, 440, 24, P["gold"], kb, anchor="c", font=FB, shadow=False)
        # tanque de agua con burbujas
        kt = eout(prog(u, 2.0, 2.8)) * k; tx, ty, tw, th = 720, 330, 480, 420
        if kt > 0:
            gq.rrect(ctx, tx, ty, tw, th, 30); ctx.set_source_rgba(*P["teal"], 0.18 * kt); ctx.fill_preserve(); ctx.set_source_rgba(*P["mirror"], 0.7 * kt); ctx.set_line_width(4); ctx.stroke()
            for side, col, nm in ((0, P["teal"], "H₂"), (1, P["white"], "O₂")):
                ex = tx + 120 + side * 240; ctx.set_source_rgba(*P["mirror"], 0.8 * kt); ctx.rectangle(ex - 10, ty + 60, 20, th - 100); ctx.fill()
                rng = np.random.default_rng(side + 3)
                for q in range(14):
                    ph = (u * (0.35 + 0.2 * rng.random()) + rng.random()) % 1
                    bx = ex + (rng.random() - 0.5) * 70; by = ty + th - 40 - ph * (th - 80)
                    ctx.new_path(); ctx.arc(bx, by, (5 if side else 7) + 4 * rng.random(), 0, 6.28); ctx.set_source_rgba(*col, 0.85 * kt * (1 - ph * 0.6)); ctx.fill()
                txt(ctx, nm, ex, ty - 24, 54, col, kt, anchor="c", font=FA)
            txt(ctx, "AGUA (H₂O)", tx + tw / 2, ty + th + 50, 30, P["white"], kt, anchor="c", font=FB, shadow=False)
        # flecha a amoníaco y barco
        ka = eout(prog(u, v.get("nh3_at", 6.0), v.get("nh3_at", 6.0) + 0.6)) * k
        if ka > 0:
            ctx.set_source_rgba(*P["teal"], ka); ctx.set_line_width(6); ctx.move_to(1240, 420); ctx.line_to(1400, 420); ctx.stroke()
            ctx.move_to(1400, 405); ctx.line_to(1425, 420); ctx.line_to(1400, 435); ctx.fill()
            self.chipx(ctx, "AMONÍACO (NH₃)", 1450, 420, 30, P["coral"], ka)
            bx = 1560 + 20 * math.sin(u); by = 640
            ctx.set_source_rgba(*P["coral"], ka); ctx.move_to(bx - 140, by); ctx.line_to(bx + 140, by); ctx.line_to(bx + 110, by + 50); ctx.line_to(bx - 120, by + 50); ctx.close_path(); ctx.fill()
            ctx.set_source_rgba(*P["white"], ka); ctx.rectangle(bx - 120, by - 50, 50, 50); ctx.fill()
            for q in range(3): ctx.new_path(); ctx.arc(bx - 20 + q * 60, by - 10, 22, math.pi, 0); ctx.fill()
            txt(ctx, "exportación", bx, by + 100, 26, P["dim"], ka, anchor="c", shadow=False)

    # ------------------------------------------------------------------ resumen final
    def sc_recap(self, ctx, v, u, D, k):
        P = self.P
        for j, (s_, at) in enumerate(v["items"]):
            kj = back(prog(u, at, at + 0.6)) * k; kk = min(1, kj)
            if kj <= 0: continue
            y = 290 + j * 190; x = 220 + (1 - kk) * -120
            txt(ctx, str(j + 1), x, y + 70, 150, P["gold"], kk, font=FA)
            for q, ln in enumerate(wrap(ctx, s_, 38, 1300)): txt(ctx, ln, x + 140, y + 10 + q * 48, 38, P["white"], kk)

    def sc_endcard(self, ctx, v, u, D, k):
        lf.Long.sc_endcard(self, ctx, v, u, D, k)

    # ------------------------------------------------------------------ título de capítulo + transiciones
    def chapter_title(self, ctx, t):
        P = self.P; S = self.S
        for n, i in enumerate(self.chap):
            if n == 0 or self.L[i].get("notitle"): continue
            u = t - S[i]
            if not (-0.1 <= u < 2.9): continue
            kin = eout(prog(u, 0, 0.45)); kout = 1 - ease(prog(u, 2.3, 2.85)); k = kin * kout
            ctx.set_source_rgba(*P["ink"], 0.62 * k); ctx.paint()
            yl = 560 - 40 * (1 - kout)
            lw = (W - 320) * eout(prog(u, 0.05, 0.8))
            lg = cairo.LinearGradient(160, 0, 160 + lw, 0); lg.add_color_stop_rgba(0, *P["sand"], k); lg.add_color_stop_rgba(1, *P["mirror"], k)
            ctx.set_source(lg); ctx.rectangle(160, yl, lw, 6); ctx.fill()
            glow(ctx, 160 + lw, yl + 3, 0, 60, (1, 1, 1), 0.8 * k)
            num = f"{n:02d}"
            ctx.save(); ctx.rectangle(0, 0, W, yl); ctx.clip()
            ctx.select_font_face(FA); ctx.set_font_size(230); ctx.move_to(160, yl - 20 + 240 * (1 - eout(prog(u, 0.1, 0.6)))); ctx.text_path(num)
            ctx.set_source_rgba(*P["gold"], k); ctx.set_line_width(4); ctx.stroke(); ctx.restore()
            ctx.save(); ctx.rectangle(450, 0, (W - 450) * eout(prog(u, 0.35, 1.1)), H); ctx.clip()
            name = self.L[i]["section"].upper(); sz = 110
            while tw_(ctx, name, sz, FA) > W - 560 and sz > 60: sz -= 4
            txt(ctx, name, 470, yl - 30, sz, P["white"], k, font=FA)
            ctx.restore()
            txt(ctx, f"CAPÍTULO {n} DE {len(self.chap) - 1}", 470, yl + 60, 26, P["sand"], k * eout(prog(u, 0.6, 1.0)), font=FB, shadow=False, spacing=3)

    def transition(self, arr, t):
        S = self.S
        for n, i in enumerate(self.chap):
            if n == 0: continue
            d = t - S[i] + 0.1
            if not (-0.45 <= d < 0.45): continue
            kind = self.trans[(n - 1) % len(self.trans)]; p = (d + 0.45) / 0.9  # 0..1
            img = arr[..., :3]
            if kind == "mirror":  # losa de espejo que barre la pantalla
                x = int(-400 + p * (W + 800)); xa, xb = max(0, x - 260), min(W, x + 260)
                if xb > xa:
                    seg = img[:, xa:xb].copy(); img[:, xa:xb] = np.clip(seg[:, ::-1].astype(np.int16) * 0.6 + 110, 0, 255).astype(np.uint8)
                    img[:, max(0, x - 6):min(W, x + 6)] = 255
                if p > 0.5: img[:, :max(0, x - 260)] = (img[:, :max(0, x - 260)] * 1.0).astype(np.uint8)
            elif kind == "blinds":
                a = 1 - abs(p - 0.5) * 2
                for r in range(0, H, 60):
                    hh = int(60 * a); img[r:r + hh] = (img[r:r + hh] * 0.15).astype(np.uint8)
            elif kind == "iris":
                a = 1 - abs(p - 0.5) * 2; rr = int((1 - a) * 1200)
                m = np.zeros((H, W), np.uint8); cv2.circle(m, (W // 2, H // 2), rr, 255, -1)
                img[m == 0] = (img[m == 0] * 0.08).astype(np.uint8)
            elif kind == "scan":
                y = int(p * H); img[:y] = (img[:y] * (0.4 + 0.6 * p)).astype(np.uint8) if p < 0.5 else img[:y]
                img[max(0, y - 4):min(H, y + 4)] = (255, 240, 200)
                band = slice(max(0, y - 80), min(H, y)); img[band] = np.clip(img[band].astype(np.int16) + 70, 0, 255).astype(np.uint8)
            elif kind == "slice":
                a = 1 - abs(p - 0.5) * 2; off = int(a * 260)
                for j, r in enumerate(range(0, H, 135)):
                    img[r:r + 135] = np.roll(img[r:r + 135], off if j % 2 else -off, axis=1)
            elif kind == "glitch":
                a = 1 - abs(p - 0.5) * 2; o = int(a * 40)
                if o: img[..., 2] = np.roll(img[..., 2], o, axis=1); img[..., 0] = np.roll(img[..., 0], -o, axis=1)
            elif kind == "sand":
                a = 1 - abs(p - 0.5) * 2; rng = np.random.default_rng(int(t * 30))
                m = rng.random((H // 8, W // 8)) < a; m = cv2.resize(m.astype(np.uint8), (W, H), interpolation=cv2.INTER_NEAREST).astype(bool)
                img[m] = (np.array(self.P["sand"][::-1]) * 200).astype(np.uint8)
            elif kind == "zoom":
                a = 1 - abs(p - 0.5) * 2; s = 1 + a * 0.5
                M = np.float32([[s, 0, (1 - s) * W / 2], [0, s, (1 - s) * H / 2]]); z = cv2.warpAffine(img, M, (W, H))
                img[:] = cv2.addWeighted(z, 0.7, np.full_like(z, 255), 0.3 * a, 0)

    # ------------------------------------------------------------------ frame
    def frame(self, t):
        arr = self.bg.copy(); self._arr = arr; sf = gq.surface(arr); ctx = cairo.Context(sf)
        S = self.S
        self.draw_dust(ctx, t)
        for (i, j) in self.groups:
            v = self.L[i]["vis"]
            end = (S[j + 1] if j + 1 < len(S) else self.total + 1)
            if not (S[i] - 0.35 <= t < end + 0.35): continue
            k = ease(prog(t, S[i] - 0.35, S[i] + 0.25)) * (1 - ease(prog(t, end - 0.3, end + 0.2)))
            if k <= 0: continue
            u = t - S[i]; D = end - S[i]
            getattr(self, "sc_" + v["type"])(ctx, v, u, D, k)
            self.title(ctx, v.get("title"), eout(prog(u, 0.25, 0.8)) * (1 - ease(prog(t, end - 0.4, end))), v.get("tcol"), v.get("tsize", 64), sub=v.get("sub"))
            if v.get("credit"): txt(ctx, v["credit"], W - 40, 905, 18, self.P["dim"], 0.8 * k, anchor="r", shadow=False)
        self.chapter_title(ctx, t)
        sf.flush(); self.transition(arr, t); sf.mark_dirty()
        sec = None
        for n, i in enumerate(self.chap):
            if t >= S[i] - 0.3: sec = (n, self.L[i]["section"], S[i])
        if sec and sec[0] > 0 and t < S[-1]:
            kk = eout(prog(t, sec[2] + 2.8, sec[2] + 3.3))
            s_ = f"{sec[0]:02d}  ·  {sec[1].upper()}"; w_ = tw_(ctx, s_, 22, FB)
            txt(ctx, s_, W - 60, 64, 22, self.P["white"], 0.85 * kk, anchor="r", font=FB, shadow=False, spacing=1)
            ctx.set_source_rgba(*self.P["sand"], 0.9 * kk); ctx.rectangle(W - 60 - w_ - 50, 57, 34, 3); ctx.fill()
        # banda inferior para que los subtítulos se lean siempre
        g = cairo.LinearGradient(0, 900, 0, H); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.55)
        ctx.set_source(g); ctx.rectangle(0, 900, W, 180); ctx.fill()
        self.caps.draw(ctx, t, W)
        fo = min(prog(t, 0, 0.5), 1 - prog(t, self.total - 0.8, self.total))
        if fo < 1:
            ctx.identity_matrix(); ctx.set_source_rgba(0, 0, 0, 1 - fo); ctx.paint()
        sf.flush(); return arr
