"""Reusar decorados 3D de reels verticales en el largo: toma el params.py del reel con duraciones falsas, separa la lista de cámaras en
tramos (cada 'cut' empieza un tramo) y devuelve los parámetros para una escena de duración d: P del reel + cámaras del tramo + 'off'.
reuse.seg("2026-12-19-hielo", 2, d) -> dict(model, params). En el reel, seek(t) usa el tiempo absoluto: off = inicio del tramo."""
import os, sys, importlib.util, copy
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MODEL = {"2026-12-19-hielo": "hielo", "2026-12-18-amazonas": "amazonas", "2026-12-20-rehenes": "rehenes", "2026-12-18-bolivia": "bolivia",
         "2026-12-19-quitasueno": "quitasueno", "2026-12-19-esequibo1": "esequibo", "2026-12-20-esequibo2": "esequibo2", "2026-12-20-artigas": "artigas"}
_cache = {}
def _load(prod):
    if prod in _cache: return _cache[prod]
    spec = importlib.util.spec_from_file_location("p_" + prod.replace("-", "_"), os.path.join(ROOT, prod, "params.py")); m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.join(ROOT, "..", "tools")); spec.loader.exec_module(m)
    for n in range(5, 14):
        try: r = m.build([6.0] * n); break
        except (IndexError, KeyError): continue
    P = r[1]; cams = P["cam"]; segs = []; cur = []
    for c in cams:
        if len(c) > 7 and c[7] == "cut" and cur: segs.append(cur); cur = []
        cur.append(list(c[:7]))
    segs.append(cur); _cache[prod] = (P, segs); return P, segs
def segs(prod):
    P, S = _load(prod); return [(i, s[0][0], round(s[-1][0] - s[0][0], 2), round(s[0][1])) for i, s in enumerate(S)]
def seg(prod, k, d, push=0.06, fov=None, tshift=0.0, extra=None):
    """d = duración de la escena del largo; push = acercamiento final; tshift = adelantar/atrasar el tramo (s)"""
    P, S = _load(prod); P = copy.deepcopy(P); s = [list(c) for c in S[k]]; t0 = s[0][0] + tshift
    if s[-1][0] < t0 + d + .5:  # alargar con una cámara que se acerca despacio
        a = s[-1]; b = list(a); b[0] = t0 + d + 1
        for j in (1, 2, 3): b[j] = a[j] + (a[j + 3] - a[j]) * push
        s.append(b)
    if s[0][0] > t0: s.insert(0, [t0] + s[0][1:])
    P["cam"] = s; P["off"] = round(t0, 3)
    if fov: P["fov"] = fov
    if extra: P.update(extra)
    return MODEL[prod], P
if __name__ == "__main__":
    for p in MODEL: print(p, segs(p))
