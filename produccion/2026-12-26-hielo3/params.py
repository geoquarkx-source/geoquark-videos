import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.26, 0.28, 0.28, 0.30], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(CARTA=a(0, .28), CAMI=a(0, 1.6), DIAS=a(0, 2.19), CHI=a(0, 2.83), ARG=a(0, 4.09),
             PARTE=a(1, .03), GEN=a(1, 1.7), FRO=a(1, 3.48), NUN=a(1, 4.12), RED=a(1, 5.97),
             AVI=a(2, 1.35), ESP=a(2, 2.7), ACU=a(2, 3.36), M98=a(2, 3.92),
             LOCO=a(3, .5), NOH=a(3, 1.52), PATR=a(3, 2.09), NID=a(3, 2.61), AVI2=a(3, 3.6),
             SIEM=a(4, 1.7), RESC=a(4, 2.97), YARG=a(4, 3.92), HOY=a(4, 4.85), NOR=a(4, 5.09),
             SEG2=a(5, .33), ZON=a(5, 1.98), SEN=a(5, 2.88), SECR=a(5, 4.53), ENE=a(5, 5.08),
             EXA=a(6, .38), AVI3=a(6, 1.93), LEO=a(6, 2.66), SEGU=a(6, 4.13), RESP=a(6, 5.33))
    g = X
    P = dict(land=.75, open=g["CHI"] - .1, pud=g["CHI"], pin=g["GEN"], hearts=g["RED"] - .2, ghost=g["ESP"] - .15, shout=g["AVI"] - 9, lens=g["NOH"] - .3, zero=g["PATR"], sad=g["AVI2"] - .3,
             sled=S[4], mail=g["YARG"], tick=g["HOY"] - .2, env1=g["SEG2"], env2=g["SEG2"] + .45, cal=g["ENE"] - .1, qq=g["EXA"])
    P["shout"] = g["ESP"] + .55
    BX, CX, DX, EX, FX = 500, 1000, 1500, 2000, 2500
    P["cam"] = [
        # 0: sobre que cae cerca de la cámara, la patrulla atrás; hornero (AR) y pudú (CL)
        [0, .5, 3.9, 16.0, .1, 4.3, 2.0], [.9, .2, 3.7, 15.5, 0, 4.2, 2.2], [g["CHI"] - .3, .6, 3.6, 14.8, 0, 4.0, 2.4], [g["ARG"], 1.4, 3.8, 15.2, .3, 3.1, 2.2], [S[1] - .06, 1.8, 4.2, 16.0, .4, 3.2, 2.0],
        # 1: mapa (recap): del cono sur al rectángulo y el pin
        [S[1] - .05, BX + 5, 46, 30, BX + 5, 0, -3, C], [g["GEN"] - .1, BX + 1.0, 16, 12, BX + .2, 0, -.6], [g["NUN"], BX + .4, 7.5, 6.0, BX, 0, -.3], [S[2] - .06, BX + .1, 6.0, 4.6, BX, .3, -.3],
        # 2: libro del acuerdo + fantasmita
        [S[2] - .05, CX - 5.5, 6.5, 10.5, CX - 2.0, 1.6, 0, C], [g["ESP"] - .3, CX - 1.5, 6.0, 10.0, CX, 1.6, 0], [g["ESP"] + .5, CX + .8, 5.8, 9.4, CX + 1.2, 3.0, .2], [S[3] - .06, CX + 1.4, 6.0, 9.0, CX + 1.2, 3.2, .2],
        # 3: lupa sobre las páginas → PATRULLAS: 0 → el fantasmita se desinfla
        [S[3] - .05, CX - .5, 8.8, 5.6, CX, .4, -.2, C], [g["PATR"] - .2, CX, 8.4, 6.6, CX, 1.0, 0], [g["AVI2"] - .4, CX + .6, 6.4, 9.6, CX + .6, 2.6, .4], [S[4] - .06, CX + 1.0, 6.2, 9.0, CX + 1.0, 2.8, .4],
        # 4: rescate (trineo + patrulla) → buzón con la carta esperando + reloj
        [S[4] - .05, DX - 6.5, 3.8, 10.5, DX - 3.8, 1.6, 0, C], [g["RESC"], DX - 4.0, 3.6, 10.0, DX - 2.6, 1.6, .6], [g["YARG"] - .2, DX + 1.0, 4.6, 10.0, DX + 3.6, 3.8, .4], [g["HOY"], DX + 3.0, 4.8, 9.0, DX + 4.6, 4.2, 0], [S[5] - .06, DX + 3.8, 5.0, 8.6, DX + 5.0, 4.4, -.2],
        # 5: senado: sobres 1 y 2, puerta SESIÓN SECRETA y almanaque 4 ENE
        [S[5] - .05, EX + 2.8, 3.2, 8.8, EX + 2.6, 2.4, 0, C], [g["ZON"], EX + 1.6, 3.6, 9.6, EX + 1.8, 2.6, 0], [g["SEN"], EX - 2.0, 4.6, 9.0, EX - 2.6, 4.2, -2.6], [g["ENE"] - .2, EX + 1.0, 4.8, 10.5, EX + 1.6, 4.2, -1.6], [S[6] - .06, EX + 1.8, 5.0, 10.0, EX + 2.4, 4.4, -1.6],
        # 6: cierre en el hito
        [S[6] - .05, FX + 1.2, 4.0, 15.5, FX, 3.8, 0, C], [g["LEO"], FX - .4, 4.2, 14.8, FX, 4.0, 0], [TOTAL + .1, FX + .3, 4.6, 15.2, FX, 4.2, 0]]
    for c in P["cam"]: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    for k in list(P):
        if k != "cam": P[k] = round(P[k], 3)
    return tl, P, X
