import gq
def build(durs):
    tl = gq.Timeline(durs, lead=0.10, gaps=[0.22, 0.24, 0.24, 0.26, 0.26, 0.26, 0.28], tail=1.9)
    S, D, TOTAL = tl.starts, tl.durs, tl.total; C = 'cut'; a = lambda i, s: S[i] + s
    X = dict(P24=a(0, .67), NUEV0=a(0, 1.62), GEN=a(0, 2.52), CHI0=a(0, 4.06), PIC=a(0, 5.1),
             OCHO=a(1, 1.68), PERU1=a(1, 2.65), TRES=a(1, 4.07), MILL=a(1, 5.09),
             CELOS=a(2, .97), CHI2=a(2, 1.31), N46=a(2, 2.2), USAD=a(2, 4.88), HOL=a(2, 5.43),
             BLK=a(3, .87), NUEV=a(3, 2.45), REEM=a(3, 3.13), MIR=a(3, 4.39), MIG=a(3, 4.87),
             LOCO=a(4, .52), ABR=a(4, 1.0), PRES=a(4, 1.63), FREN=a(4, 2.46), EEUU=a(4, 2.95), HERR=a(4, 4.97), REN=a(4, 6.51), DOS4=a(4, 7.1),
             INUN=a(5, .68), NINO=a(5, 1.53), EXM=a(5, 2.43), INS=a(5, 3.43),
             MOD=a(6, 1.14), F5=a(6, 4.33), H2030=a(6, 5.18),
             ELEG=a(7, .03), LEO=a(7, 2.1), SEGU=a(7, 3.35), TODOS=a(7, 4.67))
    g = X
    P = dict(p24=g["P24"], chi0=g["CHI0"] - .2, pic=g["PIC"], ocho=g["OCHO"], tres=g["TRES"] - .3, celos=g["CELOS"], n46=g["N46"] - .2, usad=g["USAD"],
             blk=g["BLK"], nuev=g["NUEV"], reem=g["REEM"], mir=g["MIR"], mig=g["MIG"], fren=g["FREN"], eeuu=g["EEUU"], herr=g["HERR"], ren=g["REN"],
             inun=S[5] - .3, exm=g["EXM"], f5=g["F5"], h2030=g["H2030"])
    A0, BX, CX, DX, EX, FX, GX = 0, 500, 1000, 1500, 2000, 2500, 3000
    cam = [
        [0, -4.5, 2.6, 10.5, -4.5, 1.8, 1], [g["GEN"], -1.2, 3.2, 12, -1.2, 1.5, 1], [g["PIC"] - .1, 1.6, 3.4, 12.5, 1.6, 1.8, 1.5], [S[1] - .06, 2.2, 3.8, 12, 2.2, 2.2, 2],
        [S[1] - .05, BX + 1.5, 4.5, 11, BX + 1.5, 1.6, 1, C], [g["TRES"] - .2, BX + .5, 5.5, 12.5, BX, 2, -.5], [S[2] - .06, BX - .5, 7.5, 13.5, BX - .8, 2.6, -1.5],
        [S[2] - .05, CX + 3.5, 3.2, 15, CX + 5.5, 1.4, 7, C], [g["N46"] - .6, CX + 4.5, 3.6, 15.5, CX + 5.5, 1.6, 7], [g["N46"] - .3, CX + 2, 14, 18, CX, 0, -3], [g["USAD"], CX, 20, 19, CX, 0, -4], [S[3] - .06, CX - 1, 21, 20, CX, 0, -4],
        [S[3] - .05, DX - 3, 3.2, 11, DX - 1, 1.2, 0, C], [g["NUEV"], DX, 3.5, 11, DX, 1.2, 0], [S[4] - .06, DX + 1.5, 4.5, 12, DX + .5, 1.2, -1],
        [S[4] - .05, DX + 500 + 1.5, 4.8, 10, EX + 1, 2, 0, C], [g["EEUU"] - .1, EX - .5, 5, 10.5, EX - .5, 2.4, 0], [g["REN"] - .3, EX, 6, 13.5, EX, 2.2, .5], [S[5] - .06, EX, 6.2, 14, EX, 2.2, .5],
        [S[5] - .05, FX - 2, 5, 12, FX - 1, 2.2, -3, C], [g["EXM"], FX, 6, 14, FX, 3, -3], [S[6] - .06, FX + 1, 7, 15, FX, 3.5, -3],
        [S[6] - .05, GX - 3.5, 3.6, 9, GX - 1.5, 1.8, 0, C], [g["F5"] - .2, GX - .5, 4, 10.5, GX, 1.8, 0], [S[7] - .06, GX + 1, 4.4, 11, GX + 1.2, 2.2, 0],
        [S[7] - .05, 3, 5, 15, 0, 1.5, 0, C], [g["SEGU"], 1, 6, 16, 0, 1.5, 0], [TOTAL + .1, 0, 7, 17, 0, 1.5, 0]]
    for c in cam: c[1:7] = [round(float(v), 4) for v in c[1:7]]; c[0] = round(c[0], 3)
    P["cams"] = cam
    P = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in P.items()}
    return tl, P, X
