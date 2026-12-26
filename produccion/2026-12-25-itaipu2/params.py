import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.26, 0.26, 0.26, 0.28], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(SEIS=a(0, .19), ITA=a(0, 1.72), PYBR=a(0, 3.18), BR2=a(0, 4.29), BAJ=a(0, 5.5),
             MIT=a(1, .73), PAR1=a(1, 2.5), N87=a(1, 3.1),
             N23=a(2, .18), DEU=a(2, 1.1), BRA=a(2, 2.87), PAR=a(2, 4.34), PLA=a(2, 6.07),
             N24=a(3, .18), TRE=a(3, 1.89), D31=a(3, 2.69), REE=a(3, 4.56),
             N16=a(4, .19), REG=a(4, 1.76), PRO=a(4, 3.65), P27=a(4, 4.65),
             LOCO=a(5, .03), N22=a(5, 1.02), ECO=a(5, 3.64), HEC=a(5, 5.16),
             Q=a(6, .03), LEO=a(6, 2.44), SEG=a(6, 3.59), FIR=a(6, 4.7))
    g = X; P = {k.lower(): v for k, v in X.items()}
    B_, C_, D_, E_, F_, G_ = 500, 1000, 1500, 2000, 2500, 3000
    P["cam"] = [
        # A gancho: represa con yacaré y tucán, torre de precio, almanaque
        [0, .5, 9.6, 15.5, 0, 9.6, -1], [g["BAJ"], -.3, 9.8, 14.4, 0, 9.7, -1], [S[1] - .06, -.6, 10.0, 14.0, 0, 9.7, -1],
        # B mapa: alto sobre Itaipú → los 100 focos de Paraguay
        [S[1] - .05, B_ + 1.0, 21, 13, B_ + .4, 0, .2, C], [g["N87"] - .5, B_ + .2, 17, 11, B_ + .2, 0, .2], [g["N87"] + .1, B_ - 3.4, 10.5, 7.5, B_ - 3.5, 1.8, -1.2], [S[2] - .06, B_ - 3.6, 10.0, 7.0, B_ - 3.5, 1.8, -1.2],
        # C deuda → cinchada
        [S[2] - .05, C_ + .8, 4.6, 12.5, C_, 3.8, -2.5, C], [g["BRA"] - .25, C_ - .3, 4.3, 12.0, C_, 3.2, -2], [g["BRA"] - .2, C_ + .5, 3.8, 15.5, C_ + .5, 2.6, 1.2], [S[3] - .06, C_ + .3, 3.8, 15.0, C_ + .3, 2.6, 1.2],
        # D tregua: cerca del acuerdo → se abre al reloj y al almanaque
        [S[3] - .05, D_ + .3, 3.4, 8.5, D_, 1.9, 0, C], [g["D31"] - .3, D_ - .2, 3.8, 12.5, D_, 1.6, 0], [S[4] - .06, D_ + .3, 4.0, 13.5, D_, 1.6, 0],
        # E regulador: sello en primer plano → torre que baja
        [S[4] - .05, E_ - 1.2, 3.2, 7.0, E_ - .9, 1.1, .3, C], [g["PRO"] + .3, E_ - .7, 3.4, 8.5, E_ - .5, 1.3, 0], [g["P27"] + .1, E_ + 1.0, 4.2, 12.5, E_ + .8, 2.8, 0], [S[5] - .06, E_ + 1.2, 4.3, 13.0, E_ + .8, 2.8, 0],
        # F 2022 flashback
        [S[5] - .05, F_ + .5, 3.4, 7.5, F_, 2.2, 0, C], [g["HEC"] - .3, F_ - .3, 3.6, 10.5, F_, 2.0, .3], [S[6] - .06, F_ + .2, 3.8, 11.5, F_, 2.0, .3],
        # G cierre: balanza
        [S[6] - .05, G_ + 1.0, 4.6, 18.5, G_, 2.4, 0, C], [g["SEG"], G_ - .4, 4.8, 19.5, G_, 2.4, 0], [TOTAL + .1, G_ - .8, 5.0, 20.5, G_, 2.4, 0]]
    P["pag"] = round(S[2] + 1.75, 3)
    for c in P["cam"]: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    for k in list(P):
        if k != "cam": P[k] = round(P[k], 3)
    X["PAG"] = P["pag"]
    return tl, P, X
