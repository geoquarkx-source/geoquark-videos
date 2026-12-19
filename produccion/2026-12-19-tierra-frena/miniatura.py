"""miniatura: globo real sin giro con el mar corrido + título. python3 miniatura.py"""
import os, json, subprocess; os.environ["DRY"] = "1"
import make as m, cv2, numpy as np
from dibujos import *
p = dict(spin=0, lon=-62, amp=12500, cloud=0, amb=.22, sun=[.75, .35, .6], cam=[[0, [-4.6, 1.5, 24], [-5.4, 0, 0], 44], [9, [-4.6, 1.5, 24], [-5.4, 0, 0], 44]], off=0)
j = os.path.join(m.HERE, "jobs.json.mini"); d = "/tmp/gqmini"; subprocess.run(["rm", "-rf", d]); json.dump([dict(name="mini", dir=d, model="gir_globo", params=p, W=1280, H=720, frames=[30])], open(j, "w")); m.V.render3d(j)
a = cv2.imread(d + "/f00030.jpg"); arr = cv2.cvtColor(cv2.convertScaleAbs(a, alpha=1.12, beta=4), cv2.COLOR_BGR2BGRA); sf, c = m.V.ctx_of(arr); F = "Anton"
g = cairo.LinearGradient(0, 0, 1100, 0); g.add_color_stop_rgba(0, .04, .06, .2, .9); g.add_color_stop_rgba(1, .04, .06, .2, 0); c.set_source(g); c.paint()
T = lambda s, x, y, z, col: (c.select_font_face(F), c.set_font_size(z), c.move_to(x, y), c.text_path(s), c.set_source_rgb(*INK), c.set_line_width(z * .12), c.set_line_join(cairo.LINE_JOIN_ROUND), c.stroke(), txt(c, s, x, y, z, col, 1, font=F, shadow=False))
T("¿Y SI SE", 70, 270, 200, WH); T("FRENA?", 70, 610, 300, YEL)
c.save(); c.translate(440, 860); c.rotate(-.04); rr(c, -370, -110, 740, 190, 30, RED, 1, INK, 12); txt(c, "0 km/h", 0, 50, 148, WH, 1, anchor="c", font=F, shadow=False); c.restore()
sf.flush(); cv2.imwrite("miniatura.jpg", arr[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
