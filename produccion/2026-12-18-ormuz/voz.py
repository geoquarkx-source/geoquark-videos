import sys, os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H,"..","..","tools")); sys.path.insert(0,H)
os.environ['GQ_LANG'] = 'es-419'
import gq, guion
d=gq.tts([guion.parse(g[2])[0] for g in guion.G], os.path.join(H,"aud")); print("total voz", sum(d)/60)
