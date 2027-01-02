import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.26, 0.26, 0.26, 0.28, 0.28, 0.28], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(PREP=a(0, .8), INVIS=a(0, 2.59), RADAR=a(0, 3.26), PRIM=a(0, 4.53), SUD=a(0, 5.09),
             F5=a(1, 1.53), TIG=a(1, 2.04), LLEG=a(1, 2.4), N1976=a(1, 3.41), CUID=a(1, 5.42), PUNTA=a(1, 6.87),
             PERU=a(2, .03), ARG=a(2, .4), F16=a(2, 1.62), FACH=a(2, 3.2), PREP2=a(2, 5.21), QUINTA=a(2, 6.27),
             EMB=a(3, .29), EEUU=a(3, .97), DESC=a(3, 1.93), F35=a(3, 3.19), ESTAM=a(3, 4.29), TODAS=a(3, 6.44),
             LOCO=a(4, .42), CADA=a(4, .84), N92=a(4, 1.88), MEDIO=a(4, 4.51), CHILE4=a(4, 5.35), BRA=a(4, 6.83),
             CONT=a(5, .65), OPC=a(5, 3.05), UNICA=a(5, 3.78), CRIT=a(5, 4.75), DESEM=a(5, 5.79), MOM=a(5, 6.82),
             NEC=a(6, .36), SI=a(6, 1.7), LEO=a(6, 2.43), SEGU=a(6, 3.82), CARR=a(6, 4.95))
    g = X
    P = dict(invis=g['INVIS'], radar=g['RADAR'], prim=g['PRIM'], f5=g['F5'] - .2, lleg=g['LLEG'], n1976=g['N1976'], peru=g['PERU'], arg=g['ARG'], fach=g['FACH'], quinta=g['QUINTA'],
             desc=g['DESC'], f35=g['F35'], todas=g['TODAS'], n92=g['N92'], chile4=g['CHILE4'], cont=g['CONT'], opc=g['OPC'], crit=g['CRIT'], si=g['SI'])
    A0, BX, CX, DX, EX, FX, GX, HX = 0, 500, 1000, 1500, 2000, 2500, 3000, 3500
    cam = [
        [0, 3.3, 3.6, 9.2, 2.5, 3.1, 0], [g['RADAR'] - .3, 1.6, 3.8, 10.5, 1.2, 3.2, 0], [g['RADAR'] + .35, -2.6, 4.6, 12.5, -2.6, 3.6, -1], [g['PRIM'] - .2, -.6, 4.6, 12.0, -.6, 3.8, 0], [S[1] - .06, .2, 4.8, 12.0, .4, 3.8, 0],
        [S[1] - .05, BX + 2.5, 3.0, 12.5, BX - 1, .9, 2, C], [g['N1976'] - .3, BX + 1.5, 3.2, 10.5, BX - .5, 1.6, 2], [g['CUID'] - .2, BX, 7.5, 16, BX, 1.5, -2], [S[2] - .06, BX - 1, 8.5, 17, BX, 1.5, -3],
        [S[2] - .05, CX - .5, 3.8, 15.5, CX, 2.2, 0, C], [g['FACH'] - .3, CX + .5, 4.2, 15, CX, 2.4, 0], [g['QUINTA'] - .2, CX, 4.4, 9.5, CX, 3.3, 0], [S[3] - .06, CX + .5, 4.6, 9.0, CX, 3.4, 0],
        [S[3] - .05, DX - 1.5, 3.6, 10, DX, 2.3, 0, C], [g['F35'] - .2, DX + .5, 3.4, 8.0, DX, 2.4, 0], [g['ESTAM'], DX, 4.4, 11.5, DX, 3.2, -1.5], [S[4] - .06, DX - .5, 4.6, 12, DX, 3.3, -1.5],
        [S[4] - .05, EX - 1.5, 3.4, 10.5, EX - 1, 2.0, 0, C], [g['N92'], EX + .8, 4.6, 15, EX + .8, 3.0, 0], [g['MEDIO'] - .3, EX + 1.2, 5.2, 16, EX + 1.2, 3.4, 0],
        [g['MEDIO'] - .25, FX - 1, 3.2, 12, FX, 2.6, 0, C], [S[5] - .06, FX + 1.5, 3.6, 12.5, FX + 1.5, 2.6, 0],
        [S[5] - .05, GX - 1.0, 6.0, 7.5, GX - .6, 1.6, 0, C], [g['CRIT'] - .3, GX + .5, 4.0, 9.5, GX + .5, 2.2, 0], [g['CRIT'] - .25, GX + 3.2, 3.6, 10, GX + 3.2, 3.6, -1, C], [S[6] - .06, GX + 3.0, 3.8, 10.5, GX + 3.0, 3.6, -1],
        [S[6] - .05, HX, 3.4, 11, HX, 2.0, 0, C], [g['SEGU'], HX, 5, 14, HX, 2.6, 0], [TOTAL + .1, HX, 6, 16, HX, 2.6, 0]]
    for c in cam: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    P['cams'] = cam
    P = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in P.items()}
    return tl, P, X
