import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.26, 0.26, 0.28, 0.28, 0.30], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(INV=a(0, .4), VICE=a(0, 1.04), ASU=a(0, 2.63), AFU=a(0, 4.27), PRES=a(0, 4.8), MIL=a(0, 5.44),
             IMP=a(1, .48), DIEZ=a(1, 1.09), M24=a(1, 3.6), DOL=a(1, 5.06), M80=a(1, 6.11), DIA=a(1, 7.17),
             APO=a(2, 1.3), RIV=a(2, 1.75), LAD=a(2, 3.23), RET=a(2, 4.34), EMB=a(2, 4.95),
             GAN=a(3, .28), OCT=a(3, .8), TOM=a(3, 2.79),
             MER=a(4, .34), ACU=a(4, 1.58), EEUU=a(4, 3.58), LIN=a(4, 5.06),
             LOCO=a(5, .51), INVI=a(5, 1.66), CRI=a(5, 2.09), MAC=a(5, 2.83), KIC=a(5, 3.31), PERO=a(5, 3.79), NOP=a(5, 4.21),
             INT=a(6, 1.08), CAN=a(6, 2.01), NOA=a(6, 3.63),
             VIL=a(7, .03), SINO=a(7, 1.23), LEO=a(7, 1.92), SEGU=a(7, 3.03), CINCO=a(7, 4.4), FUE=a(7, 5.55))
    g = X
    P = dict(land=g["VICE"] + .2, walk=g["ASU"], out=g["AFU"], xx=g["PRES"], coins=g["M24"] - .1, day=g["M80"] - .1, mega=g["LAD"] - .1, amb=g["RET"] - .1,
             win=g["GAN"] - .05, note=g["TOM"] - .1, deal=g["ACU"] - .1, line=g["LIN"] - .1, chkT=[g["CRI"], g["MAC"], g["KIC"], g["INVI"]], nox=g["NOP"], cross=S[6] + .1, qq=S[7] + .1)
    BX, CX, DX, EX, FX = 500, 1000, 1500, 2000, 2500
    P["cam"] = [
        # 0: fiesta: la tarjeta cae hacia la vice; el presidente queda afuera de la soga
        [0, .1, 4.6, 13.0, -.4, 2.9, 3.0], [g["ASU"], .2, 4.4, 13.8, -.2, 2.7, 3.0], [g["AFU"] - .2, -.6, 4.2, 14.2, -.9, 2.6, 3.2], [S[1] - .06, -1.4, 4.0, 12.6, -1.6, 2.6, 3.6],
        # 1: comercio
        [S[1] - .05, BX - 1.5, 3.0, 12.0, BX, 1.8, 0, C], [g["M24"] - .3, BX - .5, 5.0, 14.0, BX, 3.4, -1.5], [g["M80"], BX + .8, 6.4, 15.0, BX + .6, 4.4, -1.8], [S[2] - .06, BX + 1.2, 6.6, 14.4, BX + .8, 4.6, -1.8],
        # 2: megáfono → embajada
        [S[2] - .05, CX - 3.4, 3.6, 9.6, CX - 3.0, 2.8, 0, C], [g["LAD"] - .3, CX - 2.2, 4.0, 10.8, CX - 2.0, 3.4, 0], [g["RET"] - .2, CX + 2.6, 4.4, 12.4, CX + 3.0, 2.8, -.6], [S[3] - .06, CX + 2.4, 4.2, 12.8, CX + 2.8, 2.6, .4],
        # 3: podio → libreta
        [S[3] - .05, DX - 2.0, 4.6, 10.5, DX - 1.6, 3.4, 0, C], [g["TOM"] - .5, DX - .5, 4.4, 11.0, DX, 3.0, 0], [S[4] - .06, DX + 1.8, 4.2, 10.4, DX + 2.2, 2.8, .4],
        # 4: Mercosur y la línea roja
        [S[4] - .05, EX - 1.5, 6.0, 9.5, EX - 1.5, 1.6, -1.0, C], [g["ACU"], EX - .2, 6.6, 12.0, EX + .4, 1.4, .4], [g["LIN"] - .2, EX + 1.6, 5.4, 12.6, EX + 2.0, 1.4, 1.6], [S[5] - .06, EX + 2.2, 5.0, 12.4, EX + 2.4, 1.6, 1.8],
        # 5: lista de invitados
        [S[5] - .05, FX, 6.4, 11.0, FX, 5.2, -1.5, C], [g["KIC"], FX + .2, 5.6, 12.4, FX + .2, 4.6, -1.0], [g["NOP"], FX + .6, 4.0, 10.6, FX + .8, 3.4, -1.0], [S[6] - .06, FX + .6, 3.8, 10.2, FX + .8, 3.2, -1.0],
        # 6: el presidente cruzado de brazos fuera de la soga
        [S[6] - .05, -2.0, 3.4, 10.6, -2.0, 2.4, 4.0, C], [S[7] - .06, -1.4, 3.6, 11.4, -1.4, 2.5, 4.0],
        # 7: cierre: puerta, pregunta y almanaque 5 ENE
        [S[7] - .05, .4, 4.6, 14.6, .4, 3.2, 2.4, C], [g["SEGU"], .6, 4.8, 15.4, .5, 3.4, 2.4], [TOTAL + .1, .9, 5.0, 16.0, .6, 3.6, 2.4]]
    for c in P["cam"]: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    for k in list(P):
        if k not in ("cam", "chkT"): P[k] = round(P[k], 3)
    P["chkT"] = [round(v, 3) for v in P["chkT"]]
    return tl, P, X
