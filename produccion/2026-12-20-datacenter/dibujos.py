"""Dibujos 2D del video Centros de datos (cairo, 1920x1080): kit común + mapas reales con nivel del mar calculado, relojes, personas."""
import math, numpy as np, cairocffi as cairo
import gq, longform2 as l2
from gq import ease, eout, prog, clamp, glow
from longform2 import txt, tw_, wrap, back
PI2 = 2 * math.pi; W, H = 1920, 1080
h = lambda x: ((x >> 16 & 255) / 255, (x >> 8 & 255) / 255, (x & 255) / 255)
INK, TEAL, ORG, YEL, RED, CREAM, SEA, ICE, WH, GREEN, STEEL, BLUE, SAND, DARK = map(h, (0x171b22, 0x12b886, 0xff5a1f, 0xffc21a, 0xe8443a, 0xf6f0e2, 0x1c6fb8, 0xbfe3f2, 0xffffff, 0x12b886, 0xaab4c0, 0x2ea8e6, 0xe9dfc8, 0x2a2f38))
PINK = h(0xff8fa3); SKY = BLUE; VIO = h(0x7a6cf0); REDD = RED; GRD = h(0x0a7d5c); MINT = h(0xbfe8d4); GRA = DARK
DIM = h(0x6a7480)
lum = lambda c: .3 * c[0] + .59 * c[1] + .11 * c[2]
fgof = lambda c: INK if lum(c) > .52 else WH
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
def limb(c, x, y, a1, l1, a2, l2_, w, col):
    x1, y1 = x + l1 * math.sin(a1), y + l1 * math.cos(a1); x2, y2 = x1 + l2_ * math.sin(a1 + a2), y1 + l2_ * math.cos(a1 + a2); line(c, [(x, y), (x1, y1), (x2, y2)], INK, w + 7); line(c, [(x, y), (x1, y1), (x2, y2)], col, w); return x2, y2
def person(c, x, y, s, shirt=BLUE, skin=h(0xd9a07a), hair=h(0x3a2a22), t=0.0, hat=None, ojotas=False, al=-.25, ar=.25, al2=0, ar2=0, pants=h(0x2e3350), face="ok"):
    """parado con los pies en (x, y); s = alto aprox. en px; hat='lana'|None"""
    c.save(); c.translate(x, y); c.scale(s / 300, s / 300); b = 2 * math.sin(t * 2.2)
    for q in (-1, 1):
        line(c, [(q * 20, -105), (q * 24, -12)], INK, 41); line(c, [(q * 20, -105), (q * 24, -12)], pants if not ojotas else skin, 33)
        if ojotas: line(c, [(q * 18, -118), (q * 22, -62)], pants, 37); rr(c, q * 24 - 24 + q * 5, -8, 48, 12, 6, TEAL, 1, INK, 4); line(c, [(q * 24 - 14, -6), (q * 24 + q * 5, -18), (q * 24 + 14, -6)], RED, 6)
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
def bubble(c, x, y, s_, k, col, right=False, size=40, maxw=640, fg=INK):
    if k <= 0: return
    L = wrap(c, s_, size, maxw, l2.FB); w_ = max(tw_(c, q, size, l2.FB) for q in L) + 56; hh = len(L) * size * 1.3 + 34; x0 = x - w_ if right else x
    c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y); rr(c, x0, y, w_, hh, 28, col); poly(c, [(x - 40, y + hh - 26), (x + 16, y + hh + 10), (x - 14, y + hh - 50)] if right else [(x + 40, y + hh - 26), (x - 16, y + hh + 10), (x + 14, y + hh - 50)], col)
    for i, q in enumerate(L): txt(c, q, x0 + 28, y + 17 + size * (1 + i * 1.3), size, fg, 1, font=l2.FB, shadow=False)
    c.restore()
def paper(c, x, y, w, hh, k=1.0, rot=0.0):
    k = max(1e-3, k)
    c.translate(x + w / 2, y + hh / 2); c.rotate(rot); c.scale(k, k); c.translate(-w / 2, -hh / 2); rr(c, 14, 18, w, hh, 14, (0, 0, 0), .35); rr(c, 0, 0, w, hh, 14, CREAM)

def rings(c, P, X, col, a=1, edge=None, w=2):
    for R in P:
        c.new_path(); [(c.move_to if i == 0 else c.line_to)(*X(*q)) for i, q in enumerate(R)]; c.close_path(); c.set_source_rgba(*col, a)
        if edge: c.fill_preserve(); c.set_source_rgba(*edge, a); c.set_line_width(w); c.stroke()
        else: c.fill()

import os, cv2
_T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "3d", "tex"); _E = None; _MP = {}
CT = [0, 666, 1313, 1952, 2585, 3211, 3830, 4443, 5052, 5657, 6254, 6840, 7408, 7951, 8470, 8964, 9435, 9886, 10319]
def mapimg(amp):
    """mapa equirectangular 2880x1440 (superficie de cairo) con el mar que resulta de una amplitud amp (m); 0 = hoy"""
    global _E
    if amp in _MP: return _MP[amp]
    if _E is None:
        e = cv2.imread(os.path.join(_T, "tierra_altura.png")).astype(np.float32); e = (e[..., 2] * 256 + e[..., 1]) / 2 - 12000; e = cv2.resize(e, (2880, 1440), interpolation=cv2.INTER_CUBIC); d = cv2.resize(cv2.imread(os.path.join(_T, "tierra_dia.jpg")), (2880, 1440), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; _E = (e, d)
    e, d = _E; H_, W_ = e.shape; lat = np.deg2rad(90 - (np.arange(H_) + .5) * 180 / H_)[:, None]; C = np.interp(amp / 1000, range(len(CT)), CT); hh = C - amp * np.cos(lat) ** 2 - e
    gx = cv2.Sobel(e, cv2.CV_32F, 1, 0, ksize=3) / 8; gy = cv2.Sobel(e, cv2.CV_32F, 0, 1, ksize=3) / 8; sh = np.clip(1 + (gx + gy) * .0016, .6, 1.45)[..., None]
    land = np.clip(np.power(d, .8) * 1.8, 0, 1) * (.5 + .5 * sh); q = np.clip(-e / 6500, 0, 1)[..., None]; bed = (np.array([.50, .74, .90]) * (1 - q) + np.array([.28, .36, .56]) * q) * sh; dry = np.where(e[..., None] < 0, bed, land)
    z = np.clip(hh / 4500, 0, 1)[..., None]; wat = np.array([.86, .62, .20]) * (1 - z) + np.array([.42, .16, .05]) * z; m = np.clip((hh + 25) / 50, 0, 1)[..., None]; im = np.clip(dry * (1 - m) + wat * m, 0, 1)
    a = np.zeros((H_, W_, 4), np.uint8); a[..., :3] = im * 255; a[..., 3] = 255; a = np.ascontiguousarray(a); _MP[amp] = (cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, W_, H_), a); return _MP[amp]
def mapa(c, amp, lo, la, z, a=1, box=(0, 0, W, H), clip=None):
    """dibuja el mapa centrado en (lo, la) con z px por grado; devuelve X(lon, lat)"""
    sf = mapimg(amp)[0]; cx, cy = box[0] + box[2] / 2, box[1] + box[3] / 2; s = z / 8; c.save(); c.rectangle(*box); c.clip()
    if clip: clip()
    for o in (-360, 0, 360):
        x0 = cx + (o - 180 - lo) * z
        if x0 > box[0] + box[2] or x0 + 360 * z < box[0]: continue
        c.save(); c.translate(x0, cy - (90 - la) * z); c.scale(s, s); p = cairo.SurfacePattern(sf); p.set_filter(cairo.FILTER_BILINEAR); c.set_source(p); c.rectangle(0, 0, 2880, 1440); c.clip(); c.paint_with_alpha(a); c.restore()
    c.restore(); return lambda lo_, la_: (cx + (lo_ - lo) * z, cy - (la_ - la) * z)
def reloj(c, x, y, R, hs, k=1.0, face=CREAM, rim=RED, t12=12, sec=None, hand=INK):
    """reloj con hs horas (float)"""
    if k <= .01: return
    c.save(); c.translate(x, y); c.scale(k, k); disc(c, 8, 12, R * 1.1, (0, 0, 0), .25); disc(c, 0, 0, R * 1.1, rim); disc(c, 0, 0, R, face)
    for i in range(t12): g = i * PI2 / t12; b = i % max(1, t12 // 4) == 0; line(c, [(R * (.80 if b else .87) * math.sin(g), -R * (.80 if b else .87) * math.cos(g)), (R * .94 * math.sin(g), -R * .94 * math.cos(g))], INK, R * (.05 if b else .025))
    g = hs / t12 * PI2; line(c, [(0, 0), (R * .5 * math.sin(g), -R * .5 * math.cos(g))], hand, R * .08); g = hs * PI2; line(c, [(0, 0), (R * .76 * math.sin(g), -R * .76 * math.cos(g))], rim, R * .05)
    if sec is not None: g = sec * PI2; line(c, [(0, 0), (R * .84 * math.sin(g), -R * .84 * math.cos(g))], ORG, R * .02)
    disc(c, 0, 0, R * .07, INK); c.restore()
def sol(c, x, y, R, t=0, a=1, col=YEL):
    glow(c, x, y, 0, R * 2.6, ORG, .6 * a); c.save(); c.translate(x, y); c.rotate(t * .25)
    for i in range(12): c.save(); c.rotate(i * PI2 / 12); poly(c, [(-R * .13, -R * 1.18), (R * .13, -R * 1.18), (0, -R * 1.55)], ORG, a); c.restore()
    c.restore(); disc(c, x, y, R, col, a)
def tierra(c, x, y, R, rot=0.0, a=1.0, dark=0.0):
    """globito 2D con el mapa real (proyección plana dentro de un círculo)"""
    c.save(); c.new_path(); c.arc(x, y, R, 0, PI2); c.clip(); mapa(c, 0, rot, 0, R / 78, a, (x - R, y - R, 2 * R, 2 * R)); g = cairo.RadialGradient(x - R * .35, y - R * .35, R * .2, x, y, R * 1.05); g.add_color_stop_rgba(0, 1, 1, 1, .18 * a); g.add_color_stop_rgba(.6, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, .1, .6 * a); c.set_source(g); c.paint(); c.restore(); c.new_path(); c.arc(x, y, R, 0, PI2); c.set_source_rgba(*SKY, .8 * a); c.set_line_width(4); c.stroke()
