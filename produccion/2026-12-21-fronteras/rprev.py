"""hoja de los tramos reusables en apaisado: rprev.py salida.jpg prod[:k,k,...] ..."""
import sys, json, subprocess, os, cv2, numpy as np, shutil, reuse
T3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "3d"); out = sys.argv[1]; J = []; D = out + "_d"; shutil.rmtree(D, ignore_errors=True)
for a in sys.argv[2:]:
    prod, ks = (a.split(":") + [""])[:2]; S = reuse.segs(prod)
    for k in ([int(x) for x in ks.split(",")] if ks else range(len(S))):
        m, P = reuse.seg(prod, k, 6); L = max(.5, S[k][2]); J.append(dict(name=f"{m}{k}", dir=f"{D}/{m}{k}", model=m, params=P, W=640, H=360, frames=[round(L * .35 * 30), round(L * .9 * 30)]))
json.dump(J, open(out + ".json", "w")); subprocess.run(["node", "render_jobs.js", os.path.abspath(out + ".json")], cwd=T3, check=True); R = []
for j in J:
    for f in j["frames"]:
        q = f"{j['dir']}/f{f:05d}.jpg"; im = cv2.imread(q) if os.path.exists(q) else np.zeros((360, 640, 3), np.uint8); cv2.putText(im, j['name'], (6, 350), 0, .7, (0, 0, 255), 2); R.append(im)
while len(R) % 6: R.append(np.zeros_like(R[0]))
v = np.vstack([np.hstack(R[i:i + 6]) for i in range(0, len(R), 6)]); cv2.imwrite(out, cv2.resize(v, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
