import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.28, 0.28, 0.28, 0.30], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(NORIO=a(0, 1.42), CHI0=a(0, 2.3), HAYA=a(0, 3.18),
             SIL=a(1, .33), NACE=a(1, 1.22), M44=a(1, 1.92), BAJA=a(1, 3.89), ATA=a(1, 4.89),
             SIG=a(2, .44), TREN=a(2, 1.13), CANA=a(2, 2.2), AGUA2=a(2, 4.27), ANTO=a(2, 5.09),
             N97=a(3, .18), ANU=a(3, 2.51), N16=a(3, 4.13), EVO=a(3, 5.11), ROB=a(3, 6.6),
             CHL=a(4, .03), COMP=a(4, .88), USAR=a(4, 2.04), BOL=a(4, 2.64), CANS=a(4, 3.53), ART=a(4, 4.48), PAG=a(4, 5.59),
             LOC=a(5, .03), ACE=a(5, 1.59), RIO5=a(5, 2.67), N22=a(5, 3.5), NOPAG=a(5, 4.82), JUEZ=a(5, 6.1), NADA=a(5, 7.2),
             RCAN=a(6, .03), LEO=a(6, .87), SEG=a(6, 2.05), TOD=a(6, 3.2))
    g = X; P = {k.lower(): v for k, v in X.items()}
    A0, BX, CX, DX, EX, FX, GX = 0, 500, 1000, 1500, 2000, 2500, 3000
    P["cam"] = [
        # A gancho: altiplano, río, llama y pudú
        [0, .4, 2.4, 9.2, 0, 1.6, 0], [g["HAYA"] - .3, -.2, 2.6, 8.2, 0, 1.6, .4], [S[1] - .06, .3, 3.0, 8.8, 0, 1.8, 0],
        # B mapa: alto, baja hacia el Silala, sigue al río hasta Antofagasta
        [S[1] - .05, BX + 2, 40, 22, BX + 1, 0, -2, C], [g["NACE"], BX + 1, 26, 15, BX + .5, 0, 0], [g["M44"] + .2, BX + 3, 9, 12, BX, 2.2, 1.5], [g["BAJA"], BX + 1, 12, 15, BX - 2, 0, 3], [S[2] - .06, BX - 1, 14, 17, BX - 3, 0, 4],
        # C tren: la locomotora se arma; canal; tanque; ANTOFAGASTA
        [S[2] - .05, CX + 5, 3.2, 8.5, CX, 1.4, 0, C], [g["TREN"] + 1.0, CX + 2, 3.6, 7.5, CX, 1.4, 0], [g["CANA"] + .2, CX - 3, 5.5, 9, CX - 2, 1, -3], [g["AGUA2"], CX - 1, 3.6, 8, CX + .5, 1.6, -1], [S[3] - .06, CX + 1.5, 3.2, 8, CX + 1.5, 1.6, 0],
        # D 1997 permiso anulado → 2016 llama con megáfono
        [S[3] - .05, DX, 2.6, 7.4, DX, 2.0, 0, C], [g["ANU"] + .6, DX + .4, 2.4, 6.4, DX, 2.0, 0], [g["N16"] - .1, DX - .2, 2.6, 6.6, DX, 2.0, 0], [g["N16"] + .3, DX + 4.6, 3.4, 10.5, DX + 4, 1.7, 0], [g["ROB"], DX + 4.0, 3.2, 9.6, DX + 4, 1.7, 0], [S[4] - .06, DX + 4.2, 3.3, 9.4, DX + 4, 1.7, 0],
        # E La Haya: balanza
        [S[4] - .05, EX - 2.6, 3.2, 7.8, EX - 2.2, 2.2, 0, C], [g["USAR"], EX - 2.0, 3.0, 7.4, EX - 2.0, 2.2, 0], [g["BOL"] + .2, EX + 1.4, 3.0, 7.2, EX + 1.3, 2.2, 0], [g["PAG"] + .3, EX + .4, 3.4, 8.2, EX, 2.3, 0], [S[5] - .06, EX, 3.6, 9.0, EX, 2.4, 0],
        # F giro: llama da vuelta el cartel; juez; planta rodadora
        [S[5] - .05, FX - 1.5, 2.6, 7.6, FX - 1.2, 1.9, 0, C], [g["RIO5"] + .3, FX - 1.2, 2.4, 6.8, FX - 1.2, 1.9, 0], [g["N22"], FX + .5, 3.4, 9.5, FX + .5, 2.4, 0], [g["JUEZ"], FX + 1.6, 3.0, 8.0, FX + 1.6, 2.6, 0], [S[6] - .06, FX + 1.2, 2.8, 9.0, FX + 1, 2.2, 0],
        # G cierre
        [S[6] - .05, GX, 2.6, 8.8, GX, 1.7, 0, C], [g["LEO"], GX + .3, 3.0, 8.2, GX, 1.8, .3], [g["SEG"], GX, 3.4, 9.2, GX, 2.0, .3], [TOTAL + .1, GX - .2, 3.6, 9.6, GX, 2.0, .3]]
    for c in P["cam"]: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    for k in list(P):
        if k != "cam": P[k] = round(P[k], 3)
    return tl, P, X
