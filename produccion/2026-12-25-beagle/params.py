import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.28, 0.28, 0.28, 0.30], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(ARG=a(0, 2.26), CHI=a(0, 3.15), GUE=a(0, 4.29),
             TRES=a(1, .69), BEA=a(1, 2.68), PIC=a(1, 3.47), LEN=a(1, 3.84), NUE=a(1, 4.27),
             ARB=a(2, 2.08), DIO=a(2, 4.3), ACE=a(2, 5.24), JUN=a(2, 6.56), NUL=a(2, 8.43), ERR=a(2, 8.94),
             D15=a(3, .18), VID=a(3, 1.2), ORD=a(3, 1.98), ISL=a(3, 2.63), MED=a(3, 3.75), CON=a(3, 4.48),
             TOR=a(4, .51), POS=a(4, 2.07), DIA=a(4, 3.13),
             LOC=a(5, .03), V22=a(5, .83), FLO=a(5, 1.86), MAR=a(5, 3.42), DES=a(5, 3.77), VUE=a(5, 4.94),
             VAT=a(6, 1.72), SAB=a(6, 2.52), LEO=a(6, 4.36), SEG=a(6, 5.96), MAN=a(6, 6.97))
    g = X; P = {}
    P.update(arg=g["ARG"], chi=g["CHI"], gue=g["GUE"], pic=g["PIC"], len=g["LEN"], nue=g["NUE"], ar1=g["ISL"] + .2, ar2=g["MED"], ar3=g["CON"],
             arb=g["ARB"], dio=g["DIO"], ace=g["ACE"], jun=g["JUN"], nul=g["NUL"] - .05, err=g["ERR"], vid=g["VID"], ord=g["ORD"], d15=g["D15"],
             bolt=g["TOR"] + .15, xd=g["POS"], flip=g["DIA"] - .2, fs=S[5], turn=g["VUE"] - .5, dov=S[6] + .05, dz=-7)
    A0, BX, CX, DX, EX, FX = 0, 500, 1000, 1500, 2000, 2500
    fs, tu = S[5], P["turn"]; zc = lambda t: -(t - fs) * 1.6
    P["cam"] = [
        [0, -.2, 2.3, 9.0, 0, 1.75, 0], [g["ARG"], -.5, 2.25, 8.6, -.3, 1.8, 0], [g["CHI"] + .2, .4, 2.2, 8.3, .2, 1.8, 0], [S[1] - .06, 0, 2.15, 8.0, 0, 1.8, 0],
        [S[1] - .05, BX - 1, 34, 16, BX - 1, 0, 1, C], [g["BEA"] - .3, BX - .6, 12, 13, BX - .6, 0, 4.2], [g["PIC"] - .3, BX + 2.4, 5.0, 8.4, BX + 2.4, 0, 4.6], [S[2] - .06, BX + 2.5, 4.6, 8.1, BX + 2.5, 0, 4.6],
        [S[2] - .05, CX, 4.6, 12.5, CX, 2.6, -2, C], [g["DIO"] - .1, CX + .5, 4.0, 10, CX + .5, 2.2, -1], [g["ACE"] + .1, CX + 2.6, 3.4, 8.2, CX + 3.0, 2.0, 0], [g["JUN"] + .1, CX + 1.4, 3.6, 8.6, CX + 1.4, 2.0, 0],
        [g["JUN"] + .9, CX - 1.6, 3.6, 8.8, CX - 1.6, 2.0, 0], [g["NUL"] + .3, CX - .4, 4.4, 8.8, CX - .3, 2.0, .5], [S[3] - .06, CX - .1, 4.2, 8.0, CX, 2.2, .5],
        [S[3] - .05, DX + .5, 7.2, 7.4, DX + .5, 0, .6, C], [g["ISL"] - .37, DX + .7, 6.0, 6.4, DX + .7, 0, .9],
        [g["ISL"] - .36, BX - 2.0, 27, 18.5, BX - 2.5, 0, 3.6, C], [S[4] - .06, BX - 2.3, 24, 16.5, BX - 2.8, 0, 3.4],
        [S[4] - .05, EX + 1.2, 3.4, 10.5, EX + .6, 1.6, -1, C], [g["DIA"] - .4, EX + 1.4, 2.8, 8.4, EX + 1.2, 1.4, 1.0], [S[5] - .06, EX + 1.5, 2.6, 7.8, EX + 1.4, 1.4, 1.5],
        [S[5] - .05, FX + 4.5, 4.4, 12, FX - .3, 1.0, 0, C], [tu, FX + 4.8, 5.2, 12 + zc(tu) + 2, FX, 1.0, zc(tu) - 2], [S[6] - .2, FX + 6.5, 8.5, 12 + zc(tu) + 1, FX + 1.5, .5, zc(tu) - 4],
        [S[6] + .4, FX + 5.0, 6.0, 8 + zc(tu), FX + 1.5, 2.0, zc(tu) - 6], [S[6] + 2.2, FX + 3.6, 4.6, 0, FX + .8, 3.0, -10], [TOTAL + .1, FX + 3.0, 4.4, -1, FX + .8, 3.0, -10]]
    for c in P["cam"]: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    for k in list(P):
        if k != "cam": P[k] = round(P[k], 3)
    return tl, P, X
