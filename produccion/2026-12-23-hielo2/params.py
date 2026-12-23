import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.25, 0.25, 0.28, 0.28, 0.30], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(RED=a(0, .91), PAT=a(0, 1.4), CHI=a(0, 3.19), PRO=a(0, 4.07),
             PAR=a(1, .33), AGU=a(1, 1.02), LIM=a(1, 2.59), MIL=a(1, 3.48), NUN=a(1, 5.71),
             ONC=a(2, .23), GEN=a(2, 2.0), CAM=a(2, 3.28), CIR=a(2, 4.21), ZON=a(2, 5.8),
             GDM=a(3, .03), SIE=a(3, 1.72), CON=a(3, 2.45), RES=a(3, 3.54),
             SEN=a(4, .4), CHL=a(4, 2.31), NOT=a(4, 3.37), CAN=a(4, 4.83), NOC=a(4, 5.39),
             LOC=a(5, .44), CAC=a(5, 1.05), PUE=a(5, 2.89), ARG=a(5, 4.27), EMB=a(5, 5.85),
             RUT=a(6, .67), LEO=a(6, 2.04), SEG=a(6, 3.59), SIC=a(6, 4.63), TRE=a(6, 6.26))
    g = X; P = {}
    P.update(hearts=-3, alert=g["CHI"] - .15, rect=-9, pins=S[1] + .2, pinc=g["CIR"] - .1, resc=g["RES"] - .1,
             mega=g["SEN"] - .1, note=g["NOT"] - .15, stamp=g["CAN"] - .2, chair=g["EMB"] - .3, qq=S[6] + .05, phoff=S[3] - .1)
    MX, DX, EX = 500, 1000, 1500
    P["cam"] = [
        # 0: celular en primer plano y la patrulla atrás; a "Chile" se abre y entra la alerta
        [0, 3.4, 5.4, 16.6, 0.2, 3.9, 1.6], [g["CHI"] - .3, 3.8, 5.6, 17.6, 0.8, 3.8, 1.2], [g["CHI"] + .5, 6.5, 7.4, 19.5, 2.6, 4.0, 1.5], [S[1] - .06, 7.2, 8.0, 20.5, 2.8, 4.0, 1.2],
        # 1: mapa (recap): de Sudamérica al rectángulo
        [S[1] - .05, MX + 5, 52, 34, MX + 5, 0, -3, C], [g["AGU"], MX + 1.0, 20, 15, MX + .2, 0, -.6], [g["MIL"], MX + .2, 9.0, 6.8, MX, 0, -.2], [S[2] - .06, MX + .1, 7.0, 5.0, MX, 0, -.3],
        # 2: patrulla de cerca → corte al mapa con el pin del Circo
        [S[2] - .05, -7.0, 7.0, 9.5, -2.0, 1.6, -3.5, C], [g["CAM"], -3.0, 6.5, 9.0, 1.0, 1.6, -3.6], [g["CIR"] - .3, -1.0, 6.5, 8.8, 3.0, 1.6, -3.6],
        [g["CIR"] - .25, MX + 2.6, 9.5, 7.0, MX + .3, 0, -.6, C], [g["ZON"] - .2, MX + .9, 5.6, 4.0, MX + .3, .2, -.7], [S[3] - .06, MX + .6, 5.0, 3.3, MX + .35, .2, -.75],
        # 3: zorro + trineo de rescate, la patrulla pasa atrás
        [S[3] - .05, -2.0, 3.6, 12.0, -2.6, 2.0, 1.0, C], [g["CON"], -1.2, 3.4, 10.6, -2.0, 1.6, 1.0], [g["RES"] + .2, -.2, 4.0, 11.5, -2.8, 1.4, .6], [S[4] - .06, .2, 4.2, 11.2, -2.8, 1.4, .6],
        # 4: senado: atril, megáfono, nota y sello que duda
        [S[4] - .05, DX - 7.5, 4.6, 9.0, DX - 3.0, 4.0, 0, C], [g["CHL"], DX - 5.0, 4.8, 10.0, DX - 2.2, 4.0, 0], [g["NOT"] + .1, DX + 1.0, 6.6, 12.0, DX + 2.0, 5.6, 0], [g["NOC"] + .3, DX + 3.2, 7.4, 10.2, DX + 3.0, 6.4, 0], [S[5] - .06, DX + 3.6, 7.6, 9.6, DX + 3.0, 6.6, 0],
        # 5: puerta cerrada → silla vacía del embajador
        [S[5] - .05, EX - 4.2, 4.0, 9.5, EX - 4.2, 4.2, -3.3, C], [g["PUE"] + .2, EX - 4.0, 4.2, 6.8, EX - 4.2, 4.4, -3.3], [g["ARG"] - .1, EX + 1.0, 4.4, 9.0, EX + 2.5, 2.8, -.6], [g["EMB"] + .3, EX + 3.6, 4.2, 6.4, EX + 3.6, 3.0, -.6], [S[6] - .06, EX + 3.8, 4.4, 6.0, EX + 3.6, 3.0, -.6],
        # 6: el circo con el signo de pregunta, las dos banderas
        [S[6] - .05, 3.0, 7.5, 21.0, 2.0, 5.0, 1.0, C], [g["SEG"], 1.0, 7.0, 19.5, 1.8, 5.0, 1.0], [TOTAL + .1, 2.6, 7.2, 18.5, 2.0, 5.0, 1.0]]
    for c in P["cam"]: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    for k in list(P):
        if k != "cam": P[k] = round(P[k], 3)
    return tl, P, X
