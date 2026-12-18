import sys, json, subprocess, glob, cv2, numpy as np, os
sys.path.insert(0,'../../tools'); import gq
from script import SPOKEN; from params import build
tl,P,X=build(gq.tts(SPOKEN,'aud')); S,D=tl.starts,tl.durs; w=lambda i,f:S[i]+D[i]*f; globals().update(X)
ts=[eval(a) for a in sys.argv[1:]]; o='/tmp/prev/a.jpg'; os.makedirs('/tmp/prev',exist_ok=True); [os.remove(f) for f in glob.glob('/tmp/prev/*')]
subprocess.run(['node','../../tools/3d/preview_scene.js','vacamarina','432','768',o,json.dumps(P)]+[str(t) for t in ts],check=True,cwd=os.path.abspath('.'))
ims=[cv2.resize(cv2.imread(f'/tmp/prev/a_{i}.jpg'),(360,640)) for i in range(len(ts))]
while len(ims)%6: ims.append(np.zeros_like(ims[0]))
cv2.imwrite('/tmp/prev/sheet.jpg',np.vstack([np.hstack(ims[i:i+6]) for i in range(0,len(ims),6)]))
print([round(s,2) for s in S],tl.total,[round(t,2) for t in ts])
