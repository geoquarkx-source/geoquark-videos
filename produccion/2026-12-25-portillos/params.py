import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.28, 0.28, 0.28, 0.28, 0.30], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(MIL=a(0, .87), CR0=a(0, 1.51), EXC=a(0, 2.65), GOO=a(0, 3.86),
             OJO=a(1, .14), EJE=a(1, 1.56), N48=a(1, 2.4),
             N10=a(2, .19), DRA=a(2, 1.43), SJ=a(2, 2.21), APA=a(2, 2.83), ISL=a(2, 4.42),
             JEF=a(3, .18), GMAP=a(3, 1.58), NIC3=a(3, 2.95), ADM=a(3, 4.45), K27=a(3, 5.71),
             HAYA=a(4, .86), INV=a(4, 1.8), NIC4=a(4, 2.47), NUES=a(4, 3.79),
             N15=a(5, .19), FALL=a(5, 1.5), K3=a(5, 2.39), CRI=a(5, 4.12), CAN=a(5, 5.36), SOB=a(5, 6.78),
             LOCO=a(6, .03), PAGO=a(6, 1.42), DOL=a(6, 3.3), PRIM=a(6, 3.93), AMB=a(6, 6.28),
             RERR=a(7, .03), LEO=a(7, 1.66), SEG=a(7, 3.06), TOD=a(7, 4.13))
    g = X; P = {k.lower(): v for k, v in X.items()}
    B_, C_, D_, E_, F_, G_, H_ = 500, 1000, 1500, 2000, 2500, 3000, 3500
    P["cam"] = [
        # A gancho: soldaditos, celular gigante con el mapa, perezoso
        [0, .2, 2.5, 8.9, .1, 2.0, 0], [g["GOO"], -.2, 2.6, 8.2, 0, 2.1, 0], [S[1] - .06, 0, 2.8, 8.0, 0, 2.2, 0],
        # B sin ejército: tanque en pedestal con X
        [S[1] - .05, B_ + 1.6, 2.6, 8.6, B_, 1.6, 0, C], [g["N48"], B_ - .4, 2.8, 8.0, B_, 1.7, 0], [S[2] - .06, B_ - 1.0, 3.0, 8.4, B_, 1.8, 0],
        # C mapa: alto → baja a la desembocadura del San Juan (dragado y militares)
        [S[2] - .05, C_ + 1, 30, 18, C_ + 1, 0, -1, C], [g["DRA"], C_ + 2, 20, 13, C_ + 2, 0, -1], [g["APA"], C_ + 5.5, 7.5, 6.5, C_ + 5.5, 0, -1.6], [S[3] - .06, C_ + 6.0, 5.2, 4.6, C_ + 5.8, 0, -1.5],
        # D celular gigante: línea mal puesta, ERROR, regla 2,7 km
        [S[3] - .05, D_ - 1.2, 3.2, 10.5, D_, 3.0, 0, C], [g["NIC3"], D_ + .3, 3.4, 9.6, D_, 3.1, 0], [g["K27"], D_ + .1, 3.4, 9.0, D_ + .1, 3.1, 0], [S[4] - .06, D_ - .3, 3.4, 8.6, D_, 3.2, 0],
        # E La Haya: dos podios
        [S[4] - .05, E_ - 1.9, 2.8, 8.2, E_ - 1.6, 2.4, 0, C], [g["INV"] + .3, E_ - 1.6, 2.9, 7.4, E_ - 1.6, 2.7, 0], [g["NIC4"] + .2, E_ + 1.6, 2.9, 7.4, E_ + 1.6, 2.7, 0], [S[5] - .06, E_ + .2, 3.4, 9.6, E_, 2.8, 0],
        # F fallo: la isla, el martillo, la bandera, los 3 canales
        [S[5] - .05, F_, 6.5, 10, F_, 1.0, 0, C], [g["FALL"] + .4, F_ + .5, 6.0, 8.8, F_, 1.0, 0], [g["CAN"], F_ - .3, 7.5, 7.5, F_ - .3, 0, -.5], [S[6] - .06, F_ + .2, 5.5, 8.5, F_, 1.2, 0],
        # G pago: billetes que suben, árboles que brotan
        [S[6] - .05, G_ + 1.5, 2.6, 8.8, G_, 2.0, 0, C], [g["DOL"], G_ - .4, 3.0, 8.6, G_, 2.2, 0], [g["AMB"], G_, 4.0, 10.5, G_, 2.0, 0], [S[7] - .06, G_ + .6, 4.2, 10.8, G_, 2.0, 0],
        # H cierre
        [S[7] - .05, H_, 2.6, 8.8, H_, 1.8, 0, C], [g["LEO"], H_ + .3, 3.0, 8.2, H_, 1.9, .3], [g["SEG"], H_, 3.4, 9.2, H_, 2.0, .3], [TOTAL + .1, H_ - .2, 3.6, 9.6, H_, 2.0, .3]]
    for c in P["cam"]: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    for k in list(P):
        if k != "cam": P[k] = round(P[k], 3)
    return tl, P, X
