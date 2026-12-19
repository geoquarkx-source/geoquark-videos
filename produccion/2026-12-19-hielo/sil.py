import sys,glob,re,subprocess
for i in range(7):
    f=sorted(glob.glob('aud/*%d.wav'%i))[0]
    o=subprocess.run(['ffmpeg','-i',f,'-af','silencedetect=noise=-32dB:d=0.09','-f','null','-'],capture_output=True,text=True).stderr
    print(i,f,[ (a,) for a in re.findall(r'silence_end: ([\d.]+)',o)])
