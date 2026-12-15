import gq
DX = 1000
def build(durs):
    tl = gq.Timeline(durs, gaps=[0.3] * (len(durs) - 1), tail=1.8)
    S, D, TOTAL = tl.starts, tl.durs, tl.total
    CUT = 'cut'
    T_STUCK = S[4] + D[4] - 0.9
    DRG = [S[5] + 0.5, S[5] + 7.2]
    T_FREE = S[5] + 6.6
    P = dict(bargeIn=[0.15, 2.4], trucks=[1.3, 4.6], silt=[S[4] + 0.1, S[4] + 2.9], stuck=T_STUCK, dredge=DRG, free=T_FREE,
             dusk=[S[6] - 0.4, S[6] - 0.3])
    v = 1.2
    P["cam"] = [
        [0, -7, 5.5, 0.6, 10, 0, 1.6], [2.4, -9, 9, 2.6, 16, 0, 3.6], [S[1] - 0.05, -12, 15, 6.0, 30, 0, 5.5],
        # corte del río
        [S[4] - 0.05, DX - 3.5, -1.7, 14, DX - 3.5, -1.2, 0, CUT], [S[4] + D[4], DX - 2.0, -1.8, 12.5, DX - 2.0, -1.2, 0],
        [S[5] - 0.05, DX + 7, 1.2, 15, DX + 7, -0.6, -1, CUT], [S[5] + 5, DX + 3, 0.2, 14.5, DX + 3, -1.0, -1], [S[6] - 0.3, DX + 1, -1.0, 14, DX + 1, -1.2, -1],
        # cierre al atardecer, de frente a la proa
        [S[6] - 0.05, v * S[6] + 29, 2.2, -4.5, v * S[6] + 17, 1.0, 0, CUT], [TOTAL + 0.1, v * TOTAL + 28, 4.5, -7.5, v * TOTAL + 12, 0.6, 1.5]]
    return tl, P, dict(T_STUCK=T_STUCK, DRG=DRG, T_FREE=T_FREE)
