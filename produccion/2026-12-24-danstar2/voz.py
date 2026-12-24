import sys; sys.path.insert(0,'../../tools')
import gq, glob; from script import SPOKEN
d=gq.tts(SPOKEN,'aud'); print(d, sum(d))
