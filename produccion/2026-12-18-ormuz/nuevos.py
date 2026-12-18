import os,sys,subprocess
os.environ["DRY"]="1"
import make as m
T=[]
for s in m.V.scenes:
    ids=[k for k,v in m.IDS.items() if v==s["i"]]
    if ids and ids[0] in (200,201,202,203,205,206,207,208,209,210,211,212,39,59,62,66,67,36,48): T+= [s["ts"]+(s["te"]-s["ts"])*q for q in (.2,.45,.7,.95)]
i46=m.S[204]; T+=[i46+1,i46+4,i46+7,i46+9]
subprocess.run(["python3","make.py","sheet",sys.argv[1]]+[f"{t:.2f}" for t in T])
