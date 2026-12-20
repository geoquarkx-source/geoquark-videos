# render 3D en paralelo: python3 par3d.py [procesos]  (parte la escena en bloques, carpetas separadas, y las une en la caché)
import sys, os, json, hashlib, shutil, subprocess, time; sys.path.insert(0,'../../tools')
import gq, gq3d
from script import SPOKEN; from params import build
from concurrent.futures import ThreadPoolExecutor
np_=int(sys.argv[1]) if len(sys.argv)>1 else 2
tl,P,X=build(gq.tts(SPOKEN,'aud')); secs=tl.total+.1; N=round(secs*30); M='tierrasraras'
src=open(gq3d.D3+f'/models/{M}.js').read()+open(gq3d.D3+'/models/_kit.js').read()
dst=os.path.join(gq3d.CACHE,f'scene_{M}_'+hashlib.md5(json.dumps([M,secs,1080,1920,P,src]).encode()).hexdigest()[:12])
B=120; jobs=[(a,min(N,a+B)) for a in range(0,N,B)]
def run(j):
    d=f'{dst}_p{j[0]}'
    if os.path.exists(d+'/ok'): return
    os.makedirs(d,exist_ok=True); open(d+'/anchors.json','w').write('[]')
    subprocess.run(['node','render_scene.js',M,str(secs),'1080','1920',d,json.dumps(P)],check=True,cwd=gq3d.D3,env={**os.environ,'RANGE':f'{j[0]},{j[1]}'}); open(d+'/ok','w').write('1')
t0=time.time()
with ThreadPoolExecutor(np_) as ex: list(ex.map(run,jobs))
os.makedirs(dst,exist_ok=True); A=[None]*N
for a,b in jobs:
    q=json.load(open(f'{dst}_p{a}/anchors.json'))
    for i in range(a,b): A[i]=q[i]; shutil.move(f'{dst}_p{a}/f{i:05d}.jpg',f'{dst}/f{i:05d}.jpg')
    shutil.rmtree(f'{dst}_p{a}')
json.dump(A,open(dst+'/anchors.json','w')); print('ok',N,round(time.time()-t0))
