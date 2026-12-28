import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.25, 0.25, 0.28, 0.28, 0.30], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(TRES=a(0, .43), BAR=a(0, 1.04), EXT=a(0, 1.39), NAV=a(0, 2.77), ESP=a(0, 3.17), BORDE=a(0, 3.97), ARG0=a(0, 4.68),
             ENE=a(1, .59), CAL=a(1, 2.02), CAL2=a(1, 2.96), FRON=a(1, 3.88),
             PREF=a(2, .19), N276=a(2, 1.13), N55=a(2, 2.9), SEM=a(2, 4.49),
             MILLA=a(3, 1.28), ALTA=a(3, 2.53), ARGT=a(3, 3.82), CTRL=a(3, 4.77),
             ENTRAN=a(4, .18), COBRO=a(4, 1.48), MULT=a(4, 1.79), PLATA=a(4, 3.01), MILL=a(4, 4.13),
             LOCO=a(5, .53), CHINOS=a(5, 1.67), CHILE=a(5, 2.77), MITAD=a(5, 3.46), APAGO=a(5, 4.26), DOCE=a(5, 5.32),
             ANO=a(6, .54), TEMP=a(6, 1.1), ENTRAR=a(6, 2.74), N53=a(6, 3.19), LUCES=a(6, 4.75), PROH=a(6, 5.61),
             CTRL7=a(7, .47), LEO=a(7, 2.71), SEGU=a(7, 4.17), CONF=a(7, 5.34))
    g = X
    P = dict(lit=g["BAR"] - .1, cnt=g["TRES"], jump=g["ESP"], cal=g["ENE"] - .2, swim=g["CAL2"] - .3, pref=g["PREF"], n55=g["N55"] - .1, throw=g["ARGT"] - .1, ctrl=g["CTRL"] - .1,
             cross=g["ENTRAN"] + .2, mult=g["MULT"] - .1, plata=g["PLATA"] - .1, dark=g["MITAD"] - .2, ent=g["ENTRAR"], luz=g["LUCES"] - .1, proh=g["PROH"] - .1, q1=g["CTRL7"] - .1, q2=g["CTRL7"] + .5)
    A0, BX, CX, DX, EX, FX, GX = 0, 500, 1000, 1500, 2000, 2500, 3000
    cam = [
        [0, -1.2, 3.0, 10.5, .2, 1.7, -3], [g["NAV"], -.4, 3.8, 12, .6, 1.9, -4], [S[1] - .06, .8, 5.0, 13.5, 1, 2.0, -5],
        [S[1] - .05, BX + 1.0, 17, 12, BX + 1.2, 0, .4, C], [g["CAL2"] - .3, BX + 1.6, 20, 10, BX + 1.6, 0, .2], [S[2] - .06, BX + 2.6, 15, 7, BX + 3.0, 0, 0],
        [S[2] - .05, CX - 4, 9, 8, CX - 2, 0, -8, C], [g["N55"] - .2, CX - 1, 13, 9, CX, 0, -8], [S[3] - .06, CX + 1, 16, 9, CX + 1, 0, -8],
        [S[3] - .05, DX - 6, 3, 11, DX - 1, 1.6, 0, C], [g["ARGT"] - .6, DX - 2.5, 3.4, 9.5, DX, 2, -1], [S[4] - .06, DX + 1, 4.5, 10.5, DX + 1, 2.2, -2],
        [S[4] - .05, EX - 3, 5, 12, EX, 1.2, -2, C], [g["MULT"] - .2, EX, 4.6, 11, EX + 1.0, 1.5, -.5], [S[5] - .06, EX + 1.8, 5.0, 11, EX + 1.8, 1.8, 0],
        [S[5] - .05, FX - 2, 5, 9, FX, 1, -2.5, C], [g["MITAD"] - .2, FX, 7, 10, FX, 1, -2.5], [S[6] - .06, FX + 1, 9, 11, FX, 1, -3],
        [S[6] - .05, GX - 3, 3, 11, GX, 1.5, -3, C], [g["N53"], GX, 4, 11.5, GX, 1.5, -1], [S[7] - .06, GX + 1.5, 4.5, 10.5, GX - 1, 2, 0],
        [S[7] - .05, A0 + 1, 4.4, 12, A0, 2, -2, C], [g["SEGU"], A0, 5, 14, A0, 2, -3], [TOTAL + .1, A0, 5.5, 15, A0, 2, -3]]
    for c in cam: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    P["cams"] = cam
    P = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in P.items()}
    return tl, P, X
