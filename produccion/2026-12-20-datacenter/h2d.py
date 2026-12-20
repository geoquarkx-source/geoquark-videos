import sys,cv2,numpy as np,make as m  # hoja solo de las escenas 2D: h2d.py salida fracciones
out=sys.argv[1]; fr=[float(x) for x in sys.argv[2].split(",")]; ims=[]
for s in m.V.scenes:
    if "m" in s: continue
    for q in fr:
        t=s["ts"]+(s["te"]-s["ts"])*q; im=cv2.resize(m.V.frame(float(t))[...,:3],(480,270),interpolation=cv2.INTER_AREA); cv2.putText(im,m.G[s["i"]][0],(4,264),0,.5,(0,0,255),1); ims.append(im)
n=len(fr)*2 if len(fr)<3 else len(fr)
while len(ims)%n: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]))
