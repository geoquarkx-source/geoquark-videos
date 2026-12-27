import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.26, 0.26, 0.28, 0.28, 0.30], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(BLO=a(0, .84), CUB=a(0, 1.39), SES=a(0, 2.31), YEA=a(0, 3.33), PRI=a(0, 4.25), PROV=a(0, 4.79),
             ENE=a(1, .3), VEN=a(1, 1.31), MIL=a(1, 1.62), REC=a(1, 3.3),
             VEND=a(2, .54), COMB=a(2, 1.45), QUI=a(2, 2.61), DIA=a(2, 3.83),
             WAS=a(3, .84), FRE=a(3, 1.4), PET=a(3, 1.86), MEX=a(3, 3.6), NOV=a(3, 4.61), MEN=a(3, 5.98),
             SER=a(4, .32), EMB=a(4, 1.16), SIG=a(4, 1.54), LIC=a(4, 2.56), VDR=a(4, 3.61), PRIV=a(4, 4.54),
             PRZ=a(5, 1.63), GOB=a(5, 3.45), CUL=a(5, 4.25), CRI=a(5, 5.53),
             LOCO=a(6, .53), EXP=a(6, 1.12), TEX=a(6, 1.68), PAR=a(6, 3.34), TAN=a(6, 4.41), DIS=a(6, 5.06), EST=a(6, 6.12),
             EOM=a(7, .03), NEG=a(7, .57), LEO=a(7, 1.32), SEGU=a(7, 3.2), TOD=a(7, 4.56))
    g = X
    P = dict(open=g["SES"] + .55, dock=g["PRI"] + .1, prov=g["PROV"] - .1, q=S[7] - .05, q1=g["EOM"], q2=g["NEG"],
             bars=[g["ENE"], g["VEN"], g["MIL"] + .3], rec=g["REC"] - .05, fuel=S[2] + .1, dia=g["QUI"] - .1,
             wall=g["FRE"] - .1, mx=g["MEX"] - .1, lic=g["LIC"] - .05, gap=g["VDR"] - .3,
             priv=g["PRZ"] - .1, dark=g["GOB"] - .1, blame=g["CUL"] - .05,
             exp=g["EXP"], tanks=g["TAN"], dist=g["DIS"] - .1, stG=g["PAR"] - .05)
    hx, hz = -2.28, 1.71; xs = hx + .8
    BX, CX, DX, EX, FX, GX = 500, 1000, 1500, 2000, 2500, 3000
    P["cam"] = [
        # 0: estrecho: cadena + candado + buque que viene de Florida y cruza
        [0, xs + .9, 4.6, 5.4, xs + .5, 1.9, -1.6], [g["YEA"], xs + .6, 5.2, 6.2, xs + .3, 1.7, -.8], [g["PRI"], xs - .2, 5.6, 7.2, xs, 1.6, .2], [S[1] - .06, xs - .6, 6.0, 7.8, xs - .2, 1.6, .5],
        # 1: barras de billetes
        [S[1] - .05, BX - 1.2, 3.0, 14.0, BX - .8, 1.8, -1, C], [g["MIL"] + .3, BX, 4.4, 16.0, BX, 3.0, -1], [S[2] - .06, BX + .6, 5.0, 16.5, BX + .4, 3.4, -1],
        # 2: combustible
        [S[2] - .05, CX - 1.0, 4.4, 12.0, CX - .8, 2.4, -1, C], [g["QUI"] - .4, CX + 2.0, 5.2, 13.5, CX + 3.2, 2.8, -3.0], [S[3] - .06, CX + 3.0, 5.0, 13.0, CX + 4.2, 3.0, -3.0],
        # 3: México
        [S[3] - .05, DX - 1.0, 3.8, 12.5, DX - .8, 2.2, -.5, C], [g["MEX"], DX, 4.4, 13.0, DX + .2, 2.2, 0], [S[4] - .06, DX + .6, 4.6, 12.6, DX + .8, 2.2, 0],
        # 4: licencia
        [S[4] - .05, EX - 2.4, 4.4, 9.5, EX - 2.4, 3.0, -1.5, C], [g["LIC"] + .3, EX - 1.2, 4.6, 12.0, EX - 1.4, 2.6, -1.0], [S[5] - .06, EX + 3.0, 4.2, 11.0, EX + 4.2, 2.2, -.6],
        # 5: posturas: águila → ciudad que se apaga
        [S[5] - .05, FX - 3.2, 3.6, 8.6, FX - 3.8, 2.6, -1, C], [g["GOB"] - .3, FX - 2.2, 3.6, 9.0, FX - 2.8, 2.6, -1], [g["GOB"] - .1, FX + 13.0, 3.6, 9.4, FX + 13.4, 2.4, -1, C], [S[6] - .06, FX + 13.6, 3.8, 9.8, FX + 13.8, 2.4, -1],
        # 6: el giro: tanques del Estado
        [S[6] - .05, GX + 5.4, 3.4, 9.0, GX + 4.4, 2.6, 0, C], [g["PAR"] - .2, GX + 3.4, 4.6, 12.0, GX + 2.8, 3.4, -2.4], [g["DIS"], GX + 3.0, 5.0, 13.0, GX + 2.8, 3.6, -2.8], [S[7] - .06, GX + 3.2, 5.4, 13.5, GX + 3.0, 3.8, -3.0],
        # 7: cierre en el estrecho, con ¿EMBARGO? / ¿NEGOCIO?
        [S[7] - .05, xs, 5.4, 9.0, xs, 2.6, -.2, C], [g["SEGU"], xs, 5.8, 9.8, xs, 2.8, -.4], [TOTAL + .1, xs, 6.2, 10.6, xs, 3.0, -.6]]
    for c in P["cam"]: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    for k in list(P):
        if k not in ("cam", "bars"): P[k] = round(P[k], 3)
    P["bars"] = [round(v, 3) for v in P["bars"]]
    return tl, P, X
