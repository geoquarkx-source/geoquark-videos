import sys, json, subprocess, glob, cv2, numpy as np, os
sys.path.insert(0,'../../tools'); import gq
from script import SPOKEN; from params import build
tl,P,X=build(gq.tts(SPOKEN,'aud')); S,D=tl.starts,tl.durs
ts=[eval(a) for a in sys.argv[1:]]; o='/tmp/prev/a.jpg'; os.makedirs('/tmp/prev',exist_ok=True); [os.remove(f) for f in glob.glob('/tmp/prev/*')]
subprocess.run(['node','../../tools/3d/preview_scene.js','tokamak','540','960',o,json.dumps(P)]+[str(t) for t in ts],check=True,cwd=os.path.abspath('.'))
cv2.imwrite('/tmp/prev/sheet.jpg',np.hstack([cv2.resize(cv2.imread(f'/tmp/prev/a_{i}.jpg'),(405,720)) for i in range(len(ts))]))
print([round(s,2) for s in S],tl.total,[round(t,2) for t in ts])
