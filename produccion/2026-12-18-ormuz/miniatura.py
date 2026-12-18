import os, sys; os.environ["DRY"] = "1"
import make as m, cv2, numpy as np
from dibujos import *
a = cv2.imread("/tmp/gqth/f00060.jpg"); a = cv2.convertScaleAbs(a, alpha=1.15, beta=6); arr = cv2.cvtColor(a, cv2.COLOR_BGR2BGRA); sf, c = m.V.ctx_of(arr)
g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, .03, .10, .13, .75); g.add_color_stop_rgba(.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, .03, .10, .13, .85); c.set_source(g); c.paint()
txt(c, "ESTÁ CERRADO", W / 2, 250, 205, CREAM, 1, anchor="c", font="Fira Sans Black")
c.save(); c.translate(W / 2, 925); c.rotate(-.03); w_ = tw_(c, "¿Y EL PETRÓLEO PASA?", 140, "Fira Sans Black") + 90; rr(c, -w_ / 2, -135, w_, 190, 24, YEL, 1, INK, 10); txt(c, "¿Y EL PETRÓLEO PASA?", 0, 12, 140, INK, 1, anchor="c", font="Fira Sans Black", shadow=False); c.restore()
sf.flush(); cv2.imwrite("miniatura.jpg", cv2.resize(arr[..., :3], (1280, 720)), [cv2.IMWRITE_JPEG_QUALITY, 92])
