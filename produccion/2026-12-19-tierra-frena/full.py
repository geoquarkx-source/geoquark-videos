import sys,cv2,numpy as np,make as m  # hojas de 2 cuadros por escena: full.py salida a b
out,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=[s["ts"]+(s["te"]-s["ts"])*q for s in m.V.scenes[a:b] for q in (.45,.93)]
m.V.jobs(m.HERE+"/jobs.json.s"+str(a),T); m.V.render3d(m.HERE+"/jobs.json.s"+str(a)); ims=[]
for t in T:
    im=cv2.resize(m.V.frame(float(t))[...,:3],(480,270),interpolation=cv2.INTER_AREA); cv2.putText(im,f"{t:.0f}",(4,264),0,.5,(0,255,255),1); ims.append(im)
while len(ims)%4: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]))
