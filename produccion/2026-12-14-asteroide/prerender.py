import sys, os; sys.path.insert(0, '../../tools')
import gq, gq3d
from script import SPOKEN
from params import build
d = gq.tts(SPOKEN, 'aud'); tl, P, X = build(d)
SC = gq3d.SceneClip("asteroide", tl.total + 0.1, 1080, 1920, P); print("ok", SC.n)
