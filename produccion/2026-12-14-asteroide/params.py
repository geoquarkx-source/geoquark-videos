import gq
from script import SPOKEN
def build(durs):
    tl = gq.Timeline(durs, gaps=[0.3] * (len(durs) - 1), tail=1.8)
    S, D, TOTAL = tl.starts, tl.durs, tl.total
    BX = 200
    T_IMP = S[0] + D[0] - 0.25
    T_HIT = S[4] + D[4] * 0.62
    CUT = 'cut'
    P = dict(fall=[0.1, T_IMP], dark=[S[2] + D[2] * 0.42, S[2] + D[2] * 0.42 + 1.6], dawn=[S[6] - 0.3, S[6] + 1.2],
             dart=[T_HIT - 2.6, T_HIT], hera=[S[5] - 0.2, S[5] + 1.6], shots=[S[5] + 2.0, S[5] + 2.7, S[5] + 3.3], pass_=None, track=1)
    P["pass"] = [S[6] + 0.4, S[6] + 4.6]
    P["cam"] = [
        [0, 2, 2.2, 15, -40, 30, -60], [T_IMP - 0.6, 2.5, 2.6, 13, 2, 4, -30], [T_IMP + 0.4, 3, 3.0, 14, 3, 6, -30],
        [S[2] - 0.05, -8, 16, 34, 4, 5, -30, CUT], [S[3], 6, 11, 22, 4, 7, -30],
        [S[4] - 0.05, BX + 4.5, 2.6, 17, BX + 1.5, 0.3, 4, CUT], [T_HIT + 0.3, BX + 3.5, 2.2, 13.5, BX + 2, 0.2, 5],
        [T_HIT + 0.35, BX + 2, 9, 15, BX, 0, 1.5, CUT], [S[5] - 0.05, BX - 2, 13, 13, BX, 0, 0.5],
        [S[6] - 0.05, -2, 2.0, 16, -4, 12, -40, CUT], [TOTAL + 0.1, 1, 3.0, 14, -2, 14, -40]]
    P["follow"] = [S[5] - 0.05, S[6] - 0.06, [6.0, 1.8, -1.6], [4.5, 1.4, -1.0]]
    del P["pass_"]
    return tl, P, dict(T_IMP=T_IMP, T_HIT=T_HIT)
