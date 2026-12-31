import sys, json, subprocess, glob, cv2, numpy as np, os
sys.path.insert(0,'../../tools'); import gq
from script import SPOKEN; from params import build
tl,P,X=build(gq.tts(SPOKEN,'aud')); S,D=tl.starts,tl.durs; w=lambda i,f:S[i]+D[i]*f; globals().update(X); TOTAL=tl.total
ts=[eval(a) for a in sys.argv[1:]]; o='/tmp/claude-0/prev/a.jpg'; os.makedirs('/tmp/claude-0/prev',exist_ok=True); [os.remove(f) for f in glob.glob('/tmp/claude-0/prev/*')]
subprocess.run(['node','../../tools/3d/preview_scene.js','submarinos','432','768',o,json.dumps(P)]+[str(t) for t in ts],check=True,cwd=os.path.abspath('.'))
ims=[cv2.resize(cv2.imread(f'/tmp/claude-0/prev/a_{i}.jpg'),(360,640)) for i in range(len(ts))]
for m in ims:
    cv2.rectangle(m,(13,68),(347,176),(0,0,255),1); cv2.line(m,(0,473),(360,473),(0,0,255),1)
while len(ims)%6: ims.append(np.zeros_like(ims[0]))
cv2.imwrite('/tmp/claude-0/prev/sheet.jpg',np.vstack([np.hstack(ims[i:i+6]) for i in range(0,len(ims),6)]))
print([round(s,2) for s in S],tl.total,[round(t,2) for t in ts])
