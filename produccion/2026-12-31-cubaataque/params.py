import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.24, 0.26, 0.26, 0.26, 0.28, 0.28], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(BOMB=a(0, .82), HAB=a(0, 1.46), TRUMP=a(0, 2.5), HABLA=a(0, 3.24), TODOS=a(0, 3.98),
             LUN=a(1, .4), MAD=a(1, .91), AV=a(1, 1.85), F35=a(1, 2.26), TIR=a(1, 3.18), N32=a(1, 3.59), BOMBAS=a(1, 4.3), AST=a(1, 5.12),
             WAS=a(2, .03), DRO=a(2, 1.71), MIS=a(2, 2.16), AMEN=a(2, 2.9), CUBA2=a(2, 3.86), NIEGA=a(2, 4.26), ROMP=a(2, 4.7),
             CHO=a(3, .32), DIR=a(3, .86), BAH=a(3, 2.35), N1961=a(3, 3.69),
             LOCO=a(4, .52), TR4=a(4, .94), RUB=a(4, 1.83), TODA=a(4, 3.32), LAH=a(4, 4.22), COM=a(4, 5.69), NONEG=a(4, 6.63),
             LAT=a(5, .13), PART=a(5, 1.0), MIL=a(5, 1.53), BRA=a(5, 2.94), MEX=a(5, 3.4), COND=a(5, 3.91),
             ELEG=a(6, .03), BOMB6=a(6, 1.68), LEO=a(6, 2.37), SEGU=a(6, 3.54))
    g = X
    P = dict(jet=g["AV"] - .2, drop=g["TIR"], crane=g["AST"] - .1, q=g["AMEN"] - .1, drone=g["DRO"] - .15, mis=g["MIS"] - .15, no=g["NIEGA"] - .1, snap=g["ROMP"],
             flip=g["BAH"], y61=g["N1961"] - .1, bla=g["TR4"], toda=g["TODA"] - .1, com=g["COM"] - .1, neg=g["NONEG"] - .1,
             ar=g["MIL"] - .1, br=g["BRA"] - .1, mx=g["MEX"] - .1, cu=S[5] + .1, e6=S[6])
    A0, BX, CX, DX, EX, FX = 0, 500, 1000, 1500, 2000, 2500
    cam = [
        [0, .5, 3.0, 14.8, 0, 3.4, 0], [g["TRUMP"], -.2, 2.9, 13.9, 0, 3.3, 0], [S[1] - .06, 0, 2.8, 13.4, 0, 3.2, 0],
        [S[1] - .05, BX + 4, 9, 23, BX, 2.5, -2, C], [g["TIR"], BX - 1, 11, 24, BX, 3, -2], [S[2] - .06, BX - 3, 9, 21, BX - .5, 2.5, -2],
        [S[2] - .05, CX - .4, 3.4, 12.5, CX, 2.6, 0, C], [g["AMEN"], CX + .3, 3.6, 12, CX, 2.8, 0], [g["CUBA2"] + .2, CX, 5.2, 14.5, CX, 3.2, -4], [S[3] - .06, CX, 5.6, 15.5, CX, 3.0, -4],
        [S[3] - .05, DX + 1.5, 3.5, 13, DX, 3, 0, C], [g["BAH"], DX - .5, 3.2, 12, DX - .3, 2.8, 0], [S[4] - .06, DX - 1.2, 3.6, 13.5, DX - .6, 3.2, 0],
        [S[4] - .05, EX, 3.6, 13.5, EX, 3.2, 0, C], [g["LAH"] - .2, EX - .5, 3.4, 12.6, EX - .3, 3.0, 0], [S[5] - .06, EX + .8, 3.6, 12.6, EX + .6, 3.0, 0],
        [S[5] - .05, FX + .6, 46, 8, FX + .6, 0, -1.5, C], [g["BRA"], FX + .6, 45, 7.5, FX + .6, 0, -1.5], [S[6] - .06, FX + .6, 44, 7, FX + .6, 0, -1.5],
        [S[6] - .05, .4, 3.2, 13.6, 0, 3.6, 0, C], [g["SEGU"], 0, 3.3, 14.2, 0, 3.6, 0], [TOTAL + .1, 0, 3.4, 14.8, 0, 3.6, 0]]
    for c in cam: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    P["cams"] = cam
    P = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in P.items()}
    return tl, P, X
