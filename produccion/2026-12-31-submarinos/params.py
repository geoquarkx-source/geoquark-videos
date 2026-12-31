import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.24, 0.26, 0.26, 0.26, 0.28, 0.28], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(CERO=a(0, .6), Y17=a(0, 2.26), BRA0=a(0, 3.79), FAB=a(0, 4.85), NUEV0=a(0, 5.65),
             HUN=a(1, .61), ARA=a(1, 1.15), N44=a(1, 2.31),
             PRES=a(2, .53), AUT=a(2, 1.14), DOS3=a(2, 2.15), TRES2=a(2, 4.41), FRA=a(2, 5.48), ALE=a(2, 6.09),
             BRA3=a(3, .67), FRA3=a(3, 1.63), CUAT=a(3, 2.49), ASTI=a(3, 3.18), PROP=a(3, 3.87), ARG3=a(3, 5.21),
             LOCO=a(4, .54), NUC=a(4, 2.92), PRIM=a(4, 3.81), H2038=a(4, 5.4),
             DEF=a(5, 1.68), CRIT=a(5, 2.63), SAL=a(5, 3.56), DEU=a(5, 5.36),
             ELEG=a(6, .66), LEO=a(6, 1.37), SEGU=a(6, 2.82), PART=a(6, 4.49))
    g = X
    P = dict(cero=g["CERO"], bra0=g["BRA0"], fab=g["FAB"], nuev0=g["NUEV0"], hun=g["HUN"], ara=g["ARA"], n44=g["N44"] - .1,
             pres=g["PRES"], aut=g["AUT"], dos3=g["DOS3"] - .1, tres2=g["TRES2"] - .1, fra=g["FRA"], ale=g["ALE"],
             bra3=g["BRA3"], fra3=g["FRA3"], cuat=g["CUAT"] - .1, prop=g["PROP"], arg3=g["ARG3"],
             nuc=g["NUC"] - .1, prim=g["PRIM"], h2038=g["H2038"] - .1, def_=0, defn=g["DEF"], crit=g["CRIT"], sal=g["SAL"], deu=g["DEU"], segu=g["SEGU"])
    P["def"] = P.pop("defn"); P.pop("def_")
    A0, BX, CX, DX, EX, FX = 0, 500, 1000, 1500, 2000, 2500
    cam = [
        [0, 0, -2.4, 13.2, 0, -3.0, 0], [g["CERO"], -.3, -2.3, 12.6, -.2, -3.0, 0], [g["BRA0"] - .2, .3, -3.0, 13, .2, -3.4, 0], [g["FAB"] + .8, 0, -2.8, 13.6, 0, -3.1, 0], [S[1] - .06, 0, -2.6, 14.2, 0, -3.0, 0],
        [S[1] - .05, BX + 0, 3.5, 12, BX, 3.2, 0, C], [g["N44"] - .2, BX, 6, 13, BX, 2.6, 0], [S[2] - .06, BX, 9, 14, BX, 1.6, 0],
        [S[2] - .05, CX - 1.2, 4.6, 9.5, CX - 1.2, 1.8, 1.4, C], [g["DOS3"] - .3, CX + 1.4, 4.8, 9.5, CX + 1.2, 2.1, .6], [g["TRES2"] - .3, CX - .6, 5.2, 11, CX - .6, 2.2, 1.6], [g["FRA"] - .25, CX - 1.2, 5.4, 12, CX - .5, 3.4, -2.5], [S[3] - .06, CX + .8, 5.6, 12.5, CX + .6, 3.4, -2.5],
        [S[3] - .05, DX + .6, 4.6, 9.5, DX, 1.4, -2, C], [g["CUAT"] - .3, DX, 5.5, 10.5, DX, 1.6, -3], [g["PROP"] - .2, DX, 8, 9, DX, .8, -6], [S[4] - .06, DX, 9.5, 5, DX, .6, -9],
        [S[4] - .05, EX + 1.5, 2.8, 12, EX, 1.8, 0, C], [g["NUC"] - .3, EX - .5, 2.4, 10, EX - .5, 1.6, 0], [g["PRIM"] - .2, EX + .3, 3.6, 13.5, EX, 2.9, 0], [S[5] - .06, EX - .3, 3.8, 14, EX, 3.0, 0],
        [S[5] - .05, FX - 1, 3.6, 13, FX, 3.2, 0, C], [g["CRIT"] - .3, FX + .5, 3.8, 13.5, FX, 3.2, 0], [S[6] - .06, FX, 4.2, 14.5, FX, 3.0, 0],
        [S[6] - .05, .6, -2.6, 13.6, 0, -3.0, 0, C], [g["SEGU"], 0, -2.6, 14.4, 0, -3.0, 0], [TOTAL + .1, 0, -2.6, 15.2, 0, -3.0, 0]]
    for c in cam: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    P["cams"] = cam
    P = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in P.items()}
    return tl, P, X
