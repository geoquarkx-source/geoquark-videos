# re-render parcial: python3 patch3d.py <carpeta_cache_vieja> "a,b" "c,d" ... (tiempos con S, D, X)
import sys, os, json, hashlib, shutil, subprocess; sys.path.insert(0,'../../tools')
import gq, gq3d
from script import SPOKEN; from params import build
old,*rg=sys.argv[1:]; tl,P,X=build(gq.tts(SPOKEN,'aud')); S=tl.starts; secs=tl.total+.1; globals().update(X)
src=open(gq3d.D3+'/models/guantanamo2.js').read()+open(gq3d.D3+'/models/_kit.js').read()
new=os.path.join(gq3d.CACHE,'scene_guantanamo2_'+hashlib.md5(json.dumps(['guantanamo2',secs,1080,1920,P,src]).encode()).hexdigest()[:12])
if new!=old and not os.path.exists(new): shutil.copytree(old,new)
for r in rg:
    a,b=eval(r); subprocess.run(['node','render_scene.js','guantanamo2',str(secs),'1080','1920',new,json.dumps(P)],check=True,cwd=gq3d.D3,env={**os.environ,'RANGE':f'{int(a*30)-1},{int(b*30)+2}'})
