import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.24, 0.24, 0.26, 0.26, 0.26, 0.28], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(MAN=a(0, .38), BRA0=a(0, .78), PAR0=a(0, 1.22), LUZ0=a(0, 2.25), ITA=a(0, 2.6), SIN=a(0, 3.0), ACO=a(0, 3.69),
             MIT=a(1, .73), PAIS=a(1, 1.42), N87=a(1, 3.1), LUZ1=a(1, 4.74),
             VEN=a(2, .23), A24=a(2, 1.23), BRA2=a(2, 2.73), RESP=a(2, 3.23), PED=a(2, 4.43),
             BAJ=a(3, .81), P12=a(3, 1.74), PAR3=a(3, 3.46), P19=a(3, 5.04),
             ALTO=a(4, 1.4), Q500=a(4, 2.04), OBR=a(4, 3.8), BRA4=a(4, 4.97), PAG=a(4, 6.67),
             LOCO=a(5, .54), MIN=a(5, 1.29), CADA=a(5, 3.33), PAGA=a(5, 3.84), CORR=a(5, 4.7), CUEN=a(5, 5.63),
             OJO=a(6, .28), D27=a(6, .82), CONT=a(6, 2.92), DOB=a(6, 3.81), BAJE=a(6, 5.51), FACT=a(6, 6.45), SUBE=a(6, 6.98),
             COST=a(7, .56), PLAT=a(7, .99), LEO=a(7, 2.29), SEGU=a(7, 3.7), ENE=a(7, 4.95), CUE=a(7, 6.44))
    g = X
    P = dict(man=g["MAN"], sin=g["SIN"], mit=g["MIT"], n87=g["N87"], ven=g["VEN"] + .1, resp=g["RESP"], ped=g["PED"], baj=g["BAJ"], p19=g["P19"],
             q500=g["Q500"] - .2, obr=g["OBR"], bra4=g["BRA4"], pag=g["PAG"], paga=g["PAGA"] - .1, cuen=g["CUEN"], cont=S[6] + .75, dob=g["DOB"], fact=g["FACT"] - .3, seg=g["SEGU"])
    A_, B_, C_, D_, E_, F_, G_ = 0, 500, 1000, 1500, 2000, 2500, 3000
    cam = [
        # A gancho: represa de noche con fuegos; leve acercamiento
        [0, .6, 10.6, 15.5, 0, 11.4, -1], [g["SIN"], -.2, 10.8, 14.2, 0, 11.6, -1], [S[1] - .06, -.5, 11.0, 13.6, 0, 11.7, -1],
        # B mapa
        [S[1] - .05, B_ + 1.0, 21, 13, B_ + .4, 0, .2, C], [g["N87"] - .5, B_ + .2, 17, 11, B_ + .2, 0, .2], [g["N87"] + .1, B_ - 3.4, 10.5, 7.5, B_ - 3.5, 1.8, -1.2], [S[2] - .06, B_ - 3.6, 10.0, 7.0, B_ - 3.5, 1.8, -1.2],
        # C vence: sello en el acuerdo → tucán con globo → sobre del yacaré
        [S[2] - .05, C_ + .2, 4.6, 6.5, C_, 2.6, 0, C], [g["VEN"] + .8, C_ + .4, 5.0, 8.5, C_ + .2, 3.0, 0], [g["RESP"] - .2, C_ + 1.8, 5.0, 8.8, C_ + 1.6, 3.4, 0], [g["PED"] - .2, C_ - .6, 5.0, 8.8, C_ - .9, 3.4, .3], [S[3] - .06, C_ - 1.0, 5.2, 9.5, C_ - .9, 3.4, .3],
        # D dos precios
        [S[3] - .05, D_ + .5, 4.6, 11.5, D_ + .3, 4.0, 0, C], [g["P12"] + .4, D_ + .4, 4.6, 11.5, D_ + .2, 4.0, 0], [g["PAR3"], D_ - .5, 4.8, 12.0, D_ - .5, 4.2, 0], [S[4] - .06, D_ - .2, 5.0, 13.5, D_, 4.2, 0],
        # E por qué: monedas → escuela/hospital → maqueta PAGADA
        [S[4] - .05, E_ - 2.6, 3.8, 7.0, E_ - 2.8, 2.8, -.2, C], [g["OBR"] - .2, E_ - 3.0, 4.0, 9.0, E_ - 3.2, 2.6, .3], [g["BRA4"] - .45, E_ - 3.2, 4.0, 9.5, E_ - 3.2, 2.6, .3], [g["BRA4"] + .15, E_ + 3.0, 3.8, 8.0, E_ + 3.0, 2.6, -.4], [S[5] - .06, E_ + 3.2, 3.8, 8.6, E_ + 3.0, 2.6, -.4],
        # F cajas registradoras → libro
        [S[5] - .05, F_ - .8, 4.6, 16.5, F_, 3.4, 0, C], [g["PAGA"] - .2, F_ - .2, 4.4, 15.0, F_, 3.2, 0], [g["CUEN"] - .4, F_, 4.8, 15.0, F_, 3.8, -1.5], [S[6] - .06, F_, 5.0, 15.5, F_, 3.8, -1.5],
        # G potencia: columnas → factura
        [S[6] - .05, G_ - 1.2, 5.6, 17.5, G_ - .8, 5.4, 0, C], [g["CONT"] + .3, G_ - .2, 5.8, 18.0, G_ - .1, 5.6, 0], [g["DOB"] + .6, G_ + .3, 6.0, 18.0, G_ + .3, 5.8, 0], [g["FACT"] - .3, G_ + 3.2, 5.4, 14.5, G_ + 3.2, 5.0, 0], [S[7] - .06, G_ + 3.4, 5.6, 15.0, G_ + 3.2, 5.0, 0],
        # cierre en la represa con fuegos
        [S[7] - .05, A_ + 1.2, 10.4, 17.5, 0, 11.5, -1, C], [g["SEGU"], .3, 10.6, 18.0, 0, 11.5, -1], [TOTAL + .1, -.4, 10.8, 18.5, 0, 11.6, -1]]
    for c in cam: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    P["cam"] = cam
    P = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in P.items()}
    return tl, P, X
