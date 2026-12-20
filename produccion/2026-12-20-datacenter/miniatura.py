"""miniatura: la Pregunta asustada en el pasillo caliente + título. python3 miniatura.py"""
import os, json, subprocess, sys; os.environ["DRY"] = "1"
import make as m, cv2, numpy as np, cairocffi as cairo
from dibujos import *
p = dict(shot="pasillo", ruido=0, para=0, off=0, cam=[[0, [-1.15, 1.25, 7.0], [-1.1, 1.15, 0], 48], [9, [-1.15, 1.25, 7.0], [-1.1, 1.15, 0], 48]])
j = os.path.join(m.HERE, "jobs.json.mini"); d = "/tmp/gqmini_dc"; subprocess.run(["rm", "-rf", d]); json.dump([dict(name="mini", dir=d, model="dc_edif", params=p, W=1280, H=720, frames=[40])], open(j, "w")); m.V.render3d(j)
a = cv2.imread(d + "/f00040.jpg"); arr = cv2.cvtColor(cv2.convertScaleAbs(a, alpha=1.1, beta=6), cv2.COLOR_BGR2BGRA); sf, c = m.V.ctx_of(arr); F = "Space Grotesk"
g = cairo.LinearGradient(0, 0, 1250, 0); g.add_color_stop_rgba(0, .05, .08, .10, .88); g.add_color_stop_rgba(1, .05, .08, .10, 0); c.set_source(g); c.paint()
def P(s, x, y, z, col, fg, rot=-.03): c.save(); c.translate(x, y); c.rotate(rot); w = tw_(c, s, z, F) + z * .5; rr(c, 10, -z * .86 + 14, w, z * 1.18, 28, (0, 0, 0), .4); rr(c, 0, -z * .86, w, z * 1.18, 28, col); txt(c, s, z * .25, z * .08, z, fg, 1, font=F, shadow=False); c.restore()
P("ADENTRO", 60, 330, 190, WH, INK); P("DE LA IA", 60, 590, 220, YEL, INK); P("¿quién paga la luz?", 70, 850, 96, ORG, INK)
sf.flush(); cv2.imwrite("miniatura.jpg", arr[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
