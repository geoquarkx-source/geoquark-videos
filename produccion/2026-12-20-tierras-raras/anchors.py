# recalcula solo las posiciones de las etiquetas (anchors.json) después de un patch3d con cámara cambiada: render chico 108x192 y ×10
import sys, os, json, hashlib, subprocess, shutil; sys.path.insert(0,'../../tools')
import gq, gq3d
from script import SPOKEN; from params import build
M='tierrasraras'; tl,P,X=build(gq.tts(SPOKEN,'aud')); secs=tl.total+.1; N=round(secs*30)
src=open(gq3d.D3+f'/models/{M}.js').read()+open(gq3d.D3+'/models/_kit.js').read()
new=os.path.join(gq3d.CACHE,f'scene_{M}_'+hashlib.md5(json.dumps([M,secs,1080,1920,P,src]).encode()).hexdigest()[:12])
d=new+'_small'; os.makedirs(d,exist_ok=True); open(d+'/anchors.json','w').write('[]')
subprocess.run(['node','render_scene.js',M,str(secs),'108','192',d,json.dumps(P)],check=True,cwd=gq3d.D3,env={**os.environ,'RANGE':f'0,{N}'})
A=json.load(open(d+'/anchors.json')); old=json.load(open(new+'/anchors.json')); print(A[300], old[300], A[30], old[30], len(A), len(old))
json.dump([{k:[v[0]*10,v[1]*10,*v[2:]] for k,v in q.items()} for q in A],open(new+'/anchors.json','w')); shutil.rmtree(d)
