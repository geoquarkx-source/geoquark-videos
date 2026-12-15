import gq
DX = 1000   # escena del tren
IX = -1000  # interior de la rosquilla
def build(durs):
    tl = gq.Timeline(durs, gaps=[0.3] * (len(durs) - 1), tail=1.8)
    S, D, TOTAL = tl.starts, tl.durs, tl.total
    CUT = 'cut'
    T_MAP = S[0] + D[0] * 0.60            # "Lo anunció el viernes…" → mapa 2D
    tr0 = S[1] + D[1] * 0.50
    P = dict(
        train=[tr0 - 0.4, S[1] + D[1] - 0.2],
        vessel=S[2] + 1.9, coils=[S[2] + 2.9, S[2] + D[2] - 0.2], sol=S[2] + 0.15, pf=S[2] + D[2] + 0.0,
        plasma=S[3] + 0.2, field=S[3] + D[3] * 0.50, bulb=[S[4] - 0.05, S[5]], lit=S[6] - 0.1)
    P["cam"] = [
        # 0: adentro de la rosquilla (ángulos: modo 'in' -> [t, ang, radio, y, adelanto])
        [0, IX, 0, 0, 0, 0, 0], [S[1] - 0.05, IX, 0, 0, 0, 0, 0],
        # 1: el kilo, después el tren
        [S[1] - 0.04, DX + 0.25, 1.75, 11.2, DX, 1.15, 8, CUT], [tr0 - 0.5, DX - 0.25, 1.65, 10.6, DX, 1.12, 8],
        [tr0 + 1.1, DX, 15, 23, DX, 0, 1.0], [S[2] - 0.05, DX + 1.2, 17, 22, DX, 0, 2.1],
        # 2: la máquina se arma
        [S[2] - 0.04, 5, 8.6, 13.5, 0, 0.4, 0, CUT], [S[2] + 2.6, 2.0, 8.2, 14.5, 0, 0.2, 0], [S[3] - 0.05, -4.5, 7.0, 15.5, 0, 0.2, 0],
        # 3: entra por el corte
        [S[3] + 1.6, -1.5, 3.2, 10.5, 0, 0.1, 0.5], [S[3] + D[3] * 0.48, 0.2, 2.0, 8.6, 0.6, 0.0, 1], [S[4] - 0.05, -0.6, 1.2, 7.6, 2.1, 0.1, 1.2],
        # 4: el foco apagado
        [S[4] - 0.04, 5.8, 1.2, 15.2, 2.6, -0.2, 5, CUT], [S[4] + D[4] * 0.42, 5.0, 0.6, 13.2, 2.9, -0.5, 5],
        # 6: cierre
        [S[6] - 0.04, 7, 3.0, 15, 1.2, 0.8, 0, CUT], [TOTAL + 0.1, 1, 8.5, 17, 0.6, 0.6, 0]]
    return tl, P, dict(T_MAP=T_MAP, TR0=tr0)
