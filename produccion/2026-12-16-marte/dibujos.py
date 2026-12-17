"""Dibujos 2D del video de Marte (cairo, coordenadas 1920x1080): planetas, nave, astronauta, persona, pasaje, tablero de salidas."""
import math, numpy as np, cairocffi as cairo
import gq, longform2 as l2
from gq import ease, eout, prog, clamp, glow
from longform2 import txt, tw_, wrap, back
PI2 = 2 * math.pi; W, H = 1920, 1080
h = lambda x: ((x >> 16 & 255) / 255, (x >> 8 & 255) / 255, (x & 255) / 255)
RUST, RUST2, DARK, PEACH, CREAM, ICE, LIME, RED, GOLD, INK, WH, VIO, GREEN, STEEL, BLUE = map(h, (0xd4673b, 0xa84a2c, 0x5c2a25, 0xf6be94, 0xfaf1e3, 0x8fd3ff, 0xc9f26b, 0xf0524a, 0xffc04d, 0x170e1a, 0xffffff, 0xb57bff, 0x5fb548, 0xc3c9d1, 0x3f8fd6))
DIM = h(0xcbb9b8)
def K(t, a, d=0.5): return eout(prog(t, a, a + d))
def B(t, a, d=0.6): return max(1e-3, back(prog(t, a, a + d))) if t > a else 0.0
def disc(c, x, y, r, col, a=1): c.new_path(); c.arc(x, y, max(0.1, r), 0, PI2); c.set_source_rgba(*col, a); c.fill()
def line(c, pts, col, w, a=1, dash=None):
    c.new_path(); [(c.move_to if i == 0 else c.line_to)(*p) for i, p in enumerate(pts)]; c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if dash: c.set_dash(dash)
    c.set_source_rgba(*col, a); c.set_line_width(w); c.stroke(); c.set_dash([])
def poly(c, pts, col, a=1, edge=None, w=4):
    c.new_path(); [(c.move_to if i == 0 else c.line_to)(*p) for i, p in enumerate(pts)]; c.close_path(); c.set_source_rgba(*col, a)
    if edge: c.fill_preserve(); c.set_source_rgba(*edge, a); c.set_line_width(w); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    else: c.fill()
def rr(c, x, y, w, hh, r, col, a=1, edge=None, ew=4):
    gq.rrect(c, x, y, w, hh, r); c.set_source_rgba(*col, a)
    if edge: c.fill_preserve(); c.set_source_rgba(*edge, a); c.set_line_width(ew); c.stroke()
    else: c.fill()
def arrow(c, x0, y0, x1, y1, col, w=8, a=1):
    line(c, [(x0, y0), (x1, y1)], col, w, a); g = math.atan2(y1 - y0, x1 - x0); q = w * 3.2
    poly(c, [(x1 + q * .6 * math.cos(g), y1 + q * .6 * math.sin(g)), (x1 + q * math.cos(g + 2.5), y1 + q * math.sin(g + 2.5)), (x1 + q * math.cos(g - 2.5), y1 + q * math.sin(g - 2.5))], col, a)
_r = np.random.default_rng(5); BL = {k: _r.random((n, 4)) for k, n in (("marte", 26), ("tierra", 15), ("nubes", 16))}
def planet(c, x, y, r, kind="marte", rot=0.0, a=1.0, light=(-0.45, -0.5)):
    c.save(); c.push_group(); c.new_path(); c.arc(x, y, r, 0, PI2); c.set_source_rgb(*(RUST if kind == "marte" else BLUE)); c.fill_preserve(); c.clip()
    def blobs(key, col, sz):
        for lo, la, s, q in BL[key]:
            L = lo * PI2 + rot; la = (la - .5) * 2.5; cz = math.cos(L)
            if cz < 0.05: continue
            px, py = x + r * math.cos(la) * math.sin(L), y + r * math.sin(la); c.save(); c.translate(px, py); c.scale(max(.12, cz), .55 + .3 * q); c.new_path(); c.arc(0, 0, r * sz * (.4 + s), 0, PI2); c.restore(); c.set_source_rgba(*(col if q > .35 else [v * .88 for v in col]), 1 if key != "nubes" else .85); c.fill()
    if kind == "marte":
        blobs("marte", RUST2, .2)
        for s in (-1, 1): c.save(); c.translate(x, y + s * r * .98); c.scale(1, .28); c.new_path(); c.arc(0, 0, r * .34, 0, PI2); c.restore(); c.set_source_rgba(1, .95, .9, .9); c.fill()
    else: blobs("tierra", GREEN, .3); blobs("nubes", WH, .16)
    g = cairo.RadialGradient(x + light[0] * r, y + light[1] * r, r * .5, x + light[0] * r * .5, y + light[1] * r * .5, r * 1.6); g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, .05, .02, .1, .85); c.set_source(g); c.paint()
    c.pop_group_to_source(); c.paint_with_alpha(a); c.restore()
    c.new_path(); c.arc(x, y, r, 0, PI2); c.set_source_rgba(*(PEACH if kind == "marte" else ICE), .35 * a); c.set_line_width(max(2, r * .035)); c.stroke()
def ship(c, x, y, s, ang=0.0, fire=0.0, t=0.0, a=1.0):
    """nave plateada; y = centro, s = largo; ang = 0 apunta arriba"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s / 100, s / 100)
    if fire > 0:
        f = fire * (34 + 6 * math.sin(t * 40)); poly(c, [(-8, 50), (0, 50 + f), (8, 50)], GOLD, .95 * a); poly(c, [(-4, 50), (0, 50 + f * .6), (4, 50)], WH, a)
    poly(c, [(-9, 28), (-21, 46), (-19, 52), (-9, 50)], h(0x3a3b45), a); poly(c, [(9, 28), (21, 46), (19, 52), (9, 50)], h(0x3a3b45), a); poly(c, [(-8, -30), (-15, -22), (-14, -16), (-8, -18)], h(0x3a3b45), a); poly(c, [(8, -30), (15, -22), (14, -16), (8, -18)], h(0x3a3b45), a)
    c.new_path(); c.move_to(-10, 50); c.line_to(-10, -24); c.curve_to(-9, -40, -4, -48, 0, -50); c.curve_to(4, -48, 9, -40, 10, -24); c.line_to(10, 50); c.close_path(); g = cairo.LinearGradient(-10, 0, 10, 0)
    for q, v in ((0, .97), (.5, .85), (1, .55)): g.add_color_stop_rgba(q, v, v, v * 1.02, a)
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(.1, .08, .12, a); c.set_line_width(1.6); c.stroke()
    for yy in (-8, 12, 32): line(c, [(-10, yy), (10, yy)], (.4, .4, .45), .8, .6 * a)
    disc(c, 0, -26, 3, ICE, a); c.restore()
def limb(c, x, y, a1, l1, a2, l2_, w, col):
    x1, y1 = x + l1 * math.sin(a1), y + l1 * math.cos(a1); x2, y2 = x1 + l2_ * math.sin(a1 + a2), y1 + l2_ * math.cos(a1 + a2); line(c, [(x, y), (x1, y1), (x2, y2)], INK, w + 7); line(c, [(x, y), (x1, y1), (x2, y2)], col, w); return x2, y2
def person(c, x, y, s, shirt=BLUE, skin=h(0xd9a07a), hair=h(0x3a2a22), t=0.0, hat=None, ojotas=False, al=-.25, ar=.25, al2=0, ar2=0, pants=h(0x2e3350), face="ok"):
    """parado con los pies en (x, y); s = alto aprox. en px; hat='lana'|None"""
    c.save(); c.translate(x, y); c.scale(s / 300, s / 300); b = 2 * math.sin(t * 2.2)
    for q in (-1, 1):
        line(c, [(q * 20, -105), (q * 24, -12)], INK, 41); line(c, [(q * 20, -105), (q * 24, -12)], pants if not ojotas else skin, 33)
        if ojotas: line(c, [(q * 18, -118), (q * 22, -62)], pants, 37); rr(c, q * 24 - 24 + q * 5, -8, 48, 12, 6, LIME, 1, INK, 4); line(c, [(q * 24 - 14, -6), (q * 24 + q * 5, -18), (q * 24 + 14, -6)], RED, 6)
        else: rr(c, q * 26 - 24 + q * 6, -20, 48, 22, 10, WH, 1, INK, 5)
    limb(c, -44, -196 + b, al, 48, al2, 42, 22, skin); limb(c, 44, -196 + b, ar, 48, ar2, 42, 22, skin); rr(c, -48, -220 + b, 96, 122, 30, shirt, 1, INK, 6)
    limb(c, -44, -198 + b, al, 24, 0, 2, 28, shirt); limb(c, 44, -198 + b, ar, 24, 0, 2, 28, shirt)
    disc(c, 0, -262 + b, 45, INK); disc(c, 0, -262 + b, 40, skin); c.save(); c.new_path(); c.arc(0, -262 + b, 40, 0, PI2); c.clip(); c.rectangle(-50, -310 + b, 100, 28); c.set_source_rgb(*hair); c.fill(); c.restore()
    bl = .15 if (t % 3.4) < .12 else 1
    for q in (-1, 1): c.save(); c.translate(q * 15, -260 + b); c.scale(1, bl); disc(c, 0, 0, 5.5, INK); c.restore()
    c.new_path()
    if face == "ok": c.arc(0, -252 + b, 14, .35, math.pi - .35)
    elif face == "mal": c.arc(0, -232 + b, 13, math.pi + .4, PI2 - .4)
    else: c.arc(0, -242 + b, 7, 0, PI2)
    c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if hat == "lana": c.new_path(); c.arc(0, -276 + b, 44, math.pi, 0); c.close_path(); c.set_source_rgb(*RED); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); rr(c, -50, -286 + b, 100, 22, 10, CREAM, 1, INK, 5); disc(c, 0, -326 + b, 18, INK); disc(c, 0, -326 + b, 14, CREAM)
    c.restore()
def astro(c, x, y, s, t=0.0, acc=ICE, al=-.3, ar=.3, al2=0, ar2=0):
    c.save(); c.translate(x, y); c.scale(s / 300, s / 300); b = 2 * math.sin(t * 2); wh = h(0xf3f1ec); rr(c, -62, -232 + b, 124, 120, 22, h(0xaab0b8), 1, INK, 6)
    for q in (-1, 1): line(c, [(q * 24, -105), (q * 28, -16)], INK, 51); line(c, [(q * 24, -105), (q * 28, -16)], wh, 42); line(c, [(q * 27, -52), (q * 27.5, -44)], acc, 42); rr(c, q * 28 - 28, -24, 56, 26, 10, h(0x8d949c), 1, INK, 5)
    for q, a1, a2 in ((-1, al, al2), (1, ar, ar2)): hx, hy = limb(c, q * 50, -196 + b, a1, 46, a2, 44, 32, wh); disc(c, hx, hy, 20, INK); disc(c, hx, hy, 16, acc)
    rr(c, -54, -222 + b, 108, 130, 32, wh, 1, INK, 6); rr(c, -28, -190 + b, 56, 38, 8, h(0xd0d5da), 1, INK, 4); disc(c, -12, -171 + b, 6, RED); disc(c, 8, -171 + b, 6, LIME)
    disc(c, 0, -264 + b, 58, INK); disc(c, 0, -264 + b, 52, wh); rr(c, -36, -292 + b, 72, 52, 24, h(0xe08a1e), 1, INK, 5); rr(c, -26, -284 + b, 26, 10, 5, h(0xffe3a8)); c.restore()
def bubble(c, x, y, s_, k, col, right=False, size=40, maxw=640, fg=INK):
    if k <= 0: return
    L = wrap(c, s_, size, maxw, l2.FB); w_ = max(tw_(c, q, size, l2.FB) for q in L) + 56; hh = len(L) * size * 1.3 + 34; x0 = x - w_ if right else x
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y); rr(c, x0, y, w_, hh, 28, col); poly(c, [(x - 40, y + hh - 26), (x + 16, y + hh + 10), (x - 14, y + hh - 50)] if right else [(x + 40, y + hh - 26), (x - 16, y + hh + 10), (x + 14, y + hh - 50)], col)
    for i, q in enumerate(L): txt(c, q, x0 + 28, y + 17 + size * (1 + i * 1.3), size, fg, 1, font=l2.FB, shadow=False)
    c.restore()
def paper(c, x, y, w, hh, k=1.0, rot=0.0):
    k = max(1e-3, k)
    c.translate(x + w / 2, y + hh / 2); c.rotate(rot); c.scale(k, k); c.translate(-w / 2, -hh / 2); rr(c, 14, 18, w, hh, 14, (0, 0, 0), .35); rr(c, 0, 0, w, hh, 14, CREAM)
def board(c, x, y, rows, t):
    """tablero de aeropuerto con letras que giran. rows: [(t0, [(texto, ancho en letras, color)...])]"""
    cw, ch = 37, 62
    for j, (t0, cells) in enumerate(rows):
        yy = y + j * 92; xx = x
        for s_, n, col in cells:
            s_ = s_.ljust(n)
            for i in range(n):
                tt = t - t0 - .05 * ((xx - x) / cw + i) * .55; on = tt > .45; ch_ = s_[i] if on else ("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"[int(tt * 26 + i * 7) % 36] if tt > 0 else " ")
                px = xx + i * cw; rr(c, px, yy, cw - 4, ch, 5, h(0x3b2a40)); fl = 1 if on else .6
                if ch_ != " ": txt(c, ch_, px + (cw - 4) / 2, yy + 47, 42, col if on else PEACH, fl, anchor="c", font="Inter Display Black", shadow=False)
                c.set_source_rgba(0, 0, 0, .45); c.rectangle(px, yy + ch / 2 - 1, cw - 4, 2.5); c.fill()
            xx += n * cw + 22
def calendar(c, x, y, n, per, sz, f, col):
    for i in range(n):
        k = clamp(f * n - i); rr(c, x + (i % per) * sz, y + (i // per) * sz, sz - 5, sz - 5, 4, WH, .10)
        if k > 0: q = (sz - 5) * back(k); rr(c, x + (i % per) * sz + (sz - 5 - q) / 2, y + (i // per) * sz + (sz - 5 - q) / 2, q, q, 4, col)
