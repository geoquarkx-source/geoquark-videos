# segunda pasada de voz, de atrás hacia adelante, solo llena la caché aud/bytext (gq.tts la usa)
import sys, os, hashlib
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H,"..","..","tools")); sys.path.insert(0,H)
import numpy as np, soundfile as sf, gq, guion
from kokoro_onnx import Kokoro
VD="/home/claude/voices"; k=Kokoro(os.path.join(VD,"kokoro.onnx"),os.path.join(VD,"voices.bin")); st=np.load(os.path.join(H,"..","..","tools","assets","geoquark_voice.npy"))
L=[guion.parse(g[2])[0] for g in guion.G]
for i in range(len(L)-1, 75, -1):
    t=L[i]; key=f"{t}|1.04|True|v2|es-419"; hf=os.path.join(H,"aud","bytext",hashlib.md5(key.encode()).hexdigest()[:16]+".wav")
    if os.path.exists(hf) or os.path.exists(os.path.join(H,"aud",f"l{i}.wav")): continue
    a,sr=k.create(t,voice=st,speed=1.04,lang="es-419"); a=gq.liven(a,sr); sf.write(hf+".tmp.wav",a,sr); os.replace(hf+".tmp.wav",hf); print(i,flush=True)
