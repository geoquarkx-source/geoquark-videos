import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.25, 0.25, 0.28, 0.28, 0.30], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(ATACO=a(0, 1.31), TRES0=a(0, 2.02), PAC=a(0, 2.99), COL0=a(0, 3.92), RESC=a(0, 5.04),
             DIC=a(1, .39), MALP=a(1, 2.4), COL1=a(1, 3.34),
             COM=a(2, .19), VID=a(2, 1.34), HIT=a(2, 1.7), LAN=a(2, 2.56), SOB=a(2, 3.39), NARCO=a(2, 4.39),
             ARM=a(3, .42), OTRA=a(3, 1.65), PESC=a(3, 2.86), NAUF=a(3, 3.6), MAL=a(3, 4.53), DEL=a(3, 5.12), NIP=a(3, 6.04),
             MERC=a(4, 1.05), ENC=a(4, 2.02), TERM=a(4, 2.63), TUM=a(4, 3.58),
             LOCO=a(5, .54), SEPT=a(5, 1.31), Y2025=a(5, 2.02), EEUU5=a(5, 3.41), SET=a(5, 4.99), MUER=a(5, 6.7),
             WAS=a(6, .03), GUE=a(6, 1.48), CART=a(6, 2.45), CRIT=a(6, 3.53), REP=a(6, 4.93), ILEG=a(6, 6.38),
             ATQ=a(7, .03), RES7=a(7, .54), LEO=a(7, 1.16), SEGU=a(7, 2.39), TODOS=a(7, 3.58))
    g = X
    P = dict(ataco=g["ATACO"], resc=g["RESC"] - .2, malp=g["MALP"] - .1, hit=g["HIT"], sob=g["SOB"], naufr=g["NAUF"] - .3, merc=g["MERC"] - .3, enc=g["ENC"],
             tum=g["TUM"] - .6, setn=g["SET"] - .1, muer=g["MUER"], gue=g["GUE"], ileg=g["ILEG"] - .2, crit=g["CRIT"], q1=g["ATQ"], q2=g["RES7"] + .1, S5=S[5])
    A0, BX, CX, DX, EX, FX, GX = 0, 500, 1000, 1500, 2000, 2500, 3000
    cam = [
        [0, 0, 3.0, 12.0, 0, 2.2, 0], [g["ATACO"] - .3, -.8, 3.4, 11.5, -.6, 2.4, 0], [g["COL0"] - .3, 1.2, 3.2, 11.5, 1.4, 1.8, -1], [S[1] - .06, .8, 3.6, 12.0, 1.2, 1.8, -1],
        [S[1] - .05, BX + 2, 14, 18, BX + 1, 0, -2, C], [g["MALP"] - .4, BX - 3, 9, 11, BX - 4.5, 0, -2.5], [S[2] - .06, BX - 2.4, 9, 12, BX - 3.2, 0, -1.6],
        [S[2] - .05, CX - 3, 3.5, 10, CX - 1, 2.2, 0, C], [g["HIT"] - .1, CX - 1.5, 3.4, 10.5, CX - .5, 2.0, 0], [g["SOB"], CX, 2.8, 9.4, CX, 1.0, 0], [S[3] - .06, CX + .3, 2.4, 7.6, CX - .2, .8, 0],
        [S[3] - .05, DX + 3, 3.5, 9.5, DX, 1.6, 0, C], [g["NAUF"], DX - 1, 3.0, 8.5, DX, 1.2, 0], [g["DEL"], DX - 1, 2.6, 8.0, DX - .2, .8, 0], [S[4] - .06, DX - 1.4, 2.8, 8.2, DX - .2, .9, 0],
        [S[4] - .05, EX - 6, 3.5, 9, EX - 2.5, 2.2, 0, C], [g["TUM"] - .5, EX + 1, 3.2, 8.5, EX, 2.0, 0],
        [g["TUM"] - .45, BX - .5, 12, 13, BX - 1.5, 0, -1, C], [S[5] - .06, BX + .5, 11, 11.5, BX - .5, 0, -.5],
        [S[5] - .05, FX, 7, 15, FX, 0, -1, C], [g["SET"] - .3, FX, 12, 13, FX, 0, -2], [S[6] - .06, FX + 1, 15, 11, FX, 0, -3],
        [S[6] - .05, GX - 3.5, 3.0, 9.5, GX - 3.5, 2.2, 0, C], [g["CRIT"] - .3, GX - 2, 3.2, 10.5, GX - 1.2, 2.2, 0], [g["CRIT"], GX + 2.5, 3.0, 9.5, GX + 3, 2.2, 0], [S[7] - .06, GX + 3, 3.2, 10, GX + 3.2, 2.2, 0],
        [S[7] - .05, 0, 4.0, 12.5, 0, 1.6, 0, C], [g["SEGU"], .3, 4.4, 13.5, 0, 1.8, 0], [TOTAL + .1, 0, 5.0, 14.5, 0, 2.0, 0]]
    for c in cam: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    P["cams"] = cam
    P = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in P.items()}
    return tl, P, X
