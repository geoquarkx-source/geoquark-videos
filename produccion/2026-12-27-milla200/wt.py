# tiempos estimados de cada palabra (pausas detectadas + reparto por letras)
import sys, numpy as np, soundfile as sf
from script import SPOKEN
def words(i):
    a, sr = sf.read(f'aud/l{i}.wav'); a = a if a.ndim == 1 else a.mean(1); hop = int(sr * .01)
    e = np.array([np.sqrt((a[k:k+hop]**2).mean()) for k in range(0, len(a)-hop, hop)]); on = e > e.max() * .06
    segs = []; k = 0; n = len(on)
    while k < n:
        if on[k]:
            j = k
            while j < n and (on[j] or (j + 12 < n and on[j:j+12].any())): j += 1
            segs.append((k * .01, j * .01)); k = j
        else: k += 1
    ws = SPOKEN[i].split(); L = [len(w) + 1 for w in ws]; tot = sum(L); vt = sum(b - a for a, b in segs)
    out = []; acc = 0
    for w, l in zip(ws, L):
        x = acc / tot * vt; acc += l
        for a, b in segs:
            if x <= b - a: out.append((w, round(a + x, 2))); break
            x -= b - a
    return out, segs
for i in range(len(SPOKEN)):
    o, s = words(i); print(i, [(round(a,2), round(b,2)) for a, b in s]); print('  ', ' '.join(f'{w}@{t}' for w, t in o))
