import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.25, 0.25, 0.28, 0.28, 0.30], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(DOS=a(0, 1.69), CIELO=a(0, 2.6), SUE=a(0, 3.65), EEUU0=a(0, 4.6),
             DIC=a(1, .19), BRA=a(1, 1.61), FIRMO=a(1, 1.98), D16=a(1, 2.51), GRIP=a(1, 3.04), N52=a(1, 4.56),
             COL=a(2, .03), SUECO=a(2, 1.39), D17=a(2, 1.95), GANO=a(2, 3.11), F16C=a(2, 4.17),
             ARG=a(3, .8), V24=a(3, 1.36), USA=a(3, 2.95), DIN=a(3, 3.98), LLEG=a(3, 4.98), DOCE=a(3, 5.44),
             PERU=a(4, .13), MES=a(4, .95), P24=a(4, 1.72), NUE=a(4, 3.65),
             LOCO=a(5, .54), DIV=a(5, 1.05), BRA5=a(5, 2.67), UNO=a(5, 3.49), MAS5=a(5, 4.51), ARG5=a(5, 4.91), DIEZ=a(5, 5.63),
             NUEV6=a(6, .32), ARMAN=a(6, 1.13), BRA6=a(6, 1.57), UNICA=a(6, 2.5), SUEC6=a(6, 3.64),
             ELEG=a(7, .29), LEO=a(7, 1.23), SEGU=a(7, 2.41), TODOS=a(7, 3.56))
    g = X
    P = dict(cross=g["CIELO"] + .1, firm=g["FIRMO"] - .1, d16=g["D16"], col=S[2], gano=g["GANO"], arg=S[3] - .5, llega=g["LLEG"], peru=g["PERU"] - .1, nue=g["NUE"] - .1,
             uno=g["UNO"], diez=g["DIEZ"] - .2, arman=g["ARMAN"], q1=g["ELEG"], q2=g["ELEG"] + .35)
    A0, BX, CX, DX, EX, FX, GX = 0, 500, 1000, 1500, 2000, 2500, 3000
    cam = [
        [0, 0, 22, 10, 0, 0, -4], [g["CIELO"], 0, 26, 12, 0, 0, -4.5], [S[1] - .06, 0, 30, 13, 0, 0, -5],
        [S[1] - .05, BX + 9, 4, 9, BX + 4, 1, -2, C], [g["D16"] - .2, BX + 2, 6.5, 9, BX, 0, -5], [S[2] - .06, BX - 3, 8.5, 8, BX - 2, 0, -6],
        [S[2] - .05, CX + 4, 8, 15, CX, 2.2, -1, C], [g["GANO"] - .2, CX, 8.5, 15, CX, 2.6, -1], [S[3] - .06, CX - 1.5, 9, 12.5, CX - 2, 3.2, -1],
        [S[3] - .05, DX - 5, 8, 11, DX - 2, 0, -2, C], [g["LLEG"] - .3, DX - 1, 10, 11, DX, 0, -3], [S[4] - .06, DX + 2, 11, 10, DX + 1, 0, -3],
        [S[4] - .05, EX + 9, 5, 12, EX + 2, 1, -3, C], [g["NUE"] - .2, EX + 3, 6, 11, EX, 1, -3], [S[5] - .06, EX, 9, 13, EX, 0, -4],
        [S[5] - .05, FX, 9, 22, FX, 2.6, -1, C], [g["UNO"] - .2, FX + .3, 8, 20, FX, 2.8, -1], [S[6] - .06, FX + .5, 7.5, 19.5, FX, 2.8, -1],
        [S[6] - .05, GX + 5, 4, 8, GX, 1.6, 0, C], [g["UNICA"], GX - 1, 3.5, 7, GX, 1.8, 0], [S[7] - .06, GX - 5, 4.5, 9, GX, 2, -1],
        [S[7] - .05, 0, 28, 13, 0, 0, -5, C], [g["SEGU"], 0, 31, 13, 0, 0, -5], [TOTAL + .1, 0, 33, 14, 0, 0, -5]]
    for c in cam: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    P["cams"] = cam
    P = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in P.items()}
    return tl, P, X
