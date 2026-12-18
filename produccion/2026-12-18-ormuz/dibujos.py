"""Dibujos 2D del video de Ormuz (cairo, coordenadas 1920x1080). Parte del kit de Marte, con paleta náutica y barcos, banderas, mapas."""
import math, numpy as np, cairocffi as cairo
import gq, longform2 as l2
from gq import ease, eout, prog, clamp, glow
from longform2 import txt, tw_, wrap, back
PI2 = 2 * math.pi; W, H = 1920, 1080
h = lambda x: ((x >> 16 & 255) / 255, (x >> 8 & 255) / 255, (x & 255) / 255)
INK, TEAL, ORG, YEL, RED, CREAM, SEA, ICE, WH, GREEN, STEEL, BLUE, SAND, DARK = map(h, (0x0b1f26, 0x2fe0c0, 0xff7a2a, 0xffd23f, 0xff5a4a, 0xf6ecd4, 0x1d7c86, 0x9fe8ff, 0xffffff, 0x5fc08a, 0xaebcc2, 0x3f8fd6, 0xe3b878, 0x123a42))
DIM = h(0xb7d0cf)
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

def tanker(c, x, y, s, col=DARK, a=1.0, t=0.0, off=False, flip=False, fun=ORG):
    """petrolero de perfil; (x, y) = centro en la línea de flotación; s = largo en px"""
    c.save(); c.translate(x, y + 2 * math.sin(t * 1.6 + x)); c.scale((-1 if flip else 1) * s / 300, s / 300)
    if off:
        c.new_path(); [(c.move_to if i == 0 else c.line_to)(*q) for i, q in enumerate([(-146, -30), (150, -30), (136, 14), (-138, 14)])]; c.close_path(); c.set_dash([8, 8]); c.set_source_rgba(*TEAL, a); c.set_line_width(4); c.stroke(); c.rectangle(-132, -78, 44, 46); c.stroke(); c.set_dash([])
    else:
        poly(c, [(-146, -8), (143, -8), (136, 14), (-138, 14)], RED, a); poly(c, [(-146, -30), (150, -32), (143, -6), (-146, -6)], col, a, INK, 3); rr(c, -134, -74, 46, 46, 3, CREAM, a, INK, 3); rr(c, -140, -86, 58, 15, 3, CREAM, a, INK, 3); rr(c, -82, -62, 16, 32, 2, fun, a, INK, 3)
        for i in range(3):
            for j in range(2): c.rectangle(-128 + i * 13, -66 + j * 14, 8, 7); c.set_source_rgba(*INK, a); c.fill()
        for i in range(5): rr(c, -48 + i * 34, -40, 20, 10, 3, ORG, a)
        line(c, [(-52, -44), (126, -44)], CREAM, 4, a); line(c, [(34, -32), (34, -62), (60, -54)], YEL, 5, a)
    c.restore()
def container(c, x, y, w, hh, col, a=1):
    rr(c, x, y, w, hh, 4, col, a, INK, 3)
    for i in range(1, int(w // 16)): line(c, [(x + i * 16, y + 7), (x + i * 16, y + hh - 7)], INK, 2, .25 * a)
def flag(c, x, y, s, n):
    """bandera de señales marítimas (dibujo genérico, patrón según n)"""
    c.save(); c.rectangle(x, y, s * 1.2, s); c.clip(); w = s * 1.2; A, B_ = [(RED, CREAM), (BLUE, CREAM), (YEL, INK), (ORG, CREAM), (TEAL, INK), (YEL, BLUE)][n % 6]; c.set_source_rgb(*B_); c.paint(); k = n % 5
    if k == 0: c.rectangle(x, y, w / 2, s); c.set_source_rgb(*A); c.fill()
    elif k == 1: poly(c, [(x, y), (x + w, y), (x, y + s)], A)
    elif k == 2: [(c.rectangle(x + (i % 2) * w / 2, y + (i // 2) * s / 2, w / 2, s / 2), c.set_source_rgb(*A), c.fill()) for i in (0, 3)]
    elif k == 3: c.rectangle(x + w * .25, y + s * .25, w * .5, s * .5); c.set_source_rgb(*A); c.fill()
    else: [(c.rectangle(x, y + i * s / 5, w, s / 5), c.set_source_rgb(*A), c.fill()) for i in (0, 2, 4)]
    c.restore(); rr(c, x, y, s * 1.2, s, 2, INK, 0, INK, 4)
def rings(c, P, X, col, a=1, edge=None, w=2):
    for R in P:
        c.new_path(); [(c.move_to if i == 0 else c.line_to)(*X(*q)) for i, q in enumerate(R)]; c.close_path(); c.set_source_rgba(*col, a)
        if edge: c.fill_preserve(); c.set_source_rgba(*edge, a); c.set_line_width(w); c.stroke()
        else: c.fill()
