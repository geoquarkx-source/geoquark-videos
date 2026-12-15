# re-render parcial: node render_scene con RANGE sobre una copia de la caché
import sys, os, json, hashlib, shutil, subprocess; sys.path.insert(0,'../../tools')
import gq, gq3d
from script import SPOKEN; from params import build
old,a,b=sys.argv[1:]; tl,P,X=build(gq.tts(SPOKEN,'aud')); S=tl.starts; secs=tl.total+.1
src=open(gq3d.D3+'/models/tokamak.js').read()+open(gq3d.D3+'/models/_kit.js').read()
new=os.path.join(gq3d.CACHE,'scene_tokamak_'+hashlib.md5(json.dumps(['tokamak',secs,1080,1920,P,src]).encode()).hexdigest()[:12])
if new!=old: shutil.copytree(old,new)
subprocess.run(['node','render_scene.js','tokamak',str(secs),'1080','1920',new,json.dumps(P)],check=True,cwd=gq3d.D3,env={**os.environ,'RANGE':f'{int(eval(a)*30)},{int(eval(b)*30)}'})
