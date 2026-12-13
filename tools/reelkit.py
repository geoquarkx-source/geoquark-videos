"""Piezas comunes para reels 9:16 de GeoQuark (encima de gq.py)."""
import os, sys, math, re
import numpy as np, cairocffi as cairo, cv2
import gq
from gq import ease, eout, prog, text, WHITE

W, H = 1080, 1920


def auto_caps(display, maxc=26, nums=None):
    """display: una línea de subtítulo por frase. Corta en trozos de ~maxc caracteres.
    nums: {"1.670": "mil seiscientos setenta"} para que los números se cronometren como se dicen."""
    nums = nums or {}
    out = []
    for line in display:
        words = line.split(); chunks = []; cur = []
        for w in words:
            if cur and len(" ".join(cur + [w])) > maxc:
                chunks.append(" ".join(cur)); cur = []
            cur.append(w)
            if w[-1] in ".?!:" and len(" ".join(cur)) > 10:
                chunks.append(" ".join(cur)); cur = []
        if cur: chunks.append(" ".join(cur))
        row = []
        for c in chunks:
            sp = c
            for k, v in nums.items(): sp = sp.replace(k, v)
            row.append((c, sp if sp != c else None))
        out.append(row)
    return out


def headline(ctx, s_, a, b, t, col=WHITE, size=88, y=290, sub=None, subcol=(0.8, 0.85, 1)):
    k = eout(prog(t, a, a + 0.35)) * (1 - ease(prog(t, b - 0.25, b)))
    if k <= 0: return
    sc = 0.85 + 0.15 * eout(prog(t, a, a + 0.3))
    ctx.save(); ctx.translate(W / 2, y); ctx.scale(sc, sc); ctx.translate(-W / 2, -y)
    text(ctx, s_, W / 2, y + (1 - k) * 30, size, (*col, k))
    ctx.restore()
    if sub: text(ctx, sub, W / 2, y + size * 0.72, 38, (*subcol, 0.92 * k), font=gq.FONT2)


def bands(ctx, top=520, bot=1480):
    g = cairo.LinearGradient(0, 0, 0, top); g.add_color_stop_rgba(0, 0.01, 0.02, 0.05, 0.85); g.add_color_stop_rgba(0.75, 0.01, 0.02, 0.05, 0.5); g.add_color_stop_rgba(1, 0.01, 0.02, 0.05, 0)
    ctx.set_source(g); ctx.rectangle(0, 0, W, top); ctx.fill()
    g = cairo.LinearGradient(0, bot, 0, H); g.add_color_stop_rgba(0, 0.01, 0.02, 0.05, 0); g.add_color_stop_rgba(0.35, 0.01, 0.02, 0.05, 0.7); g.add_color_stop_rgba(1, 0.01, 0.02, 0.05, 0.85)
    ctx.set_source(g); ctx.rectangle(0, bot, W, H - bot); ctx.fill()


def fade(ctx, t, total):
    fo = min(prog(t, 0, 0.25), 1 - prog(t, total - 0.5, total))
    if fo < 1:
        ctx.identity_matrix(); ctx.set_source_rgba(0, 0, 0, 1 - fo); ctx.paint()


def counter(ctx, val, x, y, size, col, suffix="", alpha=1.0):
    text(ctx, gq.fmt(val) + suffix, x, y, size, (*col, alpha))


def panel(ctx, x, y, w, h, col, k, r=30):
    gq.rrect(ctx, x, y, w, h, r); ctx.set_source_rgba(1, 1, 1, 0.07 * k); ctx.fill_preserve()
    ctx.set_source_rgba(*col, 0.7 * k); ctx.set_line_width(4); ctx.stroke()


def run(frame, tl, out, name, title, sfx, style, seed, music_level=0.55, stills=None):
    S = tl.starts; TOTAL = tl.total
    mode = sys.argv[1]
    bounds = [0] + S[1:] + [TOTAL]
    if mode == "stills":
        ts = [float(x) for x in sys.argv[2:]] or (stills or [S[i] + min(3, tl.durs[i] * 0.6) for i in range(len(S))])
        ims = [cv2.resize(gq._apply_fx(frame(tt), tt)[..., :3], (360, 640)) for tt in ts]
        while len(ims) % 4: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(os.path.join(out, "sheet.jpg"), np.vstack([np.hstack(ims[i:i + 4]) for i in range(0, len(ims), 4)]))
        print([round(x, 2) for x in S], round(TOTAL, 2))
    elif mode == "render":
        only = set(int(x) for x in sys.argv[2].split(",")) if len(sys.argv) > 2 else None
        gq.render(frame, W, H, TOTAL, bounds, out, name, only=only, crf=22)
    elif mode == "final":
        files = [os.path.join(out, "scenes", f"s{i:02d}.mp4") for i in range(len(bounds) - 1)]
        gq.mix_audio(tl, os.path.join(out, "aud"), os.path.join(out, "mix.wav"), style=style, music_level=music_level, sfx=sfx, seed=seed)
        dst = os.path.join(out, f"GeoQuark - {title}.mp4")
        gq.assemble(files, os.path.join(out, "mix.wav"), dst)
        gq.fit_size(dst, 90)
        print("done", TOTAL)
