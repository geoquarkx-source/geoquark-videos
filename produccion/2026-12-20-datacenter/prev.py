"""hoja de prueba 3D: prev.py salida.jpg 'modelo:shot:{json}:t1,t2,t3' ..."""
import sys, json, subprocess, os, cv2, numpy as np, shutil
T3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "3d"); out = sys.argv[1]; J = []; D = out + "_d"; shutil.rmtree(D, ignore_errors=True)
for n, a in enumerate(sys.argv[2:]):
    m, rest = a.split(":", 1); s, rest = rest.split(":", 1); pj, ts = rest.rsplit(":", 1); p = json.loads(pj or "{}"); p["shot"] = s
    J.append(dict(name=s, dir=f"{D}/{n}", model=m, params=p, W=640, H=360, frames=[round(float(x) * 30) for x in ts.split(",")]))
json.dump(J, open(out + ".json", "w")); subprocess.run(["node", "render_jobs.js", os.path.abspath(out + ".json")], cwd=T3, check=True); R = []
for j in J:
    for f in j["frames"]:
        q = f"{j['dir']}/f{f:05d}.jpg"; im = cv2.imread(q) if os.path.exists(q) else np.zeros((360, 640, 3), np.uint8); cv2.putText(im, f"{j['name']} {f/30:.1f}", (6, 350), 0, .6, (0, 0, 255), 2); R.append(im)
while len(R) % 4: R.append(np.zeros_like(R[0]))
v = np.vstack([np.hstack(R[i:i + 4]) for i in range(0, len(R), 4)]); cv2.imwrite(out, cv2.resize(v, None, fx=.75, fy=.75, interpolation=cv2.INTER_AREA))
