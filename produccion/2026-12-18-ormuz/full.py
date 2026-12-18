import sys,cv2,numpy as np,make as m
out=sys.argv[1]; T=np.arange(3.0,m.V.total-1,6.8); N=len(T); n=int(np.ceil(N/3)); print(N)
for p in range(3):
    ims=[]
    for t in T[p*n:(p+1)*n]:
        im=cv2.resize(m.V.frame(float(t))[...,:3],(480,270),interpolation=cv2.INTER_AREA); cv2.putText(im,f"{t:.0f}",(4,264),0,.5,(0,255,255),1); ims.append(im)
    while len(ims)%5: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(f"{out}{p}.jpg",np.vstack([np.hstack(ims[i:i+5]) for i in range(0,len(ims),5)]))
