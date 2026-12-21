import sys,cv2,numpy as np,make as m  # hoja de escenas elegidas: some.py salida n1,n2,...
out=sys.argv[1]; idx=[int(x) for x in sys.argv[2].split(",")]; T=[m.V.scenes[i]["ts"]+(m.V.scenes[i]["te"]-m.V.scenes[i]["ts"])*q for i in idx for q in (.2,.6,.95)]
m.V.jobs(m.HERE+"/jobs.json.some",T); m.V.render3d(m.HERE+"/jobs.json.some"); ims=[]
for t in T:
    im=cv2.resize(m.V.frame(float(t))[...,:3],(480,270),interpolation=cv2.INTER_AREA); cv2.putText(im,f"{t:.0f}",(4,264),0,.5,(0,255,255),1); ims.append(im)
while len(ims)%3: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+3]) for i in range(0,len(ims),3)]))
