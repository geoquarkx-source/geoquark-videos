"""Hoja de prueba de un modelo 3D: python3 preview3d.py modelo salida.jpg 'params-json' t1 t2 t3 ... [--size 960x540]"""
import sys, os, json, subprocess, tempfile, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); D3 = os.path.join(HERE, "3d")
args = sys.argv[1:]; size = "960x540"
if "--size" in args: i = args.index("--size"); size = args[i + 1]; del args[i:i + 2]
model, out, pj = args[0], args[1], json.loads(args[2]); ts = [float(x) for x in args[3:]] or [0]
w, h = map(int, size.split("x")); ims = []
for t in ts:
    f = tempfile.mktemp(suffix=".rgba"); q = dict(pj, toff=t)
    subprocess.run(["node", os.path.join(D3, "render3d.js"), model, str(1 / 30), size, f, json.dumps(q)], check=True, cwd=D3, stdout=subprocess.DEVNULL)
    a = np.fromfile(f, np.uint8).reshape(h, w, 4); os.remove(f)
    bg = np.full((h, w, 3), 40, np.float32); al = a[..., 3:4] / 255.0
    im = (a[..., 2::-1] * al + bg * (1 - al)).astype(np.uint8); cv2.putText(im, f"t={t}", (10, 30), 0, 0.9, (0, 255, 255), 2); ims.append(im)
while len(ims) % 2: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + 2]) for i in range(0, len(ims), 2)]))
