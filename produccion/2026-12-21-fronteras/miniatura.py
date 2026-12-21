"""miniatura: Hito sorprendido sobre el mapa con pines + título. python3 miniatura.py"""
import os, json, subprocess, sys; os.environ["DRY"] = "1"
import make as m, cv2, numpy as np, cairocffi as cairo
from dibujos import *
X, Z = -60 + 66, -(-15 + 10) * 1.04
p = dict(shot="mapa", off=0, pins=m.pins_upto(0), hito=[[0, -60, -15]], wow=0.1, cam=[[0, X - 0.2, 2.3, Z + 3.9, X - 1.5, 1.0, Z - 1]])
j = os.path.join(m.HERE, "jobs.json.mini"); d = "/tmp/gqmini_fr"; subprocess.run(["rm", "-rf", d]); json.dump([dict(name="mini", dir=d, model="fr", params=p, W=1280, H=720, frames=[30])], open(j, "w")); m.V.render3d(j)
a = cv2.imread(d + "/f00030.jpg"); arr = cv2.cvtColor(cv2.convertScaleAbs(a, alpha=1.08, beta=4), cv2.COLOR_BGR2BGRA); sf, c = m.V.ctx_of(arr); F = "Bitter Atlas"
def P(s, x, y, z, col, fg, rot=-.03): c.save(); c.translate(x, y); c.rotate(rot); w = tw_(c, s, z, F) + z * .5; rr(c, 10, -z * .86 + 14, w, z * 1.18, 14, INK, .4); rr(c, 0, -z * .86, w, z * 1.18, 14, col, 1, INK, 6); txt(c, s, z * .25, z * .08, z, fg, 1, font=F, shadow=False); c.restore()
P("12 FRONTERAS", 50, 250, 150, CREAM, INK); P("ABSURDAS", 70, 480, 190, RED, WH, .02); P("de América Latina", 60, 700, 90, YEL, INK)
sf.flush(); cv2.imwrite("miniatura.jpg", arr[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
